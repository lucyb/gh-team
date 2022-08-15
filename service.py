from collections import defaultdict


class GithubOrganization:
    def __init__(self, github: object, organization: str) -> None:
        self.github = github
        self.organization = organization
        self.repositories = self.list_repositories()

    def list_repositories(self):
        repositories = {}
        page = 1
        results = self.github.list_repositories(self.organization, page)
        while results:
            for repository in results:
                repositories[repository["name"]] = []
            page += 1
            results = self.github.list_repositories(self.organization, page)

        return repositories

    def num_repositories(self):
        return len(self.repositories.keys())
