**C054：同一单位入射下的真实形状导数与点态实秩范围**

2026-10-21；sub55；execution_backend: PHAROS；ADVICE_ONLY。执行 `tasks/launch-20261021/helper_c054_fixed_incident_shape_rank.md` 的有界历史来源任务。固定任意先定的 \(k>0,d\in S^2\)、\(p=e^{ikd\cdot x}\)、完整自身外域及 FF4。本文是原文范围核对，不是新证明或本项目原生接受。

**结论有一个必须保留的正面例外：C054 的已审证明确实给出真实 shape 导数的点态实秩二，但在已经添加有限分离小球、半径严格为正的历史障碍 \(D_a\) 上；控制速度支撑在新增球壁。它没有给任意原 CB 障碍 \(D\) 的整壁或指定旧壁片上 \(h\mapsto-\mathcal P_D(hq_D[p])(x)\) 的实秩二。** 因而不能说 C054 只有自由核秩、没有物理控制；也不能把其物理半径控制移交给原 \(D\) 的法向速度。

本次新增的来源识别是：补读原 P §§4–7 和相应原审查后，可以把“零半径处的加球导数”与“正半径障碍上的普通实形状导数”准确分开。前次只读 P §§1–3，尚未在阅读账中落实这一正面接口。本次没有发现需撤回 C054 原 (A)–(C) 的疑点，没有得到新的 CB 参考类或一般唯一性。

固定历史来源为本项目镜像 `materials/rethlas-history-20261021/repository.git`，commit `5afeef3da02a27edf671e3b35f90083fd504ec03`。以下历史相对路径均以

`H = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_054/phase044/`

为根；P/S 指 `H/native_phase_044/P.md`、`S.md`。末尾给出实际 Git blob、SHA256 和阅读范围。

先把控制对象固定。令法向 \(\nu\) 从材料指向外域，

\[
q_D[p]=\partial_\nu U_D
=\partial_\nu p-\Lambda_D(p|_{\Gamma_D}),\qquad
\Pi_D(x,y)=\partial_{\nu_y}G_D(x,y).
\]

这里 \(G_D\) 满足 \((\Delta+k^2)G_D=-\delta\)，并在完整原壁为零；\(\mathcal P_D\) 是完整自身外域的出射 Dirichlet 解算子。按此法向约定，\(\mathcal P_D f(x)=\int_{\Gamma_D}\Pi_D(x,y)f(y)\,dS_y\)。在 \(x\in G_D\) 固定、实际壁作小形变时，已有 Kirsch 接口给

\[
\mathcal T_{D,x,\Sigma}h
=U'_D[h](x)
=-\int_\Sigma h(y)q_D[p](y)\Pi_D(x,y)\,dS_y,
\quad h\in C_c^\infty(\Sigma;\mathbb R).
\tag{1}
\]

整壁情形取 \(h\in C^\infty(\Gamma_D;\mathbb R)\)。即使 \(h\) 支撑在片上，解算子和 \(q_D[p]\) 仍来自整壁、整个真实自身外域。同一个固定 \(p\) 决定全部 \(q\)，没有自由密度或额外入射。形状可微性本身沿用已完成的 [实际源演化阅读](../../literature/notes/N_actual_shape_source_evolution_20261021.md) 与 [Kirsch 接口卡](../../literature/notes/Kirsch_1993_shape_interface_20261021.md)，本次不重证。

