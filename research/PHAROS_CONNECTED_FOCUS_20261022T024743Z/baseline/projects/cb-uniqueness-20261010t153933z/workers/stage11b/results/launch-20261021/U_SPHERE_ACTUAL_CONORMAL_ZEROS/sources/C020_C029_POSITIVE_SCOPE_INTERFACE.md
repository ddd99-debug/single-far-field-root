**C020 / C029：正面机制、物理列接口与实际阅读范围**

2026-10-21；sub56；ADVICE_ONLY；有界历史源学习。固定数学版本为 `5afeef3da02a27edf671e3b35f90083fd504ec03`，来源为本项目 `materials/rethlas-history-20261021/repository.git`。本卡接续同一角色在 `subagents/sub56/logs/20261021T225009.log` 中已完成的读取；该次终止原因是两次 `Selected model is at capacity`，不是数学失败。下面保留已经读到的 S/P/response 绑定，只补必要范围，不把恢复会话当作重新开始。

结论先列：C020 的完整源判据和几个指定几何排除已经解决了其原来的受限问题；它没有证明全部径向图障碍或一般 CB 的唯一性。C029 的最终成果则**强于“球上条件符号判据”**：一类实际非球、允许非解析光滑壁的参考障碍，对所有原合法竞争体有 singleton fiber。其独立正面输入是实际参考场的全外域无零点界、完整壁附近的加权稳定界和严格第二本征值界。它们未被证明对任意预先固定的原 CB 对成立。Ikehata 的正 supersolution 是另一明确、独立但有谱限制的输入，不是材料连通性或共振本征函数自动提供的符号。

没有从这些原件得到新的无条件 pure-p 消费者；也没有把历史高可信定理因未在本项目登记而降级。本卡不新立普适断言、不提交 gate、不恢复旧运行任务，不建议 standing allocation 于 scalar capacity。151 覆盖表由 main 在收到本卡后按模块更新，本助手未改表。

**1．固定原对与“物理列限制”的准确含义**

按 `N_HISTORY_AUDIT.md` 的原 N 接口，先固定任意 $k>0,d\in S^2$、$p=e^{ikd\cdot x}$，再取同一个严格嵌套原 CB 对 $\overline D_-\Subset D_+$。记

\[
\Omega=D_+\setminus\overline D_-,\qquad
E=\ker(-\Delta^D_\Omega-k^2)\subset H^1_0(\Omega;\mathbb C),
\qquad(q_e,r_e)=(\partial_{\nu_-}e,\partial_{\nu_+}e).
\]

这里保留全复 $E$、同一 $e$ 的两整壁 conormal；$\nu_\pm$ 是材料外法向。使用 FF4 核 $\Phi_k=e^{ik|x-y|}/(4\pi|x-y|)$ 时，该既有接口是

\[
F_-=F_+
\iff \exists e\in E:\ S_+r_e=p\text{ 于整个 }D_+
\iff r_+[p]\in\{r_e:e\in E\},
\quad r_+[p]=\partial_{\nu_+}p-\Lambda_+^{out}(p|_{\Gamma_+}).
\]

因此，要求外墙源给出原 $p$、要求全部平面波矩系数逐一相等，或者把同一个条件写成物理列落在实际源像中，都是**同数据条件的等价描述**，不能自己充当排除估计。C020 的整个入射可延拓条件比固定 $p$ 匹配弱；其 $\dim_\mathbb R A\ge2$ 又只是必要条件，不能反向推出平面匹配。真正新增的排除力来自另外证明的几何、源奇性、矩不相容或谱界。

在一般 X 中不能先换成一个方便的嵌套壳。下述 C029 参考体准则直接处理原竞争体；它先只在无界共同外域使用 Rellich，随后才由无零点前提推出包含关系。C020 的嵌套模块没有提供一般 X 的这一步，也不准删除 hidden 分支。

**2．C020：本次完整恢复的模块是 S2/P2 与 S3/P3**

