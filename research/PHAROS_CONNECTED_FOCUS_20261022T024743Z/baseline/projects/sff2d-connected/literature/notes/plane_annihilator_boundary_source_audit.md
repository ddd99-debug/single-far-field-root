**原平面波的一阶消去算子：完整边界、主符号与环域法向像筛查**

sub2；2026-10-21 UTC。按 [指定任务](../../tasks/helper_plane_annihilator_boundary_source_20261021.md) 执行的有界 primary-method/source-architecture screen。**ADVICE；以下边界推导和适用性判断不是 native fact、独立验收或派工。** 固定 [PROBLEM](../../PROBLEM.md) 与 [GUIDANCE](../../expert_guidance/GUIDANCE.md) 不变。此前全部报告，包括 [147 行全局复核及其 Robin 来源](global_architecture_after_mixed_gluing.md)，均保留。

**结论：没有筛出新的终端源估计；可执行新 worker probe 为 0。** 两个消去算子确实给出对原平面波专属的完整边界系统，并且该系统在光滑密度类中恰好选出原实际源的一条复直线。主符号、完整 Jordan 指标及辐射严格性都可以精确说明；它们仍没有把这条直线与任意完整环域本征核的法向像分开。这里的负判断针对本次读到的方法与下面的精确接口，不是原题或全部边界方法不可能。

本次与旧 Robin 可解性筛查的区别是：实际算出了两行的 Cauchy 迹、主符号、交换子、指标与全源 Calderon 含义，再检查其有号消费者。没有重做普通算子存在性、Hardy 补全、四图继续或平移增秩练习。

**1．固定法向后，实际两行是什么**

令 Γ 为一件原可容许材料 D 的完整边界，ν 从材料指向其外流体，τ=Jν 为逆时针单位切向，s 为弧长，并固定

\[
\partial_s\nu=\kappa\tau,\qquad \partial_s\tau=-\kappa\nu.
\]

因此圆的 κ 为正；一般 κ 可变号。固定原 k,d,p，令 e=Jd，U=p+s_D，q=∂νU。这里 s_D 是散射场，弧长导数始终写 ∂s，不混用。对 c=d,e 置

\[
A_c=c\cdot\nabla-ik(c\cdot d),\quad
a_c=c\cdot\nu,\quad b_c=c\cdot\tau,\quad v_c=A_cU=A_cs_D.
\tag{1}
\]

这是同一个场的空间导数，没有改变入射方向、引入入射角导数或增加数据。两个 v_c 均解齐次 Helmholtz 并出射。完整零迹给出

\[
\nabla U=q\nu,\quad
\operatorname{Hess}U(\tau,\tau)=\kappa q,\quad
\operatorname{Hess}U(\nu,\nu)=-\kappa q,\quad
\operatorname{Hess}U(\nu,\tau)=\partial_sq.
\tag{2}
\]

例如第一条 Hessian 式来自 0=∂s²(U|Γ)=Hess U(τ,τ)−κq；混合式中 ∂sν 与 ∇U 正交。于是

\[
 f_c:=v_c|_\Gamma=a_cq,\qquad
 g_c:=\partial_\nu v_c=b_c\partial_sq-\kappa a_cq-ik(c\cdot d)q.
\tag{3}
\]

这些式子在 q=0、a_c=0 或 κ=0 处仍成立；没有除以任何一项。尤其 q 的零点处仍可能有切向导数项。

令 ΛΓ 为**精确外域出射 DtN**，法向仍为 ν，不是外域作为流体域的外法向 −ν。它在固定任意 k>0 的光滑外域 Dirichlet 问题上定义；材料内部或待比较环域的 Dirichlet 共振不妨碍它。实际两行是

\[
\boxed{\ B_{\Gamma,c}q=0,\quad
B_{\Gamma,c}:=\Lambda_\Gamma M_{a_c}-M_{b_c}\partial_s
             +M_{\kappa a_c}+ik(c\cdot d)I,\quad c=d,e.\ }
\tag{4}
\]

