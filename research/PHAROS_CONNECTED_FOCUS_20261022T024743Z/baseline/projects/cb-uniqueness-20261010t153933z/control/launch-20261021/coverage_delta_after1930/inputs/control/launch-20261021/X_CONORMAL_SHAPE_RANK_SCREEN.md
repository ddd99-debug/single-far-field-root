**原完整壁 conormal 零点的实形状秩：非局部接口筛查**

2026-10-21 UTC／2026-10-22 香港时间；既有 sub57；execution_backend: PHAROS；**ADVICE_ONLY，未提交验证**。执行 `tasks/launch-20261021/helper_x_conormal_shape_rank_screen.md`。本卡不改路线、分配、Goal 或任何已接受陈述。

**结论：没有找到已经审查通过的“原 CB 壁 conormal 形状评价满秩”定理；但本次识别出一个有独立输入的、值得一次 worker 核验的具体接口。** 正确映射在零点处是

\[
\mathcal T_{D,y_0}h=-[\Lambda_D(hq_D)](y_0),\qquad h\in C^\infty(\Gamma_D;\mathbb R).
\tag{1}
\]

其全壁对偶障碍是实际 \(q_D\) 与 **DtN 核行**的定相位乘积条件。`2c98210dc59fde04` 的相位／非平坦性不能单独排除该条件。新接点是：观察点就在同一原壁上，核行有三维 \(|z|^{-3}\) 的实奇性；完整出射辐射配对有望把它的虚部确认为光滑核，并给出严格正的对角值。两者与已接受的有限阶非平坦性之间出现一个明确的奇偶冲突。下文只列精确候选和短的条件检验，**没有把这一组合登记为已证 rank 2，更没有推出泛型性、开稠密唯一性或一般 CB**。

这与旧外域点值问题不同，也与 near-C046 稳定性、A1／传播链、实际源沿形变非返回不同。本卡推荐的 worker 问题数为 **1 个完整的定向核验**，不是重新索要一个无输入的普适 rank 定理；本卡没有实际派单。

**固定的物理对象和拉回。** 固定原 \(k>0,d\in S^2\)、系数一的 \(p=e^{ikd\cdot x}\)，以及一个完整合法 CB 障碍 \(D\)。记 \(\Gamma=\partial D\)、\(G=\mathbb R^3\setminus\overline D\)，\(\nu\) 从材料指向外域，\(U=p+s\)、\(q=\partial_\nu U\)，并选 \(y_0\in\Gamma\) 满足 \(q(y_0)=0\)。没有竞争体的解析性、大小或响应范数前件。

对任意实光滑 \(h\)，用完整壁的 tubular collar 将 \(h\nu\) 延为紧支撑光滑 ambient 向量场；取小实 \(t\) 的微分同胚 \(\Phi_t\)，在壁上 \(\Phi_t(y)=y+t h(y)\nu(y)\)。令 \(D_t=\Phi_t(D)\)，各 \(U_t\) 都使用同一个物理坐标中的原 \(p\)。小形变保持原嵌入类型和全部 CB 条件。明确采用**标量、材料点拉回**

\[
\widetilde q_t(y)=\nu_t(\Phi_t(y))\cdot\nabla U_t(\Phi_t(y)).
\tag{2}
\]

\(\mathcal P_D\) 是整个 \(G\) 的出射 Dirichlet 解算子，\(\Lambda_D=\partial_\nu\mathcal P_D\) 是完整壁上的标量 DtN。它们是固定几何的数学算子，不是从一个入射列推得的额外测量。特别地，原密度始终为
\(q=\partial_\nu p-\Lambda_D(p|_\Gamma)\)。

Kirsch 的完整原壁形状导数接口给出出射 Eulerian 导数

\[
v_h=U'_D[h]=-\mathcal P_D(hq),\quad
(\Delta+k^2)v_h=0\text{ in }G,\quad v_h|_\Gamma=-hq.
\tag{3}
\]

在光滑层次，(2) 的微分保留三个形状项：

