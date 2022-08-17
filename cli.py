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
        prs = githubOrganization.list_pull_requests_for_repository(repo)

        result += f"        {len(issues)} new issues\n"
        result += f"        {len(prs)} open PRs\n"
        if prs:
            result += f"        Oldest PR is {githubOrganization.oldest_pull_request_age(prs).days} days old\n"
        for number, issue in issues.items():
            result += (
                f"        Issue #{number}: {issue['title']} (Created {issue['created']} by {issue['author']})\n"
                f"        {issue['url']}\n"
            )

        for number, pr in prs.items():
            result += (
                f"        PR #{number}: {pr['title']} (Created {pr['created']} by {pr['author']})\n"
                f"        {pr['url']}\n"
            )
    return result


if __name__ == "__main__":
    args = parse_arguments()
    print(main(args.organization, args.team))
