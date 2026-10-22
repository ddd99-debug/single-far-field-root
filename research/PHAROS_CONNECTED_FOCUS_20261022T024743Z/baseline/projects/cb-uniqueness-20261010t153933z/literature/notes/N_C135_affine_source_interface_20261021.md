# R019 的 entire 辅助族与 C135 order-zero 候选：定向源接口

2026-10-21；sub55；**SOURCE + ADVICE_ONLY，非新 fact**。此卡只比对已存在的完整历史结果，不生成几何、不计算、不重开构造。以下预期接口应交 worker 作最小承重核验；未改任何历史结论或路线状态。

本次阅读发现，必须区分 R019 的两个不同输出。最终共同远环面闭合的中央输入是局部场 `g=p+S_C[p+w]`；但此前 Module I 已有**全局 entire 的辅助入射物理双壁族**。只检查最终局部 g，不能判断整个历史是否命中 C135。

固定原 k,d，R019 中 q0 是正则球模 j0、j3 P3 的有限复线性组合，Q1、Q2 也是有限正则球模。它们是 smooth-angular Herglotz 场。Module I 的 J 后 scoped statement 和 K §2 给出

\[
 f_t=(1-t)q_0+t p+c_1Q_1+c_2Q_2,
\]

以及两件严格嵌套、正距分离、实解析球状障碍和同一个真实出射场，使 `f_t+s_t` 在两整壁为零。t 为足够小的非零实数；这里没有共同远材料。K §4 的原有绕数论证进一步精确消掉两个控制，得到 K10：

\[
 f_t=(1-t)q_0(u_t,\chi_t)+t p.
\]

这是原稿内已经完成的辅助入射结果，未到 t=1。即使暂不使用 K 的控制消除，有限 Q 控制也只改变平滑角余项，不改变其 order-zero 原子类。一般局部 section 与全模解析收敛因此有直接的筛查作用，不能只作为背景提及。

C135 的 K_d 是一个**几何兼容空间**：全壳 E 中所有能产生 tempered entire 内部 germ 的成员都包括在内；定义没有先要求几何已在纯 p 下匹配。其 §1 对任意 entire 入射 f 的完整物理场给出内层势再现，§3 对同一几何保留时间反演的完整平滑散射修正。因此值得 worker 核验的精确陈述是：上述一个固定历史 pair 的兼容空间是否已有

\[
 \alpha_t=t\delta_d+h_t\in K_d,\qquad
 T\alpha_t=\bar t\delta_{-d}+\widetilde h_t\in K_d,
 \quad h_t,\widetilde h_t\in C^\infty(S^2),
\]

从而 `dim_C A_d(K_d)=2`。这是一项有明确历史源的量词反检验，不是让 helper 另造 order-zero 反例。worker 应核清：同一对完整 CB 壁、整个壳核、内侧 germ 而非外侧势、FF4 的时间反演修正，以及 finite regular modes 的确切角密度；不能只拿形式零壁或近似照射作为前件。

若接口成立，否定的是 C135 的**普适**原子秩一候选及其普适临界 Gram 小量上界。它不否定纯 p 的一般 N：`alpha_t/t=delta_d+h_t/t` 仍有平滑项；消掉该项需要 `h_t/t ∈ K_0`，这在变形后的同一几何上没有由历史给出。q0 在基球对兼容，也不意味着它在变形后的 pair 仍兼容。不能沿 t 假定入射不变或把 t 推到 1。

这次接口中的两壁本身已经连通且球状；仅添加 CB 连通性无法修复普适秩一目标。最终原平面反例 `A∪C,B∪C` 是另一输出：e069 的共同壁传播止于独立 C 分量，那里确实缺整个边界连通性。两种用途应分别记录。

**精确源与实际阅读。** 项目根相对路径：

- `materials/history-preservation-20261021/by-id/R019.md`：41–118（q0、真实基场及完整平面）；1459–1616（J 后完整 scoped statement；K §§1–5、K7/K10、最终 scoped theorem；Module II 的 section/X_L）；1865–1888（III §§7–8）；1914–1932、2012–2028（IV 的 SECTION 和实际原平面终点）。未重读整个 244KB。
- 原非作者 `counterexample-evidence/C093_reviews__ANALYSIS__candidate_001__REVIEW.md`：91–110，尤其 §7 的 Embedded K 与 local section；`C093_reviews__PHYSICS__candidate_001__REVIEW.md`：78–111，尤其 uniform analytic iteration 和 K 的完整 cylinder。原全文审查/修订证据使用既有 `C093_C095_POSITIVE_REUSE.md` 的准确绑定；此次没有复算其程序或冒称新 fresh。
- C135 固定镜像提交 `3de7b9a1c6c6122a311a12768fd0a25bb47a7029`，路径前缀 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_135/publication/archives/final_002/files/math/`：`STATEMENT.md` 全文；`PROOF.md` 全文，承重比对为 §§1–4、6；§5 只用其失败目录，未读 packet001 构造正文。
- 当前 `e069ec44db95bf21` 完整 fact_get 陈述；历史接续回执、C093—95 复用卡及 README 全文。

这里没有认定原历史证明有错；相反，疑点是当前恢复出的强候选是否遗漏了已审查历史的辅助 entire 子族。这个交叉接口尚无本次 native 验收。
