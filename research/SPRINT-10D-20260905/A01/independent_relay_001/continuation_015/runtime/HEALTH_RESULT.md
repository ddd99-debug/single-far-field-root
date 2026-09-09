# C015 RH 本机健康回执

结论：CHECKPOINT；本次环境健康检查成功，不是数学判词或 Lean 证明。截点 2026-09-09T15:10:10.836963+00:00。

- Rethlas `C:\Users\dell\src\Rethlas`：main，HEAD `887cc46427636bbdd235160a112f9a30ae81d040`，与官方 `frenzymath/Rethlas` 上游 HEAD 相同。保留 9 条 tracked 修改、36 条 untracked 状态（目录聚合计数）；未 pull/reset/clean。
- Horizon Windows checkout `C:\Users\dell\src\Archon-Horizon` 与实际 WSL checkout `/home/ddd/src/Archon-Horizon` 均为 main、`c8885e05f1d0dff40f727ec45d5238b3c80b6336`，与官方上游 HEAD 相同，dirty 输出为空。实际 CLI `/home/ddd/src/Archon-Horizon/.venv/bin/horizon`；Horizon 0.1.5。
- `http://127.0.0.1:8093/health` 实际 HTTP 200、status=ok、gpt-6-astra/ultra；既有 PID 46264 自 2026-09-08 存在，本次未启动或重启。工作流 doctor 自身检查 8092，8093 在本轮另行独立核对，两者不混同。
- 原 launcher `C:\Users\dell\src\dongbin-ai4math-workflow\scripts\run_horizon_conjecture_lab.ps1 -Action doctor` 实际运行 2026-09-09T15:06:15.729484+00:00 → 2026-09-09T15:06:55.012450+00:00，exit 0。外层 handle **43095**（dd9a1c）已由 **095944** 消费终态；完整 stdout/stderr 已读 0a4487。
- 实际 Lean 4.34.0-rc2，commit `6a10ac8c22beadecabdbb0919c2b50214762f91d`；Lake version 5.0.0-src+6a10ac8 (Lean version 4.34.0-rc2)；mathlib `v4.34.0-rc2` / `85e3a25e006c35636f0e53b0e9296caca2685bc0`，checkout 与 lake-manifest 一致；WSL Codex CLI 0.153.2。
- 模型可见配置及服务声明为 Astra/ultra；实际 effective backend 仍为 **UNVERIFIED**。doctor 的安全配置、child Codex 与旧 smoke handoff 哈希检查不是本轮新证明，没有执行 Lean theorem build。

两项官方上游读取首试成功，健康命令无失败。最初可选 `c014_health_prepare` 路径不存在，组合发现命令返回 exit 1（0a64ad）；随后使用真实 `c014_health` 脚本，失败记录已保留。10 个必要源与先前完整读版本相同，且 doctor 前后读回哈希均不变。

最小复用入口是 `SUMMARY.json`、`horizon_doctor.*`、`verifier_8093_health_1.*`、两 checkout 的 remote/HEAD/dirty/upstream 原始输出和 `wsl_runtime.*`。每项命令 argv、UTC、exit code、stdout/stderr SHA 均在对应 receipt。未安装、升级、改配置、Git 写入或创建收费/native 数学任务；未操作 B、Goal、PR、Issue 或公共文件。所有本次输出仅在 relay `.runtime/c015_health/`。
