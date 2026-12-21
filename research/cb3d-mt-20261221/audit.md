# 独审边界、驳回与版本修复

**INCOMPLETE — OPEN · NOT_LEAN_FORMALIZED**

使用原生 Rethlas 的非作者证明审核。没有交给其他审核系统，没有 Lean 证明，没有任何一份把一般 CB 的 YES 或 NO 作为已证命题。所有 correct 只适用于该次提交的陈述及证明。数值、程序输出和作者侧的额外检查没有自动得到同一等级。

封账时共 52 个分区。有 31 份通过回执，其中 2 份已被后续的量词修订替代，现行按 29 份限域通过稿使用。另有 5 份驳回、13 次传输失败、3 份未投备稿。相同或重叠的数学内容不据此重复计数。没有待返回的请求。

## 怎样核对一条实际判断

[逐稿回执表](review-index.md)列出各分区的输入、判断、运行号和原始摘要。[status.json](status.json)按文件给出真实状态。每个分区名都是一个新问题 ID 的末段。原始问题、生成蓝图和归档中对应文件的关系可按 [native-inputs.tsv](native-inputs.tsv) 复核。

* 提交内容为 statement.md 和 manuscript.md，完整保留 request.json、scope.json、started.json。验证器实际输入在 prompt.md 中，包含这两个字符串。完整返回记录包括 verification.json、response-body.json 和 return.json。binding.json 的文件指纹、运行号、结束时间和一致性项只绑定这一版。
* 只有确定的公开服务返回、原生判断和本地绑定一致才标 correct 或 wrong。传输错误保留 error.json 和可取得的输入、transport.json。没有原生判定时，不把服务错误当作驳回。预组稿也不借用包含相近章节的其他回执。
* 生成侧基于 e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7，验证服务所用本地 Rethlas 为 887cc46427636bbdd235160a112f9a30ae81d040，保留原工作区修改。归档保留的是实际投递的字节、输入、回执及账本，不能仅凭代码版本号复原审核行为。各区的本地运行日志只公开哈希。
* 传输过程中数次遇到工作区路由发现失败或超时。相同证明的重新提交按不同 ID 存放。哈希相同表示审核对象相同，与结论种类无关。检索服务的 HTTP 500 也单独保留，不作为任何数学推断的证据。

## 已定位的数学错误

### 1. 仅凭缝上切向、误记移动面及缺少余项前提

[sparse 驳回](review-sparse/verification.json)中，旋转场 $(z,0,b-x)$ 在交圈处与壁相切，已经反驳仅凭交圈切向断言旋转轴唯一的做法。校正时从开面相切出发，靠解析延拓和无限阶接触传至比较面。埋侧支撑只移动所用差室的一面，反射贴片落入另一差集，不能给同一差室再加一次形导。补写 (10) 的实际不等式与截断矛盾，去掉未证端点旁论。见 [修订](author/mt-20261221/fix_sparse.py)和 [复审通过稿](review-sparse-02/manuscript.md)。

### 2. 归纳使用了已经被改动的邻域

[power 驳回](review-power/verification.json)中，前一步在 $S<|Y|<2S$ 做了修正，却要求下一步在 $B_{20S}$ 上精确保留原图。现稿只要求 $B_S$，旧场解析估计改用 $S/40$，指数级的固定损失纳入常数，再一次选定比例。见[修订](author/mt-20261221/fix_power.py)和[复审通过稿](review-power-02/manuscript.md)。

### 3. 联合端点表的起点量词

[budget 驳回](review-budget/verification.json)给出两个反检验。保持 $m=0$ 而增大 $M_0$ 时其总权趋零。取 $M_0=m^2$ 时，$m$ 趋无穷的正极限也被破坏。关于 (Z2) 的正下界允许依赖先固定的 $\kappa,M_0$，渐近在固定二者之后取。可对起点增大保持一致的是 (Z1) 与所需插值、回代估计。分方向必要性引用也已校正。

[budget-02](review-budget-02/manuscript.md) 和 [atom-02](review-atom-02/manuscript.md) 已按该范围复审。[djoint](review-djoint/verification.json) 与 [seam](review-seam/verification.json) 的原生回执按原样保存。它们含有可能误读为所有量词对 $M_0$ 一致的历史文字，索引将这两份旧稿标为 superseded。读其联合表时只用 [direct-joint-02](author/mt-20261221/direct-joint-02.md) 的修正意义，旧判定不能证明已经被反驳的强读法。

### 4. 不单调解析帽的相邻误差

[ring 驳回](review-ring/verification.json) 中的 (TR11) 把 $e^{-N_i}+e^{-N_{i+1}}$ 一律按前项计。已有 $N_i\ge N_0+i$ 不保证相邻递增。用 $\widehat N_i=\inf_{h\ge i}N_h$，既不动 $N_0$，也不降低有效指数 $K=\inf_i N_i/(1+\log(s_0/s_{i+1}))$。逐项证明和后续校准的核算在[作者复核](return-check.md)。[实相合稿](review-live-real/manuscript.md)及[差室合稿](review-rooms-04/manuscript.md)已包含这一步。原驳回仍针对旧的整份证明。

