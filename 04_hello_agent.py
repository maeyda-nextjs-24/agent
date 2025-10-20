from agents import Agent , Runner , RunConfig , OpenAIChatCompletionsModel , AsyncOpenAI ,set_tracing_disabled


from rich import print
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()
Key = os.getenv("API_KEY")
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
client = AsyncOpenAI(
    api_key=Key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model = "gemini-1.5-flash",
    openai_client=client
)

math_agent = Agent(
    name="math agent",
    instructions="provide info related to ai and maths",
    model = model
)
result = Runner.run_sync(
    starting_agent=math_agent,
    input="what is relation of math and ai"
)
print(result.final_output)