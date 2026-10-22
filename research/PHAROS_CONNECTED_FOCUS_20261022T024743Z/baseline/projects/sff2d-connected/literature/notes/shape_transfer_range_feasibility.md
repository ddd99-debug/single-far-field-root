# 完整实形状传递像：可行性审计

2026-10-21；sub2 有界 advisory follow-up。固定 PROBLEM.md、当前 GUIDANCE 不变。本件没有新事实、独立验收、工人或助手任务、数学计算、物理反例构造。以下新推导均为 **ADVICE／待工人独立审查**；历史完整原审查继续按原范围保留。

**判断：目前不能把“每个实际严格嵌套同数据对都有 \(\mathcal C\not\equiv0\)”交成一项已有机制支撑的证明任务。** R017 的完整法向像、限定秩二／等距结论与实际源响应没有裁决它；它们既没有证明 \(\mathcal C=0\)，也没有证明非零。非零是合理的横截性直觉，尚不是原量词下的结论。本次得到精确的实伴随边值问题和整核相位检验，并识别必须保留的自动余核；没有得到排除全部退化的新全源估计。**不建议再派工人重证形导数、复 Runge 或旧源像等价。**

**精确下游收益仍有限。** 若将来证明 \(\mathcal C\not\equiv0\)，就能否定“给每个邻近内壁形变都配一个同数据外壁”的 \(C^1\) section，并证明两个形导数像不发生所述包含。它不排除第二个孤立根，不排除更低维匹配族或仅连续的 section，不把一般非嵌套对化为嵌套对，因而**不是原唯一性问题的化归**。

## 1. 先核对 R017：没有一个已付结论等于本命题

共同对象为原固定 \(k,d,p=e^{ikd\cdot x}\) 的实际同数据对
\[
\overline D\subset\Omega,\qquad
A=\Omega\setminus\overline D,\quad
\Gamma=\partial D,\quad\Sigma=\partial\Omega.
\]
\(U=U_D\) 在整个 \(A\) 和其外侧有定义，\(U|_\Gamma=U|_\Sigma=0\)；\(q_D=\partial_{\nu_D}U\)、\(q_\Omega=\partial_{\nu_\Omega}U\)，法向均由材料指向流体。所有法向零点保留。

| 已付接口与精确范围 | 对本问题的实际含义 |
|---|---|
| R017/R016 的完整法向像：\(q_\Omega\in B_\Sigma(K_A\otimes\mathbb C)\)，内壁有相应 \(T_-\) 接口；任意完整重数，\(B_\Sigma\) 单射。 | 约束基点的实际总场与源。\(v_h\) 的内壁值是 \(-h q_D\)，一般不是零；即使 \(\mathcal C h=0\)，外壁值也一般不是零。不能将所有 \(v_h\) 塞进有限维 \(K_A\) 得到秩矛盾。 |
| 完整 \(m=2\) 时 \(q_{\mathbb R}=C_{\rm rank}\Psi\)，常数实可逆矩阵；\(m>2\) 时是 \(2\times m\) 秩二矩阵。 | \(C_{\rm rank}\) 不是这里的传递算子 \(\mathcal C\)。前者不限制后者的实函数像；不能任取实际两相位平面代替完整核。源零、共同正常零不因单射而消失。 |
| 共同反向等距迫使完整核至少四维；其他限定对称／character／winding 排除按原范围成立。 | 真几何等距生成可比较的实际场；一般 \(h\) 既不是等距，也不生成新的已知相等入射列。这没有排除无对称、任意重数下的 \(\mathcal C=0\)。 |
| R017 MAIN002 的完整平移与物理尺度响应；冻结源失谐失败。 | 保留实际源更新与完整两壁项。尺度端点的正投影只给原失谐响应的单零，不证明任意实外壁补偿都失败。一个孤立同数据根不给可任意微分的相等族。 |
| R013 MAIN002 §§2–7、独立 §9，实际 R1/R2 全链重建。 | 有限实际纤维、定向共同芽唯一性、包含极小而非最小成员全部保留。合法包围零环一旦存在，全部原源身份自动成立；重写这些身份不能排掉它。 |

