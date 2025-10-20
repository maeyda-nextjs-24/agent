from agents import Agent , Runner , RunConfig , OpenAIChatCompletionsModel , AsyncOpenAI , AgentOutputSchemaBase
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Any 
import os

load_dotenv()

API_KEY = os.environ.get("API_KEY")
client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
model = OpenAIChatCompletionsModel(
    model= "gemini-1.5-flash",
    openai_client = client
)
class MovieReview(BaseModel):
    is_postive:bool
    genre:str
    summary:str

class OutputSchema(AgentOutputSchemaBase):
    def is_plain(self)->bool:
        return flase

    def name(self)->str:
        return "MovieReview"
    
    def json_schema(self):
        review = {
            'is_positive': True, 
            'genre': 'sci-fi', 
            'summary': 'A thrilling and exciting sci-fi blockbuster with edge-of-the-seat action scenes and a captivating plot.'
        }
        return review
    
    def is_strict_json_schema(self) -> bool:
        return True

agent = Agent(
    name="MovieAnalyzer",
    instructions="Analyze the movie review and determine if it's positive, identify the genre, and provide a brief summary. Include any additional details like sentiment score or related genres if relevant.",
    model=model,
    output_type=OutputSchema
)

result = Runner.run_sync(
    starting_agent=agent,
    input="I loved the thrilling action scenes in this sci-fi blockbuster! The plot kept me on edge.",
)

print(result.final_output)