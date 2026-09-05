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

def test_search_files(tmp_path):

    service_dir = tmp_path/ "service"
    controller_dir = tmp_path/ "controller"

    service_dir.mkdir()
    controller_dir.mkdir()

    service_file = (
        service_dir/ "NostroAccountServiceCoreI.java"
    )

    controller_file = (
        controller_dir/ "NostroAccountControllerCore.java"
    )

    service_file.write_text(
        "interface NostroAccountServiceCoreI {}",
        encoding = "utf-8"
    )
    controller_file.write_text(
        "class NostroAccountControllerCore {}",
        encoding = "utf-8"
    )

    tools = FileTools(str(tmp_path))

    results = tools.search_files(
        "NostroAccountServiceCoreI"
    )

    assert len(results) == 1

    assert results[0] == (
        "service/NostroAccountServiceCoreI.java"
    )

def test_search_code(tmp_path):

    service_dir = tmp_path / "service"
    service_dir.mkdir()

    service_file = (
        service_dir / "NostroAccountServiceCore.java"
    )

    service_file.write_text(
        """
        public class NostroAccountServiceCore
                implements NostroAccountServiceCoreI {
        }
        """,
        encoding="utf-8"
    )

    tools = FileTools(str(tmp_path))

    results = tools.search_code(
        "NostroAccountServiceCoreI"
    )

    assert results == [
        "service/NostroAccountServiceCore.java"
    ]