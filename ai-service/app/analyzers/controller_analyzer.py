import re

from app.schemas.endpoint import EndpointInfo, ControllerInfo

class ControllerAnalyzer:

    def analyze(self, source_code: str) -> ControllerInfo:

        controller_name = self._extract_controller_name(source_code)
        base_path = self._extract_base_path(source_code)
        endpoints = self._extract_endpoints(source_code, base_path)

        return ControllerInfo(
            controller_name = controller_name,
            base_path = base_path,
            endpoints = endpoints
        )

    def _extract_controller_name(self, source_code: str) -> str:
        pattern = r'class\s+(\w+)\s*'

        match = re.search(pattern, source_code)

        if not match:
            raise ValueError("Controller class name not found")

        return match.group(1)

    def _extract_base_path(self, source_code:str) -> str:
        pattern = r'@RequestMapping\s*\(\s*"([^"]+)"\s*\)'

        match = re.search(pattern, source_code)

        if not match:
            return ""

        return match.group(1)

    def _extract_endpoints(
            self, 
            source_code: str,
            base_path: str
    ) -> list[EndpointInfo]:
        pattern = re.compile(
            r'@(GetMapping|PostMapping|PutMapping|DeleteMapping|PatchMapping)'
            r'\s*\(\s*"([^"]+)"\s*\)'
            r'[\s\S]*?'
            r'\s+(\w+)\s*\('
        )

        endpoints = []

        for match in pattern.finditer(source_code):

            annotation = match.group(1)
            method_path = match.group(2)
            method_name = match.group(3)

            http_method = annotation.replace(
                "Mapping",
                ""
            ).upper()

            full_path = (
                base_path.rstrip("/")
                + "/"
                + method_path.lstrip("/")
            )

            endpoints.append(
                EndpointInfo(
                    http_method=http_method,
                    path=full_path,
                    method_name=method_name
                )
            )

        return endpoints 
        