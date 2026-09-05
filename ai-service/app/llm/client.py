from google import genai
import os

from google.genai import types



class LLMClient:

    def __init__(self):
        self.client = genai.Client(
            api_key = os.getenv("GEMINI_API_KEY")
        )

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents = prompt
        )

        if response.text is None:
            raise RuntimeError("Gemini returned an empty response")

    def generate_structured(self, prompt: str, response_schema):
        response = self.client.models.generate_content(
            model = "gemini-3.5-flash-lite",
            contents = prompt,
            config = {
                "response_mime_type": "application/json",
                "response_schema": response_schema
            },
        )

        return response.parsed

    def generate_with_tools(self, prompt: str, tools) -> str:

        tool_map = {
            tool.__name__: tool
            for tool in tools
        }

        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=prompt)
                ],
            )
        ]

        config = types.GenerateContentConfig(
            tools=tools,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=True
            ),
        )

        max_iterations = 10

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

            # No tool call means Gemini has produced the final answer
            if not function_calls:
                if response.text is None:
                    raise RuntimeError(
                        "Gemini returned neither a tool call nor text"
                    )

                return response.text

            # Add Gemini's function-call message to the conversation
            contents.append(model_content)

            function_response_parts = []

            for function_call in function_calls:

                function_name = function_call.name
                function_args = dict(function_call.args)

                print(
                    f"[AGENT] Calling {function_name}"
                    f"({function_args})"
                )

                if function_name not in tool_map:
                    result = {
                        "error": f"Unknown tool: {function_name}"
                    }
                else:
                    try:
                        result = tool_map[function_name](
                            **function_args
                        )
                    except Exception as exc:
                        result = {
                            "error": str(exc)
                        }

                print(f"[AGENT] Tool result: {result}")

                function_response_parts.append(
                    types.Part.from_function_response(
                        name=function_name,
                        response={
                            "result": result
                        },
                    )
                )

            # Send all tool results back to Gemini
            contents.append(
                types.Content(
                    role="user",
                    parts=function_response_parts,
                )
            )

        raise RuntimeError(
            "Agent exceeded maximum tool-calling iterations"
        )