\[
\dot{\widetilde q}
=\partial_\nu v_h+h\partial_{\nu\nu}U
  -\nabla_\Gamma h\cdot\nabla_\Gamma U
=-\Lambda_D(hq)-Hhq,
\quad H=\operatorname{div}_\Gamma\nu.
\tag{4}
\]

这里使用零 Dirichlet 迹，所以 \(\nabla_\Gamma U=0\)、\(\partial_{\nu\nu}U=-Hq\)。因而在 \(y_0\) 曲率项消失，得到 (1)。这是当前接口推导，不冒称已有文献陈述了同一完整算子范数定理。已存 [实际源演化卡](../../literature/notes/N_actual_shape_source_evolution_20261021.md) 和原始 [Escapil-Inchauspé–Jerez-Hanckes，Theorem 13，(20)、(26)](https://arxiv.org/abs/2011.10344v1) 的标量边界公式支持这一步的来源；一般切向速度和极限 Sobolev 强度均未移入本卡。

若改拉回源密度 \(J_t\widetilde q_t\)，\(\dot J_0=Hh\) 抵消 (4) 的曲率项；在本零点两种评价仍相同。若改用含 \(V_\tau\) 的材料标记，另有 \(V_\tau\cdot\nabla_\Gamma q\)，本卡不混用。固定原 \(p\) 意味着没有另加 \(q_D[\dot p]\)；乘法顺序是 \(\Lambda_D(hq)\)，不能换成 \(h\Lambda_Dq\)。

**精确对偶障碍必须包括对角分布。** 用复双线性分布配对定义

\[
K_{y_0}=\Lambda_D^{\mathrm t}\delta_{y_0},\qquad
\langle K_{y_0},f\rangle=[\Lambda_Df](y_0).
\]

则有限维实对偶给出准确等价

\[
\operatorname{rank}_{\mathbb R}\mathcal T_{D,y_0}<2
\iff
\exists\beta\in\mathbb R:\quad
\operatorname{Im}\big(e^{-i\beta}qK_{y_0}\big)=0
\quad\text{in }\mathcal D'(\Gamma;\mathbb R).
\tag{5}
\]

这使用整个允许速度空间，未把 \(hq\) 换成自由复密度，也未除以 \(q\)。设出射 Dirichlet Green 核满足 \((\Delta_x+k^2)G_D(x,z)=-\delta_z\)，则离开 \(z=y_0\) 后

\[
K(y_0,z)=\partial_{\nu_{y_0}}\partial_{\nu_z}G_D(y_0,z).
\tag{6}
\]

(5) 因此要求 \(\operatorname{Im}(e^{-i\beta}q(z)K(y_0,z))=0\) 在所有 \(z\ne y_0\) 成立；这个离对角条件只是必要条件，不能无证明地当作 (5) 的充分条件。\(q(y_0)=0\) 不会自动消掉所有可能的对角分布项，例如乘上 \(q\) 的 delta 导数仍可能留下 \(\nabla q(y_0)\)。

下面的候选策略只使用实 \(h\in C_c^\infty(\Sigma\setminus\{y_0\})\)，其中 \(\Sigma\) 是含 \(y_0\) 的原壁小邻域，每个 \(h\) 的支撑与 \(y_0\) 有正距。于是核积分普通且完整，形变在观察点附近恒等。若这些方向已满秩，(1) 自然满秩；若不满秩，则同一个 \(\beta\) 必须满足整个穿孔邻域的乘积恒等式。这不是删掉对角项求等价，而是寻找足以排除全对偶障碍的子空间。

**历史已付与尚欠的准确区别。**

| 来源 | 已付内容 | 没有支付的当前步骤 |
|---|---|---|
| [C054 形状秩卡](C054_FIXED_INCIDENT_SHAPE_RANK_SCOPE.md)，原 P §§1–3 | 完整出射逆、双线性 Green 互易、混合互易；每个壁点的 Poisson 场 \(P_{y_0}(x)=\partial_{\nu_{y_0}}G_D(x,y_0)\) 非零且远场非零；流体开集中心上的 \(U_D(z;p)P_{y_0}(z)\) 实张成二维。 | 自由中心变量与真实旧壁速度不同；原 rank 证明不直接证明 (1)。不过“每个壁点的 Poisson 场确实辐射”是下方新接点的具体正面来源。 |
| 同 C054 P §§4–7；[剩余范围卡](C054_REMAINING_STABILITY_SCOPE.md) | 在已添加分离小球的正半径障碍上，真实半径 shape 控制满秩；已获得的除距离场内部／边界双横截性具有强拓扑开放性。 | 新增球壁不是原 CB 壁速度；开放性不制造原体的横截前件。二者均不重做，也不抹掉其已有正面信用。 |
| C125/T030 candidate002，S1–4／P §§5–8 | 完整实际差场支撑含两整壁且连通；零体源交换子的实 cutoff 只能是常数。 | \(v_h\) 是完整出射问题，既不承诺紧支撑，也不承诺保持第二壁或同远场；C125 的紧支撑差场／零交换子假设不存在。它不禁止点值形状满秩，也不给该秩。 |
| `ccec61f8b1a236b2` 第4、6项 | 真实 \(q\) 加权控制在 backscatter 满秩、在外域开稠密点满秩；光滑零壁乘积的首 collar 缺陷。 | 外域点 \(x\) 的 Poisson 核行在控制壁上光滑，不保证每个目标点满秩。当前目标是原壁法向评价，(6) 在目标处奇异，不能沿用旧结论的范围或旧“只剩同一缺口”的判断。 |
| `2c98210dc59fde04` 第1、3项 | 每个原壁点的实际 \(q\) 有有限非零 Taylor jet；所有相位投影亦非平坦；固定相位线不能占正壁面积。 | 不能仅由 \(q\) 不定相位推出 \(qK_{y_0}\) 不定相位，核的相位可能补偿 \(q\)。下方只消费其有限非零 jet，另需核的结构。 |
| `edce6d1507222d53` 第1项 | 任意两个完整出射 Dirichlet 场的全壁 Green／全 FF4 辐射配对，含精确 \(k/(16\pi^2)\) 归一化。 | 光滑数据的配对不是未经解释的 delta 数据定理。须结合完整远场核的光滑性，落实虚部核及其对角值。 |

因此“全局相位禁止能否排除 (5)”的答案是：**单独不能；当前已验结果也未直接声称能。** 本次没有从 scalar energy、正生成元或 C125 的实 cutoff 正性导出秩。

**一个具体、尚未门控的核接口。** 以下两条应作为同一 worker probe 的承重输入核验，不作为本报告新 fact。它们都关于同一完整原 \(D\) 的真实出射核。

在 \(y_0\) 取正交切平面光滑坐标 \(z\in\mathbb R^2\)，用物理面积定义核。写 \(K(y_0,z)=A(z)+iB(z)\)。候选的准确局部输入是

\[
 A(z)=\frac{1}{2\pi}|z|^{-3}(1+o(1)),\qquad z\to0,\ z\ne0.
\tag{K1}
\]

\[
B\text{ 光滑延至 }0,\qquad
B(0)=\frac{k}{16\pi^2}\int_{S^2}|Q(\omega,y_0)|^2\,d\omega>0.\tag{K2}
\]

K1 要求方向上一致的离对角渐近，不能只写一个主符号就认为已经证明了它；曲率、剩余符号、完整外域修正均需进入正确的余项。其拟用依据是完整出射 DtN 的局部椭圆参数构造，按本法向主部为 \(-|D_z|\)，离对角核的系数拟为正 \(1/(2\pi)\)。本次没有阅读全文核验一个现成定理恰好给出这里全部边界核结论，故 K1 明确留给 worker。

K2 的 \(Q\) 是 \(P_y=\partial_{\nu_y}G_D(\cdot,y)\) 的 **FF4** 远场：
\(P_y(r\omega)=e^{ikr}Q(\omega,y)/(4\pi r)+O(r^{-2})\)。C054 P(1) 的归一化换算给 \(Q(\omega,y)=q_D(y;-\omega)\)，其 §2 已证明 \(Q(\cdot,y)\not\equiv0\)。这里所有方向仅是证明核恒等式的数学测试，不是原问题新增入射数据。

更完整的拟用核等式是

\[
\operatorname{Im}_{\mathrm{entry}}K(y,z)
=\frac{k}{16\pi^2}\int_{S^2}
       \overline{Q(\omega,y)}Q(\omega,z)\,d\omega.
\tag{7}
\]

需要核验的具体桥是：先用已接受 `edce6d1507222d53` 第1项对任意光滑 Dirichlet 数据得到
\((\Lambda_D-\Lambda_D^*)/(2i)=k\mathcal A_D^*\mathcal A_D/(16\pi^2)\)，其中 \(\mathcal A_D\) 取完整 FF4；再用双线性互易把 Hermitian 虚部识别为逐项虚部，用 \(Q\) 的完整壁光滑性落实 (7) 及对角极限。右端因互易而应为实对称核；不能混用转置、伴随和共轭。**严格正对角值不是“非负算子所以每点严格正”的跳步**：还必须用 C054 的每点 Poisson 非零／Rellich 论证。无需内部 Dirichlet 单层可逆或删去共振频率。

这正是主符号之外的独立非局部输入。K1 单独无从规定虚部；一般 Green 核实秩单独也没有 (7)。另一方面，(7) 不要求原 \(q_D[p](y_0)\ne0\)：它使用 Poisson 场的所有数学角向系数，原物理源仍可在 \(y_0\) 为零。

**为何值得 probe：短的条件有限阶 Taylor 检验。** 以下仅解释 K1–K2 为什么会真正削减 rank 问题，而不只重述它。假定 K1–K2 已在完整原壁获得，且 (5) 成立。写 \(e^{-i\beta}q=a+ib\)，\(a,b\) 为实光滑函数。离对角条件为

\[
A(z)b(z)+B(z)a(z)=0.
\tag{8}
\]

令 \(m\) 为 \(q\) 在 \(y_0\) 的首非零 Taylor 次数；由 `2c982` 有限，且本任务 \(m\ge1\)。K1–K2 使 \(b=O(|z|^{m+3})\)，故 \(a\) 的首项是非零实齐次多项式 \(a_m\)。将 (8) 在 \(z=r\omega\) 上除以 \(r^m\) 取极限，应得

\[
\frac1{2\pi}b_{m+3}(\omega)+B(0)a_m(\omega)=0,
\qquad \omega\in S^1.
\tag{9}
\]

\(a_m\) 与 \(b_{m+3}\) 的对跖奇偶性相反，因为次数相差三。对 \(\omega\) 和 \(-\omega\) 比较，(9) 与 \(B(0)>0\)、\(a_m\not\equiv0\) 冲突。这里只需有限 Taylor 阶，不要求原壁或 \(q\) 解析，不需要令 \(q\) 在穿孔邻域处处非零，也不要求沿零集选连续相位。

这个检验没有把任意光滑远处核当成 (6)。它依赖观察点正好处于原壁上所产生的奇性及**完整辐射**虚部。二维物理空间的对应壁核首阶是 \(|s|^{-2}\)，此“相差三”的奇偶步骤不能照搬；本卡不向二维项目移交一个已付 rank 结论。

**建议给 worker 的唯一完整问题与停止条件。** 在固定原 \(k,d,p,D,y_0\) 下，核验 (2)–(7) 的标量拉回、法向／FF4 常数、完整核分布和边界正则性；随后判断 (8)–(9) 是否确实证明 (1) 在真实实速度空间满秩。可以优先使用含 \(y_0\) 的穿孔小壁片支撑，避免把 hypersingular 核写成不收敛的普通全壁积分。若失败，须指出 K1、K2、有限阶比较或拉回中的具体失败项，不再返回“需要实际源 rank”这一同义目标。所有背景材料、完整自身流体和全部出射模保留；不做数学计算、加球、连接／新增材料或同数据路径。

可信性依据是三个已明确分开的输入：C054 每点 Poisson 辐射非零，`edce6` 的完整光滑数据辐射配对，`2c982` 的实际有限非零 jet。新待核部分是它们与奇异核的准确衔接。短的条件检验表明这不是旧光滑 cross-wall 乘积障碍的原样重派。它仍是未验证的架构候选；本卡没有构造 \(h_1,h_2\)、完成整份核定理或宣布参数满射。

**对 X 的准确出口。** 已接受 `e069ec44db95bf21` 使任一 matched exposed X 圈包含于已知体的 \(q_D^{-1}(0)\)。所以对一个**独立满足**“该零集不含光滑闭圈”的固定已知体，X 已有直接消费者；空间映射 \(q_D:\Gamma_D\to\mathbb R^2\) 在零处横截是一个足够强的条件，其零集在紧二维壁上离散。形状参数导数满秩并不说当前 \(q_D\) 的空间导数满秩，更不说原同数据对可沿保数据形变进入好类。任何未来参数横截／正则性及拓扑论证须单独完成。本卡不开展它们，不断言泛型 X 排除，更不处理严格 N 或一般 CB。

**实际来源与读取范围。**

- 当前 task、PROBLEM、OPERATOR 已读；GUIDANCE、ROUTES、最新 19:29 checkpoint 按本 X 接口定向读，较大批量输出有截断，不记作整体宏审计。原 task packet 的 RESEARCH_REVIEW L1–55、SOURCE_MAP L1–45 及 C125 定位字段已核；未重读整个任务包。
- C054 两张完整来源卡已读；另从固定本项目镜像 `materials/rethlas-history-20261021/repository.git`、commit `5afeef3da02a27edf671e3b35f90083fd504ec03` 重开 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/native_phase_044/P.md` L1–38，完整覆盖 §§1–3，尤其 §2 的每点 Poisson 非零证明。本次没有重读 C054 原审，原审身份沿用完成卡的准确绑定，不能把卡阅读算作本人原审全文阅读。
- C125 的机制卡为 `stages/20261011T061631Z/results/helpers/TRANSFER_MECHANISMS.md`；本次读其四源比较、shape/相位障碍、来源与范围段。另直接读项目保存的 `continuation_125/CB_NEXT_03/topology_T030/candidate002/` 的 S、P 全125行、DEPENDENCIES、REVISION_FROM001；P 与上述固定 Git 提交的对应字节 SHA256 都是 `61ccb38fbad8984ea548c3054be6674954f89b387d3bdb30a861a2d8e0796738`。另读固定 `READ_SCOPE_AND_BINDING_002.md`；没有重读其 C033 完整依赖或两份原审。当前有限阶承重来源是本项目 `2c982`，不是未读的 C125 依赖。
- `e069` 的完整 statement 已由绑定 `fact_get` 回读；`2c982` statement，尤其第1–3项，已回读。其 proof 曾返回但显示有截断，本卡不记全文审读。`edce6` 的假设和第1项由 `fact_get` 定向完整读；`ccec` 第4、6项及范围由 `fact_search` 返回原 statement 核对。旧候选页眉不改变事实图身份。本次没有新 gate 或 fact_id。
- 完整阅读实际 shape 源卡、Kirsch 接口卡、已有固定平面横截文献卡；本次原始论文只重开已有 `literature/papers/2011.10344v1.txt` L550–605（Theorem 13 及其证明），不冒称重读 Kirsch 全文。Kirsch 归属见 [期刊原文](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)，Theorem 2.1/(2.5)；已有全文阅读覆盖由完成卡记录。
- 两轮窄公共检索针对 Dirichlet Green 辐射恒等式、DtN 虚部／核奇性及 fixed-plane shape rank；未定位并完整读到一个直接涵盖 (1) 的已发表定理。没有把无关命中或搜索摘要用作数学依据，不声称文献不存在此定理。K1–K2 的新组合仍明确待核。
- 真实 Pharos CLI 可用；部署 commit `aa0b72e4a7211311a3156ef7d993cd3be9f57445`。当前任务 SHA256 `e34d2d554eb7623ccc471c6aa4f62daad598a5fe2721ef915ac572d14f1914a1`。只新增本报告；未启动 actor、调用 gate／Goal、数学计算、读取私有 worker memory、编辑根路线／事实图／GM、改变模型账户或对外发布。

有界任务完成。新交付是上述一个具体、带核条件和反检验步骤的 **ADVICE_ONLY** 接口；rank 2 及其任何泛型消费者均未记作已接受结果。
