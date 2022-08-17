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

    def list_issues_for_repository(self, organization, repo, since):
        with open("test_data/issues.json") as json_file:
            return json.load(json_file)


class TestGithubOrganization(unittest.TestCase):
    def setUp(self):
        self.GithubOrganisation = service.GithubOrganization(
            GitHubStub(), organization="test-org"
        )

    def test_list_repositories_for_team_returns_names(self):
        team = "octotest"

        output = self.GithubOrganisation.list_repositories_for_team(team)

        self.assertIn("testrepo", output)

    def test_list_issues_for_repository_returns_expected_issue(self):
        output = self.GithubOrganisation.list_issues_for_repository("octotest")

        self.assertIn(2030, output)
        self.assertIn(
            "Test issue: Finalise Release when complete", output[2030]["title"]
        )
        self.assertIn(
            "https://github.com/opensafely-core/job-server/issues/2030",
            output[2030]["url"],
        )


if __name__ == "__main__":
    unittest.main()
