# ADR-001: OpenAI 兼容协议作为唯一模型抽象

- 状态: 已采纳
- 日期: 2026-11-29（沉淀自既有设计与实现）

## 背景

需要支持 DeepSeek/通义/OpenAI/Kimi/Ollama/vLLM 任意切换。

## 决策

providers 层只认 OpenAI 兼容 chat completions；换服务商只改 YAML 的 base_url/api_key_env/name。

## 理由

一个协议覆盖全部主流与本地推理；避免每接一家写一个适配器。

## 演进

流式输出与 MCP 客户端在路线图；不改变协议抽象。