| 原文对象 | 实际控制与量词 | 与 (1) 的关系 |
|---|---|---|
| P §1 固定域源／Dirichlet 解算子 | 任意光滑边界迹、紧支撑内部源的完整出射求解；是数学测试空间 | 解算子存在不表示实际 \(hq_D[p]\) 覆盖该测试空间。 |
| P §2，L19–27 | 对每个旧壁点 \(y\)，\(P_y(z)=\partial_{\nu_x}G_D(y,z)\) 在外域源变量 \(z\) 上不恒为零 | 原证明专门容许原平面的 \(q_D[p](y)=0\)；不能把非零 Poisson 核改读为实际 \(q_D[p](y)\ne0\)。 |
| P §3，L29–37 | 每个非空开集 \(V\subset G_D\) 上 \(U_D\ne0\)；每个 \(x\in G_D\setminus\overline V\)，\(\operatorname{span}_{\mathbb R}\{U_D(z;p)G_D(x,z):z\in V\}=\mathbb C\)。对每个 \(y\in\Gamma_D\)，\(\operatorname{span}_{\mathbb R}\{U_D(z;p)P_y(z):z\in V\}=\mathbb C\) | 控制变量是外域中心 \(z\)，权重是 \(U_D(z;p)\)。第二式输出旧壁的 conormal／除距离场响应；不是由旧壁位置 \(y\) 参数化的 \(q_D[p](y)\Pi_D(x,y)\)。 |
| P §4，L39–60 | 固定有限中心，对完整真实加球族求解全部层密度；零半径延拓的列为 \(-4\pi U_D(z_j;p)G_D(x,z_j)\) | 是物理加球族的精确一阶系数；在 \(a=0\) 不是原障碍 \(D\) 的普通 ambient shape 切向量。 |
| P §§5–6，L62–103 | 新球完整 collar 无零；固定有限中心后，充分小的正半径族在每个可能外零点具有参数导数实秩二 | 在每个正半径障碍 \(D_a\) 上，这些列已经是 (1) 的真实实速度响应；但速度位于新增分离球壁。 |
| 本任务原 CB 点值映射 | 原固定 \(D\)、原完整 \(q_D[p]\)、原整壁或指定开片的实 \(h\)；观察点为原场的外零点 | 本次所读 C054 原文／原审没有证明其普遍满秩，也没有证明任意指定旧壁片足够。 |

**C054 的原正面结果及审查范围保持。** S(A) 是一个参考体对所有原 admissible 竞争体的唯一性准则：参考体无非空解析开壁片，且实际总场在每个外零点的空间实微分为秩二。S(B) 从任意非空光滑、连通外域的 \(D\) 和任意非零场开集 \(V\) 出发，选有限固定中心及趋零的正半径序列，使整个除边界距离场在内部和边界限制分别横截于零，并对小 ambient 形变稳定。S(C) 给这种全局唯一参考体在闭包 Hausdorff 距离和任意指定远场 \(C^m\) 范数中的稠密性。其 admissible 类允许有限多材料分量；没有固定拓扑稠密性、任意给定参考体唯一性或保持原同数据对子。

真实原审 `H/verification_001/RESULT.md` 的 run 为 `20260917T234708Z_4fd6c40cb31f`；`verification.json` 和作者保存的 `resp1_obj.json` 返回 `correct`、`critical_errors=[]`、`gaps=[]`，明确覆盖完整提交的 (A)–(C)。原审 §§3–6 逐项检查源变量振荡、全模加球逆、真实半径导数、完整 collar 和参数秩。不是用作者摘要替代审查，也没有把其覆盖完整 P 误记成本次读完整 P。

P §3 的非平凡输入确实包含同一实际入射：\(K(z)=U_D(z;p)G_D(x,z)\) 或 \(U_D(z;p)P_y(z)\)。若 \(K(V)\) 落在一条实线上，原证明将实解析恒等式 \(\operatorname{Im}(cK)=0\) 从三维开集 \(V\) 延拓到连通源域，再使用

\[
K(R\omega)
=\frac{e^{ikR(1+d\cdot\omega)}}{4\pi R}A(\omega)+O(R^{-2}),
\quad A(\omega)\ne0,\quad\omega\ne-d.
\tag{2}
\]

径向相位旋转给矛盾。核恒等式中的其它方向是数学测试；实际照明一直是原 \(p\)。这比“裸 Green 核非零”强，但变量及权重仍不能换成 (1)。

**正半径时，实际 \(q\) 权重确实已经包含在历史机制内。** P §4 的原式 (3)–(5) 是

\[
U_a(x)=U_D(x)+\sum_j a_j\int_{S^2}
G_D(x,z_j+a_jt)\mu_j(t;a)\,dS_t,
\qquad
\left.\partial_{a_j}U_a(x)\right|_{a=0}
=-4\pi U_D(z_j;p)G_D(x,z_j).
\tag{3}
\]

所有 \(\mu_j\) 由完整耦合新壁方程解出；每项在旧壁严格为零，旧壁法向反应由完整 \(G_D\) 保留。这里没有固定自由点源强度，也没有有限模近似。

