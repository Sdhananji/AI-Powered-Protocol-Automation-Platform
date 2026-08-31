from app.analyzers.controller_analyzer import ControllerAnalyzer
from app.tools.file_tools import FileTools

class ControllerAnalysisService:
    def __init__(self, project_root: str):

        self.file_tools = FileTools(project_root)
        self.controller_analyzer = ControllerAnalyzer()

    def analyze(self, controller_path: str):

        source_code = self.file_tools.read_file(
            controller_path
        )

        return self.controller_analyzer.analyze(
            source_code
        )
