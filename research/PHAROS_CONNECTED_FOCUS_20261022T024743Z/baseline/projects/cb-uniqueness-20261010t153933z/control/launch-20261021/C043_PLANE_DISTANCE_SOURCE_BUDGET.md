**C043 phase031：实际平面距离下界、容量上预算及当前源接口**

2026-10-21；sub55 同一 helper home 的定向接续；ADVICE_ONLY。固定 PROBLEM/GUIDANCE、UNIQUENESS_ONLY、先定的原 $k,d$、系数一 $p=e^{ikd\cdot x}$、FF4、完整原壁、全部真实源与共振核。本文恢复已完成的历史方法及其准确消费者，不提出新证明任务，不改变分工、Goal、ROUTES 或 151 覆盖账本。

**结论是两个不同层次。** phase031(A) 的实际、未重新归一化平面距离下界不要求小容量；它适用于共同固定球内的实际同数据对，给出可复用的明确数值门槛。phase031(B) 则确实已经证明：固定球内容量充分小的参考障碍，对任意合法竞争体唯一；竞争体没有预设尺寸、嵌套、拓扑或边界连通限制。原 req1 的完整 S/P(A–C)、实际返回及逐项独立核查均支持这个较强范围，保持为高可信历史基线。

对当前任意原 CB 对，仍缺少同一物理场的相反上估计。P 的全源恢复和滤波的角／源误差控制没有支付这个上估计。准确的复用接口是“正确次序下的实际零延拓场到系数一 $p$ 的 $H^1$ 距离低于下面的门槛”，并在对任意竞争体作统一结论时控制共同包围半径及真包含时的换锚。它不只是一个没有机制的“特殊情形”，但也不是已经补上的一般 pure-p 消费者。

**原始对象、常数和完整结论。** 以下历史路径统一取固定提交
`5afeef3da02a27edf671e3b35f90083fd504ec03`，令

```text
C43 = research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/
P31 = C43/phase031/native_phase_031/
V31 = C43/phase031/verification/req1/
RUN = 20260917T140050Z_e71f20396b47
```

原 admissible 类为三维有界开集、光滑一侧完整边界、自身完整外域连通；容许符合这些条件的多个材料分量和空障碍。故定理覆盖本项目 CB，而没有利用 CB 额外连通性。对同一个非零 entire Helmholtz 入射 $q$，$U_A=q+s_A$ 是真实全外域声软总场，$s_A$ 出射；$u_A$ 是将 $U_A$ 在材料 $A$ 内延拓为零的 $H^1_{\rm loc}$ 函数。比较平面始终是固定系数一 $p$。容量的原归一化为

\[
\operatorname{cap}(K)=\inf\left\{\int_{\mathbb R^3}|\nabla\eta|^2:
\eta\in C_c^\infty(\mathbb R^3;\mathbb R),\ \eta\ge1\text{ 于 }K\text{ 的邻域}\right\}.
\]

phase031(A) 假设 $\overline A,\overline B\subset B_L(0)$，同一 $q\ne0$ 下完整复远场相等，并且 $B\not\subset A$。它构造 $U_A$ 的真实非零连通分量之并 $M\subset B_L\setminus\overline A$，满足

\[
w=\mathbf1_Mu_A\ne0,\qquad
w\in H_0^1(M)\subset H_0^1(B_L),\qquad
\nabla w=\mathbf1_M\nabla u_A,
\]
\[
\|\nabla w\|_2^2=k^2\|w\|_2^2,\qquad
|M|\ge v_k:=\frac{3\pi^2}{16k^3}.
\]

定义实际误差的加权范数

\[
E_{k,L}(u_A-p):=\|\nabla(u_A-p)\|_{L^2(B_L)}
                 +k\|u_A-p\|_{L^2(B_L)}.
\]

完整的定量结论是

\[
\boxed{\displaystyle E_{k,L}(u_A-p)\ge
 c_{k,L}:=\frac{\sqrt{3\pi^2/(16k^3)}}{2L/\pi+1/k}>0.}
\tag{A-gap}
\]