可在 H¹(Γ)→L²(Γ)² 审看该系统；实际 q 为 C∞，两行的所有迹均经典。更弱 Sobolev 解释由同一精确 DtN 和乘法/切向导数给出，不通过共振的内部 DtN 逆定义。R017 已审的横向导数迹正是 (3) 的 c=e 行；此处没有将它计作新发现。

**2．主符号有椭圆性，但没有环域源分离**

以下是固定 k、切向余变量 |ξ|→∞ 的经典主符号，不是高频物理光学替代。取 ∂s 的符号 iξ。外域在法向坐标 n>0 一侧，衰减局部模型 e^{isξ−n|ξ|} 给

\[
\sigma_1(\Lambda_\Gamma)=-|\xi|,\qquad
\sigma_1(B_{\Gamma,c})=-a_c|\xi|-ib_c\xi.
\tag{5}
\]

由于 a_c²+b_c²=1，每一标量行本身椭圆；联合列的符号平方范数为 2|ξ|²。出射辐射和原 p 的 ik 项保留在完整算子中，不能用这个主符号替换。主符号不含内障碍、环域的完整核或其全部法向像。

将两行分别与 ν、τ 的分量收缩，得到精确交换子形式

\[
 (\Lambda_\Gamma+C_\nu+\kappa+ik,d\cdot\nu)q=0,
 \qquad
 \partial_sq=C_\tau q+ik(d\cdot\tau)q,
\tag{6}
\]
\[
 C_\nu=\sum_{c=d,e}a_c[\Lambda_\Gamma,M_{a_c}],\qquad
 C_\tau=\sum_{c=d,e}b_c[\Lambda_\Gamma,M_{a_c}].
\]

交换子是零阶；在本符号约定下其零阶主部为 i sign(ξ)∂sa_c。由 ∂sa_c=κb_c，Cν 的零阶主部抵消，Cτ 的主部为 iκ sign(ξ)。**完整 Cτ 不是局部乘法 κ，也不是一个有号函数。** 相应范数估计只能给例如 ∥∂sq−ik(d·τ)q∥₂≤CΓ,k∥q∥₂；不能给 q 的绕数、非零性或对环域像的正距离。将 q 除掉再作相位积分既会漏零点，也会漏非局部项。

这里可准确使用单完整 Jordan 拓扑。令 ωc=a_c+ib_c。沿逆时针 Γ，ν 的转数为 +1，故 wind(ωc)=−1。将 BΓ,c 右乘一个正一阶椭圆同构的逆，两个余球分量的零阶符号为

\[
 \sigma_+=-\omega_c,\qquad \sigma_-=-\overline{\omega_c}.
\]

圆上的指标公式（来源 M，见下）于是给出

\[
 \operatorname{ind}B_{\Gamma,c}
 =\operatorname{wind}\sigma_--\operatorname{wind}\sigma_+=2.
\tag{7}
\]

符号可用正、负 Fourier 半空间的移位各贡献 +1 核维数核对；不需要圆是实际障碍。任意曲率变号不改变这个数。ik 项不改变指标。**这是每一个标量边界算子的指标，不是环域本征重数。** 联合列 H¹→L²² 也不能当作一个指数为零的方阵，凭“有两行”减掉两维。椭圆性控制高切向频率；未知交会恰好发生在主符号不决定的有限维光滑部分。

**3．完整 Calderon 检查：联合系统恰好识别原源直线**

这段给出本次筛查所需的确切信息量，不推荐把其单独送成终端 probe。使用原二维基本解

\[
 \Phi_k=\frac i4H_0^{(1)},\qquad (\Delta+k^2)\Phi_k=-\delta,
 \qquad W=\mathcal S_\Gamma\rho.
\]

对光滑复密度 ρ，记 W⁻、W⁺ 为材料内、外的值。完整单层跳跃为

\[
 W^-=W^+\text{ on }\Gamma,\qquad
 \partial_\nu W^--\partial_\nu W^+=\rho.
\tag{8}
\]

对 A_cW 的值和法向迹作同样差分，切向公共迹抵消；利用 Helmholtz 与壁的第二基本形式，得到

