# C029 / C043 / C054 / C125：源机制迁移审查

状态：**UNVERIFIED_SOURCE_ADVICE**。这是 native helper 的比较与候选算子推导，不是事实、非作者最终重建或一般 CB 证明。

作者归属：Pharos native sub12。实际 actor home 为 /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub12；本次 stdout log 为 subagents/sub12/logs/20261011T145152.log；自己的会话归该 home 下 .codex-home 管理。首次工具时钟为 2026-10-11 06:52:01 UTC。任务为 control/HELPER_TRANSFER_AUDIT.md，另有 1200 秒启动上限；全阶段 T_stop=2026-10-11T14:21:05.888300+00:00，reserve=14:18:05.888300+00:00。本 helper 不管理或重建 Goal，不启动下一轮。

没有 fact_submit、verifier 请求、helper 派生、数学计算、Git 或对外发布。已读 N round5 / X round7 任务，以下不重复 detector 矩阵或非旋转零壁递推。

## 建议先看这里

四个来源没有给任意 CB 对免费提供无零场、低谱、同数据变形或可忽略的局部化源。可迁移的是它们的**操作**。

若当前 N/X probe 停滞，我建议只先做一个短的固定几何源空间测试：把 C054 的流体内真实 Green 控制移到保持 CB 的实法向边界控制，写清其精确实湮灭子；重点是下述算子 \(\mathcal A_N\) 及其边界相位锁定缺陷。这不是要求先有成熟桥，也不预言它会排除一个孤立同数据对。

第二个备选是 C043+C125 的完整源局部化操作：研究截断交换子在 \(H^{-1}\) 中的壁源集中，而不是只估计其加权能量。它适合审查拟议的 X 隐藏流体拼接/限制操作。下面给出非相交壁片的具体检查，并把真正待做的接缝问题分开。不要仅把这个简单检查包装成一轮“新进展”。

**一般 N/X/CB/SC 的难度未在本报告中被证明降低。** 两个候选都仍须有把源空间信息用于原假想对的额外论证。

## 四个承重机制及第一处不能推广

| 来源 | 实际证明所做的操作 | 推到任意 CB 的第一条欠付箭头 |
|---|---|---|
| C029，P5 的一般准则及固定 DtN 扰动 | 若真实 \(U_0\) 在完整 \(G_0\) 无零，共同无界外域在 \(G_0\) 中不能有相对边界，故竞争者 \(D\subset D_0\)。若严格包含，真实两相位给 \(H^1_0(D_0)\) 中 Rayleigh quotient 为 \(k^2\) 的实二维空间；\(\lambda_2(D_0)>k^2\) 排除它。开参考族的稳定性靠完整 DtN、固定域 inverse、近壁 \(|\delta U|\le C\epsilon\,{\rm dist}\) 和全出射尾，而非普通紧集收敛。 | 任意 CB 的真实场没有已付的无零性或 \(\lambda_2>k^2\)。开参考族中的小扰动改变数据；没有把任意假想对带进去的同数据路径。本 helper 未重跑或全读其球场区间证书，因此不将球的认证当本次已复核事实。 |
| C043/031，小容量 | 在固定外球用容量 cutoff 得真实 Dirichlet 子空间的强 recovery；coercive-plus-compact 逆与恢复的单位平面波给 \(u_D\to p\) 强 \(H^1\)。第二壁强制非零的未归一胞腔限制 \(w\)；除以 \(p\) 后用 Poincaré 给正 \(H^1\) 距离。 | 对正容量载体 \(K\)，\(p\notin V_K\)，自由场不是极限解。容量小结论不能以零体积替代，更没有任意对的容量下降过程。 |
| C043/032，正容量极限 | 对**已经存在的**实际严格嵌套对序列，利用 \(w_n=\chi_nu_n\)、\(|w_n|^2=\chi_n|u_n|^2\) 以及实际极限 \(u\ne0\) a.e.，将弱 mask 强制成二值，继而得到强 \(H^1\) 场极限、强 \(H^{-1}\) 的两个完整源和远离 \(K\) 的非零外源测试。 | 既未制造这个实际对序列，也未把极限 mask 变成光滑 CB 外壁。全 Helmholtz 矩相消不删掉 \(T_K\) 或 \(T_{\rm out}\)。把残留源删除就是首个错误推广。 |
| C054，真实源 rank two | \(K_x(z)=U_D(z;d)G_D(x,z)\)，或目标在壁上时用 \(U_D(z;d)\partial_{\nu_x}G_D(x,z)\)。若在流体开集内落在一条实线，实解析恒等式沿源变量 \(z\) 继续到无穷远；相位 \(e^{ikR(1+d\cdot\omega)}\)、某个 \(\omega\ne-d\) 的非零远场系数给矛盾。精确小球层势使其成为真实半径导数；完整新球 collar、Sard 和 Baire 完成限定 singleton 密度结论。 | 控制中心在真实流体开集，这是能延拓到无穷远的地方。控制点移到 \(C^\infty\) 壁上没有同一解析恒等式。添加分离球也不保 CB；数据只近似。即使以后证明 CB 内 singleton 稠密，也不能由稠密性推出每个例外对不存在。 |
| C125，candidate002 | 先在实际流体证明两整壁进入 \({\rm supp}\,V\)，再用 clopen 分离把**整个**实际源分到一侧；单个完整源若有紧支撑解，与 \(W_j-p\) 比较即违背单位平面波。实 cutoff 的 \(C_\chi=[L,\chi]V\) 用 \({\rm div}(|V|^2\nabla\chi)\) 给正加权能量。 | 连通支撑没有给内部连通或正厚桥；精确 \(C_\chi=0\) 没有给近似 coercivity。复 cutoff 没有同一正性。相反材料侧共片的源抵消不被该定理排除。 |

