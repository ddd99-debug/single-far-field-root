**固定原六旋钮的局部完整前向预算：有界适用性筛查**

execution_backend: PHAROS。reader: sub62。2026-10-22，Asia/Hong_Kong。
assignment: `tasks/focus-review-1200-20261022/HELPER_FIXED_KNOBS_FORWARD_SCREEN.md`。
status: **POSITIVE_APPLICABILITY_ADVICE_ONLY；不是新证明、lemma、fact 或 gate。**

**结论。** main 的新假设有具体的已接受来源支持，值得形成一个完整、有限的 worker 问题。`edd0edcc980e8fcc` 的证明在选择同步调谐分支之前，已经控制了独立 `(f,s)` 邻域上的归一化 Schur、完整接收场、原入射负载、补空间背景及其导数；完整 radiation Gram 的正下界也在这个邻域的全部实参数上成立。固定旋钮对应其中的 `s=0`，不是越出已付参数域。没有识别到为了这一局部前向预算而必须保持 `Re Z/t_h²=A_m` 的首个未付分析估计。

这个判断不是说接受陈述 S5 已经证明了固定旋钮版本。S5 的实际映射明确是 `D_h(f,u_h(f))`；所需新映射是 `D_h(f,u_h)`。尚须由 worker 将完整物理重建、可逆性、实际导数和余项合成为后者的明确命题。本报告只定位其已付输入和完整待证明规格，不构造该证明，不把它登记为事实。

**已接受对象与读取身份。** 本轮 fresh `fact_get(edd0edcc980e8fcc, with_proof=true)` 成功返回全部 S/P 和三个直接前件 `be009316fe50f7a8`、`9c6765dbbdd8695f`、`edce6d1507222d53`。开始显式传 project 的一次读取报错；改用本 helper 已固定项目的默认调用后成功，没有提交或重审。完整自然报告 `worker_report/stage11a/20261022T095309Z.md` 给出实际 run `20261022T094059Z_a126db017c2e`、correct / 0 critical / 0 gaps，并包含整个 terminal diagnostic。本轮全部读完该报告。

源目录记为 `R35 = workers/stage11r2b/results/launch-20261022/C_LOCALIZED_RETUNED_NONLINEAR/`。fresh native 字符串各补回一个末端 LF 后与当前 `R35/S.md`、`R35/P.md` 的 SHA-256 完全相同：

| 对象 | SHA-256 |
|---|---|
| S，212 行 | `a126db017c2e4daa80ba0bfdeb5d2b1cbc4c06896b5480fc090b46356ac94fdc` |
| P，862 行 | `6faa35c8fb4f3cc90caf4c57c549c02d80bf46f222b6398778c48b816cfb8901` |

`S/P` 中历史 `AUTHOR_UNVERIFIED` 标头保持原字节，不覆盖当前 native accepted 身份。本轮没有继承 sub61 或 gate reader 的全文阅读信用。

**从 product 邻域到实际观测的完整来源链。** 下表的估计是对已接受证明的范围定位，不是本报告新增的引理。