\[
 (A_cW)^--(A_cW)^+=a_c\rho,
 \quad
 \partial_\nu(A_cW)^--\partial_\nu(A_cW)^+
 =b_c\partial_s\rho-\kappa a_c\rho-ik(c\cdot d)\rho.
\tag{9}
\]

若 BΓ,cρ=0，取具有 (9) 右侧完整 Cauchy 对的出射场 z_c：其 Dirichlet 值确定唯一出射解，(4) 正好支付法向迹。将材料内 A_cW⁻ 与材料外 A_cW⁺+z_c 拼接，值与法向导数全匹配，故为整个平面的齐次 Helmholtz 解，且在无穷远出射。整个出射解为零，因而 A_cW⁻=0。反向若 A_cW⁻=0，−A_cW⁺ 本身就是需要的出射场，给 BΓ,cρ=0。因此

\[
 B_{\Gamma,c}\rho=0
 \quad\Longleftrightarrow\quad A_c\mathcal S_\Gamma\rho=0\text{ in }D.
\tag{10}
\]

同时用 d,e 两行，便有 ∇W⁻=ikdW⁻；D 连通使 W⁻=Cp，只有一个复常数。W⁺ 的边界值为 Cp，所以由精确外域 Dirichlet 唯一性，W⁺=−Cs_D。再用 (8)：

\[
 \rho=C\bigl(\partial_\nu p+\partial_\nu s_D\bigr)=Cq_D,
 \qquad
 \boxed{\ker(B_{\Gamma,d},B_{\Gamma,e})=\mathbb Cq_D.}
\tag{11}
\]

本诊断未逆用单层边界算子 V；V 可以处于内部 Dirichlet 共振。若 C=0，内场为零、外场有零 Dirichlet 迹也为零，跳跃给 ρ=0，没有遗漏额外共振密度。Sobolev 核中的密度可由 (5) 椭圆正则性回到该光滑论证。

原系数一只是将 (11) 中 C 固定为 1；不是新增测量。可保留的模核估计为

\[
 \inf_C\|\rho-Cq_D\|_{H^1}
 \le C_{\Gamma,k}\bigl(\|B_{\Gamma,d}\rho\|_2+
                         \|B_{\Gamma,e}\rho\|_2\bigr).
\tag{12}
\]

它是固定完整算子的椭圆模核控制，右端在实际源上恰为零。不能把左端擅自改成 ∥ρ∥，也不能从中推出 qD 不在别的有限维像中。

单完整边界的使用不是口号：(i) 所有源都在这张 Γ 上，(8)–(10) 对整壁拼接整个平面；(ii) 被填的 D 连通，使两个一阶约束只留下一个常数；(iii) (7) 用单个 Jordan 法向的完整转数。局部壁片或含未列远材料的局部照射不满足这个全源拼接。**这些确切使用仍只支付 (7)、(11)，没有支付第二条完整零壁的排除。**

**4．辐射、Robin 与 Morawetz：严格量在哪里被支付**

本节全部远场用当前极限规范 F=lim√r e^{-ikr}s_D。两导出场的远场为

\[
 F_d=ik(\theta\cdot d-1)F,\qquad F_e=ik(\theta\cdot e)F.
\tag{13}
\]

精确出射 Green 通量是

\[
 \mathcal H_{ij}:=\frac1{2i}\int_\Gamma
       (\overline f_i g_j-\overline g_i f_j)\,ds
       =k\int_{S^1}\overline F_iF_j\,d\theta.
\tag{14}
\]

非空实际障碍的 F 不恒零。这两个角乘子没有非零常系数组合可在开角弧恒零，所以这个 2×2 辐射 Gram 严格正定。这比 R001 已审的导数—旋转严格 Gram 更直接；它不是一个新的一般源排除定理，也没有使用旋转/入射角导数作为新数据。

由 (3)，还有点态合并式

\[
 \overline f_dg_d+\overline f_eg_e
       =-\kappa|q|^2-ik(d\cdot\nu)|q|^2.
\tag{15}
\]

