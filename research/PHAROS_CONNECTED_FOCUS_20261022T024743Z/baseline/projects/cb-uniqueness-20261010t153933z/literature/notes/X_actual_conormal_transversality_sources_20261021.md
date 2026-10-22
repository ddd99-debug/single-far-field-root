**原完整墙面 conormal 零点的实形变秩：两项 primary-source 机制**

2026-10-21 UTC · existing sub56 · execution_backend: PHAROS · ADVICE_ONLY。

**结论：目标实秩二仍为 MISSING；取得了两个可准确定位的来源机制。** Payne–Zhao 的最新作者预印本确实处理欧氏域的真实实形变及墙上法向导数正则零值，不只是独立度量扰动或自由边值；但其结论和秩证明是实标量的。Xiong 在复散射问题中，用原墙实扰动得到完整复数乘积恒等式，再由 Cauchy 唯一性反证持续多重共振；该恒等式来自谱多重性，不能由本题单个 conormal 零点获得。两文均未提供固定原单位平面波下所需的实秩二。这是所读来源的适用性结论，不是秩条件的反证或文献不存在声明。

本札记执行 tasks/launch-20261021/helper_x_conormal_transversality_sources.md，只做来源阅读。实际完整形变算子、C054/C125 历史比较及对偶障碍属于 sub57 的既有任务。未重审 FC、strict-inner consumer 或 X 已接受整包，也未改其状态。

**比较对象。** 固定原 \(k>0,d\) 及严格单位 \(p=e^{ikd\cdot x}\)，在同一完整 CB 墙上作实形变；观察量是移动墙经指定 material pullback 后的 \(q_D=\partial_\nu U_D[p]\in\mathbb C\)。在 \(q_D(y_0)=0\) 处，需要两个实独立响应。这不是外域内部的 \(U_D(x)=0\)，也不是自由复 Dirichlet 密度的控制问题；方向必须来自实际乘积 \(h q_D\)。本次不另推其 DtN 公式。任务给定的 e069 消费接口是暴露匹配圈包含于 \(q_D^{-1}(0)\)；即使以后补出泛型结论，也只可能支付限定 X 入口。

**来源一：Payne–Zhao，真实域形变下的实标量边界横截性。**

