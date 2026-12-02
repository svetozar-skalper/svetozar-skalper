"""The delete gate: the original public fork is deleted only after the pushed
branch has been verified, one failing repository never stops the run, and the
private copy carries the main branch only (falling back to the fork's own
default branch when there is no main)."""

import shutil
import tempfile
import unittest

try:
    from scripts.privatize_forks import run_all, verify_push
    from tests.support import FakeRunner
except ImportError:  # tests/ as the top-level directory
    from privatize_forks import run_all, verify_push
    from support import FakeRunner

USER = "svetozar-skalper"
ORG = "svetozar-skalper-corporation"

LOCAL_SHA = "aaa111"
QUIET = lambda message: None  # noqa: E731 - keep the test output readable


def repo(owner, name, default_branch="main"):
    return {"name": name, "full_name": "%s/%s" % (owner, name), "owner": owner,
            "default_branch": default_branch, "parent": None}


def make_handler(*, fail_clone_url=None, fail_main_for=None, fail_push=False, remote_matches=True):
    def handler(cmd):
        joined = " ".join(cmd)
        if cmd[:2] == ["git", "clone"]:
            if fail_clone_url and fail_clone_url in joined:
                return (1, "", "clone failed")
            branch = cmd[cmd.index("--branch") + 1] if "--branch" in cmd else "main"
            if fail_main_for and fail_main_for in joined and branch == "main":
                return (1, "", "Remote branch main not found")
            return (0, "", "")
        if cmd[:2] == ["git", "push"]:
            return (1, "", "push failed") if fail_push else (0, "", "")
        if cmd[:2] == ["git", "rev-parse"]:
            return (0, LOCAL_SHA + "\n", "")
        if cmd[:2] == ["git", "ls-remote"]:
            if not remote_matches:
                return (0, "", "")
            ref = cmd[3] if len(cmd) > 3 else "refs/heads/main"
            return (0, "%s\t%s\n" % (LOCAL_SHA, ref), "")
        if joined.startswith("gh repo view"):
            return (1, "", "not found")
        return (0, "", "")
    return handler


class TestDeleteGate(unittest.TestCase):
    def setUp(self):
        self.workdir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.workdir, ignore_errors=True)

    def run_once(self, handler, user_repos, org_repos=()):
        runner = FakeRunner(handler=handler)
        summary = run_all(live=True, tokens={"user": "u", "org": "o"},
                          user_repos=list(user_repos), org_repos=list(org_repos),
                          workdir=self.workdir, runner=runner, log=QUIET)
        return runner, summary

    def test_delete_is_skipped_when_verification_fails(self):
        runner, summary = self.run_once(make_handler(remote_matches=False), [repo(USER, "proj")])
        self.assertEqual(runner.deletes(), [])
        self.assertEqual(len(summary["failed"]), 1)
        self.assertIn("NOT deleted", summary["failed"][0]["detail"])

    def test_verify_requires_the_pushed_branch(self):
        url = "https://github.com/%s/proj-fork.git" % ORG
        self.assertFalse(verify_push("/tmp/unused", url, "main", "tok",
                                     FakeRunner(handler=make_handler(remote_matches=False))))
        self.assertTrue(verify_push("/tmp/unused", url, "main", "tok",
                                    FakeRunner(handler=make_handler())))

    def test_delete_runs_after_a_verified_push(self):
        runner, summary = self.run_once(make_handler(), [repo(USER, "proj")])
        self.assertEqual([call[3] for call in runner.deletes()], [USER + "/proj"])
        self.assertEqual(len(summary["done"]), 1)
        self.assertIn("delete:ok", summary["done"][0]["actions"])

    def test_delete_is_skipped_when_the_push_fails(self):
        runner, summary = self.run_once(make_handler(fail_push=True), [repo(USER, "proj")])
        self.assertEqual(runner.deletes(), [])
        self.assertEqual(len(summary["failed"]), 1)

    def test_delete_is_skipped_when_the_clone_fails(self):
        runner, summary = self.run_once(make_handler(fail_clone_url="proj"), [repo(USER, "proj")])
        self.assertEqual(runner.deletes(), [])
        self.assertEqual(len(summary["failed"]), 1)
        self.assertFalse(any(command.startswith("git push") for command in runner.commands()))

    def test_one_failing_repository_does_not_stop_the_run(self):
        runner, summary = self.run_once(make_handler(fail_clone_url="bad"),
                                        [repo(USER, "bad"), repo(USER, "good")])
        self.assertEqual(len(summary["failed"]), 1)
        self.assertEqual(len(summary["done"]), 1)
        self.assertEqual([call[3] for call in runner.deletes()], [USER + "/good"])

    def test_falls_back_to_the_default_branch_when_there_is_no_main(self):
        runner, summary = self.run_once(make_handler(fail_main_for="proj"),
                                        [repo(USER, "proj", default_branch="master")])
        self.assertTrue(any("refs/heads/master:refs/heads/master" in command for command in runner.commands()))
        self.assertEqual(len(summary["done"]), 1)
        self.assertIn("branch master", summary["done"][0]["detail"])


if __name__ == "__main__":
    unittest.main()
