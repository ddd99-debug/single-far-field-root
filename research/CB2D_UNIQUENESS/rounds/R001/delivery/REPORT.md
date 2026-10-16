# CB2D-R001-20261016：CHECKPOINT

一般二维光滑 CB、预选的同一 k,d、单位平面波及完整复远场的唯一性仍为 **UNRESOLVED**。本轮完成实际三路推导、集中接合、两名非作者的独立重建及冻结交付；没有物理反例搜索，没有自动启动 R002。

原生数学入口：[RESULT](../results/RESULT.md)、[完整工作蓝图](../results/blueprint.md)、[全部几何覆盖](../results/CASE_COVERAGE.md)、[依赖](../results/DEPENDENCIES.md)、[恢复说明](../results/RESUME.md)。蓝图逐字保留原题并标明证明未完成，没有 blueprint_verified.md。

## 数学进展与边界

1. 完整比较几何：暴露交点有限且横截；两真实相位给出 gcd 角度约束。比较域归约为有限个完整单连通 Lipschitz Jordan 胞腔，或严格嵌套的完整环域，保留隐藏流体和全部共振核。非嵌套胞腔强制非零相位指数涡点；环域不同流函数常数的分支仍保留。历史有限阶、接触机制等明确列为复用。
2. 实际源的新二维推导：对每件原类材料和每个实中心，同一实际散射场的入射方向导出场与旋转导出场构成严格正定的完整辐射 Gram。保留二维 Hankel 常数、整条原壁和真实单位平面波。两候选材料的共同系数对角核依然存在，不能据此宣布唯一性。见 [S8 完整证明](../results/math/ROOT_FULL_SOURCE_RADIATION_001.md)。
3. 精确方法边界：二维径向 Hankel monodromy 与实际源配对不允许直接复制三维单值延拓；任意非零固定横向紧支撑压缩剖面的负费用具有严格正系数的对数发散。后者只排除声明的有限负费用策略，未排除所有乘子或重整化。见 [S9 完整证明](../results/math/ROOT_TRANSVERSE_STRIP_COST_001.md) 及 [复化路线](../results/math/B/MONODROMY_SOURCE_PAIRING_001.md)。

共形路线的非圆壳场和错误入射压力测试均保留原有作用域，未当作原题反例。log 消元、有限输入维数、调制共轭和相对扣除的未闭合尝试保存为 [诊断草稿](../results/math/FAILED_SOURCE_BRIDGES_002.md)，该草稿未纳入两轮独立审查。

唯一首个开放箭头：**固定单位平面波的完整源条件 ⇒ 完整填充比较单元及严格嵌套环域不承载第二条实际零壁。**

## 审查与来源

两名 fresh-context 非作者分别从二维 PDE/复分析、物理/拓扑/量词独立重建。首报各审 S1–S7，二报各审 S8–S9，共四份冻结报告，未发现声明范围内的实质性错误；小范围措辞和依赖澄清另列 errata，冻结稿未改。报告 hash、暴露情况和裁决见 [ROOT_ADJUDICATION](../results/reviews/ROOT_ADJUDICATION.md)。这些结果仅为 **AUDIT_FINDING_ONLY**。

整题 Rethlas 验证为 **NOT_COVERED**：未有完整原题证明，按原生契约未提交局部替代题。Horizon/Lean 为 **NOT_COVERED**：doctor 已执行，形式化未启动。多角色一致、Git 传输和字节一致均不替代数学验证。世界首次性未评估；本轮未运行项目 CI。

[TRANSFER_LEDGER](../results/TRANSFER_LEDGER.md) 登记 42 条来源，15 条保持 UNKNOWN，区分取得、实际阅读范围、复用、二维重证、启发与作用域警戒。先做索引筛查，再按承重关系全文读取相应完整证明节；未让每位角色通读全部历史，未继承旧 correct 标签。当前迁移账在首报冻结后新增来源，不能继承首报对旧账版本的审查；两个旧冻结副本和全部证明/报告字节仍一致。见 [监督器最终核验](../runtime/SUPERVISOR_FINAL_AUDIT.json)。

## 身份、时钟与停止

固定输入提交：`dc01325b6479331ee2a272a5f96cfba102964387`。原字节、SHA256、Git blob 和清单核验在创建 Goal 前完成；终场再次核对原文件未改。

