# R2A16 完整局部 Gevrey 候选：新的独立整读意见

Reader: sub62；execution_backend: PHAROS。
Reading started: 2026-10-22 07:34:45 UTC（香港 15:34:45）。
Final fresh GM/manifest readback: 2026-10-22 07:51:17 UTC（香港 15:51:17）；claim/evidence 未变，仍 unverified、fact_id null，13 项 manifest 再次全部通过。
Status: **ADVICE_ONLY — WHOLE_OBJECT_NO_SUBSTANTIVE_GAP_FOUND**。
对象：作者 GM `58d4591043c22a62`，`workers/stage11r2a/public/local_gevrey_input/` 的完整 S/P/RESULT/SOURCE_READINGS/SELF_AUDIT。

这是上次逐壁安全预算交付之后，对新候选所作的一次完整独立读取。没有重做该安全预算，没有证明其建议的局部几何引理，也没有替作者修改或补写本候选。以下全部检查共同支持一个整包意见；没有任何小节被单独接受。

## 整体意见

我完整读过上述五个文件及自然报告，重新取得作者 GM 正文、三个实际原生前提，并核对了本候选使用的 Murthy 原扫描。**在这一个冻结版本、其明确固定几何和局部输入范围内，我没有发现实质性缺口。** 尤其没有发现以所求的一致 Gevrey 输出界作为假设的循环，也没有发现用固定球面上的旋转论证代替移动墙的系数递推。

固定一个实际有限 body 足以支持这里声称的独立移动图球：先固定完整逆、解析参考片、支撑、输入阶数/宽度和全部实、复间隔，再用输入范数给出有限 C6 小性和统一系数界，最后取得各输出宽度。该结论并未要求所有移动墙保持球面或解析，也未要求远端整壁为 Gevrey。固定 body 只供应参考几何与有限完整逆；移动墙的高阶估计在 P.1–P.7 中另行支付。

这仍是 **AUTHOR_UNVERIFIED** 候选。本意见不是 native verification、不是 fact，也不把 R2A17、带符号响应、Gevrey 自映射、控制费用或第二张完整零壁变成已得结果。没有调用 gate 或提交任何事实。

## 版本与 fresh GM/file 绑定

本次成功调用项目绑定的 `gm_get(58d4591043c22a62)`，返回作者 `stage11r2a`、kind `proof_attempt`、status `unverified`、`fact_id: null`，条目时间为 `2026-10-22T07:25:26.980769+00:00`。最初显式传项目名的调用返回工具错误；随后省略该参数、使用本会话已绑定项目取得完整正文。没有把失败调用或作者保存的回执冒充本次 fresh 取得。

实际检查结果：

- fresh claim 与作者 `GM_RECORD.json` 中 claim 完全一致。
- fresh evidence 为 59,504 个 Unicode 字符；经 `jq -j` 提取后与现有 `WHOLE.md` 用 `cmp` 逐字节相等，退出码 0。
- S/P/RESULT/SOURCE_READINGS/SELF_AUDIT 各完整文件均逐字包含在该 fresh evidence 内；五项分别核对，没有只比较摘要或文件名。
- `CONTENTS.sha256` 的全部 13 项通过，包括五个正文、WHOLE、绑定记录、两个 native 摘录和完整自然报告。
- `SOURCE_SHA256SUMS` 的全部 3 项通过：Murthy PDF、TXT、原来源卡。
- 两份作者 native9c 摘录，在去掉末尾换行后，均是本次 fresh native9c proof 的原样连续子串。没有把此检查描述成含末尾换行的全字节相等。

