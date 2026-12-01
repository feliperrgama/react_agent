from agent.classes import Agent


prompt = input("O que deseja saber? ")

response = Agent.agent(prompt)

print(f"Agent response:\n{response}")