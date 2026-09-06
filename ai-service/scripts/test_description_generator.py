from pathlib import Path

from app.analyzers.model_columns_analyzer import (
    ModelColumnsAnalyzer,
)
from app.analyzers.field_mapping_analyzer import (
    FieldMappingAnalyzer,
)
from app.analyzers.description_generator import (
    DescriptionGenerator,
)
from app.tools.agent_tools import AgentTools


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent / "sample-data"
)

agent_tools = AgentTools(str(PROJECT_ROOT))


# -----------------------------------------
# 1. Read Model + Columns
# -----------------------------------------

model_file = "model/M98_NOSTRO_ACCOUNT.java"
columns_file = "columns/M98NostroAccountColumns.java"

model_source = agent_tools.read_file(model_file)
columns_source = agent_tools.read_file(columns_file)

model_columns_analyzer = ModelColumnsAnalyzer(
    str(PROJECT_ROOT)
)

model_columns = model_columns_analyzer.analyze(
    model_file=model_file,
    columns_file=columns_file,
)


# -----------------------------------------
# 2. Create normalized field mappings
# -----------------------------------------

field_mapping_analyzer = FieldMappingAnalyzer()

field_mapping = field_mapping_analyzer.analyze(
    model_columns
)


# -----------------------------------------
# 3. Generate descriptions
# -----------------------------------------

description_generator = DescriptionGenerator()

result = description_generator.generate(
    field_mapping=field_mapping,
    model_source=model_source,
    columns_source=columns_source,
)


print("\n=== FINAL FIELD MAPPING ===\n")
print(result.model_dump_json(indent=2))