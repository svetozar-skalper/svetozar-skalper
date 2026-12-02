"""Safety gate: with live=False (the default, and always for the schedule)
nothing is mutated — not one clone, push, create or delete."""

import shutil
import tempfile
import unittest

try:
    from scripts.privatize_forks import run_all
    from tests.support import FakeRunner
except ImportError:  # tests/ as the top-level directory
    from privatize_forks import run_all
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

    def test_dry_run_prefers_the_organization_copy_of_a_duplicate(self):
        runner = FakeRunner()
        lines = []
        run_all(live=False, tokens={"user": "u", "org": "o"},
                user_repos=[repo(USER, "proj")], org_repos=[repo(ORG, "proj")],
                workdir=self.workdir, runner=runner, log=lines.append)
        plan = "\n".join(lines)
        self.assertIn("PLAN %s/proj ->" % ORG, plan)
        self.assertIn("duplicate across owners", plan)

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
        commands = runner.commands()
        self.assertTrue(any(command.startswith("git clone") for command in commands))
        self.assertTrue(any(command.startswith("git push") for command in commands))
        self.assertEqual(len(summary["done"]), 1)
        self.assertEqual(len(runner.deletes()), 1)


if __name__ == "__main__":
    unittest.main()