源根缩写 `C20/` 指
`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_020/`；以下均在固定版本，不是只据路径索引推断正文。

原 `RESULT.md` 与 `native_phase_005/RESULT.md` 把成果分成三件。S/P 是给定完整相容第一场 $W$ 的实际六控制谱族、整个源矩判据及指定场测试；**req1 明确不证明 $W$ 的存在**，canonical 应用另有 F/core 承重证明。本次读过 S 全文，但没有通读其六控制 P 或 F/core，故不把该构造计为本次完整证明覆盖。以下源判据和排除由独立的 S2/P2、S3/P3 承载，正好不需要借旧 verdict 替代这一未读构造。

S2 原声明取光滑嵌套 **radial balls**，即所写径向图球状域；这不是总场径向对称，也不是所有 CB 都能这样参数化。用完整实 Dirichlet 核的基 $\psi_j$，外墙壳法向密度 $\sigma_j$，定义实际局部入射

\[
q_j=S_b\sigma_j,
\qquad A=\{a\in\mathbb R^m:\ \sum_j a_j\operatorname{Re}q_j
       \text{ 可延拓为 entire Helmholtz 场}\}.
\]

S2/P2 的精确结论及付款点如下。

- **全源空间分类。** 可 entire 延拓的复系数恰为 $A+iA$。其证明首先用全壳 Green 公式识别实际 incidence/outgoing split；再用实密度的 $\operatorname{Im}q_j$ 来自核 $\sin(k|x-y|)/(4\pi|x-y|)$、可 entire 延拓，拆开系数的实虚部。不是先任意指定两组密度，也不是丢掉复组合交叉项。壳内写作 $e=S_a\sigma_a+S_b\sigma_b$；换回本项目材料法向即 $e=S_+r_e-S_-q_e$。
- **全半径矩判据。** 在实正交球谐基中，
  \[
  M_{\ell,mj}=-k\int_{\Gamma_b}y_\ell(k|y|)Y_{\ell m}(\widehat y)\sigma_j(y)\,dS_y,
  \qquad
  a\in A\iff \forall R>0:\ \sup_N\sum_{\ell\le N}
  \left({(kR)^\ell\over(2\ell+1)!!}\right)^2\|M_\ell a\|_2^2<\infty.
  \]
  正项保留同一个 $a$ 的所有列间抵消；正性使部分和单调，不使其有界。这是精确的 entire 判据，不是新的普适尾估计。
- **原平面的两实方向。** 同数据原平面要求 $\dim_\mathbb R A\ge2$。否则共同场恒复相，解析延拓到完整连通物理外域后，与单位 traveling plane 在无穷远的两个相位矛盾。连通的是传播恒相关系所需的域；没有从材料连通推出低维谱、nodal sign 或 $\dim A<2$。
- **指定平坦非解析墙补丁的全核排除。** 在实解析局部坐标中，若真实外墙恰是 $z=0$（$s\le0$）与 $z=\eta e^{-1/s^2}$（$s>0,\eta\ne0$），则 $A=0$。承重处是 P2 Lemma 5 的最小法向消失阶分解 $V=z^mB$：平坦指数迫使解析系数 $B(s,u,0)$ 全阶消失，矛盾。它处理任意有限法向消失阶，不假设非零法向导数；外墙补丁在内体的真实外域内部，Helmholtz 场在此解析。这是该**确切补丁**的几何输入，不是“任何非解析墙都可以”或“完整边界连通便有此补丁”。其指定 spectral-family 应用仍以该族存在为条件。
- **局部平面端点排除。** 若所述近前两个 $j_1$ 零球面的连续族保持实核维数恰为三，且实际 $q_j(t)$ 的各固定谐波系数趋于 $j_1(r)\theta_j$，则小参数处不可能有原 $e^{ix_z}$。付款是 degree-one 矩阵 $B(0)=\sqrt{4\pi/3}I$ 可逆而 monopole 行趋零；匹配平面的一阶系数唯一决定有界 $c(t)\to3i e_z$，其 monopole 趋零，不能等于平面的 $\sqrt{4\pi}$。这是完整三维实际源像上的低模不相容；不是一般全 $E$ 可先截成三个模。

