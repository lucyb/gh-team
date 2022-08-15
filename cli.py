import argparse


import service
from github import GitHub


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Find the users who are most enthusiastic about a GitHub organization"
    )
    parser.add_argument("organization", type=str, help="organization name")
    args = parser.parse_args()
    return args


def main(organization: str):
    githubOrganization = service.GithubOrganization(GitHub(), organization)
    return f"""
    Organization: {organization}
    {githubOrganization.num_repositories()} repositories in total
    """


if __name__ == "__main__":
    args = parse_arguments()
    print(main(args.organization))
