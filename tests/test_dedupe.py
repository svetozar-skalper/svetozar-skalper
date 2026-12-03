"""Selection rules: dedupe by repository name across the two owners, and the
organization copy wins when a name is duplicated."""

import unittest

try:
    from scripts.privatize_forks import select_forks, superseded_duplicates
except ImportError:  # tests/ as the top-level directory
    from privatize_forks import select_forks, superseded_duplicates

USER = "svetozar-skalper"
ORG = "svetozar-skalper-corporation"


def repo(owner, name):
    return {"name": name, "full_name": "%s/%s" % (owner, name), "owner": owner,
            "default_branch": "main", "parent": None}


class TestSelectForks(unittest.TestCase):
    def test_organization_copy_wins_when_duplicated(self):
        chosen = select_forks([repo(USER, "proj")], [repo(ORG, "proj")])
        self.assertEqual([entry["full_name"] for entry in chosen], [ORG + "/proj"])

    def test_one_entry_per_repository_name(self):
        chosen = select_forks([repo(USER, "proj")], [repo(ORG, "proj")])
        self.assertEqual(len(chosen), 1)

    def test_personal_copy_kept_when_there_is_no_duplicate(self):
        chosen = select_forks([repo(USER, "solo")], [])
        self.assertEqual([entry["full_name"] for entry in chosen], [USER + "/solo"])

    def test_organization_copy_kept_when_there_is_no_duplicate(self):
        chosen = select_forks([], [repo(ORG, "solo")])
        self.assertEqual([entry["full_name"] for entry in chosen], [ORG + "/solo"])

    def test_distinct_names_are_all_kept_in_stable_order(self):
        chosen = select_forks([repo(USER, "a"), repo(USER, "c")], [repo(ORG, "b")])
        self.assertEqual([entry["name"] for entry in chosen], ["a", "c", "b"])

    def test_duplicate_order_does_not_matter(self):
        chosen = select_forks([repo(ORG, "proj"), repo(USER, "other")], [repo(USER, "proj")])
        by_name = {entry["name"]: entry["full_name"] for entry in chosen}
        self.assertEqual(by_name["proj"], ORG + "/proj")
        self.assertEqual(by_name["other"], USER + "/other")

    def test_empty_inputs(self):
        self.assertEqual(select_forks([], []), [])


class TestSupersededDuplicates(unittest.TestCase):
    def test_the_losing_copy_is_reported_and_left_alone(self):
        user = [repo(USER, "proj")]
        org = [repo(ORG, "proj")]
        losers = superseded_duplicates(user, org, select_forks(user, org))
        self.assertEqual([item["source"] for item in losers], [USER + "/proj"])
        self.assertIn(ORG + "/proj", losers[0]["detail"])

    def test_no_duplicates_means_nothing_is_superseded(self):
        user = [repo(USER, "a")]
        org = [repo(ORG, "b")]
        self.assertEqual(superseded_duplicates(user, org, select_forks(user, org)), [])


if __name__ == "__main__":
    unittest.main()