| 文件 | SHA-256 |
|---|---|
| S.md | `4f01f5c85aea1faa5c9d4fa7cd3cb3a8b183171e84d89da21aa725d5307f37ed` |
| P.md | `a305fb32a4e6dc36f7f31904b9a2ac8b3427ace01bf6371904d639375b949a39` |
| RESULT.md | `7aec944c9a17c36fea48626f359a74aaef77fe8ef8a31bea5ab86026a58a4d05` |
| SOURCE_READINGS.md | `2f5cee77fb8bab3bf6b17e2976c91e06514569199adbd2803427a5b092037fa5` |
| SELF_AUDIT.md | `39327d7cc49f7eb9aec4424434b07c81bf0c77bfb8fa900b522cf82907221d2e` |
| WHOLE.md | `11b5ea0ca2ce4ccb20aef819ffb3938829cee4b2a41c98e012cef05d2cc1492f` |

本次 fresh GM 完整存于 `subagents/sub62/R2A16_FRESH_GM.json`；三个 fresh native 返回及其 S/P 阅读副本也保存在同一 helper home，文件名前缀为 `R2A16_NATIVE_`。这些是来源读回副本，不是新增数学文本或事实登记。

## 支持整包意见的实质检查

### 独立图球、实际几何与系数

S(2) 以事先选择的支撑、s、ρ 和 δ 定义所有允许输入，未把球定义成后续构造的像，也未筛掉难以估计的 f。P(18)–(19) 的局部展平具有真实的 `(t+f)∂aν0` 与 `∂af·ν0` 项。P(22) 使用完整拉回 Helmholtz 算子；b 系数中的 Jacobian 与导数均保留，未假设系数与法向坐标无关。

P(11) 的多指标乘法权重、P(12)–(15) 的固定阶导数损失以及 P(20)–(23) 的矩阵级数足以给出只依赖输入的系数幅度、增长和椭圆性数据。对法向方程的除法系数，P(24) 调用的是已经给定的正下界 a33≥λ0 和实际乘积/倒数配方，没有使用解的高阶范数。

P(25) 把输入球控制转成 native9c 所需的 C6 ambient 小性，另有完整逆的 Neumann 半径。P(26) 保留原单位平面波的固定负载和 **完整** K*。ambient isotopy 作用于整个材料、整壁和自身外域，足以保留原 CB 条件。没有把闭腔补空间逆或极限点口场放到 K* 的位置。

对 native710 模型，我重新核对了 smoothed minimum 在分离活跃约束处的精确不变性、内调谐映射在外球附近为恒等，以及最终正 h 选择后零点片与完整口/圆角的正距离。因此这里确有一个实际有限 body 的解析参考片。后续移动片则由新的展平估计处理；没有从固定 j 的极限收敛推出统一阶乘界。

若选择实际 q* 作为参考坐标，P.1 先在普通解析几何坐标、f=0、s=1 下运行同一论证，再构造解析逆，次序不循环。此时参考坐标自身的常数已经包含该固定物理场的信息；不能把“增长常数与当前解的幅度分离”读成与所有参考场/共振几何数据无关。

### 一致有限阶 Dirichlet 入口

P.2 的冻结 SPD 系数、线性变换、零迹奇延拓与 Fourier 估计针对局部有限阶范数。非零迹的 H3/2 lift 在这里是有限阶辅助输入，并非全局非齐次 DtN 的 Gevrey 假设。P(27) 的小半球吸收系数变化和低阶项；局部 Poincaré 使用紧支撑切向区间，无需假定全局 Helmholtz 正能量。

P(29) 的 cutoff 只被微分至二阶，常数不随递推阶数增加。正文允许选择共同 R=R0/2，兼容此前的半径条件和所有预留片间隔。P(30) 及 native9c 的有限差商机制供应 H1 弱解的局部 H2 入口和逐有限阶光滑性，没有在开始递推之前假设未知的全阶统一估计。

### 切向递推、低指标与完整法向递推

我逐项核对 P(32)–(43)，而非仅据 Murthy 的结论判断它们。

