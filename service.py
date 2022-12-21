from datetime import datetime, timedelta
import hashlib
from subprocess import CalledProcessError


class GithubOrganization:
    def __init__(self, github: object, organization: str) -> None:
        self.github = github
        self.organization = organization

    def _list_repositories_for_team_by_page(self, team):
        team_data = self.github.show_team(self.organization, team)
        url = team_data["repositories_url"]

        page = 1
        while results := self.github.list_repositories_for_team(url, page):
            yield from results
            page += 1

    def list_repositories_for_team(self, team):
        repositories = {}
        for repository in self._list_repositories_for_team_by_page(team):
            if not repository["archived"]:
                repositories[repository["name"]] = {
                    "description": repository["description"],
                }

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
        label_color = random_label_color(label)
        for repo in self.list_repositories_for_team(team).keys():
            try:
                self.github.add_label_to_repository(
                    self.organization, repo, label, label_color
                )
            except CalledProcessError as e:
                if "already_exists" in e.stdout.decode("utf-8"): continue
                raise e

    def delete_label_from_team(self, team, label):
        removed_from = []
        for repo in self.list_repositories_for_team(team).keys():
            try:
                self.github.delete_label_from_repository(self.organization, repo, label)
            except CalledProcessError:
                    continue
            else:
                removed_from.append(repo)
        return removed_from


def random_label_color(label_name: str):
    return hashlib.sha1(label_name.encode("utf-8")).hexdigest()[-6:]
