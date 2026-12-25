from fastapi import FastAPI
from app.schemas import QuestionRequest, QuestionResponse
from app.services import generate_answer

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


@app.post("/api/v1/questions", response_model=QuestionResponse)
def ask_questions(request: QuestionRequest):
    return QuestionResponse(
        question=request.question,
        answer=generate_answer(request.question)
    )