这里 \(L=\Delta+k^2\)，\(W_j\) 只是各自总场的数学零延拓，\(V=W_1-W_2\)，\(T_j=q_j\delta_{\Gamma_j}\)，\(LV=T_1-T_2\)。始终保留原单位入射、两整壁和所有隐藏流体。

## 操作一：固定真实域的实边界源范围，而非增加球或增加测量

### 可迁移的精确操作

给定一个真实 CB 障碍 \(D\)，令 \(q=\partial_\nu U_D[p]\)。对实 \(h\in C^\infty_c(\Sigma)\)，\(\Sigma\subset\Gamma_D\) 是开壁片，取其光滑小法向形变，仅用来定义导数。固定观察点的 Eulerian 导数 \(v_h\) 应满足

\[
Lv_h=0\quad(G_D),\qquad v_h|_{\Gamma_D}=-hq,\qquad v_h\ {\rm outgoing}.
\]

这保持固定物理入射 \(p\)，小的 ambient diffeomorphism 保持 CB 拓扑；没有主张数据不变。C029/C054 的固定域 exact-outgoing inverse 是适当的解析基础，不能倒置任意双壁残差。

用 \(L\Phi=-\delta\)、材料朝流体法向，记
\[
P_x(y)=\partial_{\nu_y}G_D(x,y),\qquad
\mathcal B_{\Sigma,x}h=v_h(x)
   =-\int_\Sigma h(y)q(y)P_x(y)\,dS_y .
\]

其**精确实秩障碍**为
\[
\operatorname{rank}_{\mathbb R}\mathcal B_{\Sigma,x}<2
\iff
\exists c\in\mathbb C\setminus\{0\}:
\operatorname{Im}\!\big(cq(y)P_x(y)\big)=0
\quad(y\in\Sigma).
\tag{A1}
\]

这只是 real-range/adjoint 的候选推导接口，未提交验收。它把“源控制是否可迁移”变成一个具体的物理 \(q\)-Green 相位锁定问题。

### C054 的原证明为什么不能直接支付 (A1) 的排除

源变量在壁附近的真正法向坐标 \(z=y+t\nu(y)\) 中，
\[
U_D(z)G_D(x,z)=t^2q(y)P_x(y)+O(t^3).
\]

每个流体开 collar 内的乘积实张成 \(\mathbb C\)，不意味着 \(t^{-2}\) 的边界极限仍秩二；秩可以由消失的高阶项提供。尤其 \(U_D\) 与 \(G_D\) 在壁上同时为零，不能将原开集恒等式直接限制成非零边界控制。

一个可检查的首个缺陷：设 Fermi 拉普拉斯为
\(\partial_t^2+b(y,t)\partial_t+\Delta_{\Gamma_t}\)；若
\(\operatorname{Im}(cqP_x)=0\) 在该壁片恒成立，形式有限阶 Taylor 运算给
\[
\operatorname{Im}\!\left(c\,U_D(y+t\nu)G_D(x,y+t\nu)\right)
 =
\frac{t^4}{3}\operatorname{Im}
   \left(c\,\nabla_\Gamma q\cdot\nabla_\Gamma P_x\right)
 +O(t^5).
\tag{A2}
\]

