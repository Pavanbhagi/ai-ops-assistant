import json
from llm.llm_client import call_llm

def planner_agent(user_input):
    prompt = f"""
You are a Planner Agent.
Convert the user task into JSON steps.
Return ONLY JSON.

User task: {user_input}

Format:
{{
  "steps": [
    {{"tool": "github", "query": "python"}},
    {{"tool": "weather", "city": "Hyderabad"}}
  ]
}}
"""
    return json.loads(call_llm(prompt))
