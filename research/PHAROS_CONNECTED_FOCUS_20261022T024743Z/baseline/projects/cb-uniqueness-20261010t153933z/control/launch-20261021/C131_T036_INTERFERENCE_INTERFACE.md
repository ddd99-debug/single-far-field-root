**C131／T036 与新 X 两侧源干涉的接口｜sub57｜2026-10-21｜ADVICE_ONLY**

**结论：没有找到从 T036 排除 stage11a11 混合秩一源像的合法桥梁。首先须纠正旧结果的简称：最终 packet002 证明的是一个有范围的必要蕴含，并非“两供体拼接不可能”。** 它把一个完全合法、非原目标的包络内移植，归结为两供体的完整远场相等；没有排除这种相等。新 X 则从原两障碍已经同数据出发。两者既有对象差别，也有结论方向差别。[陈述][S]、[证明][P]

本卡保留 T036 在原两份独立非作者审查范围内的正面结果。没有因其未作本项目新登记而降低历史可信度，也没有把原审查改称服务接受。本卡新增的接口判断是 advice；stage11a11 全部候选结论仍按 `AUTHOR_UNVERIFIED` 条件使用。未审查该候选的证明或 old C054；这仍是 sub55 的任务。

**原定理的精确输入与输出。** 为免同字母误认，以下将 T036 的目标障碍 `T` 写成 \(T_*\)，其标量目标总场 `V` 写成 \(W\)；新 X 的 `V` 保留为空间 \(V_1\oplus V_2\)。这是记号区分，不改历史命题。

- 预先固定 \(k>0,d\in S^2\)，唯一入射是系数严格为一的 \(p=e^{ikd\cdot x}\)，采用完整 FF4。\(D_0=D\)、\(D_1=\rho(D)\) 是同一 CB 材料的两个刚性像；\(\rho(x)=Qx+b\)、\(Qd=d\)、\(e^{ikd\cdot b}=1\)。CB 在此要求非空有界、光滑一侧完整边界，材料、整个边界及自身外域分别连通。不能删去刚性像前件，也不能把它偷换成任意两个源分量。
- \(U_j=p+s_j\) 是各自**完整真实外域** \(G_j\) 上、每面原壁都为零的实际总场。只要求 \(s_j\) 出射。两供体的远场**没有预先假定相等**。
- \(E\) 是 \(G_0\cap G_1\) 的无界连通分支，\(K=\mathbb R^3\setminus E\) 是紧致填充包络；\(K\) 本身不被当作物理障碍或光滑壁。另有 CB 目标 \(\overline{T_*}\subset K\)。
- \(W\in H^1_{\mathrm{loc}}(G_{T_*})\) 在整个 \(G_{T_*}\) 满足弱齐次 Helmholtz 方程，具有整个目标壁上的真正零 Dirichlet 迹，并在某大球外等于 \(U_0\)。原审查采用通常散射／边界局部 Sobolev 迹类，不允许以几乎处处边界极限藏入奇异源。
- 存在有限个开胞腔，其并在 \(G_{T_*}\) 稠密，逐胞腔有
  \[
    W=c_\alpha U_0+d_\alpha U_1,\qquad c_\alpha,d_\alpha\in\mathbb C.
  \]
  系数在各胞腔内为常数，可随胞腔改变；某系数非零时，**整个胞腔**必须在相应供体的真实 \(G_j\) 内。完整弱方程包括所有人工缝、边和胞腔补集，不允许遗漏面源、线源或体源。没有对有界胞腔假设 \(c_\alpha+d_\alpha=1\)，有限胞腔也不意味着有限角模态。

原输出恰为
\[
 \boxed{T_*=D_0\quad\text{或}\quad
        D_0\ne D_1\ \text{且}\ F_0=F_1\ \text{于整个 }S^2.}       \tag{T036}
\]
它真正排除的是：**若另有独立证据给出 \(F_0\ne F_1\)，则上述前件下不存在 \(T_*\ne D_0\) 的目标。** 不能去掉这个另需的非匹配条件后仍称排除。它也不涉及包络外目标、多个独立存活供体、可变系数机制或一般 CB 唯一性。[S L2–11][S]、[P L27–30][P]

**承重机制：暴露片的保留／切除与单个存活场。** 原证明不是矩阵秩论证。

