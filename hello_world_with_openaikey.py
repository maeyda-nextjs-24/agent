from agents import Agent, Runner
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not set in environment variables.")


agent=Agent(
    name="Assistant",
    instructions="You are a helpful assistant",
    
)
resut=Runner.run_sync(
    starting_agent=agent,
    input="What is the capital of Pakistan?",
    
)
print(resut.final_output)