from dataclasses import dataclass, field, replace
from typing import List

import os
from dotenv import load_dotenv
load_dotenv()

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
# 🔐 Setup Gemini client

@dataclass
class Agent:
    name: str
    instructions: str
    tools: List[str] = field(default_factory=list)

agent1 = Agent(name="Original", instructions="Follow the plan", tools=["Hammer", "Wrench"])
agent2 = replace(agent1, name="Cloned")  # Shallow copy
agent2.tools.append("Screwdriver")
print("Agent1 tools:", agent1.tools)  # Uh-oh, also changed!
print(agent1.tools is agent2.tools)  # True → same list object
agent3 = replace(agent1, name="Safe Clone", tools=agent1.tools.copy())
agent3.tools.append("Pliers")

print("Agent1 tools:", agent1.tools)  # unchanged
print("Agent3 tools:", agent3.tools)
import copy

agent4 = copy.deepcopy(agent1)
agent4.tools.append("Drill")

print("Agent1 tools:", agent1.tools)  # unchanged
print("Agent4 tools:", agent4.tools)
@dataclass
class Agent:
    name: str
    instructions: str
    tools: List[str] = field(default_factory=list)

    def clone(self, **changes):
        return replace(self, **changes)

# Example usage
a = Agent("A", "Test", ["tool1"])
b = a.clone(name="B", tools=a.tools.copy())

print(a.tools is b.tools)  # False → different lists