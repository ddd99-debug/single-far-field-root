2026-10-21 · 原生 sub56 接续 · ADVICE_ONLY · execution_backend: PHAROS

**判断：本轮没有形成成熟的一般 N 新路线。只留下一个未试的非线性分解，明确给出较小首箭头；其下游还没有独立比较，不建议仅为验证首箭头配置持续证明任务。** 不列第二条凑数。状态按本次指令：daf802c55518691c 已接受，完整 P 待 gate，真实谱投影由 stage11a 负责；本稿不续审 P，也不把 P/Q 的成功预支给纯 p。

按 route-plans 归并，旧失败不是“某个算子不够强”，而是选定消费者没有利用剩余物理关联获得第二个比较。shape、Schur、调制保留完整源后允许有号补偿；谱恢复则支付表示，并不支付原子与平滑余项的分离。C136 的全 E 不变性、C137 的两项几何源误差乘原 p 响应预算、C142 的全谱及延拓预算，各有独立输入。一般几何没有继承这些输入；C143—151 已有的后来接触与局部完整预算也不能被退回“首次接触尚缺”。这些经验要求新分解先说清额外结构进入哪一箭头，不能再以一个更完整的恒等式代替它。[S1–S3]

**唯一保留的探索：固定单位背景的非线性体源化。** 原入口仍为任意题定严格嵌套 CB 对、预先固定的 k₀,d、单位 p、FF4、整个壳及全 E。匹配时取真实 U=U₋、e=U|Ω，不能更换密度。以下较小命题先对**每一个单独合法 CB 障碍 D 的真实单位 p 响应 U_D**提出，不假定第二壁或匹配。

尚可换一种方式消费的是 p 的**完整单位模背景**。微分关系 Tp=0、调制共轭 Jp=p 已被旧工作使用；这里不重用它们假定源交织。取固定实多项式
\[
 \phi(t)=1-(1-t)^6,\qquad
 \mathcal T(z)=\phi(|z|^2)z.
\]
它在单位圆上等于恒等映射，差值在那里至少六阶消失；在零点却有 \(\mathcal T(z)=6|z|^2z+O(|z|^5)\)。因而有机会同时做到：原单位入射及 FF4 不变，零壁的值和法向迹均消失。直接取 U² 没有这个性质：它改变频率，且 2ps 不能冒充二倍频出射波。这里不引入新频率数据。

**首轮可证伪命题 A（全部仍为 advice）。** 对每个上述 D，令
\[
 V_D=\mathbf1_{G_D}\mathcal T(U_D),\quad
 \rho=|U_D|^2,\quad L=\Delta+k_0^2.
\]
候选断言：V_D∈H²_loc(ℝ³)，且 LV_D=Q_D 只有下列完整体源，没有壁面测度：
\[
 Q_D=\mathbf1_{G_D}\left\{
 2\phi'(\rho)\nabla\rho\cdot\nabla U_D
 +\big[2\phi'(\rho)(|\nabla U_D|^2-k_0^2\rho)
       +\phi''(\rho)|\nabla\rho|^2\big]U_D\right\}.
 \tag{A1}
\]
并有
\[
 \int_{\mathbb R^3}(1+|x|)^2|Q_D(x)|\,dx<\infty,
 \qquad
 V_D=p-\Phi_{k_0}*Q_D,
 \tag{A2}
\]
\[
 \mathcal T(U_D)-U_D=O(r^{-6}),\qquad
 F_D(\theta)=-\int e^{-ik_0\theta\cdot x}Q_D(x)\,dx.
 \tag{A3}
\]
无穷远估计还须包含验证出射条件所需的一阶导数；常数允许依赖实际 D,k₀,d，不宣称任意几何的一致小量。

A 的检验对象具体：零延拓的二阶正则性、所有临界零点、完整链式体源、带权尾及自由空间出射表示。任一处若留下壁项或非出射余项，就否定所写命题。它不需逆实频边界单层，不需删 E，不用源距离反定义测试。三次零壁行为和六阶远端相消给出了明确机制，因此比“证明纯 p 分离”小得多；但链式法则本身不是中央进展。

这与既有幅值测度／平方化不同之处，只在于**保持同一个复入射和同一个 FF4 的全空间体源表示**：没有 ε 收缩、相位条件期望或角通道截断。它也没有把声软问题偷换为任意可选介质：Q_D 必须始终由同一 U_D 按 (A1) 生成，整个真实外域的体源都保留。

**为什么不错误排除 R019。** 对其早期实际 entire 入射归一后写 f=p+H(h/t)，同样的变换在远处仍只改 O(r⁻⁶)，因为平滑 Herglotz 项为 O(r⁻¹)。所以正确表示是
\[
 V=f-\Phi_{k_0}*Q,
 \qquad \Phi_{k_0}*Q=f\quad\text{于材料内},
\]
绝不能把右端换成 p。一般还存在非零的背景体源 L𝒯(f)，而 L𝒯(p)=0；它能否产生可用比较正是要研究的关联，不可先删除。早期辅助 CB 族因此完整保留；最终原 plane 构造中的共同远材料也未被拿掉。同几何出口仍严格为 δ_d∈K 当且仅当 h/t∈K₀，不能搬基球 q₀。[S2]

**下游走到哪里，在哪里停。** 若 A 成立，匹配原对给
\[
 W:=V_- -V_+=\mathbf1_\Omega\mathcal T(e)\in H^2_c,
 \qquad Q_- -Q_+=LW.
 \tag{B}
\]
于是两壁源问题转为一对显式、相关、非线性体源的问题；没有未来 collar 或任意 CB 可积性前件。可研究的额外信息是 (A1) 中幅值、相位和梯度由**同一个真实场**产生，而非任意 L W。𝒯 并非单射，未声称从体源反演原场；原 e 及全 E 始终保留。

