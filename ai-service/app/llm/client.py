from google import genai
import os

class LLMClient:

    def __init__(self):
        self.client = genai.Client(
            api_key = os.getenv("GEMINI_API_KEY")
        )


    def generate(self, prompt: str) ->str:
        response = self.client.models.generate_content(
            model = "gemini-3.6-flash",
            contents = prompt
        )

        if response.text is None:
            raise RuntimeError("Gemini returned an empty response")

        return response.text