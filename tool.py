from agents import Agent, Runner ,function_tool
from agents.extensions.models.litellm_model import LitellmModel
import requests
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()

Key = os.getenv("API_KEY")

@function_tool 
def getweather(city:str)->str:
    """
    Get the weather for a given city
    """
    return f"the weather in {city} is sunny"
    #result = requests.get(f"http://api.weatherapi.com/v1/current.json?key=8e3aca2b91dc4342a1162608252604&q={city}")

    #if result.status_code == 200:
        #data = result.json()
        #return f"The weather in {city} is {data['current']['temp_c']} with {data['current']['condition']['text']}"
    #else:
        #return "sorry cant retrieve data"

def main():
    agent:Agent = Agent(
        name="hello",
        instructions="you will use wether tool to answer question",
        model=LitellmModel(model="gemini/gemini-2.0-flash",api_key=Key),
        tools=[getweather]
    )
    result = Runner.run_sync(
        agent,"What is a weather in karachi"
    )
    return result.final_output

if __name__ == "__main__":
    main()