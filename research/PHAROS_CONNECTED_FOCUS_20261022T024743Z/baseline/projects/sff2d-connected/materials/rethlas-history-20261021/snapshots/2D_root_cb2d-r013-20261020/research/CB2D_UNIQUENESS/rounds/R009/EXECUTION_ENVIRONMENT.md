# R009 实际原生环境与持久化边界

本轮使用已安装原生 rh-workflow / Rethlas generation CLI；保留原二维 main、problem 和 Goal。身份与时钟原返回见 `runtime/ACTIVATION_BINDING.json`、`runtime/GOAL_ACTIVATION_READBACK.json`、`runtime/RUN_CLOCK.json`；各次 native `thread.started` 与可见提示词比较见 `runtime/dispatches/*/PUBLIC_OBSERVATION.json`、`VISIBLE_DISPATCH_AUDIT.json`。请求与已观察的模型上下文均为 gpt-6-astra / ultra；实际后端权重 UNKNOWN。

2026-10-19 启动时只读环境检查实际记录：

| 对象 | 本机值 | 同次读取的上游值／状态 |
|---|---|---|
| Rethlas | `887cc46427636bbdd235160a112f9a30ae81d040`，main，有原有本地修改 | 上游 HEAD `e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7`，存在版本差异 |
| Archon Horizon | `c8885e05f1d0dff40f727ec45d5238b3c80b6336`，main，读取时干净 | 上游 HEAD `50989563c6577356cd6fd5c916270d8a031fc2fb`，存在版本差异 |
| Horizon CLI | `v0.1.5` | 原生版本返回，不代表本轮形式化成功 |
| Lean | `4.34.0-rc2`，commit `6a10ac8c22beadecabdbb0919c2b50214762f91d` | 本轮没有 Lean 证明构建 |
| mathlib | `85e3a25e006c35636f0e53b0e9296caca2685bc0` | 原有工作区只读定位 |
| verifier | `http://127.0.0.1:8092/verify` | health 连接被拒；原生 doctor 因该连接失败，退出码 1 |

原返回见 `runtime/ENVIRONMENT_READONLY.json`、`runtime/HEALTH_COMPLETION_001.json`。后者继承的一句旧模板字段另在 `runtime/HEALTH_METADATA_NOTE.md` 澄清，不能当作额外健康检查证据。本轮未更新官方 checkout、修改共享设置或启动／恢复这些服务；不声称本机为最新版本。

没有完整原题 blueprint，没有调用整题验证服务，没有 RETHLAS_VERIFIED 或 HORIZON_LEAN_VERIFIED 结果。局部 native 非作者检查仅按其冻结首报的 AUDIT_FINDING_ONLY 范围使用。

原生持久化不能与文件交付混同。MAIN/A/B 的 R009 初次 memory 操作出现了真实自动审批拒绝，原因原文为 `Automatic approval review failed: Selected model is at capacity. Please try a different model.`；MAIN 的原生检索也有相同拒绝记录。没有按该提示换模型、重试或改通道。各次失败请求／返回保留在对应冻结结果。其他新角色自身成功的 memory 操作有各自真实返回，不能代替 MAIN 或旧 R008 的失败追加。

R008 最终 native memory 追加仍保持未完成；数学恢复以固定正文、准确裁决和本轮输入绑定为准。本轮最终 native 持久化情况以各角色实际生命周期和返回为准，不从本地 Markdown 存在推出写入成功。

独立收尾路径由 R009 私有运行包装承担，记录关闭派发、仅本次注册 PID 身份的收尾、同一 Goal 状态暂停与回读。断网仅保留 PAUSE_PENDING 并补暂停，不重置原截止、不续研。最终控制是否已完成须读取本轮真实收尾凭据，不能由本文件的流程说明代替。
