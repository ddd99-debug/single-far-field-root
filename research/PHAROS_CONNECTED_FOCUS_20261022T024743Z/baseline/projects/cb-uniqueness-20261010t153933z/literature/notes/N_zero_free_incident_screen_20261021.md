**N：无零 entire 入射的双壁限制筛查**

2026-10-21 · sub58 · ADVICE_ONLY · UNIQUENESS_ONLY。固定三维任意原 \(k,d\)、单位 \(p=e^{ikd\cdot x}\)、完整两壁与源、全部壳核 \(E\)。本次无 actor、提交、数学计算、私有记忆读取或共享控制写入。

**状态：所查记录没有证明或直接否定这条精确猜想，亦未给任意 CB 下可供 pure \(p\) 消费的已证弱版。** 待判定的是：合法 \(D_-\Subset D_+\)、tempered entire Helmholtz 入射 \(f\)、同一全 \(G_-\) 真实 outgoing \(s\)，若 \(U=f+s\not\equiv0\) 在两整壁零，是否必有实空间点 \(x\in D_+\) 使 \(f(x)=0\)。这里须实虚部同时消失。它把原 N 的单个 \(p\) 扩到所有此类入射；目前是更强的未解目标，尚非独立输入。

**历史反检验有一项明确缺口。** R019 Module I K10 已有严格嵌套、正距分离、球状解析 CB 对及同一完整外域真实 outgoing \(s_t\)，两整壁上 \(f_t+s_t=0\)，其中
\[
f_t=(1-t)q_0(u_t,\chi_t)+tp,\qquad
q_0=e^{i\chi}\{-iH_0(a)j_0(kr)
-i(u+i/10)H_3(a)j_3(kr)P_3(d\cdot x/r)\}.
\]
\(a\) 是原文固定值，\(H_\ell=j_\ell+iy_\ell\)，\(u\in[.08,.09]\)，取正则中心值。每个充分小的非零实 \(t\) 都有精确消控制的参数，未给连续选根，也未到 \(t=1\)。这确是 entire 入射；其存在结论保持原审查的高可信地位。

原文查到的“不消失”分别属于两壁的**总场法向导数**、解析消元组合因子、参数圆上的**控制系数**，不是整个 \(D_{+,t}\) 内的 \(f_t\)。K 的绕数在参数域 \((u,\chi)\)，不是空间零点结论。要用该族否定猜想，缺的是某个既有精确控制根、同一变形外体上的
\[
Z_{\mathbb R}(f_t)\cap D_{+,t}=\varnothing.
\]
要证明该族未命中猜想，也须相应的同域入射零点信息。有限模态、非零零阶系数、\(t\) 小均不能替代核对。本次只读原族与零点相关段落，没有求新根或延拓零集。最终 \(A\cup C/B\cup C\) 虽用单位 \(p\)，却有独立共同壁分量且不严格紧嵌套，不能代入；当前无条件导入缺有限书面 witness，也不能用来否认历史存在性。

**绕数入口已部分尝试。** GM 507caa5f3d800971 的 N26 检查过 \(U/p\)：远处有单值对数，规则外零壁可除掉实定义因子，但穿壁后仍保留实际 \(r/p\) 相位。内部 vortex、壁临界点及环境环路仍缺完整跨域链控制。原生 e1a550f65eb9c368 已给 pure-\(p\) 匹配场每个非零壳分支的非零周期；这不推出入射有零点。一般 \(f\ne0\) 在有柄 \(D_+\) 内甚至不自动给全局对数；\(p\) 本身反而已有全局线性相位和恒定模长。Berry–Dennis 式 (1.3)、(2.1)–(2.4) 描述同一复场的零线与绕数，其随机叠加统计没有连接“总场 vortex”与“入射实零点”的定理。[原文](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/07/berry321.pdf)

**可测试分解：商方程与完整源选择分开核对。** 原猜想只在开集 \(D_+\) 无零，不能自动取得至外壁的正下界。先限于闭包无零的较弱版本，已覆盖 \(p\)。令 \(\Omega=D_+\setminus\overline D_-\)，\(w=U/f\) 的诊断接口为
\[
\operatorname{div}(f^2\nabla w)=0,\quad w|_{\partial\Omega}=0,
\qquad \int_\Omega f^2|\nabla w|^2=0.
\]
权重是 \(f^2\)，不是 \(|f|^2\)：无零没有提供正能量或实最大值原理。乘除 \(f\) 仍把完整 Dirichlet 核对应为 \(E/f\)，没有删除共振。可检验的额外充分输入是某常相旋转后 \(\operatorname{Re}(e^{-i\beta}f^2)\ge c>0\)；任意原 \(p\) 与任意外体不提供这种相位扇区条件。第一步只有合法变换，没有普适刚性。

