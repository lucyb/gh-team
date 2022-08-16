import unittest

import cli


class TestCli(unittest.TestCase):
    def test_main_returns_organization_name(self):
        expected_output = "Organization: opensafely-core"
        self.assertIn(expected_output, cli.main("opensafely-core", "pipeline-team"))

    def test_main_returns_number_of_repositories(self):
        expected_output = "50 repositories in total"
        self.assertIn(expected_output, cli.main("opensafely-core", "pipeline-team"))


if __name__ == "__main__":
    unittest.main()
