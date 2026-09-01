from app.llm.client import LLMClient
from app.tools.file_tools import FileTools
from app.schemas.controller_analysis import AIControllerAnalysis

class AIControllerAnalyzer:

    def __init__(self, project_root: str):

        self.file_tools = FileTools(project_root)
        self.llm = LLMClient()

    def analyze(self, controller_path: str) -> AIControllerAnalysis:

        source_code = self.file_tools.read_file(
            controller_path
        )

        prompt = f"""
            You are an expert Java and Spring Boot code analyst.

            Analyze the following Spring Boot controller.

            Identify:

            1. Controller class name
            2. Class-level request mapping
            3. Every endpoint
            4. HTTP method
            5. Full endpoint path
            6. Java method name
            7. Request body type
            8. Response type
            9. Service class/interface used
            10. Service method called
            11. A short description of what each endpoint does

            Rules:

            - Use only information present in the source code.
            - Do not invent information.
            - If information cannot be determined, use null.
            - Return one endpoint object for every endpoint.
            - Preserve Java generic types exactly as they appear.

            Controller source:

            ```java
            {source_code}

            """
        result = self.llm.generate_structured(
            prompt,
            AIControllerAnalysis
        )

        return result
    