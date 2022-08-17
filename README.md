# GitHub Team Management

Command line tool to show a summary of activity across a GitHub Team.

This displays the number of newly created issues in the last 30 days, plus the currently open pull requests (including the age of the oldest).

## Run the tool
Set GITHUB_USER and GITHUB_TOKEN environment variables to your github username and your personal access token.

Install dependencies using
`pip install -r requirements.dev.txt`

Then run:
`python3 cli.py {organization} {team}`

## Format Code Using Black
`black *.py`

## Run unit tests
`python3 test_service.py`

## Run e2e tests
`python3 test_e2e.py`