这是 $u_A$ 本身到 $p$ 的距离，包括材料内 $u_A-p=-p$ 的贡献。没有把总场、入射系数或物理壳场重新归一化。下界不依赖容量、曲率、材料分量数或节点正常性；依赖共同包围球 $L$，不能让 $L\to\infty$ 后仍保留同一个正门槛。A 中入射可以是 $q\ne p$，但比较对象仍为该固定 $p$，不能将此句解释为已产生原平面同数据对。

phase031(B) 的量词为：每个 $k>0,R>0$ 有 $\varepsilon(k,R)>0$，对每个中心 $c\in\mathbb R^3$、方向 $d\in S^2$，凡合法参考体 $D$ 满足

\[
\overline D\subset B_R(c),\qquad
\operatorname{cap}(\overline D)<\varepsilon(k,R),
\]

同一系数一平面的完整复远场在**全部 admissible 竞争体**中唯一确定 $D$。阈值是存在性的，原稿没有数值求值；不是“双方都小”或“竞争体也在给定球中”的定理。参考体无曲率、分量数、对称性或边界解析性要求。

phase031(C) 排除下列实际不同同数据对序列：每个 $n$ 的两成员使用同一 $q_n$，所有频率为固定 $k$，$\operatorname{cap}(\overline A_n)\to0$，$q_n\to p$ 于每个实紧集的 $C^1$ 中，且**两成员均在同一固定球内**。第二版本只要求 $A_n$ 在固定球内，但另外要求 $\sup_{\mathbb R^3}|q_n-p|\to0$。这里不要求不同 $n$ 的远场互相相等；要求的是每个真实对子内的同数据。没有假定这类对子序列存在，更没有由一个原对子制造这种序列。

**下界的实际机制：保留所有壁和 bounded common-exterior 分支。** 原 P 全文 180 行；承重段是 F、§§1–6，§7 保存修正，末尾重述 S。

首先只在 $G_A\cap G_B$ 的无界分支 $E_\infty$ 用 Rellich 和唯一延拓识别实际场。若 $x\in\partial E_\infty\cap G_A$，则 $x\in\partial B$，实际整壁零迹给 $U_A(x)=0$。所以 $U_A\ne0$ 的连通分量不能跨过这条相对边界；选择不在 $E_\infty$ 中的全部非零分量得到 $M$。$B\not\subset A$ 及 smooth one-sided regular openness 提供 $B\setminus\overline A$ 内的开球；$q\ne0$ 和 $G_A$ 连通保证该球上场不恒零。由此付清 $w\ne0$，没有预先识别 hidden 分支的两个场。

原稿在整个 $M$ 上使用复数径向值截断

\[
w_\delta=\mathbf1_M(1-\delta/|v|)_+v,
\]

其中 $v$ 是真实零延拓场乘固定空间 cutoff。每个截断支撑紧含于 $M$，值和梯度强收敛，给出上面的 $H_0^1$ 和梯度公式。它不要求节点壁光滑、法向导数非零或非零分量有限。只在 $M$ 内测试 Helmholtz 方程，得到能量恒等式；没有宣告零延拓的 $w$ 在全空间无源，界面上的实际有符号源仍存在。

仅为 Fourier 支撑估计，临时令 $v_0=w/\|w\|_2$。单位 Fourier 归一化下，

\[
\|(v_0)_{|\xi|>2k}\|_2^2\le\tfrac14,
\qquad \|(v_0)_{|\xi|\le2k}\|_\infty^2
\le(2\pi)^{-3}|B_{2k}|=\frac{4k^3}{3\pi^2}.
\]

积分给出 $v_k$ 的支撑体积下界。随后恢复**原来的 $w$**，设 $z=u_A-p$、$f=p^{-1}w\in H_0^1(B_L)$。原 P§4 的关键两式为

\[
\nabla f=\mathbf1_M p^{-1}(\nabla z-ikd\,z),\qquad
\|f\|_2=\|w\|_2\ge\sqrt{v_k}-E_{k,L}(z)/k.
\]

将 $f$ 零延拓到 $(-L,L)^3$，一维 Dirichlet Poincaré 给

\[
\|f\|_2\le\frac{2L}{\pi}\|\nabla f\|_2
\le\frac{2L}{\pi}E_{k,L}(z),
\]

