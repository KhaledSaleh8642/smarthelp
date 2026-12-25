import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

@pytest.mark.parametrize("question", [
    "Why is my VPN not working?",
    "How do I install Docker?",
    "How do I reset my password?"
])

def test_valid_question(question):
    response = client.post(
        "/api/v1/questions",
        json={"question": question}
    )

    assert response.status_code == 200
    assert response.json()["question"] == question
    assert response.json()["answer"] == "Ai is not generated yet"

@pytest.mark.parametrize("payload", [
    {},
    {"question": 123},
    {"question": "a" * 1001},
    {"question": ""}
])

def test_invalid_question(payload: dict):
    response = client.post("/api/v1/questions",
                           json=payload)
    assert response.status_code == 422

