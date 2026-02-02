import os
from dotenv import load_dotenv

load_dotenv()

print("API keys have been loaded!")

from agent1 import research_agent

# User Prompt
user_query = input("Enter the topic you want to research: ")
research_agent.print_response(f"Research and analyze the topic: {user_query}", stream=True)