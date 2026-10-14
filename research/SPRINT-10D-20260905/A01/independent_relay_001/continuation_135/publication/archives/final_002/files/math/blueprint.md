# C135 working proof blueprint — CHECKPOINT

This is an unverified blueprint for the original full target, not blueprint_verified.md. The author proof chain and open arrow are in PROOF.md. The separately frozen packet001 has an independent native correct response only for its first-derivative-of-delta countertest; that response does not verify this whole blueprint.

Supporting statements and proofs precede the final target: see STATEMENT.md, PROOF.md, the immutable *_PACKET_001.md files, CONTRIBUTION_CORRECTION_001.md and CHECKPOINT_008.md. No theorem in this document imports acceptance for T_rank or T_N.

# Final target theorem — UNPROVED

## statement

The following is the complete original input markdown, reproduced without shortening or paraphrase:
# C135 — 严格嵌套 CB：纯单向原子入射的双壁秩障碍

## 0. 本轮授权与研究定位

现在执行一轮新的实质数学研究，不仅返回计划。主工作流使用本机已经安装的 Rethlas；本机 Archon Horizon 已获准在下面规定的数学条件满足时调用。不要启动 Pharos。

长期目标：保留一般 CB 唯一性为重要但高风险的研究方向。唯一性只是待裁决猜测，不是必须维护的结论。本轮主目标是一般严格嵌套分支 N，不同时重开 X、SC、多分支反例搜索和全部高阶局部展开。

本轮接续仓库 Rethlas 的 continuation_134，编号 C135 / continuation_135，不接 Pharos 的阶段号。数学输入来自旧轮，执行会话和输出目录为新轮。旧轮已经停止：不得恢复旧 Goal、旧模型请求、旧定时任务或旧额度消耗策略。尤其旧目录名 MAX_TO_1PCT 不是本轮消耗到 1% 的授权。

执行前用本机和远端实际记录检查编号。若发现真实、未纳入下述归档的后继轮次或已占用的 C135，先保存其内容、固定来源并报告冲突，不能覆盖或把同一轮伪装成新轮。

RH_MODE 初始为 RETHLAS_ONLY；需要并满足第 6 节时，对指定对象切换 FULL_RH。
HISTORY_VISIBILITY = V2_FULL_HISTORY，按需读取；本轮不宣称盲发现。
采用一个 Rethlas 数学主导会话和独立上下文的针对性验证；不复制旧十余角色并行编排。沿用本机现有授权模型、权限和单轮资源限制，不擅自增加计费渠道、解除安全限制或创建跨轮自动续跑。

## 1. 固定输入：先找对最后一轮，再做数学

REPOSITORY = ddd99-debug/single-far-field-root
RETHLAS_FINAL_REF = 951a1ddf61c636f3f07cbeea3ba279670844c6c9
RETHLAS_MATH_REF = 70cddb4b85a250baaa386e00010e2d7a7fbbf0d4
RETHLAS_EARLIER_PAYLOAD_REF = 8c685ffe82c15e5ad60f6051750b11ebdd858ac1

R134 = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_134/RH_CB_UNIQUENESS_MAX_TO_1PCT/20261013T041641Z

先读 RETHLAS_FINAL_REF 下：
- R134/publication/archives/user_stop_final_001/MANIFEST.json
- R134/publication/archives/user_stop_final_001/files/math/ROOT_STOP_HANDOFF.md

MANIFEST 中的 logical_path、remote_commit、remote_path 才是正文定位依据。终场包复用了旧固定字节，不能假定全部正文都在 user_stop_final_001/files 下。旧 main 交接摘要和作者任务提交分支都不代替最新数学归档。

本轮优先读取以下逻辑数学文件；前缀 math/ 对应 MANIFEST 中的逻辑路径：
- math/RESULT.md、math/RESUME.md、math/LIVE_MATH_CHECKPOINT_002.md、math/CASE_COVERAGE_002.md；
- math/roles/A1/FIRST_DERIVATION_001.md；
- math/roles/A1/DERIVATION_002_REGULARITY_BOUNDARY.md；
- math/roles/A1/DERIVATION_003_EXACT_GERM_CRITERION.md；
- math/roles/A1/RESULT_004.md；
- math/M005_FILLED_LOCALIZATION_SOURCE_TEST.md、math/M006_COMPONENT_SOURCE_INDEPENDENCE.md，仅用于检查局部化/独立源捷径。

