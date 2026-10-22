**R2B33 相对标量代价：完整对象独立阅读意见**

execution_backend: PHAROS  
reader: sub62  
date: 2026-10-22，UTC 07:04–07:13（香港 15:04–15:13）  
status: ADVICE_ONLY  
whole_object_opinion: **WHOLE_OBJECT_NO_SUBSTANTIVE_GAP_IDENTIFIED**  
native_acceptance_of_reviewed_object: none  
automatic_successor: false

已完整阅读指定的 S、P、RESULT、SOURCE_READINGS、SELF_AUDIT 及自然报告，并定向核读真正承重的原生事实和解析边界主来源。对这一个完整对象在其明确陈述的条件范围内，未发现实质证明缺口。这是独立阅读意见，不是原生 verifier 的正确性结论，不新增事实，也不把该稿变成可供下游引用的已接受前提。

被审对象为 `workers/stage11r2b/results/launch-20261022/C_RELATIVE_SCALAR_PRICE/` 的五文件整包，GM `d6fff0c4df14375b`。本轮原生 `gm_get` 确认 `kind=proof_attempt`、`status=unverified`、`fact_id=null`。原生 evidence 与本地 `NATIVE_GM_EVIDENCE.md` 全字符串相同，五份文件的各自完整正文也逐一原样包含在该 evidence 中。意见适用于下列哈希绑定的整包，没有只认可若干公式后略过其余结论。

该稿的有效结论是：固定解析观察体 B、固定完整齐次延拓 collar，另给一个实际内体 D 在整个该 collar 上的强误差 e，则一次小的实际平行外移可使精确 A36 标量相容修正具有固定解析半径下的 O(e) 代价，其完整出射目标也有固定实、复 collar 上的 O(e) 上界。这里的 O(e) 常数没有被证明小于一；该命题没有给出残差收缩、内体物理实现或第二张完整零壁。

以下位置均指本轮实际读到的文件行号。S/P/RESULT/SOURCE_READINGS/SELF_AUDIT 均位于上述被审目录。

| 承重检查 | 实际位置 | 独立检查结论 |
|---|---|---|
| 原物理问题和实际移动几何 | S 9–62；P 9–42、453–461 | k、d 预先固定，p 的系数恰为一。D 保持不动；B_t 是实际平行体。法向满足 N_t(y+tN)=N(y)，面积是 J_t dS。完整材料、壁、外域和 shell 的连通性通过固定 D 的环境同伦保持；后续实标量图只被宣称为合法观察壁。 |
| 完整外域逆的一致性 | P 44–94；原生 9c proof 186–252 | 保留所有球面 DtN 模式。在固定域上，完整弱逆的有限界与 O(t) 系数扰动给出 Neumann 条件 M C_form t_pre≤1/2；incoming 由共轭获得。这里没有使用 D 的共振逆，也没有反演材料内的实频 Dirichlet 问题。 |
| 强 collar 输入到解析小量 | S 23–37；P 96–141 | w=U_D−U_B 在整个 C_8a 上满足齐次 Helmholtz。四维调和提升 exp(ks)w 给出固定较小 collar 上的阶乘导数界及 O(e) 复延拓；不是从有限 Sobolev 迹范数直接推断解析性。固定正距离使常数与 D 的微结构无关。 |
| 移动解析边界上的外域 lift | P 143–259 | 主来源的局部解析估计适用于纯 Dirichlet Helmholtz；移动解析图的半径、系数解析模量、非特征法向系数与局部 H² 常数均可固定。证明明确结合完整 H¹ 外逆，先取得边界阶乘估计，再作跨壁 Taylor 延拓。 |
| 全壁延拓的拼接和有限半径损失 | P 210–254 | 先在完整法向乘积图中拼接真实两侧 collar，重叠各连通分支都遇到已知外侧；再以内点实中心球拼接复 tube。证明没有假定任意复边界球重叠都会遇到旧外域。只使用有限次半径缩小，最终 ρ、b、τ 在 D、e、t 之前固定。 |
| 完整 incoming 形状导数和符号 | P 261–334 | 导数边值是 η(Q−R)，没有冻结 DtN。法向、曲率和面积项全部保留；在 T=R=0、η=1 的基点得到 β=Im(bar(q)Λ_B^-q)。对同一复 q 使用双线性 transpose reciprocity 后，完整积分确为 −p_q。q 不恒零与全外域唯一性给出 p_q>0。 |
| 实际 D 的统一展开 | P 336–391 | 用实际解的相减比较 E_t^-T_t 与 tE_B^-q，避免假定未证明的解析算子参数微分。得到 δ_t=tβ+O(e+t²)，以及完整 FF4 平方范数的 P_t=t²p_q+O(te+e²+t³)。J_t 的变化进入积分误差；没有留下仅对固定 D 有效的隐藏余项常数。 |
| 定量分母和解析标量代价 | S 115–145；P 393–461 | c_*、t_0 的选择真正使 C_*(e+t²)≤p_qt/2；实际面积至多 2A_Σ 给出平方分母的 t² 下界。σ=P_tδ_t/∫δ_t² 是真实实值函数和最小 L² 解；分母是空间常数，不制造解析空间中的局部极点。 |
| 完整出射目标、原载荷和范围 | P 404–435、463–515 | Z_t=U_(B_t)−U_D−E_t^+(Q_tσ_t) 是同一单位入射下两总场之差再减出射 lift；没有把 −U_D 当出射场。原载荷 j_p、全部壁、实际流体和全复 FF4 保留。U_(B_t)−U_B 的 O(t) 项被明确计入预算。 |
| 两种修正及非收缩边界 | S 170–197；P 517–586 | canonical 修正留下明确一阶目标；常数修正可去掉该人工一阶目标，但其真实几何合成也一阶撤销准备位移。两项结论和各自适用的联合极限均在正文中支付，没有从小费用偷换为收缩。 |

