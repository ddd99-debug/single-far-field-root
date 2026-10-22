**C096/C097：真实拓扑、完整 ports 与 single-K hidden 接口｜2026-10-21｜sub58**

结论：**已恢复 C096 完整 T/P/G/F 修订证明及其直接原审查链；未发现可额外迫使一般 X 的 hidden Cauchy 缺陷消失的旧条件。** 完整 port 系统确实保留实际单位平面波、全部壁和全部共振核，强于任意密度的零辐射矩式；但代入两实际场后，其匹配条件与原同数据条件等价。C096 的空集结论另外消费“嵌套＋共同开壁”的刚性，C097 更正该刚性早已由 C033 覆盖。不能把完整 port 表示本身当作一般 CB 的排除原理。

这是历史证据与接口综合，未作新证明生产或 gate。完整且有原审查的历史结果按准确范围保留为高可信基线；本次跨接口判断是 advice。**C096 本次全文覆盖的是最终 T/P/G/F 陈述、证明及两份对应原审查和修订附录，不是 C096 全目录；C097 只覆盖更正、结果/依赖范围、完整球面匹配模块及定向审查，不是整份 C097 证明。**

**四种连接性及真实 SC。** C096 proof 15–73 的正面拓扑机制是 collar、Mayer–Vietoris、Poincaré–Lefschetz 和光滑嵌入球面定理。令 \(M=\overline D\)、\(N=S^3\setminus D\)，材料连通时，collar 开覆盖给
\[
0\longrightarrow\mathbb Z^b\longrightarrow
\mathbb Z\oplus\mathbb Z^c\longrightarrow\mathbb Z\longrightarrow0,
\qquad b=\#\pi_0(\partial D),\quad c=\#\pi_0(N),
\]
故 \(b=c\)。在本固定光滑、一侧、完整嵌入类内，材料连通且自身完整外域连通已经推出完整边界连通；反向也成立。此结论不要求柄数为零。

SC 从**真实 \(\pi_1(D)=0\)** 出发。collar 保持同伦型，随后才取阿贝尔化得 \(H_1(M;\mathbb Z)=0\)；对偶与 pair 正合列给 \(H^1(\partial M)=0\)，故每个边界面是球面；上述连接性留下一个球面，光滑嵌入球面定理识别其有界侧为嵌入闭三球的内部。反向由三球本身支付。因此 SC 是此类中的光滑嵌入三球类，且 SC 严格包含于 CB。这里没有用一般的“\(H_1=0\Rightarrow\pi_1=0\)”替换假设。树状正半径 1-handle 连接球节点和 \(m\) 个实心环面节点时，van Kampen 给自由积 \(F_m\)，边界 genus 为 \(m\)；CB 对所有 \(m\) 成立，SC 恰为 \(m=0\)。这是可有任意柄的正面族及严格包含证明，**不是把所有 CB 分类为 handlebody**，也没有宣称其嵌入补域是标准 handlebody。

| 对象 | 准确条件与作用 | 没有支付的结论 |
|---|---|---|
| \(D_j,\Gamma_j,G_j\) | 材料路径连通；完整壁；自身完整流体 \(G_j=\mathbb R^3\setminus\overline D_j\) 连通。C096 G 支付该类的边界连接性；T 用它传播共同壁并用 \(G_j\) 继续实际场。 | 不推出 \(G_1\cap G_2\) 连通或无 hidden。SC 约束的是材料的 \(\pi_1\)。 |
| port 分域 \(\Omega_j=B_\sigma\setminus\overline D_j\)、\(E_\sigma=(\mathbb R^3\setminus\overline B_\sigma)\setminus\overline D_j\) | C096 P **另假设**三者为连通 Lipschitz 域，材料在切面 collar 及外侧相同，切面横截穿材料。 | 不是从自身 \(G_j\) 连通自动取得任意切面的分域假设；\(E_\sigma\) 也不是全部共同流体。 |
| T030 的 \(S_V=\operatorname{supp}(W_1-W_2)\) | 对不同、实际同数据 CB 原对，非空紧连通，两完整原壁包含于其中；实 \(\chi\) 的零交换子迫使其在 \(S_V\) 上为同一常数。 | 不是 \(\operatorname{supp}(L V)=\Gamma_1\cup\Gamma_2\)，不保证 \(\operatorname{int}S_V\) 连通、正宽、hidden 差值为零。 |
| C084 的 filled \(K=\mathbb R^3\setminus E_\infty\) | 已恢复的 C084 卡与 e069 的原材料交叠，使本 CB 原对只有一个 \(K\)，合法整块选择只有两原端点。 | \(K\)、\(S_V\)、表面源支撑不是同一个对象；单 \(K\) 不是逐 hidden 分量换场许可。 |