A1 的后三份数学稿及 RESULT_004 位于 RETHLAS_MATH_REF 下：
R134/publication/archives/stop_001/files/math/roles/A1/
FIRST_DERIVATION_001 位于 RETHLAS_EARLIER_PAYLOAD_REF 下：
R134/publication/archives/increment_002/files/math/roles/A1/

这些 A1 结果是未获新验收的作者推导，不是已认证的 N 定理。重建本轮真正需要的 Green 恒等式、法向符号、相容性等价和反向物理实现；不能仅引用作者标题。也不要把整轮预算花在重审所有历史文件上。

Pharos 补充输入：
PHAROS_FINAL_REF = ce50203d3b7371780a0590368cdf9de8d553a2b5
P11 = research/PHAROS_CB_STAGE11_12H/20261014T075449Z/progress_20261014T163926Z

读取该 ref 下的：
- P11/FINAL_SUMMARY.md
- P11/ACCEPTANCE_INDEX.json
- P11/ACCEPTED_PROOF_AND_RECEIPT_LINKS.json
- P11/ALL_RESULTS_INDEX.json，仅按目标查找所需正文。

优先理解 N 的两个接受对象：ddd197d425ff2446、84ae5203b092dee7。凡作为证明前件使用，必须按索引读取准确陈述、完整证明、适用假设及接受绑定。43 项是累计原生非形式接受量，不是43次独立证据，更不是 Lean 认证。

A/B 的成果先读总结；只有发现与本轮主命题有关的明确用途才追读证明。A09、B11、N11、MAIN33、MAIN34 等未验收稿仅作候选思路；不得继承接受标签。B10 的拒绝记录保留。

同时遵守本仓库 AGENTS.md 的证据纪律，读取 PROJECT_CHARTER.md 确认原问题量词；本轮是 CB/N 的明确子任务，不改写更宽的原始 charter。

## 2. 单一主目标：排除完整壳本征函数产生指定单位平面波

固定 k>0、d∈S²，p(x)=exp(ik d·x)，系数严格为一。

取两个非空有界开障碍 D_-、D_+⊂R³；各自材料路径连通，完整边界 Γ_-、Γ_+ 连通、紧、嵌入、单侧且 C∞，各自物理外域 G_±=R³\cl(D_±) 连通。严格嵌套：cl(D_-)⊂⊂D_+。

不额外假设凸、星形、单连通、零亏格、解析边界、小尺寸、非共振或简单特征值。CB 不得偷换为 SC。

令 Ω=D_+\cl(D_-)，保留完整壳及其全部分量。设

    E={e∈H¹₀(Ω;C):(Δ+k²)e=0}。

E 是完整复 Dirichlet 本征空间；允许任意重数。ν_± 从各自材料指向各自流体；壳在内壁的外法向为 −ν_-。对同一个 e∈E，定义

    q_e=∂_{ν_-}e|Γ_-,   r_e=∂_{ν_+}e|Γ_+,
    S_±h(x)=∫_{Γ_±} exp(ik|x−y|)/(4π|x−y|) h(y)dS_y,
    g_e=(S_+r_e)|D_+。

q_e、r_e 必须由同一 e 给出，不能自由调整。

本轮试图证明的主命题 T_N 是：对所有上述严格嵌套 CB 对，

    不存在 e∈E，使 g_e=p 在整个 D_+ 上成立。                 (T_N)

这是研究目标，不是已知前件。

先重建 C134 的物理桥：

    e=S_+r_e−S_-q_e                 在 Ω 中；
    S_+r_e=S_-q_e                   在 D_- 及 G_+ 中。

若 g_e=p，则在各自流体中定义

    U_-=p−S_-q_e，   U_+=p−S_+r_e。

需要逐项核实：两场的原壁零值、外域 PDE、散射部分出射、完整远场相同，以及原实际法向数据的对应。反向从假想同远场原对取 e=U_-|Ω，亦须严格得到 g_e=p。

重建成功后，T_N 就是一般严格嵌套 N 的排除命题。该等价是旧稿已有内容；仅重新证明它不能算本轮主目标取得进展。E={0} 的常规非共振情形亦不是本轮需要攻克的新部分。

成功闭合 N 仍不等于一般 CB：相交、接触及其他未覆盖配置必须保持其原状态，不能靠“类似”升级。

## 3. 先避开过强桥，再攻击双壁的秩二障碍

为研究 T_N，可以使用辅助角向分布，但不得改变最终 p。

设 E_ent⊂E 为那些 g_e 存在整个 R³ 上温和分布型整 Helmholtz 延拓 f_e 的 e。整延拓的存在与温和性必须保留，不能由局部解析性推出。用

    Hα(x)=⟨α(ω), exp(ikω·x)⟩

