# C140 compact-cut：实际调用原件与原始审查恢复

execution_backend: PHAROS  
reader: sub58  
task: tasks/launch-20261021/helper_c140_original_review_and_mechanism.md  
status: HISTORICAL_SOURCE_AND_ORIGINAL_REVIEW_RESTORED；历史理解与来源恢复，无新定理或新 gate。  
date: 2026-10-21 UTC（香港时间 2026-10-22）

**已补齐指定缺口。** f0504a2b98a31670 实际调用的 C140 原件是固定 `c7189317c2cfe897a3077d80c41489dd2d02114f` 的 `candidate_001/files/math/PROOF.md`，其中完整 Lemmas 5.1–5.2 是原行 465–591。实际原始审查是 `review_001`、run `20261015T114133Z_bedc304362fe`；原请求已完整保全并作逐字绑定，其个人阅读范围见第 2 节；实际响应正文、native verification 正文及全部相关版本绑定已恢复并实读。原 verdict 为 **correct，critical_errors=[]，gaps=[]**。这不是从 ACCEPTANCE sidecar、C142 后继审查或 f0504 新审查推算出的信用。

原审查支持的完整 C140 历史定理与该 compact-cut 输入保持高可信；本卡不重新证明或重审整库。其正面贡献是：在保留整个有限切口、所有径向无穷端、局部分歧和非 proper 投影的条件下，将**完整实际场的两相位增长界**变成**通过物理实点的共同零曲线径向常值**，从而把任意实际零壁的局部问题归约到可独立排除的整张坐标层。

## 1. 精确原件、版本和实际 run

本项目内只读镜像：`materials/rethlas-history-20261021/repository.git`。精确共同历史路径前缀为：

```text
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/
```

- 数学原件：上述前缀下 `candidate_001/files/math/`，固定 commit `c7189317c2cfe897a3077d80c41489dd2d02114f`。
- 原始审查与接受绑定：同一前缀下 `final_001/files/math/`，**首次归档 commit `fd8d23eb97c6070b1a60b23fe233238d9f388389`**。这是对精确 `review_001/ACTUAL_RESPONSE.json` 路径作 Git history 查询得到的 C140 final_001 原提交。
- 覆盖索引首先导向后继固定快照 `7de56cf2d0482149f1139a88f9949354986068aa`。已逐项验证本次恢复的 final 文件 Git blob 与原 `fd8d23e…` 一致，整个该 `final_001/files/math/` 子树无差异；也核对了 `c718931…` 是 `fd8d23e…` 的祖先。没有用相似模块名推断身份。
- 本次原字节副本在 [c140_original_sources/](c140_original_sources/)。[SOURCE_MANIFEST.tsv](c140_original_sources/SOURCE_MANIFEST.tsv) 对全部 16 份原件逐项列出完整原路径、commit、Git blob、SHA-256、字节数；[SHA256SUMS](c140_original_sources/SHA256SUMS) 与 [BINDING_CHECKS.json](c140_original_sources/BINDING_CHECKS.json) 记录实际身份核对。

关键原件如下；`C` 表示 candidate_001/files/math，`F` 表示 final_001/files/math：

| 原件 | Git blob SHA-1 | 字节 | SHA-256 |
|---|---|---:|---|
| C/STATEMENT.md | `9191c35c4827d803e9c7b4a9aca766878223dd37` | 2443 | `bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7` |
| C/PROOF.md | `63b61419cf50294e8452f50db88319f1751b18ed` | 43322 | `9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0` |
| C/DEPENDENCIES.md | `a76c3ce422f570079d9b9a5520edf61d4c8e2555` | 9573 | `84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4` |
| C/DOMAIN_AND_ENDS.md | `5ce4243722d83f6d9d7ec19a0c98fb81132596b6` | 3427 | `c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f` |
| F/review_001/REQUEST.json | `9ff48fe0113c06e9b4e534a70df2f19bcfc34717` | 68605 | `37014792389d9efb06ff237f5e9ee3ed588249e4ecb3a189dc98e941be57e9cd` |
| F/review_001/ACTUAL_RESPONSE.json | `f1757e8eabf0fe1e84c5e2eaf14633c847b1ba7c` | 2242 | `99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06` |
| F/review_001/NATIVE_VERIFICATION.json | `cf107ad28c61abae05073bcb3ea648a106dee67f` | 2284 | `b986fb8e11d22abd1a40329ea7ece1875c6c3145176a2256107afbc10e8bad5b` |

### 请求与正文绑定的实际检查