**完整 port 的实际映射。** C096 P1–P4（proof 204–276）取实际流体口 \(S=\Sigma\setminus\overline D_j\)，其余所有真实内/外墙为 \(W_j,W_E\)。记
\[
\mathscr V_j=\{u\in H^1(\Omega_j):\gamma_{W_j}u=0\},
\qquad \mathscr X=\gamma_S\mathscr V_j=H_{00}^{1/2}(S).
\]
这里是 quotient energy trace；其平方范数含
\(\int_S|v|^2/\operatorname{dist}_S(x,\partial S)\,dS\)。实际材料口不能用指标函数从任意整球迹裁出。相同 collar 识别两内域与外侧的迹空间，商空间给有界 lift \(R_j:\mathscr X\to\mathscr V_j\)。

以 \(a_j(u,z)=\int_{\Omega_j}(\nabla u\cdot\nabla\bar z-k^2u\bar z)\) 定义弱 conormal。全 Dirichlet 核 \(\mathcal H_j\subset H^1_0(\Omega_j)\) 的端口法向映射为
\[
\langle N_jh,\varphi\rangle=a_j(h,R_j\varphi),\qquad
\operatorname{dom}\mathcal C_j
=\{v\in\mathscr X:\langle N_jh,v\rangle=0\ \forall h\in\mathcal H_j\},
\]
\[
\mathcal C_j
=\{(v,\Lambda_j^{\rm reg}v+N_jh):
v\in\operatorname{dom}\mathcal C_j,\ h\in\mathcal H_j\}.
\]
Fredholm 相容条件和全部多值 conormal 都保留；\(N_j\) 的单射性也已证明。外侧取 \(b_p\) 在整个 \(S\cup W_E\) 零迹、\(b_p-p\) 出射；\(z_v\) 在 \(S\) 取 \(v\)、在 \(W_E\) 零迹且出射。以从 \(E_\sigma\) 向球内的法向定义
\[
\eta_p=\partial_{n_E}b_p|_S\ne0,\qquad
\Lambda_E^+v=\partial_{n_E}z_v|_S,\qquad
\mathcal E_p=\{(v,\eta_p+\Lambda_E^+v)\}.
\]
这是**全部共同外材料与原单位 \(p\)** 的真实响应，负载不可自由选。FF4 下
\(\operatorname{Im}\langle\Lambda_E^+v,v\rangle=-k\|F_{z_v}\|^2/(16\pi^2)\)；此出射项带有固定仿射负载，不能单凭其符号宣称实际匹配不存在。

准确系统是
\[
(v,\eta)\in\mathcal E_p,\qquad(v,-\eta)\in\mathcal C_1\cap\mathcal C_2,
\]
等价于保留全核的
\[
\begin{aligned}
v&\in\operatorname{dom}\mathcal C_1\cap\operatorname{dom}\mathcal C_2,\\
(\Lambda_1^{\rm reg}+\Lambda_E^+)v+N_1h_1+\eta_p&=0,\\
(\Lambda_2^{\rm reg}-\Lambda_1^{\rm reg})v+N_2h_2-N_1h_1&=0.
\end{aligned}
\]
两方向都已付：实际同数据场限制给系统；系统的 witnesses 在真实壁零延拓后，于**整张球面**匹配 \(H^{1/2}\) 迹，再取消口上的相反 conormal，得到各自整个 \(G_j\) 的 \(H^1_{\rm loc}\) 解。边缘无漏掉的线源，真实材料壁源没有被抹掉，外域唯一性将 witnesses 识别为原实际场。该证明不需要内部非共振或统一几何逆估计。

C096 P5 的另一个箭头是“系统有解 ⇒ 实际同数据 ⇒ **T** ⇒ 两体相同”，故 proper nested、共同开壁条件下系统为空；全部正半径有限球/环面 completion 都按这些假设排除。C097 的贡献更正指出：C033 assertion 2 早已将暴露共同片传播到两个完整边界分量；CB 的边界连通使两体相同，嵌套时外层自身外域正是 \(E_\infty\)，共同片必暴露。C096 的独立 flat-contact/GL86 证明仍完整有效，P 的边缘 gluing 仍有用；修正的是贡献归属，不是撤销原证明或原接受。当前 e069 已消费这条共同壁刚性和原对 N/X 入口。