理由是两场均有二阶系数 \(-b(y,0)q/2\) 或 \(-b(y,0)P_x/2\)；三阶系数的非实同相部分只有 \(-\Delta_\Gamma q/6\) 和 \(-\Delta_\Gamma P_x/6\)。对 (A1) 取切向 Laplacian，得到上述系数。此处的法向约定、展开及阶数仍是 **helper 未验收代数**。它不是 C075 的双零壁递推，也没有假定光滑壁解析。

所以原流体源相位矛盾可能正由 (A2) 的缺陷启动；(A1) 本身不供给向流体的零恒等式。

### 给 N 的实际消费者与唯一建议推导

在一个假想严格 N 对的基点，令
\[
r=\partial_{\nu_+}U_{D_-}|_{\Gamma_+}.
\]
仅在此已假定匹配的基点有 \(r=q_+[p]\)。对内壁实形变 \(h_-\)，用**内障碍的完整 outgoing 解算子**求 \(v_{h_-}\)，定义
\[
\mathcal A_Nh_-=
\operatorname{Im}\big(\overline r\,v_{h_-}|_{\Gamma_+}\big).
\tag{A3}
\]

若实外壁速度 \(h_+\) 能保持第二张零壁至一阶，必须有
\[
v_{h_-}|_{\Gamma_+}+h_+r=0.
\tag{A4}
\]
故 (A3) 必为零。在 \(r\ne0\) 的片上这是点态实可除性的条件；在 \(r=0\) 处仍必须有 \(v_{h_-}=0\) 以及光滑整壁可除性，不能除去临界点。若 (A4) 在全壁成立，外域唯一性才可识别两者完整一阶出射响应；没有省掉外壁反馈。

**建议下一次只推导一个对象：\(\mathcal A_N\) 的完整实 adjoint/range 障碍，含 \(r=0\) 的闭合域。** 先判断真实单位平面波是否能排除其局部 rank-one phase locking，或明确哪一个切向 Green 缺陷允许它。不要只重新证明 (A1)。

所需新输入不是更多球谐，而是从物理 \(q,G_D\) 排除/控制 (A1) 的边界相位锁定。即便证明所有目标点有 rank two，也只说明某些保持 CB 的扰动破坏零壁；它不排除一个孤立同数据对，不允许虚构原同数据路径。因此它是限定源空间 probe，不是一般 N 已降为技术引理的声明。

## 操作二：在 \(H^{-1}\) 中追踪截断交换子的完整源集中

### 从 C043 与 C125 取出的操作

对实光滑 \(\chi\)，精确保留
\[
L(\chi V)=\chi(T_1-T_2)+C_\chi,\qquad
C_\chi=2\nabla\chi\cdot\nabla V+(\Delta\chi)V .
\tag{B1}
\]

C125 的精确零交换子情形用
\[
\int |V|^2|\nabla\chi|^2
=-\operatorname{Re}\int \chi\overline V\,C_\chi .
\tag{B2}
\]
它只给一个特定测试上的配对，不控制 \(C_\chi\) 的完整 \(H^{-1}\) 范数或出射响应。C043/032 指向正确的保真空间：场的强 \(H^1\) 与**两个完整源**的强 \(H^{-1}\)，不能将零归一化质量误认为源消失。

### 一个必须先通过的最小逻辑检查

在假想 N 对中取 \(D_1=D_-\)、\(D_2=D_+\)，令 \(\chi_\epsilon=1\) 于整 \(\Gamma_-\) 的小邻域，支撑在其 \(O(\epsilon)\) collar，远离 \(\Gamma_+\)。它是光滑 ambient cutoff；只在真实壳内 \(V=U_-\)，材料内使用既定零延拓。

因为 \(V=0\) 在内壁且 own-side 光滑，固定几何下
\[
\|\chi_\epsilon V\|_{H^1}=O(\epsilon^{1/2}),\qquad
\int |V|^2|\nabla\chi_\epsilon|^2=O(\epsilon).
\]
但是 \(\chi_\epsilon LV=T_-\)，从 (B1) 得
\[
C_{\chi_\epsilon}\longrightarrow -T_-
\quad\hbox{强 }H^{-1},
\tag{B3}
\]
而非零。该检查只使用 \(L:H^1\to H^{-1}\) 连续，不需要谱 gap；它是未验收的直接候选推导。