虚部与 (13)–(14) 正好还原既有完整前向力式

\[
 \int_\Gamma(d\cdot\nu)|q|^2,ds
       =-2k^2\int_{S^1}(1-\theta\cdot d)|F|^2,d\theta<0.
\tag{16}
\]

实部保留 −∫κ|q|²。完整 Jordan 的 ∫κds=2π 不能替换这个带实际 |q|² 的积分；κ 允许变号，精确 Re Λ 也不能在任意几何、任意 k 下替成主符号 −|D_s| 后宣布全局符号。旧规范 Fold 与本规范相差 ck=e^{iπ/4}/√(8πk)，所以旧辐射系数 1/(8π) 恰换成 (14) 的 k。

若采用上一报告的无 Dirichlet 极点 Robin 表示，取 γ>0，并保持本 ν：

\[
 r_c^+=g_c+i\gamma f_c,\quad r_c^-=g_c-i\gamma f_c,
 \quad \mathcal R_{\rm ext}=(\Lambda_\Gamma-i\gamma)
                                 (\Lambda_\Gamma+i\gamma)^{-1}.
\]

于是 (4) 等价于 Rext r_c⁺=r_c⁻，并且

\[
 \|r_c^+\|_2^2-\|r_c^-\|_2^2
       =4\gamma k\|F_c\|_2^2>0.
\tag{17}
\]

号与前一报告 η<0（η=−γ）的约定一致。严格损失是真实的；环域上却有**内、外两张完整边界**。保留内壁 (3) 的非零输入后，环域关系支付这项外辐射损失，并非无输入的闭合收缩回路。一般固定 k 的 Im Λ 是正的辐射形式；对应远场算子平滑且紧，严格正不等于在整个无限维边界空间上有统一 L² 下界。

Morawetz primary 的关键差别也可准确定位。来源 S 的星形强制性使用 x·ν 的正下界，以及乘子 x·∇−ikr+1/2（二维）。对原平面波，它的负载为

\[
 [ik(x\cdot d-r)+1/2]p,
\tag{18}
\]

并不为零。用常向量的消去算子替代它，会失去 x·ν>0 的完整壁符号；常向量 d 的 d·ν 不能在一个完整闭壁处处为正。改用变量系数使之径向也不是免费步骤：对 T=x·(∇−ikd)，虽然 Tp=0，但

\[
 (\Delta+k^2)TU=-2ikA_dU.
\tag{19}
\]

故出现一个明确的实际体强迫。已读方法没有控制这个完整负载使其形成环域分离。指数权重下导出场的外圆增长已经由 R017 精确检查，本件不重启那条已失败的删外圆路线。

**5．与完整环域法向像相接后，为什么没有矛盾**

设原严格嵌套 D⊂⊂Ω，A=Ω\overline D，外壁 Σ=∂Ω、内壁 Γ=∂D；材料法向各自朝外，故 nA=νΩ 于 Σ、nA=−νD 于 Γ。保留

\[
 K_A=\{w\in H^1_0(A;\mathbb R): (\Delta+k^2)w=0\},\quad
 T_\Sigma w=\partial_{\nu_\Omega}w|_\Sigma.
\]

这里 K_A 是**全部**实核；复化后仍保留任意重数。历史全源接口是同数据当且仅当 qΩ∈TΣ(K_A⊗C)。由 (11)，本筛查给出的新写法仅为

\[
 T_\Sigma(K_A\otimes\mathbb C)
       \cap\ker(B_{\Sigma,d},B_{\Sigma,e})\ne\{0\}.
\tag{20}
\]

非零交会给 qΣ=CqΩ，C≠0。将 w/C 与原 UΩ 在 Σ 外拼接，完整 Cauchy 迹相符；它是内材料 D 的原单位平面波解，因此确实回到原同数据条件。这说明 (20) 是精确等价接口，**没有获得一个新排除条件**。对固定 A，把 B 限制到 TΣK_A 后定义最小奇异值，只是把需要证明的零交会改写成正下界；(5)、(7)、(12) 没有支付该下界。

