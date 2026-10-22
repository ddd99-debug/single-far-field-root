# Pharos 本地安装与使用

Pharos 3.1.0 已安装到本机 Ubuntu 24.04 WSL2，Windows 操作入口为 `G:\AI4Math\Pharos-local`。安装验收的 22 项全部通过，实际 `gpt-6-astra / ultra` 模型调用成功。2026-10-21 已启动三维接续项目和独立二维项目，入口与状态说明见[当前运行说明](launches/single-far-field-2d3d-20261021/RUNNING.zh-CN.md)。

2026-10-21 用户已要求提高两个项目并行度。新预算为每项目最多6名研究角色（参考3名证明工人＋3名助手），连main和最多1名在途验证器共8个模型角色；由各main安排多条路线及历史复用。具体指令与实施回执见[扩容记录](parallel-expansion/20261021/README.zh-CN.md)，实际运行人数看下面的实时面板。

PowerShell 提示“禁止运行脚本”时，使用下面的 `pharos.cmd` 入口；它直接调用已有 WSL 原生脚本，无需修改 PowerShell 执行策略或管理员权限。原 `pharos.ps1` 保留。

## 打开 Pharos

### 实时查看二维、三维研究状态

```powershell
& 'G:/AI4Math/Pharos-local/pharos.cmd' watch
```

默认每5秒刷新同一屏，分别显示两个项目的main、正在运行的原生研究助手、证明工人、当前任务、最近公开动作与更新时间，以及验证服务。Ctrl+C退出查看，后台研究继续运行。查看本身不调用模型、不派任务、不重启研究、不修改项目记录。

面板的“累计研究”为本项目main原生保留的所有Goal用时之和，项目标题旁另显示“当前Goal”用时。格式为时:分:秒，超过一天显示`1d 02:03:04`。三维会包含该Pharos项目早期Goal的已记录用时；不含Rethlas历史耗时，不叠加工人/助手的并行时间，也不按项目创建至今的天数计。它是持续研究运行时间，包含工具调用和等待，无法表示服务端纯推理秒数。

计时只读查询每项目`.codex-home/goals_1.sqlite`中的状态、累计秒数和时间戳，不读取目标正文或对话。当前main模型进程存活且Goal活跃时，对最后落盘之后的短区间实时估算；暂停、停滞或进程结束时不再外推。关闭/重开watch不会清零，main恢复后继续依据原生持久记录；无记录时显示“未记录”。已有面板需Ctrl+C后重开才能加载新排版。

```powershell
# 改为每10秒刷新
& 'G:/AI4Math/Pharos-local/pharos.cmd' watch --interval 10

# 只查看一次，不持续刷新
& 'G:/AI4Math/Pharos-local/pharos.cmd' watch --once
```

`watch`是本机Windows入口提供的只读扩展，由WSL里的Python读取tmux、进程与公开日志。工人数按实际进程核对，旧`.status.json`中的running不会直接视为当前存活；助手的多个系统进程只计一个助手。状态取自运行记录，不是数学验证结论。若显示“等待模型响应”，服务端正在等待，查看器不切换模型；“会话在/待确认”表示当前未读到明确Goal状态。终端不支持原位刷新时可加`--no-clear`。

### 打开运维会话

在 PowerShell 中运行下面的命令，进入官方运维会话：

```powershell
& 'G:\AI4Math\Pharos-local\pharos.cmd' ops
```

进入后，可以用中文说明你的数学问题、材料所在路径和研究要求。根目录运维会话负责项目准备和启动；项目启动后，数学研究指令应交给该项目的 main 会话。首次启动研究前，Pharos 会按官方流程与你确认问题陈述和初始指导。

也可以在 Codex 桌面应用中把 `G:\AI4Math\Pharos-local` 添加为项目目录，创建聊天，要求它通过这里的 WSL 入口操作 Pharos。此目录包含运维角色说明和官方 initialize、operate 技能。研究引擎仍在 WSL 中运行。

## 检查安装

```powershell
# 完整检查，包含报告 PDF、默认论文模板编译和 Matlas 检索
& 'G:\AI4Math\Pharos-local\pharos.cmd' doctor --probe

# 检查订阅登录状态及近期后台错误
& 'G:\AI4Math\Pharos-local\pharos.cmd' check-codex

# 查看所有项目
& 'G:\AI4Math\Pharos-local\pharos.cmd' list

# 打开已载入 Pharos 环境的 WSL Shell
& 'G:\AI4Math\Pharos-local\pharos.cmd' shell
```