这里说“R017 未排除 \(\mathcal C=0\)”只指现有命题未裁决，不是声称存在这样的实际同数据对。

已付共同平移核完整保留。对于常向量 \(a\)，
\[
h=a\cdot\nu_D,\quad
v_h=ik(d\cdot a)U-a\cdot\nabla U,\quad
v_h|_\Sigma=-(a\cdot\nu_\Omega)q_\Omega.
\]
因此这些方向属于 \(\ker\mathcal C\)。所问是非零算子，绝不是单射。本件没有使用 max3 尚未接受的原子多波候选或复造其模型。

## 2. 实际 Poisson 核与实伴随问题

**以下为 ADVICE 推导。** 令 \(G_D^+(x,y)\) 为完整 \(G_D\) 中的出射 Dirichlet Green 函数：
\[
(\Delta_y+k^2)G_D^+(x,y)=-\delta_x(y),\qquad
G_D^+(x,\cdot)|_\Gamma=0,\qquad
\Phi_k^{(2)}=\frac{i}{4}H_0^{(1)}.
\]
它是辅助数学解，不是新增测量；不假设 \(G_D^+=G_\Omega^+\)。外域 Dirichlet 唯一性不需要环域 \(A\) 非共振，恰允许这里任意完整本征重数。

设 \(P_D(x,y)=\partial_{\nu_D(y)}G_D^+(x,y)\)，\(x\in\Sigma,y\in\Gamma\)。用上述法向，出射 Dirichlet 解 \(w|_\Gamma=f\) 满足 \(w(x)=\int_\Gamma P_D(x,y)f(y)\,ds_y\)。故
\[
v_h(x)=-\int_\Gamma P_D(x,y)q_D(y)h(y)\,ds_y,
\]
\[
\mathcal C h(x)=-\int_\Gamma K(x,y)h(y)\,ds_y,\qquad
K(x,y)=\Im\{\overline{q_\Omega(x)}q_D(y)P_D(x,y)\}.
\tag{1}
\]
两完整壁正分离，核光滑。实试验函数的基本引理给出
\[
\mathcal C\equiv0\quad\Longleftrightarrow\quad
K\equiv0\ \text{on }\Sigma\times\Gamma.
\tag{2}
\]
没有把 \(h q_D\) 换成任意复控制。若找到一个 \(K(x_0,y_0)\ne0\)，在 \(y_0\) 邻域内取实光滑 bump 即得到真正形变见证，无须新入射。

互易性使用**双线性**的 \(G_D^+(x,y)=G_D^+(y,x)\)，不是 Hermitian 恒等式。对实 \(\psi\in C^\infty(\Sigma)\)，定义
\[
z_\psi(y)=\int_\Sigma G_D^+(x,y)\overline{q_\Omega(x)}\psi(x)\,ds_x .
\tag{3}
\]
它在内壁为零、无穷远出射，在 \(G_D\) 内满足
\[
(\Delta+k^2)z_\psi=-\overline{q_\Omega}\psi\,\delta_\Sigma .
\]
相对于实 \(L^2\) 配对，(1) 给出
\[
\mathcal C_{\mathbb R}^*\psi
=-\Im\{q_D\,\partial_{\nu_D}z_\psi|_\Gamma\}.
\tag{4}
\]
所以一个具体的全源输入是：**存在实 \(\psi\)，使这个整壁源层产生的内壁正常不处处与 \(\overline{q_D}\) 同实相位。** 这是明确的伴随边值问题；既不要求测得 Green 核，也不从同数据擅自推出其他入射列相等。

首个未付步骤在于
\[
z_\psi|_\Gamma=0,\qquad
\Im(q_D\partial_{\nu_D}z_\psi)=0
\tag{5}
\]
只给正常的一个实相位约束，**不**给零 Neumann 数据。不能直接用 Cauchy 唯一性令 \(z_\psi=0\)。除以 \(q_D\) 后称正常为实也没有改变这一点，还会丢源零点。对 (5) 的真正刚性／可控性定理，才是缺失输入。

