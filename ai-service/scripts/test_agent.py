from pathlib import Path

from app.agents.codebase_agent import CodebaseAgent


PROJECT_ROOT = Path(__file__).resolve().parent.parent / "sample-data"

agent = CodebaseAgent(str(PROJECT_ROOT))

result = agent.run(
    """
    Analyze NostroAccountControllerCore.java and trace
    the dependencies that are actually supported by the
    available source files.

    Follow this process:

    1. Find and read the controller.
    2. Identify the service interface and service methods
       used by the controller.
    3. Find the service implementation if it exists.
    4. Read the relevant service implementation.
    5. Identify the model/entity classes directly referenced
       by the controller or service.
    6. Find and read those model/entity files if they exist.

    Tool usage rules:

    - Use search_files when you know a class or file name.
    - Use search_code when you need to find an exact class,
      method, interface, or implementation reference.
    - Use read_file when you have found a relevant file.
    - Do not search for generic terms such as "service",
      "model", "Entity", or "M98".
    - Do not repeatedly search for the same information.
    - Do not guess file names or dependencies.
    - If a required file cannot be found, clearly report
      that it was not found and continue with the evidence
      that is available.
    - Stop investigating when the relevant dependency
      information has been collected.
    - Do not modify any files.

    Return:

    1. Controller
    2. Endpoints
    3. Service dependencies
    4. Service implementation
    5. Model/entity dependencies
    6. Dependency chain
    7. Files that could not be found
    """
)
print("\n=== AGENT RESULT ===\n")
print(result)