from app.schemas.field_mapping import (
    FieldMapping,
    FieldMappingAnalysis,
)
from app.schemas.model_columns_analysis import (
    ModelColumnsAnalysis,
)


class FieldMappingAnalyzer:

    def analyze(
        self,
        model_columns: ModelColumnsAnalysis,
    ) -> FieldMappingAnalysis:

        # Create lookup:
        # JSON field -> database column
        column_lookup = {
            mapping.field_name: mapping.column_name
            for mapping in model_columns.column_mappings
        }

        fields = []

        for model_field in model_columns.model_fields:

            annotation = model_field.annotation or ""

            # Extract JSON field from @JsonProperty("...")
            json_field = self._extract_json_property(annotation)

            # Ignore fields marked with @JsonIgnore
            if "@JsonIgnore" in annotation:
                continue

            # If no JsonProperty exists, use Java field name
            if json_field is None:
                json_field = model_field.field_name

            db_column = column_lookup.get(json_field)

            fields.append(
                FieldMapping(
                    json_field=json_field,
                    data_type=model_field.java_type,
                    description=None,
                    db_column=db_column,
                    db_data_type=self._get_db_data_type(
                        model_field.java_type),
                )
            )

        return FieldMappingAnalysis(fields=fields)

    @staticmethod
    def _extract_json_property(
        annotation: str,
    ) -> str | None:

        prefix = '@JsonProperty("'

        if prefix not in annotation:
            return None

        start = annotation.find(prefix) + len(prefix)
        end = annotation.find('"', start)

        if end == -1:
            return None

        return annotation[start:end]

    @staticmethod
    def _get_db_data_type(java_type: str) -> str | None:
        type_mapping = {
            "String": "varchar",
            "Integer": "int4",
            "Long": "int8",
            "Boolean": "bool",
            "BigDecimal": "numeric",
            "LocalDate": "date",
            "LocalDateTime": "timestamp",
        }

        return type_mapping.get(java_type)