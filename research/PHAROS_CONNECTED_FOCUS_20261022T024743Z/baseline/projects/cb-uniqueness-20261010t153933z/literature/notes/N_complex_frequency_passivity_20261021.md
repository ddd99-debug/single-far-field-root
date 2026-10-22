# 复频解析性、被动性与原单位 plane 的单频匹配

2026-10-21 · 原生 sub57 · execution_backend: PHAROS · **ADVICE_ONLY**。下述约定核对和推理未送原生验证，不是新 fact。固定 PROBLEM/GUIDANCE/UNIQUENESS_ONLY；几何、原 \(k_0,d\)、单位入射与 FF4 均不变。

**判断。** 真实散射确有 bac853 的抽象实路径未编码的复频结构；本次窄读没有取得由此排除原 \(k_0\) 匹配的新源预算。能明确保留的是单障碍被动性、解析延拓和谱限制；转到相对响应时，正性或原源的固定性失去。这不是全部复频方案的不可能结论。

**一个实际 Herglotz 对象。** 对每个合法障碍 \(D\)，令 \(G=\mathbb R^3\setminus\overline D\)，\(\nu\) 指向材料外。对每个 \(\operatorname{Im}\kappa>0\) 和 \(f\in X=H^{1/2}(\Gamma_D)\)，取唯一 \(u_\kappa[f]\in H^1(G)\) 满足
\[
 (\Delta+\kappa^2)u=0,\qquad \gamma u=f,\qquad
 \Lambda_D(\kappa)f=\partial_\nu u.
\]
这里 \(H^1(G)\) 选定衰减、即出射分支；总 plane 场不在该空间。外域 Dirichlet Laplacian 非负，\(\kappa^2\notin[0,\infty)\) 保证上半平面全纯。取固定正 Riesz 映射 \(J:X\to H^{-1/2}\)，配对第一槽线性，则
\[
 M_D(\kappa)=J^{-1}\Lambda_D(\kappa)/\kappa\in\mathcal B(X),\qquad
 \operatorname{Im}(M_D(\kappa)f,f)_X
 =\operatorname{Im}\kappa\left(
 \frac{\|\nabla u\|_{L^2(G)}^2}{|\kappa|^2}+\|u\|_{L^2(G)}^2\right)>0
 \quad(f\ne0).                                                   \tag{1}
\]
符号来自 \(-\langle\Lambda f,f\rangle=\|\nabla u\|^2-\kappa^2\|u\|^2\)。这是有界算子值 Herglotz 函数，等价的 Laplace 正实对象为 \(-\Lambda_D(is)/s\)，\(\operatorname{Re}s>0\)。Banjai–Lubich–Sayas 的实际 Calderón Green 证明提供同一机制；Lemma 3.1 下界含 \(\operatorname{Re}s\min(1,|s|^2)/|s|^2\)，趋实轴时不能充作一致严格预算。[BLS]

对任意 \(k_0>0\)，出射边界极限存在。若 \(\mathcal F_D(k_0)f\) 是 \(u_{k_0}[f]\) 的 FF4 远场，则
\[
 \operatorname{Im}(M_D(k_0+i0)f,f)_X
 =\frac{\|\mathcal F_D(k_0)f\|_2^2}{16\pi^2}>0\quad(f\ne0).       \tag{2}
\]
严格性来自 Rellich 与完整外域连通性。未逆实频单层算子，也未删除材料或壳层共振；若另用有界壳 DtN，其全部本征极点和核仍须保留。[DZ；此处按 FF4 核对 Green 常数]

**三个不同输入。** 固定 \(f\) 的 \((M_D(\kappa)f,f)\) 是 Herglotz 标量。实际散射却用
\[
 f_D(\kappa)=-p_\kappa|_{\Gamma_D},\quad p_\kappa=e^{i\kappa d\cdot x},\quad
 q_D(\kappa)=\partial_\nu p_\kappa-\Lambda_D(\kappa)\gamma p_\kappa.
\]
\(f_D(\kappa)\) 在紧壁上全纯；同时放进二次型两槽虽有逐点正性，却含共轭参数，不能直接称为全纯。冻结 \(f_D(k_0)\) 保住 Herglotz 性，但改变了复频边界激励；用反射参数恢复全纯的双线性配对，则不自动保正性。完整 \(q_D\) 不能由零总迹删去。

