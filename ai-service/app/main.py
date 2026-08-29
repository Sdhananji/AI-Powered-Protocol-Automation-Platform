from fastapi import FastAPI

app = FastAPI(
    title = "Protocol Automation AI SErvice",
    version = "1.0.0"
)

@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "AI Service"
    }