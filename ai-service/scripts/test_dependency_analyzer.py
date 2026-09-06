from pathlib import Path

from app.analyzers.dependency_analyzer import DependencyAnalyzer
from app.tools.agent_tools import AgentTools


PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent / "sample-data"
)

agent_tools = AgentTools(str(PROJECT_ROOT))

analyzer = DependencyAnalyzer(
    str(PROJECT_ROOT)
)


# ---------------------------------------------------------
# Read actual source files
# ---------------------------------------------------------

controller_file = (
    "controllers/NostroAccountControllerCore.java"
)

service_file = (
    "services/NostroAccountServiceCore.java"
)

dao_file = (
    "dao/M98NostroAccountDAO.java"
)


controller_source = agent_tools.read_file(
    controller_file
)

service_source = agent_tools.read_file(
    service_file
)

dao_source = agent_tools.read_file(
    dao_file
)


# ---------------------------------------------------------
# Build evidence
# ---------------------------------------------------------

dependency_information = f"""
CONTROLLER
File: {controller_file}

{controller_source}


SERVICE
File: {service_file}

{service_source}


DAO
File: {dao_file}

{dao_source}
"""


# ---------------------------------------------------------
# Analyze
# ---------------------------------------------------------

result = analyzer.analyze(
    controller_name="NostroAccountControllerCore",
    controller_file=controller_source,
    investigation_evidence=dependency_information
)


print("\n=== DEPENDENCY ANALYSIS ===\n")

print(
    result.model_dump_json(
        indent=2
    )
)