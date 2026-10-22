**C043 phase032 的正容量核心复用筛查：缺失的是内体约束的极限识别**

execution_backend: PHAROS；reader: sub55；2026-10-21 UTC。任务：`tasks/launch-20261021/helper_n_positive_capacity_core_screen.md`。状态：**ADVICE_ONLY / FAILED_DIRECT_REUSE_ARROW**。这是完成的有界架构评估，不是新事实、完整证明或 gate。CP1–CP5 已完成且 main 已全文读、登记 GM `1f8db21b9ae81d7c`；本卡不重复它，不读取 a23/r2b24 的运行中证明。

**结论。** 仅有未知严格内体
\[
 \overline B_j\subset N_{\varepsilon_j}(K),\qquad
 \varepsilon_j\downarrow0,\quad |K|=0,\quad\operatorname{cap}_N(K)>0
\]
不能把 C043 phase032 的极限场指定为整个 K 的容量 Dirichlet 场。即使额外保留该历史定理所需的连通 \(G_K=\mathbb R^3\setminus K\)，这个箭头仍不成立。原 theorem 对**每一条满足其全部假设的递减内障碍列**有效，其极限由 K 唯一决定；它不是只证明一条椭球列。但是，它没有覆盖所有仅被限制在 K 附近、可遗漏 K 的未知内体列。

最低缺口是：除了靠近 K 所给的恢复方向，还须独立证明实际内体空间的**弱极限约束方向**，或提供足以替代它的实际响应识别。若使用原末端消费者，还须独立证明**所识别极限场在整个 \(G_K\) 上**没有有界非零分量。原圆盘例子只支付逼近及非自由极限，不支付后一条件。故这不是现成的正容量核心出口；直接宣称已替代小绝对容量分支，会把未知内体响应问题藏进前件。

“没有统一指定的极限场”与“任何统一上界都不可能”是不同判断。本卡不否定后者可能存在；末段只保留一项独立的、尚待 worker 检验的统一逆界问题。一个有限上界也不自动提供排除所需的小量或相反预算。

**准确历史量词与来源。** 原件位于本项目只读镜像 `materials/rethlas-history-20261021/repository.git`，固定提交
`5afeef3da02a27edf671e3b35f90083fd504ec03`。令

```text
C43 = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043
P32 = C43/phase032/native_phase_032
V32 = C43/phase032/verification/req1/results/20260917T144309Z_bab5151a406b
```

下文 S/P 行号是这些原始文件的行号。入口卡的实际文件名为 [C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md](C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md)，不是另有一份名为 C043_PHASE032 的证明。原实际 `V32/verification.json` 为 **correct，critical_errors=[]，gaps=[]**，`RESULT.md` 和全部 23 项 `statement_checks.json` 明确接受如下条件范围。本次重新读的是这些公开原审正文，没有重放审核，也没有新增字节绑定检查。

| 原文 | 已有的准确量词和结论 | 此次不能替换的内容 |
|---|---|---|
| S5、P55–57 | \(\overline A_{n+1}\Subset A_n\)，统一有界，\(K=\bigcap_n\overline A_n\)；K 零体积、正容量、补集连通。 | 这里 A 是**内障碍**。本任务的 B 对应原 A；本任务的已知外体 D 对应原 B。 |
| S7、P67–82 | 对原单位 p，\(u_{A_n}\to U_K\) 于每个固定球强 \(H^1\)；\(U_K\) 是指定 \(V_K\) 的实际容量 Dirichlet 解，\(F_K,T_K\ne0\)。 | 不能用同一 K 附近的任意体替换 A，也不能以自由 p 代替非自由 \(U_K\)。 |
| S9–17、P84–128 | **另假设每一步确有**合法同数据严格外竞争者，才有统一限域、原振幅壳质量、二值 mask、强梯度及有界整个非零分量之并 M。 | 外竞争者跨 n 不要求单调；跨 n 的内体单调和同一步的两体严格嵌套是两项不同假设。原文不构造这条匹配序列。 |
| S19–26、P132–149 | 对该实际匹配序列抽取子列后，两完整源强 \(H^{-1}\) 收敛、非零且相异；存在离开 K 的固定测试 \(\phi\) 检测外源。 | \(M,T_{\rm out},\phi,c\) 在实际匹配序列及其子列之后取得；不是先选一个 \(\phi\) 就对所有未知 B 给相同预算。 |
| S28–30、P153–155 | 若这个**实际** \(U_K\) 的非零集没有有界分量，则该类实际匹配序列不存在。 | 无一般 screen 的 W 证明；无任意单对到 K 的变形；无光滑外极限；无删除 K 上残余源。 |

