# R2A17 整包独立阅读意见

reviewer: sub61  
execution_backend: PHAROS  
date_utc: 2026-10-22  
opinion: **WHOLE_OBJECT_SUBSTANTIVE_GAP_ADVICE_ONLY**  
对象：GM **07019ccdd80a48a8** 对应的完整、未修改 R2A17。  
结论数：一个整包意见；没有分片接受、修订证明或 native gate。

本次确已重新读完整 S、P、RESULT、SOURCE_READINGS、SELF_AUDIT、原生 GM 的完整 evidence 和 08:11:22 自然报告，并亲读下列承重原生来源及 Murthy 原文范围。A42 意见没有被用作本对象的阅读或正确性信用。

**发现一个确切的定量缺口：P.1 的 pair→分量求和 Gevrey 范数转换 (1.4)，按 S1 和 P.1 所写范数约定不成立。** 因而不能对当前整包的“完整、可追踪常数和宽度配方”给出无缺口意见。本意见没有证明 (S8)–(S9) 的定性存在结论为假，也没有发现第二个独立的 PDE、相位混合或 ε 调度缺口。以下审读记录不构成对剩余片段的分别接受。

## 本次判断的完整范围

对象确实是一个固定的、有限的实际合法 CB 体 D；其保护片解析，实际 q 有横截零点。远处完整壁只需光滑。k、d、系数恰为一的 p、完整自身外域和 FF4 均保留。

输入是事先固定支撑、宽度和 M 的全部实 Gevrey-s profiles，满足真实面积条件 ∫μr=0；不是某个已生成响应像。所求为每个充分小的指定 ε、两个分别实现的符号，以及一个固定正宽度上的完整实图 Gevrey-s_+ 范数。这里 1<s<s_+，基体不是移动 Gevrey 球。本次没有以更强的 moving-base、h-uniform、same-order 或实际目标控制要求来否定这个固定体命题。

## G1：式 (1.4) 的范数转换与当前完整定量证书不相容

精确位置：

- S.md L44–49：标量范数为各多重指标导数上确界的加权和；多个分量取各分量范数之和。
- P.md L57–63：pair (A,B) 用有限维输入/输出的 ℓ1 导数算子范数定义，却断言同一个 A 满足
  \[
  |f|_{v,r}\le A(1-Br)^{-d}.
  \tag{1.4}
  \]
- P.md L65–66 的计数只数输入多重指标；随后确有 “Enlarge component constants once if needed.” 这句话，本阅读没有漏看。

两种上确界不能这样互换。用现成的二维输出诊断
\[
 f(x)=((1+x)/2,(1-x)/2),\qquad -1<x<1
\]
检查所印规则：对任意 v≥1，其所定义的 pair 可以取 (A,B)=(1,1)，因为零阶逐点 ℓ1 范数为一，一阶导数算子范数也为一，高阶导数为零。然而 S1 的分量求和范数是 2+r。在 r=1/4 时，(1.4) 左侧为 9/4，所印右侧为 4/3。这个检查不涉及物理构造、有限模态近似或额外数值计算。

因此，紧接公式的“可扩大分量常数”不能同时保留“给定所定义的 pair (A,B)”和“原 A 的所印结论”为真。它没有写明哪一个 A 已作哪种输出分量调整，也没有改变 pair 的定义为分量上确界之和。不能在独立阅读中自行把 (1.4) 限于标量，或者静默重定义 A，再把改过的对象报告成原整包无缺口。

影响应准确限定：

1. 这不是否定实逆函数法、矩阵求逆、局部 Gevrey 正则性或有限维范数等价。也不是声称所有后续标量估计都错了。
2. P.1 开头承诺给出以后每个宽度的有限配方；P.3 将实际 q 坐标、逆坐标、微分、度量及面积的常数交给这些规则，P.4–P.5 再据此宣称整个幅度/补偿项的统一范数预算，P.7 用这些常数给出 L_*。当前通用转换规则本身不成立，故完整的“按所印规则构造常数”的证书尚不能认可。
3. R2A17 没有照抄 R2A16 的特定 C_Z=4A_Z 或其 (73) 表；不能因此断言这里同名的每个常数也已被反例推翻。特别是 P(3.14) 的逆映射导数 majorant 并非被上述例子直接反驳。本意见指出的是当前整包保留的错误转换及其未明确完成的常数衔接，不是一个已经算出的错误最终 ε_*。
4. 目前没有发现此问题迫使改变 1<s<s_+、频率指数、误差幂次或目标 i/4。它仍足以阻止对原封不动的完整定量对象给出 no-gap 意见。这里不提供修订公式或重算下游预算。

