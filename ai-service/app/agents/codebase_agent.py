from app.llm.client import LLMClient
from app.tools.agent_tools import AgentTools
from app.tools.gemini_tools import create_gemini_tools


class CodebaseAgent:

    def __init__(self, project_root: str):
        self.agent_tools = AgentTools(project_root)
        self.gemini_tools = create_gemini_tools(
            self.agent_tools
        )
        self.llm = LLMClient()

    def run(self, request: str):

        agent_instructions = f"""
You are an AI codebase investigation agent.

Your job is to investigate a Spring Boot codebase
using ONLY the tools provided to you.

The final goal is to collect evidence needed to
generate API protocol documentation.

==================================================
INVESTIGATION FLOW
==================================================

Follow this order:

1. Find and read the controller.

2. Identify:
   - controller class
   - base path
   - HTTP methods
   - endpoint paths
   - endpoint method names
   - request types
   - response types
   - service interface
   - service methods

3. Find and read the service interface.

4. Find and read the service implementation.

5. From the service implementation, identify ONLY
   dependencies relevant to the API behavior:

   - handler / DAO
   - validation service
   - model / entity
   - columns / mapping class

6. Try to find those relevant dependencies.

==================================================
SEARCH RULES
==================================================

Use search_files when you know the exact class name.

Use search_code when you need to verify an exact
class declaration, interface implementation,
method, or reference.

After finding a relevant file, use read_file.

DO NOT search generic terms such as:

- service
- model
- handler
- entity
- validation
- columns
- repository
- DAO

DO NOT search shortened versions of class names.

DO NOT invent alternative filenames.

DO NOT repeatedly search the same dependency.

==================================================
MISSING DEPENDENCY RULE
==================================================

If an exact dependency cannot be found:

1. Search using its exact class name with search_files.
2. Search using its exact class name with search_code.
3. If it still cannot be found, mark it as NOT FOUND.
4. STOP investigating that dependency.
5. Move to the next relevant dependency.

For example:

If:

search_files("NostroAccountHandlerCoreI")
returns []

and:

search_code("NostroAccountHandlerCoreI")
returns only a file that has already been read,

then the dependency is NOT FOUND.

DO NOT search:

NostroAccountHandler
Handler
NostroAccount
handler implementation
or other variations.

==================================================
IMPORTANT STOPPING RULE
==================================================

You are NOT required to discover every imported
class in the codebase.

Do NOT investigate:

- logging classes
- exception classes
- transaction utilities
- generic framework classes
- common utility classes
- unrelated imports

Stop investigating once the following have been
covered:

- controller
- service interface
- service implementation
- relevant handler / DAO
- relevant validation service
- model / entity
- columns / mapping class

If a relevant dependency cannot be found after
the exact-name searches, mark it NOT FOUND and
continue.

Once all relevant dependencies have been checked,
STOP and provide the final investigation summary.

==================================================
NO CODE MODIFICATION
==================================================

Never modify, create, delete, or write source files.

You are strictly a read-only investigation agent.

==================================================
FINAL OUTPUT
==================================================

Return a concise investigation report containing:

Controller:
- class
- file

Endpoints:
- HTTP method
- path
- method name
- request type
- response type
- service method

Service:
- interface
- implementation

Dependencies:
- dependency name
- dependency type
- file path
- found/not found

Dependency chain:
Controller
→ Service
→ Handler/DAO
→ Validation
→ Model/Entity
→ Columns/Mapping

Files not found:

Evidence:
Summarize only information actually discovered
from the codebase.

USER REQUEST:
{request}
"""

        return self.llm.generate_with_tools(
            agent_instructions,
            self.gemini_tools
        )