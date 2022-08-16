import unittest

import cli


class TestCli(unittest.TestCase):
    def test_main_returns_organization_name(self):
        expected_output = "Organization: opensafely-core"
        self.assertIn(expected_output, cli.main("opensafely-core", "pipeline-team"))

    def test_main_returns_number_of_repositories(self):
        expected_output = "23 repositories in total"
        self.assertIn(expected_output, cli.main("opensafely-core", "pipeline-team"))

    def test_main_returns_repository_name(self):
        expected_output = "job-runner"
        self.assertIn(expected_output, cli.main("opensafely-core", "pipeline-team"))

    def test_main_doesnt_return_repository_name_for_different_team(self):
        expected_output = "cohort-extractor"
        self.assertNotIn(expected_output, cli.main("opensafely-core", "pipeline-team"))

    def test_main_shows_issues_for_repository(self):
        expected_output = "Issue #"
        self.assertIn(expected_output, cli.main("opensafely-core", "pipeline-team"))


if __name__ == "__main__":
    unittest.main()
