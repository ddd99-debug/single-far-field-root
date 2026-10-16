**CB2D-R003 冻结与交付报告**

原二维 Goal 已于北京时间 21:41:03 真实暂停；研究提交已发布并完成 590 项原字节回读。一般 N2/X2 与原完整问题仍未解决。

CB2D-R003 已在同一二维项目、原生 main、problem 和 Goal 上冻结为 **CHECKPOINT**。原完整问题、一般嵌套 N2、一般非嵌套 X2 均为 **UNRESOLVED**；本报告不把局部必要限制写成一般唯一性证明。

固定数学基线为 `8f32bc33759f9a789e597ddb8c09102970ae1e89`。本轮原始指令当时没有网页副本，已先保存为 [NEXT_TASK.md](../input/NEXT_TASK.md)，SHA256 为 `a3540f9279881741290081302dd686166137eb1a5f10c61cd5676fdca8494b18`，然后在独立分支固定归档。没有新建替代项目或改名旧身份。

| 报告项 | 准确状态 |
| --- | --- |
| 已建立范围 | 假定一般严格嵌套等远场对存在时，同一实际正规化 S 的角向到达、完整混合源关系、固定 C2 角点图、调和缺陷与整数尾部、孤立共同源零的路径屏障 |
| 一般 N2 | 未排除正质量混合源到达；未排除非孤立共同源零点处的角点层尾部 |
| 一般 X2 | 唯一不同输入的应力／Airy 竞争路线已冻结，完整切换与单元系统仍未排除 |
| 原完整 CB2D | 未解决；固定 k,d、单位平面波、原壁、实际 q、全部源序列、共振核和隐藏流体均未更换 |
| 整题验证 | Rethlas 整题服务与 Horizon/Lean 均为 NOT_COVERED，没有完整原题 blueprint，没有用局部替代题送验 |
| 下一决定 | 等待能约束完整混合余项或实际共同源因子的实质新输入；不自动启动 R004 |

**最强新增关系。** 取 R002/M004 给出的同一连通正规化 S 和规范全局对数 R：
\[
e^R=P=(z-a_0)(w-\overline{a_0}),\qquad HR=4\pi V,\qquad H^\#R=4\pi V^\#.
\]
H、H# 来自同一实际原法向 q 及其共轭，V、V# 保留原平面波和全部正则／对数积分。令 μ 是本轮指定圆盘覆盖产生的角向到达概率，N=(R_b−Log P_b)/(2πi)，Arg P_b∈(−π,π]。此 μ 不与 A 的任意耗尽弱极限混同，也没有假定 N 一阶可积。新关系为
\[
D:=\Re R(s_0)-\int\Re R_b\,d\mu
=2\pi\lim_{L\to\infty}\int\frac{L N^2}{L^2+N^2}\,d\mu\ge0,
\qquad
\limsup_{s\to\infty}s\,\mu\{|N|>s\}\ge\frac{D}{\pi^2}.
\]
若全部到达质量落在源角点，则 D=2g_G(z_0)>0；完整两相源式强制相应高层尾部接近 H=H#=0。该小值尾部结论没有给共同零集正质量。