固定归一化，记唯一的角向分布为 α_e，使 f_e=Hα_e。原平面波精确对应 α_e=δ_d。此定义及唯一性必须有实际数学支持，不能以有限模态替代。

### 3.1 不预置“所有兼容入射都无原子”

C134 提议的普遍 L²/无原子正则性比原目标更强。本任务提供下面一个待独立核查的候选反测试；它是本轮输入建议，不是仓库已有验收事实：

在 S² 上取实值、非负、积分为一的光滑帽函数 η_{ε,d}，其支撑趋于 d，并取 η_{ε,−d}(ω)=η_{ε,d}(−ω)。令

    h_ε=1/(4π)−(η_{ε,d}+η_{ε,−d})/2，
    α_ε=(δ_d+δ_{−d})/2+h_ε，
    f_ε=Hα_ε=j₀(k|x|)+cos(kd·x)−H[(η_{ε,d}+η_{ε,−d})/2]。

这里 j₀(t)=sin(t)/t，原点取连续值。检查 f_ε 是否为实值整 Helmholtz 场，并在每个固定紧集上 C^m 收敛到 j₀(k|x|)。检查其在 r=π/k、2π/k 两个简单零球面附近，能否通过带一致横截性的隐函数论证得到两个完整、严格嵌套、光滑闭零面。

若成立，则固定一个足够小但严格正的 ε，以两零面为原壁，取入射 f_ε、散射场零，可得到带非零原子入射的真实双壁相容对象。必须完整检查几何、壳本征函数、层势和出射条件后才能确认这一反测试。

这个构造改变了入射，不能反驳原单位平面波 N/CB。但它会否定“任意双壁相容角向分布都无原子”这一过强桥。确认或精确否定此测试后，立即回到 T_N；仅做出这一改变入射的测试不算完成本轮高难度目标。

### 3.2 真正候选：两对跖原子系数不能形成秩二

令

    K={α_e:e∈E_ent}，
    K_d=K∩[span_C{δ_d,δ_{−d}}+C∞(S²)]，
    K_0=K∩C∞(S²)。

由原子分布与光滑函数的线性独立性，α∈K_d 有唯一原子系数

    α=aδ_d+bδ_{−d}+h，  h∈C∞(S²)。

定义 A_d(α)=(a,b)。可以攻击以下候选双壁秩命题：

    dim_C A_d(K_d)≤1。                                          (T_rank)

等价地，对任何两组来自同一固定双壁几何的相容场，

    a₁b₂−a₂b₁=0。

T_rank 容许带原子的单个实值驻波方向，因而没有将 3.1 的实值反测试直接排除；它仍是未经证明、可以被否定的强候选命题，不是预设真理。

重建 C134 的精确时间反演：令 Cα(ω)=conjugate(α(−ω))，则在 K 上有反线性映射

    Tα=Cα−i[k/(8π²)]C F_α，

其中 F_α 是实际完整 FF4 远场，是光滑函数。检查常数、全部源及 T²=id，不把光滑修正删掉。

若原 δ_d∈K，则 δ_d 和 Tδ_d 的原子系数分别是 (1,0)、(0,1)，所以 dim_C A_d(K_d)=2。因而 T_rank 若由真实双壁几何证明，就排除原单位平面波，接回 T_N。

注意这里要求控制的是“奇异角向商空间的秩”，不是整个壳本征空间 E 的维数。不得假定 E 简单、直接限制其重数，或仅由有限维性推出秩≤1。

若 T_rank 过强，也可改用更弱但直接排除纯 δ_d 的机制。例如：若 (1,0)∈A_d(K_d)，选一个提升 α_*=δ_d+h_*∈K_d，则

    δ_d∈K  ⇔  h_*∈K_0。

h_* 在 C∞/K_0 中的陪集与提升选择无关。证明这个陪集非零可以排除原平面波；仅证明秩二仍可能存在，不能宣布已经构成原平面波反例。定义这个陪集或把问题重写成陪集非零，本身仍不是新进展。

### 3.3 可使用的临界角向 Gram 检验

对 S² 标准面积测度的正交归一球谐 Y_lm，记 α_lm=⟨α,conjugate(Y_lm)⟩。对两固定相容分布定义

    G_L(i,j)=Σ_{l=0}^L [1+l(l+1)]^{-1}
                         Σ_{m=-l}^l α_{i,lm} conjugate(α_{j,lm})。

