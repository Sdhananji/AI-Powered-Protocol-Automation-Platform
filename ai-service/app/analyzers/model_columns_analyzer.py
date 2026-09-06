from app.llm.client import LLMClient
from app.tools.agent_tools import AgentTools
from app.schemas.model_columns_analysis import ModelColumnsAnalysis


class ModelColumnsAnalyzer:

    def __init__(self, project_root: str):
        self.agent_tools = AgentTools(project_root)
        self.llm = LLMClient()

    def analyze(
        self,
        model_file: str,
        columns_file: str
    ) -> ModelColumnsAnalysis:

        model_source = self.agent_tools.read_file(model_file)
        columns_source = self.agent_tools.read_file(columns_file)

        prompt = f"""
You are analyzing Java source code for API protocol
documentation.

Analyze ONLY these two files:

MODEL FILE:
{model_file}

{model_source}

COLUMNS FILE:
{columns_file}

{columns_source}

Extract:

1. Model class name
2. Model fields
3. Java type of each field
4. Relevant annotations on each field
5. Columns class name
6. Mapping between Java fields and database columns

Rules:

- Use only information present in the source code.
- Do not invent fields.
- Do not invent database columns.
- Preserve the exact Java field names.
- Preserve the exact Java types.
- Preserve the exact database column names.
- If a mapping cannot be determined, do not guess it.

Return only the requested structured output.
"""

        return self.llm.generate_structured(
            prompt,
            ModelColumnsAnalysis
        )