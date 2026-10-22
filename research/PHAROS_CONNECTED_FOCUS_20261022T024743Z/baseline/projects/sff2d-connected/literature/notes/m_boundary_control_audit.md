# M 边界控制审计：同源正 Mixed 质量之后究竟缺什么

2026-10-21。已读固定 `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`、接口账本 L9–L10 与 §3。本件是来源/架构/文献审计，**没有原生 fact_id，没有证明新的数学命题**；未启动角色、操作工人、提交事实、修改共享存储、运行数学计算或构造物理反例。

**结论：R005 已把原盘覆盖的有限端点迹接到完整实际层源；缺口不是一般的“Fatou 极限能否取进源公式”。缺的是：保留混合域项、弧项和原 sheet 后，这两条源等式为何不能在同一实际分支的 Mixed collar 上成立。局部 Cauchy 跳跃不等于不可消去的跳跃；历史已算出其补偿项。Hardy/Smirnov 工具可检查可积性，尚未证明这项源不相容性。**

## 1. 固定对象及证据等级

以下 `G:` 统一表示本项目 `materials/rethlas-history-20261021/repository.git` 中提交 **54f7103bc5fbc3c21ac86265a8fd97f708f2b705** 的 `research/CB2D_UNIQUENESS/rounds/`；可用 `git --git-dir … show COMMIT:PATH` 复查。未使用其他项目或未经提供的历史。H2＝两份独立非作者历史重建；H1＝一份限定重建；A＝作者推导。都不等于本项目验收。

| 键 | 本次实际读取的精确来源与范围 |
|---|---|
| C | `G:R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md`、同目录 `DEPENDENCIES.md` 全文。v2 SHA256=`b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb`，本次重新核对。 |
| C-R | **实际** `G:R005/results/reviews/corner_scope/R1/FIRST_REPORT.md`、`R2/FIRST_REPORT.md` 全文；SHA256 分别为 `f9616ac5a541c753f654132c3fd707dbdebace50ae203e0984276a89a640ca1a`、`6812876bc941d51e80a9ccce358327019ade58021e496efd6e7c41e173ca1246`。均只接受 C 的条件结论，明确留下 M。 |
| SRC | `G:R002/results/lanes/I/INTERFACE_CHECK.md`、`GLOBAL_PRODUCT_SOURCE_GROWTH_002.md`，`G:R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md` 全文。 |
| LIFT/JUMP | `G:R002/results/math/M_GLOBAL_LOG_LIFT_004.md`、`M_DIAGONAL_CORNER_BARRIER_008.md`，`G:R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md`，`G:R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md` 全文。 |
| ARR/COLLAR | `G:R003/results/math/M_ANGULAR_ARRIVALS_001.md`、`M_GENERIC_SOURCE_ARRIVALS_003.md`、`M_MIXED_COLLAR_004.md` 全文；后者与 `reviews/collar_growth/frozen/` 同名冻结稿哈希相同：`9f561c4c99ed541d19839d99f5f064d5a3e16ed750d741556ce2ef57de62062a`。实际 `reviews/collar_growth/R3/FIRST_REPORT.md` 的完整 collar 重建段另读，支持 H1；没有把相邻增长/耗散结论整体升级。 |
| ZERO | `G:R001/results/math/B/BOUNDARY_JET_PROOF_001.md` 全文及该轮 `results/reviews/pde_review/FIRST_REPORT.md`、`physics_review/FIRST_REPORT.md` 的 S1 重建段：有限实际法向零点 H2，**不在 C-R 自己新增验收范围内**。 |
| HISTORY | 下文列出的 R005 A007、A001、M010、C010、C013–C015 全文；另读 `G:R002/results/reviews/source_scope/frozen/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md`。这些后续组合保持 A，不能借 C-R 的 H2 身份。 |

