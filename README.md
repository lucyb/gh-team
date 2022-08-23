# GitHub Team Management

Command line tool to show a summary of activity across a GitHub Team.

This displays the number of newly created issues in the last 30 days, plus the currently open pull requests (including the age of the oldest).

## Run the tool
Set GITHUB_USER and GITHUB_TOKEN environment variables to your github username and your personal access token. Your personal access token will need to have repo and read:org scopes.

Install dependencies using
`pip install -r requirements.dev.txt`

Then run:
`python3 cli.py {organization} {team}`

## Install as a GH CLI extension

Once you've gone through the setup instructions above and can run the tool manually, you can install the tool as a [GH CLI extension](https://cli.github.com/manual/gh_extension) using

`gh extension install .`

It can then be run using
`gh team --help`

For example, to show the latest stats for the pipeline team:
`gh team show opensafely-core pipeline-team`

## Format Code Using Black
`black *.py`

## Run unit tests
`pytest`

or

`pytest --cov=.`