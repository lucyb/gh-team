import argparse

from colorama import init, Fore, Back, Style

import service
from github import GitHub


def parse_arguments():
    parser = argparse.ArgumentParser(description="List repos for a team")
    parser.add_argument("organization", type=str, help="organization name")
    parser.add_argument("team", type=str, help="team name")
    parser.add_argument(
        "issues_since", type=int, help="Show issues created since (in days)"
    )
    args = parser.parse_args()
    return args


def display_main(organization: str, team: str, num_repos: int):
    result = f"""
    Organization: {organization}
    Team: {team}
    {num_repos} repositories in total

"""
    return result


def display_repo(repo, desc, num_issues, num_prs):
    result = ""
    result += f"    {repo}: {desc}\n"

    result += f"        {num_issues} new issues\n"
    result += f"        {num_prs} open PRs\n"

    return result


def display_oldest_pr(oldest_pr):
    result = ""
    if oldest_pr:
        result += f"        Oldest PR is {oldest_pr} days old\n"

    return result


def display_issues(issues):
    result = ""
    for number, issue in issues.items():
        result += (
            f"        Issue #{number}: {issue['title']} (Created {issue['created']} by {issue['author']})\n"
            f"        {issue['url']}\n"
        )
    return result


def display_prs(prs):
    result = ""
    for number, pr in prs.items():
        result += (
            f"        PR #{number}: {pr['title']} (Created {pr['created']} by {pr['author']})\n"
            f"        {pr['url']}\n"
        )
    return result


def main(organization: str, team: str, issues_since: int):
    githubOrganization = service.GithubOrganization(GitHub(), organization)
    repos = githubOrganization.list_repositories_for_team(team)

    init()
    print(Fore.WHITE + Style.BRIGHT + display_main(organization, team, len(repos)))
    for repo, desc in repos.items():
        issues = githubOrganization.list_issues_for_repository(repo, issues_since)
        prs = githubOrganization.list_pull_requests_for_repository(repo)
        oldest_pr = (
            githubOrganization.oldest_pull_request_age(prs).days if prs else None
        )
        print(
            Fore.WHITE
            + Style.NORMAL
            + display_repo(repo, desc["description"], len(issues), len(prs))
        )
        if oldest_pr:
            if oldest_pr > 30:
                print(Fore.RED + display_oldest_pr(oldest_pr))
            else:
                print(Fore.WHITE + display_oldest_pr(oldest_pr))
        print(Fore.WHITE + Style.DIM + display_issues(issues))
        print(Fore.WHITE + Style.DIM + display_prs(prs))
    print(Style.RESET_ALL)


if __name__ == "__main__":
    args = parse_arguments()

    main(args.organization, args.team, args.issues_since)