原数据仅给
\[
 r(k_0)=0,\qquad
 r(\kappa)=F_{D_1}(\cdot;d,\kappa)-F_{D_2}(\cdot;d,\kappa).
\]
\(r\) 在上半平面及 \(k_0\) 邻域全纯，一个向量零点不产生邻频等式。两壁 DtN 的空间不同；即使合法搬到共同空间，两个 Herglotz 函数的差也无正性保证。(2) 在匹配处只给两份辐射能量相等，相减为零并非各自为零；前向光学定理亦然。虚频正核、最大值原理、负谱参数的嵌套序均未给出 \(k_0\) 原源下界。

**相对 \(S\) 与零点。** 采用 FF4 的 \(S_j(\kappa)=I+i\kappa\mathbf F_j(\kappa)/(8\pi^2)\)，其中 \(\mathbf F_j\) 是真实全远场算子，仅作分析对象，不假设取得其余列。实轴 \(S_+^*S_-\) 的星号不可原样复化：\(\kappa\mapsto S_+(\kappa)^*\) 反全纯。与实轴一致的候选是
\[
 R(\kappa)=S_+(\kappa)^{-1}S_-(\kappa)
          =S_+(\bar\kappa)^*S_-(\kappa),                         \tag{3}
\]
右式使用出射 \(S_+\) 的亚纯延拓。它一般只获亚纯性，逆算子还可能引入极点；没有上半平面 Schur/正实保证。[DZ] 提供酉性与反射机制，(3) 是本笔记的应用核对。谱移的迹或行列式也不保留指定角源。

即使取得相对 Herglotz 标量，仍须支付边界零点限制。一个最小逻辑检验已足够：
\[
 h(\kappa)=\kappa-k_0^2/\kappa,\quad
 \operatorname{Im}h(\kappa)=\operatorname{Im}\kappa
       (1+k_0^2/|\kappa|^2)>0,\quad h(k_0)=0.
\]
它还满足 \(h(-\bar\kappa)=-\overline{h(\kappa)}\)，虚频上严格正虚部，实零点斜率为正。故这些性质允许简单边界零点；这不是障碍实现。Herglotz 表示控制正测度及跨频积分，未强迫指定点的谱密度严格正；反射延拓与出射延拓亦应区分。[GKMT]