对已经固定的 \(a_j>0\)，令 \(h_j=1\) 于第 \(j\) 个完整球壁、\(h_j=0\) 于其余完整壁。由于这些闭分量分离，\(h_j\) 是完整壁上的光滑实速度，可以由球壁 collar 内的 ambient 形变实现；正半径附近允许正负小增量。将已有形状公式用于这条既有物理路径，准确对象是

\[
\partial_{a_j}U_a(x)
=-\mathcal P_{D_a}\bigl(h_jq_{D_a}[p]\bigr)(x),\qquad a_j>0.
\tag{4}
\]

这是对原已审半径导数的来源对接，不是重新证明一个 shape 定理。式 (4) 使用 **\(D_a\) 的** 完整出射解算子和实际 \(q_{D_a}[p]\)，不能改用 \(D\) 的 \(q\)。原 P §6 L95–97、原审 L75–76 明确使这些参数列在充分小半径的全部可能零点邻域保持实秩二；§5 排除完整新球 collar，远场非零排除无穷远。因此对这里的正半径障碍，实际 shape 控制不只是形式核秩。

两个量词不能混淆：上述是小正参数族的**参数导数**秩；空间微分 \(D_x(\Re U_a,\Im U_a)\) 在每个外零点的秩二，原证明另经 Sard 得到全测参数集合，S(B) 只据此保证趋零的正半径序列，并未声称每个小半径向量都具有空间横截性。P §7 的 ambient 稳定性从已经选好的正半径参考体开始，保留其既得横截性；不是为任意原体首次制造秩二。

边界版还要保持输出型别：旧壁上 \(U_a=0\) 对所有参数恒成立，所以其值的半径导数在那里也是零；P 中非零的 \(P_y\) 列是 \(U_a/\rho_D\) 在旧壁的值、即 conormal 的变化。它不是原壁上的总场值横截性。新零点问题只在开外域，不能将原 Dirichlet 壁也列为 rank-two 空间零集。

**为何这些已审正面结论没有支付原 CB 的 (1)。**

- 当中心 \(z_j\in G_D\) 且半径从零出现时，新增的是与旧材料分离的边界分量。没有原壁实速度 \(h\) 可以把这个零半径操作识别成原 \(D\) 的光滑 ambient 形变。若原 \(D\) 是 CB 且至少添加一球，\(D_a\) 的材料及完整壁均不再连通；小 ambient 微分同胚保持这些分量。没有连接材料、改变拓扑或向原体回传秩的步骤在已审范围中。零个控制的例外只复用原体已有的所需性质。
- 即使在一个 \(q_D[p]\ne0\) 的片上，允许的边界数据仍是逐点实线 \(q_D[p](y)\mathbb R\)。令 \(f/q_D[p]\) 为任意复函数会违反 \(h\in\mathbb R\)；实际 \(q\) 的零点也不能除掉。任意复 Dirichlet 数据的可解性、实自由内部源、单独核的非零性均不处理这一限制。
- 源变量证明没有自动到达壁上的乘积。对固定 \(x\in G_D\)，在旧壁 collar 中，其对应的局部型别为
  \[
  U_D(y+t\nu_y;p)G_D(x,y+t\nu_y)
  =t^2q_D[p](y)\Pi_D(x,y)+O(t^3).
  \tag{5}
  \]
  这只是两个零 Dirichlet 场的边界 Taylor 型别说明，不是新秩证明。三维开集内完整乘积的实秩二不保证其 \(t^2\) 系数的实秩二。C054 S(B) 已明说中心开集靠近旧壁时没有统一常数；不能在 (5) 中无代价取极限。
- 原 P §2 的 Poisson 非零源测试也不补此处。它特意覆盖 \(q_D[p](y)=0\) 的旧壁点，并通过任意内部 forcing 测试 Poisson 核，不能据它获得实际 \(q_D[p]\Pi_D\) 的相位非共线性。

准确未付条件可写成：不存在 \(c\in\mathbb C\setminus\{0\}\) 使

\[
\operatorname{Im}\!\left(cq_D[p](y)\Pi_D(x,y)\right)=0
\quad\text{在整个允许速度支撑片 }\Sigma\text{ 上成立}.
\tag{6}
\]

对 (1) 的实速度空间，这只是点值满秩的实对偶表达，**不是已找到的独立较小引理**。C054 的振荡证明从外域三维开集上的恒等式出发；(6) 的否定只约束边界上的两个 conormal 的乘积，没有给那个开集恒等式。本次没有找到原文内另一项独立输入能排除此约束，也不将“证明所有原体的 (6)”重新包装成任务。