**冻结定理的完整范围：** 对任意原预选 $k>0,d$ 和系数一的平面波，若存在原允许的严格嵌套光滑 Jordan 同完整复远场对，则下述**同一**实际源、分支、正规化、规范对数和原盘覆盖角概率满足 $\mu(\mathrm{Mixed})>0$。仅证明义务 C；不证明反向义务 M，不闭合一般 N2、非嵌套 X2 或固定目标。

**证明机制（历史重建）：** 假设 corner-only，高真实 sheet 的 good corners 只能聚集于 $E=\{H=H^\#=0,\ H_zH_w=0\}\cap(\Gamma\times\Gamma^*)$：固定 $C^2$ 实扩展、统一真流体小矩形及同分支正规化 properness 排除其余聚点。整个 Helmholtz 方程加反射排除该临界集的曲线支，故 $E$ 有限。对 $A=R-2\log\rho,\ A_b=x+iy,\ \xi=e^{-A_b}$，原盘有界全纯均值给 $\int ty^2/(t^2+y^2)\,d\mu\to D=2g(z_0)>0$、同式乘 $\xi^m$ 对每个 $m\ge1$ 趋零；$g=\log|z-a_0|-h$，$h$ 是该壁值的有界外域调和延拓。取在有限 $\xi(E)$ 上零而常数项为一的多项式，与高-sheet局部化矛盾。这里的紧源环面与有界 $x$ 都使用 corner-only；不能将该估计搬到 Mixed。

## 2. 同一个源、分支、曲面、提升和测度

条件始终是原固定 $k>0,d=(\cos\alpha,\sin\alpha)$、$p=e^{ikd\cdot x}$，原允许的严格嵌套同数据对 $\overline{D_-}\subset D_+$。取 **内材料实际源** $q=\partial_{\nu_D}U_-$，$\nu_D$ 指材料到流体；$U=p+s=p-S_\Gamma q$，只有 $s$ 出射。令 $\Gamma=\partial D_-$、$G=\mathbb C\setminus\overline{D_-}$、$G^*=\{\bar z:z\in G\}$、$\Omega=G\times G^*$，独立特征坐标 $z=x+iy,w=x-iy$，$a_0\in D_-$；$p(z,w)=\exp[(ik/2)(e^{-i\alpha}z+e^{i\alpha}w)]$。不假设内壁解析。

写 $t_a=(z-a)(w-\bar a)$、$P=(z-a_0)(w-\bar a_0)$、$h_j=\sum_{l=1}^j1/l$。完整核为
$$
J(t)=\sum_{j\ge0}\frac{(-k^2t/4)^j}{(j!)^2},\qquad E_k(t)=\left[\frac i4-\frac{\log(k/2)+\gamma_E}{2\pi}\right]J(t)-\frac1{2\pi}\sum_{j\ge1}\frac{(-1)^{j+1}h_j(k^2t/4)^j}{(j!)^2},\quad \Phi_k(t)=E_k(t)-\frac{J(t)}{4\pi}\log t.
$$

对每个 $a\in\Gamma$，$l_a(z)=\log((z-a)/(z-a_0))$ 是 $G$ 上零绕数、在无穷远取零的单值对数；$l_a^*(w)$ 为共轭版本。完整源函数为
$$
H=-\int_\Gamma J(t_a)q(a)\,ds_a,\quad V=p-\int_\Gamma E_k(t_a)q\,ds+\frac1{4\pi}\int_\Gamma J(t_a)[l_a(z)+l_a^*(w)]q\,ds,\quad U=V-\frac{H\ell}{4\pi},\quad e^\ell=P.
$$

反射 $f^\#(z,w)=\overline{f(\bar w,\bar z)}$，故 $p^\#=p^{-1}$、$H^\#=-\int J\bar q\,ds$，反射正则核 $E_k^c=E_k-iJ/2$。$H,H^\#$ 整且满足 $H_{zw}=-(k^2/4)H$；$V,V^\#$ 只在 $\Omega$ 证明全纯。历史 $F_{old}=-\int e^{-ik\theta\cdot a}q\,ds$，当前 $F_{new}=e^{i\pi/4}F_{old}/\sqrt{8\pi k}$；固定 $k$ 的同数据条件不变。

**同一不可约分支：** $\mathcal D=VH^\#-V^\#H\not\equiv0$。实际外壁在内材料真外域，故有解析复化芽；外源配对 $\int_{\Gamma_+}q_+\bar H=-\|F_{old}\|_2^2/(2\pi)<0$ 选出 $H\ne0$ 的芽。$C$ 是携带此芽的同一全局不可约约化行列式分支，$H|_C\not\equiv0$；不能任取另一分支。

**同一 $S,R$：** $\mathfrak n:S\to C\subset\Omega$ 为连通正规化，只对 $\Omega$ 中的紧集有正规化原像紧性。$R=4\pi(V\circ\mathfrak n)/(H\circ\mathfrak n)$ 的极点可去，$e^R=P\circ\mathfrak n$，$V=HR/(4\pi),V^\#=H^\#R/(4\pi)$ 在 $S$ 成立；所选物理芽上 $R=\log|z-a_0|^2$。因此两相在规范提升 $(\mathfrak n,R)$ 上恒零；没有全局坐标有限度、源壁紧性或跨源壁延拓结论。

**同一原角测度：** 固定物理外壁基点 $s_0$，$0<\rho<\operatorname{dist}(a_0,\Gamma)$，取普适覆盖 $\pi:\Delta\to S,\pi(0)=s_0$。令 $Z=z\circ\mathfrak n\circ\pi,W=w\circ\mathfrak n\circ\pi,\mathcal R=R\circ\pi$。三个有界无零函数 $\rho/(Z-a_0),\rho/(W-\bar a_0),[1+\mathcal R-2\log\rho]^{-1}$ 给出有限角极限 $B(\xi)=(Z_b,W_b,R_b)$，$m$-几乎处处成立，$m=d\theta/(2\pi)$。**$\mu=B_*m$**，不是另一个 exhaustion measure 或局部 collar 测度。

$$
\mathrm{Mixed}_z=\{(b,c,r):b\in\Gamma,\ c\in G^*\},\quad \mathrm{Mixed}_w=\{(b,c,r):b\in G,\ c\in\Gamma^*\},\quad \mathrm{Mixed}=\mathrm{Mixed}_z\sqcup\mathrm{Mixed}_w.
$$

这些集合都限于实际到达三元组；其余满测度部分为 $\Gamma\times\Gamma^*$ 的 corners。反射交换两 Mixed 面；含 corners 的每个源面质量为 $(1+\mu(\mathrm{Corner}))/2$。端点的 $R_b$ 固定真实整数 $N=(\operatorname{Im}R_b-\operatorname{Arg}P(b,c))/(2\pi)$。任取局部 $L_0=\log P$，晚期连通径向尾有固定 $n=(R-L_0)/(2\pi i)\in\mathbb Z$，不能到端点重新选 sheet。

物理 Jordan 环绕数是 **$(+1,-1)$**，$\ell$ 增量零；径向复环是 **$(+1,+1)$**，增量 $4\pi i$，$U$ 跳 $-iH$。单个对数 deck 增 $2\pi i$ 时跳 $-iH/2$。物理闭环不能保证径向零芽返回。

## 3. 历史已经证明的正则性，以及没有证明的东西

| 已有结论 | 证据/准确限制 |
|---|---|
| $q\in C^\infty(\Gamma)$；每个固定实相位的法向迹只有有限个零，故 $q$ 的零点有限。 | ZERO H2。有限阶/平面首项证明，不是由光滑性推出；没有统一阶数或非零下界。 |
| 固定有限产品边界图、固定参考 sheet 上，$u_0=V-HL_0/(4\pi)$、$v_0$ 有联合单侧连续导数。 | LIFT/JUMP 原稿给每个固定有限阶；C-R 对承重的固定 $C^2$ 条款重建 H2。核是**两个单对数的和，没有其乘积**；最近点减密度和源参数分部积分给包括切向接近的连续迹。界依赖图和 sheet，不能对无界 $n,w$ 全局化。 |
| 有限 $Z_b,W_b,R_b$，至少一个坐标在源壁；两条完整源零等式在真实有限 sheet 上传到端点。 | ARR 与 C-R H2。角收敛指参数盘 Stolz 区；**不声称 $Z(r\xi)$ 非切向靠近 $\Gamma$**。上述更强的单侧连续迹已足够取复合极限。 |
| 源面边缘测度 $\nu_z(E)=\mu\{Z_b\in E\subset\Gamma\}\le\omega_G^{z_0}(E)$，另面同理；尤其有限/可数源点零质量。 | GENERIC 的非负有界调和 pullback 均值，C-R 重建 H2。因此实际 $q(Z_b)\ne0$ 几乎处处；并非替换 $\mu$。 |
| $H,H^\#$ 及一个固定检测器 $F=\partial_z^{m-1}\mathcal D$ 的 $F_z,F_w$ 在几乎所有到达处非零；$F|_S=0$。 | ARR/COLLAR，C-R 对检测器部分 H2。使用一个固定阶数与盘上的角唯一性，不是“任意光滑边界函数”的零集定理。 |
| 几乎每个 Mixed 点有同分支真外域 collar $w=\varphi(z)$，$\varphi\in\mathcal O(Z_e)\cap C^\infty(Z_e\cup I)$，$\varphi'\ne0,\varphi(Z_e\cup I)\Subset G^*$，同固定 $n$，两相恒零。 | COLLAR 与实际 R3 的完整重建 H1；$I\subset\Gamma,Z_e\subset G$。其边缘**不属于 $\Omega$ 内点**；未延拓到材料侧。C 的角点图只按固定 $C^2$ 版本使用。 |

所以主设想中的“有限 Mixed 端点 → 完整实际层源单侧迹”并非新缺口。光滑性、Fatou、有限零点单独不够；**历史额外的全核单侧估计、固定检测器和同分支识别**才证明上述结论。它们没有证明全角测度上的无界核一致可积性、跨壁全纯复合或源跳跃的非消去性。

## 4. 精确跳跃与第一未证箭头

取正向单位弧长 $\gamma:[0,T]\to\Gamma$，$\tau=\gamma'$，参数 cut 不在所用小弧；$b=\gamma(t)$。定义 $A_t[q](z,w)=\int_t^T J((z-\gamma(s))(w-\bar\gamma(s)))q(s)ds$。$U^{ie}$ 是 $D_-\times G^*$ 上**按源参数 cut 指定的混合积分分支**，不是物理场，也不是 $U^{ee}$ 的无跳延拓。与真实 sheet 匹配后，JUMP 给
$$
0=U^{ee}_{act}(b,c)=U^{ie}_{match}(b,c)-\tfrac i2A_t[q](b,c),\qquad 0=U^{\#;ee}_{act}=U^{\#;ie}_{match}-\tfrac i2A_t[\bar q].
$$

同一匹配分支上的导数跳跃为
$$
U_z^{ee}-U_z^{ie}=\frac{iq(t)}{2\tau(t)}-\frac i2(A_t[q])_z,\qquad U_w^{ee}-U_w^{ie}=-\frac i2(A_t[q])_w,
$$
以及 $\bar q$ 版本。完整核的局部 Cauchy 项确实非零，但伴随非局部弧导数。只有 $ii$ 分支在 $D_-\times D_-^*$ 因原 $S_\Gamma q=p$ 恒零；在 Mixed 点 $c\in G^*$，**不能设 $U^{ie}_{match}=0$**。$b$ 是 $\Omega$ 的源边界端点，却是闭曲线 $\Gamma$ 的普通点；不能把它当产品内点，也不必误当开弧积分的几何端点。

**所需零质量定理的准确内容：** 同一 $q,p,C,S,R,\pi$ 上，上述完整两相边界系统应迫使 $m\{\xi:B(\xi)\in\mathrm{Mixed}_z,\ q(Z_b)\ne0\}=0$，另一面反射同理。已有源边缘支配与有限法向零点才把它转成 $\mu(\mathrm{Mixed})=0$，与 C 的 H2 正质量矛盾。尚无这一步的证明。

一个更强、可明确送审的**足够命题**是“同源无 regular mixed collar”：在实际外壁芽选定的 $C$ 上，不存在上一节那种 $I,Z_e,\varphi,n$，使完整两相零关系沿整个外侧 collar 成立且 $q$ 在 $I$ 上处处非零。也可尝试从该关系推出 $q|_I=0$。正质量经可数图/紧子弧/固定 sheet 局部化会落入这样的 collar。这里必须保留实际单位平面波、原内域源恒等式和外壁芽；仅一般 Helmholtz 场的局部 collar 命题不够。**这仍是承重不相容性，不是已降为常规边界唯一性的引理。**

Privalov 能使用的另一种足够接口，是找到一个在原盘上全纯、已知不恒零的**新检测量**，由完整源关系证明其在正质量 Mixed 集上角极限为零。现有 $U|_S,U^\#|_S,F|_S$ 本来恒零，不能担任它；$q$ 只是物理壁上的光滑迹，也不是一个已给定的此类全纯检测量。

## 5. 这条思路已经怎样尝试、卡在哪里

以下路径均在 `G:R005/results/`，均为 A 级，未继承 C-R 的审查。

| 历史尝试 | 已执行的推导与留下的具体障碍 |
|---|---|
| `lanes/C/FULL_JUMP_CYCLE_PERIOD_010.md` | 即使额外给一个紧、degree-one Mixed 环，使所有积分合法，完整代入跳跃后仍只得到 $\oint2p^{-1}U_z\,dz=-\oint2p^{-1}U_w\,dw=-iF_{old}(d)$，其实部为 $\|F_{old}\|_2^2/(8\pi)>0$。移动弧端点的 $-q$、弧的整壁增量与混合分支 monodromy 一起补偿了表面上的局部跳跃。 |
| 同 C010 的 Hardy 缺口 | $U^{ie}(z,w)$ 对材料侧 $z$ 全纯，**不意味着 $U^{ie}(z,\varphi(z))$ 在材料侧全纯**：$\varphi$ 仅在外侧 collar 定义。内部 Cauchy 定理没有可用域；一侧光滑迹不能代替该域。 |
| `lanes/A/ACTUAL_SOURCE_COLLAR_HARDY_007.md` | 若一个参数盘 $j:\Delta\to S$ 的**整个盘**上 $|z|\le B$，则原两相全源估计给 $w\in H^2(\Delta)$。其角测度是 $\mu_j$，一般不是原 $\mu$ 的限制；端点一个坐标有界不满足全盘假设。 |
| `math/M_LOCAL_HARDY_GLOBAL_TRANSFER_010.md`，`lanes/C/FINITE_DISK_COMPARISON_AND_ROUTE_DECISION_015.md` | 保持原盘作合法调和比较，得到 $\mu\{|w_b|>T\}\le C(1+B)^2/T^2+C'/\log B$。人工边界逃逸项不能丢；优化 cutoff 或用统一 Poisson/Harnack 常数换基点仍不足以给半次坐标矩。 |
| `lanes/C/HARDY_REFLECTION_TRANSFER_013.md`、`EXPLICIT_HARDY_MEASURE_TRANSFER_TEST_014.md` | C013 §3 对其原源 action weight（该稿 $W$，不是本文坐标 $W$）给局部 $\log W\in L^4(\mu_j)$；向原测度传递需 $d\mu=\kappa_jd\mu_j$ 及可求和的 $\|\kappa_j1_{E_j}\|_{4/3}\|\log W\|_4$。C014 的历史抽象 strip 测试显示局部 $H^2$ 与对数矩本身不保证此比较；它缺完整源与物理 oval，**不是物理反例或全源 no-go**。本次未重算。 |
| `lanes/A/MIXED_BOUNDARY_SYMBOL_001.md`；C013 | 局部符号行列式 $qU_w^\#-\bar qU_w$ 无已知符号；解析 collar 也未被排除。曲壁反射仍带交叉切口及 $ik^2\int p^{-1}(J_\varphi-1)V\,dA$ 强迫项，不能用普通奇反射删掉；此处 $V$ 为 C013 的反射场，不是 §2 的源正则部。 |

R002 的“intrinsic Hardy source class”另指全 Fourier–Bessel 入射半支模正则整波的类；已知两支关系的系数平衡，未产生未抵消入射类。它不是此处盘上 $H^p/N^+$ 的可积性定理。C013 另有原全局角测度下 $\log(1+|R_b|),\log(1+|N|)\in L^p$（每个有限 $p$）；这不是正次坐标矩或 $|N|$ 的一阶矩。

## 6. 只针对上述缺口核对的文献

检索在精确源/跳跃/历史失败读完后进行：arXiv theorem search 查盘上角唯一性、Hardy 复合与调和测度零集；web 查精确论文、版本与勘误。泛泛紧算子/多变量命中未采用。以下两篇已下载至**项目** `literature/papers/`，各提取一次文本；未写到 helper home。

| 原始文本、版本与实际读段 | 可用定理、机制及此处失败的假设 |
|---|---|
| James Young, [On the Cauchy Integral and Jump Decomposition](https://arxiv.org/abs/2301.12287v1)，2023-01-28 **v1，作者讲解稿**；本次版本页仅列 v1。本地 [PDF](../papers/2301.12287v1.pdf)、同名 `.txt`；读 §1.4 Basic Lemma、Thm 1.4.3 完整论证与 Appendix A Thm A.0.1。 | 1.4.3：光滑定向曲线、Hölder 密度、非曲线端点，$C^\pm f=PV(Cf)\pm f/2$。可用来核对真实局部 Cauchy 跳跃，不能删掉 Helmholtz 的弧/正则余项。A.0.1 的跨曲线全纯延拓另需密度在曲线邻域解析，原 $C^\infty q$ 不满足。Basic Lemma 对切向几何最后一步转引 Muskhelishvili；不把这句话当已独立核对的证明，历史 M008/C-R 的最近点估计支持本题更强光滑情形。 |
| Choa–Kim–Shapiro, [Compact composition operators on the Smirnov class](https://www.joelshapiro.org/Pubvit/Downloads/Smirnov/Smirnov.pdf)，[作者页](https://www.joelshapiro.org/Pubvit/pubs.html)列正式发表 PAMS **128 (2000), 2297–2308**, DOI `10.1090/S0002-9939-99-05239-9`；实际下载的是封面 **1998-09-03 作者稿**：[PDF](../papers/choa-kim-shapiro-1998-smirnov-author.pdf)、同名 `.txt`。读 §1、§§2.3–2.7、Lemma 3.2、§4 全部承重论证。AMS 正式 PDF 请求 403，未冒称读过终刊；定理号按此作者稿。定向检索未定位到勘误，非“保证不存在”。 | §2.6：任意全纯自映射 $\psi:\Delta\to\Delta$ 保持 $N$ 与 $N^+$；证明用调和 majorant 的复合及 $H^\infty$ 在 $N^+$ 中稠密。§2.3 中 $N^+$ 需要 $\{\log^+|f_r|\}$ 一致可积，有限 a.e. 极限不够。Lemma 3.2 精确保留分母奇异测度质量。Thm 1.1：$C_\psi(N)\subset N^+$ 当且仅当 $C_\psi$ 在某/所有 $H^p,0<p<\infty$ 紧；不能把一般复合连续性误读成自动消掉奇异缺陷。 |

Young PDF SHA256=`fc2034913d82859ca98d8dc4f9318a4f66d6a2cd7b948e782227380d2c5e254d`；CKS PDF SHA256=`1da7ecefe566d961374365ec1d6890df41a592ee9ae509ac9d54b74f4f051d22`。保留提取原文，不改写源文件纠正排版；公式按上表准确版本引用。

**适用性判断（本审计推断，不是新事实）：** Littlewood/$N^+$ 复合要求先有目标域上的函数类成员资格和合法全纯映射。局部 collar 可满足局部有界性，但这不给原盘上全源余项的统一 $H^p/N^+$ 控制，更不把 $\varphi$ 定义到材料侧。若把 $G\cup\{\infty\}$ 保形化到盘，原坐标符号在源面有正边界接触质量；CKS §4 使用的“紧 $H^p$ 复合必有 $|\psi^*|<1$ a.e.”条件在此不成立。因此其**对所有 $N$ 函数的平滑化定理**不能直接套用；这不排除特殊原源函数有额外估计。

**零测集与分支核对：** 原源边缘支配已经防止一个 $\omega_G^{z_0}$-零集在 z-source 面拉回成正 $\mu$；有限源零点、可移动 source cut 点均如此。光滑 Jordan 壁的弧长零集也属于这一标准调和测度零集范围。但仅对每个固定 $w$ 成立的“几乎处处”断言，不能沿 $w=\varphi(z)$ 无条件取对角；产品零集或另一个局部覆盖的零集也不是原 $\mu$ 的零集。主值 $\operatorname{Arg}P$ 的人为 cut 未证明逆像零测，必须用局部 $L_0$ 与真实 $n$ 匹配，不能删掉该集合。完整有限图上的单侧连续性避免了取迹例外集问题，却不提供全局无界核的 Fubini/UI。不能用 $\mu|_E/\mu(E)$ 继续声称原盘的全纯均值恒等式。

**Privalov 的准确位置：** 历史 ARR §3 已完整证明：盘上全纯函数若在正弧长集合有**角极限**零，则恒零，不需 $H^p$ 增长假设；只有径向零值不够。它已用于 $H,H^\#,F_z,F_w$ 的例外集，未给新的 source detector。把它再用于恒零的两相不会产生矛盾。

## 7. 可交给 main 判断的一项 probe 与降难评级

唯一建议的有限接口 probe：若 main 仍投入全局积分路线，让 worker **仅对原 $S,\pi,\mu$** 检验全源两相约束能否给 $\int_{\mathrm{Mixed}_z}\sqrt{1+|w_b|}\,d\mu<\infty$ 及反射版本，或给 C013 的可求和 $L^{4/3}$ 测度比较；必须使用原物理外壁芽及全盘联合源约束，明确控制人工边界的联合逃逸。不得重做“局部 $H^2$ ⇒ 原全局矩”的已失败推论。成功只解决一个积分接口，仍须另证 C010 的全源相关性；本次没有执行此 probe，也不授权计算或反例项目。

按 `assessing-genuine-mathematical-progress` 的降难/历史对照标准：**相对 R005，same-source zero-mass 核心困难没有获得新的数学降低；本次是有限但实在的架构澄清，不是新的定理进展。** 已定位并排除把“普通边界取迹”当新缺口、把未抵消的混合项当局部 $q$ 跳跃、以及换测度的三种捷径。留下的义务是：同一实际 collar 的完整非局部两相源系统不相容；若选择积分证明，还需原测度上的联合逃逸/UI 控制。没有据此宣称 M、N2 或固定目标不可能。
