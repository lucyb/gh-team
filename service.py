from datetime import datetime, timedelta
import random
from requests import HTTPError


class GithubOrganization:
    def __init__(self, github: object, organization: str) -> None:
        self.github = github
        self.organization = organization

    def list_repositories_for_team(self, team):
        repositories = {}
        page = 1
        team = self.github.show_team(self.organization, team)
        repos_url = team["repositories_url"]
        results = self.github.list_repositories_for_team(repos_url, page)
        while results:
            for repository in results:
                if not repository["archived"]:
                    repositories[repository["name"]] = {
                        "description": repository["description"],
                    }
            page += 1
            results = self.github.list_repositories_for_team(repos_url, page)

        return repositories

    def list_issues_for_repository(self, repository, since_days=30):
        since = datetime.now() - timedelta(days=since_days)
        issues = self.github.list_issues_for_repository(
            self.organization, repository, since
        )
        results = {}
        for issue in issues:
            # The API returns all changed issues, but we only want newly created ones
            # The API also returns PRs as issues, so we ignore those
            if (
                datetime.strptime(issue["created_at"], "%Y-%m-%dT%H:%M:%SZ") >= since
                and "pull_request" not in issue
            ):
                results[issue["number"]] = {
                    "title": issue["title"],
                    "created": issue["created_at"],
                    "author": issue["user"]["login"],
                    "url": issue["html_url"],
                }
        return results

    def list_pull_requests_for_repository(self, repository, ignore_dependabot=True):
        pull_requests = self.github.list_pull_requests_for_repository(
            self.organization, repository
        )
        results = {}
        for pr in pull_requests:
            if ignore_dependabot and pr["user"]["login"] == "dependabot[bot]":
                continue
            results[pr["number"]] = {
                "title": pr["title"],
                "created": pr["created_at"],
                "author": pr["user"]["login"],
                "url": pr["html_url"],
            }
        return results

    def oldest_pull_request_age(self, pull_requests):
        oldest_pr = pull_requests[list(pull_requests)[-1]]
        created_at = datetime.strptime(oldest_pr["created"], "%Y-%m-%dT%H:%M:%SZ")
        return datetime.now() - created_at

    def list_labels_for_team(self, team):
        labels = set()
        for repo in self.list_repositories_for_team(team).keys():
            result = self.github.list_labels_for_repository(self.organization, repo)
            labels.update(r["name"] for r in result)
        return labels

    def add_label_to_team(self, team, label):
        label_color = random_color()
        for repo in self.list_repositories_for_team(team).keys():
            self.github.add_label_to_repository(
                self.organization, repo, label, label_color
            )

    def delete_label_from_team(self, team, label):
        removed_from = []
        for repo in self.list_repositories_for_team(team).keys():
            try:
                self.github.delete_label_from_repository(self.organization, repo, label)
            except HTTPError as e:
                if e.response.status_code == 404:
                    continue
            else:
                removed_from.append(repo)
        return removed_from


def random_color():
    r = lambda: random.randint(0, 255)
    return "{:02x}{:02x}{:02x}".format(r(), r(), r())
