from pydantic import BaseModel


class FieldDescription(BaseModel):
    json_field: str
    description: str


class FieldDescriptionAnalysis(BaseModel):
    descriptions: list[FieldDescription]


class FieldMapping(BaseModel):
    json_field: str
    data_type: str
    description: str | None = None
    db_column: str | None = None
    db_data_type: str | None = None


class FieldMappingAnalysis(BaseModel):
    fields: list[FieldMapping]