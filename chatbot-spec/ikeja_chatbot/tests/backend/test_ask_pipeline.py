from fastapi.testclient import TestClient
from ikeja_chatbot.backend.app.main import app


def test_ask_fallback():
    client = TestClient(app)
    resp = client.post('/api/ask', json={'question': 'Hello world'})
    assert resp.status_code == 200
    data = resp.json()
    assert 'answer' in data

