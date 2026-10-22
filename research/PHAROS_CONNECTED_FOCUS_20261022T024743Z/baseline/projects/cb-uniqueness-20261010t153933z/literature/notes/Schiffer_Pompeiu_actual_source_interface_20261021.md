**Schiffer/Pompeiu 原机制与实际双壁源的接口**

2026-10-21 · sub59 · ADVICE_ONLY · UNIQUENESS_ONLY。原三维固定 $k,d,p=e^{ikd\cdot x}$、单位系数、FF4、全部壁源及共振不变。

**结论：所读两篇原文没有给一般 N/X 新的必要条件。** 可直接转移的 Fourier 除法只重现已有紧支撑相对场；产生过定条件的下一步依赖常体源，且有独立的内孔问题。这不是经典方法整体不可能的判断。

**原始来源与完整转换。** [B] Brown–Schreiber–Taylor，*Spectral synthesis and the Pompeiu problem*，AIF 23(3), 1973, 125–154，[发表 PDF](https://aif.centre-mersenne.org/item/10.5802/aif.474.pdf)。[W] Williams，*A partial solution of the Pompeiu problem*，Math. Ann. 223, 1976, 183–190，[发表记录](https://doi.org/10.1007/BF01360881)、[GDZ 原版扫描](https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0223/LOG_0030.pdf)。均为发表版，无 arXiv 版本号。

[B] Thms.3.4、4.1（pp.135–137）先把所有平移、旋转下的卷积消去空间作谱综合：非零空间含指数函数，旋转轨道经解析延拓给复二次曲面。原证明写二维；p.132 Remark 及 [W] p.185 明示 $n\ge2$ 推广。对非空有界开集 $A\subset\mathbb R^n$，其体积非零排除零频，得到
\[
\text{Pompeiu 失败}\iff
\exists\alpha\in\mathbb C\setminus\{0\}:\quad
\widehat{\chi_A}|_{Q_\alpha}=0,
\qquad Q_\alpha=\{z:z\cdot z=\alpha\}.
\]
量词是对**所有刚体运动**的积分，结论的频率是存在某个 α；没有预指定入射列。

[W] Thms.1–2（pp.185–188）继续：零集使 $\widehat{\chi_A}/(z\cdot z-\alpha)$ 为整函数；逐变量最大模估计保持 Paley–Wiener 增长，故它是某个紧支撑分布 $T$ 的变换，满足
\[
(\Delta+\alpha)T=-\chi_A.
\]
基本解与体积测度卷积及其一阶导数的局部可积性给 $T\in C^1(\mathbb R^n)$；紧支撑和唯一延拓使它在补集的**无界分支**为零。因此只有外边界 $\partial^*A$ 自动具有 $T=\nabla T=0$。这些步骤无边界光滑假设。若另取光滑域且补集连通，全部边界均为外边界，置 $u=1+\alpha T$，才得
\[
(\Delta+\alpha)u=0,\qquad u|_{\partial A}=1,
\qquad\partial_\nu u=0.
\]
这是常 Dirichlet／零 Neumann 的 Schiffer 谱问题；Neumann 能量使非零 $\alpha$ 为正实数。反向把 $T=(u-1)/\alpha$ 零延拓，零 Cauchy 数据消去界面分布，再 Fourier 变换即返回同一零集。无需假设正本征函数。若指定 $\alpha=k^2$，实球零集与其复化等价；不能把“存在某频率”换成原 $k$。

拓扑须分层：[W] p.185 的球状边界属于其猜想表述，并非 Thms.1–2 的前件；完整过定接口需要的是所有边界均接到被证为零的补集分支。一般带柄的原 CB 不能被换成球状域；原两障碍各自边界连通，也不意味着它们之间的壳只有一个边界分量。

本题 N 中，$\Omega=D_+\setminus\overline D_-$，$L_k=\Delta+k^2$，$E_\Omega$ 是完整复 Dirichlet $k^2$ 本征空间。以材料外法向记 $q=\partial_{\nu_-}e,r=\partial_{\nu_+}e$，
\[
V=\chi_\Omega e,\quad L_kV=\mu=q\delta_{\Gamma_-}-r\delta_{\Gamma_+},
\quad e\in E_\Omega,\quad S_+r=p\ \text{于整个 }D_+.
\]
$S_+$ 使用原出射基本解 $e^{ik|x-y|}/(4\pi|x-y|)$。X 则是实际 $W_j=\mathbf1_{G_j}U_j$、$V=W_1-W_2$ 和 $L_kV=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}$，其中 $q_j=\partial_{\nu_j}U_j$ 取各自真实流体侧，保留各隐藏流体的各自场。两者均有 $\widehat\mu=(k^2-z\cdot z)\widehat V$。全部 $z\in Q_{k^2}$ 是对同一源的合法测试，**不是额外物理入射**。两片分离零壁只给各自一个 Dirichlet 条件；q/r 虽由同一场关联，却没有被预先规定为零或常数，不能仅按“过定”名称归入上述谱问题。