| 待检查输入 | 精确个人阅读位置 | 对固定旋钮切片的意义 |
|---|---|---|
| 同一 actual root、全三模态和完整 complement | P1–83，尤其 (1.1)–(1.4) | 所有基线是同一 `u_h`。没有把闭腔根、自由负载或删列矩阵换进去。 |
| 暴露支撑上的局部 `O(t_h)` 因子 | P85–126，(1.5) | 来自同根完整 aperture TV 和固定壁的分离 Poisson kernel。不是仅由远处收敛推断，也不依赖 A42。 |
| 固定环境 chart、合法性及独立补空间逆 | P128–225，(2.1)–(2.6) | `Phi_f` 的整个 collar 必须远离全部 mouths/routes/cavity/tuning supports；`u=u_h` 是允许参数。完整 CB、完整流体、固定 B 和 `delta/2` 在这里按一般实参数处理。 |
| 全局 lift 差与两侧局部 Schur 配对 | P227–274，(3.1)–(3.4) | 在独立复 product 球上先得 `w-w^0=O(t_h||f||+t_h²|s|)`，再得 `Z-Z^0=O(t_h²(||f||+|s|))`。归一实部随 f 变化的大小已在此受控。 |
| 背景、完整 aperture traces 与参数导数 | P276–328，(3.5)–(3.7) | 全背景保持；归一 aperture 差保留 `h^(3/2)`。Cauchy 估计在较小独立 product 球上给包括全部 f 方向的四阶混合导数，不是只沿隐式分支取导。 |
| 原完整 Y 的固定观察算子 | P330–415，(4.1)–(4.4) | 固定辅助 `C_a` 用种子的 `O_(2eta)` 余量支付原 `O_eta`；完整球面公式保所有 FF4 方向。`O_a:H¹→Y` 与 h、f、s 无关。没有换成缩小 collar 或只看实迹。 |
| 归一接收场、原负载、背景、Schur 的导数 | P392–415，(4.4) | `H=t_h^-1 O_a w`、`V^obs=V_a+O_a v`、`bhat=t_h^-1 L_p(w)`、`M=t_h^-2 Z` 在分支选择前统一受控到四阶。只对已付的 H¹ 差除以 t_h；没有把整个腔内 `w^0/t_h` 当有界。 |
| 完整物理场、体源相消及原 plane | P505–552，(6.1)–(6.4) | 对实参数、满足 `Z alpha=b` 的真实系数，全部 moment sources 相消；完整外域唯一性识别原单位 plane 的实际总场。`b=4pi F_lift(-d)`，不是自由三维输入。 |
| 完整耗散恒等式 | P554–576，(6.5) | 原文明确适用于 product 邻域每个实参数，before or after retuning。`Z^T=Z`，全 Gram 实对称，所有交叉项保留。 |
| 正 Gram 的共同邻域 | P578–597，(6.6)–(6.7) | 由 receiver 在整个 product 球的差估计，将完整归一 Gram 保在 `Ghat >= (g_m/4)I`。这个收缩不是先代入 `s_h(f)` 才成立。 |
| 后续物理重建、C³ 与完整 Taylor 的现有落点 | P598–659、661–805 | (6.8)、(6.10)、§7 和 §8 的结论最终写给 retuned map。它们是新 worker 需改写、核对的接口，不能原名改成 fixed map 后当作接受结论。 |

**实部不恒定在哪里进入，哪里不进入。** 在目标切片上应保留

\[
 M_h^{\rm fix}(f)=t_h^{-2}Z_h(f,u_h),\qquad
 A_h^{\rm fix}(f)=\operatorname{Re}M_h^{\rm fix}(f).
\]

`A_h^fix(0)=A_m`，其后允许实际变化；P(3.4)、(3.7) 已控制整个 M 及其导数。P(6.5) 保证实参数上的实部为实对称矩阵。P(6.8) 后面的逆估计明确只用二次型的耗散虚部和正 Gram；所引文字没有使用实部对 f 的常量性。因此从来源适用性看，`A_h^fix(f)` 的变化没有暴露新的逆估计缺口。这里不要求 complex f 上的 Gram 正性，也不把实能量论证套到复几何；复 product 球用于已付系数和导数，物理重建使用实切片。

恒定实部在原稿的实质用途是 P§5 的六实控制目标本身，以及 P755–757 中 `Re M_1=Re M_2=0` 的导数简化。固定旋钮版本不能保留这个简化。它也不能先取 retuned 的场导数，再只删掉写在外面的 `u_h'`、`u_h''` 项：需要对原独立参数式取固定 u 的 f 导数，保留实际 `Re M`、Gram、receiver、load、background 的全部变化。控制位移 `O(t_h²)` 不意味着这些归一化反馈可以忽略。

P827–830 的压力测试针对任意未缩放的六控制变动；它说明 `|u-u_h|` 不能任意大。固定 `u=u_h` 正好满足这项限制，并不与该测试矛盾。以上判断只覆盖指定的暴露局部通道，不支持腔内任意 forcing 或完整外逆的 h-uniform 估计。

**唯一建议：形成一个完整的 fixed-knobs worker 命题，而不续写旧 conditional-forward 口号。** 以下是待证明的工作规格，不是本报告宣告成立的新定理；本轮不派工、不 gate。

冻结 R35 的一个有限 be009 设计、原 k/d/p、全部 routes/rows/modes、六个原 profiles 和实际根 `u_h`，并采用 S55–78 的完整分离支撑、同一 `Phi_f`、同一物理 C² 范数及 Banach 空间 E。六旋钮固定指：对每个 h 保持其原 seed 值 `u_h`，不要求不同 h 使用同一个数值六向量。令

\[
 \mathcal F_h^{\rm fix}(f)
   =U_{D_h(f,u_h)}-U_{D_h(0,u_h)}.
\]

worker 应证明存在依赖冻结设计与支撑、但不依赖 `0<h<h_fix` 的 `r_fix>0`、`C_fix<infinity`、`h_fix>0`，使如下**完整结论共同成立**：

