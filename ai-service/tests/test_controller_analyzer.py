from app.analyzers.controller_analyzer import ControllerAnalyzer
from pathlib import Path

def test_analyze_nostro_account_controller():
    controller_path = (
        Path(__file__).parent.parent
        / "sample-data"
        / "controllers"
        / "NostroAccountControllerCore.java"
    )

    source_code = controller_path.read_text(encoding = "utf-8")

    analyzer = ControllerAnalyzer()

    result = analyzer.analyze(source_code)

    assert result.controller_name == "NostroAccountControllerCore"
    assert result.base_path == "/api/nostroAccount"
    assert len(result.endpoints) == 4

    assert result.endpoints[0].http_method == "POST"
    assert result.endpoints[0].path == "/api/nostroAccount/create"
    assert result.endpoints[0].method_name == "createNostroAccount"

    assert result.endpoints[1].http_method == "POST"
    assert result.endpoints[1].path == "/api/nostroAccount/all"
    assert result.endpoints[1].method_name == "getAllNostroAccounts"

    assert result.endpoints[2].http_method == "POST"
    assert result.endpoints[2].path == "/api/nostroAccount/update"
    assert result.endpoints[2].method_name == "updateNostroAccount"

    assert result.endpoints[3].http_method == "POST"
    assert result.endpoints[3].path == "/api/nostroAccount/delete"
    assert result.endpoints[3].method_name == "deleteNostroAccount"