S/P 中另写出的原平面条件为全部

\[
Q_{\ell m}=4\pi i^\ell\overline{Y_{\ell m}(e_z)}
\]

（该式使用其 $k=1$ 归一化），不是任意 entire incidence 的增长条件。S2/P2 已完整证明可 entire 入射与实际物理共同场的识别；把这些全部行的相等条件再命名为 physical-column restriction 不增加独立约束。

S3/P3 是另一个**已经完成的特定墙对排除**：其实际 analytic radial walls 的全实核精确为二维，两个基场均携带同一个真实外部横向偶极奇点。正面谱输入是全空间 Schur 补、对称分解与第三支严格正分裂

\[
D={b^3\kappa_b^2\over L^2-b^2}-{a^3\kappa_a^2\over L^2-a^2}>0,
\qquad L=9\pi/2,\quad\kappa_R^2=(1+R^2)^{-1}.
\]

其正号由 $R^3/[(1+R^2)(L^2-R^2)]$ 的严格单调性给出；全补空间可逆排除了漏掉的高模。随后任意非零复组合在外部点的首奇项为 $\varepsilon(AX+BY)/(4\pi\rho^3)$，不能抵消。因此该指定对没有任何非零 entire 入射的共同物理场。外部奇点正是不能充当原物理解的条件，不是一个新的物理反例。其平坦重参数化只有 stationary dipole jet，没有 canonical 非零 plane-insertion tangent，不能据此判定另一个 analytic six-control family。

对同一任意原 CB 对，可借鉴的是“查整个实际源像，而非一个选定 eigenfield”的纪律；上述精确墙补丁、三维极限矩阵、二维全核及外部奇点均未由该原对提供。**没有遗漏的免费正输入。** 所有这些范围内的定理已经解决，不应再派工重证。

**3．C029：条件角流符号与最终已证明参考体结论必须分开**

源根 `C29/` 指
`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/`。

早期 S/P 令 $V_a(r,\mu)$ 为球的完整单位平面总场，$J_a=\operatorname{Im}(\overline{V_a}\partial_\mu V_a)$。P 的条件桥说明：若额外有

\[
J_a(r,\mu)>0\quad(r>0,\ r\ne a,\ -1<\mu<1),
\]

则任意同数据合法竞争体等于该球。两个承重点是**该特定球场**向整个实穿孔空间的实际解析延拓，以及上式在全部这些点的正号。P 先在 $G_D\setminus\{c\}$ 传播场相等，不能将一般 pair 的 bounded common cavities 自动等同；正号再排除球面外的零点，非轴点在完整光滑边界稠密，最终恢复整个球面。原 S、resp1 都明确：这个全局角流正号**未证明**。它不是材料连通、散射算子正性或 nodal-domain 语言的推论。

最终 S4/P4（完整携入 P5）的准则改用真实参考场：若非空参考体 $D_0$ 的单位平面总场在**整个** $G_0$ 无零点，则每个原合法同数据竞争体 $D_1\subset D_0$；若再有按完整重数计数的

\[
\lambda_2$D_0$>k^2,
\]

则 $D_1=D_0$。竞争体不预设尺寸、拓扑、包含关系、凸性、对称性、谱、材料或边界连通性；当然涵盖全部题定 CB 竞争体。该准则没有要求参考场跨进参考材料内部作解析延拓。

其承重机制是两步，均已在 P5 完整给出。

