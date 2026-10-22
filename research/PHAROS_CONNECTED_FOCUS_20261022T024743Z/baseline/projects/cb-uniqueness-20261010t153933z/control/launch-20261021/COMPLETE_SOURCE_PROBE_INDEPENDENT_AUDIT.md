# 两项完整源探针的独立反压

sub57；ADVICE_ONLY；2026-10-21。两稿均已完整 RESULT／自然返回。以下为阅读审查，不是 native 验证；固定 PROBLEM／GUIDANCE／UNIQUENESS_ONLY。

**结论。** 两个首消费者失败的解释基本成立；不能推出“完整系统只有 Green 信息”。未发现推翻其主要恒等式的代数或域错误。N 有一项可消费的旧约束被遗漏，它能精确算出总余项，却不能成为新的唯一性输入。

**A：消元保真，消费者确实重复。** 任意包围球上的增广系统保留原右端 \(b_p\)、全兼容行和 \(E(A_j)\)，重建给出双向等价 \(S\iff Z_1=Z_2\iff F_1=F_2\)。这仍包含完整物理源选取，绝非单条能量式。裸层核 \(E(D_j)\) 的歧义与填充域核 \(E(O_j)\) 被分别处理；\(q_j=\partial_\nu p-\Lambda_jp_j\) 已选择实际密度。隐藏域传输没有误用 E 上相等。[A §§2–5]

真正重复发生于加权消费者：\([L,h]U_j\)、\(-p_j\partial_\nu h+[\Lambda_j,h]p_j\) 都留下；完整跨壁乘积抵消后正是 A08 的 \(B(a,b)=\int\Re(e^{-i\phi}W)(C_aH_b-C_bH_a)\)。隐藏流体差值和 SUM 的 \(2p_I\) 均未删掉。新稿没有第二个界；即使将来证明 \(p_{nm}=R_{nm}=0\)，也尚未排除19b530的全零分支。[A §§7–10；H1]

**N：物理耦合未被穷尽。** 标量／面积密度区分、曲率项、

\[
\dot\nu=-\nabla_\Gamma h+(D_\Gamma\nu)\tau,\qquad
\dot j/j=Hh+\operatorname{div}_\Gamma\tau
\]

均正确保留。局部 \(H^{s+2}\to H^s\) 论证使用完整出射逆，没有删内核。给定嵌套外扩同胚是额外假设；端点相等不推出途中相等。固定 p 的移动 Cauchy 数据恰好抵消源演化中的局部项；全路径实能量恰好为壳 Green。双交换子的非局部乘积也不是所需符号的伴随平方。[N §§2–7]

**一个准确遗漏。** N PROOF L429–448／STATEMENT L150–155只给 \(E\le4k^2M\)。实际上，令 \(u=U^0|_\Omega\in\mathcal E\)、\(W=u/p\)、\(M=\|u\|_2^2\)。已接受4cd51第1部给整个共振空间上的 \(\Pi\partial_du=0\)，故

\[
\int_\Omega\bar u\,\partial_du=0,\qquad
R=-2k^2M,\qquad E=2k^2M.
\]

这来自全壳 Dirichlet 条件及坐标乘子，不需额外入射、简单谱或除以零模。因此“R未控制”应准确理解为“没有实际源给出的相反比较”；这个总量本身可求。它对任意壳本征场成立，不能区分纯 p 与其他入射，也不使剩余困难变小。[F；N §6]

