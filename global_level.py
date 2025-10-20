from agents import Agent, Runner, AsyncOpenAI, set_default_openai_client, set_tracing_disabled, set_default_openai_api
from dotenv import load_dotenv
import os
import asyncio
load_dotenv()

API_KEY = os.environ.get("API_KEY7")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
set_default_openai_api("chat_completions")

external_client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
set_default_openai_client(external_client)

agent: Agent = Agent(name="Assistant", instructions="You are a helpful assistant", model="gemini-2.0-flash")

result = Runner.run_sync(agent, "Hello")

print(result.final_output)