1. 令 $H$ 为 $G_0\cap G_1$ 的无界分支，只在 $H$ 由远场相等识别场。若 $H$ 在连通的 $G_0$ 中有相对边界，该点必在 $\partial D_1$，全 Dirichlet 迹迫使 $U_0=0$。无零点排除此事，故 $H=G_0$，得到真实包含。这一步处理最初非嵌套及 hidden 情形，不删除任何共同外域分支来假设结论。
2. 真包含时，$U_1$ 在完整差域 $D_0\setminus\overline D_1$ 的两实分量给出两个独立 $H^1_0$ 方向；恒相关系会在完整 $G_1$ 传播并与原 traveling plane 矛盾。接触导致差域不光滑时，原证明用值截断和零延拓支付 form-domain 步骤，不以表面源消失作假设。两方向的 Rayleigh quotient 恒为 $k^2$，min–max 得 $\lambda_2$D_0$\le k^2$，与独立严格谱界矛盾。没有假定实际共振场是 ground state 或有 nodal sign。

S5/P5 已支付这些前提的一个真正正面类：在 $k=1,d=e_z$ 坐标，存在 $\epsilon>0$，对每个实 $C^\infty$ 全局微分同胚 $\Phi=I$ 于 $|x|\ge6$、$\|\Phi-I\|_{C^3}<\epsilon$，参考体 $D_\Phi=\Phi(B_4)$ 的**同一个系数一平面**总场满足

\[
|U_\Phi(\Phi(r\omega))|>{1\over20000}(r-4)\quad(4<r\le6),
\qquad |U_\Phi(x)|>{1\over10000}\quad$|x|\ge6$,
\qquad \lambda_2(D_\Phi)>1.
\]

所以每个此类参考体在**所有原合法竞争体**中有 singleton fiber。它包括无限维的 $C^3$-小光滑 normal graphs，允许非球、非解析壁。对原先固定的任意 $k,d$ 及任意中心 $c$，旋转、缩放、平移回 $B_{4/k}(c)$ 附近，物理入射系数仍为一。

支付前提的具体正输入不是未证角流符号：

- 球参考的完整 boundary quotient $e^{-ir}V_4/(r-4)$，全 $[4,24]\times[-1,1]$ 的有向区间覆盖及全部高模余项；另在无穷远使用完整散射级数界。P5 载有实际整数程序及输出：20531 个 accepted leaves，41061 个测试矩形，深度 21；尾界小于 $10^{-15}$，商模大于 $10^{-4}$，$r\ge24$ 时 $|U|>3/40$。本次只读，没有执行。原 resp5 记载了其独立重放。
- 实际 $\lambda_2(B_4)>1$ 的解析证明，保留球均值及全部非零角阶。此处 $\lambda_1(B_4)=\pi^2/16<1$；不能偷用第一本征值论证。
- 在固定外球施加**精确透明边界数据** $\partial_rp-Tp$，解真实非球散射问题；完整 outgoing extension 恢复整个外域，不仅一个 bounded shell。拉回 $H^3/C^1$ 估计与两场同壁零迹产生 $C\eta(r-4)$ 加权差，保持全壁附近的非零商；全模外域估计处理无穷远；min–max 拉回保持严格第二谱隙。仅在离壁紧集的连续性不足以替代这些输入。

这些是独立于“同数据”的可验证充分前提，在已证明参考类中确实支付了排除。它们不等价于物理列重述。但对任意固定原 CB 对，未得到该参考类成员关系、全外域无零点或严格第二谱界。只解每个形状各自的固定平面散射问题，不会保持两体相同远场；连接到球的形状路径即使存在，也不能传播一对同数据关系。SC 同样不支付任何上述定量前提。

**4．Ikehata 的真正正输入；capacity 的准确边界**

本地原文 `literature/papers/1912.05139v1.txt`（全部 7 页，347 行）与已有 page3 图片已读。Theorem 1.2 在维数 2 或 3、有界 C² 声软障碍、自身外域连通的背景下要求：比较类的障碍**闭包**均包含于同一个连通开集 $O$，存在实 $v\in C^2(O)$，$v>0$，且 $(\Delta+k_0^2)v\le0$，其中 $k_0>0$；则对固定 $0<k\le k_0$、固定 $d$ 的单位平面，完整远场在该类中唯一。$O$ 可无界；不能删掉闭包包含。截图核对了提取文本易丢失的横线。