这与旧 full-wall 失败不同。本次要求在一个观察点填满两个实数方向，不要求解出竞争整壁的函数残差，不要求满壁算子单射，更不要求扰动后仍保持同远场。`ATTACK.md` L33–37 的

\[
-4\pi\sum_j a_jU_D(z_j;p)G_D(y,z_j)
+v(y)\partial_nU_D(y)=0
\]

是整张竞争壁上的耦合条件，不能作为“点值 shape 秩必失败”的论据；点值秩即便成立也不会解决它。此 sidecar 的原身份为 AUTHOR_ONLY、outside req1，本次仍如此。R019 在指定近参考配置上的完整实局部逆也保留其正面范围：它处理特定几何、两壁真实反馈及相应参数空间；不是任意 CB、同一固定 \(p\)、任意旧壁片的 (1) 满秩定理。本次依据既有实际源阅读卡作此比较，没有重读或重证 R019。

**新弱参考用途：唯一保留的较小接点是现成参考体的消费者适用性核对。** 若弱参考容量定理允许多材料分量的参考体，那么 C054 已审 (B)/(C) 的实际 \(D_a\)／小 ambient 像本身就是一个现成、固定单位 \(p\)、不依赖 C142 全局复延拓的横截零点输入来源。应使用其已选参数下的真实总场及全部壁，核对消费者对参考几何和独立容量预算的具体前件；若消费者要求参考体自身 CB，则加球类不合该前件。这是一个有已审物理入口的来源连接，不是新 shape 控制定理，也不是新参考类的证明。

本任务给出的消费位置是“实际外零点横截”可供 a16 的无有界非零分量条件使用；本次没有读取 a16/n18 或 b8 的私有／在途证明，因而**不宣称消费者全部前件已经满足**。Hausdorff／远场稠密性也没有自动给其独立定量容量阈值，更不把稠密参考体的性质传回任意原 CB。若要限制在原 CB 形变空间内，本次没有识别出另一个有独立首输入的较小证明接口。

这次的范围判断不重开 [实际零集输入笔记](../../literature/notes/N_actual_total_field_zero_input_20261021.md) 的普遍 R2 问题。空间 rank-zero 临界集、空间 rank-one 零面、参数实秩二和原壁法向控制始终分别记账。也不把 sibling 的参数横截文献、嵌入零超曲面解析性或已交 b10 的 X 证明算作本次成果。

**实际阅读账本。** 历史覆盖根账本仅查 `C001_C151_READ_COVERAGE.json` 的 C054 一行，未编辑。其旧记录为 sub55 只读 P §§1–3、原审指定段；以下是本次实际增补，供 main 自行合账，不冒称整轮 C054 全读。

| 来源 | 本次实际范围 |
|---|---|
| 任务、PROBLEM、GUIDANCE | 全文；OPERATOR 读取当前授权／语言偏好，历史长段输出有截断，不记全文。没有建立新 Goal 或执行全局配置。 |
| `X_SPECTRAL_IMAGE_HISTORY_AUDIT.md` | 全120行，含来源与旧阅读账；只复用其 C054／旧全壁比较，未重读 X 候选。 |
| `X_NEXT_GLOBAL_INPUT_AFTER_HISTORY.md` | 全94行；作为旧 pointwise/full-wall 区别与边界材料，不执行其旧分配建议。 |
| 两份实际 shape 笔记 | `N_actual_shape_source_evolution_20261021.md` 全62行；`Kirsch_1993_shape_interface_20261021.md` 全11行。引用的是已读卡，不冒称本轮重读外部论文。 |
| `N_actual_total_field_zero_input_20261021.md` | 结论、R2／rank-zero 区别及适用范围；明确重读 L1–68。其余在初次批读输出中出现，不计为新的原论文阅读。 |
| C054 S | 全15行、3075字节。 |
| C054 P | 完整 §§1–7，L1–116；其中 §§4–7 为旧覆盖外的新定向阅读，用来识别真实半径控制、collar、参数秩和 ambient 稳定性。后面只有定位／零星可见，不记作 §§8–11 或 Appendix F 全文阅读。全 P 散列不是全 P 阅读。 |
| 原 `verification_001/RESULT.md` | L1–135 与 L146–157；相关 §§1–7 完整读到，L136–145 未读。没有读取原 audit_memory 或运行原证书。 |
| 原 `verification.json`／`resp1_obj.json` | 前者完整；后者完整 verdict/report/repair_hints，另核返回 statement 字节。没有声称返回含 proof echo。 |
| 原三 binding／`ATTACK.md` | 三 binding 全文；ATTACK 全43行，保留审查外身份。精确父路径与散列本次补齐如下。 |
| `req1.json` | 只提取 statement/proof 做字节绑定，未把未显示的完整请求正文记为已阅读。 |

