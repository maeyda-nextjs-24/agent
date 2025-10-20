from agents import function_tool
from agents import handoff
import asyncio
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
    trace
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
@function_tool
def multiply_two_numbers(a: int, b: int) -> int:
    """Multiply two integers"""
    return a * b

#  Math Agent
math_agent = Agent(
    name="Math Genius",
    instructions="You're an expert at solving math problems.",
    model=model,
    tools=[multiply_two_numbers],
)

# History Agent
history_agent = Agent(
    name="Historian",
    instructions="You answer historical questions like dates, events, and timelines.",
    model=model,
)

#  Triage Agent
triage_agent = Agent(
    name="Triage",
    instructions=(
        "If the user asks about history, hand off to the Historian. "
        "If the user asks about math, hand off to the Math Genius."
    ),
    handoffs=[math_agent, history_agent],
    model=model,
)

#  Run the system
result = Runner.run_sync(
    starting_agent=triage_agent,
    input="What is 7 times 8?"
)

#  Final Output
print(" Final Answer:", result.final_output)

# 🧾 new_items breakdown
print(" Breakdown of Steps (new_items):")
for idx, item in enumerate(result.new_items):
    print(f"\n🔹 Step {idx+1}: Type = {item.type}")
    print(item)