Lemma 2.1 / Remark 2.1 的 carrying mechanism 为

\[
\nabla\!\cdot\!\left(v^2\nabla(u/v)\right)
+(\Delta v+k^2v)v(u/v)=0.
\]

正 $v$ 在待排除差域的紧闭包上有严格正下界，零阶项非正。最大值原理，或完整 $H^1_0$ 加权能量，排除非零双零边界场。对复场保留两实分量或 Hermitian 能量。原文 Proposition 1.1 和 Appendix 证明：有界 $O$ 上这类正 supersolution 存在当且仅当 $k_0^2\le\lambda_1(O)$。无界圆柱／板层例子以有界截面的第一谱界支付条件，不是任意尺寸／任意形状。

不能将壳第一本征函数、$|U|$ 或选择一个 nodal domain 后的符号直接充当这个 $v$：前者在壳壁退化；$|U|$ 的光滑性、相位项、内零集及整壁正下界不满足这里的输入；限定 nodal component 又丢失全核和完整物理域。材料连通、边界连通、SC 均没有给出跨完整差域闭包的这个正 supersolution。

本次所读 C029 S/P/S4/S5 与 Ikehata 全文**没有给一般 CB 的独立 capacity 上界／消失定理**。C029 的 irregular mismatch 用 $H^1_0$ 截断处理；Ikehata 的符号来自真实 supersolution。二者都不能只靠“零集容量小”替掉所需正下界或非正零阶项。路线板将 C043 等归在同一 parked 家族，不表示 C043 的 theorem/proof/review 已由本次读过；本次不扩读该独立模块，也不将 capacity 的未知范围算到 C029 的已证栏。

Ikehata §1.1 回顾的 Gintides 第二本征值机制与 C029 的二维实 mismatch 空间相符，但本次没有另读 Gintides 原论文。Ikehata 使用三维 $e^{ikr}A/r$ 归一化；本项目 FF4 为 $F=4\pi A$，远场相等不受影响。C020 层势本身已用 $1/(4\pi)$ 核；C029 的实际总场界与谱界不因远场记号改变。

**5．历史原审查、修正与不可互换的标签**

C020 `native_phase_005/resp2.json` 对 S2/P2 的 Lemmas 1–7 返回 `correct`，零 critical errors、零 gaps：明确核对 Green 符号、$A+iA$、全半径矩判据、两实方向、任意法向消失阶的 flat-germ 与低模端点不相容；spectral-family 存在仍为应用边界。`resp3.json` 同样对 S3/P3 全部七个 Lemmas 返回 `correct`，包含全谱三维初始核、精确正分裂、实际二维核、所有非零复组合的外部奇点及 stationary-flat-jet 限制。两份实际 response 与执行绑定均已读，不能仅称“作者声称通过”。

C020 `ACCEPT.md`、`DEPS.json` 明确 req1 为完整 $W$ 条件式；`FAIL.md` 留有当时 req3 live 的旧状态，后出的真实 resp3/绑定已经解决该时间差。`comparison_phase006_checkpoint/RESEARCH_MAP.md` 更正旧 map 中未重开 ROUND005/C010 的范围说法：P3 已重访 analytic two-wall 问题；宽泛“entire jets 不保证全局入射”早有 M62，P3 的增量在全 eigenspace 排除和非零 outgoing，而 stationary jet 较弱。本次读了该比较原文，不声称因此读过 C010/M62 或 ROUND005 原证明。

C029 `resp5.json` 实际审查覆盖完整 S5/P5，包括携入的 P4、全谱／全尾、一般包含准则、两实方向、精确透明边界解、仅需 C3 控制的 $H^3/C^1$ 与 H2 迹估计、加权近壁界、无穷远及缩放；返回 `correct`、零 errors/gaps。它明确记载独立重放所有数学证书输出。`execution/phase015/RESPONSE_005_BINDING.json` 与 `native_phase_015/BIND.json` 保存 exact statement/proof match 及两种 response 表示相等；这是前次日志最后已经完整出现的绑定，本卡保留。

