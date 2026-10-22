**两相 Helmholtz 自由边界：全局造相机制与固定原平面的源接口**

2026-10-22（香港）· sub63 · execution_backend: PHAROS · **ADVICE_ONLY，来源机制调查已自然完成。**

执行任务：tasks/focus-review-1200-20261022/HELPER_TWO_PHASE_FREE_BOUNDARY_SOURCE_MECHANISM.md。本次是新的一项正交文献机制调查；没有重做已完成的两正基态源／固定嘴消费者。

**结论：所选机制真正构造全局两相区域，但没有给原题两个完整 CB 零壁。建议本项调查在此停止，不派生 worker 定理。** 决定性缺桥是源与物理问题的转换：原文的两相是一个实函数的正负相，其自由源为相内正测度；声学出口通过另造体介质，使总场在界面上等于所选的非零实入射场。原题需要固定系数一复平面下的齐次外域场，以及由该场决定的完整复面源和零 Dirichlet 壁。这些等式没有被原文的全局存在性支付。此判断只限下述具体转移，不是否定两相自由边界理论、其它新机制或原题反例的存在。

**所选原件与机制。** Pu-Zhao Kow、Henrik Shahgholian，*Multi-phase k-quadrature domains and applications to acoustic waves and magnetic fields*，Partial Differential Equations and Applications 5, article 13 (2024)，[发表页与 DOI](https://doi.org/10.1007/s42985-024-00283-1)。本次数学编号、假设与证明阅读均按 [arXiv:2401.13279v2，2024-04-01](https://arxiv.org/abs/2401.13279v2)，检索时仍为最新版本；发表日期为 2024-04-13。选择的是 **§3 的两相 partial balayage、Theorem 3.1**，不是把 §2 的容器内变分解直接称为完整外域构造。

为避免与原障碍 \(D_1,D_2\) 混淆，下文把文献的正负相改记 \(E_+,E_-\)，文献势记 \(w\)，\(L_k=\Delta+k^2\)。在同频 \(k_+=k_-=k\)、\(\lambda_+=\lambda_-=1\) 下，其全局方程是

\[
 E_\pm=\{\pm w>0\},\qquad
 \operatorname{supp}\mu_\pm\subset E_\pm,\qquad
 L_kw=\chi_{E_+}-\chi_{E_-}-\mu_++\mu_-,
 \qquad w=0\quad\text{于 }(E_+\cup E_-)^c.                 \tag{Q}
\]

这里 \(\mu_\pm\) 是**预先给定、紧支撑且支撑不交的正测度**。存在性不是无条件的。令 \(\omega_k(\mu)\) 为单相 balayage 的非接触集，\(\omega_{k,A}(\mu)\) 为限制在开集 \(A\) 的版本。Theorem 3.1 保留全部条件：

\[
\begin{gathered}
 \mu_+(\mathbb R^n)+\mu_-(\mathbb R^n)<c_k(R_k),\\
 \overline{\omega_k(\mu_-)}\cap\operatorname{supp}\mu_+=\varnothing,
 \qquad
 \overline{\omega_k(\mu_+)}\cap\operatorname{supp}\mu_-=\varnothing,\\
 \operatorname{supp}\mu_\pm
 \subset\omega_{k,\,\mathbb R^n\setminus
                 \overline{\omega_k(\mu_\mp)}}(\mu_\pm).
\end{gathered}                                                   \tag{H}
\]

其中 \(R_k=k^{-1}j_{(n-2)/2,1}\)，
\(c_k(r)=(2\pi r/k)^{n/2}J_{n/2}(kr)\)；
\(j_{\alpha,1}\) 是 \(J_\alpha\) 的首个正零点。原文 (3.3) 中 \(j_{(n-2)/2}\) 采用首零点的简写。条件中的闭包已逐页目视核对，不能按文本抽取结果省掉。Theorem 3.2 以额外的局部质量集中条件给出 (H) 的充分版本，没有附带完整光滑拓扑结论。[原文 §3，pp.15–22](https://arxiv.org/pdf/2401.13279v2#page=15)

全局构造的实际承重步骤如下。先以实基本解的势为障碍，在非接触集有界的可行类中取满足 \(-L_kv\leq1\)、\(v\leq\Psi_k*\mu\) 的最大 \(v\)，得到单相缺口势 \(W^\mu_k=\Psi_k*\mu-v\)。再对有号源 \(\mu_+-\mu_-\) 取满足两相源不等式的最小上解。总质量条件使包络 \(\omega_k(\mu_++\mu_-)\) 具有 \(k\)-最大值原理；Kato 不等式、源项的序单调性和比较原理约束最小上解。Theorem 3.1 的证明用全空间与限制开集的单相势之差构成上下障碍，借 (H) 保证各源仍严格留在自己的正负相内，最后以其完整正负集定义两相。因而这里确有一次全局自由边界选择，未在最后假设一个未说明的实壁逆。

§2 的变分背景说明正性／谱阈值为何承重。先在 \(\mu_i,\lambda_i\) 为有界实密度、\(u_i\in H^1_0(\Omega)\) 的情形考虑：

\[
 J(\mathbf u)=\sum_i\int_\Omega
 \bigl(|\nabla u_i|^2-k_i^2u_i^2-2(\mu_i-\lambda_i)u_i\bigr),\qquad
 u_i\geq0,\quad u_iu_j=0\ (i\ne j).
\]

其有界 Lipschitz 容器要求 \(k_i^2<\lambda_1(\Omega)\)。仅有 \(H^1_0(\Omega)\) 解不保证零延拓后没有容器边界面源；Theorem 2.4 的结论也只到较弱的支撑包含。原文 §3 开头明确为修复声学应用所需的严格源包含而改用 balayage。本报告采用该较强全局版本。不能把其最大值／coercivity 输入直接套进原题已经承载非零 \(k^2\) Dirichlet 本征场的壳。

**它实际造出了怎样的完整边界。**

| 项目 | 所读定理实际保证及边界 |
|---|---|
| 全局性 | 两个不交、有界、开相及其全局紧支撑势；不是只给某个局部零壁片。源支撑严格包含于对应相。 |
| 光滑性 | Theorems 3.1–3.2 没有声称每张完整边界均为嵌入、单侧、\(C^\infty\) 闭曲面。势在离源邻域的椭圆正则性不能替代零集的完整光滑性；临界界面没有被消除。 |
| 拓扑 | 没有保证每相材料路径连通、完整边界连通、自身补集连通，也不指定柄数。两相可接触；不能自行平滑、填孔或加连接后保留 (Q)。 |
| 自由边界数据 | \(w=0\) 是该实势的相边界条件。对接到开零相的光滑边界片，零延拓给零一阶 Cauchy 数据；共同正负相界面可有非零、相容的梯度，不能把两个侧法导独立指定。 |
| 近壁方程 | 源紧含于相内，因此在自由边界的相侧 collar，\(L_kw=+1\) 或 \(-1\)。即使边界很光滑，这也不是原题的齐次壳方程。 |

表中的 Cauchy／近壁说明是对原方程的接口辨认，不作为本项目新定理。没有把文献的实正负“相”认作原复场的实、虚两部分。

**出射条件确有正面内容，不能仅因作者用实核就判失败。**

三维的 balayage 核是 \(\Psi_k(x)=\cos(k|x|)/(4\pi|x|)\)，不是 Sommerfeld 出射核。但令

\[
 \nu_Q=\mu_+-\mu_--\chi_{E_+}+\chi_{E_-},
 \qquad \Phi_k^+(x)=\frac{e^{ik|x|}}{4\pi|x|},
\]

(Q) 给出 \(L_kw=-\nu_Q\)。由于 \(w\) 紧支撑，分布卷积恒等式为

\[
 \Phi_k^+*\nu_Q
   =\Phi_k^+*(-L_kw)=(-L_k\Phi_k^+)*w=w.                   \tag{R}
\]

所以该**完整有号缺陷源**确实不辐射，其出射势在远处恒零。它也给出两份体／测度源
\(\mu_+-\chi_{E_+}\) 与 \(\mu_--\chi_{E_-}\) 的相同外势。原文的紧支撑非散射出口是真实内容；(R) 只是整理其方程的表示，并未将它升级成 sound-soft 对。

测试 (Q) 所得 Helmholtz 矩恒等式包括对 \(p=e^{ikd\cdot x}\) 的测试，甚至包括整个可配对测试类。这是**一个给定源的测试等式**，没有把两份源分别指定为由同一个原单位入射激发的实际障碍响应。无须添加入射数据才能作这些测试，但也不能把测试函数 \(p\) 当作构造中已锁定的物理入射。

**与原题的精确对接：失败发生在下列等式，而不是“还差一点正则化”。**

原题的每个合法体必须有

\[
 U_j=p+s_j,\quad L_kU_j=0\ \text{于整个 }G_j,\quad
 U_j|_{\Gamma_j}=0,\quad
 q_j=\partial_{\nu_j}U_j,\quad s_j\ \text{outgoing}.       \tag{P}
\]

令 \(\Lambda_j^+\) 为该完整自身外域的出射 Dirichlet-to-Neumann 算子，则固定几何的实际源为

\[
 q_j=\partial_{\nu_j}p-\Lambda_j^+(p|_{\Gamma_j}),\qquad
 U_j=p-S_j^+q_j.                                         \tag{C}
\]

外 Dirichlet 唯一性已经固定 \(q_j\)；内部共振不允许另挑一份方便的密度。对假想同远场对，零延拓 \(W_j=\mathbf1_{G_j}U_j\) 给出

\[
 V=W_1-W_2\ \text{紧支撑},\qquad
 L_kV=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}.             \tag{S}
\]

(P) 的完整几何、(C) 的实际单层源表示、(S) 的所有隐藏流体和完整面源均与原生接受事实 **4cd51a75ed22d09d，parts 3、6** 的准确范围一致；本次读取了其陈述，没有重审证明。隐藏流体中的 \(W_j\) 保留各自实际场，不以共同外场强行替换。

1. **直接把文献势认作相对场不成立。** (Q) 在相侧 collar 有非零体右端，而 (S) 只在原完整壁上有面源，离壁的每个真实流体分支均为齐次方程。将 \(\mu_\pm\) 设为常体密度以消掉近壁右端，会使源支撑抵到相边界，失去本次选用存在性机制的严格内部支撑输入。将 \(\mu_\pm\) 设为 \(q_j\delta_{\Gamma_j}\) 已不满足相内支撑，实正测度性也没有保证；改选一份正密度则没有支付实际关系 (C)。这是具体源空间及方程失配，不是已经证明一般源不可实现。

2. **原文的声学出口会选择介质。** 2401.13279v2 Theorem 1.1 假设一个实整入射 \(u_0<0\) 于两相全部边界，随后构造 \(\rho_\pm\in L^\infty(E_\pm)\)，使

   \[
   (L_{k_0}+\rho_+\chi_{E_+}-\rho_-\chi_{E_-})v=0,\qquad
   v=u_0\quad\text{于 }(E_+\cup E_-)^c.
   \]

   它允许取 \(k_0=k\)，所以固定原频率并非这里的决定性障碍。但 \(u_0\) 的选择与介质构造是额外自由度。证明先在边界邻域令 \(v_0=u_0+w\)，再以体右端除以 \(v_0\) 定义局部对比度，并借保持符号的延拓造出内部对比度。为核对这一箭头，本次只追读它明确调用的 Kow–Salo–Shahgholian [arXiv:2303.12605v2，Lemma 2.3、Theorem 2.4](https://arxiv.org/pdf/2303.12605v2#page=6)：其 (2.7) 正是 \(\rho=-L_{k_0}v/v\)，而内部 \(v\) 用截止函数与一个非零常数拼接。这是同一个机制的依赖读取，没有另开第二条文献路线。

3. **界面总场的值已经不符。** 原文构造在每个相边界有 \(v=u_0\ne0\)，而不是 \(v=0\)。其保持实符号的假设也不适用于原复平面。即使尝试把 \(u_0\) 换成处处非零的 \(p\)，除法会改变对比度的实性／符号，且边界值仍是 \(p\)，绝不会仅凭该延拓得到 sound-soft 壁。分别为 \(\Re p,\Im p\) 使用构造，会得到各自设计的介质，没有证明同一个介质、同两张完整界面同时相容。取实部、复缩放或后加 \(p\) 均没有补上 (C)。

4. **两相声学应用是一个含正负对比度的组合介质。** 它不是分别照射 \(E_+\) 和 \(E_-\) 两个障碍所得的相同散射数据；删除任一相会改变完整总场方程，不能拆分非散射结论。即便只使用 (R) 的两源外势相同，也仍缺各自边界上的 \(p+\Phi_k^+*(\mu_\pm-\chi_{E_\pm})=0\)。这条完整复迹约束不在 balayage 的可行集或最小化条件中。

因此，原 \(p\) 没有进入源选择机制成为实际约束。允许按固定 \(k\) 选择更小质量、更集中且分离的自由正测度，确能满足文献的部分前件；这不能当作对原 \(q_D[p]\) 的可调预算。报告不采用“先任选 \(q_D\)，再假设它可实现”的条件转述。

**独立性与止损判断。**

| 已停放机制 | 本次来源提供的不同内容 | 原题接口是否被支付 |
|---|---|---|
| 单相 Pompeiu／常体源转换、2204.13934 的单相源改写 | 两个竞争正负相由全局最小上解共同选出；条件 (H) 使两个源均留在相内 | 没有由实际复面源推出相内正测度，也没有固定 \(p\) 的约束反传。不是重做单相 Fourier 除法。 |
| 固定 incoming 的 nodal-design、Runge＋Thom | 在合适源条件下直接得到全局相区域，无需“近似后再假设实壁逆” | 造出的势方程、总场界面值、介质和正负相含义均不同，不能借此绕过原 outgoing Cauchy 图。 |
| R019 的双实壁 section 与联合 degree；当前目标近似后修补 | 提供另一种全局区域选择方法，方法本身不靠 R019 的特殊两维缺陷 | 未给当前原 \(p\) 几何的完整实相位像、源自洽或 CB 拓扑；不能把原 R019 控制或两腔参数移来填空。 |

本次新增的是**有完整原件支持的来源不转移结论**，没有新增独立原 \(p\) 输入。R019 的原审双壁逆、同单位平面远照明和有限分离材料物理对保留原信用；本报告没有否定它们，也没有把未登记当作错误。当前原生源零点与一次下降的成果同样不受本项文献判断影响。

这里停止所选“二相 balayage → 原题双 CB 零壁”的转移，不再以更多相、腔、端口、模态或自由入射延长它，不提出假设全部缺失逆的后继任务。没有给一般 CB 不存在定理；原题完整终点仍未得到。

**实际阅读、版本与执行记录。**

- 完整读本次 TASK、PROBLEM、replenish6-closure-mechanisms-20261022 的 START_HERE.md、POLICY.json、USER_REQUEST.txt；读 GUIDANCE 当前顶部有效条款及 Do not cite 部分、OPERATOR 当前授权／语言偏好。未执行 main 的重新分配、控制拍或宏审；其既定时钟不由本 helper 修改。
- 旧范围：Schiffer_Pompeiu_actual_source_interface_20261021.md；Helmholtz_quadrature_source_support_20261021.md；2106.15154_U2_real_two_phase_scope.md；C_GLOBAL_FAILURE_SYNTHESIS_0115.md §§2–3；C_FIXED_INCOMING_NODAL_DESIGN_SCREEN.md 与 C_EXACT_TRANSPLANTATION_ORIGINAL_PAIR_SCREEN.md 全文分段；COUNTEREXAMPLE_PROGRESS_20261022_1203.md。R019_CURRENT_WALL_INVERSE_TRANSFER.md 定向读开头及 §§1–2 的实际相位／完整实模块接口，未声称重读 R019 原证明。
- 默认绑定的 GM 检索成功，并完整读取 c19896a3d6b502bb；显式 project 参数的首次 GM 调用报错，未以错误返回作无先例依据。fact_get 读取 4cd51a75ed22d09d 陈述。没有 gm_add、fact_submit 或事实图修改。
- 先作完整命题式 arXiv theorem 查询，其返回与本问题无关；继用公共检索词 “two-phase Helmholtz quadrature domains existence” 与 “multi-phase Helmholtz quadrature free boundary” 定位上述原件。仅对选定题名作 version／correction 核对；未发现独立勘误记录不作穷尽声明。检索中出现其它较新 multiphase 条目，但未展开、未拿来作前提，也不声称搜尽全部理论。
- 2401.13279v2 实读：pp.1–5 的定义、(1.7)、Theorem 1.1 及证明／三条 remarks；§2 pp.8–15 的全部变分陈述和证明；§3 pp.15–22 的定义、Theorems 3.1–3.2、Lemmas 3.3–3.7 及所写证明。另逐页目视核 pp.17、21 的闭包、限制开集与源包含；网页截图失败后改读本地 PDF 页图。未追读 GS12／GS24 原始依赖，也未把附录 Pompeiu 讨论作为新输入。发表页核了元数据；没有声称发表版与 v2 全文逐字一致。
- 2303.12605v2 实读 pp.6–8，(2.3) 至 (2.13)，包括 Lemma 2.3 和 Theorem 2.4 的完整延拓／对比度证明及非辐射解释；未展开其余存在性、正则性理论。arXiv 当前仍为 v2（2023-09-21），发表 DOI 为 10.4171/IFB/515。
- 公共原件一次下载／提取缓存于 literature/papers/2401.13279v2.pdf、同名 .txt、-p17.png、-p21.png，以及 2303.12605v2.pdf、同名 .txt。两份 PDF SHA-256 分别为 9b96c17fcf5b73e53fe8dec7a44829ff4ce8a91334c9ffcdb3d3b519bc72677d、0142c05ef3ae96dce27f53410d279ba22f509661fac18c4cbce2d4c28dc0fee5。

本次只写本公开报告并缓存公共来源；无数学计算、数值构造、新 actor、gate、外部发布／消息、worker 私有记忆读取、主策略文件／Goal／账户／模型更改或二维操作。本报告为机制阅读建议，未取得原生事实身份。