- `d_m` 的导数类型正是对 m 阶切向导数应用二阶局部估计所覆盖的类型。P(33) 包含二阶、一阶、零阶系数的全部切向 commutator。按 |β|=j 求和的多指标二项式系数为 `binom(m,j)`，没有遗失随 m 增长的方向数。
- P(34) 中下标 `m-j-l`，l=0,1,2，正确保留较低阶项直到 -2。P(35) 与负下标阶乘约定兼容。换半径的有界幂因子与 cutoff 阶数比同时计入 C5，不能只孤立使用文字中的单个 2 或 9。
- P(36) 的求和确实可能到 m+2，因此 P(37) 对 -2、-1、0 三个起始指标的控制是必要的，且已给出。M 含 E+J；F=0 不会抹掉实际非零解的起始 H2 范数。P(38) 的几何级数与 forcing 比均由已选 λ、M 支付。
- P(42) 对除法后的系数保留所有 β，包括法向系数导数。归纳顺序“先总阶 n，再同阶法向次数 j”有效：同总阶项只出现在 |γ|=2、β=0，且法向次数下降；其余项总阶下降。P(43) 的 τ 因子和 AN/B 级数共同控制整项和。

P(44)–(46) 的 Sobolev/边界取值成本是固定导数移位，不是阶数增长的隐藏常数。Js,2 与 Js,1 分别支付固定移位；随后真正求和多指标得到二维 `(1-Br)^-2` 和三维 `(1-Br)^-3`。所以这里的输出是所声明的 summed Gevrey norm，不只是逐阶导数属于同一类。最终幅度对 E+J 线性，增长/宽度来自系数、forcing 增长和固定片间隔。

### 实际 q 与全非齐次 outgoing DtN

原物理场在 P(47) 使用完整原负载的 H1 估计和有限入口取得 E；零迹时 P(48) 的 `sqrt(a33)∂t u` 是物理标量法导，不是面积密度。

对任意完整迹 b，P(49) 先在整个固定截断外域使用 H1/2 lift 与完整 Bf 逆。这里的全局迹范数不可删除；它明确支付远端粗糙迹对局部片的响应。其余局部输入只需 Vmid 上给定 ρb 的 Gevrey 范数，未附加整壁 Gevrey 条件。

P(50) 的常法向局部 lift 使余项满足零 Dirichlet 条件，forcing 保留全部系数 t 依赖。P(51) 明确支付 b 的两阶切向导数及宽度损失，P(52) 同时保留 lift、forcing 和完整外域解的起始范数。P(53) 的

`sqrt(a33)∂t u + Σa a3a/sqrt(a33) ∂a b0`

是完整非零迹法导公式；没有错误地套用零迹简化。CΛ 的线性右端因而与 S(4) 相符。局部光滑性来自真实局部 PDE 和起始 H1 范数，而不是“远端核光滑，所以自动 Gevrey”的推断。

### 完整 Green/FF4 核及复观察变量

P(54)–(59) 对整个指定复观察集合使用正分离和固定平方根分支。自由基本解的整壁迹有统一有限 H1/2 上界；校正项是完整 `Ef[Φ|Γf]`。没有遗漏非解析远端墙，也没有把其作用扔进一个未估计的 smoothing error。

P(59) 把该完整校正的起始范数送入齐次零迹递推。观察变量的 holomorphy 来自完整迹载荷及固定有界线性求解器；随后对每个有限源导数使用观察变量 Cauchy 界，再求和源权重。故 P(60) 的同一源宽度不随 β 变小，这一步不要求源变量为解析。

P(61) 的 test-plane 负载保留完整 TR、有限球迹常数和 K*，且方向限于复特征二次曲面的指定有限紧集/图册。native9c 的完整 Green reciprocity 与 FF4 核式支持 P(62)：前导因子已经是 `exp(ikr)/(4πr)`，核本身没有再乘或除一个 4π。test planes 只用于数学核的表示，没有新增物理入射数据。

原 R2A15 观察集合确为完整外部实观察 collar 的复邻域，虚宽小于其源间隔的一半；本候选 P.6 覆盖这个集合而没有删去其中某段。一般化表述仍受 S 中明示的分离、分支与坐标余量限制，不能外推到源观察碰撞或无界复观察域。

### 实 q 逆、面积、运输与非零环带除法

P(64)–(66) 只用 native9c 的有限 C6→C1 连续可微性来选共同像域、奇异值下界和输入边缘余量。它们没有承担 Gevrey 逆估计。