1. 由 \(\overline{T_*}\subset K\) 得 \(E\subset G_{T_*}\cap G_0\)。\(W-U_0\) 在远处为零，故只在连通 \(E\) 上传播得 \(W=U_0\)。没有传播到隐藏共同流体。
2. 若两刚性像不同，等体积与光滑正则开性给出 \(D_0\setminus\overline{D_1}\ne\varnothing\)。从其中一点在连通 \(G_1\) 内走向远处，对 \(\overline{D_0}\) 取最后离开时刻，得到真实暴露壁片 \(P\subset\Gamma_0\cap G_1\)：其外侧半球属于 \(E\)，局部 \(K=\overline{D_0}\)。这不需要有限交叉次数、一般位置或光滑全包络。[P L12–17][P]
3. 若 \(P\subset\overline{T_*}\)，包络约束使其不能埋在目标材料内部，故得到 \(D_0,T_*\) 的同侧共同零壁片及真实通向无穷远的流体领。对这一对实际同数据场调用所附 C033 完整共同片传播定理，再用**整个边界连通**与材料连通，得 \(T_*=D_0\)。C033 的非平凡输入是带正确符号的边界频率恒等式、每尺度固定的向内移心比较及可求和倍增损失，继而有限边界消失阶；其切线次零片反证保留任意薄的累积开集，最后用开闭传播覆盖整个边界分量。不是“解析壁”或“法导非零”的替代论证。[P L18–20][P]、[C033 L31–133][C033]
4. 若 \(P\) 有点不在 \(\overline{T_*}\)，在该点取 \(B'\subset G_{T_*}\cap G_1\)。其 \(D_0\) 内侧是目标的真实流体。稠密开胞腔在内侧留下非空开集 \(W_0\)。由于 \(U_0\) 在那里不可用，**胞腔可用性规则迫使 \(c_\alpha=0\)**，故 \(W=d_\alpha U_1\) 于 \(W_0\)。\(W\) 非平凡使 \(d_\alpha\ne0\)。两边在整个真实 \(B'\) 都解析，等式跨过旧 \(D_0\) 壁传播，外侧与 \(W=U_0\) 接上，得 \(U_0=d_\alpha U_1\) 于整个 \(E\)。远处
   \[
      (1-d_\alpha)p=O(r^{-1})
   \]
   由 \(|p|=1\) 强制 \(d_\alpha=1\)，从而两供体完整同数据。跨旧壁传播的是本来在那里合法的 \(W,U_1\)，没有延拓 \(U_0\) 入其材料。[P L21–23][P]
5. 若 \(D_0=D_1\)，目标外域一旦进入旧材料，两供体均不可用，胞腔表示将令 \(W\) 在开集为零；故此支只能 \(T_*=D_0\)。[P L24–26][P]

**原审查与已知纠正。** 两份原始 `INITIAL_REPORT.md` 均对完整 packet002 及其完整 C033 证明给出 `First missing implication: NONE`，工作流结语是 `CHECKPOINT`。R1、R2 的身份、暴露记录、阅读范围、报告绑定及实际 completed 返回本轮均已读。两者都完整读过 C084 R3 的 S/P 作精确先例比较；C066 仅哈希／未读正文。其审查没有覆盖 M005/B008 源交叉项尝试、M007 反向校准、M009 迹说明，也没有服务或形式化结论。`REVIEW_BINDING.json` 与最终裁决明确：`carrying_repairs: 0`、`service: NOT_SUBMITTED`、`formalization: NOT_FORMALIZED`。[R1]、[R2]、[最终裁决][Adj]

三处需保留的资格如下。

- **M006 的逻辑纠正已进入最终 S/P。** 早期 B005／draft001 把“非平凡目标迫使供体匹配”描述成不能首次产生匹配，属于过强解释。M006 明确撤回这种不可能性读法：独立实现目标可以首次证明供体匹配。它同时说明证明不依赖反射的对合性，最终范围是保入射的刚性像。本轮没有把旧 draft001 另当有效定理。[M6]
- **M007 是原作者级反向校准，不继承两份冷审查。** 对固定的不同刚性像供体，若已知其实际完整远场相等，历史说明取 \(T_*=D_1,W=U_1\)、一个胞腔 \(G_1\)、系数 \((0,1)\)，便满足全部前件。因此在这个固定范围内，“存在非原合法目标”与“供体匹配”条件等价；它没有降低实现门槛。这是读取既有条件论证，不是本轮制造新目标或物理对。[M7]、[最终裁决][Adj]
- **迹类精度不扩张。** 两审与最终裁决都只采用真正完整零 Dirichlet 迹。M009 用有限胞腔常数及实际供体的边界局部 \(C^1\) 控制说明通常 \(H^1\) 迹类的相容性；它仍是包外作者说明，不被追认成已冷审修订，不支持奇异迹、无限胞腔或可变系数扩大版。[M9]、[最终裁决][Adj]