**整球面版本也有原件，不是待补的物理化。** 本次另定向读取 C097 获审 proof 446–538：对它的指定 reflected radial 族，\(R_0=3a\) 包含所有材料，\(\mathscr X=H^{1/2}(\Sigma)\)，完整内关系保持全部 \(\mathcal H_j\)。法向改为向外径向，其负载与关系为
\[
\Lambda_{\rm out}Y_{\ell m}=k\frac{h_\ell^{(1)\prime}(kR_0)}{h_\ell^{(1)}(kR_0)}Y_{\ell m},\qquad
b_p=(\partial_r-\Lambda_{\rm out})p,
\]
\[
(b_p)_{\ell m}=
-\frac{4\pi i^{\ell+1}\overline{Y_{\ell m}(d)}}
{kR_0^2h_\ell^{(1)}(kR_0)},\qquad
(g,\Lambda_{\rm out}g+b_p)\in\mathcal C_+\cap\mathcal C_-.
\]
这里 \(b_p\) 是 conormal **负载**；不要与上一段 C096 名为 \(b_p\) 的外域**场**混淆。该整球匹配含 realizing fields，已证明非空当且仅当两实际远场相同。其空集结论消费**该族另行证明的排除**，不是从 port 定义或 C096 T 推出；该族的共同流体已由 radial escape 证明连通，根本没有 hidden 分量。本次不重读/重算其有限 jet、周期能量及代码，也不把这个族的空集结论移植到一般 X。

**为何 current X 的缺口还在。** \(\mathcal H_j\) 是同一切开自身域上的零口迹 Dirichlet 模态，**不是**共同 hidden 域 \(H_\alpha\) 上的 \(\Delta_\alpha=(U_1-U_2)|_{H_\alpha}\)。单射 \(N_jh=0\Rightarrow h=0\) 比较的是同域、同壁、同完整 Cauchy 数据的 witnesses。两原域不同；上面的差关系允许 \(\Lambda_2^{\rm reg}-\Lambda_1^{\rm reg}\) 与两个完整核项共同平衡，并未令某个 \(N_jh_j\) 单独为零，更未给 \(\Delta_\alpha\) 的零边界值。

保留完整物理定义时，\(V=W_1-W_2\) 满足
\[
LV=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2},\qquad
V|_{E_\infty}=0,\qquad V|_{H_\alpha}=\Delta_\alpha.
\]
例如 hidden 的光滑面 \(P\subset\Gamma_1\cap G_2\) 上，仍是
\[
\Delta_\alpha|_P=-U_2|_P,\qquad
\partial_{\nu_1}\Delta_\alpha=q_1-\partial_{\nu_1}U_2,
\]
没有 port 条款把两项同时变成零。C096 明文限制 Rellich 相等于 \(E_\infty\)（79–93、191–193）；其端口边缘是实际材料墙上的边缘，不能拿来代替 hidden 界面。对照 C088 R2 §5，实际代入 \(f=\gamma_1W_2^d,g=q_2^d\) 后，其伴随实现恰为 \(W_2^d-U_1^d\) 于 \(G_1\)，零远场条件正是原 \(F_2-F_1=0\)。因此应说：**port 是保留物理化的精确编码；对已给实际对，它没有超出原完整非辐射差场的新排除条件。** 不能反过来说“任意紧非辐射源已经满足真实 port 系统”。

本次没有发现新的未消费桥梁。若继续当前 hidden-消除架构，仍未付的准确箭头是“原实际同数据＋CB 连接性 ⇒ 每个 \(\Delta_\alpha\equiv0\)”；这只是定位既有缺口，不是新候选定理或新派单。即使支付它，也先只得到 \(G_1\cup G_2\) 上的粘合场，共同材料仍未覆盖，X 尚未随之排除。N 的严格嵌套原对没有共同开壁，也不被 C096 P5 覆盖。仍有用的正面成果是：准确的 SC⊊CB 下游拓扑、任意柄的合法性界限、无需删核的真实 port 与全源 gluing、固定负载和 FF4 符号，以及禁止把旧分离材料结果靠保留嵌套共壁的连接方式直接转成 CB。SC 包含若被未来新承重证明实际调用，再作必要的最小 gate；本次未启动。

---

**精确来源与阅读账本。** 所有历史 Git 路径以下均相对
`R = research/SPRINT-10D-20260905/A01/independent_relay_001/`，只用本项目镜像 `materials/rethlas-history-20261021/repository.git` 的固定 commit **`5afeef3da02a27edf671e3b35f90083fd504ec03`**。没有读默认分支浮动版本。行号按该 blob 文本。C096 最终 S/P 与对应原审查遇截断处已分段补足；C097 及其他来源未补的部分明确只计定向阅读。

