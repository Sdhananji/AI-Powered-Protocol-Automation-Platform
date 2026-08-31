from pathlib import Path

from app.analyzers.controller_service import ControllerAnalysisService

def test_analyze_real_controller():

    project_root = (
        Path(__file__).parent.parent / "sample-data"
    )

    service = ControllerAnalysisService(
        str(project_root)
    )

    result = service.analyze(
        "controllers/NostroAccountControllerCore.java"
    )

    assert result.controller_name == "NostroAccountControllerCore"
    assert result.base_path == "/api/nostroAccount"
    assert len(result.endpoints) == 4
    assert result.endpoints[0].path == (
        "/api/nostroAccount/create"
    )

    assert result.endpoints[1].path == (
        "/api/nostroAccount/all"
    )

    assert result.endpoints[2].path == (
        "/api/nostroAccount/update"
    )

    assert result.endpoints[3].path == (
        "/api/nostroAccount/delete"
    )