import requests
import os

def search_repos(query):
    headers = {
        "Authorization": f"token {os.getenv('GITHUB_TOKEN')}"
    }
    url = f"https://api.github.com/search/repositories?q={query}&sort=stars&order=desc"
    res = requests.get(url, headers=headers).json()

    return [
        {
            "name": r["name"],
            "stars": r["stargazers_count"],
            "url": r["html_url"]
        }
        for r in res.get("items", [])[:5]
    ]
