from google import genai
from google.genai import types
import os


class LLMClient:

    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if response.text is None:
            raise RuntimeError(
                "Gemini returned an empty response"
            )

        return response.text

    def generate_structured(self, prompt: str, response_schema):
        response = self.client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": response_schema,
            },
        )

        return response.parsed

    def generate_with_tools(self, prompt: str, tools):

        tool_map = {
            tool.__name__: tool
            for tool in tools
        }

        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(
                        text=prompt
                    )
                ],
            )
        ]

        config = types.GenerateContentConfig(
            tools=tools,
            automatic_function_calling=(
                types.AutomaticFunctionCallingConfig(
                    disable=True
                )
            ),
        )

        evidence = []

        # Maximum number of Gemini reasoning rounds
        max_iterations = 10

        # Maximum number of actual tool calls
        max_tool_calls = 15

        # Store previously executed tool calls
        # so the agent cannot repeatedly execute
        # the exact same call.
        visited_calls = set()

        tool_call_count = 0

        for _ in range(max_iterations):

            response = self.client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents,
                config=config,
            )

            model_content = response.candidates[0].content

            function_calls = [
                part.function_call
                for part in model_content.parts
                if part.function_call is not None
            ]

            # -------------------------------------------------
            # No tool call means Gemini has finished reasoning.
            # -------------------------------------------------
            if not function_calls:

                if response.text is None:
                    raise RuntimeError(
                        "Gemini returned neither a tool call "
                        "nor text"
                    )

                return {
                    "answer": response.text,
                    "evidence": evidence
                }

            # Add Gemini's tool-call message to conversation
            contents.append(model_content)

            function_response_parts = []

            # -------------------------------------------------
            # Execute each requested tool call
            # -------------------------------------------------
            for function_call in function_calls:

                function_name = function_call.name
                function_args = dict(function_call.args)

                print(
                    f"[AGENT] Calling {function_name}"
                    f"({function_args})"
                )

                # -------------------------------------------------
                # Create a unique identifier for this tool call.
                #
                # Example:
                # search_files({"query": "NostroAccountService"})
                #
                # Calling the exact same thing again will be
                # detected as a duplicate.
                # -------------------------------------------------
                try:
                    call_key = (
                        function_name,
                        tuple(
                            sorted(
                                function_args.items()
                            )
                        )
                    )
                except TypeError:
                    # Fallback for unusual/unhashable arguments
                    call_key = (
                        function_name,
                        str(function_args)
                    )

                # -------------------------------------------------
                # Duplicate call protection
                # -------------------------------------------------
                if call_key in visited_calls:

                    result = {
                        "error": (
                            "This exact tool call was already "
                            "executed. Do not repeat it. "
                            "Continue using the existing evidence."
                        )
                    }

                    print(
                        "[AGENT] Skipping duplicate call: "
                        f"{function_name}"
                    )

                else:

                    visited_calls.add(call_key)

                    tool_call_count += 1

                    print(
                        f"[AGENT] Tool call count: "
                        f"{tool_call_count}/{max_tool_calls}"
                    )

                    # -------------------------------------------------
                    # Global tool-call budget
                    # -------------------------------------------------
                    if tool_call_count > max_tool_calls:

                        return {
                            "answer": (
                                "Investigation stopped because "
                                "the maximum tool-call budget "
                                "was reached."
                            ),
                            "evidence": evidence
                        }

                    # -------------------------------------------------
                    # Unknown tool
                    # -------------------------------------------------
                    if function_name not in tool_map:

                        result = {
                            "error": (
                                f"Unknown tool: "
                                f"{function_name}"
                            )
                        }

                    # -------------------------------------------------
                    # Execute the actual Python tool
                    # -------------------------------------------------
                    else:

                        try:

                            result = tool_map[function_name](
                                **function_args
                            )

                        except Exception as exc:

                            result = {
                                "error": str(exc)
                            }

                # -------------------------------------------------
                # Print tool result
                # -------------------------------------------------
                print(
                    f"[AGENT] Tool result: {result}"
                )

                # -------------------------------------------------
                # Save evidence
                # -------------------------------------------------
                evidence.append(
                    {
                        "tool": function_name,
                        "arguments": function_args,
                        "result": result
                    }
                )

                # -------------------------------------------------
                # Send tool result back to Gemini
                # -------------------------------------------------
                function_response_parts.append(
                    types.Part.from_function_response(
                        name=function_name,
                        response={
                            "result": result
                        },
                    )
                )

            # -------------------------------------------------
            # Add tool results to the conversation
            # -------------------------------------------------
            contents.append(
                types.Content(
                    role="user",
                    parts=function_response_parts,
                )
            )

        # -------------------------------------------------
        # Gemini used all reasoning iterations.
        # -------------------------------------------------
        raise RuntimeError(
            "Agent exceeded maximum tool-calling iterations"
        )