恰好得到 (A-gap)。使用的是单位模 $p^{-1}$ 的乘法与 Poincaré，不要求 $U_A$ 无零点，也不把复商 PDE 的 $p^2$ 当正权。因此它绕过了全实际总场零集分类，但并没有消除其自身所需的相反距离预算。

**真正支付上预算的是容量恢复与完整实际 resolvent。** 在固定外球取

\[
H=H^1(B_L),\qquad V_D=\{v\in H:v=0\text{ a.e. 于 }D\}.
\]

原 P§1 由容量测试、截断和固定空间 cutoff 取得 $\eta=1$ 于 $\overline D$ 邻域且

\[
\|\eta\|_{H^1}\le C(R,L)\sqrt{\operatorname{cap}(\overline D)}.
\]

于是容量趋零时，$(1-\eta_n)f\in V_{D_n}$ 强恢复每个 $f\in H$。这个极限空间确实是自由空间 $H$，不是保留正容量内迹的某个真子空间。

固定球上的完整 outgoing DtN 为 $T_k$，实际形式

\[
a(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w-k^2v\overline w)
           -\langle T_k\gamma v,\gamma w\rangle
\]

是固定 $H$ 上 coercive $a_0$ 加紧扰动。F 给出所有角阶、所有低模、固定真实频率的出射唯一性与可逆性。§2 以强恢复、弱极限和紧扰动反证，证明小容量类上 $a|_{V_D}$ 的逆一致有界；没有把各个障碍单独的光滑性当作统一几何估计，也没有删除内部共振核。

真实零延拓场满足

\[
a(u_D,w)=\langle\partial_rp-T_kp,\gamma w\rangle\quad(w\in V_D).
\]

以 $(1-\eta)p$ 作比较，得到原 P(3)

\[
\|u_D-p\|_{H^1(B_L)}\le C(k,R,L)\sqrt{\operatorname{cap}(\overline D)}
\tag{upper}
\]

（容量须低于统一逆成立的阈值）。常数 $C$ 与该阈值依赖 $k,R,L$，在 $d$ 上一致，没有数值求值。对变入射的实际 $q_n$ 问题，原 P(4) 给出相应强收敛，而非擅改入射。上述弱式只对 $V_D$ 测试；任意测试仍看见真实障碍表面源。

F 是 phase030/P§2 的完整 carrying extraction，已包含于此次 P，带 Wronskian 替代论证；不调用旧 §5 的可选 amplitude 恒等式、旧频率配对或旧证书。外引 Chandler-Wilde–Hewett–Moiola–Besson (2021), Lemma 2.5 是 Mosco／紧扰动方法的 antecedent；本提交自己完整证明所用 $V_{D_n}\to H$ 特例。原独立审查另核过该一手论文的定义和完整引理，本助手没有据此冒称也读了该论文全文。

**任意竞争体怎样受控，以及换锚为何不能省。** 原 P§2 先在固定的障碍外 collar 将 (upper) 升为 Cauchy 数据小量，再用完整出射 Green 公式、核 $e^{ik|x-y|}/(4\pi|x-y|)$ 得到

\[
\sup_{|x|\ge M_*}|s_A(x)|\le C_{\rm tail}\sqrt{\operatorname{cap}(\overline A)}.
\]

各嵌套半径事先固定，$M_*>R$。小容量于是使真实 $|U_A|\ge1/2$ 于整个远部。若任何同数据 $B$ 伸到这个区域，取其闭包上最大半径点 $x_0$。从 $x_0$ 向外的射线全在无界共同外域；沿射线的实际场相等，加上 $B$ 的整壁零迹，会给 $U_A(x_0)=0$，矛盾。于是所有竞争者被收入同一个 $B_{M_*}$。这个步骤不是假设竞争体接近、嵌套或零集已全无。

随后取固定 $L>M_*$。若 $B\not\subset A$，用 $C=A$ 作 (A-gap) 的锚；若 $B\subsetneq A$，必须改用 $C=B$，另一成员为 $A\not\subset B$。通常的集合容量单调性仅给

\[
\operatorname{cap}(\overline C)\le\operatorname{cap}(\overline A).
\]

