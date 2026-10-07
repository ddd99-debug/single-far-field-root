# C014 RH 环境健康回执

结论：CHECKPOINT；现有环境检查通过。此记录只核对软件与服务，不产生数学判词或新的 Lean 编译结果。截点：2026-09-09T13:37:56.848597+00:00。

- Rethlas：main，`887cc46427636bbdd235160a112f9a30ae81d040`，与官方 `frenzymath/Rethlas` 上游 HEAD 相同；保留 9 条 tracked 修改、36 条 untracked 状态（目录聚合计数）。没有 pull/reset/clean。
- Horizon：Windows checkout 与实际 WSL checkout 均为 main、`c8885e05f1d0dff40f727ec45d5238b3c80b6336`，与官方 `frenzymath/Archon-Horizon` 上游 HEAD 相同，dirty 输出均为空。实际 CLI 为 WSL `/home/ddd/src/Archon-Horizon/.venv/bin/horizon`，版本 0.1.5。
- 本轮指定 verifier `http://127.0.0.1:8093/health` 返回 HTTP 200、`status=ok`、`gpt-6-astra/ultra`。监听 PID 46264，未启动或重启服务。
- 已原样运行现有 `run_horizon_conjecture_lab.ps1 -Action doctor`，2026-09-09T13:35:18.920241+00:00 → 2026-09-09T13:35:57.450091+00:00，exit 0。启动 handle 82169 已由 `9c2a1a` 消费终态。该启动器检查 8092；8093 是本次另外独立检查的端口，不能混同。
- doctor 显示安全配置、child Codex、工具链和既有 smoke handoff 哈希检查通过。WSL Codex CLI 0.153.2；Lean 4.34.0-rc2、commit `6a10ac8c22beadecabdbb0919c2b50214762f91d`；Lake 5.0.0-src+6a10ac8；mathlib `v4.34.0-rc2` / `85e3a25e006c35636f0e53b0e9296caca2685bc0`，实际 checkout 与 lake-manifest 一致。
- 模型配置、角色默认值和 health 声明一致为 `gpt-6-astra/ultra`；实际后端身份仍为 **UNVERIFIED**，健康响应或配置文本不构成独立后端证明。

官方上游读取均首试成功；没有网络错误需要重试。开始时两个 checkout 根目录 AGENTS 路径不存在，随后定位并读了实际 generation/verification 与 Horizon workspace 合约。原始 stdout、stderr、时间、退出码及命令参数均在相应 receipt 中；10 个记录源的结束读回哈希全部不变。

没有 bootstrap、安装、升级、配置修改、Git 写入、Goal/PR/Issue 操作、数学生成/验证或 Lean build。B 未启动。doctor 的历史 smoke evidence 哈希检查不构成本轮新数学接受。
