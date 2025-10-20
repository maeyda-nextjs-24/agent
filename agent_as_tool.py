from agents import Agent, Runner, handoff, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled, RunConfig

from rich import print
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()
Key = os.getenv("API_KEY")


external_client = AsyncOpenAI(
    api_key = Key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
model = OpenAIChatCompletionsModel(
    model = "gemini-1.5-flash",
    openai_client = external_client
)
config = RunConfig(
    model = model,
    model_provider = external_client,
    tracing_disabled = True
)

spanish_agent = Agent(
    name="Spanish agent",
    instructions="You translate the user's message to Spanish",
    model = model
)

french_agent = Agent(
    name="French agent",
    instructions="You translate the user's message to French",
    model = model
)

orchestrator_agent = Agent(
    name="orchestrator_agent",
    instructions=(
        "You are a translation agent. You use the tools given to you to translate."
        "If asked for multiple translations, you call the relevant tools."
    ),
    tools=[
        spanish_agent.as_tool(
            tool_name=None,
            tool_description=None,
        ),
        french_agent.as_tool(
            tool_name="translate_to_french",
            tool_description="Translate the user's message to French",
        ),
    ],
    model = model
)

async def main():
     result = await Runner.run(
         starting_agent=orchestrator_agent, 
         input="Say 'Hello, how are you?' in Spanish."
     )
     print(result.final_output)
     print(orchestrator_agent.tools)

asyncio.run(main())