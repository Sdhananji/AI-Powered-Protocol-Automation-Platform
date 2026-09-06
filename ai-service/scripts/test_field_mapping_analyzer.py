from pathlib import Path

from app.analyzers.model_columns_analyzer import (
    ModelColumnsAnalyzer,
)
from app.analyzers.field_mapping_analyzer import (
    FieldMappingAnalyzer,
)


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent / "sample-data"
)


# First: extract Model + Columns
model_columns_analyzer = ModelColumnsAnalyzer(
    str(PROJECT_ROOT)
)

model_columns = model_columns_analyzer.analyze(
    model_file="model/M98_NOSTRO_ACCOUNT.java",
    columns_file="columns/M98NostroAccountColumns.java",
)


# Second: normalize them
field_mapping_analyzer = FieldMappingAnalyzer()

result = field_mapping_analyzer.analyze(
    model_columns
)


print("\n=== FIELD MAPPING ANALYSIS ===\n")
print(result.model_dump_json(indent=2))