# Roadmap

原则：**内核保持小**——垂直业务走 YAML/工具文件/扩展点，不进内核。
版本遵循 SemVer；每个里程碑附测试 + [CHANGELOG](CHANGELOG.md) + GitHub Release。

## v0.3.0（下一步）

- [ ] SSE 流式输出（`/chat/stream`）
- [ ] MCP 客户端：把外部 MCP server 工具挂进 registry
- [ ] 接入 eval-pipeline：应用发布门禁调用 `evalpipe gate`

## v0.4.0

- [ ] 多 agent 协作（sub-agents as tools）
- [ ] 长期记忆 / 向量检索
- [ ] Auth 与限流中间件

## 已完成

- [x] v0.1.0：配置驱动五层内核、CLI/HTTP/Docker、OpenAI 兼容 provider、离线测试
- [x] v0.1.1：provider 超时/重试、18 项离线测试、ruff、双语 README、CI、AI-native 边界系统（AGENTS.md + ADR + 注意力预算）、需求规格模板与 badcase 回流入口
- [x] v0.2.0：**mock provider CLI 入口**（`model.provider: mock` + `--agents-dir`）、零 key 离线 demo（examples/offline_demo + GIF）、CI 离线冒烟、25 项离线测试

反馈与 badcase：[docs/badcases/](docs/badcases/)；决策记录：[docs/decisions/](docs/decisions/)；需求入口：[docs/specs/](docs/specs/)。
