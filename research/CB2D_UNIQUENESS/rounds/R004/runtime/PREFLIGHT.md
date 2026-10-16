CB2D-R004 — 输入与恢复前核验。状态：PREPARED_NOT_EXECUTED。

固定任务提交 d3c06eb9eb2349042485f9e02015217bec8db181 的父提交正是数学基线 bc186502cd5b1e35e47640b0dc34d61cc6199ba6；它只新增 R004/TASK.md、NEW_PROBE.md、MANIFEST.json。三个文件均已在准确 SHA 下从 GitHub 回读，与 git show 原字节一致。

TASK.md：9860 bytes；SHA256 b41cb6de5ed92ed0e1bff2b59577388bb509e418104d306f1eab9d60e6b5cc60。
NEW_PROBE.md：6703 bytes；SHA256 27bafc85c936a1dd4b1d90fe6904748b9525b532f6f594ea144878a731b168e7。
MANIFEST.json：698 bytes；SHA256 ebe45c98044587093179a7cc2ee35bd3d44ab0e73838dab8c59b09c1063bb324。清单按其声明不含自身 hash。

独立发布分支为 root/cb2d-r004-20261016，从固定任务提交建立。没有新建数学项目、problem、main 或 Goal；R001–R003 3579 个旧文件已建立只读字节快照。

实际既有身份：
- RUN_ID/main：01a142a8-a0ec-7a13-bc4a-d08725f2f8cf。
- native problem：cb2d/CB2D-R001-20261016。
- Goal/thread：01a142a2-c65a-7932-8fcb-cc05c5f7674b。

最近真实 Goal 观察为 paused。当前受支持的 Goal 工具只有读取、创建及 paused/complete/blocked 状态更新，没有恢复现有 Goal 的接口。已请求用户在原 Goal 控件恢复；不能用新 Goal 或数据库修改替代。此预检没有创建 R004 的 T0、ACTIVATION_ID，也没有恢复 native main、作者或验证服务。用户恢复后必须重新读取真实 active 状态，再建立唯一新时窗；如已存在 R004 激活，先核对复用，不能重复启动。

自有在途检查：初次进程查询误匹配其自身 PowerShell 探针，原返回保留；排除探针后的真实查询无匹配 native 进程。8193 未占用；共享 8092 仅只读观察为关闭，没有启动或停止共享服务。R003 真实正常退出、角色停止和暂停回执已读取，但没有将历史回执当作当前运行状态。

已全文读取 R004 TASK/NEW_PROBE/MANIFEST，以及 R003 delivery/REPORT、results/NEW_RELATION、DEPENDENCIES、reviews/ROOT_ADJUDICATION 和 RESUME；另做源—作用联合条件的定向索引筛查。该筛查不是全库查重，也不是对 NEW_PROBE 的数学验收。NEW_PROBE 保持 WEB_AUTHOR_DERIVATION_NOT_INDEPENDENTLY_VERIFIED，须在活动轮次重建准确 primitive 界、deck 常数、联合零分量和实际可达性，不能把只增加 K=0 记为主要成果。角点尾部、混合端、N2、X2 和原问题的未证义务分别保留。

已读取当前安装的 rh-workflow 与两个原生 AGENTS 合同、真实 CLI exec/resume 帮助。原生模型合同要求 gpt-6-astra/ultra；计划最多 main 加三作者，角色尚未派发。R004 TASK 明确不绕过审批，新的恢复命令须采用受支持的 workspace-write 沙箱；不得照抄 R003 的 bypass 参数。不得复用 R003 的辅助入射旁算。

本次只读环境比较：Rethlas 本地 887cc46427636bbdd235160a112f9a30ae81d040（46 条既存 dirty 条目），upstream e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7；Horizon 本地 c8885e05f1d0dff40f727ec45d5238b3c80b6336（clean），upstream 50989563c6577356cd6fd5c916270d8a031fc2fb。存在版本差异，未拉取、重置、升级或修改共享配置。Lean 4.34.0-rc2、Lake 5.0.0-src+6a10ac8，mathlib 85e3a25e006c35636f0e53b0e9296caca2685bc0。新的 owned verifier/doctor 仍待真实激活；没有继承 R003 部分 doctor 结果为本轮健康通过。

继续入口：读取本目录 INPUT_VERIFICATION.json、PRELAUNCH_PROCESS_CHECK.json、最近 Goal 观察；恢复同一 Goal 的真实 active 状态后建立 RUN_CLOCK.json 并启动同一 main，按 TASK 三职责分配完整承重读取。不得自动 R005。
