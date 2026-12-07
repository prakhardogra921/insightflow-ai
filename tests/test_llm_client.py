
from app.agents.llm_client import OllamaClient


def test_ollama_generation():
    client = OllamaClient()

    response = client.generate(
        prompt="Explain machine learning in two sentences."
    )

    assert isinstance(response, str)
    assert len(response.strip()) > 0
