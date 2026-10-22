**C2 原源同伦：算子细节、历史绑定与本次阅读边界**

2026-10-22 香港时间；sub56；execution_backend: PHAROS；ADVICE_ONLY。配套[决策卡](C_ORIGINAL_SOURCE_HOMOTOPY_SCREEN.md)，不是新事实或重审 R019。以下推导只用于辨别方案所需接口；被新证明承重时仍须 worker／verifier。

**1．实际源、变量与零集。**

R019 在归一化坐标 \(y=kO^Tx\)、\(Oe_z=d\) 中取 \(\zeta=u+i/10\)，固定其精确 \(a,b=a+2\pi\)，并定义
\[
 q_0(\lambda)=e^{i\chi}\{-iH_0(a)j_0(|y|)
             -i\zeta H_3(a)j_3(|y|)P_3(y_z/|y|)\},
\]
\[
 Q_j(\lambda)=\frac{e^{i\chi}\gamma\zeta}
 {\alpha(1/10)[j_j(b)-E_jj_j(a)]}\,j_j(|y|)P_j(y_z/|y|),\quad j=1,2.
\]
这里 \(H_j=j_j+iy_j\)、\(E_j=H_j(b)/H_j(a)\)，\(\alpha,\gamma\) 为原固定实常数。K1 已以解析式支付两个分母不为零；没有重跑有限证书。当前物理几何用 \(x\) 坐标，\(k,d\) 始终固定。

取 \(Q_\tau=\{\omega\in\mathbb C^3:\omega\cdot\omega=1,\ |\operatorname{Im}\omega|<\tau\}\)。主卡的函数在 \(\overline{Q_{\sigma+\delta}}\) 附近全纯、轴对称、实球面上实值。起始 \(\sigma,\delta\) 要选在已构造族的共同解析域以内；不能假定任何预给宽度都已由那一个固定族支付。两个径向图各给一个球状 CB；这只是寻找一个反例的明确族，不声称覆盖任意 CB。取包含起始小 \(t_*\) 全柱面的严格余量，所有常数先于任何投影阶数选择。

对所有域内参数，\(U_{D_-}[f]\) 是在整个 \(G_{D_-}\) 上的唯一实际声软场。式 (1) 可先在整球面的 \(H^s(\mathbb S^2;\mathbb C)\times\mathbb R^2\) 中定义，再检验解析像域。全部物理零点构成
\[
 \mathcal Z=\{(t,r_-,r_+,\lambda,c):\mathscr R=0\}.
\]
在零点 \(e=U_{D_-}[f_{t,\lambda}]|_{D_+\setminus\overline{D_-}}\) 自动属于完整壳本征空间；保留场变量或旧卡的全壳变分式即可避免随重数变化选基。80586ba8c9e84cbe 的层势和余项条件仅在这种实际 realization 下可用。其 \(\delta_d\in K\iff h/t\in K_0\) 不是生成 \(\mathcal Z\) 的方程解法。

K 中是**增广解的连续 section**，不是控制零点的连续选择。现有二维度数属于这个 section 上的 \(c/t:A\to\mathbb R^2\)，不属于尚未证明 Fredholm 的原始 \(\mathscr R\)。要用同一个 section 延续，需要其定义于整个 \([t_*,1]\times A\)，并有
\[
 \inf_{t\in[t_*,1],\,\chi,\,u\in\{.08,.09\}}
            |c(t,u,\chi)|>0,
\]
及形状域边界避零。此时连续同伦才保留 \(-2\)，每个截面有根，无需选择一条根曲线。若 section 本身折叠／多值，则必须先构造保留全部解的约化、定向与紧尾；所有局部指数一起计数，不能换一个方便分支后继续使用原绕数。这里没有捏造一个现成的全局紧映射 \(T\)，也没有把投影迹方程的有限根认成完整根。

**2．为什么普通全局度数没有自动入口。**

在完整零点，令 \(q_\pm\) 为同一实际场在两壁沿材料外法向的导数。内壁形变产生边值 \(-q_-h_-\)，由实际出射 Dirichlet 解传播至外壁；外壁评价移动给 \(q_+h_+\)。因此主卡式 (2) 的两项及符号固定。入射变化的完整列为 \(U_{D_-}[\dot f]|_{\Gamma_+}\)，不是自由密度；\(\lambda,c\) 的这些列只有有限维。

在 \(q_+\) 处处非零的子域，实线性输出变换 \(w\mapsto\overline{q_+}w/|q_+|^2\) 有界可逆。将结果拆成实、虚两行，几何导数呈
\[
 (h_-,h_+)\longmapsto
       (h_+-K_1h_-,\ -K_2h_-),\qquad
 K_2h=\operatorname{Im}
       \frac{\overline{q_+}\mathcal E_{-+}(q_-h)}{|q_+|^2}.
\]
真实墙之间有正距离，传播核的外侧评价平滑；内壁解算及任意固定阶导数后，该跨壁映射仍提升任意有限正则阶。故在固定同阶 \(H^s\) 上 \(K_2\) 紧。无限维空间之间的紧算子不可能同时有闭像和有限维余核；有限秩入射列不改变此障碍。该原始实迹导数因此不提供通常的 Fredholm 指数零框架。此诊断已在 R019 起点适用，绝不否定它在不同解析权重／像空间中的成功逆。

