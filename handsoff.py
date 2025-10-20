from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled, RunConfig, enable_verbose_stdout_logging
from dotenv import load_dotenv
import os

enable_verbose_stdout_logging()
load_dotenv()
set_tracing_disabled(disabled=True)

API_KEY = os.environ.get("API_KEY")

client = AsyncOpenAI(
    api_key=API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai"
)

config = RunConfig(
    model=OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",
        openai_client=client
    )
)

billing_agent = Agent(name="Billing agent")
refund_agent = Agent(name="Refund agent")

manager = Agent(
    name="Manager", 
    handoffs=[billing_agent, refund_agent]
)

result = Runner.run_sync(
    starting_agent=manager,
    input="I want to refund the product. Furhtermore tell me about billing charges.",
    run_config=config
)

print(f"Last Agent: {result.last_agent.name}")
print(result.final_output)