import json
import unittest
from github import GitHub

import service


class GitHubStub:
    def list_repositories(self, organization, page=1):
        if page > 1:
            return []
        with open("test_data/repositories.json") as json_file:
            return json.load(json_file)


class TestGithubOrganization(unittest.TestCase):
    def setUp(self):
        self.GithubOrganisation = service.GithubOrganization(
            GitHubStub(), organization="test-org"
        )

    def test_list_repositories_has_repository_name(self):
        output = self.GithubOrganisation.list_repositories()
        self.assertIn("Hello-World", output)

    def test_num_repositories_returns_correct_count(self):
        output = self.GithubOrganisation.num_repositories()
        self.assertEqual(2, output)


if __name__ == "__main__":
    unittest.main()
