from pathlib import Path

from app.tools.file_tools import FileTools

def test_read_real_nostro_account_controller():

    project_root = (
        Path(__file__).parent.parent / "sample-data"
    )

    tools = FileTools(str(project_root))

    source_code = tools.read_file(
        "controllers/NostroAccountControllerCore.java"
    )

    assert "NostroAccountControllerCore" in source_code
    assert '@RequestMapping("/api/nostroAccount")' in source_code
    assert '@PostMapping("/create")' in source_code
    assert '@PostMapping("/all")' in source_code
    assert '@PostMapping("/update")' in source_code
    assert '@PostMapping("/delete")' in source_code