from agents import Agent , Runner , RunConfig , OpenAIChatCompletionsModel , AsyncOpenAI 
from dotenv import load_dotenv
import os
import asyncio
load_dotenv()

API_KEY = os.environ.get("API_KEY7")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model = "gemini-2.0-flash",
    openai_client=client
)

config = RunConfig(
    model = model,
    model_provider=client,
)

agent = Agent(
    name="recursion",
    instructions="you only repsonse in haikus"
)

result = Runner.run_sync(
    starting_agent=agent,
    input="tell me about recursion in programming",
    run_config=config
)
print(result.final_output)