from app.analyzers.ai_controller_analyzer import AIControllerAnalyzer


def main():

    analyzer = AIControllerAnalyzer(
        "sample-data"
    )

    result = analyzer.analyze(
        "controllers/NostroAccountControllerCore.java"
    )

    print(result.model_dump_json(indent =2))


if __name__ == "__main__":
    main()