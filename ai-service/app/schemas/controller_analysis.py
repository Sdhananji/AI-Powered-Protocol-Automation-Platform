from pydantic import BaseModel

class AIEndpointAnalysis(BaseModel):
    http_method: str
    path: str
    method_name: str
    request_type: str | None = None
    response_type: str | None = None
    service_class: str | None = None
    service_method : str | None = None
    description: str | None = None

class AIControllerAnalysis(BaseModel):
    controller_name: str
    base_path: str
    endpoints: list[AIEndpointAnalysis]