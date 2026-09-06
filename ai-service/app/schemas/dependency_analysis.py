from pydantic import BaseModel


class Dependency(BaseModel):
    name: str
    dependency_type: str
    file_path: str | None = None
    found: bool = False


class DependencyAnalysis(BaseModel):
    controller: Dependency
    model: Dependency
    dao: Dependency
    columns: Dependency