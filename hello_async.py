from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled, RunConfig
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()
set_tracing_disabled(disabled=True)
Key = os.getenv("API_KEY")


client = AsyncOpenAI(
    api_key=Key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai"
)

config = RunConfig(
    model=OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",
        openai_client=client
    )
)

agent = Agent(
    name="Helpful Assistant", 
    instructions="You are a helpful assistant"
)

async def main():
    result = await Runner.run(
        starting_agent=agent, 
        input="Hello, how are you.", 
        run_config=config
    )

    print("\nCALLING AGENT\n")
    print(result.final_output)

asyncio.run(main())
