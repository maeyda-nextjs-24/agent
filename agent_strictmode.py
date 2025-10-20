from agents import Agent , Runner , RunConfig , set_tracing_disabled , enable_verbose_stdout_logging , OpenAIChatCompletionsModel , AsyncOpenAI,AgentOutputSchema
from pydantic import BaseModel
import os 
from dotenv import load_dotenv
load_dotenv()

API_KEY=os.environ.get("API_KEY")

client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model = "gemini-1.5-flash",
    openai_client=client
)

class MovieReview(BaseModel):
    is_postive:bool
    genre:str
    summary:str 

agent = Agent(
    name="Movie",
    instructions="Analyze the movie review and determine if it's positive, identify the genre, and provide a brief summary. Include any additional details like sentiment score or related genres if relevant.",
    output_type=AgentOutputSchema(MovieReview,strict_json_schema=True),
    model = model
)
result = Runner.run_sync(
    starting_agent=agent,
    input="I loved the thrilling action scenes in this sci-fi blockbuster! The plot kept me on edge.",
)
print(result.final_output)