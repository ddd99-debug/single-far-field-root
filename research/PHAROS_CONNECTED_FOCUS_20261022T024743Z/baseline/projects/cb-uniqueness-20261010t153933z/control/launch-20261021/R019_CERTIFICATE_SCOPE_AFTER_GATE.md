**R019 三项有限证书：本次 gate 后的定向来源核对**

2026-10-21；sub57；ADVICE_ONLY。仅查源；未运行／重算证书、补证明、提交事实或修改 actor／共享控制。

旧记录明确复核过三组有限计算，另有**本次未附入的显式矩阵／向量附件**。新返回指出纯文字合同下的承重核验缺口，未给数学反例。原完整结果及修订审查仍是高可信研究基线；原 PASS 不自动成为本项目事实。

**原稿的证据。** C用100位上下定向 Decimal 区间：π 用 Machin 公式及200项有理交错和；三角函数用201项及余项；规则 Bessel 级数截至200并加几何余项，非规则函数用递推。a、b、v=1/10、全矩阵与两列完整平面载荷明定，0、3阶恒等式精确替换。消元只产生十进制有理候选，随后用区间范数／残差认证。[S1]

① **有限逆。** C§§3–4把32阶径向种子接到全次数递推，写出含反向项的尾行界 `<.035965`、非零尾分母及 Neumann 论证。有限部分保留前32行至第40列；Appendix A 逐行求和，但只返回最大值，Appendix B 打印 `.288139707…`、`5.622419962…`。原稿及其 CERT.json **没有导出原32×32矩阵 R、32个有限分母区间或逐行界表**；这是原载体未打印，不只是本次漏贴。[S1]

固定 C094 `A_MATRIX/INDEPENDENT_CERTIFICATE.json` 已保存四个32×32有理矩阵：覆盖整个区间及三个测试点。另写实现用110位区间、Legendre 有理递推和复迹复合装配；统一界 `<.351069`，P范数 `<5.623`。它不是原 `.288140` 的原数值见证，不能混标；仍只存全体行和的最大值，没有逐行界和有限分母表。[S7]

② **近似向量与符号。** C§5检查支撑0至200的两列候选在移位行0至203的真残差，204起接解析强迫尾；再乘完整逆界、扩大低行误差，得到行列式区间 `(111320,111322)`、`(53365,53367)`、`(-41184,-41181)`。`<3e−63` 实为**全解误差**，不是残差标签。原程序不导出 h；C094附件已有三个201×2有理候选、残差／解误差、兼容矩阵及行列式区间。精确候选载体已有而未附本次请求，逐残差行的书面认证仍未见。[S1、S7]

③ **径向4/5/6。** 源桥§§6、9以固定 a、b 检查 φℓ(b)，打印五组有向区间；4/5/6分别在 `−83.724…`、`−1365.978…`、`−16920.624…` 附近，端点均负。C094另有对应区间。这些是固定算法的区间输出；所读载体未给三个非零界逐步的书面有理推导。K§1已有1/2阶解析式，≥7有能量排除，不应一并说成未证计算。[S2、S7]

**原审查范围。** 原 fresh 的 Module I 段明确称100位重放复现三个行列式区间和五个径向排除。ANALYSIS§2记载首程序输出逐字段相同、残差界复现及五个径向值重放；§3核尾部接合。PHYSICS§3读区间实现、余项与残差边界，记录两程序退出0。这超过接受作者宣称，但未提供逐行纯文字证书。[S3、S4]

C095 R1检查原程序／输出及 C094 全 JSON 的维数、绑定、种子／符号等摘要，明说没有重算每项。R2实际重放原便携两程序，输出一致；另解析5302个 C094 矩阵／候选条目，但未逐位人工核查或重跑该独立实现。A_MATRIX提前见过作者代码，不能称无暴露独立装配。原 fresh 只绑定原 P=`77ed…`；R019=`cca1…` 的最小 diff 改 J1364及邻近域换算，没有改变这三组计算。C095修订审查不是新 fresh。[S5、S6]