新高阶逆成本确实在 P(16)、P(67)–(70) 支付。分块阶乘不等式保留 Gevrey 阶数 s；隔离最高阶 DQf 项后的正系数标量 majorant 包含 L、AQ、BQ。其有限盘 contraction 和 Cauchy 系数界控制的是实逆的 jets。只有标量 majorant 全纯，正文没有让 s>1 的实际 q 或 Zf 作未经证明的复延拓。

P(69) 的统一实中心界、P(70) 的 ηw 限制，以及 P(71)–(73) 的有限运算清单，分别支付了 inverse、composition、metric inverse、正平方根、Jacobian 和 reciprocal 的宽度损失。μmin 在取倒数之前已给出。核运输使用的 composition 增长常数不依赖外函数幅度，因而不会把观察 Cauchy 因子变成 β 依赖的源宽度。

P(74) 以真实 `μf dw=dSf` 抵消密度分母，所保持的是物理面积均值；没有固定面积替代。线性依赖 rhat 的范数在乘法和复合配方中保留。P(75) 的除法仅在固定正内半径的实际 q 环带上进行，并明确区分在实际坐标和参考坐标中的预算。

为核实“预定环带不被缩掉”，我另读了 R2A15 的定义范围：它们本来就是一个实际 q* 坐标盘内的紧嵌套环带。P.7 的 Q0=identity 版本在其外保留共同余量并缩小 δ，故不必用另一组较小环带替换原输入。这里未使用 R2A15 的未完成响应论证作前提。

## 假设与结论的边界

本候选的独立假设是固定合法 body、一个实际横截 q 零点及解析局部参考片、固定完整逆和有限迹/形变常数、输入 Gevrey 球、正几何间隔与指定有限复观察余量。这些不是待证的一致 q/DtN/kernel/inverse 输出界。native710 给出所述实际模型；native9c 供应有限物理依赖；高阶估计是候选自身的新论证。

所有宽度经历有限次缩小，且只在固定数据下声称正值。K* 进入起始幅度与允许 δ，并可经实际 q 的幅度、参考 chart 和 σ 进入逆/运输成本。因此这个整包并没有证明：

- h→0 或口部/片间隔/观察分离退化时的统一界；
- 混合 carrier 的完整二阶振荡余项或 prescribed-amplitude 两 Gevrey 阶物理步骤；
- 衰减常数与 carrier 增长常数之间足以实现自映射的比较；
- 完整 signed right inverse、同设计 target price、可求和迭代或整张第二零边界。

这些是明确未覆盖的下游义务，不是本地输入定理通过增加假设藏起来的结论。R2A17 未被本次审阅，也未从本意见获得任何正确性信用。N41 的成本范围不因局部正则性而被解除；本任务没有重审或改变 N41。

## 本人本轮来源账本

下列范围均为本轮实际读取，不继承作者、上轮 helper 或主代理的阅读信用。最初若干合并工具输出被截断，相关必读正文随后均以有界范围重读；不以被截断的输出计完整读取。