1. 解码原 `REQUEST.json.statement` 后，与上述完整 `STATEMENT.md` **逐字相同**。原 `REQUEST.json.proof` 以完整原 `PROOF.md` 开头，并包含逐字相同的完整 `DEPENDENCIES.md`、`DOMAIN_AND_ENDS.md`；其余是 17 份前件的路径/哈希索引和完整审查指令。这一检查不等于本次读完所有嵌入长证明。
2. `REQUEST_BINDING.json` 记请求时间 `2026-10-15T11:41:33.671776+00:00`、attempt 1、无自动重试，绑定上述 S/P/D/domain 四文件及请求哈希。
3. `NATIVE_REQUEST_BINDING.json` 将请求绑定到 **`20261015T114133Z_bedc304362fe`**，记录实际启动时间 `2026-10-15T11:41:33.718448+00:00`。它明确区分：native prompt 经 Windows 换行转换后匹配为 true，未经转换的 exact logical bytes 为 false。本次读取了该记录，没有恢复未导出的完整私有 verifier log，也没有自行声称原 prompt raw bytes 完全同一。记录中的 backend identity 为 UNKNOWN，保留该界限。
4. `RESPONSE_BINDING.json` 记 `2026-10-15T11:49:42.702714+00:00`、HTTP 200，以及精确请求/响应哈希。`NATIVE_RETURN_BINDING.json` 将同一 run 的实际 native verification 与 API response 绑定。
5. 本次重新读取并比较两份响应：**JSON 结构相等**，两者都有完整 review summary、correct、空 errors/gaps、空 repair_hints。两者格式/字节数不同，未把它们写成同一原字节文件。
6. `FINAL_PACKET_BINDING.json` 表明 S/P/D/domain 四文件在返回时全部 unchanged；本次恢复的四份字节匹配这些值。`VERIFIED_BLUEPRINT_BINDING.json` 另将 `blueprint_verified.md` 声明为同一 43322 字节、同一 SHA 的 PROOF 精确副本；本次没有另行取得该 alias 正文。

原 candidate 的 pending/author 标题保留未改。原审查接受的是这些未变的字节，不因保留审查前标题而变成未接受稿。

## 2. 本次精确阅读范围

| 对象 | sub58 本次实读 |
|---|---|
| 原 S | STATEMENT 全 46 行；另读 P731–862 的最终 T_pro/原任务原文及结尾证明摘要。历史操作语仅作来源文本。 |
| 原承重 P | P465–591 **完整** Lemmas 5.1–5.2（含两者之间的 local analytic-set 来源说明）；P153–158 径向域；P216–249 完整 Lemma 2.2 及 flux 说明；P359–374 完整场定义/延拓陈述；P424–618 完整 Lemma 4.2、两曲线引理和 Lemma 5.3。P1–6 也已读。 |
| 原配套 | DOMAIN_AND_ENDS 全 65 行；DEPENDENCIES 全 169 行。 |
| 原审查 | ACTUAL_RESPONSE 的整个 2242 字节 JSON 正文；NATIVE_VERIFICATION 全 8 行；REQUEST_BINDING、NATIVE_REQUEST_BINDING、RESPONSE_BINDING、NATIVE_RETURN_BINDING、FINAL_PACKET_BINDING、DEPENDENCY_PROVISION 全文；ACCEPTANCE、VERIFIED_BLUEPRINT_BINDING、FINAL_SCOPE_DELTA 全文。 |
| 原请求 | 完整 statement；proof 中本表列出的 P 段、完整 D/domain，以及去掉已绑定 P/D/domain 后剩余的全部来源索引和审查指令。没有把机器检查完整 proof 的包含关系算作 P862 行通读。 |
| 当前调用 | f0504 原生完整 statement 仅作身份/范围；其保全 author P769–954、1340–1371；原 C142 criterion 55–102；gate source-access 的 E3/原 C140 source4/source5 身份与片段。没有通读 f0504 完整长 P 或 C142 长主证明。 |

原审查正文明确说其顺序检查了 C140 §§1–7，实际读了所供 C048 S/P（含 Appendix F）、C139 P/D，并核对 17 份索引前件。**这是原 verifier 的阅读记录，不能转记为本次 sub58 或 main 的个人阅读。** 本次没有重读这些 C048/C139 长原件，也未重放证书。

原审查对 §5 的具体判断涵盖：径向无穷端、每个非零切口端值、空纤维、分歧和所有局部分支；带下限的包络上半连续且次调和，正的常值及可达最大值迫使径向常值；获得第二张完整共焦零壁之后才调用 C048(A)。原审查还接受了原范围内的全模尾与任意 CB 竞争壁闭合，不只是孤立接受两个曲线引理。