然而，(B) 也准确指出最可能失败处：Q_-−Q_+ 的 Fourier 变换在 |ξ|=k₀ 上为零，本来就是紧支撑 W 的恒等式。对 (B) 再用 Green、光学定理或线性远场测试，没有新的矛盾。φ′在 ρ=1 两侧变号，混合梯度项保留复相位；“无面源”没有给体源定号。外墙附近源还会退化，不能直接套用非退化自由边界定理。已有幅值正代价并不替这些项付相反上界。[S4]

因此，真正新增而**未付**的桥必须是：从 (A1) 的完整非线性关联与纯 p 背景校准，取得独立严格比较，再用于排除 (B) 中非零 e。现在我没有这样的比较，也没有把它进一步拆成有根据的小命题。“这类体源不能无声”若只限定在原匹配对上，仍会循环改名原目标，不能交给 worker 当作首探针。A 即使验证成功，也只关闭一个表示接口；本稿没有据此推荐新的主线或声称 N 难度已下降。

为检查这一接点，只窄读一项原方法：Gell-Redman–Hassell–Shapiro 的非线性 Helmholtz 散射原文 §1。它把非线性体源的出射 resolvent 与入射数据分开，这正对应 (A2) 必须核清的步骤；其定理使用小的光滑角数据和衰减非线性，不能直接替单位原子背景给严格比较。此次没有重跑文献筛查，也不把这项阅读升级成新输入。[S5]

**交付判断：零条成熟新路线，一条有明确首箭头、但尚无消费者的非线性架构。** 优先保留“不成熟”的判断。若 main 认为单独的体源表示不值得花证明资源，可以直接不派；不能因 A 容易核验而让它取代仍未解决的 pure-p 专属比较。

---

**确切来源及本次阅读范围（另计篇幅）**

- **S1｜当前下游与路线。** 全文读 [SPECTRAL_DOWNSTREAM_CONSUMER_AUDIT.md](SPECTRAL_DOWNSTREAM_CONSUMER_AUDIT.md)、[ROUTES.md](../../ROUTES.md) 的本次读取版本（14:06 UTC 标题，228 行分段读取）、[COMPLETE_SOURCE_PROBE_INDEPENDENT_AUDIT.md](COMPLETE_SOURCE_PROBE_INDEPENDENT_AUDIT.md)、[N_modulation_gap_source_transfer_20261021.md](../../literature/notes/N_modulation_gap_source_transfer_20261021.md)。按 [route-plans 技能](/home/ddd/src/Pharos/agents/skills/main/math/route-plans/SKILL.md) 的失败归并程序判断；不执行其共享写入和派发步骤。PROBLEM 已读；OPERATOR、GUIDANCE 读取本次约束及可见历史段，不执行旧时钟／actor 指令。task_packet 的 RESEARCH_REVIEW 读取原 N 接口及可见其余段，SOURCE_MAP 只定位；长输出不称全文。
- **S2｜准确历史复用。** 全文读 [N_affine_remainder_architecture_20261021.md](../../literature/notes/N_affine_remainder_architecture_20261021.md)，其中记录 C137 固定提交 `99e34bc1c748dda09f0130ed9220dc87be4813da`、packet002 Lemmas 3–6 及实际原接受绑定。R019 本次定向重读 [保全原件](../../materials/history-preservation-20261021/by-id/R019.md) 的基场定义／完整 plane-insertion 范围；此前全文阅读、K10 及审查链沿既有卡和本次用户基线复用，未重算证书。只读本项目 fact 文件 [80586ba8c9e84cbe.md](../../fact_graph/facts/80586ba8c9e84cbe.md) 的定义、(H)、层势及时间反演陈述；未重验其证明。
- **S3｜正面机制与谱边路。** 全文读 [PORTFOLIO_NEW_POSITIVE_INPUTS.md](PORTFOLIO_NEW_POSITIVE_INPUTS.md)、[RELATIVE_SPECTRAL_FILTER_INTERFACE.md](RELATIVE_SPECTRAL_FILTER_INTERFACE.md)。C136、C142、C143—151 按本次用户给定准确前沿及这些现成机制卡使用，不冒称本次重读全部原稿。完整 P 不再重审；daf802c55518691c 的接受状态采用本次明确指令，未作第二 gate。
- **S4｜去重边界。** 全文读 [N_free_boundary_transfer_20261021.md](../../literature/notes/N_free_boundary_transfer_20261021.md)；定向读取 [a47c11bc04d476f2.md](../../fact_graph/facts/a47c11bc04d476f2.md) 陈述第1–3部分、[ddd197d425ff2446.md](../../fact_graph/facts/ddd197d425ff2446.md) 的物理设置／完整幅值源／实际响应定义。没有重审两项长证明，也没有宣布穷尽此前所有非线性方法。本文 (A)–(B) 是本轮架构推演，均非已接受事实。
- **S5｜唯一新增原方法阅读。** J. Gell-Redman, A. Hassell, J. Shapiro, *Regularity of the scattering matrix for nonlinear Helmholtz eigenfunctions*, J. Spectr. Theory **13** (2023), 395–425, DOI [10.4171/JST/460](https://doi.org/10.4171/JST/460)，[出版社完整 PDF](https://ems.press/content/serial-article-files/33926)。实际读 pp.395–399：Theorems 1–2、输入／输出定义、非线性次数条件及 outgoing resolvent 固定点机制；没有读后续技术证明或援引定理覆盖本题。arXiv HTML 打开失败后读取出版社原文；无新增下载文件。文中关于该文的范围概述仅用于这一个接点。

本轮无 actor、fact_submit、数学计算、私有记忆、共享控制改写或外部发布；唯一写入为本文件。
