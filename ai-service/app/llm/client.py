from google import genai
import os

class LLMClient:

    def __init__(self):
        self.client = genai.Client(
            api_key = os.getenv("GEMINI_API_KEY")
        )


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