"""Check the summaries and exit codes without contacting GitHub."""

import unittest
from io import StringIO
from unittest.mock import patch

import fetch_prs
import repo_info


PR = {
    "number": 2, "title": "Example", "state": "open",
    "created_at": "2026-01-01T00:00:00Z", "html_url": "https://example.org/2",
}
REPO = {
    "name": "Example", "owner": {"login": "alice"}, "language": None,
    "stargazers_count": 0, "forks_count": 0, "open_issues_count": 0,
    "private": False, "html_url": "https://example.org",
}


class SummaryTests(unittest.TestCase):
    def run_summary(self, module, data, expected_code):
        with patch.object(module, "get_json", return_value=data):
            with patch("sys.stdout", new_callable=StringIO) as output:
                self.assertEqual(module.main(), expected_code)
                return output.getvalue()

    def test_failed_requests(self):
        for module in (repo_info, fetch_prs):
            self.assertEqual(self.run_summary(module, None, 1), "")

    def test_repository_without_language(self):
        output = self.run_summary(repo_info, REPO, 0)
        self.assertIn("Language: Unknown", output)
        self.assertIn("Owner: alice", output)

    def test_invalid_repository(self):
        for data in ({}, [], dict(REPO, owner=None), dict(REPO, private="false")):
            with self.subTest(data=data):
                self.assertIn("Error:", self.run_summary(repo_info, data, 1))

    def test_empty_list(self):
        self.assertIn("No matching", self.run_summary(fetch_prs, [], 0))

    def test_missing_authors(self):
        prs = [PR, dict(PR, user=None), dict(PR, user={"login": "alice"})]
        output = self.run_summary(fetch_prs, prs, 0)
        self.assertEqual(output.count("Author: Unknown"), 2)
        self.assertIn("Author: alice", output)

    def test_invalid_pr_data_never_prints_partial_summary(self):
        for data in ({}, [None], [PR, {}], [dict(PR, user="invalid")]):
            with self.subTest(data=data):
                output = self.run_summary(fetch_prs, data, 1)
                self.assertIn("Error:", output)
                self.assertNotIn("Total PRs", output)
