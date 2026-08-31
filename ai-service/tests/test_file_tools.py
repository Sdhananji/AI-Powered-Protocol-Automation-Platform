from pathlib import Path

import pytest

from app.tools.file_tools import FileTools

def test_read_file(tmp_path):
    test_file = tmp_path / "Example.java"

    test_file.write_text(
        "public class Example {}",
        encoding = "utf-8"
    )

    tools = FileTools(str(tmp_path))

    result = tools.read_file("Example.java")
    assert result == "public class Example {}"

    def test_read_file_outside_project_is_rejected(tmp_path):

        project_file = tmp_path / "Example.java"

        project_file.write_text(
            "public class Example {}",
            encoding = "utf-8"
        )

        outside_file = tmp_path.parent / "secret.txt"

        outside_file.write_text(
            "secret", 
            encoding = "utf-8"
        )

        tools = FileTools(str(tmp_path))

        with pytest.raises(PermissionError):
            tools.read_file(str(outside_file))