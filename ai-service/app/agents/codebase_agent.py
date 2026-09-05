from app.llm.client import LLMClient
from app.tools.agent_tools import AgentTools
from app.tools.gemini_tools import create_gemini_tools


class CodebaseAgent:

    def __init__(self, project_root: str):
        self.agent_tools = AgentTools(project_root)

        self.gemini_tools = create_gemini_tools(
            self.agent_tools
        )

        self.llm = LLMClient()

    def run(self, request: str) -> str:
        return self.llm.generate_with_tools(
            request,
            self.gemini_tools
        )