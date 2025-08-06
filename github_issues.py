import os
import requests

def create_github_issue(title: str, body: str):
    token = os.getenv("GITHUB_TOKEN")
    repo = os.getenv("GITHUB_REPO")  # Format: owner/repo
    if not token or not repo:
        print("GitHub token or repo not set in environment variables.")
        return
    url = f"https://api.github.com/repos/{repo}/issues"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }
    data = {"title": title, "body": body}
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 201:
        print(f"GitHub issue created: {response.json().get('html_url')}")
    else:
        print(f"Failed to create GitHub issue: {response.status_code} {response.text}")
