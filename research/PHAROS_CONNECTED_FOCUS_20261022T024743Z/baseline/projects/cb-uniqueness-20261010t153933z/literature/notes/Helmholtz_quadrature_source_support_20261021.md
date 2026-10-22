**Helmholtz quadrature 的源支撑机制与完整实际壁源**

2026-10-21 · 原生 sub59 · ADVICE_ONLY · UNIQUENESS_ONLY。固定 PROBLEM/GUIDANCE、原几何、单位平面波及全部核。以下是文献接口判断，不是新 fact。

**结论：本文没有完成所要求的转移。** 固定域的改写保持 Helmholtz 测试类；额外的序约束来自小尺度 balayage，但没有接到原完整复壁源。不能据此宣称一般源定位不可实现，也没有值得另派 worker 的新承重命题。

令 $L=\Delta+k^2$，$\mathscr H_k(D)=\{w\in L^1(D):Lw=0\}$；原文在 $n\ge2$ 工作，本题取 $n=3$。本文三个映射须分别看：

| 原文映射 | 保持什么 | 可选或改变什么 |
|---|---|---|
| Thm.1.2：$u\mapsto\psi u,\ \mu\mapsto\mu_\psi=\chi_D-L(\psi u)$ | 同一 $D,k$、全部 $\mathscr H_k(D)$ 配对、势的整壁邻域及所有补集分支 | 截断 $\psi$、内部密度；不保原密度、符号、质量或范数 |
| §7：$\mu\mapsto\mu_\delta=\mu*h_\delta$，$h_\delta=\chi_{B_\delta}/c_\delta^{\rm MVT}$ | 当所有 $B_\delta(y)\subset D$（$y\in\operatorname{supp}\mu$）时精确保矩；离源至少 $\delta$ 的势不变 | 半径可选；支撑膨胀，非任意搬移，也非光滑化定理中的截断 |
| §§4–7：$\mu\mapsto\nu=\mathrm{Bal}_k(\mu)$，$D=\omega(\mu)$ 或 $\omega(\mu_\delta)$ | 规定区域外的势与有序比较 | 饱和域由障碍问题产生，未保给定原壳或两原材料 |

第一行的前件是已有 $\mu\in\mathcal E'(D)$ 及
\[
Lu=\chi_D-\mu,\qquad u=\nabla u=0\quad\text{于 }\mathbb R^n\setminus D.
\]
在避开 $\operatorname{supp}\mu$ 的完整边界邻域 $U$ 取 $\psi\in C_c^\infty(U)$、$\psi=1$ 于边界附近。展开原式 (2.8) 得
\[
\mu_\psi=(1-\psi)\chi_D-2\nabla\psi\cdot\nabla u-(\Delta\psi)u,
\qquad \mu_\psi-\mu=L((1-\psi)u).
\]
改变量的势紧支于 $D$ 内，故保留的不止远场，还包括内孔及整壁 collar 的势。新密度在被截去的内部区域等于 **1**：这是离壁的体密度，不是细支撑。式中没有独立范数预算。Thm.1.2 本身不需正性、小尺度或解析边界；从任意给定域取得此前件则另有负担。Cor.1.4 用解析整壁的 Cauchy–Kowalevski 定理造 $Lu=1,u=\partial_\nu u=0$，没有把一般 $C^\infty$ 原壁变成解析壁。

