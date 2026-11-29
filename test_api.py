from fastapi.testclient import TestClient
import app
client=TestClient(app.app)
def test_empty_ingest():
    assert client.post("/ingest",json={"documents":{"a":" "}}).status_code==422
def test_blank_question():
    assert client.post("/ask",json={"question":" "}).status_code==422
def test_missing_index(monkeypatch):
    monkeypatch.setattr(app,"index",None)
    assert client.post("/ask",json={"question":"hello"}).status_code==409
