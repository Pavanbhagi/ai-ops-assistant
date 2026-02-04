from tools.github_tool import search_repos
from tools.weather_tool import get_weather

def executor_agent(plan):
    results = {}

    for step in plan["steps"]:
        if step["tool"] == "github":
            results["github"] = search_repos(step["query"])
        elif step["tool"] == "weather":
            results["weather"] = get_weather(step["city"])

    return results
