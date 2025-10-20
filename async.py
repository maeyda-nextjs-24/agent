import asyncio
from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled
import os 
from dotenv import load_dotenv
from agents.run import RunConfig

load_dotenv()

KEY=os.getenv("API_KEY")

if not KEY:
    raise ValueError("key not set pls set it properly")

external_client = AsyncOpenAI(
    api_key = KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
model = OpenAIChatCompletionsModel(
    model = "gemini-2.0-flash",
    openai_client = external_client
)
config = RunConfig(
    model = model,
    model_provider = external_client,
    tracing_disabled = True
)
async def main():
    agent = Agent(
        name = "Assistant",
        instructions = "You are helpful agent",
        model= model
    )

    result = await Runner.run(agent,"Tell me about recursion in programming",run_config=config)
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())