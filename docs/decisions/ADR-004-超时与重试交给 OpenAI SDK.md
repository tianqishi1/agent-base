# ADR-004: 超时与重试交给 OpenAI SDK

- 状态: 已采纳
- 日期: 2026-11-29（沉淀自既有设计与实现）

## 背景

网络抖动/429/5xx 需要韧性，自写退避易错。

## 决策

ModelSpec 暴露 timeout_s/max_retries，透传 SDK（内置指数退避）。

## 理由

SDK 的重试语义经过广泛验证；配置仍按 agent 粒度可调。

## 演进

如需熔断/预算控制，在 provider 层加装饰器，不改 loop。
