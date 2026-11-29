# AGENTS.md — agent-base 仓库边界（对任何在此仓库工作的 AI agent 强制生效）

## 0. 使命与非目标

通用 agent 底座：**新 agent = 一个 YAML + 可选一个工具文件**，不动内核。
非目标：不做垂直成品 agent；不做多 agent 编排框架（路线图项）；内核保持小。

## 1. 硬约束（不可协商）

1. **内核五层**（loop/tools/providers/memory/server）只为 bug 修复与通用能力改动；

   垂直业务一律走 YAML/工具文件/扩展点，禁止把业务逻辑硬编码进内核。

2. 文件工具必须留在 `AGENTBASE_WORKSPACE` 沙箱内；**禁止放宽路径穿越检查**。
3. 工具异常必须变成 `ERROR: ...` 文本回传模型自纠错，不得炸循环；`max_steps` 护栏不得移除。
4. OpenAI 兼容协议是唯一模型抽象；禁止在 loop 引入厂商专有 SDK 分支。
5. 密钥/.env/sessions/traces 不入库；测试必须离线可跑（MockProvider）。

## 2. 风险分层（人参与边界）

| 层 | 变更类型 | 门禁 | 人 |
|---|---|---|---|
| L0 | 文档、测试新增、YAML 人设话术 | pytest+ruff 全绿 | 自动合并 |
| L1 | loop/tools/providers 逻辑 | 全绿+归因说明 | 异步审证据 |
| L2 | 沙箱边界、max_steps、新增外部写操作工具、**本文件** | — | 必须人审 |

AI 不得自行放宽本文件的约束（宪法不可自修）。

## 2.5 Ask-first（先问人，再动手）

以下变更无论层级，必须先问人并获同意再动手：新增依赖（运行时/开发）；DB schema/迁移；
CI/发布配置；评测基线/阈值/judge 校准种子；新增外部写操作；放宽硬约束或修改本文件。
L2 变更还必须先填 `docs/specs/TEMPLATE.md`（一页纸规格，人写意图与验收，批准后才动代码）。

## 3. 变更流程（每次迭代必须走）

1. 读边界链：本文件 → 被改模块的 AGENTS.md（如有）。
2. 检索沉淀：`docs/decisions/` 相关 ADR + `tests/` 既有失败用例（按需，不全量加载）。
3. 提案 = 代码变更 + 评测/测试用例**同一提交**；回归用例并入所属模块套件。
4. 跑门禁（§6）。
5. 按 §2 路由：L0 自动 / L1 人审证据 / L2 人批准。
6. 回写沉淀：新决策→新 ADR；新坑→§5；失败→测试用例。

## 4. 沉淀地图

- `docs/decisions/`：为什么这么做、否决过什么（变更前检索）。
- `tests/`：可执行行为边界（跑，不读）。
- `examples/custom_tool_demo/`：扩展方式的活样例。
- git 历史：搜索，不加载。
- `docs/specs/`：一页纸需求规格（L2 强制；人写意图+验收，agent 写实现+回归）。
- `docs/badcases/`：人工纠正 → 候选评测用例回流（模板见 docs/badcases/TEMPLATE.md）。

## 5. 坑（已知误导点）

- openai SDK 是**懒加载**（providers.py 内 import）；移到模块顶部会破坏无 SDK 离线测试。
- `builtin_tools` 靠 import 副作用注册；删"未使用"导入会丢内置工具（保留 noqa: F401）。
- `loop._build_registry` 经全局 registry 加载自定义模块，有全局副作用；白名单在加载后筛选。
- `save_history(messages[1:])` 故意不持久化 system prompt；不要"修复"。
- YAML env 插值只支持 `${大写名:-默认}`；小写变量名不生效。
- README/文档命令必须跨平台；禁止硬编码本机绝对路径。
- `provider: mock` 是离线脚本替身（examples/offline_demo），不是第二模型抽象；mock_script 相对 YAML 目录解析，脚本 arguments 必须是 JSON 字符串。

## 6. 验证命令

```bash
pip install -e ".[dev]"
python -m pytest -q          # 25 项，全离线，无需 API key
ruff check src tests
python scripts/check_agents_md.py   # 边界文件注意力预算
```