更强的全局路径结论是：**同一实际 S 上，无界 |R| 序列的有限基底积聚点不能是 H、H# 在完整复邻域中的孤立共同零点。** 在孤立共同零点附近，取完整球面上的联合范数下界 m>0、完整源界 M 和局部对数界 B_0；实际路径到固定球外锚点，在首次出球前保留同一真实整数，得到
\[
|R|\le 4\pi M/m+2B_0.
\]
该论证没有添加坐标 proper、全局有限层数、完整穿孔端或正规边界弧。另有 \(|R|\,|\det d(H,H^\#)|\le C\) 及良好角点的 F 导数退化限制。准确条件结论是：若源环面附近的全部共同源零点都是孤立点，则 μ 必有正质量混合源到达；**未证明实际 q 满足该额外孤立性，也未排除混合到达。** 完整假设与推导见 [NEW_RELATION](../results/NEW_RELATION.md)、[M006](../results/math/M_HARMONIC_DEFECT_006.md)、[M007](../results/math/M_ISOLATED_SOURCE_BARRIER_007.md)。

**第一未证步骤与已执行的失败推导。** 仍须从完整原固定源的两相式、共同作用常数和同一 S 的耦合到达约束，排除“正质量混合源端／非孤立共同源零点角点尾部”的剩余情形。这里已有明确未支付项：

- 混合源公式保留 q=L_q+2i M′；完整正则／混合项没有合法消失或符号控制。
- 负向局部角点对应尚未产生完整真实闭回路；共同作用的全变分在共同零点抵消，不能改写为正的模平方。
- [共同源因子攻击](../results/math/FAILED_COMMON_SOURCE_FACTOR_008.md)不能仅凭整个 Helmholtz／Herglotz 类排除非孤立共同零；除去共同因子会改变原完整跳跃和正则项。弱化源类的诊断不是原散射反例。
- [高阶端点攻击](../results/math/FAILED_ENDPOINT_JET_BRIDGE_009.md)从完整 \(I_q=nH_q\) 得到
  \(q(t)-\lambda q(u)+\int_u^t D K\,q=nD H_q\)。
  高层极限仍保留 nD H_q、第二端点、几何低阶项和全部核导数，不能强推原 q 无限阶平坦。
- [X2 应力路线](../results/lanes/C/X2_STRESS_AIRY_SCREEN_001.md)保留实际力周期、Airy 仿射单值差和完整单元平衡，未把隐藏流体识别为同一场，未得一般排除。

约 80 分钟处保存合流观察，随后 main 实际完成上述全局屏障及两项失败攻击。没有新的可执行关闭输入后，按用户允许的提前冻结条款停止；没有为占满四小时制造新小题。[SYNTHESIS_002](../results/SYNTHESIS_002.md)和[DEPENDENCIES](../results/DEPENDENCIES.md)列明承重范围与继续所需输入。

**独立审查的准确边界。** 最终 M005_v2、M006、M007 的冻结清单 SHA256 为 `ad6a700a92a1f1ccb28bce4d3ff0b734607fe3fd73a5389fb5def5ff255a9825`。两个非作者分别重建，首报于 UTC 13:07:58.2664414 和 13:09:41.8545756 冻结，冻结前互不共享结论。两者未发现所述必要限制内的阻断缺口，等级均为 **AUDIT_FINDING_ONLY**。它们沿用各自早期审查上下文，并非声称每次 follow-up 都产生新会话。

原 M005 v1 的额外 C∞ 延拓缺口保留；最终只用固定 C2 版本并重新审查。审查者新增的光滑延拓证明未独立晋升，也不作为最终链的前提。v2 依赖段仍有 C∞ 措辞残留，准确依赖绑定以 C2 正文为准。A005/A006、B005、C 的 X2 稿与 M008/M009 仍为作者／诊断等级，不被最终首报自动覆盖。详见[主控审查裁定](../results/reviews/ROOT_ADJUDICATION.md)及两份[最终 R2 首报](../results/reviews/final_source_scope/R2/FIRST_REPORT.md)、[最终 R3 首报](../results/reviews/final_source_scope/R3/FIRST_REPORT.md)。

证明汇编包含 24 个原字节部件和完整原目标，SHA256 为 `ee8a0064c3a20f7a07f706bb49df5fc6c8e567a9fdb7552214b4d431d7322b89`。停止后的字节审计核验全部部件、冻结审查输入和 7 份首报；该核验是完整性检查，不是新的数学审查。见 [PROOF](../results/PROOF.md)、[PROOF_MANIFEST](../results/PROOF_MANIFEST.json)及[审计回执](../runtime/FINAL_PACKET_AUDIT.json)。

**真实偏差与留证限制。** B 曾进行一次辅助柱波、双圆盘物理诊断，违反本轮“不返回辅助入射”的范围要求；监督者已经制止，原件和[纠正记录](../results/lanes/B/SCOPE_CORRECTION_004.md)均保留，该旁算不进入证明汇编或承重依赖。不能将本轮描述为无范围偏差。

派发审计有 111 条账本记录、152 条实际接口记录，已保存文本 hash 均匹配，无未关联的实质 collaboration 派发。六项可见传输差异均为末尾 LF，原文和实际差异另存；其中迟存部分仍明确标为迟存。受保护的 provider 载荷没有被独立解密或逐字节比较。A 早期检索返回迟存、main 一次 memory 查询请求未预存、B 早期释放返回的重复序列化、审计路径／通道解析错误与纠正、短暂占位文件事件均原样留证。R001/R002 缺失明文保持缺失。原始派发审计、修正后审计和[完整性说明](../results/evidence/INTEGRITY_AND_PROVENANCE.md)分别保留，不能用后来记录冒充早期原件。

**本机原生环境。** 本轮使用当前已安装的 rh-workflow；没有更新或购买运行环境。实际 main、作者及审查角色的 session 元数据为 gpt-6-astra / ultra，按已观察容量最多 main 加三名活动角色复用位置。Rethlas 本地 revision 为 `887cc46427636bbdd235160a112f9a30ae81d040`，有既存工作区改动；Horizon v0.1.5 本地 revision 为 `c8885e05f1d0dff40f727ec45d5238b3c80b6336`。本次观察的 upstream 分别为 `e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7` 与 `50989563c6577356cd6fd5c916270d8a031fc2fb`；未自动更新。

Lean 为 4.34.0-rc2（`6a10ac8c22beadecabdbb0919c2b50214762f91d`），mathlib 为 `85e3a25e006c35636f0e53b0e9296caca2685bc0`。Horizon doctor 只完成部分预检查，另一次显式检查超时，不能称完整健康通过。旧共享 8092 未启动；本轮自有 8193 的健康返回真实保存，其 access log 中整题 POST /verify 次数为 0。没有完整原题 blueprint，故没有提出局部替代验证或 Lean 完成声明。


**身份、时窗与停止回执。**

| 字段 | 实际值 |
| --- | --- |
| 同一原生 RUN_ID / main | `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf` |
| 同一 native problem | `cb2d/CB2D-R001-20261016`（保留历史标识，不改名） |
| 同一 Goal / 本聊天 | `01a142a2-c65a-7932-8fcb-cc05c5f7674b` |
| R003 ACTIVATION_ID | `01a14475-4791-7ac2-b71e-c4f3a3f4c6f7` |
| R003 新 T0 | 2026-10-16T11:20:10Z，北京时间 19:20:10 |
| 四小时上界 | 2026-10-16T15:20:10Z，北京时间 23:20:10 |
| 原生 runner 结束 | 2026-10-16T13:31:09.908790Z，退出码 0，未触发 hard timeout |
| Goal 暂停与再次读取 | 2026-10-16T13:41:03Z，北京时间 21:41:03，两次真实返回均为 paused |
| T0 至暂停观察 | 8453 秒，即 2 小时 20 分 53 秒；不是继承旧 R002 六小时时钟 |
| 关闭后的工作 | 仅本报告、真实关闭回执的归档与固定提交回读；没有新的数学派发或 R004 |

Goal 接口仍显示原创建时的 R001 objective 字符串；本轮使用同一真实 Goal 与单独 R003 输入／时窗绑定，没有创建替代 Goal、改写内部状态或重置旧累计消耗。旧累计 usage 不被当作本轮额度目标。激活绑定最初一处 publication_branch 文字误写 R002，原件及更正回执保留；实际分支始终为 R003，RUN_ID、T0 和 ACTIVATION_ID 未重置。

本轮真实 list_agents／interrupt 返回表明自有 6 个子角色均完成、无活动 R003 子角色。runner 正常退出；监督者随后只读核验绑定的自有 PID 和 8193，未发现剩余自有研究进程，8193 已关闭。没有独立 provider 取消回执，故 provider-level cancellation 仍准确记为 UNKNOWN。停止进程不被用来替代 Goal 暂停证据。见 [STOP_EVIDENCE](../runtime/STOP_EVIDENCE.json)、[GOAL_PAUSE_RESPONSE](../runtime/GOAL_PAUSE_RESPONSE.json)及[GOAL_AFTER_PAUSE](../runtime/GOAL_AFTER_PAUSE.json)。

**固定提交与真实回读。** 独立分支为 `root/cb2d-r003-20261016`。原指令输入提交为 `a418c46e7c75d61aa1e85224d27e6dea8e570128`；研究发布提交为 [6e0772d7629b849759204ee1522d51e1ce58ce0e](https://github.com/ddd99-debug/single-far-field-root/commit/6e0772d7629b849759204ee1522d51e1ce58ce0e)。该研究提交仅新增 580 个 R003 文件，已存在的 10 个 R003 输入文件保持原字节；没有改动任何旧轮文件。

590 个发布路径均已按该准确 SHA 从 GitHub Contents raw 接口回读并与 git show 原字节比较。首轮 589 项成功，EXECUTION_MANIFEST 一项因 unexpected EOF 返回失败；仅该项重试后成功。首次失败、重试请求／返回和合并证据均保留，未伪称首轮全通过。见 [最终研究回读](REMOTE_READBACK.json)、[首次回读原件](REMOTE_READBACK_FIRST_ATTEMPT.json)和[重试解析回执](../runtime/RESEARCH_READBACK_RESOLUTION.json)。

R001/R002 的 2264 个既有文件已在停止后逐项验 hash，不变；旧工作区和他项服务没有被执行写入／停止／恢复操作。本轮仅操作 R003 及上述独立分支，没有操作旧 main、C064、分叉、canonical/control、PR91、三维或 Pharos 的 Goal。该表述依据实际动作记录和旧文件字节核验，不冒称对全部他项进程做过持续监控。关闭提交前另生成 [FINAL_ISOLATION_OBSERVATION](../runtime/FINAL_ISOLATION_OBSERVATION.json)。

研究清单、映射和留存边界见 [MANIFEST](MANIFEST.json)、[ARTIFACT_MAP](ARTIFACT_MAP.json)及 [LOCAL_EVIDENCE_INDEX](LOCAL_EVIDENCE_INDEX.json)。公开证明、失败、提示词、派发返回及审查原件已归档；受保护载荷、完整外部论文、原始检索正文与无关安装工作区元数据保持本地并保存索引，不伪造缺失材料。

本报告与 Goal 暂停、隔离核验、研究回读一起组成随后生成的关闭提交。关闭提交本身的固定 SHA 回读只能发生在提交生成之后，故其最终真实回执单独保存在本地 runtime/CLOSURE_REMOTE_READBACK.json；本报告不声称已包含自身未来的回读。完整状态机记录在 [CLOSURE](CLOSURE.json)。本轮已冻结，未自动启动 R004。

