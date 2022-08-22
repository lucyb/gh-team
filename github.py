from datetime import datetime
import os

import requests

session = requests.Session()
session.headers = {"Accept": "application/vnd.github.v3+json"}
session.auth = (os.environ["GITHUB_USER"], os.environ["GITHUB_TOKEN"])


class Client:
    def _get(self, url, params):
        r = session.get(
            url=url,
            params=params,
        )
        r.raise_for_status()
        return r.json()

    def _post(self, url, json_data):
        r = session.post(
            url=url,
            json=json_data,
        )
        r.raise_for_status()
        return r.json()

    def _delete(self, url):
        r = session.delete(
            url=url,
        )
        r.raise_for_status()

    def show_team(self, organization: str, team: str):
        url = f"https://api.github.com/orgs/{organization}/teams/{team}"
        return self._get(url, {})

    def list_repositories_for_team_by_page(self, url: str, page: int = 1):
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": page}
        return self._get(url, params)

    def list_repositories_for_team(self, organization: str, team: str):
        team_data = self.show_team(organization, team)
        url = team_data["repositories_url"]

        page = 1
        while results := self.list_repositories_for_team_by_page(url, page):
            yield from results
            page += 1

    def list_issues_for_repository(
        self, organization: str, repository: str, since: datetime
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/issues"
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": 1, "since": since}
        return self._get(url, params)

    def list_pull_requests_for_repository(
        self, organization: str, repository: str, state="open"
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/pulls"
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": 1, "state": state}
        return self._get(url, params)

    def list_labels_for_repository(self, organization: str, repository: str):
        url = f"https://api.github.com/repos/{organization}/{repository}/labels"
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": 1}
        return self._get(url, params)

    def add_label_to_repository(
        self, organization: str, repository: str, label: str, color: str
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/labels"
        data = {"name": label, "color": color}
        return self._post(url, data)

    def delete_label_from_repository(
        self, organization: str, repository: str, label: str
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/labels/{label}"
        self._delete(url)
