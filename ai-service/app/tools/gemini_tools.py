from app.tools.agent_tools import AgentTools


def create_gemini_tools(agent_tools: AgentTools):

    def read_file(file_path: str) -> str:
        """
        Read the contents of a file from the allowed project codebase.
        """
        return agent_tools.read_file(file_path)

    def search_files(query: str) -> list[str]:
        """
        Search the codebase for files whose names contain the query.
        """
        return agent_tools.search_files(query)

    def search_code(query: str) -> list[str]:
        """
        Search the contents of the codebase for the given text.
        Returns the relative paths of matching files.
        """
        return agent_tools.search_code(query)

    return [
        read_file,
        search_files,
        search_code
    ]