from app.services import generate_answer


def test_generate_answer():
    result = generate_answer("Why is my VPN not working?")

    assert result == "Ai is not generated yet"