C029 `FAIL.md` 与 P5 末尾保留的方法修正不能删去：

- 球场的 $|s|\le1$ 猜想被真实全尾证书否定，但不是总场零点反例。
- 角流逐模对都非负的说法失败；其 ($0,1$) 对有负号，不证明完整角流为负。
- 全局 inverse Hermite–Biehler 修复失败的测试点在物理 $\mu\in[-1,1]$ 之外；最终商覆盖不用该前提。
- a3 的第一谱界不能用于 a4，改由两实分量及第二谱界支付；这是实质方法变更。
- req2/req2b 是未提交的编码修复草稿，不能作实际 verifier rejection；实际提交为 req1、req3、req4、req5。
- P5 证书中残留的注释 `3 M/r` 来自 a3；正文、实际 a4 算术及输出为 $4M/r$，P5 本身显式说明了该注释。

上述 original fresh scopes 是高可信历史基线，不是本卡的重新验证，也不是原问题全类终审。本次未发现应扩张成“整个旧成果不成立”的新疑点。未找到并通读一个额外、独立于这些 response 的最终非作者全题审查；原文也不声称它已有。本项目 native gate 只在未来确有新承重调用时由 main 决定，本卡不发起。

**6．当前 N / X / SC 的实际用途与历史反压力**

| 接口 | 已解决并可复用的内容 | 对同一任意原 CB 对的确切缺口 |
|---|---|---|
| N 全源与 physical column | C020 S2/P2 正确识别全核实际 incidence、整个复系数空间及 all-row 条件；指定 flat-patch、端点及 pole-pair 排除 | 全源条件本身等价或必要，不给 $S_+r_e\ne p$ 的新独立界。当前 ddd197 的实际外迹／相反内返回界仍未支付；不续做已结束的 one-vector budget 调查 |
| N/X 参考体排除 | C029 无零点先导出真实包含，再用第二谱界；S5 已给非球参考体对任意竞争体，而非只对邻近竞争体 | 任意参考体的全外域无零点和严格第二谱界未证；没有同数据形变到该类。这里不能重新把“全类竞争体”弱写成球壳定理 |
| 一般 X 全源／hidden | C029 的无界共同分支相对边界论证，示范如何由独立场界合法控制 hidden；C020 的全空间谱补避免虚假三模模型 | 没有一般 X 的新谱源像分离、周期核上界或收敛消费者。不能将原对替换为中央壳或假定所有 hidden 自动相同 |
| scalar sign / capacity | Ikehata 的正 supersolution 加权恒等式；C029 精确正下界与 form-domain 处理 | 正 $v$、全域符号、谱尺度或相应容量控制均是额外输入；连通性不支付它们。没有新的现成 capacity 消费者 |
| SC | 上述真正在其前提下涵盖 SC 竞争体；C029 参考体本身也属特殊 SC 几何 | SC 的拓扑包含不推出参考邻域、starshapedness、nodal sign 或谱排序；没有一般 SC 推论被单独关闭 |

`C093_C095_POSITIVE_REUSE.md` 已按包含 main 补记的完整当前版本读取。其已审修订基线提供同一单位 $p$、完整 FF4、所有真实材料源都保留的有限分离材料同数据对；材料和完整边界不连通。它完成了真实局部照射、增广双壁逆和最后联合自洽闭合，故“一概不存在实际物理源／整个 incident 不可能支持双墙”的泛化不成立。C020 在 specified flat wall / pole pair 的排除不与此冲突；它不覆盖所有径向图或所有局部源。