以下均为本次从固定 Git 对象直接取得的身份值，而非从旧报告抄填。路径相对 `H`；字节数是原 blob 大小，保留其原换行。

| 路径 | Git blob | SHA256 | 字节 |
|---|---|---|---:|
| `native_phase_044/S.md` | `e564d74a1760775fe2c516f189a83476d2948da5` | `4fd6c40cb31fe7acb698fd46d2214ca78c1523b67fb238da7870d5dce663ccde` | 3075 |
| `native_phase_044/P.md` | `841748361248108ca52c443463c74d85fed5f050` | `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc` | 38945 |
| `native_phase_044/req1.json` | `b6445e73593c25a32d5b1cfded25799aefd655d3` | `fa2cfc59ac22d93a17f7b607e3f834609b1d714ab9ff0655cc10d2692317a7b2` | 42264 |
| `native_phase_044/resp1_obj.json` | `3963e945d22327c2245c35b7f52091ff4ab69e95` | `fd2450bdaf878cb29bbab92fb267e0a202c7ec755a67cbca3a8fdbc1923efa38` | 4543 |
| `verification_001/RESULT.md` | `aed535766fe81c907f0774c57ac3b67d22ddbe5e` | `1167646047d4a1d1ddb380a0b7ffba73f325a28eab8160c6f0ad708337787d8d` | 18833 |
| `verification_001/verification.json` | `b34411d0e9c8a130e71fa91a18b0a867baa426ba` | `780be85ad1d483d6e032485d32cd5d32787e4f38680c9c56688c7bf77217476e` | 1396 |
| `native_phase_044/ATTACK.md` | `3782d41aa2c8a64c0986d2b3c058aef555021a15` | `144513564d90d115129fc1a8c96cd33e67f876b43cbf4f6824bf3e509456c29f` | 5273 |
| `execution/CANDIDATE_001_BINDING.json` | `09f27e5e50b3056b99d96cbd171c2fc1bd286349` | `fef63477eb19b708303b7cdc05171527ec1b4f2a031b0eebf56fe9595c708a36` | 4367 |
| `execution/RETURN_001_BINDING.json` | `81f8bf663abcc1dbd29bae2a2832594430f2b62e` | `91eadb2e6abfa3e20e7c63e4dec52eed4bd5ccc2c783618c425c2b1edf2a1a8d` | 4191 |
| `native_phase_044/RESPONSE_BINDING.json` | `61a020d374767ec45b1adccdb3408177178a4b24` | `1d5717c08ee6824556ff87cd47c894cd8c418d70855945ccf55931986838cf9f` | 381 |

实际重新用 `jq -j` 提取后，`req1.statement`、`resp1.statement` 与原 S 的 SHA256 全部为 `4fd6c40cb31fe7acb698fd46d2214ca78c1523b67fb238da7870d5dce663ccde`；`req1.proof` 与原 P 全部为 `42ac96b214f48fba57519d05a204cf4c19e62e5c055a5926b38124372f3063dc`。原 `RETURN_001_BINDING.json` 中 RESULT／verification 的原登记散列也与本次值相同。

本次任务文件 SHA256 为 `0676d2285c34fd31bc7705faea520156abc94ecb8bf20ef352d443d4774c32f7`。仅新写本报告；未新开 actor／Goal，未做数学计算或证书重放，未 fact_submit，未编辑 GM／事实图／ROUTES／覆盖账／其它根记录，未读兄弟私有或在途证明，未做物理构造、模型账户变更或对外通信。Git／jq／散列只用于指定本地镜像的读取和字节绑定。X 完成稿及 b10 任务保持原分工；本有界来源任务到此完成。