**与实际 stage11a11 源像逐项比较。** 此处仅从其公开 [STATEMENT](../../workers/stage11a/results/launch-20261021/X_COMPLETE_SPECTRAL_IMAGE/STATEMENT.md) 读取对象及候选结论，不重做证明审查。新 X 固定的是一个假设存在的不同 CB 同数据原对 \((D_1,D_2)\)，全部 \(O_j=G_j\setminus\overline E\) 及完整 \(\mathcal E_j\) 都保留。球 \(B\Subset D_1\cap D_2\) 位于**两边共同材料内**。候选的源侧编号为
\[
 V_1=\{v_{(0,e_2)}|_B:e_2\in\mathcal E_2\},\qquad
 V_2=\{v_{(e_1,0)}|_B:e_1\in\mathcal E_1\},
 \quad V=V_1\oplus V_2,                                    \tag{X1}
\]
其中 \(v_e=\mathcal S^+_\Sigma r_e\)，\(r_e|_{A_1}=R_1e_2\)、\(r_e|_{A_2}=R_2e_1\)，索引指其暴露源壁。完整自身壁残余 \(\sigma_j\)、隐藏贡献及所有重数仍在候选 (1) 中；它们不是可自由指定的密度。

若条件接受单侧 entire 排除，实际向量给
\[
 p|_B=f_1+f_2,\qquad 0\ne f_j\in V_j.                       \tag{X2}
\]
按分块基写 \(p=t_1^Tg^{(1)}+t_2^Tg^{(2)}\)，则
\(A=\bar t t^T\) 是混合秩一，\(t_1,t_2\ne0\)。这只说明同一个入射函数需要两侧相关源。\(\dim V_1=m_2,\dim V_2=m_1\) 可各大于一；把每侧压记成一个 \(f_j\) 没有把它变成一个系数一的完整物理供体总场。

| T036 真正用到的对象／前件 | 新 X 源像实际给出的对象；未取得的识别 |
|---|---|
| 两个保同一单位 \(p\) 的刚性像障碍及其完整实际总场 \(U_0,U_1\) | 一般原 CB 对及两组完整有界本征态的层势源像；既无刚性像前件，也未将任意 \(f_j\) 识别为实际总场。层势出射，实际总场是 \(p+\) 出射。 |
| \(U_j\) 只能在真实 \(G_j\) 被使用；进入其材料会消掉它的系数 | \(f_1,f_2\) 在共同材料球 \(B\) 上均合法。辅助层势定义在那里不等于将实际 \(U_j\) 补入材料；不存在“源来自壁 j，所以在 \(D_j\) 不可用”的规则。 |
| 一个目标 \(T_*\)，包络包含关系及整个目标外域上的物理场 \(W\) | \(V\) 是函数空间，\(g^*Ag=1\) 是内球函数恒等式；没有由此指定目标的整个零壁、真实外域或物理散射场。 |
| 在空间胞腔中切换 \(c_\alpha,d_\alpha\)，并满足完整弱无源拼接 | \(t_1,t_2\) 是同一源像基的常数坐标，两侧项在同一 \(B\) 同时出现。常数基坐标没有产生胞腔、空间可用性、零跳跃的 Cauchy 缝或单个存活场。 |
| 切除真实暴露片后得到 \(W=d_\alpha U_1\) 的开集等式 | 单侧 entire 排除只给 \(H_A\cap V_j=0\) 及两投影单射；它不给 \(W=dU_j\)，不令交叉块为零，也不排除混合秩一。 |
| 最终迫使供体完整同数据；另知非匹配时才成排除 | 新 X 一开始即假设原对完整同数据。即使另行补齐全部 T036 前件，这个结论也没有与新 X 的假设冲突。 |

新候选自身的完整归一化式更明确显示了这个差别：其 (4) 声称
\[
  v_u=p-W_E,\qquad W_E=1_EU.                                \tag{X3}
\]
所以同一全局层势在内球等于 \(p\)，在 \(E\) 上等于 \(-s\)。从内球延出的 entire 函数 \(p\) 与全局出射层势 \(v_u\) 是不同对象，不能无条件把前者等同于后者的外支。完整层势保留 \(Lv_u=-r_u\delta_\Sigma\)；零延拓 \(W_E\) 也不是穿越材料的齐次物理延拓。单侧支持补集的连通性论证，未提供覆盖完整两侧源的无源路径。这正是两侧干涉与 T036 的单个存活物理场步骤之间缺失的识别，不是有限矩阵代数遗漏。（新 S L47–114、138–155。）

这里的混合秩一结论是条件必要性，而不是存在性证明；也不能从高秩可行框架得到物理反例。本卡没有重复有限 PSD 对偶、entire 推导或恒能量映射分类。