在假想匹配时 w=UD|A。导出场 A_cw 在环域中仍齐次，但两壁的值为 a_cq，通常非零；它们不是 K_A 的成员。两壁的完整 Hermitian Green 式直接给

\[
 \mathcal H_\Sigma=\mathcal H_\Gamma,
\tag{21}
\]

其中各矩阵用 (3)、(14) 和各自**材料**法向定义。两边均可等于同一个严格正定辐射 Gram。严格单壁性没有去掉实际匹配的对角核，这正是 R001 基线的停止处。

等价的全源反馈写成

\[
 \mathcal S_\Sigma q_\Sigma-\mathcal S_\Gamma q_D
       =w\,1_A.
\tag{22}
\]

材料内的共同 p 与全部两壁源都在其中。施加 A_c 不会删除内壁源或产生一族固定零边界本征函数。原 q 的两个实相位独立只要求 m=dimR K_A≥2；本系统不给 m=2，不允许只保留实际两相位后删除其它模式。q 的零点、全核共振与任意曲率均未被排除。

**6．本次 primary 来源、版本与实际可迁移内容**

下表是本筛查的 external_refs 账本；没有将其作为已登记本项目事实。检索时核对 arXiv 版本及标题＋erratum/corrigendum；未找到对应修正公告，不声称穷尽全部出版记录。新 PDF 和一次提取的文本保存在 literature/papers/，此前 Robin 引用不改动。