## 3. 原定理和曲线输入的准确范围

原 `T_pro` 固定任意 $k>0,d\in S^2,c\in\mathbb R^3$ 与 $a_\parallel>a_\perp>0$，参考体为轴平行原入射 $d$ 的长旋转椭球 $E$。在**同一系数一原平面波**下，若任意题定合法光滑 CB 竞争者 $D$ 与 $E$ 的完整复远场相等，则 $D=E$。竞争者没有对称性、解析性、相对位置、焦线包含、近参考、凸性、星形、无共振或简单谱限制。原 review 的 correct 覆盖该完整范围。

置

\[
 f=\sqrt{a_\parallel^2-a_\perp^2},\quad q=kf>0,
 \quad x_0=a_\parallel/f>1,\quad
 \Omega=\mathbb C\setminus[-1,1].
\]

这里复径向切口 `[-1,1]` 与物理焦线
\(\Sigma=\{c+sd:|s|\le f\}\) 是不同对象。原 Lemma 2.2 证明在 \(\Omega\) 上的单值性：端点的 reduction-of-order residues 分别为 \(1/(2S_n(1)^2)\)、\(-1/(2S_n(-1)^2)\)，由 parity 抵消，域内闭路同时绕两个端点。**没有证明单个端点可去**；单端对数 monodromy 可以存在，单端环本来也不是 \(\Omega\) 中的环。也没有把物理焦线宣布为实际场的最小奇异集。

**Lemmas 5.1–5.2 的全部输入：**

- \(\mathcal C\) 是 \(\mathbb C_\eta\times\Omega_\xi\) 中**闭、连通、纯复一维解析子集**。
- 在每个有界 \(\eta\) 圆盘上，\(\mathcal C\) 的 \(|\xi|\) 有界。
- 存在固定 \(q>0,r\ge4,L\ge qr\)，使全曲线上
  \[
  |\operatorname{Im}(q(\eta-1)\xi)|\le L(1+|\eta|).
  \]
- 曲线含有 \(\xi=b>1\) 的**实径向点**。

结论为 \(\xi\equiv b\) 于该整条连通解析曲线。原句只宣称这一带实点条件的结论；不能扩成所有复共同零曲线分类，也不排除孤立共同零点。**此处还没有 \(b=x_0\)。**

这里 “proper analytic subset” 是前件 common-zero set 不是整个复曲面的意思；它不是投影 \(\mathcal C\to\mathbb C_\eta\) proper 的假设。local analytic-set 输入提供有限个局部参数支和闭的纯曲线部分，不提供有限全局 sheet 数。

## 4. 已解决的正面机制

### 4.1 完整实际场的双相位先支付两项曲线条件

原 §4 的实际全和为

\[
 W(\xi,\eta)=e^{iq\xi\eta}-S_{\rm out}(\xi,\eta),\qquad
 A_{\rm out}=e^{-iq\xi}S_{\rm out},\qquad
 W^\sharp(\xi,\eta)=\overline{W(\bar\xi,\bar\eta)}.
\]

\(\sharp\) 是整个共同复域上的系数反射。原全模估计给出

\[
 \max(|A_{\rm out}|,|A_{\rm out}^\sharp|)
 \le {C_Ae^{b_A(1+2|\eta|)}\over|\xi|},\qquad |\xi|\ge r.
\]

在 \(W=W^\sharp=0\) 上，**同一原场**同时给出
\(e^{iq\xi(\eta-1)}=A_{\rm out}\) 与
\(e^{-iq\xi(\eta-1)}=A_{\rm out}^\sharp\)，故

\[
 |\xi|e^{|\operatorname{Im}(q\xi(\eta-1))|}
 \le C_Ae^{b_A(1+2|\eta|)}.
\]

去掉指数项支付有界 base disk 上的径向有界性；取对数并给小 \(|\xi|<r\) 区域补直接界，支付完整线性 phase 界。两项都是实际源/全尾估计的后果。有限角区控制、有限模态或把未知全和范数定义为常数，均不等于这一步。本次读了原完整 Lemma 4.2；其上游全模估计的接受由原完整 review 保持，没有冒称本次重读 §§1–4 全部。

### 4.2 Lemma 5.1：保留切口的紧最大值比较

对有界 base disk $D$，在 \(\mathbb C^2\) 中取曲线在 \(\bar D\) 上的闭包 $K$。局部径向有界给紧性；曲线在开乘积域内闭，故新增有限点只能落在 \(\xi\in[-1,1]\)。这是把新增边界纳入比较，并非假定投影 proper 或曲线可解析延过切口。

