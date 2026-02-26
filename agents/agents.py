from google.adk.agents import LlmAgent, ParallelAgent, SequentialAgent
from pydantic import BaseModel
from agents import AGENT_INSTRUCTION

# Optional: if you use structured inputs
class UserQuery(BaseModel):
    question: str

# Each LlmAgent: define optional input_schema, and an output_key so its output lands in state.
apps_documentation = LlmAgent(
    name="apps_documentation"
)

# other agents go here

# Fan-out: run all three concurrently
parallel = ParallelAgent(
    name="FanOut",
    instruction="Ask the experts.",
    sub_agents=[assistant, friend, lawyer],
)

# Aggregator: a normal LlmAgent that reads multiple state keys
aggregator = LlmAgent(
    name="Aggregator",
    instruction=AGENT_INSTRUCTION,
    output_key="final_answer",
)

root = SequentialAgent(
    name="RootOrchestrator",
    sub_agents=[parallel, aggregator],
)
