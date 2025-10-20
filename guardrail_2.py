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
class MessageOutput(BaseModel):
    response:str

class MathOutput(BaseModel):
    isMath:bool
    reasoning:str

guardrail_agent2 = Agent("guardraiAGENT2","CHECK IF OUTPUT INCLUDES ANY MATHS",output_type=MathOutput)
@output_guardrail
async def math_guardrail2(
    ctx: RunContextWrapper, agent: Agent, output: MessageOutput
) -> GuardrailFunctionOutput:
    result = await Runner.run(guardrail_agent2, output.response, context=ctx.context, run_config = config)

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.isMath,
    )

agent2 = Agent(
    name="Customer support agent",
    instructions="You are a customer support agent. You help customers with their questions.",
    output_guardrails=[math_guardrail2],
    output_type=MessageOutput,
)
try:
    Runner.run_sync(agent2, "Hello?", run_config = config)
    print("Guardrail didn't trip - this is unexpected")

except OutputGuardrailTripwireTriggered:
    print("Math output guardrail tripped")
