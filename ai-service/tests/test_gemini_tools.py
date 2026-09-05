from app.tools.agent_tools import AgentTools
from app.tools.gemini_tools import create_gemini_tools


def test_create_gemini_tools(tmp_path):

    tools = AgentTools(str(tmp_path))

    gemini_tools = create_gemini_tools(tools)

    assert len(gemini_tools) == 3
    for tool in gemini_tools:
        assert callable(tool)