| 来源 | 本次实际阅读范围 |
|---|---|
| [固定问题](../../PROBLEM.md)、[当前 GUIDANCE](../../expert_guidance/GUIDANCE.md)、OPERATOR 当前授权/偏好；launch/history 两份 START_HERE | 当前问题/指导全文与所列入口；不执行旧阶段时钟、构造或账户/Goal 指令。 |
| [RESEARCH_REVIEW](../../materials/task_packet/RESEARCH_REVIEW.md)、[SOURCE_MAP](../../materials/task_packet/SOURCE_MAP.json) | 定向 C096/C097 条目、阅读边界和来源；SOURCE_MAP R021/R022/R023（379–424）。旧 `premise_status` 不覆盖当前 GUIDANCE 的高可信历史复用政策。 |
| `continuation_096/STATEMENT.md`、`PROOF.md` | **全部 17 / 360 行，3371 / 42485 字节**。proof 分 1–100、101–220、221–300、301–360 补齐；T/G、P1–P5、有限几何 F、最终重述全部读完。本地 [R022 对应陈述](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/STATEMENT.md)、[R021 对应证明](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_096/PROOF.md)。 |
| `continuation_096/RESULT.md`、`DEPENDENCY_SCOPE.md`、`ROOT_ADJUDICATION.json` | 三份全文。依赖范围中旧“new”措辞由 C097 correction 更正；不改旧字节。 |
| `continuation_096/topology_T001/evidence/submission03_TP_repaired/` | `BINDING.json` 全29行，`ACCEPTANCE.json` 全17行，`ACTUAL_CALL_STARTED.json` 全11行，`RESPONSE_RAW.json` 全20行；请求两字符串与上述 S/P 实际 `cmp` 一致。decoded raw return 的 S 与 S 一致，content JSON 与 structuredContent 相等。没有 proof echo；proof 依准确请求绑定。 |
| `continuation_096/topology_T001/reviews/R1/` | `REPORT.md` **全303行**，分1–110、111–220、221–303；`ADDENDUM.md` **全74行**。前者原 submission01 完整重构，后者同一非作者对 submission03 的准确修订检查。 |
| `continuation_096/topology_T001/reviews/R2/` | `REPORT.md` **全152行**，分1–80、81–152；`TP_REVISED_ADDENDUM.md` **全30行**。未读独立 `SC_REPORT.md`、submission02_SC 的 cap/slit-limit 全证明。 |
| `continuation_097/CONTRIBUTION_CORRECTION.md` | **全11行**；原 C033 attribution 更正本身，不借 C097 的另一族 fresh 转授它。 |
| `continuation_097/RESULT.md`、`DEPENDENCY_SCOPE.md` | **全120 / 27行**；RESULT 即 [R023 对应本地文件](../../materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/RESULT.md)。 |
| `continuation_097/topology_T002/evidence/submission02_shifted/PROOF.md` | 只读 **446–538 完整实际场/球面匹配模块，1322–1349 最终陈述及依赖闭合摘要**；另扫标题定位。未全文读 D0、R1–R4、finite-jet/energy 与计算源/输出。最终完整 S 同时由原返回读回；不声称整份79417字节 P已数学阅读。 |
| `continuation_097/topology_T002/reviewers/R1/REVIEW.md`、`R2/REVIEW.md` | 原审查定向检索 scope/C033/结论；另连续读取端口重构 **R1 237–254、R2 218–242**。两原报告其余中部不计完整重读。 |
| C097 同目录 `R1/v2/ADDENDUM_V2.md`、`R2/v2/ADDENDUM_V2.md` | 明确补读 **R1 1–58、153–166；R2 1–48、111–125**。初次全文显示中部截断，故只计定向阅读；finite-jet 中部未补读。两附录均披露读到旧 disposition 标签，不声称修订附录完全盲。 |
| C097 `topology_T002/evidence/verifier01/{ACCEPTANCE_BINDING,ACTUAL_RETURN}.json`；`execution_evidence/ACTUAL_SERVICE_RETURN_BINDING.json` | 绑定全文、原返回的完整 statement/report/content/structuredContent；返回为该指定族 `correct`、errors/gaps空。请求 decoded proof 与固定 P 的 SHA256 相同，返回 S 的 SHA256 与固定 S 相同。不是本次重新验证。 |
| T030 `candidate002/dependencies/C033_COMPLETE.md` | 本次 **1–27、109–135**，即陈述、PDE 边界及 A/B/C；未重读29–108完整频率证明。文件全哈希与 C097 correction 的 C033 相同。C033 归属另与当前 e069 原生陈述相符。 |
| T030 `candidate002/STATEMENT.md`；`priors/C088_R2_PROOF.md` | 前者**全34行**，后者**全214行**；实际代入重点152–164。原作者页眉不作最终接受状态判据；本次没有重新追索 C088 原全审查链，沿用既有历史卡范围，仅对照其公式。 |
| [C084 恢复卡](RESTORED_C084_RECOMBINATION_INTERFACE.md)、[X overlap 卡](X_OVERLAP_MONODROMY_INTERFACE.md)；native e069 | C084 卡全文；X 卡数学正文至 hidden/gluing 接口，末尾输出截断不计全文；`fact_get(e069ec44db95bf21,with_proof=false)` **完整原生陈述**。未重读本轮 e069 全 proof，未把其它助手阅读冒称本人的原稿阅读。 |