**可保留的用途与没有付出的箭头。** T036 的独立内容，是在完整物理前件下精确识别“目标非原”如何迫使“供体匹配”；切壁时的真实可用性与固定入射幅度尤其不能删。若将来已有独立非匹配证据，它确可排除该固定供体对的这种目标。当前 X 没有这份证据，也没有从 (X2) 得到上述目标／胞腔表示的合法映射。补上后者仍只会回到已假设的同数据，不会单独完成 X 排除。因此本轮没有发现可另派的 T036 消费者；不建议为登记这个对象差别新派 worker 或走 gate。

C033 的共同暴露片机制是正面保留的历史输入，新 X 入口中“不同 CB 无共同暴露壁分量”已经使用同类实际边界信息。C084 的完整填充分量重组仍有效；CB 的 single K 没有授权在 K 内任意剪贴。T030 的实零交换子 cutoff 已知，未被 T036 重新支付。C096 的 ports 仍只是准确完整物理编码，不能把代数混合自动识别为合法移植。

C093–C095 的同单位原平面波、完整远材料 CFIE 照射与联合度数反馈机制维持既定高可信范围。T036 的两个 CB 刚性像及有限胞腔表示前件不覆盖那个机制；其多块共同远材料源不能被改名为这里的两个供体，更不能删去后套结论。即使形式上得到某个同数据结论，也不构成对既有同数据机制的矛盾。本轮没有对 C093–C095 重做证明或计算。

**精确 S／P／review 实读账。** 固定仓库为本项目 `materials/rethlas-history-20261021/repository.git`，全部下列历史读取固定在 `5afeef3da02a27edf671e3b35f90083fd504ec03`。令

`H = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/`。

下表是 **sub57 本轮** 的实际读取，不把原审查者的阅读继承成本人阅读。S/P/review 初次合并输出有截断的部分，已按完整分段补读；最终覆盖如下。

| 精确文件（相对 H） | 本轮读取范围／用途 |
|---|---|
| `review_packet002/STATEMENT.md` | FULL，L1–11；精确输入／输出。 |
| `review_packet002/PROOF.md` | FULL，L1–30；六节全部。先读 R038 的项目 local alias，另对固定 Git blob 核 SHA256。 |
| `review_packet002/DEPENDENCIES.md`；`CLAIM_DIFFERENCE.md` | FULL，分别 L1–8、L1–10。 |
| `review_packet002/dependencies/C033_COMPLETE.md` | FULL，L1–150，分 L1–110 与 L111–150；选定陈述、带符号频率证明、Lemma A–E 全读。此为 packet 内完整承重副本，没有重读所有 C033/C044 历史。 |
| `reviews/R1/INITIAL_REPORT.md` | FULL，L1–193，完整补读 L1–129、L130–193。 |
| `reviews/R2/INITIAL_REPORT.md` | FULL，L1–272，完整补读 L1–140、L141–272。 |
| `review_packet002/FROZEN_BINDING.json`；`REVIEW_BINDING.json`；`REVIEW_COVERAGE.md` | FULL；核对冻结对象、报告及限定采用范围。 |
| `reviews/R1/INITIAL_REPORT_BINDING.json`；`READ_SCOPE.json`；`EXPOSURE.json` | FULL；核对 R1 绑定、实读及其披露的独立性。 |
| `reviews/R2/HASH_BINDING.json`；`READ_SCOPE.md`；`EXPOSURE.md` | FULL；核对 R2 绑定、实读及其披露的独立性。 |
| `runtime/R1_FINAL_WAIT_001.json`；`runtime/R2_FINAL_WAIT_001.json` | FULL；两份实际返回均 `completed`，不是仅凭角色名认定完成。未另读 close 操作返回。 |
| `review_adjudication/FINAL_ADJUDICATION.md` | FULL；真正迹类、零承重修复及非承重附录边界。 |
| `lead/M006_LOGICAL_SCOPE_CORRECTION.md`；`M007_REVERSE_CALIBRATION_AND_DECISION.md`；`M009_NONCARRYING_TRACE_NOTE.md` | FULL；分别记录逻辑纠正、作者级反向校准及作者级迹说明。 |
| packet 内 C084／C066 S/P；旧 draft001；其他作者源尝试 | 本轮正文 UNREAD。C084 使用用户给定基线及本次已读两审对其精确比较，不能冒记本人读过其 S/P；C066 不调用。旧 draft001 的纠正仅据 M006 及最终 S/P/裁决。 |
| C132／C133 | UNREAD；未出现需要它们的精确承重前提，没有扩成相邻续轮重读。 |

