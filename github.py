import subprocess
from datetime import datetime
import json


class Client:
    def _run(self, method, endpoint, fields):
        cmd = [
            "gh",
            "api",
            f"-X{method}",
            "-H",
            "Accept: application/vnd.github+json",
            endpoint,
        ]
        for name, value in fields.items():
            cmd += ["-f", f"{name}={value}"]

        return subprocess.run(
            cmd,
            capture_output=True,
            check=True,
        )

    def _get(self, endpoint, fields):
        return json.loads(self._run("GET", endpoint, fields).stdout)

    def _post(self, endpoint, fields):
        return json.loads(self._run("POST", endpoint, fields).stdout)

    def _delete(self, endpoint):
        self._run("DELETE", endpoint, {})

    def show_team(self, organization: str, team: str):
        endpoint = f"/orgs/{organization}/teams/{team}"
        return self._get(endpoint, {})

    def list_repositories_for_team(self, url: str, page: int = 1):
        results_per_page = 100  # max allowed by API
        fields = {"per_page": results_per_page, "page": page}
        return self._get(url, fields)

    def list_issues_for_repository(
        self, organization: str, repository: str, since: datetime
    ):
        endpoint = f"/repos/{organization}/{repository}/issues"
        results_per_page = 100  # max allowed by API
        since_str = since.strftime("%Y-%m-%dT%H:%M:%SZ")
        fields = {"per_page": results_per_page, "page": 1, "since": since_str}
        return self._get(endpoint, fields)

    def list_pull_requests_for_repository(
        self, organization: str, repository: str, state="open"
    ):
        endpoint = f"/repos/{organization}/{repository}/pulls"
        results_per_page = 100  # max allowed by API
        fields = {"per_page": results_per_page, "page": 1, "state": state}
        return self._get(endpoint, fields)

    def list_labels_for_repository(self, organization: str, repository: str):
        endpoint = f"/repos/{organization}/{repository}/labels"
        results_per_page = 100  # max allowed by API
        fields = {"per_page": results_per_page, "page": 1}
        return self._get(endpoint, fields)

    def add_label_to_repository(
        self, organization: str, repository: str, label: str, color: str
    ):
        endpoint = f"/repos/{organization}/{repository}/labels"
        fields = {"name": label, "color": color}
        return self._post(endpoint, fields)

    def delete_label_from_repository(
        self, organization: str, repository: str, label: str
    ):
        endpoint = f"/repos/{organization}/{repository}/labels/{label}"
        self._delete(endpoint)