R019 的 \(Q^n\) 归一化、完整双向高阶传播与实投影，恰是解决这个问题的实质输入。其小邻域控制、复模量分支及正剩余宽度不能仅由“每件合法障碍的前向问题可逆”推广。法向退化点及新的壳谱交叉则更须保留全方程；没有固定重数或两控制永远足够的假设。

**3．已能支付的边界与未支付的边界。**

固定内体正则类的紧性是一个**条件域事实**：较宽管上范数有界，在较窄管和每个固定实 \(C^m\) 中有收敛子列；正径向下界使极限仍为合法光滑星形体。把完整外场问题拉回固定外球的能量域，系数连续，真实出射唯一性及局部逆连续性在这个紧类上给有限统一逆界。它没有证明 \(\mathcal Z\) 会一直留在该类。

对紧 \(\lambda\) 和有界控制，有限 \(j_0,j_1,j_2,j_3\) 场在实远处统一为 \(O(r^{-1})\)。固定外球上的实际出射 Cauchy 数据及完整 Green 表示给 \(|s(x)|\le C_s/|x|\)。因此
\[
 |U(x)|\ge t_* - C/|x|,
\]
当 \(|x|\) 大于固定外球及 \(2C/t_*\) 时严格非零。于是可取更大的有限 \(R\) 排除外壁半径边界。此处保留辅助入射的真实衰减项，未将总场当作出射场；不是偷用原平面专属无零结论。它仍以**内体紧正则预算**为前件。

在目标 \(c=0\) 零集上，\(\sup|f_{t,\lambda}-p|\le(1-t)(1+\sup|q_0(\lambda)|)\)。C043 phase031(C) 的第二个准确版本遂排除 \(t_n\to1\)、内体在共同球而容量趋零的匹配序列，无需先限域外体。一般 entire 场仅在紧集趋 \(p\) 的旧失败不能照搬到这个有全实域一致界的有限模族。

对任何成功壳，C043 的能量／支撑论证还给正体积门槛；这不阻止某一点壁距趋零，不能取代 reach、正间隙或复域预算。若完整几何留在上述紧合法域、\(t_n\to t_\infty\)、\(\lambda_n\to\lambda_\infty\)，前向连续性使 \(\mathscr R=0\) 在极限保留。因而在这种情况下“源相容性丢失”不是独立的不闭性；问题是是否存在投影到更大 \(t\) 的零点，而非同一合法极限会突然忘记整壁方程。

**4．C137 对精确辅助源的合法使用。**

用 R019 的完整同心基壳作 C137 参考（允许 \(\alpha_1=\alpha_2=\alpha_3=0\)）。其整个参考核产生固定 \(\ell_0\)，且所有 \(q_0(\lambda)\) 都属于参考源像，故 \(\ell_0(q_0)=0\)、\(\ell_0(p)=1\)。这是参考几何身份，不是声称 \(q_0\) 在当前变形 pair 上仍兼容。