### 5. 输出频率大于单个输入频率

[cross-02 驳回](review-cross-02/verification.json) 针对 (CR2)。若两个频率都是 $n>0$，则 $(1+n)^{-1}>(1+2n)^{-1}$。在 $p$ 个输入的乘积中只用 $N_{\rm out}\le pN_*$，在输出球内以 $(p+c)D_{\rm out}$ 控制相应距离。固定 $K$ 后多付 $(p+c)^K$ 和求导带来的一个 $p$，仍可由关于 $p$ 的指数上界吸收。输出球变大时还要使用 (BR11) 的 Hölder 估计。此错误在作者核算和原生回执中分别被定位。[差室整合稿](review-rooms-04/manuscript.md) 的 (BR11)、(CR2) 在本次回执返回前已经改正。[修订后的原生回执](review-rooms-04/verification.json)已通过。

## 两份整圈合稿各自证明了什么

[复全阶稿](review-circle-03/binding.json) 的同一极限材料有两相全阶、绕数一和完整二重谱。它的稀疏点集由构造选取。即使两个实相在整圈上全阶相容，也无法从这份证明获得任一实相在可见开片上的精确恒等。

[联合预算稿](review-rooms-04/binding.json) 的相同原文先后三次传输失败，第四次取得完整回执。四次 manuscript.md 的 SHA-256 都是 `196c3d8343f022546080a15e013ab552eae8f1136ddba1dead75505d1e481842`。这次通过包括修正后的横向最佳逼近、整圈单实相构造、给定可和动圆、固定有限第二相和差室三重谱版本。各版本的前件分别保留。三重谱版本在固定角阶后有独立的物理失配检验。不能合并为两相全阶且通过全部角矩，也没有在同一几何上消掉 (ME2) 所用的全部测试。

[整圈实相稿](review-live-real/binding.json)也单独通过。该稿的 (10) 按 (EB7) 后的定义读取，(RG3) 的五个偶测试足够。不能用这份回执补上该稿未单列的 (PC11) 或更高阶的虚压力。后两者按联合预算稿本身的前件和实审结论使用。

[正侧壁稿](review-normal/binding.json)已通过，覆盖周期条件、法向延拓、(PA4) 全阶论证和带前件的 (PA10)。后加的 (ND1)–(ND2) 和历史范围比较不在该回执内。五阶周期方程有历史原型，见冻结的 [HT 交线作者稿](../cb3d-ht-20261220/author/edge.md) 对 R1401 的定位。这里按本稿实际重推的内容使用，未把周期方程本身列为新发现。

## 作者核对与原稿保留

* [Kelvin 的符号修正](author/mt-20261221/fix_kelvin.py) 在首次实际投递之前完成。保留未投原件，实际判定对应 [kelvin-02](review-kelvin-02/manuscript.md)。球面递推的对偶配对应取与 $R_{-l}$ 乘积的常数项，Wronskian 的导数用于证明该关系。早版和 [sphere-arc 现稿](author/mt-20261221/sphere-arc.md) 分存。
* [direct 的送审前稿](author/mt-20261221/direct-before-tag-fix/manuscript.md) 只属于早稿。该原生问题的 proof_steps 有两条指纹，第二条对应实际输入。复查应与 [实际绑定](review-direct/binding.json) 对照。
* (PA4a) 的独立符号复算保留 $j+4$ 自由度，给出与 (PA4) 相同的四阶反馈项。作者侧又作了交叉抽查。有关回执的结论以原生稿为限，不能用符号程序把无限阶必需的递推替换掉。
* [ND2 的范围核查](author/mt-20261221/normal-scope.md) 是作者补充。最初例子的双侧速度已经满足 HT 的 (G1) 假设。比较例只改埋侧速度，核对出与旧整盘条件的严格差异。没有主张原始 (ND2) 首次排除了该材料，另以[对数律分稿](review-log-02/manuscript.md)单列从物理问题到子弧必要条件、(ND2) 和埋侧变体的完整链。[分稿复审通过](review-log-02/verification.json)。带抛物面全阶推论的长稿 [defect](review-defect/transport.json) 以及同一分稿的[第一次请求](review-log/transport.json)是两次传输失败。对数律分稿没有复审长稿关于旋转带的全部后续应用。
* [回放目录](replay/README.md) 对八份正常输出、一份明确保留的旧失败及一份新增的符号输出逐项复核。最初的外散射读数和 Ritz 计算是诊断，没有作为任何严格终局的误差证书。

## 绝不能相加的结论

[整圈复全阶](review-circle-03/manuscript.md)不存在所需临界壁余项。[单点临界端点](review-critical/manuscript.md)证明的是正向蕴含及其等价条件。[单点预算](review-atom-02/manuscript.md)给出的是非匹配预算与饱和例。[辅助源下界](review-cost-02/manuscript.md)保留变量输入奇部，并不排除所有物理反馈。关于全圆零点、第二实相、差室角矩和局部抛物面的稿件还分别受各自假设约束。即使把每份局部证明都逐字核实，仍然缺少[同一件未被排除的材料上的发散估计](physical-gap.md)，或一般唯一性的全覆盖证明。
