import unittest

import cli


class TestCli(unittest.TestCase):
    def test_main_returns_organization_name(self):
        expected_output = "Organization: octo-org"
        self.assertIn(expected_output, cli.main("octo-org"))

    def test_main_returns_number_of_repositories(self):
        expected_output = "1 repositories in total"
        self.assertIn(expected_output, cli.main("octo-org"))


if __name__ == "__main__":
    unittest.main()
