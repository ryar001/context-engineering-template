# agents/coder_agent.py
from autogen import AssistantAgent
from tools import code_tool
from models import CodeRequest, CodeOutput

class CoderAutogenAgent(AssistantAgent):
    async def generate_reply(self, messages, sender, config=None):
        last_msg = messages[-1]["content"]
        request_model = CodeRequest(task=last_msg)
        code_result: CodeOutput = await code_tool(request_model)
        return {"content": code_result.model_dump_json(), "role": "assistant"}