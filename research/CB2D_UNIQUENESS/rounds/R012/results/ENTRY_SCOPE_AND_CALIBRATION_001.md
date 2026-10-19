# R012 入口与短校准

2026-10-19，当前作者级读取和推导记录，不是独立审查或完整分支接受。

固定 TASK/MATH_AND_SOURCES/MANIFEST 全文已读；对应 Git 原 blob、清单 bytes/SHA256/blob-SHA1 及 GitHub 固定提交原字节已核对。初次 Windows checkout 的 CRLF 转换使本地原字节断言失败；只在 R012 保存检出原件、记录实际失败，再恢复固定 blob 并设本目录 -text。没有改写任务内容或旧结果，也没有重置首次时钟。

当前入口全文读取 R011 REPORT、PROOF_INVENTORY、REVIEW_SCOPE、CONTROL_AND_DELIVERY。R011 MAIN003 全文在同一聊天上一轮已实际分段读完，当前固定 baseline 对应同一 SHA256 `5ed259fbdab286e8696d1f31d80f65e4ae59207c24073d68b2a029e90097dff5`，本轮只按承重再核对，不把旧读取冒称新读。A001 当前已重读 §§1–3；旧限定谱链和 R1 全重建在上一轮均实际读过，仅保留其原接受范围，不作本轮新审查。

本轮已经全文重读原 PROBLEM、R001 ACTIVE_FILLED_CELLS、EXPOSED_GEOMETRY、BOUNDARY_ORDER_AND_TRANSFER、ROOT_TWO_PHASE_CONTACT、ROOT_ERRATA、ROOT_FULL_SOURCE_RADIATION、ROOT_ADJUDICATION。历史源的阅读表是原作者当时的表，不算本轮重新读过三维/Pharos 原件。BO 当前自含二维桥接和原 errata 的范围均保留。

短校准的当前推导：若已具备 R001 声明的完整胞腔结构、每色有限个 H¹_0 胞腔函数和全部暴露 A_C 上的弱法向匹配，则逐色 `W_*+Σ e_C` 在 G_j 的紧支测试上无源。测试与属于 Γ_j 的有限端点有正距离，所以只需在开光滑接口局部分部积分；不需要对全 H^(-1/2) 迹随意乘粗糙指示函数。各零延拓是 H¹_loc，整个原 Γ_j 迹零，远处仍是原 p 加原包络出射项。原正问题唯一性于是识别出 U_j，自身 q_j 是其事后法向迹，不是第三份自由加载。这里应先使用一般 Lipschitz 包络场的弱 conormal，不在尚未匹配前自动继承假想同数据对的角点 q_*=0 或额外光滑性。

这只是标准充分性校准；它没有证明实际 q_* 不属于所有法向空间。任一非空光滑 A_C 子弧上的零 Cauchy 数据，由局部零延拓和 UCP 只给核限制映射单射，不给非成员性或跨几何稳定界。C 正在独立短核查具体几何/端点范围；此笔记不抢先把其后到报告认领为已审证据。

现在真正的输入差异是：允许在完整暴露匹配后由正问题恢复 q_j，避免把旧逐点式中彼此相关的量误当独立加载。仍须从原 p、实际 q_* 与完整两色图导出新的非循环约束。局部双相继续的反检验另见 COORDINATOR_LOCAL_TWO_PHASE_DIAGNOSTIC_001.md；它是明确非物理 D，不是新的实际源排除。