- 每个光滑实 `f`、`||f||_(C²)<r_fix` 产生实际合法 C∞ CB，完整外域及 `B\closure(D_h(f,u_h))` 连通，原 B 不动，几何 gap 至少 `delta/2`，原 K 和整个 `O_eta` 仍可用。
- 上式作为 E 球上的映射延拓为 C³，实际物理材料限制在光滑 f；其值在原 Y 中，且

  \[
  \|\mathcal F_h^{\rm fix}(f)\|_Y\le C_{\rm fix}\|f\|_{C^2},
  \qquad
  \sup_{\|f\|<r_{\rm fix}}\|D^j\mathcal F_h^{\rm fix}(f)\|_{E^j\to Y}
     \le C_{\rm fix},\quad j=1,2,3.
  \]

- 对 `||f_0||<r_fix/2` 且整段 `f_0+theta a` 留在 `r_fix` 球内的增量 a，完整二阶 Taylor 余项满足

  \[
  \|\mathcal F_h^{\rm fix}(f_0+a)-\mathcal F_h^{\rm fix}(f_0)
  -D\mathcal F_h^{\rm fix}(f_0)[a]
  -\tfrac12 D^2\mathcal F_h^{\rm fix}(f_0)[a,a]\|_Y
  \le C_{\rm fix}\|a\|_{C^2}^{3}.
  \]

- 导数必须是这个原 plane、固定六旋钮、完整实际材料映射的导数。特别需内部核明：在原基点，普通一阶方向是实际 outgoing shape solution `E_(D_h)[-q_h a]` 的原 Y 观察；二阶项是同一未调谐 normal-graph convention 的完整二阶项。此处只是规定需核的接口，未计算 carrier 张量、共同漂移或双符号响应。

为使此规格成为可供下游依赖的结果，worker 需在**同一完整证明**中支付/明确调用下列输入，不能把它们变成附加的未知假设：

1. 同根完整 complement 逆、aperture TV 和全三列正 Gram 基线，以及支撑上两个 `O(t_h)` 因子；准确使用 accepted R35 的整项前件和 P1–328，保留原固定 chart、各半径选择顺序和 `u_h` 的真实合法范围。
2. 独立 product 球限制到 `s=0` 后，`M_h^fix`、`H_h`、`bhat_h`、`V_h^obs` 的共同 C³ 预算，明确 `A_h^fix(f)` 的实际导数受控而不是为零。完整 aperture 差及其导数若进入论证，须保持 P(3.6)–(3.7) 的实际 trace/area 含义。
3. 在同一实球内保留全 Gram 下界，并将 P(6.8) 的耗散逆估计明确落实到变化的实对称 `A_h^fix(f)`。原稿最终只写 retuned 形式；这一步应在新命题中明确承担，不能把 `M=A_m-ikGhat` 当固定切片的恒等式。
4. 从所有 moment sources 的相消、原 load Wronskian、完整辐射恒等式和全外域唯一性识别 actual `U_(D_h(f,u_h))`；`alpha_h=t_h^-1 c_h` 的大腔幅度仍在，所有 receiver、load、Gram、background 都随同一物理几何变化。
5. 原 `O_eta`、完整 FF4 的固定观察算子，整个实球上的实际 C³ 乘积/逆矩阵预算、完整线性/二次系数识别和同一 Y 中的 cubic remainder。不得由弱迹或缩小 collar 代付，也不得直接沿用 retuned 的系数。

这是一个具体的新接口：R35 已付的 product/Gram/observation 输入足以支持认真提出该完整工作问题。首个尚未作为独立 worker 结论完成的环节，是将这些输入合成为 `mathcal F_h^fix` 的实际重建与导数预算；本筛查没有发现其前面还需要一条新的、未付的 PDE 范数假设。若后续作者只能把上述归一 receiver/Gram/derivative 控制重新写成 conditional hypotheses，而不能精确消费 R35，便未完成这个问题。

**与现有消费者的精确边界。**

