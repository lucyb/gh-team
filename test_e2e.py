import cli


def test_main_returns_organization_name():
    organization_name = "Organization: opensafely-core"
    number_of_repos = "22 repositories in total"
    repo_name = "job-runner"
    issue_for_repo = "Issue #"

    result = cli.main("opensafely-core", "pipeline-team")

    assert organization_name in result
    assert number_of_repos in result
    assert repo_name in result
    assert issue_for_repo in result


def test_main_doesnt_return_repository_name_for_different_team():
    expected_output = "cohort-extractor"

    assert not (expected_output in cli.main("opensafely-core", "pipeline-team"))