还可保留所有远场角度。定义紧源的 FF4 Fourier 迹
\(\mathcal R f(\omega)=\langle f,e^{-ik\omega\cdot x}\rangle\)。
紧支撑 \(L(\chi V)\) 在特征球上的 Fourier 迹为零，故
\[
\mathcal R C_{\chi_\epsilon}
=-\mathcal R T_-=F_{D_-}.
\tag{B4}
\]
这里实际散射场为 \(-\Phi*T_-\)，故 FF4 的负号已保留。\(F_{D_-}\ne0\) 由单位平面波不可能在非空整壁为零推出。加权 cutoff 能量趋零与完整辐射缺陷保持非零并不矛盾。

这精确定位“把 C125 升成廉价近似分割”的首个失败：先忽略了趋向表面分布的完整源，然后才错误要求小交换子。无需任何新物理构造就能检查这一步。

### 给 X 的唯一建议推导

在一张原壁的普通片上，真实 \(V\) 的迹未必为零。若该片位于另一场的隐藏流体中，可能有
\(V|_{\Gamma_1}=-U_2|_{\Gamma_1}\ne0\)。
一个厚度 \(\epsilon\) 的 collar 截断因而一般有
\(\|\nabla(\chi_\epsilon V)\|_2\) 的 \(\epsilon^{-1/2}\) 主项。
不能先移植上面的 \(H^1\)-小量结论。

**建议推导的对象是完整 wall-collar commutator 的源空间分解：**

1. 迹为零的壁片，保留 (B3) 型单层源集中；
2. 迹非零的 hidden 壁片，保留产生较高阶分布/范数发散的迹项；
3. 在真实横截/共片接缝，证明分解在哪个明确的负 Sobolev 空间闭合，是否有额外接缝分布，并逐项保留同侧差源与相反侧可能抵消。

这是同一个局部化对象的三种界面，不是三条新路线。非相交光滑片的估计较低难度；真正值得 probe 的是完整接缝和隐藏迹控制。如果只得到上述普通 collar 计算，记录为已知机制的诊断后就继续，不应长期分配独立 worker。没有这个源控制，局部 restriction、再拼接或容量极限均不能自动变成 X 的 open-fluid 关系。

它也没有提供把任意原 CB 对变成这种极限的过程。不得把 C043 的条件实际序列当成可自由构造的序列。

## 当前事实核对与未审依赖

2026-10-11 06:57 UTC 前后分别对 C029 zero-free、C043 capacity masks、C054 Green rank、C125 compact support localization 作 fact_search。检索返回的是现有六个限定事实；**没有找到与本报告四个历史来源的上述范围相匹配的当前 fact_id**。这是本次检索范围声明，不是据目录断言当前事实图的完整内容。

随后 fact_get 回读了：

- b94bf5a4f5a56f58：完整壳 incidence 的共同刚性对称轨道限制；对称性是附加假设。它不提供 \(\mathcal A_N\) 的一般边界控制。
- 2abf707933a28273：真实有限余维比较的严格 coercivity 会阻止匹配平面波的 source-preserving approximation；仅删除负角谱仍留下零模。它不提供任意 CB 的正性，更不授权删掉本报告的残留源。

这两次只消费回读陈述及 predecessors=[]；没有声称本 helper 重建其证明。首次带 project 参数的绑定工具返回 Error executing tool fact_search；经官方 pharos mcp-call 的只读调用、及不带参数的项目绑定工具成功恢复查询，未启动 verifier。

四个 C 来源在这里都是**固定提交的历史研究文献**。历史目录/RESULT 报告的 correct 或两审支持不是本次 Pharos acceptance。报告中的 (A1)–(A4)、(B1)–(B4) 及阶数检查均为 helper advice，不能作 downstream predecessor。

尚未本次全审的承重部分：

- C029 P5 的整数区间程序、全部覆盖输出与球场无零证书正文，未复算；
- C043 两份 P 的完整 outgoing foundation（各 11–52 行）与 C054 Appendix F，未重建；实际选读的是操作正文；
- C125 的 C033 finite-boundary-order 完整依赖未打开，仅读了本证明中的精确调用/概述及 DEPENDENCIES；故不将整个 support 定理称为本 helper 的独立重建；
- 任意全类的 shape derivative、\(\mathcal A_N\) 的 range/critical-zero 闭合、X 的完整接缝负 Sobolev 分解，都尚无本次已验收证明。