**新 gate 与接续。** 返回为 `wrong`、`critical_errors=[]`，明说未执行数学程序，条件接口§§2–7一致。三处是有限数学前提的文字可检查性缺口，有实质依赖后果；可见材料未指出界值错误、算法反例或接口矛盾。不能据此否定历史存在结论，也不能据原审查跳过当前 gate。[S8]

可独立送 gate 的前件：固定 k、d；**给定一个**完整光滑 CB 严格嵌套对，材料路径连通、完整边界与自身外域连通；给定非零实 t、区间内部 u及相位 χ；实际 s 在整个内障碍外域满足 Helmholtz、出射且光滑至壁，`U=(1−t)q0(u,χ)+tp+s` 在两完整壁为零，外障碍使用同一 s；q0是既定整个辅助场。pair、s 的存在须作前件，无需连续选择一族。r2b 已有 `CONDITIONAL_STATEMENT.md`，尚未另送审，不能称已接受或单位平面结论。[S8]

无条件导入的最小工作：提取 C094 四个 R、三组候选及绑定；补有限分母、种子、每行收缩／残差和低行误差至符号的书面链；保留穷尽 `{0,3}` 时补4/5/6非零链。若用 `.351069`，须明确替代范围及与同一全算子的连接，不能冒称恢复 `.288140`。K1只需已有1/2解析式。是否派 worker由 main决定，不涉及新半径、根或模式。

**来源表与查读边界（不计入正文篇幅）**

路径均相对本项目根。H=`materials/history-preservation-20261021/`；W=`workers/stage11r2b/results/launch-20261021/C135_AFFINE_INTERFACE/`。Git原件只从本项目 `materials/rethlas-history-20261021/repository.git` 定向读取；固定提交全部为 `5afeef3da02a27edf671e3b35f90083fd504ec03`。G=`research/SPRINT-10D-20260905/A01/independent_relay_001/`。来源入口是 `materials/task_packet/SOURCE_MAP.json` 的R016–R020及H内manifest；沿明确审查引用进入 A_MATRIX，没有全树检索或访问其他项目。