阅读后段发现并全文读了 main 的 R2A16_ACTUAL_NATIVE_REJECTION_0821.md。该记录提示同类范数问题；上述判断已直接回到本次冻结的 R2A17 L57–66 核对，并明确保留其“扩大常数”句及不同下游结构。我没有把 R16 的终态当作 R17 已被 native 拒绝，也没有读其原始完整 verifier transcript 或采纳其中修复提示作为已验事实。

## 完整审读记录

下表是本整包意见的依据，不是分项 PASS。

| 部分 | 亲自核对的承重内容与结果 |
|---|---|
| P.0、P.1 | 原生事实和新内部论证的边界清楚；没有把 R16 当作 fact。Leibniz 的阶乘比、固定阶微分损失、实 jet 的复合 majorant、非解析 cutoff 的构造均已检查。G1 是此部分明确留下的问题。 |
| P.2 L125–304 | 从真实法向 collar 拉回 Helmholtz；保留质量项、全部一阶项和法向系数导数。检查冻结 SPD 的 H² 入口、有限弱正则化、h=(R-r)/(m+1)、完整 tangential commutator、负初始指标和 (2.12)–(2.14) 的吸收。E+J_F 没有在 F=0 时被删去。 |
| P.2 高法向阶 | (2.15) 只将 ∂tt 解出；随后按总阶/法向阶排序，β=0 的最高阶项最多有 j−1 个法向指标，其余降总阶。(2.18) 的 τ 因子支付全部法向系数导数；不是仅有切向 Gevrey 估计。H²→L∞ 的固定阶移位在 (2.19)–(2.20) 明示。未另发现这一递推的缺项。 |
| P.3 实际输入 | q 的解析性来自实际零 Dirichlet PDE 及完整 K_*ℓ_p 起始范数。非齐次局部 lift 的两次切向导数、其 t 依赖系数、完整全球 H^{1/2}(Γ) 项和正确物理法导公式均在 (3.4)–(3.8) 保留。输入振幅增长进入解幅度，不能进入导数增长常数；稿件在这个依赖方向上没有偷换。 |
| P.3 全观察族 | Green 核保留实际完整 Dirichlet 修正；复杂观察管的距离/分支和完整复 quadric 测试平面的负指数均检查。表示式使用 outgoing 的双线性转置，无共轭替换，也无附加 4π。PDE 的局部解析性不要求远壁解析。 |
| P.3 实坐标 | Q、Z 的实际奇异值/像邻域余量、(3.13) 的逆 jet majorant、真实 μ、非零环带上的 q 商及 cutoff 均检查。没有在 q 零点处分母，也没有将 s>1 的实 Gevrey 函数当成全纯函数。此处定量 norm bookkeeping 受 G1 限制。 |
| P.4 | 径向积分的消失条件及 B_r 的周期性用的是 ∫μr=0。K_0 的正 baseline 和精确零 divergence 均保留。有限三张 rank-one basis、正系数余量、平方 partition、χ 的支撑边缘与正系数平方根分开处理。λ=1+2M/δ_0 使 r/λ 落在固定小球；归一化 envelopes 的依赖不随 r、M、N 改变。所有混合 sum/difference phases 由固定逐次 rescaling 支付。 |
| P.5 | 第一次变分的积分由完整实际 kernels 表示；支撑幅度的每阶导数上界统一于两个完整观察紧集。分部积分优化确实给上界 exp(−cN^{1/s})，不是光滑性直接推出指数衰减。完整 h_N 与完整 g_N 的 s_+ 增长分别是 exp(bN^{1/s_+}) 和 exp(2bN^{1/s_+})。 |
| P.5 宽度 | 逐项检查 q-chart→物理 chart、乘 q、r_F、真实 DtN 递推所得 r_Λ、带 cutoff 的 q 逆、曲率及最终共用最小值。ρ_+ 在选 N 前固定。完整全球 trace cost 在 (5.9) 进入 (5.10)；g_N 的全部混合项和光滑零延拓均保留。没有用若干有限 C^j 界代替整个范数。常数转换问题仍是 G1。 |
| P.6 | 完整 g_N 先组成，再代入 exact second jet。修订 native91c 的余项确实是 A_8²‖b_test‖C8/N，归一化 Gevrey 球提供共同 C8 振幅界，完整 test family 另有共同 C8 界。没有使用旧错误 P5、R14 uniform remainder 或随 moving body 未支付的 symbol seminorm。 |
| P.6 非线性 | 同一个 graph 的 mixed Hessian、pure-g Hessian 和完整 cubic remainder 全部出现；τ=√λ t 与固定实际 C¹ Taylor ball 的关系可核对。条件 τN³≤c_T 对应指定振幅后的 √(λε)N^{7/2}≤c_T，未隐藏 N-dependent Taylor radius。 |
| P.7 | 逐一核对 N=ceil((A log(1/ε))^s)、t=√(εN)、t²/(2ε)=N/2、三个归一误差和 L_* 的各条件；不需要 m_N 的下界、单调性或有利子序列。阶差预算使用 a=s/s_+<1，指数确为 s_+/(s_+−s)。η 与 α 的量词先于 ε_*，并覆盖所有更小 ε；没有要求整数频率跳变处连续。 |
| P.8 | 完整实法向图、完整 ambient isotopy、与 B 的间隙、三种连通性及固定原平面载荷均保留。实际 q 的 C6→C1 连续性是在一个小 q-coordinate disk 上使用，degree 与导数余量共同保证附近实际横截零点；没有假定该零点仍精确位于 x_*。 |

