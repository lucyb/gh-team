import argparse


import service
from github import GitHub


def parse_arguments():
    parser = argparse.ArgumentParser(description="List repos for a team")
    parser.add_argument("organization", type=str, help="organization name")
    parser.add_argument("team", type=str, help="team name")
    args = parser.parse_args()
    return args


def main(organization: str, team: str):
    githubOrganization = service.GithubOrganization(GitHub(), organization)
    repos = githubOrganization.list_repositories_for_team(team)

    result = f"""
    Organization: {organization}
    Team: {team}
    {len(repos)} repositories in total

"""
    for repo, desc in repos.items():
        result += f"    {repo}: {desc['description']}\n"
        issues = githubOrganization.list_issues_for_repository(repo)
        for number, issue in issues.items():
            result += (
                f"    Issue #{number}: {issue['title']} (Created {issue['created']} by {issue['author']})\n"
                f"    {issue['url']}\n"
            )
    return result


if __name__ == "__main__":
    args = parse_arguments()
    print(main(args.organization, args.team))