第二步仍须对同一个 \(e=U|_\Omega\in E\) 使用完整层势条件 \(S_+r_e=f\) 于整个 \(D_+\)：\(r_e=\partial_{\nu_+}e\)，法向从材料指向流体，\(S_+\) 用核 \(e^{ik|x-y|}/(4\pi|x-y|)\)。须保留内壁源、全 \(G_-\) 出射识别，不能自由指定 \(r_e\)。这定位了“无零导致不相容”论证必须增加信息的关口。对 \(f=p\)，它正是原 N 的未付源限制，未降低难度。一般入射消费者的原生 gate 归现有 worker，本笔记不代其证明。

**已有结果的准确边界。** ddd197d425ff2446 的 \(\rho=|U|\) 正则化保留外迹与全 \(E\) 节点距离，未给外迹消失或相反内返回；84ae5203b092dee7 只在实际 rank-two 零弧存在时给全源局部代价，不强迫该弧存在，更不涉及 \(f\) 的零点。2c98210dc59fde04 第6项是局部非解析双壁诊断，不是有界出射匹配对，不能据光滑零壁一般地推跨壁解析延拓。本 N 的外壁严格在实际 \(G_-\) 内，故那里两侧解析已有合法来源；内壁跨材料延拓仍不能补入。自由边界审计保留两壁面源及实际 RHS 的非退化条件，不能用 \(f\ne0\) 替换。原 \(p\) 的一阶消去关系已用于 translation/rotation/current，“\(p\) 无零”尚未增加实际源约束。

**来源与读取范围**（来源审计不等于新验证）。

- 项目 PROBLEM.md、当前 expert_guidance/GUIDANCE.md、ROUTES.md，以及 [历史接续回执](../../HISTORY_REUSE_ACK_20261021.md)、[C093–C095 正面机制卡](../../control/launch-20261021/C093_C095_POSITIVE_REUSE.md)、literature/SURVEY.md。长文件按返回正文和定向补读核对，不冒称重新审读全历史。
- [R019 最小修订原证明](../../materials/history-preservation-20261021/by-id/R019.md)：本次直接读开头至165行，K §3–5／K8–K10及 scoped theorem（1534–1589行），定向检索并核对零点／法向消元相关段落；[已有 entire 源接口卡](N_C135_affine_source_interface_20261021.md)。没有重算原证书，原完整审查链按接续回执与机制卡记录使用。
- GM 默认绑定检索 zero-free incident、nonvanishing entire、无零入射、winding U/p、incident zero K10。读 N26 507caa5f3d800971 共享条目及有关历史命中；其条件传输仍为 AUTHOR_UNVERIFIED。未找到本猜想精确已证／已否定记录，不声称穷尽数据库或文献。
- fact_get(with_proof:false)：ddd197d425ff2446、84ae5203b092dee7、2c98210dc59fde04 的陈述；e1a550f65eb9c368 的末尾完整源／全局周期条款。未重审证明。
- [N_free_boundary_transfer](N_free_boundary_transfer_20261021.md) 全文；沿用其对 Salo–Shahgholian 与 Cakoni–Vogelius 的源类型／非退化审计，不重新宣称阅读这些论文。
- Berry–Dennis, *Phase singularities in isotropic random waves*, Proc. R. Soc. A **456** (2000), 2059–2079，DOI [10.1098/rspa.2000.0602](https://doi.org/10.1098/rspa.2000.0602)。读作者公开发表版 pp.2059–2061，重点式 (1.3)、(2.1)–(2.4)；保存于 literature/papers/Berry_Dennis_2000_Phase_singularities.pdf 及同名 txt。只借局部定义和适用范围，未借统计结论。窄公共检索及一次 arXiv theorem 检索未找到直接双壁定理；后者返回无关条目，未引用。未重复 Schiffer／Pompeiu 文献线。
