# tools.py
from pydantic_ai import Agent
from models import CodeRequest, CodeOutput, ReviewOutput
from pydantic import ValidationError

# Coder Agent Tool
coder_agent_tool = Agent(
    model="openai:gpt-4o-mini",
    system_prompt="You are a coding assistant. Return JSON with filename and code.",
    result_type=CodeOutput
)

# Reviewer Agent Tool
reviewer_agent_tool = Agent(
    model="openai:gpt-4o-mini",
    system_prompt="You are a code reviewer. Return JSON with reviewer and comments.",
    result_type=ReviewOutput
)

# Async wrappers
async def code_tool(request: CodeRequest) -> CodeOutput:
    try:
        return await coder_agent_tool.run(request)
    except ValidationError as e:
        print("Coder validation error:", e)
        return CodeOutput(filename="error.py", code="# Invalid output")

async def review_tool(code, reviewer_name: str) -> ReviewOutput:
    try:
        task_description = f"{code.filename}:\n{code.code}"
        return await reviewer_agent_tool.run({"task": task_description, "reviewer": reviewer_name})
    except ValidationError as e:
        print(f"Reviewer {reviewer_name} validation error:", e)
        return ReviewOutput(reviewer=reviewer_name, comments="Invalid review output")
    