最敏感的数量关系已逐项核对。令 m_t=∫_(Σ_t)δ_t、D_t=∫_(Σ_t)δ_t²。正文先固定

    c_* = min(1,p_q/(4C_*)),
    0<t_0≤min(t_pre,b/4,1,p_q/(4C_*)),
    0<t≤t_0,  0≤e≤c_*t,

再得

    m_t≤−p_q t/2,
    D_t≥p_q²t²/(8A_Σ),
    ||σ_t||_Aρ≤(8A_Σ C_P C_δ/p_q²)(e+t)^3/t².

这里不是假定固定正的离根分母，而是同时支付趋零分母和 P_t 的二次小量。t=e/c_* 只在正 e≤c_*t_0 时使用；它无需 e≪t²，也不提供这个更强条件。A36 的精确身份 ell_t(T_t)=−P_t、ell_t(Q_tσ)=∫σδ_t 与 shell 的 Im∫bar(T_t)Q_t=0 相容。j_(p,t)=∂_Np−Λ_t^+(p|Σ_t) 保留原平面波，Im∫bar(T_t)j_(p,t)=−P_t 的负号一致。

几何合成的检查不能只看校正场。正文的 canonical 选择满足

    s=p_q β/∫_Σβ²,
    σ_t=t s+O_Aρ(e+t²),
    Z_t=−t E_B^+[q(1+s)]+O_X(e+t²).

其真实新观察图是 y↦y+(t+hat(σ_t)(y))N(y)，见 P 453–461。P 545–562 证明一阶目标为零恰当且仅当 β 在全 Σ 上为常数。β 非常数时，若存在实际 e=o(t)、t→0 序列，该目标有明确非零的 O(t) 主项；这是条件性检验，没有制造该序列或声称每个 B 都满足 β 非常数。

常数实解 σ_t^c=P_t/m_t 则满足 σ_t^c=−t+O(e+t²)，其 lift 的余项为 O(e+t²)。由于 N_t=N，连续两次实际平行移动精确合成为 t+σ_t^c=O(e+t²)，所以小目标同时伴随准备位移被一阶撤销。不能把它记为一项独立、可保留的外壁改进。无论采用哪种选择，正文均未估计新完整实零壁的非线性残差收缩。

