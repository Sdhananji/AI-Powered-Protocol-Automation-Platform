from pydantic import BaseModel

class EndpointInfo(BaseModel):
    http_method: str
    path: str
    method_name: str

class ControllerInfo(BaseModel):
    controller_name: str
    base_path: str
    endpoints: list[EndpointInfo]