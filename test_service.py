import json
import pytest

import service


class GitHubStub:
    def show_team(self, organization, team):
        with open("test_data/team.json") as json_file:
            return json.load(json_file)

    def list_repositories_for_team(self, url, page=1):
        if page > 1:
            return None
        with open("test_data/team_repositories.json") as json_file:
            return json.load(json_file)

    def list_issues_for_repository(self, organization, repo, since):
        with open("test_data/issues.json") as json_file:
            return json.load(json_file)

    def list_pull_requests_for_repository(self, organization, repo):
        with open("test_data/pull_requests.json") as json_file:
            return json.load(json_file)

    def list_labels_for_repository(self, organization, repo):
        with open("test_data/repo_labels.json") as json_file:
            return json.load(json_file)

    def delete_label_from_repository(self, organization, repo, label):
        pass


@pytest.fixture()
def githubService():
    return service.GithubOrganization(GitHubStub(), organization="test-org")


def test_list_repositories_for_team_returns_names(githubService):
    output = githubService.list_repositories_for_team("octotest")

    assert "testrepo" in output


def test_list_repositories_for_team_doesnt_return_archived_issue(githubService):
    output = githubService.list_repositories_for_team("octotest")

    assert "archivedrepo" not in output


def test_list_issues_for_repository_returns_expected_issue(githubService):
    output = githubService.list_issues_for_repository("octotest", since_days=3650)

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


@pytest.mark.freeze_time("2021-06-21")
def test_oldest_pull_request_age_returns_age_of_last_pr(githubService):
    pr_one = {"created": "2021-05-24T16:25:40Z"}
    pr_two = {"created": "2021-03-18T12:13:29Z"}
    pull_requests = {"one": pr_one, "two": pr_two}

    result = githubService.oldest_pull_request_age(pull_requests)

    assert result.days == 94


def test_list_labels_for_team(githubService):
    expected = {"one", "two", "three"}

    assert expected == githubService.list_labels_for_team("octotest")


def test_delete_label_from_team(githubService):
    result = githubService.delete_label_from_team("octotest", "label_name")

    assert "testrepo" in result
    assert "archivedrepo" not in result


def test_random_label_color_returned_for_name_deterministically():
    color = service.random_label_color("testlabel")

    assert len(color) == 6
    assert color == service.random_label_color("testlabel")


def test_random_label_color_returns_unique_color():
    color = service.random_label_color("testlabel")

    assert len(color) == 6
    assert color != service.random_label_color("anothertestlabel")