特别是源检测量词为“对每条假设存在的匹配序列，存在子列及其固定检测函数”，不是 C137 式“先独立固定测试和上预算，再量化全部未知竞争体”。它是已经完成的源存活结论，不应降级，也不应升级为统一源矛盾。

**在本任务量词下，只自动得到 Mosco 的一边。** 固定外球 \(\mathbb B_L\) 和
\[
 H=H^1(\mathbb B_L),\qquad
 V_j=\{v\in H:v=0\ \text{a.e. 于 }B_j\},
\]
\[
 V_K=\overline{\{v|_{\mathbb B_L}:v\text{ 在 }\overline{\mathbb B_L}
 \text{ 的邻域光滑，并在 }K\text{ 的某邻域为零}\}}^{H}.
\]
外球迹自由。零体积不能把这个容量条件改成“在 K 上 a.e. 为零”。

原 P57 同时给
\[
 V_n\subset V_{n+1}\subset V_K,
 \qquad \overline{\bigcup_n V_n}^{H}=V_K.
\]
第一式中的 \(V_n\subset V_K\) 保留了整个 K 上的约束；第二式给恢复。前者正是仅有单向 confinement 时失去的部分。

对当前 \(\overline B_j\subset N_{\varepsilon_j}(K)\)，任一在 K 邻域消失的光滑函数最终属于 \(V_j\)。用定义中的稠密逼近及对角选择，就有对每个 \(v\in V_K\) 的强恢复 \(v_j\in V_j\to v\)。但不能推出
\[
 v_{j_m}\in V_{j_m},\quad v_{j_m}\rightharpoonup v\text{ 于 }H
       \quad\Longrightarrow\quad v\in V_K.                 \tag{missing}
\]
这不是另一项体积估计。原容量正性 P59 恰好说明 \(p\notin V_K\)，而 confinement 所允许的一些实际场却可以趋向 p。

严格单调不是必要条件本身。例如，若另有 \(K\subset\overline B_j\) 且上述 confinement，则逐体光滑密度给 \(V_j\subset V_K\)，缺失方向随之成立，即使 \(B_j\) 非单调。也可用其他真正的双向 Mosco 证书；不能把“必须单调”误当成方法的固有限制。但这种包含／容量保留约束并不由任意原匹配内体自动具备。

原引用的 CHHMB 2021 Definition 2.2 和 Lemma 2.5 确实允许非单调闭子空间，但仍要求两个 Mosco 方向；在极限上可逆的 coercive 加 compact 形式，才给最终统一逆和固定载荷强收敛。它不是由体积或单向包含推出 Mosco 的定理。[原始论文 §§2.2–2.3](https://arxiv.org/html/1909.05547v2#S2.SS3)

**可能得到整个 K、较小支撑，还是没有唯一极限。** 以下只反检验几何到极限的推论，绝不声称构成原题同远场对。

原 P61–63 已有确切例子
\[
 K=\{z=0,\ x^2+y^2\le a^2\},\quad
 A_n=\left\{\frac{x^2+y^2}{(a+1/n)^2}+n^2z^2<1\right\}.
\]
这些合法光滑体严格递减至 K；原文独立证明 \(\operatorname{cap}_N(K)\ge\pi a/10>0\)。它给 \(V_K\) 及非自由 \(U_K\)。同一个 K 附近也容许以 K 中一点为中心、半径趋零的完整小球；原 phase031 的小容量实际场极限是 p，即自由空间 H。两种内体都体积趋零且落在 K 的趋零邻域内。因此该几何前件不能选择一个共同场。交替取两类序列即可看出，未经额外选择，连整列响应收敛也没有保证。

同样，原圆盘逼近可以用于 K 内一个固定的较小正容量子圆盘 \(K'\)，给 \(V_{K'}\) 与其实际非自由场。这说明不能以“排除了零散射极限”便宣布剩下的就是整个 K 的 Dirichlet 约束。此处没有创建新的物理构造或研究实例；使用的只是原例子的范围及 phase031 已有的极限区别。

