from app.llm.client import LLMClient

def main():

    client = LLMClient()

    response = client.generate(
        "Explain in one sentence what a Spring Boot REST controller is."
    )

    print(response)

if __name__ == "__main__":
    main()