import typer
from rich.console import Console
from rich.theme import Theme
from rich.progress import Progress, SpinnerColumn, TextColumn

import service
from github import GitHub


app = typer.Typer()

console = Console(theme=Theme({"repr.number": "white"}))


def display_main(organization: str, team: str, num_repos: int):
    result = f"""[bold]
    Organization: {organization}
    Team: {team}
    {num_repos} repositories in total
    [/bold]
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
    if oldest_pr > 30:
        result += f"        [red]Oldest PR is {oldest_pr} days old[/red]\n"
    else:
        result += f"        Oldest PR is {oldest_pr} days old\n"

    return result


def display_issues(issues):
    result = ""
    for number, issue in issues.items():
        result += (
            f"        [dim]Issue #{number}: {issue['title']} (Created {issue['created']} by {issue['author']})[/dim]\n"
            f"        [dim]{issue['url']}[/dim]\n"
        )
    return result


def display_prs(prs):
    result = ""
    for number, pr in prs.items():
        result += (
            f"        [dim]PR #{number}: {pr['title']} (Created {pr['created']} by {pr['author']})[/dim]\n"
            f"        [dim]{pr['url']}[/dim]\n"
        )
    return result


@app.command()
def show(organization: str, team: str, issues_since: int = 7, all: bool = False):
    githubOrganization = service.GithubOrganization(GitHub(), organization)
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        progress.add_task(description="Waiting for GitHub...", total=None)
        repos = githubOrganization.list_repositories_for_team(team)

    console.print("\n")
    console.print(display_main(organization, team, len(repos)))
    for repo, desc in repos.items():
        issues = githubOrganization.list_issues_for_repository(repo, issues_since)
        prs = githubOrganization.list_pull_requests_for_repository(repo)

        if all or prs or issues:
            oldest_pr = (
                githubOrganization.oldest_pull_request_age(prs).days if prs else None
            )
            console.print(display_repo(repo, desc["description"], len(issues), len(prs)))
            if oldest_pr:
                console.print(display_oldest_pr(oldest_pr))
            console.print(display_issues(issues))
            console.print(display_prs(prs))


@app.command()
def label(action: str, organization: str, team: str):
    githubOrganization = service.GithubOrganization(GitHub(), organization)

    if action == "list":
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
        ) as progress:
            progress.add_task(description="Waiting for GitHub...", total=None)
            labels = githubOrganization.list_labels_for_team(team)
            console.print("\n")
            for label in labels:
                console.print(f"[green]{label}[/green]")
    elif action == "add":
        label = typer.prompt("What's the name of the label you'd like to add?")
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
        ) as progress:
            progress.add_task(description="Waiting for GitHub...", total=None)
            githubOrganization.add_label_to_team(team, label)
            console.print(f"\n[green]Successfully added {label}[/green]")
    elif action == "delete":
        label = typer.prompt("What's the name of the label you'd like to delete?")
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True,
        ) as progress:
            progress.add_task(description="Waiting for GitHub...", total=None)
            repos = githubOrganization.delete_label_from_team(team, label)
            console.print(f"\n[green]Successfully removed {label} from {repos}[/green]")
    else:
        console.print("[red]Not implemented yet[/red]")


if __name__ == "__main__":
    app()
