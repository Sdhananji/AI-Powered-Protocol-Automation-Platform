from pathlib import Path

from app.analyzers.model_columns_analyzer import ModelColumnsAnalyzer


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent / "sample-data"
)

analyzer = ModelColumnsAnalyzer(
    str(PROJECT_ROOT)
)

result = analyzer.analyze(
    model_file="model/M98_NOSTRO_ACCOUNT.java",
    columns_file="columns/M98NostroAccountColumns.java"
)

print("\n=== MODEL + COLUMNS ANALYSIS ===\n")
print(result.model_dump_json(indent=2))