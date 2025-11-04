import requests
import os

def fetch_github_data(username: str):
    token = os.getenv("GITHUB_TOKEN")
    headers = {"Authorization": f"token {token}"}
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception("GitHub user not found or API error")

    data = response.json()
    followers = data.get("followers", 0)
    public_repos = data.get("public_repos", 0)
    score = followers * 2 + public_repos  # Example metric

    return {
        "followers": followers,
        "public_repos": public_repos,
        "score": score
    }
