# Changelog

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.2.1] - 2026-11-30

### Fixed

- 版本元数据与发布线对齐:released v0.2.0 的代码里 `pyproject.toml` / `__version__` 仍停在 0.1.0,
  `pip install` 产物与 GitHub tag 不一致(nightly 巡检发现)。本补丁把两处升到 0.2.1。

### Added

- `tests/test_version.py`:回归断言 `pyproject.toml` 版本 == `agentbase.__version__`,漂移即红。

## [0.2.0] - 2026-11-29

### Added

- Mock provider CLI entry: `model.provider: mock` + `mock_script` (JSON list of assistant messages, resolved relative to the agent YAML); `build_provider` branches without importing the OpenAI SDK.
- CLI `--agents-dir` for `agents` / `run` (default unchanged: `$AGENTBASE_AGENTS_DIR` or `./agents`).
- `examples/offline_demo/`: zero-key, zero-network demo agent with a scripted two-step tool loop; zero-key quickstart in both READMEs + demo GIF (`assets/demo.gif`).
- CI offline demo smoke step; 7 new offline tests (25 total).
- `docs/specs/001-mock-provider-cli.md`: first spec-driven feature intake (owner-approved).

### Changed

- Roadmap renumbered: SSE streaming + MCP client move to v0.3.0; multi-agent / memory / auth to v0.4.0.

## [0.1.1] - 2026-11-29

### Added

- AI-native boundary system: `AGENTS.md` (mission / hard limits / risk tiers L0-L2 / change workflow / traps / verification) + `docs/decisions/` ADR sediment with per-iteration retrieval and write-back.
- `scripts/check_agents_md.py` attention-budget check (root <=150 lines) wired into CI.
- Ask-first layer in `AGENTS.md`: new deps / DB schema / CI & release config / eval baselines require human approval first.
- `docs/specs/` one-page requirement spec template (mandatory for L2 changes).
- `docs/badcases/` human-correction backflow entry point and template.
- `ROADMAP.md` and this changelog.

## [0.1.0] - 2026-11-27

First tagged release.

### Added

- Config-driven 5-layer kernel: loop / tools / providers / memory / server; a new agent = one YAML + an optional tool file.
- OpenAI-compatible providers (DeepSeek / Qwen DashScope / OpenAI / Kimi / Ollama / vLLM) with timeout/retry knobs (`timeout_s`, `max_retries`).
- `@tool` decorator with auto JSON Schema; built-in time / calculator / sandboxed files / HTTP GET tools.
- CLI (`agentbase run/serve/agents`), HTTP API (FastAPI), Dockerfile; session resume and per-step traces.
- 18 offline tests (MockProvider, no API key), ruff lint, CI (lint + dual-version tests).
- Bilingual README (English / 简体中文), MIT license.
