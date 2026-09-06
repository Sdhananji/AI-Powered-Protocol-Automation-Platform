from pathlib import Path

from app.agents.codebase_agent import CodebaseAgent


PROJECT_ROOT = Path(__file__).resolve().parent.parent / "sample-data"

agent = CodebaseAgent(str(PROJECT_ROOT))
result = agent.run(
    """
    Analyze NostroAccountControllerCore.java and trace
    the dependencies needed to understand its API behavior.

    Investigation process:

    1. Find and read the controller.
    2. Identify the service interface and methods used.
    3. Find and read the service implementation.
    4. Identify the handler, validation, model/entity,
       repository/DAO, and columns classes directly referenced
       by the relevant service methods.
    5. Find and read those files when they exist.

    Tool rules:

    - Use search_files when you know a class or file name.
    - Use search_code when you need to locate a class,
      method, interface implementation, or code reference.
    - Use read_file only after finding a relevant file.
    - Search for exact class or method names.
    - Do not search generic terms such as "service",
      "model", "Entity", "M98", or "handler".
    - Do not repeat an identical search.
    - If an exact dependency cannot be found after searching
      by its class name and code reference, mark it as
      "not found" and continue.
    - Do not guess alternative filenames.
    - Do not invent dependencies or file paths.
    - Stop once the relevant dependency chain has been
      investigated or the available evidence is exhausted.
    - Do not modify any files.

    Focus on dependencies that are actually relevant to the
    controller's endpoint operations.

    At the end, summarize:
    - Controller
    - Endpoints
    - Service interface
    - Service implementation
    - Handler dependencies
    - Validation dependencies
    - Model/entity dependencies
    - Columns/mapping dependencies
    - Files not found
    - Dependency chain
    """
)

print("\n=== AGENT RESULT ===\n")
print(result["answer"])

print("\n=== AGENT EVIDENCE ===\n")

for item in result["evidence"]:
    print(f"Tool: {item['tool']}")
    print(f"Arguments: {item['arguments']}")
    print(f"Result: {item['result']}")
    print("-" * 60)