"""SSE streaming: loop on_event hook + /chat/stream endpoint."""
import json

import pytest
from fastapi.testclient import TestClient

from agentbase import server
from agentbase.config import AgentSpec
from agentbase.loop import AgentLoop, RunResult
from agentbase.providers import MockProvider


def test_loop_on_event_emits_steps_and_tools(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENTBASE_DATA_DIR", str(tmp_path))
    provider = MockProvider([
        {"role": "assistant", "content": "", "tool_calls": [
            {"id": "c1", "type": "function",
             "function": {"name": "calculator", "arguments": json.dumps({"expression": "6*7"})}}]},
        {"role": "assistant", "content": "42"},
    ])
    events = []
    loop = AgentLoop(AgentSpec(name="t", tools=["*"]), provider=provider)
    res = loop.run("6*7?", on_event=events.append)
    assert res.reply == "42"
    assert any("assistant" in e for e in events)
    assert any(e.get("tool") == "calculator" for e in events)


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENTBASE_AGENTS_DIR", str(tmp_path))
    (tmp_path / "a.yaml").write_text("name: stub\n", encoding="utf-8")

    class StubLoop:
        def __init__(self, spec):
            self.spec = spec

        def run(self, message, session_id=None, on_event=None):
            if on_event:
                on_event({"step": 1, "assistant": {"role": "assistant", "content": "hi"}})
            return RunResult(reply="hi", session_id="s1", steps=1)

    monkeypatch.setattr(server, "AgentLoop", StubLoop)
    with TestClient(server.app) as c:
        yield c


def test_stream_endpoint_sse(client):
    with client.stream("POST", "/chat/stream", json={"agent": "stub", "message": "x"}) as r:
        assert r.status_code == 200
        assert r.headers["content-type"].startswith("text/event-stream")
        body = "".join(r.iter_text())
    assert "event: step" in body and "event: done" in body
    assert '"reply": "hi"' in body or '"reply":"hi"' in body
