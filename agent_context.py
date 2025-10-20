


import asyncio
from dataclasses import dataclass

from agents import Agent, RunContextWrapper, Runner, function_tool,RunConfig,OpenAIChatCompletionsModel,AsyncOpenAI
from dotenv import load_dotenv
import os
import asyncio
import os
from dotenv import load_dotenv
from agents import OpenAIChatCompletionsModel
from agents.run import RunConfig
from openai import AsyncOpenAI

load_dotenv()
OPENAI_API_KEY:str | None = os.environ.get("OPENAI_API_KEY")
gemini_api_key: str | None = os.environ.get("API_KEY7")

external_client = AsyncOpenAI(
    api_key = gemini_api_key,
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
)


model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client, # type: ignore
  
)
@dataclass
class UserInfo:
    name: str
    uid: int

@function_tool
async def greet_user(context: RunContextWrapper[UserInfo], greeting: str) -> str:
  """Greets the User with their name.
  Args:
    greeting: A specialed greeting message for user
  """
  name = context.context.name
  return f"Hello {name}, {greeting}"

def main():
    user_info = UserInfo(name="Areeba", uid=715)

    agent = Agent[UserInfo](
        name="Assistant",
        tools=[greet_user],
        model=model,
        instructions="Always greet the user using greet_user."
    )

    result = Runner.run_sync(
        starting_agent=agent,
        input="Hello",
        context=user_info,
    )

    print(result.final_output)

main()