Hatcher、Souza、GL86、Behrndt–ter Elst 的实际用到陈述、证明摘要与适用条件已在 C096 最终 P 及原审查中读取；本次未另打开它们的原 PDF，不冒称重新完成外部文献核验。

**原接受及 author-addendum 边界。** C096 submission03 的实际请求从 2026-10-02 06:51:22 UTC 开始，原返回明确覆盖完整 T/P/G/F，`correct` 且 critical_errors/gaps 空；R1/R2 原报告和修订附录对应相同准确版本。本次实际复核下列哈希，并核对 request/response 关系：

| C096 对象 | SHA256 |
|---|---|
| S | `e6e22f3a570cfc983cb152254141d750e07fba5ae60b0130f9f996ea2735e2ea` |
| P | `b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319` |
| REQUEST | `e72d08e2349152e73a3b3304d86a553545cce5608aa26996df8ce1c2d8b12fef` |
| RESPONSE_RAW | `b01c473b59a02ef3a3f1a0b42010bf9ef108fd78a661edc8df969c24d906babc` |
| R1 REPORT / ADDENDUM | `bee7a05f81c58359e1c3bb86a4404941453e19127055c4d7b8919ba5bbed6f89` / `e968b2a144f43a093f38e06a11df78f7d7647c46ce3d8c578d1d65a88c1015b9` |
| R2 REPORT / TP_REVISED_ADDENDUM | `1fc5b354b1000b7c9393e08f4ecff5009c52e340dea7c18962e83c72640e9506` / `1faf0473dfc889503f5edacb64ad6126ae9779208ab39e8ab446a7be143806a5` |

submission01 的原 P 是 `d9a1ea3c3e4dd1cff95aa9085fda5205d2c9b29405167793c9505fd17c0c199a`；本次只通过原报告/修订记录读取其问题与 diff，不另声称全文重读旧 P。六类修正是平方范数、边界 collar H1 类、仅比较域的局部性、仅参考圆壳共振、CB/SC 量词、正确的 MV 补域理由。最终正文里标为 `Component 2: lead/PORT_BRIDGE_PROOF.md` 和 `Component 3: lead/GEOMETRY.md` 的内容**实际在送审 P 内**，不能误降为接受后作者追加。相反，独立 SC cap/limit 包、CB rank36/diagonal 诊断及未嵌入的后续作者文字不继承这份 T/P/G/F 返回。

C097 correction SHA256 为 `858a1a5ca8beddb307b272a1e626e9b5715dacd3a9b63b19e4c5a4928ed290cc`；R023 RESULT 为 `38bf677e354c22337e5c9fe698db65214837c19c826ab9b67f319cd6bfbf5096`。其另一份实际 fresh 返回于 2026-10-02 10:35:53 UTC，准确 S/P 为 `b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d` / `e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841`，仅为指定 reflected family 及其匹配结论。球面模块在该 P 内；A/B 后续 source/centered-sphere 研究不继承它。旧 literal material-only-circle 句已在 integrated submission02 更正，原 source 副本保留原文不是活动定理。这里既不扩大该接受，也不因未重读它的全部有限 jet 证明而否定原接受。

本次只新增此卡；无新 actor、worker-local memory 访问、fact_submit、数学计算、新几何对、Goal/model/account 或共享 GM/ROUTES/ledger 修改、外部发布。Git/jq/cmp/sha256 只用于读取与字节绑定；未执行任何历史计算脚本。main 可在实际读卡后将上述准确覆盖范围计入现有151账本。
