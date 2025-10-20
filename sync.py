import os 
from dotenv import load_dotenv
from agents import Agent , Runner , AsyncOpenAI , OpenAIChatCompletionsModel
from agents.run import RunConfig
from dataclasses import dataclass
from pydantic import BaseModel


load_dotenv()

Key = os.getenv("API_KEY")

if not Key:
    raise ValueError("key not set")

external_client = AsyncOpenAI(
    api_key = Key ,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
model = OpenAIChatCompletionsModel(
    model = "gemini-2.0-flash",
    openai_client = external_client
)
config = RunConfig(
    model = model,
    model_provider = external_client,
    tracing_disabled = True
)
#mme is required instance attribute instruction is class atttribute as well instance attribute and 
#without name we will get error
#if put no name then argument error will come
#run config is important
agent:Agent = Agent(name="Assistant",instructions="You are helpful agent",model=model)
result = Runner.run_sync(agent,"Tell me about recursion in programming",run_config=config)
print("calling agent")
print(result.final_output)