| 机制 | 适用部分 | 缺前件／已有失败 |
|---|---|---|
| Fourier 零集与除法 | 实际复面源确实在原频率的整张复特征面消失 | 除法返回 $V$，没有给 $\widehat{\chi_\Omega}$ 或 $\widehat{\chi_{D_j}}$ 的零集；这是已有源恒等式 |
| 常体源到零 Cauchy 数据 | [W] 的体势为全局 $C^1$ | $V$ 的实际法向跳跃正是 q/r；不能删面源，也不能以常数或任意密度代换 |
| 常边界谱型 | $u=1,\partial_\nu u=0$ 可转常体源 | $e=0$ 并不控制 q/r。另一个条件 $v=0,\partial_\nu v=c\ne0$ 只直接给**常面测度**的 Fourier 消去，仍非体特征函数 |
| 内孔／完整边界 | 原每个 $D_j$ 自身外域连通 | 壳 $\Omega$ 的补集含 $D_-$；[W] 的体势未必在那里为零。不能从 $\Omega$ 连通推出两整壁零 Cauchy，也不能填孔换域 |
| [W] Thm.3 的正向传播 | 已有解析外壁片 S、连通解析扩张 W，且 W 与非外边界正距；pp.188–189 | Cauchy–Kowalevski／Holmgren 拼接后靠 $(\Delta+\alpha)U=-1$ 强迫非零 Hessian，使临界集局部仅为 W，再作开闭传播。N 没有整壁零梯度；X 只有交圈上梯度零，且齐次方程不提供该非退化量 |
| [B] 的几何排除 | 非圆椭圆的显式变换；凸角处占优复指数项，pp.143–150 | 前者为体特征函数特殊类；后者用实际角点及确定密度，不能用于光滑双壁复 q/r。没有取得原源相反界 |
| 旋转产生更多谱向量 | 若原两体确有共同等距对称，b94bf5a4f5a56f58 已完整处理 | [B] 旋转卷积理想不使旋转后的场仍属于同一原壳。无共同 isometry 时不能据此增加原入射列 |

这里还有两个易漏的接口。[W] 的解析传播不是一般光滑边界自动解析：它先有解析片，在其中一点还要求附近无其它边界片，随后依赖完整零梯度及常非零右端。X 的一维交圈不是这样的二维边界片；隐藏分支也没有提供一个可任意跨越的共同 Helmholtz 场。[B] 角点定理则先取得唯一暴露顶点和两条不同切向，再估计其占优项及远处余项；连通性不给这种占优或防止复密度抵消。取实部也不会令整壁 q/r 变常值。常体源的结构及非退化才是这里的负担，不能笼统归咎于复场。

反向“积分一个壳模”也不自动接上 Schiffer 场。将经典 $u$ 微分会得到整组 $v_j=\partial_j u$，它们都为零 Dirichlet，法向迹为 $-\alpha\nu_j$；反向还要这组场有共同势及正确的边界常数。单个实际 e 不提供这组向量兼容数据；直接微分 e 的边界迹反而是 $q\nu_{-,j}$ 或 $r\nu_{+,j}$。这里仅核对缺失输入，不提出任意密度补齐方案。[W] p.185 引用的 Serrin 比较是 Poisson 常右端问题，也不许可把原正频率共振问题换成最大值原理情形。

**历史反压及最小缺桥。** K10 已有连通解析双壁、entire 辅助输入 $(1-t)q_0+tp$ 与真实共同出射场；故“双壁连通＋复源过定自动不可能”不是可用引理。C093–C095 又把局部解析 section、同 plane 远环面响应及联合自洽闭合；完整 pair 非 CB，不能删共同材料把中央输入当 p。此历史没有 X 暴露交圈，亦不冒充 X 反例。真正使用 CB 的步骤必须落在完整原边界，例如 e069 的共同暴露壁传播；本次经典体源转换没有提供新的此类步骤。

