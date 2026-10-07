# A01 脱敏运行记录

合同标识：`SPRINT-10D-A01 / LONG_HORIZON_V2_20260908 / A_ULTRA_B_MAX_20260908`。设备 A；运行日期为 2026-09-08（Asia/Shanghai）。本附件汇总运行环境与资料边界，不判断数学证明的正确性或覆盖范围。

| 项目 | 实际观测与证据边界 |
|---|---|
| Rethlas | `887cc46427636bbdd235160a112f9a30ae81d040`，main，与官方 origin HEAD 一致；9 个 tracked 文件存在本地修改，未覆盖这些修改 |
| Archon Horizon | Windows checkout 与实际 WSL runtime 均为 `c8885e05f1d0dff40f727ec45d5238b3c80b6336`，main，clean，与官方 origin HEAD 一致；原生版本 0.1.5 |
| Codex CLI | Windows 与 WSL 均为 0.153.2；两端 `login status` 均实际返回 `Logged in using ChatGPT` |
| 模型与 reasoning effort 请求 | 所有本任务数学角色请求 `gpt-6-astra` / `ultra`；本机 Codex 预设和启动自报相同。此处不把 ultra 声称为公开 API 的 effort 枚举值 |
| generator 启动自报 | model `gpt-6-astra`、provider `openai`、reasoning effort `ultra`；新 session 标识省略 |
| 实际响应后端与 effective effort | **UNVERIFIED**。配置、登录状态、启动自报与服务 health 不能证明某次模型响应的真实路由或 effort 执行 |
| 原生 verifier | 本地回环接口 `/verify`，使用新任务 verification 工作目录；`/health` 实际返回 `status=ok, model=gpt-6-astra, reasoning_effort=ultra` |
| Horizon doctor | 初次因 verifier 尚未运行而 exit 1；控制器通过已有启动器正常启动独立任务 verifier 后，直接重跑完成全部步骤，exit 0。有效脱敏日志见 `doctor.log` |
| Horizon workspace Lean | 4.34.0-rc2，commit `6a10ac8c22beadecabdbb0919c2b50214762f91d`；toolchain `leanprover/lean4:v4.34.0-rc2` |
| Horizon workspace Lake | 5.0.0-src+6a10ac8，Lean 4.34.0-rc2 |
| Horizon workspace mathlib | `85e3a25e006c35636f0e53b0e9296caca2685bc0` |

版本比对使用只读 `git ls-remote origin HEAD`。没有为本次任务重新安装、升级或 benchmark。Horizon workspace 外的 WSL 默认 Lean 曾显示 4.29.0-rc8；实际 Horizon 版本如表中所示，由工作目录中的 toolchain 决定。

原生 generator 使用已有 `run_rethlas_task.ps1`，显式传入 `-Model gpt-6-astra -ReasoningEffort ultra` 和本任务 `-ConfigPath`。该 wrapper 启动一个新 `codex exec`，不额外设置固定轮数或墙钟完成条件，也不自动负责续接。原生 verifier 每次请求另起新 `codex exec`；服务端 `CODEX_TIMEOUT_SECONDS` 默认 0，表示无服务端 timeout；generation MCP 请求使用协议规定的 3600 秒 timeout。没有创建重启 daemon。

最终验证状态补记（控制器依据实际 native 输出，2026-09-07 23:24 UTC）：原生 discovery 第一轮及同一 session 的修复续接已实际运行。candidate_001 为 wrong，0 critical errors、1 gap；修复后的完整限定包 candidate_002（native run_id `20260907T231107Z_92dfdd45ff26`）为 correct，0 critical errors、0 gaps。原问题 A/B 仍 UNRESOLVED，不能借用 scoped pass 声称全局完成。实际请求、报告与文件绑定见交付目录 verification/。本附件其余环境部分由未读取数学证明的运行审计者记录，环境 doctor 不作为数学验证。

Horizon 当前 workspace 配置为单并发，session output budget 100000、run output budget 200000，harness `codex-frontier-safe`，模型 `gpt-6-astra` / `ultra`，sandbox `workspace-write`，`bypass_sandbox=false`，`inbox_hooks=false`，禁止派生实例 launch tasks/runs，GitHub 集成关闭。doctor 已实际完成 Windows/WSL 映射、permissions、child Codex resolver、登录、工具路径、config validator 与既有 smoke handoff hash 检查。旧 smoke hash 通过只说明既有安装自检材料的摘要匹配，**不是本任务的数学或形式化证据**。本附件不据此推导 Horizon 数学运行、Lean build 或 axiom audit 已完成。

资料边界状态为 **PARTIAL**。worker 与 verifier 使用新目录、新 session/problem/memory/results/retrieval 根，未导入历史仓库 worktree、历史 source index 或数据链接；只复制原生工具代码与 skills，并复用已有 Python/Codex 可执行文件。MCP 的 args/cwd 已指向新根，控制器检查过新 memory 文件的写入位置。原生运行器使用 full-access 参数，因此复制目录及协议约束**不构成与其他历史任务之间的操作系统级文件访问隔离**。

数学 worker 仅接收冻结输入全文、中性目标与原生公共说明，没有继承控制器对话。控制器读取聚合 runtime 配置时意外看到无关历史项目摘要，定位工具时也曾枚举历史文件名；这些材料未转交数学 worker/verifier。不能将此描述为所有角色从未见过任何历史文本。没有读取 B 的结果、PR、完成评论或本任务历史数学路线。本任务为单一 discovery lead 配合独立 verifier，未启动递归数学团队。

环境说明文件检查：用户全局 `.codex/AGENTS.md` 存在且为 0 字节，SHA256 为 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`；工作盘根目录没有 `AGENTS.md`。控制器记录中的四个政策文件在所比较 main/base 之间 Git blob 均相同，具体 blob 标识与运行配置摘要见 `runtime_config_hashes.json`。这些是已记录快照，不是对未来文件状态的承诺。

本附件仅包含必要的脱敏环境与执行元数据。原始私有日志、活跃 memory、凭据、工具缓存、旧 smoke 正文和 `.archon-horizon` 控制面未复制到本附件。作者侧 verifier 结果不等同于跨设备非作者认证。