`pharos.cmd` 与原 `pharos.ps1` 都将参数传给官方 Pharos CLI。订阅模式的 `check-codex` 和 `doctor` 只确认登录状态，安装验收另完成过实际模型调用，结果为 `PHAROS_INSTALL_OK`。

## 目录与模型

| 项目 | 当前配置 |
| --- | --- |
| 官方源码 | `/home/ddd/src/Pharos` |
| Windows 访问源码 | `\\wsl.localhost\Ubuntu-24.04\home\ddd\src\Pharos` |
| 运行环境和研究记录 | `/home/ddd/src/Pharos/runtime` |
| 后续项目目录 | `/home/ddd/src/Pharos/runtime/projects/<项目名>` |
| 部署配置 | `/home/ddd/src/Pharos/config/pharos.env` |
| 后端 | ChatGPT 订阅登录 |
| 默认模型与推理强度 | `gpt-6-astra / max` |
| 项目 main 的推理强度 | `ultra` |
| 官方默认 worker 配置 | `xhigh:3,max:4`，共 7 个 worker |
| 新项目 verifier 端口起点 | `8191` |

默认 worker 数量由官方 CLI 提供。若想以更少的 worker 开始，创建项目时明确告诉运维会话需要的数量。把材料路径交给 WSL 工具时，`G:\材料目录` 对应 `/mnt/g/材料目录`，`C:\Users\dell` 对应 `/mnt/c/Users/dell`。

本次安装沿用本机已有的订阅登录缓存，并将副本保存在 Pharos 私有、Git 忽略的运行目录中。现有 Rethlas、Archon Horizon、Danus 项目配置以及用户全局 Codex 配置均未修改。WSL 中新增了 Google Chrome、TeX Live 相关包和 PDF 工具。

## 安装验收

官方源码提交为 `aa0b72e4a7211311a3156ef7d993cd3be9f57445`，使用官方固定的 Codex CLI `0.153.4`、Node `v22.14.0` 和 Python `3.12.3`。计算资源池的 systemd slice 已安装，限制为 4 个 CPU 和 16 GB 内存。详细记录见 [installation.json](installation.json) 和 [模型调用验收](live-model-acceptance.json)。

完整 `pharos doctor --probe` 输出如下，独立副本见 [doctor-20261010.txt](doctor-20261010.txt)：

```text
== Pharos doctor ==
  ok   config/pharos.env — /home/ddd/src/Pharos/config/pharos.env
  ok   python — /home/ddd/src/Pharos/runtime/venv/bin/python3
  ok   python dep: pharos
  ok   python dep: mcp
  ok   python dep: fastapi
  ok   python dep: openai
  ok   node — /home/ddd/src/Pharos/runtime/node22/bin/node
  ok   codex — codex-cli 0.153.4
  ok   codex config — /home/ddd/src/Pharos/runtime/codex-home/config.toml
  ok   codex backend — latency Nones
  ok   projects — none yet (pharos new <project>)
  ok   git
  ok   tmux
  ok   render (chromium) — google-chrome
  ok   render (mathjax) — vendored
  ok   tex engine — pdflatex
  ok   priority tools
  ok   disk free (runtime) — 1000 GB
  ok   compute caps — slice installed (/home/ddd/.config/systemd/user/pharos-compute.slice)
  ok   probe: render a report PDF — 14023 bytes
  ok   probe: compile the paper template — pdflatex: every package the template loads is installed
  ok   probe: theorem search (matlas) — https://leansearch.net/thm/search answered
```

其中 `latency Nones` 是官方订阅模式检查的显示文字；该行表示登录检查通过。独立的实际模型调用耗时 8.9 秒。

## 官方资料

- [Pharos 仓库](https://github.com/frenzymath/Pharos)
- [安装说明](https://github.com/frenzymath/Pharos/blob/main/docs/getting-started.md)
- [操作指南](https://github.com/frenzymath/Pharos/blob/main/docs/operating-guide.md)
- [部署与恢复](https://github.com/frenzymath/Pharos/blob/main/docs/operations.md)
- [OpenAI 登录缓存说明](https://learn.chatgpt.com/docs/auth)