在 C137 指定的同一个全局 \(C^4\) 小拉回 \(F\) 下，保留
\[
 \ell_0(g_e^F)=\ell_0((G_F-G_0)u)
                +\ell_0(G_0R_0(A_0-A_F)u),\quad u=e\circ F.
\]
该源误差界作用于全部实际壳场。严格地说，载荷为反对偶泛函
\[
 \langle\mathfrak L(f),v\rangle
 =\langle(\partial_R-\Lambda^{out})f,\operatorname{Tr}_{S_R}v\rangle,
 \qquad v\in V;
\]
\(L_0,L_p\) 使用此 \(V'\) 范数（或其已证上界），包含完整迹常数。其真实外球逆范数
\(M_{\rm inv}=M_{\rm ext}/(1-M_{\rm ext}C_{\rm ext}\|F-I\|_{C^4})\)
是对所有右端的算子界。因此只须以真实载荷
\(t\mathfrak L(p)+(1-t)\mathfrak L(q_0)\) 代入，才得到主卡式 (3)；没有沿用原 \(p\) 的单个响应常数来代替辅助响应。对固定足够小的整个 \(F\) 域取上界，可选统一 \(a_*<1\)、有限 \(b_*\)，从而有统一 \(t\le b_* /(1-a_*+b_*)<1\)。预算符号 \(a_*,b_*\) 不同于 R019 的基球半径 \(a,b\)。

这项检验指出必需的非微扰步骤：若控制边界还保持原指数，根就必须走出这一小几何域。走出小域可以是完全合法的大变形；不能称原题不可能。c9 的强解析邻域结论仅按它指定的 \(Q_\sigma\) 和阈值使用，不改成所有 \(C^1\) 小解析图或任意正解析宽度。若放开 \(u\) 的紧区间，最后还要独立保证 \((1-t)q_0(\lambda_t)\to0\)，不能让 \(u_t\) 按 \((1-t)^{-1}\) 发散后把余源略去。

**5．准确来源与本次读取。**

以下路径均相对项目根；未访问其它项目或 C158。搜索命中不是全文阅读。

- 任务 `tasks/launch-20261021/helper_c_original_source_homotopy.md` 全文；PROBLEM 全文；OPERATOR 当前授权／偏好段；GUIDANCE 当前 3C+3U 与接续约束段。ROUTES、历史检查点只关键词定位，未冒称全读。当前任务明确自然有界完成、无新 Goal／actor／gate。
- `materials/history-preservation-20261021/by-id/R019.md`：本次直接读 1–122、1350–1375、1450–1617；其中 K 的 1480–1536 和 1536–1593、两个 scoped statements 另作有界补读，恢复合并输出的截断。相关精确范围是 K1–K10、参数域、所选增广族与未选控制零点、端点声明；未重读全部 2044 行或运行嵌入程序。旧本人全读记录保留在 `C093_C095_POSITIVE_REUSE.md`，不加算本次覆盖。
- R019 固定源：提交 `5afeef3da02a27edf671e3b35f90083fd504ec03`，`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/revision/CORRECTED_PROOF_MINIMAL.md`；已有 SHA256 `cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff`。本次不重算证书或声称新增原生接受。
- 原审直接补读：`counterexample-evidence/C093_reviews__ANALYSIS__candidate_001__REVIEW.md` 88–112；`C093_reviews__PHYSICS__candidate_001__REVIEW.md` 78–101；`C095_reviews__REVISION_EQUIVALENCE.md` 1–22、91–115 的定向段（合并输出 R 段有截断，不计该段完整阅读，K／II 段 103 起另补读）。它们核的是实际局部柱面及局部 section，不是全局 \(t=1\) 同伦。
- `C093_RETURN_BINDING_REQ1.json` 全文：2026-10-01T14:08:23.734Z 原返回 correct、0 critical/0 gaps；原 S `1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d`，原 P 输入绑定 `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f`。原 P 绑定与 R019 修订绑定不混用；没有 proof echo 的事实保持。`R019_CERTIFICATE_SCOPE_AFTER_GATE.md` 全文；三项文字见证缺口与历史数学信用的区别保留，不建议重开整库审核。
- `literature/notes/N_C135_affine_source_interface_20261021.md`、`N_affine_remainder_architecture_20261021.md` 全文。本次 native `fact_get` 实际取得 80586ba8c9e84cbe、c9b870abbc056ca4 完整陈述，未读 proof。805 不证明 realization；c9 后出的 accepted 状态不被其冻结 AUTHOR 标头覆盖。
- `control/launch-20261021/C_POSITIVE_NECK_MATCHING_ARCHITECTURE.md` 本次直接补读 135–320，包括最终整壳变分式 (10a)；开头的合并读取有截断，单模／替代模板范围按已显内容和旧完成卡恢复，不另声称全篇重读。`worker_report/stage11n/20261021T205159Z.md` 全 146 行；未重读 n23 全证明，失败按其 AUTHOR_UNVERIFIED 完整报告引用。未读 worker-local memory。
- `C043_PLANE_DISTANCE_SOURCE_BUDGET.md` 1–180 完整重读，重点 A–C 的量词、完整实际逆、全域与紧集入射收敛区别。其所引 phase031 原 S/P／原审本次未重读，使用已绑定 source card；`C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md` 合并输出截断，不把它列作本次承重全文来源。
- C137 本次直接读固定公开快照 `N_FIXED_ANALYTIC_EXTENSION_REVIEW_SNAPSHOT/historical/C137_STATEMENT_PACKET_002.md` 1–145，及 `candidate/sources/C137_PROOF_PACKET_002.md` 137–370，覆盖全核测试、完整两项误差、实际所有右端逆和真实载荷。固定提交 `99e34bc1c748dda09f0130ed9220dc87be4813da`，P SHA256 `143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38`，S SHA256 `62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4`；绑定及原 correct 取已有来源卡，不把此处冻结 pending 文案当终态。未重读 Lemma 1–2 全部基础或特殊三重族。
- 原生 GM 只读检索：R019／affine／source continuation／homotopy／endpoint，另限 dead_end、obstacle、plan；与明确卡片关键词检索交叉。命中 n23 `cfe18e82cbf33bbc`、失败综合 `0766bd518c889077`、颈缺口 `0b23fc836ee382a9`、旧仿射方向等；只读摘要，没有将检索未命中说成穷尽所有历史。最初带 project 参数调用报错；去掉参数后在已绑定项目的原生读取成功，失败不计证据。

本次没有导入新的全局延续文献定理。所讨论的同伦规则是 R019 已完整使用的二维绕数／有限维度数规则；新负担在物理约化及边界估计，无需另一次广泛文献检索。没有数学计算、证明提交、共享记忆写入、路线或根控制变更、actor／模型／账户变更、外发或重复派工。