它使 (upper) 能对**换锚后的实际场 $u_C$** 再应用，直至上估计低于 $c_{k,L}$。原证明没有使用、也不证明 $E_{k,L}(u_B-p)\le E_{k,L}(u_A-p)$ 的响应单调性。只掌握一个参考场的某个小量，若无法对真子集竞争体重新支付上预算，就不能照搬整个 B 结论。空障碍及平移／旋转的量词已在 P§6 单独处理；平移后的系数仍为一，FF4 相等不受单位模远场因子改变。

**原修正和真实审查的范围。** 初始 `NEXT_ACTION.md` 曾声称：只有一成员在固定球，辅助 entire 入射在复紧集趋于 $p$，就能完成同样的排除。第一个未付步骤是由紧集收敛推出任意远处一致非零。P§7、`REPAIR.md` 原封保留诊断：在 $d=e_z$ 时，

\[
q_n(x,y,z)=e^{ikz}-e^{-n^2}e^{ik\sqrt{1+n^2}\,x-kn y}
\]

是 exact entire Helmholtz 解，在每个复紧集连同各固定阶导数趋于 $p$，但 $q_n(0,-n/k,0)=0$。这是**原 entire-input 推理的反检验**，不是原系数一 $p$ 的物理反例，不给任何同数据障碍对，也不反证未加限定的物理序列断言。修正发生在实际 req1 提交前；最终 C 保留前述两种精确量词。没有一次数学 verifier rejection 被伪装成这一修正。

本次已完整读原 `resp1.json` 两个返回表示、`V31/results/RUN/RESULT.md`、`verification.json`，以及该包导出的 `memory/RUN/statement_checks.jsonl` **全部 25 条**、`reference_checks.jsonl` 和 `failed_checks.jsonl`。这些是固定历史包的公开验证导出，不是现役工人私有记忆。实际 verdict 为 `correct`，`critical_errors=[]`，`gaps=[]`。完整独立报告有 22 个按证明顺序的审查节；25 条记录中另有 3 条明确标记 `restriction_audit` 的分量截断／能量／下界交叉检查。报告记载曾请求两位 helper；本次没有把未导出的全部 helper 会话另计为读取。

原 review 具体覆盖：F 的全模式基础；实际 $V_D$ 的恢复和统一逆；临界零点及任意多分量的 $H_0^1$ 限制；$v_k,c_{k,L}$ 两个常数；任意竞争体的最远点约束；换锚、空障碍、中心／方向一致性；C 的两个量词和诊断。它还核对一手 Mosco 引理的 complex anti-dual、coercivity、紧性、固定载荷与两项 Mosco 条件。不是只核了作者 RESULT。

req1 只有 `statement`、`proof` 两字段。本次对整个请求字符串与已读 final S/P 作纯文本比较，二者均相等；没有重跑任何数学验证或证书。原 `BIND.json` 还记录请求陈述与返回陈述一致、两种 response 表示一致。历史绑定如下，哈希为原绑定所载，不冒称本次重新计算：

```text
S.md        2866 bytes  e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893
P.md       28089 bytes  cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5
req1.json  31191 bytes  d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491
resp1.json  8707 bytes  2c10700eb6f15ac28016554226a7c7477caeb8d340fae13dff8df557b1964712
```

`ACCEPT.md` 只接受完整 A–C。`AUDIT.md` 是作者 preflight，不是独立 verdict；`ATTACK.md` 在请求之外，不继承 correct。`FAIL.md` 对正容量／collar 的作者后续诊断也不获 req1 的审查信用；本次没有打开或重建该几何。执行绑定另披露原外层 UTC/local-time 文件过滤错误，只导致晚发现候选，没有改证明或重送请求。原 `DEPS.json` 明确 final nonauthor original-goal audit 未运行，不能把局部 PROVED 改写成原题完成。

**phase032 只作必要区分。** 本次只读 `phase032/native_phase_032/S.md` 与 `RESULT.md`，没有打开其 P、req/resp、逐项原审或 ATTACK。其 statement 的极限假设是 $\overline A_{n+1}\Subset A_n$，$K=\bigcap_n\overline A_n$ 零体积、**正容量**、补集连通。极限空间 $V_K^L$ 是在 $K$ 邻域消失的光滑函数之 $H^1$ 闭包，并非自由 $H^1(B_L)$。S(A) 记载实际单位平面场的强 $H^1$ 极限及非零内源、非零远场；S(B–C) 额外假定每个内体已有真实严格嵌套同数据外竞争体，才得到非零未归一化壳场、二值 mask、两个不同且非零的实际 $H^{-1}$ 源，以及离开 $K$ 的固定测试检测外源。全部 signed entire-test moments 同时保留两个源。

