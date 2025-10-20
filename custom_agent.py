from agents import Agent, Runner, function_tool, Runner, handoff, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled, RunConfig
from dotenv import load_dotenv, find_dotenv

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

@function_tool
async def translate_to_spanish(text: str) -> str:
    result = await Runner.run(
        starting_agent=spanish_agent,
        input=text,
        max_turns=4
    )
    return result.final_output

orchestrator_agent = Agent(
    name="orchestrator_agent",
    instructions=(
        "You are a translation agent. You use the tools given to you to translate."
        "If asked for multiple translations, you call the relevant tools."
    ),
    tools=[translate_to_spanish],
    model = model 
)

async def main():
    result = await Runner.run(
        starting_agent=orchestrator_agent, 
        input="Say 'Hello, how are you?' in Spanish."
    )
    print(result.final_output)

asyncio.run(main())