C137 已有独立全核测试 $\ell_0$ 及严格预算 $\varepsilon_{\rm src}A_*<1$，是原 p 的正向局部机制。本次两文没有给一般参考几何的该预算；椭圆、对称或可积计算不升级为一般 CB，也不重证 C137。K10 的辅助场归一后仍带 $(1-t)q_0/t$ 载荷，不能沿用原 p 的响应预算，故保留两项历史结论并不矛盾。

准确的首缺桥是：若选择原壳作经典方法的区域，须从**实际** $S_+r=p$ 另外推出 $\int_\Omega e^{iz\cdot x}dx=0$ 对每个 $z\in Q_{k^2}$ 成立；若要整壳过定问题，还须其紧支撑常体源势在内孔恒零。选原 $D_j$ 则须证明各自的体积分条件，不能由壳替换。X 亦须从两个真实场给出指定原区域的这一**无权**积分条件，不能仅从相对源的加权消去或交圈临界性得到它。以上是经典转换尚缺的入场前件，**不是已证的物理必要条件或建议强化猜想**；即使支付，所读定理也不排除所有双壁区域。[W] p.184 本已允许有孔区域失去 Pompeiu 性质。没有成熟转移，故本次推荐 **0 条 worker 问题**。

**真读范围与证据边界（不计正文篇幅）**

- 本项目 `PROBLEM.md`、`expert_guidance/GUIDANCE.md`、`HISTORY_REUSE_ACK_20261021.md` 全文；`ROUTES.md` 开始读取后以分段补全，含本轮新增的 12:45 控制节；`literature/SURVEY.md` 全文。`OPERATOR.md` 当前授权和偏好至第35行，旧长运行历史未全读。`prior-work/SKILL.md` 全文，仅采用窄文献调查规范。
- `materials/task_packet/RESEARCH_REVIEW.md` 原 N/X、完整面源及层势段与 §§6–7；首轮长输出截断，不称全文。`SOURCE_MAP.json` 只看可见索引及来源段，不以它代替证明。未读工人私有记忆、其它项目或旧控制器。
- GM 默认绑定检索 `Schiffer Pompeiu`、`Pompeiu`、`Pompeiu constant Neumann Fourier`；完整 `gm_get` 读 24e231ba47e4ef98。显式 project 参数调用失败，改默认绑定后成功；单词 Pompeiu 无命中不作无文献结论。`fact_get` 完整读 b94bf5a4f5a56f58 陈述和证明、e069ec44db95bf21 陈述；4cd51a75ed22d09d 读取陈述，承重为第6项完整源式，未读证明。
- 历史复用：`N_affine_remainder_architecture_20261021.md`、`N_C135_affine_source_interface_20261021.md`、`N_free_boundary_transfer_20261021.md` 全文；`C093_C095_POSITIVE_REUSE.md` 前60行；R019 原件第1–60行可见段、第730–760、1459–1472、1520–1587行。K7–K10 的 whole-wall、entire、辅助入射范围直接核过；完整原审查及 C137 packet002 的绑定／证明覆盖沿用上述既有阅读卡，未冒称本次重新验收，未重做 R019 gate。
- [B] 本地 `papers/Brown_Schreiber_Taylor_1973_AIF.pdf/.txt`：pp.125–127 引言；pp.132–135 §3 全部谱综合证明；pp.136–140 Thms.4.1–4.2 与证明；pp.143–150 §5 的椭圆、主导增长、角点及扰动证明；pp.151–152 §6。未全读 §2 基础理论及 pp.140–143 两半径定理证明。所依赖的 Schwartz 定理未另行重证。
- [W] 本地 `papers/Williams_1976_Partial_Pompeiu.pdf`：pp.183–190 全文通过 GDZ OCR 实读，另逐页目视核对 pp.185–189（PDF 第4–8页），包括所有 Thms.1–3 的证明、$C^1$ 指标、外边界及正距符号。扫描 PDF 第1页为 GDZ 封面；普通 pdftotext 只提取到封面，正文另存 `Williams_1976_Partial_Pompeiu_ocr.txt`，原 OCR HTML 和核对图片同存 papers。未把 Williams 1981 解析性定理冒称本次已读；本次正向方法明确只是 1976 Thm.3。
- 先作完整命题式 arXiv theorem 查询，返回无关，继用上述题名、作者、Fourier／overdetermined／correction／erratum 等公共词搜索。两篇发表记录和公开扫描均核对；未检得独立更正，非穷尽断言。搜索命中的其它新论文及聚合摘要未作数学前件。

只新增本文及文献 PDF／提取文本／来源元数据／阅读图片；无数学计算、actor、fact_submit、GM／事实图／共享控制写入，无无零 entire 猜想证明或新物理构造。