- N46 的 S57–72、P60–95 明确使用固定原 `u_h` 的完整 `E_(D_h)^+`。上述新规格若完成，可消除“预算属于调谐 map、线性消费者属于未调谐 map”的这一参数选择错配；并不接受 N46。`294985fb2b6600fd` 保持作者级 trace 选择及原 full-Y bounded failure，N46 S143–173 的实际目标完整延拓缺口不受这个前向观察估计解决。
- native `91c17995419db195` 保持单个固定 body/profile 的实际双符号归一序列和发散成本范围。它的补偿形状、整个 carrier 支撑必须落入新规格允许的分离 P；仅 r 的支撑落入 P 不足。新 C²→Y 预算不提供随 h 的所有高频/符号/phase 常数，也不提供给定幅度或费用。N37 的 X 还含复方向远场 `Q_sigma`，不能把 R35 的实球面 FF4/Y 预算自动改称其完整 X 预算。
- `0344a2af43a272ae` 保留同一个有限实际设计上的 exposed zero/annulus 来源信用；不能从一个固定设计的正 Gram 推出跨设计的 beta、phase gradient、chart reserve 或 zero persistence。新预算本身不需要假定 q 处处不为零。
- A42 的 ordinary unretuned response 仍为作者方法输入，未用于替代全非线性估计。C049/C050 的原三模态、原 plane、Gram/passivity 机制通过 be009/R35 的原生调用保留信用；本轮没有重证历史。C093–095 的 joint self-consistency 正面信用保留，未进口其 whole-wall inverse。
- R36 的 actual retuned tensor/common drift/finite columns 与 kernel tests 仍有独立价值；本轮没有计算它们。N47 的 actual target working collar、R19 的 across-design atomic source margin、A48 整个 R18 gate 和 sub63 宏审均未接管、打断或改派。前向上界不提供实际 target inverse、相对残差/radius 比较、迭代或第二整壁。

**个人阅读账本与未读边界。**

| 对象 | 本轮实际阅读范围 |
|---|---|
| 指定 helper TASK | 全文；先从 helper cwd 直接路径失败后定位到同一 parent 项目。没有访问其他项目。 |
| PROBLEM / OPERATOR | PROBLEM 全文；OPERATOR 当前覆盖及偏好 L1–140。未声称重读其后旧阶段指令。 |
| current GUIDANCE | L1–130，含本次新假设和当前约束；另 L236–285 的历史使用/禁止误引范围。未声称全文读完 383 行历史。 |
| R35 native / source S | fresh 整个 native statement；源 S1–212 再全文按行读；完整字节绑定如上。 |
| R35 P | **全部 P1–862**：分别完整显示 1–220、221–445、446–665、666–862；§§1–9 均亲读，覆盖完整 product→observation→Gram→物理重建链及 retuned 导数落点。 |
| R35 科学 sidecars | SOURCE_READINGS1–184、SELF_AUDIT1–134、RESULT1–82 全文。其原历史 author 状态按当前接受身份解释；其中列举的前件阅读范围不转算成本人的全文阅读。 |
| 实际 gate 自然报告 | `worker_report/stage11a/20261022T095309Z.md` 1–206 全文，含整个 terminal diagnostic。未读全部 raw verifier log，也不继承他人的阅读记录。 |
| main 当前假设与警告 | fresh GM `cd6429c012193d40`、`aae95ac07ab40186` 全部 claim/evidence/status/links；均为 open awareness，无 fact 身份。 |
| N37 | fresh `fact_get(91c17995419db195)` 全 statement 141 行及直接前件。未重读全 proof，未开展高频计算。历史 author 标头不覆盖该 native fact 身份。 |
| N46 接口 | `workers/stage11n/results/joint_limit_n46/S.md` 全173行；P1–145，核 actual fixed-knobs 线性反馈和域声明。没有重作上一任务的整个独立审查，也不把其 advice 变成接受。 |
| 未重读/未消费 | be009、9c6765、edce6 的长证明和 C049/C050/C093–095 原历史未整库重读；本轮直接承重来源是 fresh accepted R35 全 S/P。没有读取 N47/R36 在途证明或 private worker memory。 |

最初过大的合并显示发生截断，未计为完整阅读；上表 S/P、报告和所用范围均随后按有界完整显示恢复。native 副本只保存在本 helper home 的 `FIXED_KNOBS_NATIVE_edd0_S.md`、`FIXED_KNOBS_NATIVE_edd0_P.md`；它们是原已接受源的复制，不是新证明。字符串保存与 SHA-256 仅做来源绑定，没有数学计算。

**返回边界。** 本轮交付这一有界适用性意见与一个完整 worker 问题规格。没有 fact_submit/gate、proof construction、新 actor、数学计算、private memory 访问、根策略/事实/GM 编辑、上传/外发、模型/账户/Goal/二维操作或自动后继。原 review anchors 与 stop-loss 保持；原题仍 OPEN。
