import json

from github import GitHub

class ClientStub():
    def __init__(self, test_data):
        self.test_data = test_data

    def get(self, endpoint, fields):
        with open(self.test_data) as json_file:
            return json.load(json_file)



def test_show_team_returns_name():
    github = GitHub()
    github.client = ClientStub("test_data/team.json")
    
    output = github.show_team("test-org", "octotest")

    assert "https://api.github.com/organizations/77844139/team/6182463/repos" == output["repositories_url"]


def test_list_repositories_for_team_returns_repo_name():
    github = GitHub()
    github.client = ClientStub("test_data/team_repositories.json")
    
    output = github.list_repositories_for_team("https://", 1)

    assert "testrepo" == output[0]["name"]
    assert "this is a test repo" == output[0]["description"]