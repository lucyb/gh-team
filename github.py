import subprocess
from datetime import datetime
import json


class Client:
    def run(method, endpoint, fields):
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

    def get( endpoint, fields):
        return json.loads(Client.run("GET", endpoint, fields).stdout)

    def post(endpoint, fields):
        return json.loads(Client.run("POST", endpoint, fields).stdout)

    def delete(endpoint):
        Client.run("DELETE", endpoint, {})

class GitHub:
    def show_team(self, organization: str, team: str):
        endpoint = f"/orgs/{organization}/teams/{team}"
        return Client.get(endpoint, {})

    def list_repositories_for_team(self, url: str, page: int = 1):
        results_per_page = 100  # max allowed by API
        fields = {"per_page": results_per_page, "page": page}
        return Client.get(url, fields)

    def list_issues_for_repository(
        self, organization: str, repository: str, since: datetime
    ):
        endpoint = f"/repos/{organization}/{repository}/issues"
        results_per_page = 100  # max allowed by API
        since_str = since.strftime("%Y-%m-%dT%H:%M:%SZ")
        fields = {"per_page": results_per_page, "page": 1, "since": since_str}
        return Client.get(endpoint, fields)

    def list_pull_requests_for_repository(
        self, organization: str, repository: str, state="open"
    ):
        endpoint = f"/repos/{organization}/{repository}/pulls"
        results_per_page = 100  # max allowed by API
        fields = {"per_page": results_per_page, "page": 1, "state": state}
        return Client.get(endpoint, fields)

    def list_labels_for_repository(self, organization: str, repository: str):
        endpoint = f"/repos/{organization}/{repository}/labels"
        results_per_page = 100  # max allowed by API
        fields = {"per_page": results_per_page, "page": 1}
        return Client.get(endpoint, fields)

    def add_label_to_repository(
        self, organization: str, repository: str, label: str, color: str
    ):
        endpoint = f"/repos/{organization}/{repository}/labels"
        fields = {"name": label, "color": color}
        return Client.post(endpoint, fields)

    def delete_label_from_repository(
        self, organization: str, repository: str, label: str
    ):
        endpoint = f"/repos/{organization}/{repository}/labels/{label}"
        Client.delete(endpoint)
