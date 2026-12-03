"""IGNORE_FORKS: a fork whose repository name is listed there is left untouched;
every other fork is still privatized."""

import os
import unittest

try:
    from scripts.privatize_forks import IGNORE_FORKS, ignored_names, run_all
    from tests.support import FakeRunner
except ImportError:  # tests/ as the top-level directory
    from privatize_forks import IGNORE_FORKS, ignored_names, run_all
    from support import FakeRunner

USER = "svetozar-skalper"
ORG = "svetozar-skalper-corporation"

QUIET = lambda message: None  # noqa: E731 - keep the test output readable


def repo(owner, name):
    return {"name": name, "full_name": "%s/%s" % (owner, name), "owner": owner,
            "default_branch": "main", "parent": None}


class TestIgnoredNames(unittest.TestCase):
    def tearDown(self):
        os.environ.pop("IGNORE_FORKS", None)

    def test_default_list_used_when_env_unset(self):
        os.environ.pop("IGNORE_FORKS", None)
        self.assertEqual(ignored_names(), set(IGNORE_FORKS))
        self.assertIn("api-docs", IGNORE_FORKS)

    def test_env_overrides_the_default(self):
        os.environ["IGNORE_FORKS"] = "one, two  three"
        self.assertEqual(ignored_names(), {"one", "two", "three"})

    def test_blank_env_falls_back_to_the_default(self):
        os.environ["IGNORE_FORKS"] = "   "
        self.assertEqual(ignored_names(), set(IGNORE_FORKS))


class TestRunAllLeavesIgnoredForksAlone(unittest.TestCase):
    def tearDown(self):
        os.environ.pop("IGNORE_FORKS", None)

    def test_ignored_fork_is_skipped_and_untouched(self):
        os.environ.pop("IGNORE_FORKS", None)
        runner = FakeRunner()
        summary = run_all(live=True, tokens={"user": "t", "org": "t"},
                          user_repos=[repo(USER, "api-docs")], org_repos=[],
                          workdir="/tmp/ignore-test", runner=runner, log=QUIET)
        self.assertEqual(runner.commands(), [])
        self.assertEqual([item["source"] for item in summary["skipped"]], [USER + "/api-docs"])
        self.assertEqual(summary["done"], [])
        self.assertEqual(summary["failed"], [])

    def test_non_ignored_fork_is_still_processed(self):
        os.environ.pop("IGNORE_FORKS", None)
        runner = FakeRunner()
        summary = run_all(live=True, tokens={"user": "t", "org": "t"},
                          user_repos=[repo(USER, "something-else")], org_repos=[],
                          workdir="/tmp/ignore-test", runner=runner, log=QUIET)
        self.assertEqual(summary["skipped"], [])
        self.assertTrue(runner.commands())


if __name__ == "__main__":
    unittest.main()