- 独立工作区：`G:\CB2D-R001-20261016`；唯一发布分支：`root/cb2d-r001-20261016`。
- 原生 problem：`cb2d/CB2D-R001-20261016`。
- 唯一 RUN_ID：`01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`。
- 新 Goal 所属 chat：`01a142a2-c65a-7932-8fcb-cc05c5f7674b`。
- T0：2026-10-16 02:58:17 UTC（北京 10:58:17）；HARD_END：06:58:17 UTC（北京 14:58:17）。未重建身份或重置计时。
- 原生 main 正常退出：04:10:27.188210 UTC，exit 0，未超时。作者/审查者均已释放，专用 8193 验证服务已实际停止；04:11:10 UTC 进程和端口回查为空。

四小时为总上限。主控完成多种实质不同的桥接尝试后没有可执行的新输入，按任务允许的 CHECKPOINT 条款提前停止，不为消耗时窗续派任务。Goal 暂停是监督器的独立真实接口动作，其最终状态以 [GOAL_PAUSE_RESPONSE](../runtime/GOAL_PAUSE_RESPONSE.json) 和 [关闭记录](CLOSURE.json) 为准；本文件不把尚未发生的动作预写成成功。

自有停止的实际回执见 [STOP_EVIDENCE](../runtime/STOP_EVIDENCE.json) 与 [NATIVE_PROCESS_STOP](../runtime/NATIVE_PROCESS_STOP.json)。提供方取消无可见回执的部分为 UNKNOWN。旧 main、C064、分叉、canonical/control、PR91、三维和 Pharos 工作区/Goal/进程/服务未执行修改或停止操作。

## 运行证据与归档限制

真实 local turn_context 确认 main 和五个先后子身份均为 `gpt-6-astra / ultra`，并发峰值 main+A/B/C 四角色；作者释放后轮换两名非作者。该证据不是服务端模型权重认证。初始完整提示词、审查请求、真实派发返回、完整数学稿、失败稿和 append-only memory 已保存。

**仍有证据缺项：早期部分追加派工明文不可恢复。** 监督器在主控冻结交接后进一步保存了完整受保护调用/返回原字节，存于本地 `runtime/native/generation/runtime/TRANSCRIPT_EVIDENCE/PROTECTED_COLLABORATION_LOCAL.jsonl`，不只是 hash；但加密载荷不能冒充完整明文提示词。公开归档只含必要清理证据、hash 和索引，不含该受保护载荷或无关会话。此补充不修改原生交接文本。

Rethlas 实际安装为 `887cc46427636bbdd235160a112f9a30ae81d040`，有本地修改且落后于当次只读上游比较；Horizon 为 v0.1.5 / `c8885e05f1d0dff40f727ec45d5238b3c80b6336`，也与上游不一致。未更新或清理安装，不称 latest。Lean 为 4.34.0-rc2，mathlib 为 `85e3a25e006c35636f0e53b0e9296caca2685bc0`。版本与只读原始返回的清理副本见 [环境回执](../runtime/evidence/ENVIRONMENT_PUBLIC.json)；省去其他安装工作区文件名，原始返回保留本地。doctor、独立 verifier 健康和源副本 hash 另列 runtime。

全量原生日志、检索原始返回和下载的完整论文保留本地；[LOCAL_EVIDENCE_INDEX](LOCAL_EVIDENCE_INDEX.json) 给出字节数和 hash。两个审查 packet 中的 HHT 整篇论文文本为非承重交叉检查，未重新发布，其准确身份、来源及本地原件仍可核对。完整论文未因交付而复制上传。旧证明只引用固定 commit/path/hash，冻结审查所需少量副本保留，不批量复制历史。

[MANIFEST](MANIFEST.json) 对应本次发布文件；[ARTIFACT_MAP](ARTIFACT_MAP.json) 记录原生文件与归档副本映射；[REMOTE_READBACK](REMOTE_READBACK.json) 记录固定提交逐路径的实际 GitHub 原始字节回读。原生 332 项清单对应其主控冻结时刻；监督器随后刷新了运行观察及转录导出，差分在 [停止后快照核验](../runtime/NATIVE_SNAPSHOT_POSTSTOP_AUDIT.json)，不把旧清单套到这些新版本。最终停止/暂停控制回执单独归档，新增或后续控制文件不冒称已被早期清单覆盖。
