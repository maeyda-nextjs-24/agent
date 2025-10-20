from agents import (
    OpenAIChatCompletionsModel, 
    function_tool, 
    Agent,
    Runner, 
    enable_verbose_stdout_logging, 
    AsyncOpenAI, 
    set_tracing_disabled, 
    RunConfig,
    RunContextWrapper
)
from rich import print
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()

Key = os.getenv("API_KEY")

if not Key:
    raise ValueError("key not set")

enable_verbose_stdout_logging()
set_tracing_disabled(disabled=True)


client = AsyncOpenAI(
    api_key=Key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai"
)

config = RunConfig(
    model=OpenAIChatCompletionsModel(
        model="gemini-1.5-flash",
        openai_client=client
    )
)

agent = Agent(
    name="Helpful Assistant", 
    instructions="You are a helpful assistant"
)

def custom_error_func(ctx: RunContextWrapper, error: Exception) ->str:
    print(error)
    return "Error occured"

@function_tool(
    failure_error_function=custom_error_func
)
def weather(location: str) -> str:
    """Tool that fetch weather."""
    raise ValueError("Error raised in weather")
    # return f"The weather in {location} is sunny."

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