"""Safety gate: with live=False (the default, and always for the schedule)
nothing is mutated; credentials never reach argv; duplicates are reported."""

import shutil
import tempfile
import unittest

try:
    from scripts.privatize_forks import list_forks, run_all, run_exit_code
    from tests.support import FakeRunner
except ImportError:  # tests/ as the top-level directory
    from privatize_forks import list_forks, run_all, run_exit_code
    from support import FakeRunner

USER = "svetozar-skalper"
ORG = "svetozar-skalper-corporation"

LOCAL_SHA = "aaa111"
REMOTE_OK = "aaa111\trefs/heads/main\n"

QUIET = lambda message: None  # noqa: E731 - keep the test output readable


def repo(owner, name):
    return {"name": name, "full_name": "%s/%s" % (owner, name), "owner": owner,
            "default_branch": "main", "parent": None}


def permissive_handler(cmd):
    joined = " ".join(cmd)
    if cmd[:2] == ["git", "rev-parse"]:
        return (0, LOCAL_SHA + "\n", "")
    if cmd[:2] == ["git", "ls-remote"]:
        return (0, REMOTE_OK, "")
    if joined.startswith("gh repo view"):
        return (1, "", "not found")
    return (0, "", "")


class TestLiveGate(unittest.TestCase):
    def setUp(self):
        self.workdir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.workdir, ignore_errors=True)

    def test_dry_run_executes_no_command_at_all(self):
        runner = FakeRunner()
        summary = run_all(live=False, tokens={"user": "u", "org": "o"},
                          user_repos=[repo(USER, "proj")], org_repos=[repo(ORG, "proj")],
                          workdir=self.workdir, runner=runner, log=QUIET)
        self.assertEqual(runner.calls, [])
        self.assertEqual(len(summary["planned"]), 1)
        self.assertEqual(summary["done"], [])
        self.assertEqual(summary["failed"], [])

    def test_dry_run_plan_names_the_branch_the_target_and_the_delete(self):
        runner = FakeRunner()
        lines = []
        run_all(live=False, tokens={"user": "u", "org": "o"},
                user_repos=[repo(USER, "solo")], org_repos=[],
                workdir=self.workdir, runner=runner, log=lines.append)
        plan = "\n".join(lines)
        self.assertIn("PLAN %s/solo -> %s/solo-fork" % (USER, ORG), plan)
        self.assertIn("push branch main only", plan)
        self.assertIn("delete the original fork %s/solo" % USER, plan)

    def test_dry_run_prefers_the_organization_copy_and_reports_the_superseded_one(self):
        runner = FakeRunner()
        lines = []
        summary = run_all(live=False, tokens={"user": "u", "org": "o"},
                          user_repos=[repo(USER, "proj")], org_repos=[repo(ORG, "proj")],
                          workdir=self.workdir, runner=runner, log=lines.append)
        plan = "\n".join(lines)
        self.assertIn("PLAN %s/proj ->" % ORG, plan)
        self.assertIn("duplicate across owners", plan)
        self.assertEqual([item["source"] for item in summary["superseded"]], [USER + "/proj"])

    def test_dry_run_over_many_repositories_still_mutates_nothing(self):
        runner = FakeRunner()
        summary = run_all(live=False, tokens={"user": "u", "org": "o"},
                          user_repos=[repo(USER, "a"), repo(USER, "b")],
                          org_repos=[repo(ORG, "c")],
                          workdir=self.workdir, runner=runner, log=QUIET)
        self.assertEqual(runner.mutating(), [])
        self.assertEqual(len(summary["planned"]), 3)

    def test_only_the_main_branch_is_cloned_and_pushed(self):
        runner = FakeRunner(handler=permissive_handler)
        run_all(live=True, tokens={"user": "u", "org": "o"},
                user_repos=[repo(USER, "proj")], org_repos=[],
                workdir=self.workdir, runner=runner, log=QUIET)
        commands = runner.commands()
        self.assertTrue(any("git clone --quiet --single-branch --branch main" in command for command in commands))
        self.assertTrue(any("refs/heads/main:refs/heads/main" in command for command in commands))
        self.assertFalse(any("--tags" in command or "--mirror" in command or "--all" in command for command in commands))

    def test_live_run_does_clone_push_and_delete(self):
        runner = FakeRunner(handler=permissive_handler)
        summary = run_all(live=True, tokens={"user": "u", "org": "o"},
                          user_repos=[repo(USER, "proj")], org_repos=[],
                          workdir=self.workdir, runner=runner, log=QUIET)
        self.assertEqual(len(summary["done"]), 1)
        self.assertEqual(len(runner.deletes()), 1)

    def test_no_token_ever_reaches_argv(self):
        runner = FakeRunner(handler=permissive_handler)
        run_all(live=True, tokens={"user": "USER-TOKEN-xyz", "org": "ORG-TOKEN-xyz"},
                user_repos=[repo(USER, "proj")], org_repos=[],
                workdir=self.workdir, runner=runner, log=QUIET)
        for call in runner.calls:
            argv = " ".join(call["cmd"])
            self.assertNotIn("USER-TOKEN-xyz", argv)
            self.assertNotIn("ORG-TOKEN-xyz", argv)
        git_calls = [call for call in runner.calls if call["cmd"][0] == "git"]
        self.assertTrue(git_calls)
        self.assertIn("GH_TOKEN", git_calls[0]["env"])

    def test_exit_code_flags_a_live_failure_but_not_a_dry_run(self):
        self.assertEqual(run_exit_code(True, {"failed": [{"source": "x"}]}), 1)
        self.assertEqual(run_exit_code(True, {"failed": []}), 0)
        self.assertEqual(run_exit_code(False, {"failed": [{"source": "x"}]}), 0)
        self.assertEqual(run_exit_code(False, {"notes": ["could not list org"]}), 1)


class TestListing(unittest.TestCase):
    def test_list_forks_parses_one_json_object_per_line(self):
        payload = (
            '{"name":"a","full_name":"%s/a","owner":"%s","default_branch":"main","parent":null}\n'
            "\n"
            '{"name":"b","full_name":"%s/b","owner":"%s","default_branch":"main","parent":"up/b"}\n'
        ) % (USER, USER, USER, USER)

        def handler(cmd):
            self.assertEqual(cmd[:2], ["gh", "api"])
            return (0, payload, "")

        forks = list_forks(USER, "token", FakeRunner(handler=handler))
        self.assertEqual([fork["name"] for fork in forks], ["a", "b"])

    def test_list_forks_raises_with_the_command_output(self):
        def handler(cmd):
            return (1, "", "HTTP 404: installation not found")

        with self.assertRaises(RuntimeError) as caught:
            list_forks(USER, "token", FakeRunner(handler=handler))
        self.assertIn("installation not found", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