保留本阶段全部修订：C087 REQ3 才是 radical 包，REQ4 是不同诊断；C088/C095 修订、C111 最新 approval denial、C121/WEB 作者级状态均未升级。本任务没有消费它们的原证明来提出新定理，也没有重开构造路线。

## 阅读账本：实际文本范围

设 S=stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/。以下全部来自 S，不是其他项目或旧运行目录。

| 文件（相对 S） | 本次实际范围 |
|---|---|
| continuation_029/native_phase_015/P5.md | 1–126；353–484。1–126 含全域无零→包含和双实模 min-max；353–484 含全 DtN、固定域 inverse、边界加权稳定。没有将只读标题记为证明阅读。 |
| continuation_029/native_phase_015/S5.md | 全文 1–末行（不足 65 行）。 |
| continuation_043/phase031/native_phase_031/P.md | 53–158；S.md 全文。 |
| continuation_043/phase032/native_phase_032/P.md | 53–159；S.md 全文。 |
| continuation_054/phase044/native_phase_044/P.md | 1–151；显示截断处另以 19–61、62–90 的独立读取补齐。Appendix F 未读。 |
| continuation_125/CB_NEXT_03/topology_T030/candidate002/PROOF.md | 全文 1–125。 |
| 同一 candidate002 的 STATEMENT.md、DEPENDENCIES.md、REVISION_FROM001.md | 全文。 |
| continuation_051/phase041/native_phase_041/S.md | 全文声明，用于防止偷加 Green 源变量全 jets；没有当作已验收证明。 |
| continuation_117/topology_T022/authors/A/001_ACTUAL_RESPONSE_ATTEMPT.md | 全文短作者笔记，仅排重；它是旧固定 spherical seed 响应，不是此处任意域边界范围定理。 |

先于上述原文阅读的目录：当前 TASK、CONTINUATION_POLICY、FOUNDATIONS、RESEARCH_STRATEGY、COVERAGE 全文；history/C001_C064.md 的四目标节及修订/范围检索（另完整读 63–110 行）；history/A01_C122_C133.md 的 C125 节；catalog/C001_C064_FULL_PROOF_GROUPS.json 的四条目标记录；catalog/A01_C122_C133_EVIDENCE.json 的 C125 路径/读级记录。历史 RESULT 长文本的截断显示不算全文审读。

上下文：PROBLEM、OPERATOR、GUIDANCE、LIVE_STAGE、HELPER_TRANSFER_AUDIT；主 AGENTS 分段；N_ROUND5_TASK、X_ROUND7_TASK；ROUTES 当前控制节。旧 materials/task_packet/RESEARCH_REVIEW.md 的 1–180、181–375 全文，以及 SOURCE_MAP 的结构/固定提交定位（未逐条审阅其 66 项）；没有把旧 review 的阅读声明冒充本次阅读。

进展标准来自 .agents/skills/math/assessing-genuine-mathematical-progress/SKILL.md 全文。本报告不评价未读的作者近两小时工作，不修改 ROUTES 或分配 worker。对本次比较本身：**modest but real progress 仅限机制辨析**（流体开源 span→壁源 span 的缺陷，以及小加权能量→非小完整源的失效位置）；对一般唯一性关键桥：**lack of demonstrated progress**。未取得新验收事实，未减少一般 N/X 的核心技术负担。

## GM 发布与有界返回

已按任务的明确授权，使用官方 pharos mcp-call gm_add 发布 direction，verifiable=false。安装版 recovery gateway 固定记录 author=main_agent；实际研究作者为上述 sub12，payload 与本报告均明确这一点，没有修改角色配置。

- GM id：282bb7f5ff7f505a。
- 实际写入时间：2026-10-11T07:07:32.273351+00:00。
- gm_get 回读完成于 2026-10-11 07:07:57 UTC：claim 保留 UNVERIFIED_SOURCE_ADVICE，status=open，fact_id=null，report/home/log links 与本次 actor 一致。
- 请求与原始回执：results/helpers/TRANSFER_MECHANISMS_GM_REQUEST.json、TRANSFER_MECHANISMS_GM_RECEIPT.json（均相对本阶段）。

本 helper 在 1200 秒启动窗口内正常交回；本报告不触发下一次分派、不停止主阶段、不更改 N/X/CB/SC 状态。报告中的来源比较、候选式及建议均不计入新事实。