一条实际频率诊断可保留，但不足以交新任务：对任意固定严格嵌套合法对，若原列在 \(k_0\) 匹配，令 \(\Omega=D_+\setminus\overline{D_-}\)、\(U=U_-(k_0)|_\Omega\)、\(v=\partial_\kappa U_-(k_0)|_\Omega\)、\(q_+=q_{D_+}(k_0)\)，完整 Green 式给
\[
 \int_{\Gamma_+}v\,\overline{q_+}\,dS=2k_0\|U\|_{L^2(\Omega)}^2>0. \tag{4}
\]
因为 \((\Delta+k_0^2)v=-2k_0U\)，内壁 \(v=0\)，外壁 \(v\) 是两实际场之差的频率导数。差场导数在 \(G_+\) 齐次且出射，故 Rellich 推出 \(r'(k_0)\ne0\)。这项未送审诊断只迫使匹配成为简单零点，保留了 \(\partial_\kappa p_\kappa\)，没有微分未给出的邻频等式；固定 \(\delta+\)smooth 入射也满足同一机制。

**因果与源区分。** [BLS] 的时间域正性经 Laplace–Plancherel 约束一段输入历史的功；单频相等没有给零功历史。[Norris] 的前向求和式还需低频条件，原文明确指出压力释放边界的标准 integrated extinction 在零频发散，不能照搬。即使完成适当减项，两个单体正测度之差仍未被证明为正。

\(\delta_d\notin L^2(\mathbb S^2)\)，不能直接代入散射 Hilbert 空间的范数定理；紧壁映射 \(H_\kappa:\mathcal D'(\mathbb S^2)\to C^\infty(\Gamma)\) 却合法作用于它。上述被动性对 \(\delta_d+h\) 给同类边界估计，未辨出 \(h=0\)。固定 R019 的一个实际几何后，其辅助 entire 入射也可作此复频分析，而匹配仍只要求在 \(k_0\)。除以 \(t\) 所留 \(h_t/t\) 不能删去；C137 的独立源误差乘实际响应预算仍未被替代。

本轮**不提出 worker 首问题**：未找到保留完整坏空间、全部壳核及出射源的原单位 \(p\) 新严格相对下界。丢失的信息是原源固定性、相对正测度、指定实轴点的严格性，以及分布角源的合法范数控制。bac853 的非物理实现边界保持原状。

## 真读范围、版本与来源

- **去重及项目范围。** 完整读取 PROBLEM、当前 GUIDANCE 与 SURVEY；OPERATOR 读取当前授权及语言条目。RESEARCH_REVIEW 读取 §§1–4、§5.1–5.2（文件第1–255行）；SOURCE_MAP 仅作关键词定位。GM 检索 complex frequency/passivity/Herglotz、频率导数，全文读 40780721899d6768；读取事实检索返回的 bac853bef83a2581、2abf707933a28273、80586ba8c9e84cbe 完整陈述。R019/C137/C136 此轮沿用用户与共享记录的准确范围，未冒称重读历史证明；不改 GM/SURVEY/控制文件。
- **[BLS]** Banjai–Lubich–Sayas, *Stable numerical coupling of exterior and interior problems for the wave equation*, Numer. Math. 129 (2015), 611–646，[DOI](https://doi.org/10.1007/s00211-014-0650-0)。真读 [Heriot-Watt peer-reviewed manuscript](https://pure.hw.ac.uk/ws/files/9937439/leapfrog.pdf) 内页2–7：§§2.1–2.2、§3完整定义与 Lemma 3.1证明、§§4.1–4.2与 Lemma 4.1证明；未读数值离散后半部。arXiv:1309.2649 当前仅 v1；这里采用机构库作者接受稿，不冒称排版出版PDF。保存 papers/Banjai_Lubich_Sayas_2015.pdf/.txt。
- **[DZ]** Dyatlov–Zworski, *Mathematical Theory of Scattering Resonances*，[作者公开PDF Version 1.0, 2022-08-19](https://math.mit.edu/~dyatlov/res/res_final.pdf)。真读 §4.1障碍定义（印页229），Theorem 4.4及证明（233–236），§4.4.1、Theorems 4.17–4.18及证明与障碍例（258–261），§4.4.3中4.23–4.26、障碍散射核推导（267–269）；另读 Theorem 3.43及证明（157–158）。3.43原陈述针对势散射，本文没有直接冒用其障碍范围；障碍的局部反射恒等式由已读4.25酉性、4.26亚纯表示及解析唯一性核对。未阅读全文或以其书中远场常数替代 FF4。保存 papers/Dyatlov_Zworski_res_final_20220819.pdf/.txt。
- **[GKMT]** Gesztesy–Kalton–Makarov–Tsekanovskii, *Some Applications of Operator-valued Herglotz Functions*, OTAA 123 (2001), 271–321，[出版版PDF](https://kaltonmemorial.missouri.edu/assets/docs/otaa2001b.pdf)。真读 §1定义、(1.1)–(1.4)表示（271–272），Lemma 4.13完整陈述和证明（303–304）；未读实现论主体。当前 arXiv:math/9802103仅 v1，按2001出版版位置引用。简单零点检验为独立手算逻辑核对，不声称该文证明原源零点定理。保存 papers/Gesztesy_Kalton_Makarov_Tsekanovskii_2001.pdf/.txt。
- **[Norris]** A. N. Norris, *Acoustic integrated extinction*, Proc. R. Soc. A 471 (2015), 20150008，[出版全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC4985038/)，[arXiv:1502.07366v1](https://arxiv.org/abs/1502.07366)。真读预印本§2、§3开头因果分解及§4(d)压力释放说明，并对照出版版(2.1)–(2.8)、(3.1)–(3.3)、(4.17)–(4.18)后段。其前向 \(S\) 不是本项目散射算子 \(S_j\)，未转用未核归一的正函数结论；未使用其一维数值例。保存 papers/1502.07366v1.pdf/.txt。
- **辅助定义核对，非承重引用。** Behrndt–Gesztesy–Nakamura, *Spectral shift functions and Dirichlet-to-Neumann maps*, [Math. Ann. 371 (2018), 1255–1300](https://pmc.ncbi.nlm.nih.gov/articles/PMC6407858/)。读 arXiv:1609.08292v1第12页定义、Example 3.2及(3.10)，出版网页§6球内外 DtN 的 \(H^{1/2}\to H^{-1/2}\) 定义。作者站出版PDF下载失败，未声称读过；仅预印本已存 papers/1609.08292v1.pdf/.txt。未转用其谱移主定理，也未将球切分结果当一般CB源估计。
- **检索边界。** Matlas“外域 DtN / complex wavenumber / operator-valued Herglotz”查询未返回直接相关定理，随后窄查上述原文及 forward scattering causality/sum rules。检查 arXiv版本记录；定向勘误搜索未发现改变本次已读声学段落的勘误，搜索命中的 Maxwell 更正不是 BLS 声学论文。没有穷尽文献的声明。仅下载和文本抽取，无数学程序、actor、fact_submit或对外发布。
