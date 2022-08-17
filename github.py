from datetime import datetime
import os

import requests


class GitHub:
    def _create_headers(self):
        headers = {"Accept": "application/vnd.github.v3+json"}
        auth = (os.environ["GITHUB_USER"], os.environ["GITHUB_TOKEN"])
        return headers, auth

    def show_team(self, organization: str, team: str):
        headers, auth = self._create_headers()
        r = requests.get(
            f"https://api.github.com/orgs/{organization}/teams/{team}",
            headers=headers,
            auth=auth,
        )
        r.raise_for_status()
        return r.json()

    def list_repositories_for_team(self, url: str, page: int = 1):
        headers, auth = self._create_headers()
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": page}
        r = requests.get(
            url=url,
            headers=headers,
            auth=auth,
            params=params,
        )
        r.raise_for_status()
        return r.json()

    def list_issues_for_repository(
        self, organization: str, repository: str, since: datetime
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/issues"
        headers, auth = self._create_headers()
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": 1, "since": since}
        r = requests.get(
            url=url,
            headers=headers,
            auth=auth,
            params=params,
        )
        r.raise_for_status()
        return r.json()

    def list_pull_requests_for_repository(
        self, organization: str, repository: str, state="open"
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/pulls"
        headers, auth = self._create_headers()
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": 1, "state": state}
        r = requests.get(
            url=url,
            headers=headers,
            auth=auth,
            params=params,
        )
        r.raise_for_status()
        return r.json()

    def list_labels_for_repository(self, organization: str, repository: str):
        url = f"https://api.github.com/repos/{organization}/{repository}/labels"
        headers, auth = self._create_headers()
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": 1}
        r = requests.get(
            url=url,
            headers=headers,
            auth=auth,
            params=params,
        )
        r.raise_for_status()
        return r.json()

    def add_label_to_repository(
        self, organization: str, repository: str, label: str, color: str
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/labels"
        headers, auth = self._create_headers()
        data = {"name": label, "color": color}
        r = requests.post(
            url=url,
            headers=headers,
            auth=auth,
            json=data,
        )
        r.raise_for_status()
        return r.json()

    def delete_label_from_repository(
        self, organization: str, repository: str, label: str
    ):
        url = f"https://api.github.com/repos/{organization}/{repository}/labels/{label}"
        headers, auth = self._create_headers()
        r = requests.delete(
            url=url,
            headers=headers,
            auth=auth,
        )
        r.raise_for_status()
