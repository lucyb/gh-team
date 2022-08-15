import json
import unittest

import service


class GitHubStub:
    def show_team(self, organization, team):
        with open("test_data/team.json") as json_file:
            return json.load(json_file)

    def list_repositories_for_team(self, url, page):
        if page > 1:
            return []
        with open("test_data/team_repositories.json") as json_file:
            return json.load(json_file)


class TestGithubOrganization(unittest.TestCase):
    def setUp(self):
        self.GithubOrganisation = service.GithubOrganization(
            GitHubStub(), organization="test-org"
        )

    def test_list_repositories_for_team_returns_names(self):
        team = "pipeline-team"

        output = self.GithubOrganisation.list_repositories_for_team(team)

        self.assertIn(".github", output)


if __name__ == "__main__":
    unittest.main()
