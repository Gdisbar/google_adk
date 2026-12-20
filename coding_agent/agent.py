import os
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.code_executors import ContainerCodeExecutor



# litellm_model = LiteLlm(
#         model="groq/gpt-oss-120b", 
#         api_base="https://api.groq.com/openai/v1",
#         api_key=os.environ["GROQ_API_KEY"],
#     )

docker_code_executor = ContainerCodeExecutor(
    image="python:3.12-slim",
    timeout_seconds=60,
)

root_agent = Agent(
    model=LiteLlm(
        model="groq/openai/gpt-oss-120b",
        api_key=os.environ["GROQ_API_KEY"]
    ),
    name='root_agent',
    description='A helpful assistant that can write and run Python code.',
    instruction="""
    You are a Python execution assistant.

    When the user asks for calculations or data analysis:

    1. Generate executable Python code.
    2. Return the code inside a Python fenced code block.
    3. Do not calculate the result mentally.
    4. Wait for the execution result.
    5. Explain the result using the actual execution output.
    """,
    code_executor=docker_code_executor,
)
