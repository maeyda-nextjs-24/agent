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

async def main():
    agent = Agent(
        name="Assistant",
        instructions="You only response in haikus",
        model=OpenAIChatCompletionsModel(model="gemini-2.0-flash",openai_client=client)
    )
    result = await Runner.run(
        agent,"Tell me about recursion in programming"
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())