每个有限 L 对所有分布都有意义，不预先假设 L² 或 H^{-1} 正则性。独立校准下式及常数：

    G_L(i,j)=[a_i conjugate(a_j)+b_i conjugate(b_j)]
                       log L/(2π)+O(1)，

    det G_L=|a₁b₂−a₂b₁|²(log L)²/(4π²)+O(log L)。

对 δ_d 与 Tδ_d，预期行列式主项严格为正。光滑角向修正对固定两场只贡献上述低阶项；这一点要证明，不能仅凭“光滑”口头删除。不能允许 e、h 或几何随 L 调整后仍机械沿用固定场的余项估计。

由实际双壁得到 det G_L=o((log L)²) 将足以证明 T_rank。但这仍是缺失的几何结论，不是球谐代数自动提供的上界。校准或证明末端蕴含，只是辅助工作，不是本轮主成果。

优先寻找完整两壁 Green/对偶关系、两个相关实相位或真实 Cauchy 数据对该秩二主项的限制。任何切断、换序、投影和无穷模态极限都保留完整余项。

必须明确指出新约束在哪一行同时使用两张完整原壁及相关 q/r，而不是对任意平滑核都成立。如果只是把旧缺口换了范数或矩阵，直接写明并改用另一条作用于同一个 T_N 的证明结构；不得凭新命名计为推进。

## 4. 怎样使用 Pharos，而不继承其停滞方式

重点研究 Pharos N 中的完整实际源、全共振空间投影和两原壁消费者：它们是否能提供 C134 还没有的约束，作用于指定入射的延拓或双壁相容性？只选择具有明确证明用途的对象。

必须区分：

- Pharos 的空间节点正则化参数 ε，与这里的角向截断 L，是不同参数；两个地方都出现 log，不能据此相互比较。
- 正分离量 δ_a²>0，不自动给某实际零弧的非零投影系数，也不自动给角向上界。
- 两原壁对同一响应的等价表达，不是两个独立不相容条件。
- 对奇异权能量算出正成本或发散阶，不等于原物理响应不允许支付该成本。
- 尚未保证存在的零弧、尚未保证非零的系数，不能成为一般 N 的默认假设。

若调用任何节点/能量工具，必须证明其与本轮角向分布或 T_N 的准确连接；不能为了“用上 Pharos”强拼两套公式。读后判断没有合适用途也可以，但需指出具体不相容的假设或未支付的连接。

不把补完 N11、再算一阶周期、重做旧空间源 Gram 渐近或增加接受事实数设成本轮替代目标。新的角向 Gram 校准也只是辅助，不单独满足本轮成功标准。

## 5. 必须保留的反测试与真伪纪律

C134 已指出的捷径要作为压力测试，而不是当作一般 N 已被否定：

1. 单个实际声软球的原平面波散射具有光滑法向源，并满足内部层势 S q=p，其整延拓仍有 δ_d 入射。因此“源光滑/内部解析⇒无原子”不能用。
2. 有限维分布核、解析平滑核、L² 正性和反线性对跖结构可以与原子核共存；它们不能代替真实障碍的范围约束。
3. 原平面波条件下的实虚相位/时间反演关联保留 δ_d、δ_{−d} 的奇异类；不能把平滑远场修正丢掉后宣称两次独立入射数据。
4. 局部化完整系统会产生对方入口/补源；不能将每个局部部分解释成新的独立单位平面波响应。
5. 仅对已在 L²/H^{-1} 中的 α 证明估计，不能应用于待排除的 δ_d。有限维空间里存在某个较弱范数的界，也不能自动提升到临界角向阶。
6. 不能穿过材料延拓“物理场”。数学 germ 的解析延拓与原场的合法物理定义域分开处理。

允许反驳 T_rank、推翻选定证明机制。辅助模型反例、改变入射的反例、实际指定平面波 CB 反例，必须分层报告。前两种不能宣布 CB 非唯一。

如果确实找到满足本轮全部原假设且 g_e=p 的精确对象，应立即冻结并完整核实其物理重建，不要因为原任务偏向唯一性而丢弃。数值近似、细连接管、有限阶匹配或未经验证的零点都不能充当该对象。

## 6. 实际研究、独立验证与 Archon Horizon

先做推导，再用独立验证逼近完整证明，不以“发起成功”或“模型说 correct”替代数学。

Rethlas 主会话应保持一条完整 T_N 证明链。可以比较候选方法，但选定后要深入推导；一个办法失败不等于整轮只交路线清单。记录首个失败等式和失败原因，避免在同一弱前件上反复循环。

