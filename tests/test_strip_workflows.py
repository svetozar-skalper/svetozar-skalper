"""Upstream CI never reaches the private copy: workflows are removed from the
clone before the repository is created and pushed, and Actions is switched off
on the new repository."""

import os
import shutil
import tempfile
import unittest

try:
    from scripts.privatize_forks import run_all, strip_workflows
    from tests.support import FakeRunner
except ImportError:  # tests/ as the top-level directory
    from privatize_forks import run_all, strip_workflows
    from support import FakeRunner

USER = "svetozar-skalper"
LOCAL_SHA = "aaa111"
QUIET = lambda message: None  # noqa: E731


def make_handler(workdir, *, with_workflows=True, fail_rm=False, fail_commit=None):
    def handler(cmd):
        if cmd[:2] == ["git", "clone"]:
            if with_workflows:
                os.makedirs(os.path.join(cmd[-1], ".github", "workflows"), exist_ok=True)
            return (0, "", "")
        if "rm" in cmd and cmd[:3] == ["git", "-C", cmd[2]]:
            return (1, "", "rm failed") if fail_rm else (0, "", "")
        if "commit" in cmd:
            return fail_commit if fail_commit else (0, "", "")
        if cmd[:2] == ["git", "rev-parse"]:
            return (0, LOCAL_SHA + "\n", "")
        if cmd[:2] == ["git", "ls-remote"]:
            ref = cmd[3] if len(cmd) > 3 else "refs/heads/main"
            return (0, "%s\t%s\n" % (LOCAL_SHA, ref), "")
        if " ".join(cmd).startswith("gh repo view"):
            return (1, "", "not found")
        return (0, "", "")
    return handler


def index_of(commands, needle):
    for position, command in enumerate(commands):
        if needle in command:
            return position
    raise AssertionError("%r not found in %r" % (needle, commands))


class TestStripWorkflows(unittest.TestCase):
    def setUp(self):
        self.workdir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.workdir, ignore_errors=True)

    def run_once(self, **kwargs):
        runner = FakeRunner(handler=make_handler(self.workdir, **kwargs))
        repo = {"name": "proj", "full_name": USER + "/proj", "owner": USER, "default_branch": "main", "parent": None}
        summary = run_all(live=True, tokens={"user": "u", "org": "o"}, user_repos=[repo], org_repos=[],
                          workdir=self.workdir, runner=runner, log=QUIET)
        return runner, summary

    def test_strip_runs_after_clone_and_before_create_and_push(self):
        runner, summary = self.run_once()
        commands = runner.commands()
        rm = index_of(commands, "rm -r -q --ignore-unmatch .github/workflows")
        self.assertLess(index_of(commands, "git clone"), rm)
        self.assertLess(index_of(commands, "commit -q -m chore: drop upstream CI workflows"), index_of(commands, "gh repo create"))
        self.assertLess(rm, index_of(commands, "gh repo create"))
        self.assertLess(rm, index_of(commands, "git push"))
        self.assertEqual(len(summary["done"]), 1)

    def test_strip_failure_aborts_before_create_push_and_delete(self):
        runner, summary = self.run_once(fail_rm=True)
        commands = runner.commands()
        self.assertFalse(any("gh repo create" in c or c.startswith("git push") for c in commands))
        self.assertEqual(runner.deletes(), [])
        self.assertEqual(len(summary["failed"]), 1)
        self.assertIn("strip:failed", summary["failed"][0]["actions"])

    def test_commit_failure_aborts(self):
        runner, summary = self.run_once(fail_commit=(1, "", "fatal: unable to auto-detect"))
        self.assertFalse(any("gh repo create" in c for c in runner.commands()))
        self.assertIn("strip:failed", summary["failed"][0]["actions"])

    def test_commit_with_nothing_to_commit_is_success(self):
        runner, summary = self.run_once(fail_commit=(1, "nothing to commit, working tree clean", ""))
        self.assertEqual(len(summary["done"]), 1)

    def test_no_workflows_directory_continues_without_git_rm(self):
        runner, summary = self.run_once(with_workflows=False)
        commands = runner.commands()
        self.assertFalse(any(" rm " in c or " commit " in c for c in commands))
        self.assertTrue(any("gh repo create" in c for c in commands))
        self.assertEqual(len(summary["done"]), 1)
        self.assertIn("strip:ok(none)", summary["done"][0]["actions"])

    def test_helper_reports_none_for_a_missing_directory(self):
        runner = FakeRunner()
        self.assertEqual(strip_workflows(self.workdir, "main", "tok", runner), (True, "none"))
        self.assertEqual(runner.calls, [])

    def test_actions_are_disabled_after_create(self):
        runner, summary = self.run_once()
        commands = runner.commands()
        put = index_of(commands, "gh api -X PUT /repos/svetozar-skalper-corporation/proj-fork/actions/permissions -F enabled=false")
        self.assertGreater(put, index_of(commands, "gh repo create"))
        self.assertIn("actions_off:ok", summary["done"][0]["actions"])

    def test_actions_off_failure_is_not_fatal(self):
        base = make_handler(self.workdir)

        def handler(cmd):
            return (1, "", "forbidden") if "actions/permissions" in " ".join(cmd) else base(cmd)
        runner = FakeRunner(handler=handler)
        repo = {"name": "proj", "full_name": USER + "/proj", "owner": USER, "default_branch": "main", "parent": None}
        summary = run_all(live=True, tokens={"user": "u", "org": "o"}, user_repos=[repo], org_repos=[],
                          workdir=self.workdir, runner=runner, log=QUIET)
        self.assertEqual(len(summary["done"]), 1)
        self.assertIn("actions_off:failed(forbidden)", summary["done"][0]["actions"])


if __name__ == "__main__":
    unittest.main()
