import os
import openai
import requests

openai.api_key = os.getenv("OPENAI_API_KEY")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPO = os.getenv("GITHUB_REPO")
PR_NUMBER = os.getenv("PR_NUMBER")  # Passed in by workflow


def get_pr_files():
    url = f"https://api.github.com/repos/{GITHUB_REPO}/pulls/{PR_NUMBER}/files"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    return resp.json()

def review_code_with_llm(filename, patch):
    prompt = f"Review the following code changes in {filename} and provide suggestions for improvement. If the code is good, say so.\n\n{patch}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a senior code reviewer."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=512,
        temperature=0.2
    )
    return response.choices[0].message["content"]

def post_pr_comment(body):
    url = f"https://api.github.com/repos/{GITHUB_REPO}/issues/{PR_NUMBER}/comments"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    resp = requests.post(url, headers=headers, json={"body": body})
    resp.raise_for_status()

def main():
    files = get_pr_files()
    comments = []
    for f in files:
        if f.get("patch"):
            suggestion = review_code_with_llm(f["filename"], f["patch"])
            comments.append(f"**{f['filename']}**\n{suggestion}")
    if comments:
        post_pr_comment("\n\n".join(comments))

if __name__ == "__main__":
    main()