得到承担新推进作用的候选定理后，冻结准确陈述、证明和依赖，用本机真实 Rethlas 验证入口作新鲜检查，保存真实请求和回执。验证上下文与作者上下文分开；不得将已读过作者证明的检查称为盲发现。重大修订后复核受影响的完整依赖链。

本机 Archon Horizon 可实际调用，满足以下条件后不必再次向用户申请本轮内授权：

- 已选出一个真正承担本轮新推进的定理，而不是只选容易形式化的校准恒等式；
- 非形式陈述、实际几何假设、分布/迹/配对的含义及证明依赖边界已冻结；
- 能说明 Lean 中证明该对象以后，原 T_N 链条究竟少了哪一步。

先检查本机已安装版本、现有项目和实际命令说明；通过该版本支持的入口，对本轮隔离目录中的指定任务运行。不要照抄其他版本命令，不重装、不强制升级、不改变既有 Horizon 项目，不把整个历史仓库交给无边界的全量形式化。

若正式调用，执行真实 Lean 构建及依赖检查，记录工具链/mathlib 版本、源文件、build log 和 #print axioms。已完成的正式定理不得有 sorry、admit、sorryAx，也不能把待证几何桥包装成新公理、类型字段、定义或未披露的假设。

若只能形式化“若 T_rank 则排除 δ_d”的抽象末步，准确标为条件性辅助定理；T_rank 仍开放，不能宣布 N 已形式化。形式化过程中出现的未完成文件同样不能包装成完成证书。

若关键分析基础尚未具备，允许本轮不启动 Horizon，但明确说明缺少哪一条可忠实形式化的数学边界。不要为了展示工具调用而消耗本轮主要资源。

本轮作者侧 verifier/Lean 检查与最终根级独立审计分开，不能自行推广为 canonical 已接受事实。

## 7. 成功标准与交付

本轮主要成功：完整证明 T_N，并给出从原同远场对到矛盾的闭合论证，或构造并严格验证满足全部原条件的相反精确对象。

有价值但仍是 CHECKPOINT 的次级进展：证明一个此前没有的新实际几何/源约束，严格排除一个明确、非空且此前未覆盖的物理子类，或关闭证明链中的一条真缺口。必须精确说明其假设、如何接回原对象，以及一般 N 剩余什么；不能把“假设缺失估计成立”写成范围扩大。

仅完成阅读、g_e=p 的旧等价、球谐校准、必要条件重写、抽象正性、形式化已有简单末步或有限模态观察，不算完成本轮主任务。可以如实保留为辅助材料。

若主命题未闭合，返回 CHECKPOINT：写出一条最前面的精确开放箭头；其上游哪些已严格支付，其下游怎样通向 T_N；另标明其他独立分支缺口。不得宣称“只差最后一步”，除非其他分支确实全部关闭。

输出目录：
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_135/

在隔离的新 author/* 分支追加本轮工件；不得改写旧轮、main、control/**、canonical、C064、PR91 或其他既有作者/审计工作区。保持 Pharos 原项目停止。普通发布只上传本轮必要工件及引用索引，不自合并；无现成写入授权时保留本地完整交付并说明。

交付以可读数学为中心，至少包含：
- RESULT.md：本轮裁决、准确范围、相对 C134/Pharos 的新内容、N/X/CB/SC 分别的状态和第一开放箭头；
- STATEMENT.md 与 PROOF.md：完整陈述及可逐行检查的证明；未证步骤显式标出；
- SOURCES_USED.md：真正使用的固定 commit/path、旧结果状态、适用假设与新推导位置；
- REVIEW.md 及真实验证回执；调用 Horizon 时附 FORMALIZATION_BOUNDARY.md、Lean 源和构建/公理记录；
- STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、CHECKSUMS.sha256；涉及计算的源代码与原始输出。

同一份文件可集中容纳简短记录，不生成重复状态报表。最终答复清楚区分作者证明、原生验收、形式化、独立根级审计；给出固定归档位置及实际回读结果，上传失败则如实报告。

完成这一轮后停止并交付，不自动新开 C136，也不恢复旧任务。现在从固定输入与 T_N 的承重步骤开始实际推导。

## proof

UNPROVED. The exact first unpaid arrow is exclusion of S_+r=p throughout D_+ from the original same-e correlated full two-wall q/r conditions at the single fixed frequency. The complete paid bridge, time reversal and auxiliary calibration do not supply this implication. See PROOF.md and RESULT.md for the precise CHECKPOINT boundary. No verified blueprint is created.