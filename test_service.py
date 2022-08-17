import json
import pytest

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

    def list_pull_requests_for_repository(self, organization, repo):
        with open("test_data/pull_requests.json") as json_file:
            return json.load(json_file)


@pytest.fixture()
def githubService():
    return service.GithubOrganization(GitHubStub(), organization="test-org")


def test_list_repositories_for_team_returns_names(githubService):
    output = githubService.list_repositories_for_team("octotest")

    assert "testrepo" in output


def test_list_issues_for_repository_returns_expected_issue(githubService):
    output = githubService.list_issues_for_repository("octotest")

    assert 2030 in output
    assert "Test issue: Finalise Release when complete" in output[2030]["title"]
    assert (
        "https://github.com/opensafely-core/job-server/issues/2030"
        in output[2030]["url"]
    )
    assert "bloodearnest" in output[2030]["author"]


def test_list_pull_requests_for_repository_returns_expected_pr(githubService):
    output = githubService.list_pull_requests_for_repository("octotest")

    assert 2033 in output
    assert "Add ReleaseFile.mtime" in output[2033]["title"]
    assert (
        "https://github.com/opensafely-core/job-server/pull/2033" in output[2033]["url"]
    )
    assert "ghickman" in output[2033]["author"]