旧 N07 的精确失败是两符号 Wronskian 在每个正则层归并为同一 \(n''+n+M-P-T'\)，且 \(H_\psi=J_\psi\)，投影消掉待估相关量；新 N 在完整空间积分能量时失去独立性，技术步骤不同，均未给源比较。更未给 ddd197 所需的实际 \(t_a=0\) 与内部节点迹归属；其规范体源响应 \(v_a\) 不能直接换成形变场。[H2；F]

**可延续输入：没有找到。** 原 p 初值、几何实现性、完整边界连通性仍在系统中；本次未从中提取出区别于旧无号余项的完整可测试命题。“再控制 R／交换子”只是重复欠账。不能将此扩大为普适源不可能论：R019完整双壁—共同远材料—联合闭合及早期 entire 族保持高可信；C137独立完整源误差×原 p 响应预算仍是正面小量，不能被本次失败覆盖。[C]

就通向唯一性的关键缺口，两 probe 均评 **lack of progress**：没有排除分支或降低剩余难度。完整接口可复用，当前两个消费者不宜仅换记号续做；这不是关闭所有 DtN／形变路线。

---

**精确来源、真读范围与版本（不计正文）**

所有路径相对项目根 `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/`。最终绑定时间为2026-10-21 12:42 UTC；只对下列四份新主稿做 SHA256，没有全库 hash。

| 标记 | 实际阅读范围 |
|---|---|
| A | `workers/stage11a/results/launch-20261021/NONLOCAL_SOURCE_SCHUR/`：`STATEMENT.md` L1–173、`PROOF.md` L1–518、`RESULT.md` L1–106、`SOURCE_SCOPE.md` L1–132，全部。自然报告 `worker_report/stage11a/20261021T123415Z.md` L1–137，全部。正文 A 的节号指 PROOF。 |
| N | `workers/stage11n/results/launch-20261021/COMPLETE_SHAPE_EVOLUTION/`：`STATEMENT.md` L1–212、`PROOF.md` L1–553、`RESULT.md` L1–90、`SOURCES_REUSE.md` L1–85，全部。自然报告 `worker_report/stage11n/20261021T123549Z.md` L1–145，全部；自然报告出现后才作最终判断。正文 N 的节号指 PROOF。 |
| F | 成功 native `fact_get` 读取 **完整 statement／predecessors**：`19b5305b7bbd1e8b`、`ddd197d425ff2446`、`4cd51a75ed22d09d`、`edce6d1507222d53`、`ccec61f8b1a236b2`、`bac853bef83a2581`。未读取它们的 proof，不声称重验。19b530使用两分支与全源定义；ddd使用D1–D3；4cd使用第1、6部；edce使用完整源；ccec使用形变／源域范围；bac仅核对其抽象范围。保存在事实正文中的旧 AUTHOR 标签不覆盖实际 fact_get 身份。 |
| H1 | `stages/20261014T075449Z/authors/A/round08/WHOLE.md` L635–1088、1331–1541，均逐段读完；特别 L871–938 的完整极化补偿、L940–1039 的作者对数计算、L1041–1088的19b530消费者。只按作者证据比较，未接受其渐近结论，也未重读前634行的测度构造。 |
| H2 | **准确为较早阶段 N07**：`stages/20261013T170103Z/authors/N/round07/DERIVATION.md` L1–63、260–683；`worker_report/stage11n/20261014T043241Z.md` L1–182全文。重点为(4.7)–(4.9)、(6.2)–(6.8)、(7.7)–(7.9)。未读其L64–259，不将其他阶段同号N07混入；全部仍为作者证据。 |
| L | 仅定向读已有本地原文抽取：`literature/papers/Kirsch_1993_domain_derivative.txt` L135–335（Theorem 2.1及出射球DtN变分逆）；`literature/papers/2011.10344v1.txt` L391–595（定义5–6、Problem 10、Theorem 13与所读证明开头）。没有重做一般局部唯一性文献调查、PDF全文阅读或重放作者页图。OCR空缺不充当公式证据；本审查对新稿公式作直接乘积／材料导数核查。 |
| C | `PROBLEM.md`、`expert_guidance/GUIDANCE.md`全文；`OPERATOR.md`当前授权／语言入口；`ROUTES.md` L1–20、40–83、154–158。R019沿本轮用户指令与前次已定位审查基线；没有继续查原证书或重跑计算。C137此处只引用路线板L156已恢复机制，不冒称本次重读／重证原稿。 |

| 新稿 | SHA256 |
|---|---|
| A STATEMENT | `3de9aa50e920e184bcdbc03472e6e1591c6e46144bc8c7fa05947eb239b2739c` |
| A PROOF | `c642bb07901904037dbbddc0fb4b17fb30e66a5c0a95b7f2624a98df12fbb13b` |
| N STATEMENT | `d766033b4c4dd7557b99b9a8a7e0a134a9ef874568fbd3920a66d9ef506bc2ac` |
| N PROOF | `beac77f66df272ca13e62066523e925fedd47b4113b58592e7105532b7e8c434` |

本次没有 actor、fact_submit、数学计算、worker私有记忆读取、GM／路线板／Goal／在途gate写入；仅写本任务明确指定的审查文件。不干预条件接口gate或任何在途构造。