行政字节读取重新计算了以下 SHA256，全部与原冻结／审查绑定相符；这些哈希只证明身份。

| 相对 H 的文件 | 本轮复算 SHA256 |
|---|---|
| `review_packet002/STATEMENT.md` | `6e28a50f7899598398d5d042e0a3afc70b9feb5f16fbd1cd475e04a48bc99b58` |
| `review_packet002/PROOF.md` | `e7cb27fbd151b2b450469341d045c5b10f2e2e545f850c7b2ab108add3b87a73` |
| `review_packet002/DEPENDENCIES.md` | `6c92c0dc85dc7625b107a01259cf6dab0618a1fd9fd30b79b48839619c93064b` |
| `review_packet002/CLAIM_DIFFERENCE.md` | `061a24ec39fb396ec848f80fd44596d582a1adfc3e035b5e84c1232b088b4970` |
| `review_packet002/dependencies/C033_COMPLETE.md` | `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c` |
| `review_packet002/FROZEN_BINDING.json` | `b1daadd48b810648ed9673ec673607fed1e34b4770613bf43b368b8492954ec4` |
| `reviews/R1/INITIAL_REPORT.md` | `036220d2e280febbd8b29f17afa721f1f9f66e8cad43bbb3b430bbcedeba0abc` |
| `reviews/R1/INITIAL_REPORT_BINDING.json` | `a14ad9cb93d1bf71acb79f4f21726f6870487b7360efb4e7fbb24a532022a779` |
| `reviews/R2/INITIAL_REPORT.md` | `c9a0d4aa17cdbf03b0d1cc523e4fae05477115a974bd4e477b626ab12fe82cc5` |
| `reviews/R2/HASH_BINDING.json` | `f213046bf8949b5edaca4130062ba9626fe55b5ebd7eb5da840a829abf13f73d` |

R038 的 local alias 是 `materials/research_archive/` 后接 `H/review_packet002/PROOF.md`；其 7535 字节、Git blob `4649733439051eb3f1f23a4c07cd8e14bb0a3e25` 及上述 SHA256 与 `SOURCE_MAP.json` 的 R038 条目一致。实际 `git hash-object` 已核对 blob；未把 source_id 当 fact_id。

当前对照材料另记：全文读 `GENERAL_X_NEW_ARCHITECTURE.md`、`CONSTANT_MODULUS_CONSUMER_INTERFACE.md`、公开 stage11a round11 `TASK.md`、候选 `STATEMENT.md` L1–196 及自然报告 `worker_report/stage11a/20261021T150138Z.md`。候选 S 的 SHA256 为 `06466866c69a43ad2670b796886e6f96eaeabbd1d77dc881e7a98f597b3be303`，报告为 `c36ff38a6424148c5ff3b092dc4783c257d813413a4c25841b8cad7eac9afbd9`。未读该候选 P／SOURCE_SCOPE／READY_FOR_GATE，未追其 Ancona 输入，未作 gate。固定 `PROBLEM.md`、当前 `GUIDANCE.md` 及 history `START_HERE.md` 已读；`OPERATOR.md` 当前授权／偏好已读、历史长段截断，不计全文。`SOURCE_MAP.json` 只以精确 R038 条目作身份核对；覆盖索引／其他搜索命中不计原文阅读，也没有据此更新 151 覆盖账。

**边界不变。** 本次唯一研究交付是本卡。无新 actor、worker、fact_submit、数学计算、程序试验、供体／几何／物理对、构造试验、近根或根搜索；仅作行政源文件、Git 对象及哈希读取。未读 worker-local memory，未改共享控制、覆盖账本、事实图、GM、模型、账户或 Goal，未外发或发布。human-closed 路线全部保持关闭；main 读完本卡后自行决定覆盖记录的更新。

[S]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/STATEMENT.md
[P]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/PROOF.md
[C033]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_packet002/dependencies/C033_COMPLETE.md
[R1]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/reviews/R1/INITIAL_REPORT.md
[R2]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/reviews/R2/INITIAL_REPORT.md
[Adj]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/review_adjudication/FINAL_ADJUDICATION.md
[M6]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/lead/M006_LOGICAL_SCOPE_CORRECTION.md
[M7]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/lead/M007_REVERSE_CALIBRATION_AND_DECISION.md
[M9]: https://github.com/ddd99-debug/single-far-field-root/blob/5afeef3da02a27edf671e3b35f90083fd504ec03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_131/CB_EXACT_MECHANISM_01/topology_T036/lead/M009_NONCARRYING_TRACE_NOTE.md
