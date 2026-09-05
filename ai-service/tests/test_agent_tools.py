from app.tools.agent_tools import AgentTools


def test_agent_tools_search_files(tmp_path):

    service_dir = tmp_path / "service"
    service_dir.mkdir()

    service_file = service_dir / "NostroAccountServiceCoreI.java"

    service_file.write_text(
        "interface NostroAccountServiceCoreI {}",
        encoding="utf-8"
    )

    tools = AgentTools(str(tmp_path))

    results = tools.search_files(
        "NostroAccountServiceCoreI"
    )

    assert results == [
        "service/NostroAccountServiceCoreI.java"
    ]