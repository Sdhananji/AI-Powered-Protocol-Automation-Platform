from app.llm.client import LLMClient
from app.schemas.field_mapping import (
    FieldMappingAnalysis,
    FieldDescriptionAnalysis,
)


class DescriptionGenerator:

    def __init__(self):
        self.llm = LLMClient()

    def generate(
        self,
        field_mapping: FieldMappingAnalysis,
        model_source: str,
        columns_source: str,
    ) -> FieldMappingAnalysis:

        fields = [
            {
                "json_field": field.json_field,
                "data_type": field.data_type,
                "db_column": field.db_column,
            }
            for field in field_mapping.fields
        ]

        prompt = f"""
You are generating API protocol documentation.

Generate a concise description for EVERY JSON field.

MODEL SOURCE:
{model_source}

COLUMNS SOURCE:
{columns_source}

FIELDS:
{fields}

Rules:

1. Return exactly one description for every JSON field.
2. Use the source code as the primary evidence.
3. Do not invent business rules.
4. Keep descriptions concise and suitable for an API
   protocol document.
5. Preserve the exact JSON field names.
6. Do not return data types.
7. Do not return database columns.
8. Your ONLY task is to generate descriptions.

Return only FieldDescriptionAnalysis.
"""

        descriptions = self.llm.generate_structured(
            prompt,
            FieldDescriptionAnalysis
        )

        description_lookup = {
            item.json_field: item.description
            for item in descriptions.descriptions
        }

        # IMPORTANT:
        # Preserve all deterministic Python-generated data.
        for field in field_mapping.fields:
            field.description = description_lookup.get(
                field.json_field
            )

        return field_mapping