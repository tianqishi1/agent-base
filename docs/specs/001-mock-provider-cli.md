# Spec 001: mock provider CLI 入口（零 key 离线体验）

> 一页纸需求规格。来源：仓库所有者 2026-11-29 会话批准（"agent-base 需要 mock provider CLI 入口……搞一下"）。
> 层级 L1（providers/config/CLI 逻辑）；门禁证据 = 离线测试 + CI 冒烟。

## 1. 问题 / 背景

- MockProvider 只供测试注入；CLI `agentbase run` 永远走 OpenAICompatProvider，不配 API key 一步都跑不了。
- 后果：README 快速开始门槛高；无法录离线 demo GIF；CI 无端到端冒烟。

## 2. 非目标

- 不做第二模型抽象（OpenAI 兼容仍是唯一真实模型协议）；不在内核硬编码演示话术。
- 不做 SSE/MCP（路线图 v0.3.0）。

## 3. 验收标准

- [x] `agentbase run --agents-dir examples/offline_demo --agent offline_demo "What time is it? Also compute 365*24"` 零 key 零网络跑通完整 loop，回复含工具验证的 8760。
- [x] YAML `model.provider: mock` + `mock_script`（相对 YAML 目录解析）；未知 provider 加载即报错。
- [x] 新增离线测试全绿；既有 18 项不退化；ruff 全绿。
- [x] CI 增加离线 demo 冒烟步骤。
- [x] README 双语零 key 快速开始 + demo GIF。

## 4. 评测用例

| 用例 | 输入 | 期望（结果 + 证据） | 归因类别 |
|---|---|---|---|
| 离线端到端 | offline_demo + 上述消息 | reply 含 8760；tool_calls 含 current_time/calculator；steps=2 | logic |
| 脚本相对路径 | YAML 在 examples/offline_demo/ | mock_script 解析到同目录 json | context |
| 未知 provider | model.provider: foo | ValueError（加载期失败） | logic |
| CLI 入口 | main(["run","--agents-dir",...]) | exit 0，stdout 含 8760 | logic |

## 5. 风险层级与 Ask-first

- 层级：L1（providers/config/CLI）；Ask-first 触发：无（零新依赖）。

## 6. 涉及沉淀

- 相关 ADR：无新增（mock 为离线替身，同 afterpilot ADR-006 思路）；新坑 → AGENTS.md §5。

## 7. Agent 实现记录

- 方案：ModelSpec 增 provider/mock_script；build_provider 分支；CLI 增 --agents-dir；examples/offline_demo 活样例。
- 门禁结果：见提交与 CI。