| 键与实际读取版本 | 已读准确范围、证明机制 | 对本题的用途及停止处 |
|---|---|---|
| **C1：Z. Shen，Commutator Estimates for the Dirichlet-to-Neumann Map in Lipschitz Domains，[1308.6226v1](https://arxiv.org/abs/1308.6226v1)**；页面仅 v1 | §§1 的 Thms 1.1–1.2、Remark 1.3、恒等式 (1.12)；§4 的 Thm 1.1 证明。Dahlberg 双线性估计与系数分解给 L² 交换子上界。 | 有界 Lipschitz 域、实对称 Hölder 椭圆主部、无 Helmholtz 零阶项的原定理。支持“交换子降阶/有界”的方法；不是本外域实频的有号定理，尤其没有从上界推出源分离。 |
| **C2：A. F. M. ter Elst、E. M. Ouhabaz，Commutator estimates and Poisson bounds for Dirichlet-to-Neumann operators，[2404.18272v2](https://arxiv.org/abs/2404.18272v2)**，2025-01-07 final version | §1 的定义、Thm 1.1 全假设；§9 Lemma 9.1、9.6 及证明和 Thm 1.1 Step 1 开头。核因子 g(w)−g(z) 降一个奇性阶，继而用 Calderon–Zygmund 估计；未通读全部证明。 | 允许复系数及零阶项，但明确要求 0∉σ(AD)。不能借它逆掉恰有本征核的环域。即使在光滑外域直接重建有界性，所得仍是范数控制而非 (20) 的零交会。 |
| **D：Girouard–Karpukhin–Levitin–Polterovich，The Dirichlet-to-Neumann map, the boundary Laplacian, and Hörmander’s rediscovered manuscript，[2102.06594v3](https://arxiv.org/abs/2102.06594v3)**，2021-08-19；2022 正式版 DOI 10.4171/JST/399 | §2.1 的主/次主符号；§4.1 的 Helmholtz DtN 定义；Thms 4.1–4.3、Cor. 4.4 及短证明；§4.4 Thm 4.7 与证明概要。Pohozhaev 恒等式保留体能量和频率项。 | 文中 Δ 是正 Laplacian，因此本题对应 μ=k²>0，不能取其 μ≤0 的正型结论。正 μ 的估计含与 Dirichlet 谱的距离；共振只在相容子空间解释，不是完整核消失。局部符号可用于 (5)，外域法向号另由本件局部模型核对。 |
| **S：Spence–Chandler-Wilde–Graham–Smyshlyaev，A new frequency-uniform coercive boundary integral equation for acoustic scattering，2011**；[作者存档稿](https://purehost.bath.ac.uk/ws/files/229518/scom.pdf)，[正式出版记录](https://doi.org/10.1002/cpa.20378) | 实读作者稿 Thm 1.1、(1.18)、Lemmas 2.1–2.2 的推导，§4.2 Assumption 4.3、Thm 4.4、Lemma 4.5 及至 (4.14) 的完整主推导。两侧单层跳跃加 Morawetz 正体项给强制性。 | 正下界来自完整星形 x·ν；Lemma 4.5 的较弱非负部分可对一般 Lipschitz 壁保留，但不提供那个正下界。平面波负载 (18) 必留。正式 PDF 的作者镜像 TLS/抓取失败，故不谎称读了正式版全文；引用式号为本地作者稿。 |
| **M：R. Melrose，Lectures on Pseudodifferential Operators，[MIT 原稿 0.7E，2006-11-29](https://math.mit.edu/~rbm/18.157-F05.pdf)** | Lecture 13 的 Cor. 5、Proposition 28、(L13.2)–(L13.8)，及 Addenda 13+.1 的证明。正负 Toeplitz 分解按相反方向计两个余球分量。 | 给 (7) 的准确指标工具；没有任何单入射障碍唯一性结论。指标保留而非排除有限维核；更没有识别 TΣK_A 与实际源直线的相对位置。 |

另核对已存在的 Spence–Kamotski–Smyshlyaev 2015 coercivity 本地作者稿开头/范围：其强制性是光滑凸域且足够高频，不能用于任意原几何和固定任意 k。未将其长证明重新阅读或把摘要升级成新的源定理。

交换子、因子化与指标在这里各有明确正面作用：使完整系统有合法域、显露模核结构、解释 Jordan 转数；失败点是**没有对环域法向像上实际低阶/非局部部分的额外限制**。Rext 的严格辐射损失也真实，但被内源反馈完整支付。不能把这些有用工具概括成“没有内容”，也不能把其存在性或正则性当作分离结论。

**7．与高可信历史基线的逐项碰撞**

| 基线 | 本件具体保留的结论与限制 |
|---|---|
| **R017 derivative / translation-rank NO-GO** | 原 CHALLENGE §3 的第一错误是平移实际场在旧两壁非零且带移动源片；§7 已给横向导数的全部 κ、q_s 迹及指数外圆增长。本件只增加 exact DtN 联合解释；(3)、(21)、(22) 保留这些缺陷，绝不把 A_cw 塞进 K_A。 |
| **R001 S8 STRICT Gram** | 完整导数—旋转辐射 Gram 已严格；同数据联合形式仍有完整对角核。原证明及两份实际审查都已定向读取。本件 (14)、(21) 再现同一停止处，没有用更弱的两平移乘子 Gram 领取新突破。 |
| **R012 单色全核测试与双色补偿** | 单色有限点极测试成功，不因最终双色路线未闭合而抹去。完整两色合并须留其它颜色的法向、核投影、源/体项，不能以两行都“消去入射”推成同时消掉全核反馈。当前两壁关系 (22) 是对应的完整反馈，不允许把任意辅助测试的辐射正性变成双壁排除。 |
| **R014 固定线性余核** | 精确 v、L*v=0 和实际重放的非零原负载配对在其解平滑相位空间内有效。一般椭圆/指标计算不给这个具体配对。本件没有产生与 R014 同等级的实际源见证，更没有控制其一般几何非线性余项。 |
| **R016 条件二重核控制** | 任意开内弧到 Sym₂ 的满射须先有完整孤立实二重核。边界算子指标 2 不支付该前件，(11) 的一维复源类也不把完整 annular kernel 降至二重。 |
| **C093–C095 完整局部逆和 same-plane feedback** | 按原审查/勘误作为方法基线，未导入三维事实。局部两相双壁兼容性与完整远材料反馈不能由本地微分式排除。本件特意指出 (7)、(10)、(11) 的完整单 Jordan 使用；该使用仍未产生排除 (20) 的新全局符号，不以“连通”二字替代这个缺口。 |

**8．准确的首个未支付 source arrow 与停止决定**

第一未付箭头可命名为 **完整环域像上的原源直线分离**：在每个原允许 D⊂⊂Ω 的全部 K_A 上，证明

\[
 T_\Sigma(K_A\otimes\mathbb C)\cap\mathbb Cq_\Omega=\{0\}.
\tag{23}
\]

原一阶消去系统独立支付了“源直线是什么”，没有支付 (23)。若要求一个估计版本，需要在该完整有限维像上证明 BΣ 的正下界；该下界不能从指标、模核估计或定义最小奇异值本身领取。若走等号法，需要先由匹配迫使一个**实际单壁**辐射损失为零；完整 Green 式只给两壁相等。若走 Morawetz，必须提供 (18)/(19) 的原负载控制，并保留允许变号的壁权与全部内源。

本次读到的 primary 没有提供上述任一箭头。仅证明 (11)、检查 Robin 可解性、计算指标 2、或重新提出“证明 (23)”都不构成一个新的终端 worker probe。因此 **本件提出 0 个 probe，不派工、不申请 gate、不作路线关闭决定**。有意义的再访须带来一个具体的源负载配对、完整非局部余项估计或等号强制机制，能够在保留全部 annular modes 后真正作用于 (23)；不是换一种记法或另加局部相容性。

**9．读取与产物账本**

- 读指定任务、固定问题、当前 GUIDANCE、两个启动入口；OPERATOR 采用当前语言/授权，旧阶段文本不支配本件。当前 ROUTES 与 1727 checkpoint 只读头部/总架构；不对其后兄弟 gate 状态作裁决。GM 仅做一次发现性只读搜索，没有取其未验证记录作数学前提。
- 按 [R017 接口索引](history_r017_interfaces.md) 与 [平面历史覆盖](planar_positive_history_coverage.md) 定位固定项目镜像。只对树 `a3331d9111f12cbdccee1ec8171929016b26866d` 的指定平面原件作 `git show`；没有访问其它项目或重审历史语料库。
- 实读 `research/CB2D_UNIQUENESS/rounds/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md` 全 96 行；同轮 `results/reviews/pde_review/SECOND_REPORT.md` 1–96、`physics_review/SECOND_REPORT.md` 1–97，覆盖 S8 的原证明与两份实际审查。接受其准确高可信历史范围，不重跑验证。
- R017 实读项目快照 `results/frozen/R_003/R003/CHALLENGE.md` 1–90、195–232、267–287：完整假设、平移错误接口、导数壁迹、外圆与 NO-GO 条件。其它频率/数值段未逐页重读。原 R017 报告和原作者追加稿均未改。
- R012/R014/R016 通过本项目精确历史覆盖表及原审查绑定复用；另定向读 [双色全源审计](two_color_joint_source_pairing_audit.md) 的全核修正/光学代价段、[C093–C095 正面接口](c093_c095_positive_interfaces.md) 的完整反馈和连通性边界。没有伪称本次重读全部原证明。
- 两次 arXiv theorem search 的长边界/交换子查询返回多数邻近或不相关条目，未将其计为定理依据。随后公共检索使用 `Helmholtz Dirichlet Neumann commutator tangential derivative coercivity`、`plane wave annihilator boundary`、`elliptic pseudodifferential circle index winding` 及准确标题；实际依赖只取上表 primary 正文。没有查询或上传私有草稿内容。
- 新保存并读取的 PDF/text：`1308.6226v1`、`2404.18272v2`、`2102.06594v3`、`spence-et-al-2011-star-combined-author`、`melrose-2006-pseudodifferential-lectures`。来源范围和正式版访问缺口已逐项明列；最初长工具输出截断的部分不冒充已读证明。
- 本件只新增这份报告及上述公开 primary 文献副本。没有数学计算、actor 启停、worker assignment、fact/gate、共享事实/全局或工人记忆编辑、模型/账号/Goal 改动或对外发布。此前报告全部保留。
