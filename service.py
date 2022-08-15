class GithubOrganization:
    def __init__(self, github: object, organization: str) -> None:
        self.github = github
        self.organization = organization

    def list_repositories_for_team(self, team, created_since=30):
        repositories = {}
        page = 1
        team = self.github.show_team(self.organization, team)
        repos_url = team["repositories_url"]
        results = self.github.list_repositories_for_team(repos_url, page)
        while results:
            for repository in results:
                repositories[repository["name"]] = {
                    "description": repository["description"],
                    "issues_url": repository["issues_url"],
                }
            page += 1
            results = self.github.list_repositories_for_team(repos_url, page)

        return repositories