## 3. 自动余核：全实稠密性不能照原样提出

**以下仍为 ADVICE，是已付双壁 Green 身份的线性使用，不计为新推进。** 对实际 \(U\) 与任意 \(v_h\)，完整 \(A\) 上 Green 配对给出
\[
\int_\Sigma\overline{q_\Omega}\,v_h\,ds
=\int_\Gamma\overline{q_D}\,v_h\,ds
=-\int_\Gamma h|q_D|^2\,ds .
\tag{6}
\]
因此
\[
\int_\Sigma\mathcal C h\,ds=0,\qquad
\mathcal C_{\mathbb R}^*1=0 .
\tag{7}
\]
伴随图中同一事实是 \(z_1=\overline U\,\mathbf1_A\)（在 \(G_D\) 中理解，外于 \(\Omega\) 为零），其内壁正常为 \(\overline{q_D}\)。这保留全部源与两壁符号，没有辐射矛盾。

所以 \(\{v_h|_\Sigma:h\text{ 实}\}\) 已落在
\[
\{f:\Im\int_\Sigma\overline{q_\Omega}f\,ds=0\}
\]
这个真闭实超平面内。其在完整复迹空间中的实稠密性为假；\(\mathcal C\) 的像也不在全部实 \(L^2(\Sigma)\) 中稠密。非零算子当然与 (7) 相容。

任意完整环域本征函数 \(\phi\) 还有
\[
\int_\Sigma v_h\,\partial_{\nu_\Omega}\phi\,ds
=-\int_\Gamma hq_D\,\partial_{\nu_D}\phi\,ds .
\tag{8}
\]
完整 \(K_A\) 的兼容关系都须保留，不可只留下两相位。这些仍是有限维矩关系，不是对 (4) 的点态刚性结论。

## 4. 什么新增输入才真的有用

以下均为**尚未证明的充分机制或检验接口**，不是已成立路线。

1. **局部实可控性。** 对某个 \(q_\Omega(x_0)\ne0\) 的点证明
   \[
   \{v_h(x_0):h\in C^\infty(\Gamma;\mathbb R)\}=\mathbb C.
   \tag{9}
   \]
   这足以给出 \(\mathcal C\ne0\)，远弱于任意整壁复控制。其双对偶失败条件是：存在 \(c\ne0\)，使 \(\Im\{\bar c q_D(y)P_D(x_0,y)\}=0\) 对全部 \(y\) 成立。普通复 Runge 未排除此实相位条件。(9) 不是必要条件：一个没有与 \(q_\Omega(x_0)\) 对齐的实一维像也够。
2. **实际核不能被行列相位变成实核。** 在非零开片上，(2) 意味着
   \[
   P_D(x,y)=\frac{q_\Omega(x)}{q_D(y)}R(x,y),\qquad R(x,y)\in\mathbb R .
   \tag{10}
   \]
   因而四点交比
   \[
   \frac{P_D(x_1,y_1)P_D(x_2,y_2)}
        {P_D(x_1,y_2)P_D(x_2,y_1)}
   \tag{11}
   \]
   在所用核值均非零时必须为实。若由完整出射 Green 算子的结构证明存在非实交比，就得到非零见证，甚至不用先求实际源。这是比所需更强的几何核性质，**本次没有证明其普遍成立**。源不在任何开弧恒零；若已有非实交比的开放见证，可在非零源点选取。全局定义 (1)–(4) 始终没有除去零点。
3. **实伴随刚性。** 对 (3)–(5) 给出不能容纳全部实 \(\psi\) 的结论。例如正确处理所有源零与完整共振核的有限维余核定理会足够；它必须容许常数 \(1\) 这个已知余核。正分离传递在普通 Sobolev 尺度无限光滑，不能称它为椭圆 Fredholm 算子而免费取得此结论。

