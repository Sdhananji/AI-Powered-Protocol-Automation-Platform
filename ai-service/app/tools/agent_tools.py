from app.tools.file_tools import FileTools

class AgentTools:

    def __init__(self, project_root: str):
        self.file_tools = FileTools(project_root)

    def read_file(self, file_path:str) -> str:
        return self.file_tools.read_file(file_path)

    def search_files(self, query: str) -> list[str]:
        return self.file_tools.search_files(query)

    def search_code(self, query: str) -> list[str]:
        return self.file_tools.search_code(query)