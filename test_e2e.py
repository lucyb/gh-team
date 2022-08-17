import cli


def test_display_main_returns_organization_name():
    organization_name = "Organization: opensafely-core"
    team = "Test test"

    result = cli.display_main(organization_name, team, 22)

    number_of_repos = "22 repositories in total"

    assert organization_name in result
    assert team in result
    assert number_of_repos in result


def test_display_repo_returns_repo_name():
    repo_name = "job-runner"
    issue_for_repo = "Issue #"

    result = cli.display_repo(repo_name, {}, 123, 345)

    assert repo_name in result
    assert "123" in result