严格的反向裁决同样明确：否定普遍非零断言，需要在原量词下的实际同数据对上证明完整 (2)，或证明原假设自动推出 (2)。抽象 reciprocal/unitary 模型、局部双壁本征场、有限模态配相、C093 的局部输入 section 都不是这样的裁决。本件没有进行被禁止的实际反例构造。

**检索到的文献没有支付以上输入。**

- Kirsch 1993 Theorem 2.1 给真实实形变场及边值 \(-h q_D\)，不是 (9) 或 (4) 的余核分类；紧性与单射不产生自然有界逆。维数声明为 \(N=2,3\)，主证明明确写 \(N=3\)，既有二维重建 caveat 保留。[原论文](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)
- Salo–Shahgholian Proposition 3.4：在补集连通的有界 \(C^0\) 域上，可用全空间 Helmholtz 解作 \(H^{1,p}\) 逼近，实目标可取实逼近。证明用所有光滑 Herglotz 密度、出射势、Rellich 和连通性。本题控制却是固定复杂相位的 \(h q_D\)；取共轭交换出射与入射，文献的“取实部”不能移植。完整环域／环形 collar 也不能默认满足补集连通条件。[2106.15154v1](https://arxiv.org/abs/2106.15154v1)
- Kress 的 Sapporo tutorial §3 与 Sini–Thành 2011 报告命中的 dense-range 文字针对形导数的**远场** \(L^2\) 像，没有证明本题整壁实相位控制。前者用三维星形参数展示，后者用二维星形 \(C^3\) 参数且整体研究多频算法。本件不把未展开的断言升为实控制定理。即使某版本已证明远场实稠密，远场到 \(\Sigma\) 的逆延拓不连续，也不能将它移成 (9) 或整壁稠密性；(7) 是明确反压力。[Kress 原稿](https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf)、[RICAM 2011-28](https://www.ricam.oeaw.ac.at/files/reports/11/rep11-28.pdf)

没有假设未知实际入射族有角向光滑性。Runge 文献的光滑密度是它自己的可自由选择输入，不是原单位平面波或 max3 原子核候选的替代。

## 5. 一个真正不同的再访机制及其未付步骤

值得再看的具体机制是 **完整出射 DtN 的虚部正性与跨壁实相位乘子能否相容**。它不同于截取两实相位、冻结源 detuning 和原子入射维数计数，不添加已测数据。

对实际 \(\Omega\) 的出射 DtN \(\Lambda_\Omega^+\) 和边值 \(f\)，当前二维规范给出
\[
\Im\int_\Sigma\overline f\,\Lambda_\Omega^+f\,ds
=k\|F_f^{(2)}\|_{L^2(S^1)}^2>0\quad(f\ne0).
\tag{12}
\]
但 (10) 只规定两壁 Dirichlet 相位，没有规定 \(\Lambda_\Omega^+(q_\Omega a)\) 的相位。壳层正常与全部源反馈仍可承受 (12)。因此**单用正性没有矛盾**，更不能把非自伴的跨壁 Poisson 核当作点态正核。

可能的新工作是：由完整 Calderón／DtN 传播结构的高切向频率部分排除 (10)，再用完整辐射项排掉剩余退化。首个未付步骤是把两张正分离壁之间的光滑传递，与同壁主符号及全部辐射余项联系起来；只读出同壁 \(|\xi|\) 主符号不能控制整个离壁核。一般内壁仅 \(C^\infty\)，也不能预设复 collar 的统一解析宽度。

**这只是不同的再访方向，尚非可派出的 worker 命题。** 本次没有导出非零主项、不可补偿量或可用估计，故不建议为它常驻或新开证明工人。若 main 要回到直接排除孤立根，应保留现有 M/W 完整源问题及其现任分工，不把本审计当成已找到第三条唯一性路线。

## 6. 单个完整平面源边界究竟加在哪里

该限制在本件具体进入两处：\(\Gamma\) 承载全部内材料源，因而 \(v_h\) 是零新增入射的完整 \(G_D\) 出射解；\(\Sigma\) 严格包围全部支撑，其外侧没有遗漏实体，全部 Dirichlet 迹可交给一个外域 DtN。两整壁正分离，才有 (1) 的光滑传递。

C093–C095 已审正面机制全部保留：一般局部解析输入 section、有限实几何控制、实际远材料响应、联合反馈／度数、全紧尾及最终完整源。其 section 同时调整局部输入、两壁和两个实控制，**不承诺任意指定内壁 \(h\) 均有外壁匹配**；故它与 \(\mathcal C\ne0\) 也可能完全相容。

历史完整材料为 \(A_0\cup C_{\rm far}\) 与 \(B_0\cup C_{\rm far}\)。公共远材料在中央包围壁外，两完整边界共享 \(\partial C_{\rm far}\)，并非全支撑严格嵌套。中央局部响应不能作为“仅 \(\partial A_0\) 有源、中央 \(\partial B_0\) 外纯出射且无其他实体”的传递；若改用完整边界，须保留远壁响应，并失去当前两完整壁正分离的结构。不能由固定全局平面波排除它已实现的局部可调照射。

**目前还没有一步利用二维单 Jordan 壁推出 (9)、(10) 的不可能性或 (4) 的有限维余核。** Green 配对本身并非二维专属。全支撑／严格嵌套是适用性限制，尚不是已经工作的排除机制；不得把三维反例导入二维，也不得以其存在裁决本二维算子。

## 7. 交付边界

若 \(C^1\) section \(S\) 真满足 \(F_{\Omega_{S(h)}}=F_{D_h}\) 对所有小实 \(h\)，Rellich 与形导数给
\[
v_h|_\Sigma+q_\Omega\,DS(0)h=0.
\tag{13}
\]
所以非零 \(\mathcal C\) 会否定它。逆向不成立：\(\mathcal C=0\) 在 \(q_\Omega=0\) 处没有约束 \(v_h\)，也不支付商的光滑整除、有界控制、非线性 section 或全局提升。R013 的有限纤维没有生成 (13) 所需的全邻域族。

本次新增的是 (1)–(5) 的精确实控制审计、(7) 的不可忽略余核和 (9)–(12) 的机制分界，均为 advisory。没有缩小一般唯一性核心缺口，没有新 fact_id。

## 8. 阅读账本

令 H 为 materials/rethlas-history-20261021/，R17 为其 snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/。固定 Git 对象均在本项目供应的 H/repository.git，没有访问其他项目。历史全文阅读已在既有账本保存；本轮不为注册而重读、重证或重判。

| 来源／版本 | 本次用途与读取边界 |
|---|---|
| PROBLEM.md、expert_guidance/GUIDANCE.md | 本次全文，含 12:02UTC 扩容和历史信任条款。扩容不授权本 helper 派生角色。OPERATOR.md 读取当前中文偏好／授权头部，长历史输出截断，不声称全文。 |
| literature/notes/isofield_global_architecture.md §5 及其 _reading.md | 本次重读探针与旧阅读账本。R013@1a841a0ca7cee92917f34a6644e4f88534e65fd4 的 MAIN002、实际 R1/R2 全重建已在上一任务完整读完，本次不再展开。MAIN002 SHA256 7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56；原精确路径及审查绑定保留在旧账本 B。 |
| literature/notes/history_r017_interfaces.md L3–L5、L8、L11–L12、§§3–4 | 本次定向核对。R17 results/frozen/R_001/R001/PERSONAL_DERIVATION.md §§1–3、5；固定根 a3331d9111f12cbdccee1ec8171929016b26866d，SHA256 41c3a4ecd6c7fea1d287fa9f62128f2a0d9f11444f1470c84df839be1c8d0991。这些原段先前已全文读，本次仅检索标题定位，没有重复重建。 |
| R016@43412bc6f74a28d98507c17b6289978d88bbb53f: research/CB2D_UNIQUENESS/rounds/R016/results/frozen/R_002/R002/TARGETED_REVIEW_002.md §3 | 沿用旧账本中实际已读的外源像／拼接 H1 范围，没有把整个 R017 作者稿升为接受。 |
| R17 results/COORDINATOR_ANTIPODAL_SCREEN_001.md 及 results/frozen/R_002/R002/TARGETED_REVIEW.md | 沿用已完整审读的反向共同等距限定结论；哈希分别 e2154d805f8a88eee7b431729291177a4fc08f65afc1c9c35e1fb706c7fd4754、4cdac084487e6e1453fbc8faf74dfc86a6a5edf61b8a5da99929303504ed8e1b。不重复原子构造。 |
| R17 results/frozen/MAIN_002/MAIN002/PERSONAL_DERIVATION.md §§3–5；实际 results/frozen/R_003/R003/CHALLENGE.md、REVIEW_MATRIX.md | 既有完整阅读及 H1 审查按旧账本保留；本次仅标题定位与接口复核。MAIN002 SHA256 d8fcdf24784aba07bb807bbe6d85d52ddcd8edb541807f97d4f0455ff7edb666。不将后续作者附录或新离根展开算作此前 PASS。 |
| phase_current_architecture_audit.md；Kirsch 本地 .txt 360–425 | 审计全文重读，Kirsch 原文只局部核对已读 remarks／Lemma 2.2；原 Thm 2.1、Thm 4.1 的旧读段和二维 caveat 沿用旧账本 C3，不重做形可微性。 |
| c093_c095_positive_interfaces.md 及 _reading.md | 本次复核 SECTION、完整实更新、真实远源与支持几何段。沿用已完成的 R019 全文及四份实际审查阅读；R019 最小修订 SHA256 cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff。本次未重读／裁决全套原件；C095 高阶范数勘误保持。 |

采用 prior-work 的窄检索／原文适用性部分，未启动全项目 survey 或任何角色。gm_search 返回工具错误，未将它说成无历史结果；随后用现存精确账本。arXiv theorem 搜索成功但返回不相关 Maxwell／弹性结果，不构成缺口不存在的证据。公开检索只发送一般数学词，没有上传私有材料，没有重查覆盖空间／proper degree 文献。

| 新读原文 | 精确版本、读段、保存与限制 |
|---|---|
| Kress, Uniqueness and numerical methods in inverse obstacle scattering | 作者站 kress-sapporo1.pdf，本次保存为 literature/papers/kress-sapporo-inverse-obstacle.pdf/.txt；SHA256 3c89e0604d81dc0aab9dc0aff1b47141b6b5d9e3b2c7d7f675b4e908aec06925。文本 20–80、345–415及引用定位；核对 §3 实形状参数、三维公式与远场 dense-range 说法，未声称证明整壁实相位控制。封面 OCR 不可读，不凭抓取日期断言出版年。 |
| Sini–Thành, Inverse acoustic obstacle scattering problems using multifrequency measurements | RICAM Report 2011-28，正文日期 2011-10-13；literature/papers/sini-thanh-ricam-2011-28.pdf/.txt；SHA256 b01a9596d2c76bce6191ba6489ed8f13f990f349e921c3989a0825a740115f5c。文本 1–75、160–225、250–320及引用定位。只审计检索命中的适用范围，不作为承重密度／凸性定理，没有审查整套算法或声称所有版本已验证。 |
| Salo–Shahgholian, Free boundary methods and non-scattering phenomena | arXiv 2106.15154v1（2021-06-29，本次 abs 页只列此版）；literature/papers/2106.15154v1.pdf/.txt；SHA256 cb7691ac6c83a8f356d3bf9ffa356779c023a7396dc06c55b150ae55c3fd70fe。本地文本 527–547、572–670，完整 Prop.3.4 证明；另通过 web 读作者 Sep15 修订 PDF pp.12–14 对应命题／证明，不声称两版本字节相同。正式版下载两站返回 500/503，作者站 curl TLS 失败；作者修订 web 文本可读，arXiv 下载成功。没有使用该文穿透介质的存在构造。 |

下载、PDF 文本提取、定位和来源哈希只是阅读保全，没有运行数值／符号数学或证书。所有已审历史文件保持原样；本件不改 ROUTES.md、共享记忆、事实图或其他角色任务。