关于唯一新增的解析边界来源，本轮亲读了 Costabel–Dauge–Nicaise 的 [arXiv:1002.1772v3](https://arxiv.org/abs/1002.1772v3) Proposition 2.1，以及其 [Part I: Smooth domains](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf) 的实际证明范围。P (19) 与来源有限解析估计的导数阶、Dirichlet H^(l+3/2) 数据和 H¹ 低阶项相符。Remark 2.6.8 明确列出所需常数依赖，P 178–208 对本小平行族逐项满足；法向恢复、非齐次边值和有限覆盖也在主来源内。来源的多面体加权结论没有被误用。

原生事实和 seed 的当前范围已重新核对：

- `be009316fe50f7a8` 的完整陈述本轮由 `fact_get` 重新取回并亲读。冻结的 AUTHOR 文字是接受前的历史正文，不能覆盖原生 fact 身份。该事实给同一个实际 D_h 的固定完整复 collar 误差 ≤Q_m+E_m(h)、正的外间距、实际 conormal 零点及每有限设计的几何尺度；没有给误差对 h² 的速率。
- 对这个固定环面 B，可在其固定 K collar 内选定更小的 C_8a，并保留 8a 小于固定外间距。固定复邻域上的 Cauchy 估计即可作任务要求的范数接口 e≤C_seed(Q_m+E_m(h))；C_seed 只取决于这次固定 collar。该观察只说明 accepted seed 与本稿假设的准确衔接，不更改 seed，不补出 h² 比较，也不代付 changing-body 逆界。
- `3079f11ab880c409` 的完整陈述和 scalar/radiation/incident-work 证明范围已亲读。本稿使用的是精确标量相容性；该事实的 range closure 至多在所述 H^t、t≤1/2 范围，不给解析目标的有界控制逆。本稿 P 472–475 正确保留了这一限制。
- 修订 N37 `91c17995419db195` 的完整陈述已亲读。它是固定实际 body、固定 observer、固定 annulus/profile 的双向归一化物理响应，其归一化几何费用发散。它没有成为本稿的新前提，也不能自动把这个 O(e) 外壁预算转成同设计、同尺度的内体物理修正。
- `edce6d1507222d53` 只用于完整外域解、Green/FF4、符号和唯一性的基础范围；`9c6765dbbdd8695f` 只用于固定完整逆及有限阶局部稳定性。本稿另行支付解析半径，不把 9c 的有限光滑形状结论升级为解析族定理。
- `c9b870abbc056ca4` 的完整陈述已亲读；它仍对每个固定球的指定强解析邻域保有任意合法 CB 竞争者的完整量词。本稿的条件性标量费用不会与此唯一性范围冲突。

被审 S 208–213、P 609–621 和自然报告中把此前 seed 称为尚未接受，是稿件冻结时间留下的状态文字。本轮按任务提供的新事实重新确认了其接受身份；这些旧文字没有构成数学证明缺口。它们原来只作条件范数换算，本稿不以 seed 作者稿为前提。相反，seed 的接受也没有传递给这份 scalar 整包。

尚未解决的下游事项是实际误差相对内体安全尺度的比较、内体 control 的选择和范数、conormal 除法与共振响应费用、原单位入射下的物理实现、完整非线性余项、下一步共同定义域上的强误差，以及几何变化的可求和性。这是本稿明确列出的范围边界，见 S 199–218、P 588–638；不是本次整包意见发现的新缺口。这里不据此修补命题、提出新定理或启动后继。

**实际阅读账本。** 以下为 sub62 本轮本人实际展示并阅读的范围；取回整个长对象不等于阅读整个长对象。

| 对象 | 本轮亲读范围与作用 |
|---|---|
| 指定 HELPER_RELATIVE_SCALAR_WHOLE_READ.md | 全文 1–12；限定本轮任务和禁止动作。 |
| PROBLEM.md | 全文 1–74；固定原题与当前方向覆盖。 |
| OPERATOR.md | 全文 1–339，经首读及分段补读；用户语言、当前三维方向和历史覆盖关系。 |
| expert_guidance/GUIDANCE.md | 全文 1–267，另以 1–135、136–267 分段消除大输出截断。 |
| S.md | 全文 1–225。 |
| P.md | 全文 1–638，以 1–215、216–430、431–638 连续读取。 |
| RESULT.md | 全文 1–75。 |
| SOURCE_READINGS.md | 全文 1–164。作者的阅读信用没有移作本人信用。 |
| SELF_AUDIT.md | 全文 1–88；自审不是独立意见的替代。 |
| worker_report/stage11r2b/20261022T064505Z.md | 全文 1–178。 |
| GM d6fff0c4df14375b | 原生 claim/status/links；evidence 的五正文已逐一完整阅读并与本地精确比对，整 evidence 字符串同一本地冻结本。 |
| fact be009316fe50f7a8 | 原生 statement 全文 1–168；未重读其长 proof，不新审 seed。 |
| fact 3079f11ab880c409 | 原生 statement 全文 1–227；proof 217–360，含 closure 限制、完整 scalar/flux/source 范围。未重读其前部 adjoint/range 分类证明。 |
| fact 91c17995419db195 | 原生 statement 全文 1–141；未重审修订 N37 的 proof。 |
| fact edce6d1507222d53 | 原生 statement 1–110（所需 Part 1 在 45–61）；proof 1–109。后面的 torque/crossing 结论未调用，也未通读。 |
| fact 9c6765dbbdd8695f | 原生 statement 全文 1–121；proof 181–259，固定逆的实际承重段在 186–252。未重读 rank/singular-kernel/transversality 主证明。 |
| fact c9b870abbc056ca4 | 原生 statement 全文 1–200；只核范围，不重证。 |
| literature/papers/1002.1772v3.txt | 599–665；局部 §2 设置、Proposition 2.1 及邻近范围。arXiv 官方页面另核当前列出的 v3/期刊信息。 |
| workers/stage11r2b/downloads/CoDaNi_Analytic_Part_I.txt | 4378–4415、4702–4782、5000–5635；覆盖边界椭圆性、基础 H²、解析归纳、法向恢复、非齐次边值、Remark 2.6.8、Theorem 2.7.1 及其有限覆盖证明。5148–5167 另补读，消除一次合并输出的小段截断。 |

Part I 的公开 URL 浏览请求超时，本轮使用作者已保存的原始 PDF 对应文本，并核对其 PDF/text SHA-256 与 SOURCE_READINGS 中给出的值完全相同。没有把抓取失败描述成已在线读到 PDF，也没有重做 Murthy 搜索。未声称通读 A37、N39、R2A14、N41、seed proof 或历史 Rethlas 全库；A37 的导数公式与 N39 的 lift 思路在被审 P 内已自包含重导，故本轮只核其真正外部来源，不转借其他 reader 的整读意见。

原生读取的初次显式 project 参数调用返回通用错误；按 reader 已绑定项目的接口省略该参数后，`fact_get`、`gm_get` 均正常返回。未更改配置或服务，未据此判断为数学失败或后端停机。

**固定字节绑定。** 下表是本轮读取后的实际 SHA-256；正文 GM 包与读取文件相符。07:13 UTC 收尾再次核对五正文哈希均未变化；再次原生 gm_get 的 evidence 也未变化，仍为 unverified、fact_id=null。

| 文件 | SHA-256 |
|---|---|
| HELPER_RELATIVE_SCALAR_WHOLE_READ.md | `b7ba6165591d5eebba017f92bedde189c9ece7b92905ffaf30e499c82fa210ed` |
| S.md | `2207e0b053acd28043ce7bb521191779846ea8cb0a184a9ca82f8bd7be087250` |
| P.md | `298085f7d89b8a534df09d376557d05ca2d55941626edb49c75107889360c942` |
| RESULT.md | `cf7eb6c9f6b0ac79d0023d504e5500ff06bbe8eceaa8baab3302f07837a73aef` |
| SOURCE_READINGS.md | `7c947b94bce3fce7c8ddcfcceb56086c7ccf8ee9bef2cc0bde1bed62dc1a8b3d` |
| SELF_AUDIT.md | `0a900b1ef4050cc54e1fba540952e43ef79678c81b52672baff1ea296f2edb5a` |
| worker_report/stage11r2b/20261022T064505Z.md | `95bfec600170d3589046e76b64187f8397d6c7a14bae5f2fd0f3119ec91914dd` |
| NATIVE_GM_EVIDENCE.md | `149183486e4ef5ab9708a2dad16a088896ef400dab34ed9923dce40be6463519` |
| literature/papers/1002.1772v3.txt | `93f811f6c2315fff6bedec1af91250ee3fd0fe6a19c46feec2e3ae3a13da236e` |
| CoDaNi_Analytic_Part_I.pdf | `768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c` |
| CoDaNi_Analytic_Part_I.txt | `6fabd500ec077fde65bed97205d8ce69dd20e081b5bbc8f5fcdb7bf9ccd6088e` |

本轮只写此指定 ADVICE_ONLY 阅读卡。没有修补作者包、fact_submit、新 actor/gate、数学计算、外部消息或上传、私有 worker memory 访问、根策略记录修改、模型/账户/Goal/二维操作。没有自动后继任务；本轮在交付此卡后自然结束。