尤其不能只截中央 $A\Subset B$ 忽略共同远材料 $C$：截后 incidence 是局部 $g$，不是原 $p$；完整 $A\cup C,B\cup C$ 又不满足严格嵌套原 CB 对。C029 的参考前提在历史反例上并未证明成立，且其定理原本允许 disconnected competitor。正确结论是这些独立前提有真实适用边界，不是利用连通性词语抵消完整历史证据。N 审计末尾的强原子秩候选亦已被当前正面历史补记及后继工作限制，本卡不把旧审计建议重新当作未测试的新方向。

本次恢复到的未被路线简称充分表达的正面内容，是 C029 的**真实非球参考类＋任意竞争体**结论，以及 C020 对**整个** admissible source space 的识别和特定全核排除。它们改善当前范围认知；没有发现对任意原固定 CB 对已经满足、却一直未用的额外输入。

**7．精确阅读 ledger：来源、statement、proof、review 分开**

下表 Git 路径均按上面的 `C20/`、`C29/` 展开，并统一前缀固定 commit `5afeef3da02a27edf671e3b35f90083fd504ec03:`。S/P/response 的实际全文前次已显示于公开日志，本次从该日志恢复；不是从指数、文件存在或 request 哈希推定已读。前次 P5 的三个输出段没有正文截断：1–184、323–480、185–322 与 481–485 合起来正是全部 485 行。恢复时的大型合并显示如遇输出截断，不据此新增全文信用；核心段已分别取回。

| 对象 | statement / result 实际读取 | carrying proof 实际读取 | original review / correction 实际读取 |
|---|---|---|---|
| C020 全局定位 | `C20/RESULT.md`、`native_phase_005/RESULT.md` 全文 | 不由 RESULT 扩张到所有 proof | `native_phase_005/ACCEPT.md`、`FAIL.md`、`DEPS.json` 全文 |
| C020 req1 模块 | `native_phase_005/S.md` 全文 | `P.md` 只标题／定位输出；**未通读**六控制构造、未读 canonical F/core | req1 范围来自上述 ACCEPT/DEPS/RESULT；`resp1.json` 原报告**未通读** |
| C020 req2 模块 | `native_phase_005/S2.md` 全文 | `P2.md` **1–127 全文**，含全部 Lemmas 1–7、结尾限制 | `resp2.json` 实际 statement / verification_report 全文；`execution/phase005/RESPONSE_002_BINDING.json` 全文 |
| C020 req3 模块 | `native_phase_005/S3.md` 全文 | `P3.md` **1–152 全文**，含全谱证明、正分裂、全复组合奇点、flat-jet 限制 | `resp3.json` 实际 statement / verification_report 全文；本次补读 `execution/phase005/RESPONSE_003_BINDING.json` 全文 |
| C020 比较更正 | 本次 `comparison_phase006_checkpoint/RESEARCH_MAP.md` 全文 | 其中所述 M62/ROUND005/F/core 原证明**不随此获阅读信用** | 原作者更正／比较的全文；不是额外独立 fresh review |
| C029 原 conditional current | `native_phase_015/S.md` 全文 | `P.md` 前次 **1–115**；本次补 **180–228**，包括完整符号对计算及 conditional bridge。**116–179 未覆盖**，即早期 modulus 证书程序余段／输出不记为完整 proof | 本次读取 `resp1.json` 的完整 structured `verification_report`、verdict；S 另完整读。没有把 JSON 重复包装当成额外审查 |
| C029 最终一般准则／B4／非球类 | `C29/RESULT.md`、`native_phase_015/RESULT.md`、`S4.md`、`S5.md` 全文 | `P5.md` **1–485 全文**；完整 P4 携入、嵌入整数程序及输出均只读，未执行。不声称另机械重读单独 `P4.md` | `resp5.json` 实际完整 S5 / verification_report；`execution/phase015/RESPONSE_005_BINDING.json`、`native_phase_015/BIND.json`、`ACCEPT.md`、`FAIL.md`、`RESEARCH_MAP.md`、`EDGE_OF_USE.md` 全文 |
| C029 其余早期输出 | S3/P3 的 a3 与 global HB 只据 final RESULT/FAIL/比较定位 | 独立 S3/P3、P2/P2b、原 STAB 文件、扫描／root 代码未通读；P5 所包含 continuation 证明已读 | resp3/resp4 的状态可由 BIND/ACCEPT 定位，**不宣称另读其原完整 report** |
| Ikehata | 本地 `literature/papers/1912.05139v1.txt` **1–347 全文**；`1912.05139v1-page3.png` 核对闭包包含；`literature/notes/1912.05139.md` 全文 | §2 完整证明、Remark 2.1、Appendix Proposition 1.1；均包含在上述全文 | 无该论文 referee report / erratum 的独立阅读信用；不由 C029 的文献阅读记录推定本助手读过 Potthast/Gintides 原论文 |
| 当前反压力／缺口 | `C093_C095_POSITIVE_REUSE.md`、`N_HISTORY_AUDIT.md` 当前卡全文，前次公开日志亦保留；本次再次核对关键接口与补记 | 不把这两张卡背后所有 C/fact 的原 proof 算成本次新读 | 本卡不新作 fact_get / fact_submit，不替代历史卡内原审查记录 |