| 来源 | 本轮实际范围 | 本意见中的作用与边界 |
|---|---|---|
| 本任务文件 | 全部 | 只做整包 ADVICE_ONLY 读取，禁止 gate/证明修补/后继操作 |
| PROBLEM.md | 全部 74 行 | 固定 k/d、单位 p、完整 CB 条件、全复 FF4；未改原题 |
| expert_guidance/GUIDANCE.md | 当前文件全部 276 行，分段补齐 | 读取当前方向与历史使用限制；未作 root 策略动作 |
| local_gevrey_input/S.md | 全部 176 行 | 四项结论与完整量词 |
| local_gevrey_input/P.md | 全部 865 行，P.0–P.8、(11)–(75) | 逐段独立核对承重估计；不是仅阅读摘要 |
| RESULT / SOURCE_READINGS / SELF_AUDIT | 分别全部 43 / 86 / 74 行 | 与 S/P 的声称、来源与限制一致性；自审不是独立证据 |
| ASSIGNMENT.md | 全部 30 行 | 核对原作者交付范围 |
| worker_report/stage11r2a/20261022T072538Z.md | 全部 182 行 | 自然交付、版本与范围；不继承其 source-read 信用 |
| fresh GM 58d4591043c22a62 | 完整取得；五正文完整读并逐项绑定 | status unverified、fact_id null；不登记新 fact |
| fresh native710：`710f3a7e2925744b` | S 全部 284 行；P 1–115、326–518，即 §1 和 §§4–5 | 实际有限 body、精确球片、完整问题、实际零点与正间隔；未新读完整 transmission/Schur 证明，不将补逆代替全逆 |
| fresh native9c：`9c6765dbbdd8695f` | S 全部 121 行；P 339–414、864–1135、1236–1345，即 I §2、II.1–II.2、II.4–II.5 | 完整 Green/FF4 核、固定弱形式/负载、有限正则性与物理法导/shape 图；未新读 II.3 全证明或无关 rank/历史附录 |
| fresh nativeedce：`edce6d1507222d53` | S Part 1 全部及上下文（S 1–170）；P 8–109、238–366，即 §0、§2 | 完整 outgoing/Green/source/FF4 约定；未声称新读其完整矩阵、torque、collar 与 rigidity 证明 |
| R2A15 gevrey_bandwidth | S 1–155；P 1–150 | 仅核预定参考盘、环带和完整观察集合；未继承其未完成响应或把旧 proof 当本候选高阶输入 |
| LOCAL_GEVREY_BOUNDARY_SOURCE.md | 本轮只核源清单 hash；未重新整读 | 上轮来源卡仍是 advice；不以它代替本轮 primary 阅读 |

本轮主要外部原件为 M. K. Venkatesha Murthy, *A remark on the regularity at the boundary for solutions of elliptic equations*, Annali della Scuola Normale Superiore di Pisa, Serie 3, 15(4) (1961), 355–370，标识 `ASNSP_1961_3_15_4_355_0`。本人重新打开了 [Numdam 原记录](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0/)，核书目信息；数学读取使用项目缓存的原扫描。

- **亲看原扫描 printed pp.356–370 的全部十五页**，即缓存 `Venkatesha_Murthy_1961_page-03.png` 至 `page-17.png`，逐页图像显示。p.356 序列条件，pp.358–360 admissibility/定理/范数，pp.361–366 切向递推及 Lemmas 3.1–3.2，pp.367–370 法向递推及 Sobolev 转换均重新核对。
- 另外读取缓存 TXT 的 1–230 行，其中包括 p.355 引言；**不声称本轮重读全部 645 行 TXT**。缺失公式以原图为准。
- 原件中的序列位移、有限阶 admissibility 与法向系数项和 P.0 的引用相符；本候选另写了它所需的标量递推和起始范数，未把原件的定性类归属直接当成移动族的统一常数。
- PDF SHA-256：`1b01fca4fb1832b5cdac646317c2da16f9bf77b4cb3be01dddb64455a2246599`；TXT SHA-256：`d92c72a35c383eb8f9a298e6d3a8da02c29e373b41ee2d2d320b5fab1b9d5f68`。
- 本轮没有重读 Kukavica–Vicol、Friedman、Magenes–Stampacchia 或 Morrey–Nirenberg 的完整原件，也没有把它们作为新的未检查承重黑箱。没有新做 corrigendum 搜索，不继承作者的该项检索信用。

## 执行边界

本次只写指定意见文件及 helper home 的来源读回副本。没有改 S/P、作者 packet、global memory、fact graph 或 worker 私有记忆；没有数学计算、actor、gate、消息、上传、Git、root strategy、模型/账号/Goal 或 2D 动作，也没有自动后继。n43 的唯一 N41 gate 未被触碰。

**唯一整体结论保持：本冻结 R2A16 局部输入候选未见实质缺口，ADVICE_ONLY；没有 native 接受，也没有下游 signed-response/整壁闭合结论。**
