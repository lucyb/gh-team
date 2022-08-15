import os

import requests


class GitHub:
    def _create_headers(self):
        headers = {"Accept": "application/vnd.github.v3+json"}
        auth = (os.environ["GITHUB_USER"], os.environ["GITHUB_TOKEN"])
        return headers, auth

    def list_repositories(self, organization: str, page: int = 1):
        headers, auth = self._create_headers()
        results_per_page = 100  # max allowed by API
        params = {"per_page": results_per_page, "page": page}
        r = requests.get(
            f"https://api.github.com/orgs/{organization}/repos",
            headers=headers,
            auth=auth,
            params=params,
        )
        r.raise_for_status()
        return r.json()