| 额外已知内容 | 可以准确称呼的极限 |
|---|---|
| 原 phase032 的完整递减假设 | 整个 K 的 \(V_K\) 与唯一 \(U_K[p]\)，与所选合格递减逼近的具体形状无关。 |
| 独立证得 \(V_j\xrightarrow{M}V_{K'}\)，\(K'\subset K\) | 该容量约束对应的场；若要用原 kernel 论证，须核相应补集连通等条件。不能无证把 \(K'\) 设成 K。 |
| 只独立证得某子列 \(V_j\xrightarrow{M}V_*\) | 首先只是一个闭变分子空间，且 confinement 的恢复方向给 \(V_K\subset V_*\subset H\)。把它表示为某个具体紧 \(K'\) 的容量 Dirichlet 空间还须证明。这里不宣称任意闭子空间都可由物理障碍实现。 |
| 只有本任务的单向 confinement | 未指定唯一的场或变分空间；也未证明每列必有一个闭子空间 Mosco 极限。不能把弱场子列直接叫成 Mosco 极限。 |

用一条预选的递减光滑包络覆盖全部 \(B_j\) 只会提供较小测试空间，不能将包络的实际响应赋给其内部的任意 B。对 Helmholtz 复总场没有在这里已证明的障碍包含序单调比较。对实际内体取并、交或换成包络，也不保留原匹配远场、光滑合法性及两整壁。

另须保留一个正面边界：**正容量并不自动超出 phase031。** 若能独立选出包住 K 的固定合法包络，其绝对容量已经低于 \(\varepsilon_{043}(k,R)\)，旧定理仍可对整个未知 B 换锚。只有零体积而没有足够小的绝对容量，才缺该出口；缩薄一个容量不低于所需阈值的核心邻域不能支付它。

**匹配数据、原质量和两源不能补写缺失的空间条件。** 对本任务记号的每个真实严格内含匹配对，令
\[
 u_j=u_{B_j},\quad v_j=u_{D_j},\quad
 \Omega_j=D_j\setminus\overline B_j,\quad
 w_j=u_j-v_j=\chi_j u_j,\quad\chi_j=\mathbf1_{\Omega_j}.
\]
原整壁身份仍逐对成立：
\[
 \nabla w_j=\chi_j\nabla u_j,\qquad
 \|\nabla w_j\|_2^2=k^2\|w_j\|_2^2,
 \qquad |\Omega_j|\ge v_k=\frac{3\pi^2}{16k^3}.
\]
这些是原实际振幅，不换成任取归一化 eigenfield。全法向源依旧是
\[
 T_{B_j}=(\Delta+k^2)u_j
       =(\partial_{\nu_{B_j}}U_{B_j})\,dS_{\partial B_j},
 \qquad
 T_{D_j}=(\Delta+k^2)v_j,
\]
\[
 (\Delta+k^2)w_j=T_{B_j}-T_{D_j}.
\]
原法向符号、全部壁、所有壳分支和完整源均不删减。

phase032 先由已识别的内场强 \(H^1\) 极限及 a.e. 非零，取得原质量下界。然后
\[
 w=\rho u,\qquad |w|^2=\rho|u|^2,
 \qquad \nabla w=\rho\nabla u
\]
分别支付二值 mask、整个非零分量选择及强梯度；最后才由强 \(H^1\) 得强 \(H^{-1}\) 的两源极限。这几项不是由 \(|B_j|\to0\) 同时白送的。特别不能在尚无全域强梯度收敛时照抄
\[
 \int\chi_j|\nabla u_j|^2\longrightarrow
                 \int\rho|\nabla u|^2.
\]
潜在的集中梯度能量必须控制；二值 mask 或离开 K 的局部光滑收敛本身不支付这一步。

若只已得到有界弱 \(H^1\) 子列，所能保留的是相应弱分布极限及其支撑限制；不能将它写成原强源结论。更不能以 \(\operatorname{cap}(K)>0\) 推出每个这种未知内体列的极限源非零：原非零性依赖 \(p\notin V_K\) 和实际极限确在 \(V_K\)。所有 entire Helmholtz 测试的有号身份
\(\langle T-T_{\rm out},q\rangle=0\)
仍不意味着任一源为零。原 \(T_{\rm out}\) 还可能在 K 上有残余部分。

如果已知外体 \(D_j\to E\) 的实际外场收敛，匹配确实额外固定了 \(u_j\) 在共同远部的极限。若在每个固定球上有界的 \(H^1\) 弱极限存在，且 \(G_K\) 连通，其在 \(G_K\) 上的齐次解析延拓至多一个。但**远部识别不规定这个延拓在 K 上的容量边界条件，不证明它属于 \(V_K\)，也不证明强梯度收敛**。小球自由极限因与非空 E 的数据不符而可能被排除，仍不能据此认定整个 K 的 Dirichlet 响应。这里的反检验不是匹配序列的反例，而是说明匹配必须支付哪项新的源选择工作。

**W 的域与独立性。** phase032 需要的是
\[
 (W_K):\quad\{x\in G_K:U_K[p](x)\ne0\}
           \text{ 的每个完整连通分量均无界}.
\]
这是对独立定义的 screen 场的一个额外性质。正容量、零体积、\(G_K\) 连通、原单位 p 和正问题可解都不等于它。原 P153 明确没有证明一般 screen 的这一前件。

已接受 `f0504a2b98a31670` 的 W 是对**合法光滑实体参考 E 的自身外域** \(G_E\) 而言；本次实际 fact_get 回读了该定义和 part 4。C140/C142 对其准确参考输入支付这种 W，并不支付 \(W_K\)。当 \(K\Subset E\) 时，\(G_K\) 还含 \(E\setminus K\)。若一个非平凡齐次解析延拓在整个 \(G_K\) 中存在并保留 \(\partial E\) 的零迹，已知壁 \(\partial E\) 本身便把内部非零分量困在有界 E 内。因而不能把这个延拓命名为 \(U_K\)，再从外域 \(W_E\) 宣布 \(W_K\)。

独立证明 screen 的 \(W_K\)，再与原壳极限矛盾，是合法的条件机制；把“它没有完整外零壁”当作 W 的理由，或把 W 直接加在所有实际匹配极限上而不提供原场证书，则没有降低核心排除难度。C140 已证明每个固定轴向 prolate 参考对任意合法 CB 的唯一性；这份信用不变。C142 的 C0–C4 仍是有具体实际延拓、全复角源界和整层排除的条件包；它没有给任意参考零容量核心，也没有在本次所读来源中交付正容量圆盘、oblate 或一般 triaxial **screen 原场**的独立 \(W_K\) 证书。

**精确可修补范围，以及现有例子缺什么。** 若一个新应用独立给出了：固定的 K；全部所需内体序列对同一个 \(V_K\) 的双向 Mosco 收敛；原完整 outgoing 形式及同一个单位 p 载荷；以及独立 \(W_K\)，则可沿 phase032 的原质量／mask／两源机制排除该类实际严格外匹配序列。这里不是新增抽象定理。若目的是得到统一核心厚度，还必须让“每个反例序列都满足这些输入”的量词成立，不能只挑一条方便的单调列。

现有正容量历史例子是上面的**完整圆盘逼近及其实际非自由极限**。它没有给任意遗漏圆盘的内体相同的极限，也没有给独立 \(W_K\)。因此，本次没有找到可以完整替代当前小绝对容量分支的历史正容量实例。一般未知 B 的最低新要求不是重证 compact-cut、质量或源存活，而是给出其实际保留约束／可达响应的独立控制，并付清适用域正确的排除输入。

**只保留一个后续问题：confinement 下的统一 outgoing 逆界。** 这是一项待 worker 检验的具体命题，本文不宣称已经证明或接受，也不派发任务：

> 固定紧 \(K\Subset\mathbb B_R\Subset\mathbb B_L\)，\(|K|=0\)、\(G_K\) 连通，固定原 k。对
> \[
> a(f,g)=\int_{\mathbb B_L}(\nabla f\cdot\nabla\bar g-k^2f\bar g)
>                  -\langle T_k\gamma f,\gamma g\rangle
> \]
> 及每个完整合法光滑 B 的零延拓空间 \(V_B\)，是否有仅依赖这些固定数据的 \(\varepsilon_0,C>0\)，使
> \[
> \overline B\subset N_{\varepsilon_0}(K)
>   \Longrightarrow
> \|(a|_{V_B})^{-1}\|_{V_B'\to V_B}\le C?
> \]
> 不要求 B 单调、包含 K、接近某个指定子集、匹配外体或已知响应有界。若成立，同一个原载荷
> \(\ell_p(g)=\langle(\partial_r-T_k)p,\gamma g\rangle\)
> 才给所有这些实际未归一化场的共同上界 \(C\|\ell_p\|_{H'}\)。结论不包含向 \(U_K\) 的收敛。

它有具体的原证明入口：P32 的完整固定空间 coercive 加 compact 形式、各阶严格正 outgoing 虚部，配合“任何离开 K 的固定测试最终都合法”。近核向量的反证可尝试先用外球虚部及离开 K 的测试消去弱极限，再以 \(|K|=0\) 和紧扰动排除范数集中；这一思路不要求先把弱极限放进 \(V_K\)。应由 worker 把外球 gluing、所有测试与一致常数完整检查，而不是另开一轮 prolate 模态证明。

此问题的前件独立于未知匹配与第二壁排除，因而不是将目标写成假设。它若成立，减少的是**任意 confined 内体的响应可能无界**这一风险；既不提供共同极限边界条件，也不保证强源收敛或 \(W_K\)，更不使上界变小。不能把它单独算成正容量核心消费者已经闭合。对于固定已知参考，一个独立的“其外场在 \(G_K\) 的唯一延拓无法跨 K 成为 \(H^1_{\rm loc}(\mathbb R^3)\) 函数”证书会是可能的使用方式；这里检查的是包住 K 的固定球上的能量，不是平面波在无穷远的不可积性。本卡没有这种非球新证书，也不把它再列为第二项任务。

**难度评估。** 按 assessing-genuine-mathematical-progress 的标准，本次是量词与来源适用性上的 **modest but real progress**：定位了缺失的 Mosco 方向、检测测试的后置量词，以及两个 W 的不同物理域，防止把既有强两源定理误用。对一般 N 的核心排除，目前 **没有新的实质难度降低**；任何“所有未知内体都趋于同一好 screen”的直接补句仍承载原未知内体响应问题。唯一逆界候选是未测试的独立估计，不能预记进展。全频 prolate 特殊类、当前两份 prolate 任务和一般 CB 目标均保持原范围。

**本次实际阅读记录。**

| 对象 | sub55 此次亲读范围 | 信用边界 |
|---|---|---|
| 任务、PROBLEM、OPERATOR、GUIDANCE、ROUTES | 指定任务全文；PROBLEM 全文；OPERATOR/GUIDANCE 输出全文；ROUTES 当前顶部及角色，另有历史定位输出 | 不执行旧 deadline，不变更方向、角色或根记录。当前 3C+3U 指令下，本有限 U 卡按原任务自然完成。 |
| C043 phase032 来源卡 | 1–246 全文 | 卡作者 sub57 的原全文阅读不转授给 main。 |
| 原 P32/S.md | 1–30 全文 | 含 A、B–C、W 和 scope 原量词。 |
| 原 P32/P.md | 1–82、84–157；83 为空行 | 读全 carrying F、空间、原圆盘例子、实际收敛、质量、mask、源和 downstream；159–190 的重复 S 未重读，不记全 P。 |
| 原 V32 审查 | RESULT 全文；statement_checks 全部 23 项；verification.json 全文；reference_check.json 全文 | 实际 correct 原审，不是作者接受标签。未读私有会话，未重做 req/resp 字节绑定。 |
| 原 phase031/S.md | 全 20 行 | 复用已有完整 phase031 证明／原审信用；此次没有再读其 P。 |
| 两份指定比较卡 | N_COMPACT_SINGULAR_CORE_CONSUMER_SCREEN 全 190 行；C140_COMPACT_CUT_ORIGINAL_REVIEW_SCOPE 全 204 行，分段补齐 | 此次未另开 C140 原 P、C142 长证明或原审附件；其原作者／reader 信用分别保留。 |
| 原生事实 | fact_get f0504 的 W 定义及 part 4 等相关 statement 段；fact_search/GM_search 只作去重定位，读取 GM1f8 全条 | 不冒称其他检索长 statement 已全文读，不读取 proof 或活动 a23/r2b24 草稿。 |
| 外部原文 | CHHMB arXiv:1909.05547v2 §§2.2–2.3，Definition 2.2、Lemmas 2.3–2.5、2.5 证明及相邻 scope | 窄读原 Mosco 机制，无新广泛综述；不转授原审的其它论文阅读信用。 |

唯一交付为本卡。没有计算、形状归一化、物理反例、donor／材料改变、actor／Goal／gate、GM／事实图／根账修改或外部发布。main 可据本卡自行综合；本卡及唯一后续候选均不是可作 predecessor 的 fact。
