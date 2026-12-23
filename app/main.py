from fastapi import FastAPI

app = FastAPI(
    title="SmartHelp API",
    description="AI-powered IT support assistant using RAG.",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {
    "status": "ok"
           }
@app.post("/api/v1/questions")
def ask_questions(request: dict):
    return {
        "question": request["question"],
        "answer": "isnt implemented yet"
    }
