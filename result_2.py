from pydantic import BaseModel
import os
from dotenv import load_dotenv

from agents import (
    Agent,                           # 🤖 Core agent class
    Runner,                          # 🏃 Runs the agent
    AsyncOpenAI,                     # 🌐 OpenAI-compatible async client
    OpenAIChatCompletionsModel,     # 🧠 Chat model interface
    function_tool,                   # 🛠️ Decorator to turn Python functions into tools
    set_default_openai_client,      # ⚙️ (Optional) Set default OpenAI client
)
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, handoff,ModelSettings, function_tool
import asyncio
# 🌿 Load environment variables from .env file
load_dotenv()

# 🚫 Disable tracing for clean output (optional for beginners)
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")

# 🔐 1) Environment & Client Setup
GEMINI_API_KEY = os.getenv("API_KEY7")  # 🔑 Get your API key from environment
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"  # 🌐 Gemini-compatible base URL (set this in .env file)

# 🌐 Initialize the AsyncOpenAI-compatible client with Gemini details
external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=BASE_URL,
)

# 🧠 2) Model Initialization
model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-1.5-flash",        # ⚡ Fast Gemini model
    openai_client=external_client
)
class Motivation(BaseModel):
  quote:str
  author:str


structured_agent = Agent("writer","write instruction for writer",model=model,output_type=Motivation)
result1 = Runner.run_sync(structured_agent,"quote in maths")
print(result1.final_output.quote)
print(result1.final_output.author)
result2 = Runner.run_sync(structured_agent,"quote in maths")
print(result2.input)