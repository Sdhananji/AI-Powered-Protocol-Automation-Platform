from pydantic import BaseModel


class ModelField(BaseModel):
    field_name: str
    java_type: str
    annotation: str | None = None


class ColumnMapping(BaseModel):
    field_name: str
    column_name: str
    description: str | None = None


class ModelColumnsAnalysis(BaseModel):
    model_name: str
    model_fields: list[ModelField]
    columns_class_name: str
    column_mappings: list[ColumnMapping]