Prop.2.4 的证明也不提供源控制：Hahn–Banach 后，用零 Cauchy 数据、对数边界衰减与 Ahlfors–Bers 截断消去积分分部误差。其逼近源点取遍 $O\setminus D$，其中 $O\supset\overline D$，包含各内孔邻域；结论是 $L^1(D)$ 稠密，不是指定远处薄集上的受控密度。Prop.2.1 再用内部椭圆估计传递分布配对。[v2，§2，pp.6–10](https://arxiv.org/pdf/2204.13934v2#page=6)

这里的测试空间不能无条件认作原角数据的同义词：$\mathscr H_k(D)$ 允许补集有极点的解；内部紧支撑保证分布配对有意义，原壁分布却不能与任意 $L^1(D)$ 解直接配对。换一个包住所有壁的容器虽可容纳原源，却也换了测试空间及需要保持势的区域。因此只在共同可配对的测试上谈等价，不能借此补上原壳全部边界条件。

第二行由球均值恒等式精确实现，不靠极限近似；$c_\delta^{\rm MVT}=(2\pi)^{n/2}(\delta/k)^{n/2}J_{n/2}(k\delta)$。它把支撑扩大至原支撑的 $\delta$ 邻域，质量乘以 $|B_\delta|/c_\delta^{\rm MVT}$，并非普通保质量 mollifier。用于 §7 的球平均只保证有界密度，取 $0<\delta<R$ 保证归一因子为正。若对实际壁源操作，其邻域通常跨入材料和真实流体；外势相等不能代付这些区域的原方程和迹。

第三行有真正额外前件。§4 可处理**实有号** $\mu\in L^\infty(B_\gamma)$，要求
\[
0<k\le C_n\min\{\gamma^{-1},\mu_+(\mathbb R^n)^{-1/n}\},\qquad
R=\frac{j_{(n-2)/2,1}}{2k}.
\]
这里 $j_{\alpha,1}$ 为 $J_\alpha$ 的首个正零点。
能量 $\int_{B_R}(|\nabla v|^2-k^2v^2)$ 在 $H_0^1(B_R)$ 上的 coercivity 支撑障碍极值及比较。Prop.5.1 给 $\min(\mu,1)\le\nu\le1$，且在非接触集与饱和集之间取 $D$ 时，$\nu=\chi_D\,dx+\mathbf1_{D^c}\mu$；不是把有号源自动改成正源。Lemma5.3 识别给定 $D$，仍先要求源在其内部及 $Lu=\chi_D-\mu$ 的全局拼接，并要求 $u>0$ 于 $D$、域外为零。原复壳模没有提供这个正势。Thm.7.1 则确需非零有限正测度、$\operatorname{supp}\mu\subset B_\epsilon$，并要求
\[
k<C_n\mu(\mathbb R^n)^{-1/n},\qquad
\epsilon<C_n\mu(\mathbb R^n)^{1/n}.
\]
证明取 $\delta=2\epsilon$，以球形正子源的饱和和 §6 分步比较使 $\operatorname{supp}\mu_\delta\subset B_{4\epsilon}\subset D\subset B_R$；随后每个边界点与整个源支撑可由超平面分离，才作 moving planes 及自由边界正则化。正性、支撑包入和小球谱隙分别承重。实基本解是序比较工具；精确势差恒等式可换回出射基本解，正性却不能随之移给原复壁源。[v2，§§4–7、App.A](https://arxiv.org/pdf/2204.13934v2#page=15)

这些常数只依维数，各命题允许不同。$\epsilon$ 是给定源的包络半径，质量也是给定源的量，不能为满足阈值随意缩小。若缩放实际源而不补偿全部响应，就改了原场及单位入射系数。§7 的次解积分不等式确比 Helmholtz 等式多出序信息；但以绝对值或模平方把 $q,r$ 变正，会丢失原线性方程、相位与同一场的 conormal 关联，本文没有保留这些量的正化映射。

与本题逐项对接：N 的 $V=\chi_\Omega e$、$e\in E$ 满足
\[
LV=\sigma=q\delta_{\Gamma_-}-r\delta_{\Gamma_+},\qquad S_+r=p\ \text{于整个 }D_+.
\]
这里既没有常体源，也没有两壁零 conormal；$\sigma$ 更不属于 $\mathcal E'(\Omega)$。若截断在两完整壁附近等于 1，则
\[
L(\psi V)=\sigma+\chi_\Omega\bigl(2\nabla\psi\cdot\nabla e+(\Delta\psi)e\bigr).
\]
壁源完整保留；新增体交换子通常使 $\psi e\notin E$。删掉壁源须改动壁附近的场或零延拓，不能同时声称保持原实际源。即便用辅助表示精确保留某些区域的势，也未约束两独立层势各自再现同一个 $p$。X 同理必须逐一保留 $W_j=\mathbf1_{G_j}U_j$ 及全部隐藏流体；大容器外的势相等不替代这些条件。若把小球 coercivity 硬套到整壳，已经排掉非零 $E$，并非在保留共振核下获得源分离。

尤其，原两完整 material conormal 必须来自各自实际场，并满足原对的关联；分别优化两份测度不保留这些要求。固定几何和 $p$ 已由出射 Dirichlet 唯一性固定各实际场。若只是修改材料内的辅助延拓，某些场及迹确可保持，但那是另一个表示，必须另证其支撑或范数限制能拉回原 $q,r$。本文没有此拉回估计。对复源的实部、虚部分别作有号操作，也不会产生同时约束两壁及隐藏分支的正性。

因此，固定域改写是在可配对的 Helmholtz 测试商中换代表；空间密度平滑不推出 80586 所需的同几何 $h/t\in K_0$。C093—C095 的同 plane、有限远环面及联合度数确已闭合局部照射，最终完整 pair 非 CB；早期 K10 的 entire 辅助 CB 亦保留。本判断不否定这些机制。本文未给 C137 型独立测试和严格原源预算 $\varepsilon_{\rm src}A_*<1$，故本次没有新的原 CB 必要限制，不另立 source 等价探针。

---

**唯一新增文献及真实阅读范围（不计正文）**

- P.-Z. Kow、S. Larson、M. Salo、H. Shahgholian，*Quadrature Domains for the Helmholtz Equation with Applications to Non-scattering Phenomena*，Potential Analysis **60** (2024), 387–424，[DOI](https://doi.org/10.1007/s11118-022-10054-5)。数学编号均按 [arXiv:2204.13934v2](https://arxiv.org/abs/2204.13934v2)，2022-11-20；arXiv 当前记录仍为 v2。书目另核[Chalmers 保存的发表版](https://research.chalmers.se/publication/533976/file/533976_Fulltext.pdf)封面及 §1 前部，没有声称两版全文逐字比对。
- 新核读 v2 §2 全节 pp.6–10（尤其 Props.2.1、2.4 的完整证明及 Thm.1.2 截断证明）；§§4–7 全文 pp.15–34；Appendix A.1–A.3 pp.34–38，包括 Props.A.1、A.3、A.5、A.6 的证明。另核 §1 Definition1.1、Thms.1.2/1.6、Cor.1.4 及其证明。未展开 §3 的二维 cusp 构造、Cor.1.9 所引非散射机制，未追读自由边界外部引文。Prop.2.4 的闭包及源点量词另看本地 p.7 页图；网页截图端点失败不算已读。
- 公开原件缓存：`literature/papers/2204.13934v2.pdf`、同名 `.txt`、`2204.13934v2-p7.png`。没有数学计算。
- 本题对照：PROBLEM、当前 GUIDANCE；任务包 RESEARCH_REVIEW 定向读 §§3–4，SOURCE_MAP 只作来源定位；`PORTFOLIO_AFTER_EXPANSION.md`；旧 Schiffer/Pompeiu 笔记的已核接口；80586ba8c9e84cbe 完整 statement；`N_affine_remainder_architecture_20261021.md` 的 C137 预算段；`C093_C095_POSITIVE_REUSE.md` 的机制与适用范围段。C137/K10/C093—C095 沿用原有阅读卡及本次指令，没有冒称重审其原证明。
- 只新增本笔记和上述公开阅读缓存；未启动 actor、fact_submit、读取私有记忆、修改共享控制/事实图/GM或外部发布。不重复 sub55 的 C142 延拓调查及 sub57 的复源零点调查。