前次公开日志的可复核位置：C020 S2/P2 在约 1419–1595 行，S3/P3 在 1215–1234 及 2799–2950 行；C020 responses / 元数据在 1901–1956、2953–3053 行。C029 P5 在 1981–2164、2174–2331、3058–3200 行；最终 S5/P5/resp5 绑定及 BIND 在日志尾部 3324–3430 一带。以明确的原 `git show` 命令及其后实际输出为准，行位置只是导航。日志最后两条 capacity 错误发生在这些输出之后。

**绑定键（逐项引用原 binding / DEPS，未冒称本次重算哈希）**

```text
C020 req2 / S2-P2:
S  e6df285d44972c6ebe83177c0042cd3bc628f0d5fb5f717d589aa1d81c26c081
P  dc56c7efb42e5ebf4288c0e328dc4460d0459517754b5c8a40773ae89ba20930
Q  54cab768acc8dd0efcfdf7ab5d84391f5a74721dc9917e9289d21fd4dc3b0474
R  0c8a96ef70e4367f48b08955ec54326f1df95d84298c9d79767165f78154e53f
C020 req3 / S3-P3:
S  b27808eeddf0305d5b4eeff2ab8dca9df3457cba05f8398341d736fb5c80453a
P  ed9db4aef8870ef26fb846742961e12a3357882602a6e2a93278f26db66890bc
Q  be0957d6e6db7feab8aa9fc17a9daa64b7b20ff04b4591453d4095cbd163a4fb
R  034f55f5a0241a0810cb2f1b45673da217fecf502df52d6eaae17be71111ca15
C029 req5 / S5-P5:
S  d7d9993c08a1d82ff6d68816fce6d56f3eb5455a68f79cb02a9fa5d379dd217f  (2539 bytes)
P  8d618416a9691520123d7e3822a937fe11c1bc69606f1786092b3055190e9418  (47975 bytes)
Q  e9bf80904f70ca534c97132fcde6995162a723b3846bda82ca716905028bbe22  (51101 bytes)
R  d768a5f4b1911124060241e11f154364cbc581089d780966b6530df4b96352c7  (7838 bytes)
```

S/P 为原 statement/proof，Q/R 为实际 request/response。C020 req2 执行绑定时间为 2026-09-12 11:57:44.907835 UTC，req3 为 12:08:27.781949 UTC；C029 req5 为 21:29:22.670764 UTC。只使用固定正文及其实际返回，未将相邻版本或未提交草稿的标签互换。

除本卡外未修改 ROUTES、GUIDANCE、151 ledger、全局记忆、事实图或 worker-local memory。没有网络检索、数学计算、嵌入程序执行、几何创建、额外 actor、旧任务恢复、模型／账户切换或外部发布。