因此 phase032 不是把“体积趋零”替换成 phase031 的“容量趋零”，也不交付 (upper) 的自由平面极限。phase031 逻辑上不依赖它；这里没有扩读它的证明或把其作者后续推导列入已审范围。两篇之间的实际区别是上预算的极限空间／残存源，而不是重新归一化导致的质量幻象。

**与当前 N、P、filter 及两张已读接口卡的比较。** 此处使用 ROUTES 2026-10-21 15:24 UTC 版本所记录的当前已回读范围；不重新审 P/filter 的完整证明。

| 已有输入 | phase031 能消费或澄清的内容 | 同一原任意 CB 对仍缺的箭头 |
|---|---|---|
| 严格 N 的完整源判据 $S_+r_e=p$ 于 $D_+$，同一 $e\in E$ 的两壁源 | 对原匹配对，令 $A=D_-,B=D_+$，(A-gap) 直接约束实际 $u_-$；壳上的限制场就是该原场，保留全 $E$ | 源匹配本身只提供下界适用前件，不给 $E_{k,L}(u_--p)<c_{k,L}$。把匹配改写为 source-image membership 不能产生第二个估计 |
| N 的 ddd197 源／节点能量前沿 | phase031 不要求删除节点或重新归一化，提供静态实际总场的范数门槛 | 该门槛不使原外迹 $t_a$ 消失，不支付非辐射后的正内返回 $\delta_a^2$，也不把其正能量极限变成相反上界 |
| 已接受 P，fa824ad0821e182d | 原 ROUTES 明确：从近侧 $\kappa<k_0$ 的 $m$ 个真实通道，经可逆矩阵恢复全 $E$ 指定基的壳场及两壁源，误差 $O(\sqrt{k_0-\kappa})$ | 误差小是“恢复到给定壳场”的误差，不是 $u_C-p$ 小。P 不给角矩阵有界、完整近 1 谱弧秩、固定负 Sobolev 极限或 pure-p 排除；也未提供固定 $k$ 的实际同数据对序列来直接套 C |
| 已接受 filter，daf802c55518691c | 原 ROUTES 的完整角分布过滤给 $L^2\le C L_\epsilon$、source $\le C\sqrt\epsilon L_\epsilon$、$H^{-s}$ 误差 $\le C_sL_\epsilon^{1-s}$，$s>1$；全部模态保留 | 这些量不是 (upper) 中同一系数一物理总场的 $H^1(B_L)$ 距离。结论不保证每个过滤近似都有完整同数据第二壁，也不保证参考容量趋零；因此不是 C 的实际对子序列。小源／角误差尚无合法转移到所需上预算 |
| Q／单向量预算的当前停止点 | 识别出必须比较同一实际对象和保留换锚的意义 | $BG^{-1}S_\tau(\mathrm{Eps}-\tau I)$ 的尺度项／真实源泄漏率仍未付；(A-gap) 没有估计该项，也不补未知最小相位控制 |
| C020/C029 卡与实际总场零集卡 | C043 的有限距离门槛不需要 C029 的全外域无零点或 rank-two 假设；一般相对边界／完整截断机制可直接处理其范围内的非嵌套、hidden 情形 | C029 已支付的非球近 $B_{4/k}$ 参考类仍按原范围有效；其场界／第二谱界没有在这些卡中转化为任意 CB 的 (upper)。HNS rank-zero 与倍增输入亦未提供这个距离预算 |

阅读所得的独立数学输入是已经证明的 **capacity-independent lower barrier**，以及容量条件下确已支付的相反 upper estimate。它比纯源等式多给一个可量化必要代价，适合作为未来实际估计的消费者；但这个下界与当前匹配假设相容，不单独构成矛盾。将容量上估计扩展到一个真正更宽的参考类，或取得另一项能控制正确锚场的独立预算，仍是实质缺口。若统一处理任意竞争体，还须保留尾部半径及真包含换锚这两处消费，不能只对一个便利壳或一个归一化源向量估计。

