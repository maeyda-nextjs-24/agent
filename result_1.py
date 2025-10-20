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
plain_agent = Agent(name="writer",instructions="write instruction in maths",model=model)
result = Runner.run_sync(plain_agent,"i feel tried today")
print(result.final_output)