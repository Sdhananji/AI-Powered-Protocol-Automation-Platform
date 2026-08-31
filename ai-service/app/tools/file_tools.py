from pathlib import Path

class FileTools:

    def __init__(self, project_root: str):
        self.project_root = Path(project_root).resolve()

    def read_file(self, file_path: str) -> str:
        path = Path(file_path)

        if not path.is_absolute():
            path = self.project_root / path

        path = path.resolve()

        if not self._is_allowed(path):
            raise PermissionError(
                "File is outside the allowed project directory"
            )

        if not path.exists():
            raise FileNotFoundError(
                f"File not found : {file_path}"
            )

        if not path.is_file():
            raise ValueError(
                f"Path is not a file : {file_path}"
            )

        return path.read_text(encoding="utf-8")

    def _is_allowed(self, path: Path) -> bool:
        try:
            path.relative_to(self.project_root)
            return True
        except ValueError:
            return False