from dotenv import load_dotenv
from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

load_dotenv()

task = input("Enter your task: ")

plan = planner_agent(task)
result = executor_agent(plan)
final = verifier_agent(result)

print(final)
