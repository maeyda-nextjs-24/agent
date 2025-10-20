from pydantic import BaseModel
from agents import (
    Agent,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
    OutputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
    input_guardrail,
    output_guardrail,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    RunConfig
)
import asyncio
import os 
from dotenv import load_dotenv
load_dotenv()
Key = os.getenv("API_KEY")
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
client = AsyncOpenAI(
    api_key=Key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model = "gemini-1.5-flash",
    openai_client=client
)
config = RunConfig(
    model=model,
    model_provider=client,
)

class MathHomeWork(BaseModel):
    isMathHome: bool
    reasoning: str

guardrail_agent = Agent(name="guardrail_agent",instructions="check if user is asking about math homework",output_type=MathHomeWork)

@input_guardrail
async def math_guardrail(
    ctx: RunContextWrapper[None], agent: Agent, input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
        result = await Runner.run(guardrail_agent, input, context=ctx.context, run_config = config)

        return GuardrailFunctionOutput(
            output_info=result.final_output,
        # tripwire_triggered=False #result.final_output.is_math_homework,
            tripwire_triggered=result.final_output.isMathHome,
        )

agent = Agent(
    name="Customer support agent",
    instructions="You are a customer support agent. You help customers with their questions.",
    input_guardrails=[math_guardrail],
)

def main():
    try:
        result = Runner.run_sync(agent, "Hello?", run_config = config)
        print("Guardrail didn't trip - this is unexpected")
        print(result.final_output)

    except InputGuardrailTripwireTriggered:
        print("Math homework guardrail tripped")

main()