| 编号 | 精确来源及实际读取 | 对应证据／限制 |
|---|---|---|
| S0 | `PROBLEM.md`、`expert_guidance/GUIDANCE.md`、H内 `README.zh-CN.md`、`USER_CONTEXT.md`；`control/launch-20261021/C093_C095_POSITIVE_REUSE.md` | 固定目标、历史高可信基线与已有阅读定位；没有沿用助手卡冒称本次全读R019。OPERATOR的语言偏好及当前授权亦已读取。 |
| S1 | H`by-id/R019.md`，L41–626，尤其L119–185、216、341–418、492–606 | 固定输入、尾控制、源程序及完整原输出均直接读。`precondition`只返回q/Pnorm，`solve_point`不返回h；明确缺哪些显式条目。 |
| S2 | 同文件L738–926、1474–1501、1536–1593 | 源桥§§6、9及全部径向源／输出；K1–K3、K9–K10与范围。未重审N/R/J全部非计算证明。 |
| S3 | H`counterexample-evidence/C093_REQ1_PREPARATION_BINDING.json`、`C093_RETURN_BINDING_REQ1.json`、`C093_resp1_structured.json`，全文；重点为返回 `verification_report.summary` 的Module I段 | 2026-10-01 13:53:04.892Z提交，14:08:23.734Z返回correct、0/0；返回陈述相同，proof仅提交输入绑定、无echo。原fresh所称重放由其实际报告佐证；未访问旧私有verifier日志，未把日志未读写成数学反证。 |
| S4 | 同目录 `C093_reviews__ANALYSIS__candidate_001__REVIEW.md` L1–88，重点L25–51；`C093_reviews__PHYSICS__candidate_001__REVIEW.md` L1–62、142–159，重点L39–52；各自绑定全文 | 两者绑定同一原S/P；非作者上下文均为复用。明确程序重放及解析接合，不宣称其报告列出了所有有限行。 |
| S5 | 同目录 `C095_reviews__REVISION_EQUIVALENCE.md` L1–45、89–95、162–176；`C095_reviews__COMPLETENESS_AND_PACKAGE.md` L1–40、44–50、62–116，相关L44–48、64–68、89–91另单独补读 | R1的F3绑定 `20144d…`、源码／数组查读而未重放；R2原便携重放、C094数组解析而未重算，v003未改计算字节；不把最终包组装或新fresh覆盖补称已完成。 |
| S6 | H`by-id/R020.md`与 `counterexample-evidence/C095_revision__MINIMAL_CORRECTION.diff`全文；H内两份manifest的相关条目 | 原P SHA256=`77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f`；R019=`cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff`；diff=`540655de60ca8441bc47dee23e5954e926cfea033efb26bb627db9b27617f760`。均引用既有绑定，没有重跑全库hash。 |
| S7 | Git：G`continuation_094/phase088/reviews/A_MATRIX/`内 `FIRST_REPORT.md`全文90行、`FIRST_REPORT_BINDING.json`全文、`independent_matrix_certificate.py`全文365行、`INFINITE_TAIL_AND_HILBERT_AUDIT.md`全文96行、`ANALYTIC_RATIONAL_CHECKS.json`全文；`INDEPENDENT_CERTIFICATE.json`按字段查读 | 首报告L40–59、尾审计L42–64直接说明有限核／真残差与无限论证的连接。源码L210–218为分母检查；L264–287逐行求和但导出最大值；L290–320检查残差但不导出逐行记录。这里只读取源，不运行。 |
| S8 | W`NATIVE_RECEIPT.json`全文；`NATIVE_REQUEST.json`字段、external_refs及proof内证书标识定向查读；`SOURCE_SCOPE.md`、`CONDITIONAL_STATEMENT.md`全文 | 请求仅附R019 Module I，没有 `INDEPENDENT_CERTIFICATE`／`R_exact_decimal`／`candidate_exact_decimal`附件；原scope亦明列附入边界。条件稿为r2b已完成但未另gate的产物，无本助手新定理。 |
| S9 | Git：G`continuation_095/phase089/manuscript/appendices/certificate.tex`全文；同目录层级的 `SOURCE_MAP.csv` 中 `cert:finite-data`、`whole-block:certificate`行 | 对原P119–188、220–624、738–755、790–925的登记映射；附录仍是区间算法、结果与尾连接说明，未加入逐行证书。审查的私有 `review_freeze/v003/manuscript/...` 路径在此固定提交不可直接取到，故改读仓库明确保留的manuscript路径；不伪称重读完整F3冻结包。 |

S7的显式见证可精确提取，无须重新生成：`INDEPENDENT_CERTIFICATE.json`的Git blob为 `c8accff8030624b6913e4d46e04a6bd661bb14d9`；原 `FIRST_REPORT_BINDING.json` 登记其SHA256为 `258a503db526df744fad30930c1083be1aa239eeb13c81f93a4d0eade21d4030`，所绑定源码SHA256为 `de055133fe1ddfd901d6c17b24b8d83439f055567b1057f2973c431e0c5bf514`。本次直接解析其字段和全部数组维数，读取四组收缩/P范数摘要、三组残差/误差/符号、径向种子及五个排除区间；仅抽看数组首条，**未逐条验证5302个有理数、任何有限行或其不等式**。源文件也未导出这些逐行认证。原100位算法的R/h精确条目在所查原稿及原CERT输出中未见，不据此宣称所有未查历史位置都不存在。

补充精度边界：S7的 `true_infinite_residual_upper` 三点两列均记为约 `3.73254e−64`；相应全解误差依次约 `6.15859e−64`、`1.76992e−63`、`2.81901e−63`。这些是旧附件数值的查读记录，未成为本次新算术认证。该证书不可能由较晚的C094审查反向纳入原C093 fresh绑定；C095对它有明确查读，当前native请求仍未携带。