CB 连通性在 phase031 的一般 admissible 证明中没有承担新的小量来源。当前已读材料没有从该连通性推出所需 cap／resolvent／场距离控制。完整 R019 的有限分离材料基线仍只按已读卡保留，不能删除共同远材料后声称源预算普适成立；本次未重开 R019、C066、一般 N/X 新架构或任何物理构造。

**精确来源与本次阅读 ledger。** “全文”均指实际显示的正文；最初合并输出曾截断，P 随后按 1–125、126–180 两段补齐，C020/C029 卡按 1–112、113–220 补齐，不用被截断的输出扩大信用。

| 对象 | 本次确实读取／比较 | 未随之计入的范围 |
|---|---|---|
| 固定约束 | 项目 PROBLEM、OPERATOR、当前 GUIDANCE；两个 launch/history START_HERE | OPERATOR 与历史运行控制只读，不执行旧指令；不新增 Goal |
| C043 定位 | `C43/RESULT.md`、`phase031/SCOPE.md` 全文 | 不等于全部 C043 模块已读 |
| phase031 最终数学 | `P31/S.md` 全文 A–C；`P31/P.md` 全部 180 行，含 F、§§1–7 和重复 S；`P31/RESULT.md` 全文 | 单独 C.md 未另开；phase030、phase008、phase009 其他原稿及证书未读／未执行 |
| 实际 req1 / response | 完整 req1 的两字段与最终 S/P 全文比较为 true；`resp1.json` 的两个实际返回表示全文；`V31/results/RUN/verification.json` 全文 | 不重复提交，不将检查哈希当数学证明 |
| 原独立审查 | `V31/results/RUN/RESULT.md` 全文；导出 `memory/RUN/statement_checks.jsonl` 1–25 全部；`reference_checks.jsonl`、`failed_checks.jsonl` 全文 | 未导出的完整 helper 会话／primary HTML 未读；原审者的论文阅读不转授给本助手 |
| 原接受、修正和来源绑定 | `P31/ACCEPT.md`、`AUDIT.md`、`REPAIR.md`、`FAIL.md`、`NEXT_ACTION.md`、`DEPS.json`、`BIND.json` 全文；`phase031/execution/CANDIDATE_001_BINDING.json`、`TERMINAL_SERVICE_BINDING.json` 全文 | `ATTACK.md` 未开，不恢复其中几何；外层 observation correction 读取的是 candidate binding 内完整条目，未额外打开同名独立 JSON |
| phase032 区分 | 仅 `native_phase_032/S.md` 与 `RESULT.md` 全文 | P、req/resp、原逐项 review、ATTACK 均未新读，不能增加这些模块的覆盖信用 |
| 当前比较 | `C020_C029_POSITIVE_SCOPE_INTERFACE.md` 1–220 全文；`literature/notes/N_actual_total_field_zero_input_20261021.md` 1–94 全文；ROUTES 1–65、226–297，及 C043 parked 行等定向命中 | 不据接口卡计其背后全部 C020/C029、R019、论文或 fact proof 为本次新读 |

大部分原件通过本项目 `materials/rethlas-history-20261021/repository.git` 的固定 `git show` 读取。`ACCEPT.md` 的本地按需取 blob 一度等待，改用已连接 GitHub 只读工具读取同一树内 blob `826b7870eaa36c8db1738fefabf3ed5f75711373`；RESULT／NEXT_ACTION 亦用同一固定提交只读回取，随后本地返回全文一致。没有向外写入。原 req1 的字符串比较属于来源绑定，不是数学计算或证书重放。

本次尝试 `fact_get` fa824／daf802 均只返回工具错误，未取得正文，因此上表明确只使用 ROUTES 中 main 已回读的陈述记录，不把失败调用列为阅读／新验证。没有读取现役 worker-local memory、提交事实、修改全局记忆、启动 actor、构造几何或运行数学计算。下一次若 main 真正调用本历史模块作新承重前提，具体 gate 与分配由 main 决定。
