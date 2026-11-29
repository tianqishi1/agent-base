"""Offline mock-provider CLI entry: zero key, zero network (spec 001)."""
import json
from pathlib import Path

import pytest

from agentbase.cli import main
from agentbase.config import AgentSpec, load_agent
from agentbase.loop import AgentLoop
from agentbase.providers import MockProvider, build_provider

EXAMPLES = Path(__file__).resolve().parents[1] / "examples" / "offline_demo"


@pytest.fixture(autouse=True)
def _dirs(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENTBASE_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("AGENTBASE_WORKSPACE", str(tmp_path / "ws"))
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_build_provider_mock_without_sdk():
    spec = AgentSpec.from_dict({"name": "m", "model": {"provider": "mock"}})
    assert isinstance(build_provider(spec.model), MockProvider)


def test_unknown_provider_fails_at_load():
    with pytest.raises(ValueError, match="unknown model.provider"):
        AgentSpec.from_dict({"name": "m", "model": {"provider": "foo"}})


def test_mock_script_resolved_relative_to_yaml():
    spec = load_agent(EXAMPLES / "offline_demo.yaml")
    assert spec.model.provider == "mock"
    assert Path(spec.model.mock_script).name == "mock_script.json"
    assert Path(spec.model.mock_script).is_file()


def test_offline_loop_end_to_end():
    spec = load_agent(EXAMPLES / "offline_demo.yaml")
    result = AgentLoop(spec).run("What time is it? Also compute 365*24")
    assert "8760" in result.reply
    assert {t["name"] for t in result.tool_calls} == {"current_time", "calculator"}
    assert result.steps == 2


def test_cli_zero_key_run(capsys):
    code = main(["run", "--agents-dir", str(EXAMPLES), "--agent", "offline_demo",
                 "What time is it? Also compute 365*24"])
    assert code == 0
    assert "8760" in capsys.readouterr().out


def test_cli_agents_dir_listing(capsys):
    code = main(["agents", "--agents-dir", str(EXAMPLES)])
    assert code == 0
    assert "offline_demo" in capsys.readouterr().out


def test_mock_script_arguments_are_json_strings():
    script = json.loads((EXAMPLES / "mock_script.json").read_text(encoding="utf-8"))
    for msg in script:
        for tc in msg.get("tool_calls", []):
            json.loads(tc["function"]["arguments"])  # must parse