三项误差的核对对象是原稿完整式
\[
 C_1\sqrt\lambda\,\varepsilon^{-1/2}N^{1/2}e^{-cN^{1/s}}
 +C_2\lambda/N
 +C_3\lambda^{3/2}\sqrt\varepsilon\,N^{13/2}.
\]
第二项来自完整 compensated Z_N 的弱测试后转全观察范数；第三项由真实 cubic 及 Hessian cross terms 统一支付。没有用单个 principal symbol 替代这两项。

当这些常数预算成立时，所写对数调度及阶差阈值的代数并无另见缺口；本句不把 G1 自动补完，也不单独接受一个条件版本。

## 原生依赖核对

- **91c17995419db195**：重新通过 fact_get(with_proof=true) 取得；完整 statement 及修订 P §§1–8 亲读。§6a–6e 的固定体 symbol、完整 outgoing/incoming smoothing 项、精确 double commutator、线性 actual-q phase Fourier-shift 余项及全部 mixed tests 均读。§7 的完整复杂观察族和 §8 的真实非线性余项均读。保存源头中的 AUTHOR_UNVERIFIED 历史标题，不把它误认为当前 fact graph 状态；也不把更早 wrong-P5 版本当现版。
- **9c6765dbbdd8695f**：重新原生取得完整对象；完整 statement、P Part II L864–1345 亲读。实际固定 load、完整 weak inverse、有限 collar 估计、强范数 Fréchet remainder、scalar normal factor 和完整 extension 正是本次所用范围。没有借该事实的 genericity 部分扩大结论。
- **710f3a7e2925744b**：重新原生取得，完整 statement L1–284 亲读。所用仅为每个预定 k,d 下选定一个正有限 h 的实际体、远离 mouth/rounding 的保护球片和实际横截零点；没有重新亲读其 839 行 transmission proof，也没有声称 h-uniformity。
- **Murthy 1961**：核对 [Numdam 原始条目](https://www.numdam.org/item/ASNSP_1961_3_15_4_355_0/)，亲读保存文本全部 L1–645，并查看原页图的印刷 pp.359–370：入口 admissibility、加权切向递推、初始负指标、法向递推及最终 Sobolev 步骤。OCR 缺公式的部分以原页图补读。它是内部 P.2 的方法对照，不被当成能自动供给本题全局 DtN 常数的黑盒定理。
- C127 完整固定体响应与 C095 正宽迭代的历史信用保留。本轮没有重新审读其全部历史原件，也没有把旧端点结论转授给 R2A17。

## 完整对象与版本绑定

绑定目录：

`subagents/sub61/review_binding/r2a17_whole_order_loss_20261022/`

其中 BINDING.json 记录原生 metadata、字符串比对和边界；SOURCE_SHA256SUMS 保存所有冻结文本/原生返回/primary 文件哈希；LIVE_AND_VIEWED_SOURCE_SHA256SUMS 保存末次活文件及实际查看的 12 张原页图哈希。

GM 原生 metadata：

- id: 07019ccdd80a48a8
- author: stage11r2a
- kind: proof_attempt
- timestamp: 2026-10-22T08:08:36.530021+00:00
- status: unverified；fact_id: null；links.gate_calls: 0
- 原生 evidence 与冻结 WHOLE.md **逐字符相同**，64637 characters。
- S+P+RESULT+SOURCE_READINGS+SELF_AUDIT 的按序拼接与 WHOLE.md **逐字节相同**。
- 结束前第二次 gm_get 的完整 structuredContent 未变化；五个组成文件、WHOLE 及自然报告的末次 SHA256 均与开始冻结版相同。
- 原生三个 fact 的 statement/proof 已分别无额外 LF 导出，并逐字符核对全部六项为 exact=true。完整 JSON 返回同时保留。绑定不等于宣称这些 proof 全部均已亲读。

| 完整文件 | SHA256 |
|---|---|
| S.md | b369770f118db4066edbc79c1dfb9ae32af60621844037f2a027fd8ab629f723 |
| P.md | 02ebf4e62becd2a146a7c95c1bab40032669aeecac50a88f4d8f6f24f5b041d1 |
| RESULT.md | 81478ea3f777c548d9ae1fc7a826d34106eda6757b2c0d71999f41f5c04d3409 |
| SOURCE_READINGS.md | 6cf9ac946977ac8692213149eb9ace06c7890b14092616dea7610d99bb2e477c |
| SELF_AUDIT.md | 1b035a4b2c741da4ead853bf2ab7c0d297776bb50c9ebc2daf7ee7895c699132 |
| WHOLE.md / exact GM evidence / component concatenation | eead28c78451b32e63f66a94f0ef1259f0493fc675329d70eb63f15561d5ae06 |
| worker_report/stage11r2a/20261022T081122Z.md | 402034c33f72f0e03a494e4d1b21fb515a87584a806490a7f0b5c82429da3ed5 |
| GM_NATIVE.json | e82941162becf235274bae028fa0c2526671ac4dc4e0310afc6d1e6da536acaf |

| 原生精确文本导出 | statement SHA256 | proof SHA256 |
|---|---|---|
| 91c17995419db195 | f2ae1f3918fd1624fa90eeebc7210411b51846abb7378a65f24d24dff6fb6fbb | d2dc46a38b8ab6003d3bb6dcef165282657425a3ff0e6f5d559607fa94156872 |
| 9c6765dbbdd8695f | 44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b | 97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8 |
| 710f3a7e2925744b | 79a0a493cea36ea98608e7bf58468ee58cffb17857ddf2d50b418e0509ab2290 | 868bff874fb1a6d10b75ef731ef035c97dcaaf110f032319a173bf5709f183f8 |

Murthy PDF SHA256:
`1b01fca4fb1832b5cdac646317c2da16f9bf77b4cb3be01dddb64455a2246599`。  
全文文本 SHA256:
`d92c72a35c383eb8f9a298e6d3a8da02c29e373b41ee2d2d320b5fab1b9d5f68`。

## 本人实际阅读账本

| 来源 | 本轮亲读范围 |
|---|---|
| 指定 HELPER task | 全部 L1–17；不是 A42 的重跑 |
| PROBLEM.md | 全部 L1–74 |
| 当前 GUIDANCE 冻结版 | 全部 L1–292，分 1–100、101–200、201–292 补齐 |
| R2A17 S | 全部 L1–168 |
| R2A17 P | 全部 L1–922：1–240、241–480、481–720、721–922；随后专门复核 L48–104 |
| RESULT / SOURCE_READINGS / SELF_AUDIT | 分别全部 L1–36、L1–86、L1–159 |
| GM07019 完整 evidence | 与上述五文件完整拼接相同；全体已读；metadata/claim/links 另行读回 |
| 自然报告 | 全部 L1–214 |
| native91c statement / proof | statement 全部 L1–141；proof 全部 §§1–8，L1–931：1–235、236–480、481–758、759–931 |
| native9c statement / proof | statement 全部 L1–121；proof Part II 全部 L864–1345：864–1115、1116–1345 |
| native710 statement | 全部 L1–284：1–175、176–284；proof 仅保存绑定，不冒称新亲读 |
| Murthy 原文 | 文本全部 L1–645；原页图 page-06 至 page-17 全部，即印刷 pp.359–370 |
| R16 当前终态说明 | main 的公开记录全部 L1–11；并非本人直接读原始 verification.json |

最初一次大输出发生截断，未作为完整阅读证据；随后以有界区段补齐了本任务的全部稿件和上述来源范围。最初带显式 project 参数的 gm_get 返回 error；去掉覆盖参数后，使用本 actor 已固定的原生项目连接成功取得并绑定完整对象。没有因此改服务、账号或项目状态。

本次没有改动任何候选原稿、事实图、全局/工人私有记忆或根策略；没有新证明任务、修复、计算、actor、外发消息、上传、gate、Goal 或二维操作，也没有自动后继。文件复制、哈希和字符串比较仅用于阅读版本绑定。

本意见保留原题开放状态。即使以后完整解决本次 G1，也仍不从该固定体一步结论推出 h-uniformity、移动基体转移、同阶自映射、实际目标可控性、可负担逆、迭代、整张第二零壁或原题 pair。
