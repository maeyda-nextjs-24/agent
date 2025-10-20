from agents import (
    OpenAIChatCompletionsModel, 
    function_tool, 
    Agent,
    Runner, 
    enable_verbose_stdout_logging, 
    AsyncOpenAI, 
    set_tracing_disabled, 
    RunConfig,
)
from rich import print
import asyncio
import os

from dotenv import load_dotenv
load_dotenv()

Key = os.getenv("API_KEY")
enable_verbose_stdout_logging()
set_tracing_disabled(disabled=True)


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

@function_tool(
    name_override="get_weather",
    description_override="Hello world",
)
def weather(location: str) -> str:
    """Tool that fetch weather."""
    return f"The weather in {location} is sunny."

async def main():
    weather_agent = Agent(
        name="Weather Agent",
        instructions="Only Use the weather tool to answer questions about the weather.",
        tools=[weather],
    )
    # print(weather_agent.tools)

    result = await Runner.run(
        starting_agent=weather_agent, 
        input="Tell me about weather in Karachi.",
        run_config=config
    )

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())