比较函数 $F$ 只需在实际曲线部分邻域全纯、连续延到 $K$，并在 base circle **及每个新增 segment end** 有给定模界。若超界，原证明对
\(\log|F|+\varepsilon(|\eta|^2+|\xi|^2)\)
取内点最大值。沿任一非恒定局部参数支，第二项的 Laplacian 为
\(4\varepsilon(|\eta'|^2+|\xi'|^2)\)，不可能在整个参数圆盘恒零。

因此分歧参数即使中心导数为零也受控；**vertical branch** 即 \(\eta\) 常值、\(\xi\) 变化时由 \(|\xi'|^2\) 项处理。没有全局 graph 假设、无分歧假设或有限全局 sheet 假设。

### 4.3 Lemma 5.2 第一步：有限切口的非零代价给全局径向界

在 \(|\eta-1|\le R\)、$R>1$ 上置 $L_R=L(R+2)$，取

\[
 F_R={\tanh(\pi q(\eta-1)\xi/(8L_R))\over\eta-1},
 \qquad F_R(1,\xi)={\pi q\xi\over8L_R}.
\]

phase 界把 tanh 参数留在无极点带内，base circle 上 \(|F_R|\le1/R\)。在**整个新增切口，包括内点和两个端点**，只用 \(|\xi|\le1\) 与 $L\ge qr,r\ge4$，得到

\[
 |F_R|\le{\pi q\over4L(R+2)}\le{1\over R}.
\]

这里端部成本通常非零。没有给 \(\xi\)、\(W\) 或场的边界值赋零，也没有假定场在切口上有迹。Lemma 5.1 后令 $R\to\infty$，得
\( |\xi|\le8L/(\pi q) \)。因此连 \(|\eta|\to\infty\) 时的径向无穷端也被封住；最初仅在有界 base disk 上的界已经升级成全局界。

### 4.4 Lemma 5.2 第二步：有下限的纤维包络与实点阈值

在整个 \(\eta\) 平面取

\[
 u(\eta)=\log\max\bigl(1,\sup\{|\xi|:(\eta,\xi)\in\mathcal C\}\bigr),
\]

空纤维按下限 1 处理，所以 $u=0$。上一步给全局有界；若 $u>0$，最大序列的极限模长大于 1，不能落在切口，因此在实际曲线上取到。这也给上半连续性，包含空纤维情形。

若圆周上 $u\le h$ 且 $h$ 调和，因 $u\ge0$ 得内部 $h\ge0$。取 \(\operatorname{Re}H=h\)，对 \(F=\xi e^{-H(\eta)}\) 用 Lemma 5.1：切口新增端处
\(|F|\le e^{-h}\le1\)。这证明 harmonic comparison，故 $u$ 次调和。整个平面上有上界的次调和函数为常数；实点 $b>1$ 使该常数**严格正**，因此可在切口外取得全局纤维最大模。径向全纯坐标的最大值原理沿每个局部分支传播，再由连通性得到 \(\xi\equiv b\)。

下限 1 同时承担空纤维、切口端界、上半连续性和最大值实际取得四项工作；不是任意可删的正则化。C139 §2.5 的标准次调和事实是明确前件；本次完整读了 C140 对它的陈述和应用，没有重新证明它。

### 4.5 从常值到已知层，另有完整物理输入

原 Lemma 5.3（P592–618）把非恒定共同零 germ 放入上述曲线。径向常值后，germ 的 \(\eta\) 必须非常值，其开像与 entire identity 才给 \(W(b,\eta)\equiv0\) 的**整个角平面**结论。

如 $b\ne x_0$，此时才得到两张完整共焦零壁；结合已证完整实际场延拓与外域唯一性，把场识别为较小共焦体的原单位平面波响应，调用原 C048(A) 的整层严格正残差排除，最终 $b=x_0$。C048 的两壁高模消除没有被提前用于截断单参考体的实际无穷和。原 T_pro 再接实际任意竞争者的稠密正规墙片与整边界/材料闭合；这部分原审查完整接受，本卡没有新增个人全 P 阅读信用。

## 5. 这份原件已经在哪里使用

**C142 的准确消费点。** 固定 `f4788f132341cad3e94de5e98ab789add29b72bb` 的 `TRANSFERABLE_CRITERION.md`（SHA-256 `80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7`）55–66 行逐字标出上述 C140 来源；70–81 行从 C1/C2 的完整实际 continuation 与相位/源界，沿 C3 **两条完整合法 ruling lines** 支付局部径向有界和线性 phase 界。反射先在全乘积域形成，再限制到同一条线。

正 cut scale 用 $z/\sigma$、$q_*=q\sigma$；\(\sigma=0\) 时，给定实 germ 高度 $b>0$，取 $0<h<b$ 限制到删去 \([-h,h]\) 的域，再取包含该 germ 的曲线分量和缩放。没有在人工切口上添加场迹。所得是**二维复切片内**的共同 germ 径向常值，不是任意 \(\Omega_\sigma\times Q\) 三复维共同曲线定理。

原 C142 94–102 行从真实可达墙的两个实参数复化得到共同超曲面，再用两条线迫使其径向常值，最后以独立 **C4 整层排除**选回 $b=b_0$。这就是 C140 机制在非轴对称表达下的可复用接口。

**f0504 的准确消费点。** `workers/stage11b/results/launch-20261021/N_INTEGRATED_REFERENCE_RESPONSE_GATE/author/PROOF.md` 的 Part C §1（769–874）明确导入上述同一 C142/C140 输入；§2（876–954）把规则实解析零面先变成共同超曲面，再用两条切线和 C4 排除参考外域中的这种零面。该已接受整包后续内部论证得到零集的可数紧 C1 曲线覆盖、\(\mathcal H^2(Z_K)=0\)、非零外域多边形路径连通、完整紧分量片段为零，进而给独立 (W)。这些是 f0504 完整 statement part 4 与 author P1340–1371 记录的下游作用；本次没有重读整个后续分层证明。

gate 的 `SOURCE_ACCESS_APPENDIX.md` 又**实际内嵌**了本次恢复的同一原件：

| gate 部分 | 原 C140 行 | 原片段字节 / SHA-256 |
|---|---|---|
| Source 4 | 153–157 | 207 / `80cdf5b3af714f64bb832b151a82574bdc39b28c1ec749d80a08c4479014455e` |
| Source 5 | 465–591 | 6185 / `445f8a46a4c6f15d53dcc3d2513aac5dbeeeefe4632a4b09630282d3edb8a4b6` |

本次不仅比较了 gate 保存的完整 C140 P 与固定 Git 原 P，也比较了上述两个原片段与 appendix 标记之间的正文：移除 appendix 自加的**一个分隔 LF**后逐字一致。它们是已用输入，不能作为新发现、第二次 b8 gate 或独立新成果再提交。

## 6. 泛化时真正还需供应的输入

可直接复用的是**已封闭的 compact-cut 端部/增长机制**。只要新来源独立支付其曲线输入，就无需重新证明端点控制、分歧处理、空纤维包络或径向常值传播。原 C140 已完成一个全频、全部指定长旋转椭球尺度、任意合法 CB 竞争者的完整应用；C142 已给出可检查的 C0–C4 转移方式；f0504 已把该方式用于参考非零域条件 (W) 及实际响应/C1/独立容量邻域消费者。

对于任意给定的已知 CB，当前不能自动供应的承重输入首先是 **C1 的整个 cut×Q 单值实际场延拓，以及 C2 的全复角相位/实际源增长证书**。普通平滑前向解、物理外域上的解析性、有限内部 tube、只在有界角集的 Green 界或只知拓扑连通，都不自动给这两项。C0 的全局实际坐标/平面例外集、C3 的合法切片接口及 **C4 的独立完整坐标层排除**也必须按准确条件给出；不能把“未知第二零壁不存在”换名为 C4 证明。

因此未付的是**把任意已知 CB 的原单位入射场接入这些输入的证书**，而不是此次已经恢复、原审查已接受的 compact-cut 逻辑。特别不能把“径向常值”单独升级为“等于已知参考层”，也不能把两复维切片结果无条件搬到三复维全乘积域。

## 7. 交付与读取增量边界

另附 [C140_COMPACT_CUT_READER_DELTA.json](C140_COMPACT_CUT_READER_DELTA.json)，仅供 main 采用的 C140 单行增量：新增 **sub58 的原 S/指定承重 P/实际原审查正文与绑定**阅读，不改写原 b12 记录、不赋予 main 个人原件阅读、不声称整份 C140 或整轮已通读。

本次仅新增本卡、精确原字节副本/身份清单及该 staged delta。未改根 `C001_C151_READ_COVERAGE.*`、全局记忆或 fact graph；未增 actor、Goal、gate、数学计算、物理构造或外部发布。未调用新文献搜索，也未重做上一份 strong-analytic 来源综述。