Alec Payne、Zihui Zhao，*Generic boundary behavior of Dirichlet eigenfunctions*，[arXiv:2610.18619v1](https://arxiv.org/abs/2610.18619v1)，2026-10-13。当前页面只列 v1；这是作者预印本，未据此声称期刊审定。关键定位：Theorem 3.1(c)、Theorem 3.8、Claim 3.9、§3.3 全部证明（pp.19–23）。

| 项目 | 原文准确范围 |
|---|---|
| 算子、数据 | 有界连通欧氏域内的实 Dirichlet 本征函数，\(-\Delta u=\lambda u\)，全壁 \(u=0\)，没有规定入射场。 |
| 参数、维数、拓扑 | 固定光滑紧连通带边界 \(n\)-流形 \(M\)，在 \(\mathrm{Emb}^{m}(M,\mathbb R^n)\) 内变动，\(n\ge2,\ m>n\)。这里用 \(m\) 代原文正则性指标 \(k\)。这是真实欧氏域形变版本。 |
| 求值、秩 | \(\partial_\nu u:\partial\Omega\to\mathbb R\)，目标实维数一；Theorem 3.1(c) 给残余嵌入上的正则零值，不是 \(\mathbb R^2\) 值联合横截性。 |
| 拉回、正则性 | \(\gamma(u,\lambda,h,z)=\partial_{\nu_\Omega}u(z)\) 定义于本征解流形 \(Q^m\times\partial\Omega\)，是 \(C^{m-2}\)。公式 (3.48)–(3.50) 用非零实因子比较参考法向导数和移动物理法向导数的零点正则性。 |
| 归一化、全部核 | 拉回的 \(u\) 在固定域上作 \(L^2\) 单位归一化；\(\lambda\) 是解流形变量。约化 Poisson 核和兼容空间保留该 \(\lambda\) 的全部本征核，不是低阶模态截断。 |

真正的秩步骤是 Claim 3.9。用原文物理域简记 \(q_u=\partial_\nu u\)、\(q_j=\partial_\nu\psi_j\)，对避开求值点 \(z\) 的原墙开片 \(\Gamma\)，它证明

\[
 W_\Gamma=\operatorname{span}_{\mathbb R}\{q_u q_j:1\le j\le r\},
 \qquad q_u\,\partial_\nu P_z|_\Gamma\notin W_\Gamma .
 \tag{PZ:3.57–3.58}
\]

这里 \(P_z\) 是 Lemma 2.2 的约化 Poisson 核。反设零值不正则，先使所有核元素在 \(z\) 的法向导数为零，落实该核的完整边界身份。若上述非包含关系失败，则得到

\[
 q_u\,\partial_\nu\!\left(P_z-\sum_j d_j\psi_j\right)=0
 \quad\text{于 }\Gamma .
 \tag{PZ:3.59}
\]

原文 p.22 具体使用实际 \(q_u\) 在 \(\Gamma\) 上的零集为 \(\mathcal H^{n-1}\)-零测集，从而消去这个完整实乘积；没有假定 \(q_u\) 处处非零。括号内已有零 Dirichlet 迹，故 Cauchy 唯一性及全域唯一延拓迫使其消失，抵触 Poisson 核定义。接着投影到 \(W_\Gamma^\perp\)，利用真实法向速度在该有限余维空间中的稠密性，选出墙片支撑的实 \(\rho\)，满足

\[
 \rho\in W_\Gamma^\perp,\qquad
 \int_\Gamma \rho\,q_u\,\partial_\nu P_z\ne0 .
 \tag{PZ:3.62–3.65}
\]

Lemma 3.5 将其实现为本征解流形切向量 \((v,0,s)\)。令速度在 \(z\) 附近为零，Green 恒等式 (3.67)–(3.70) 将非零配对与假定的 \(\partial_\nu v(z)=0\) 相矛盾。

**YES：** “远离求值点选原墙片—全核正交校正—完整乘积消失—Cauchy 唯一性”是具体可借鉴的非局部机制；它保留 \(h q_u\)，并没有先给任意边值再称其为形变。

**MISSING：** 复目标的某个非零实线性泛函湮灭全部响应，并不提供 (3.59) 那样的完整复乘积为零。原文没有将“一个实投影为零”升级为“复 Cauchy 数据为零”的步骤。也不能把实部、虚部分别看成两个可独立选取的本征函数或参数；多重本征值处本征解流形的独立本征向量切向自由度不是固定照明的形状自由度。

**NOT_THE_SAME_STATEMENT：** 三维墙上实标量正则零集仍可为曲线；所需的是复 conormal 的联合实秩二。有限 \(C^m\) 残余集合也不能直接宣称给出本题 \(C^\infty\) 形状空间的残余结论。原文没有原单位平面波归一化、固定实波数外域出射条件。

**来源二：Xiong，原墙实扰动产生的完整复数恒等式。**

Haoren Xiong，*Generic simplicity of resonances in obstacle scattering*，[arXiv:2105.07494v3](https://arxiv.org/abs/2105.07494v3)，2022-09-09；已发表于 *Transactions of the AMS* **376** (2023), 4301–4319，[DOI](https://doi.org/10.1090/tran/8894)。下述公式、步骤和页码指实际读到的 v3 作者原稿，不冒称读过出版排版终稿。

| 项目 | 原文准确范围 |
|---|---|
| 算子、谱参数 | 完整障碍外域 Dirichlet Laplacian 的亚纯预解式及复共振/广义共振态；奇维在 \(\mathbb C\)，偶维在 \(\mathbb C\setminus\{0\}\) 的对数覆盖上。 |
| 实变化类 | 固定 \(O_0\) 的环境微分同胚类；实 \(C^m\) 微分同胚在无穷远为恒等，正文 \(m\ge2\)。局部速度支撑在原墙、保留嵌入拓扑，没有添加分离材料。 |
| 求值、结论 | 主 Theorem 为共振泛型简单性；墙点 \(x_0\) 仅用来局部化乘积，不是某指定复场零值正则性的定理。 |
| 完整性、归一化 | 全预解式及谱簇的精确 Riesz 投影，保留广义核/Jordan 链；有限秩谱投影不是角模态截断。双线性配对不取复共轭；代数归一化不是原 \(p\) 的单位系数。 |
| 法向、参数复化 | §6 法向指向障碍内部，与本项目相反。\(t\) 的复化用于算子解析扰动；真实障碍只用实 \(t\)，未增加复物理形变。 |

关键为 §6 Steps 4–7（pp.15–20）。假定所有足够小实形变均不能裂开某个多重共振，并在进一步小邻域固定最大 Jordan 阶。对任意原墙点，Step 5 取向该点集中的实非负墙片 bump \(\chi_\varepsilon\)，\(\int\chi_\varepsilon=1\)，以它构造真实法向速度。由持续谱多重性、完整谱投影及双线性 Green 公式，Steps 6–7 得到

\[
 \int_{\partial O}\chi_\varepsilon(\partial_\nu u)^2\,dS=0
 \quad\text{（非平凡 Jordan 链情形，p.19）},
\]

或在半单多重情形得到

\[
 \int\chi_\varepsilon q_1^2=\int\chi_\varepsilon q_2^2,
 \qquad \int\chi_\varepsilon q_1q_2=0
 \quad\text{（pp.19–20）}.
\]

这些是完整复数等式。局部化极限分别给 \(q^2=0\)，或同时 \(q_1^2=q_2^2\)、\(q_1q_2=0\)，从而整墙法向迹为零。结合 Dirichlet 迹，经零延拓及唯一延拓消灭非零共振态，得矛盾。

**YES：** 原墙实形变可在复散射理论中提供足够强的边界恒等式；它并不依赖复物理形变。可借鉴的是先查明原问题怎样给出完整复数乘积关系，再以局部化和 Cauchy 唯一性消费。

**MISSING：** 本题没有“所有附近形状均持续同一多重共振”的前件，也没有该谱簇的一对独立共振态。\(U_D[p]=p+s_D\) 是固定实 \(k\) 的有入射总场，不是可变复谱参数下的齐次共振态。单个实余核方向消失不提供上列两个复乘积等式。

**NOT_THE_SAME_STATEMENT：** 谱简单性不声称 \(\partial_\nu u\) 无零，也不声称其零点对形变有实秩二。参数解析性不能替代秩证明。摘要兼列 \(C^\infty\) 障碍；本札记只引用实读的固定有限 \(C^m\) 图册和局部机制，不据摘要替本题完成 Fréchet 泛型性转移。

**对当前 X 问题的可用边界。**

| 比较问题 | 判定 | 精确原因 |
|---|---|---|
| 原墙实形变、保留实际法向源的非局部秩机制 | YES，实标量版本 | PZ Claim 3.9/Lemma 3.5 保留真实速度与源乘法。 |
| 复散射中从原墙实扰动得到 Cauchy 矛盾 | YES，有额外谱前件 | Xiong §6 使用持续多重性所给的完整复数等式。 |
| 固定单位 \(p\)、原 CB 墙、\(q_D=0\) 处实秩二 | MISSING | 两文均未支付该实际相位乘积控制；裸 Green/Poisson 核可分离性不能代入。 |
| 用本征函数泛型性或共振简单性宣布 X 泛型排除 | NOT_THE_SAME_STATEMENT | 数据、解空间、目标实维数和量词不同。 |
| 全部 CB 唯一性 | NOT_THE_SAME_STATEMENT | 当前限定 X 的秩前提未付，N 也非本次来源结论。 |

供 main 与 sub57 对照的新来源接口，是 PZ (3.59) 的完整乘积消去，以及 Xiong §6 完整复数恒等式的来源。若实际算子只给一个实投影为零，这两文均没有补上将其变为完整 Cauchy 零数据的步骤。两者没有本题 FF4 的固定源归一化；不能将本征函数或共振态的归一化移用于原 \(p\)。本札记不复算 sub57 的映射，也不将这个适用性缺口另立新定理。

**版本、实际阅读及检索账本。**

- 先读任务、兄弟任务、固定 PROBLEM、当前 GUIDANCE 及 OPERATOR 当前授权/语言偏好。完整复用 literature/SURVEY.md、notes/N_actual_shape_source_evolution_20261021.md、notes/N_fixed_plane_shape_transversality_sources_20261021.md。后二者用于去重和定位；本次未重读 Kirsch、Smale、Escapil-Inchauspé–Jerez-Hanckes 原论文，不登记其他 reader 的阅读为自己的。
- GM 显式短项目名查询报工具错误，默认绑定的 conormal shape transversality Kirsch fixed plane 查询成功。命中 0f103598fbc67dc4、a27ad8be11a8fc40、f8021d4e541e1e67 等摘要，仅用于去重；未读 worker 私有记忆，未据摘要建立结论。
- 定理检索使用了“固定单平面声软 conormal 横截性”“Dirichlet 域扰动下法向导数正则零值”“原墙实形变使固定复 conormal 横截”三种完整陈述。第二种返回 1602.03274 的实调和边界临界点判别等相邻结果，第三种主要返回迹定理和弹性波。服务有返回，弱命中不等于无文献。
- 公共网页词组包括 scattering / normal derivative / generic / transversality，Helmholtz / shape / transversality / boundary，boundary critical points / generic domain，normal derivative / domain perturbation，sound-soft / generic / zeros，conormal / generic / Helmholtz，以及两题名的版本/勘误窄查。通过边界法向导数词组找到 PZ，没有重复旧外域 \(U\) 零点调查。
- 只展开以上两篇的原始证明。Tzou [1602.03274v1](https://arxiv.org/abs/1602.03274v1) 仅看 arXiv 元数据/摘要及检索返回的 Lemma 2.9，未下载或读证明，不作依据。随机波、独立度量 Steklov 泛型性、自由边值/多频 Helmholtz 结果仅按检索题名/摘要筛除，不用于补秩。
- **PZ 实读：** §1 pp.1–3；§2 pp.3–9 的约化 Green/Poisson 核及完整证明；Theorem 3.1 与 §3 参数设置；(3.7)–(3.10) 导数背景及 §3.1 末段；Lemma 3.5/Remark 3.6 pp.15–17 完整正文/证明；§3.3 pp.19–23 全文，含 Theorem 3.8、Claim 3.9 及后续全部秩证明。未读 §3.1/§3.2 完整证明，未展开 §§4–6。直接核 p.22 页图，确认完整乘积、实 \(d_j\)、投影和真实速度支撑。
- PZ [PDF](../papers/2610.18619v1.pdf)、[一次提取文本](../papers/2610.18619v1.txt)、[p.22 核图](../papers/2610.18619v1_claim3_9.png)。PDF SHA256：8a94dd6033cb7558177061b7bdac61e815cb3db9341554d754c86bf6722326ac。
- **Xiong 实读：** v3 §1 pp.1–3 的问题/变化类/主定理/remarks；§§4–5 pp.9–13 的固定域拉回、全预解式、谱投影接口；§6 pp.13–20 全部七步证明。§§2–3 的 Agmon 理论基础未全文读，其外引来源未读。直接核 p.20 页图，确认平方/乘积无复共轭、两个复等式同时出现。
- Xiong v3 [PDF](../papers/2105.07494v3.pdf)、[一次提取文本](../papers/2105.07494v3.txt)、[p.20 核图](../papers/2105.07494v3_step7.png)。PDF SHA256：dfe48dc8b6f3a0494982cd18d14d46981895155afe56a1352b45f6cc75c47ac4。
- [作者主页](https://sites.google.com/view/haorenxiong-math/) 及[机构出版记录](https://research.birmingham.ac.uk/en/publications/generic-simplicity-of-resonances-in-obstacle-scattering/) 核对 2023 书目。AMS 页面/PDF 返回 403，只是本次获取限制。作者主页另链[公开文件](https://drive.google.com/file/d/1kfB5w1nRbUFW5X9_2J5dFxjTT8PuZdRr/view)，已存 [PDF](../papers/Xiong_author_link_undated.pdf)/[文本](../papers/Xiong_author_link_undated.txt)，SHA256 616e6fe4d8361e7cf278c6b96412ed320b5ce76db632babb0a8fb11b17e0bb91；它是页码 1–20 的无日期作者稿，不能认作出版终稿。本次仅读其开头及定位行，不额外登记完整证明阅读。
- 当前 arXiv 页核为 PZ v1、Xiong v3。题名加 correction/erratum 未见直接更正条目，不声称穷尽；机构摘要提到的 simple-resonance Hadamard 附加结果未取得出版正文，未作依据。

本次仅新增札记及公开阅读资料。无新 actor、Goal、fact/gate、数学计算、物理构造、额外测量、私稿上传、对外发布或根记录/事实图/GM 编辑。main 可据此综合来源；本札记不是验收事实。
