from pathlib import Path

from app.llm.client import LLMClient
from app.tools.agent_tools import AgentTools
from app.schemas.dependency_analysis import DependencyAnalysis


class DependencyAnalyzer:

    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.agent_tools = AgentTools(project_root)
        self.llm = LLMClient()

    def _find_java_file(self, class_name: str) -> str | None:
        """
        Deterministically search the codebase for a Java class.
        """

        matches = list(self.project_root.rglob(f"{class_name}.java"))

        if not matches:
            return None

        return str(matches[0].relative_to(self.project_root))

    def analyze(
        self,
        controller_name: str,
        controller_file: str,
        investigation_evidence: str
    ) -> DependencyAnalysis:

        prompt = f"""
You are analyzing a Spring Boot codebase for API
protocol documentation.

We need to identify ONLY these four artifacts:

1. Controller
2. Model / Entity
3. DAO
4. Column / Mapping class

Do NOT identify handler, validation, repository,
helper, service, or other dependencies.

Controller name:
{controller_name}

Controller source:
{controller_file}

Investigation evidence:
{investigation_evidence}

Rules:

- Identify the exact class name for the model.
- Identify the exact DAO class.
- Identify the exact column/mapping class.
- Use only names supported by the source evidence.
- Do not invent class names.
- Do not provide file paths.
- Python will verify the file paths separately.

The DAO is important because the column class may
only be referenced from the DAO.

Return only the structured dependency analysis.
"""

        result = self.llm.generate_structured(
            prompt,
            DependencyAnalysis
        )

        # -------------------------------------------------
        # Python deterministically verifies file locations
        # -------------------------------------------------

        for dependency in [
            result.model,
            result.dao,
            result.columns
        ]:
            file_path = self._find_java_file(dependency.name)

            if file_path:
                dependency.file_path = file_path
                dependency.found = True
            else:
                dependency.file_path = None
                dependency.found = False

        # Controller path can also be verified
        controller_path = self._find_java_file(
            result.controller.name
        )

        if controller_path:
            result.controller.file_path = controller_path
            result.controller.found = True

        return result