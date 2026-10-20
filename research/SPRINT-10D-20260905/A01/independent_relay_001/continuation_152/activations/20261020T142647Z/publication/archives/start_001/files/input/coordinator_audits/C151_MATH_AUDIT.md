# C151 独立数学复核：限定结论可信，原问题的判别信息尚未增加

审查日期：2026-10-20。审查者：总控的独立数学审查子任务。

## 1. 判定与证据边界

在下列实际阅读范围内，我没有发现足以推翻 C151 review_001 四项限定结论的明确漏洞。我逐式复算了 Green 符号、软壁源与目标之间的核下界、全三变量 Jacobian、复法向双线性平方及其模下界、Hermitian 切向投影和局部运动估计。结果与冻结 statement 的范围一致：**完整初始周期图册、真实开集上的场匹配、初始非特征余量、已知场域内的短程源运动。**

这不是对 C150 及全部历史证明的重新完整认证，也不是本次另行取得的原生核验 verdict。C151 的 acceptance 文件记载 `correct`，我在这里做的是另一层人工数学复核。原生 verdict 的底层运行绑定与全部回执真实性，应由证据审计单独处理。作者诊断不因与冻结 proof 同处归档而继承该 verdict。

最重要的研究判断是：**C151 修复了一个真实的初始技术问题，但没有新增实际全场继续域，没有扩大完整 Xi 的已证区间，也没有增加原障碍物对的排除数量。** 继续细化同一个初始局部逆不能自动变成有限距离继续。这个结论支持改变下一轮的研究问题和停止条件，不支持断言 T_QN 或一般 CB 为假。

## 2. 实际读过的文件和未重审的部分

### 全文阅读

- C151 `PROOF.md`，冻结提交 `67ecee0961dec722f21bd683249a5c8ff57c0d03`，SHA-256 `84ca5e63d6c21d4a707e243d6d13fd792da520e3b7c036a789d71ab4b79de9d1`。
- C151 `STATEMENT.md`、`DEPENDENCIES.json`、`DEPENDENCY_BINDINGS.json`。
- C151 `FINAL_RESULT.md`、`ACCEPTANCE.json`。
- C151 作者研究 `proof_steps/0001` 至 `0008` 全部八件。
- C151 作者研究 `failed_paths/0001` 至 `0003`、`counterexamples/0001_fixed_order_is_not_analytic.md`、`subgoals/0001_primary_and_one_alternative.md`。

本次独立按不可变 GitHub 提交取得的 16 件原文、URL、字节数、哈希和 Git blob 绑定保存在 `math_review_sources.json`；原字节镜像在 `math_review_sources/`。这些原件与 C151 object index 的相应记录一致。

### C150 依赖原文的定向全文段落阅读

- review_004 原件 `seed.md` 的 331–459 行：固定障碍物出射可解性、完整外域 Green 公式、平面波补偿、sharp 双相。
- review_007 原件 `carry.md` 的 2488–2552 行：E6 左侧正余量、真实 Xi 及 `I(Xi)=-U^G`。
- 同原件 2743–2976 行：整个原实壳 W、全部软壁 F_tau(W) 的旧场邻域、显式正源余量、根与完整侧面历史。
- 同原件 3604–3867 行：完整 N 端点连接、全部 μ 与根、B/O 全区间支付、保留内盘和精确共享边界。

我没有在本次子任务内逐行重审 review_004 的所有深层 Q/Goursat/Schur/叶延拓祖先；这些依赖的全篇已装入冻结审查包，但“装入”与“本次独立读证”必须区分。作者 baseline reconstruction 中“作者全文读过”的陈述，也不是我本次全文读过的声明。因此本报告是 C151 新推理相对于上述明确依赖的审查，不是全部历史结果无条件正确的宣告。

## 3. 起点完整 Green 周期图册的复核

取真实场所用的完整形式

\[
\eta_\sigma=\Phi_\sigma\,\iota_{\nabla U_\sigma}\mathrm{vol}
-U_\sigma\,\iota_{\nabla_S\Phi_\sigma}\mathrm{vol},
\qquad (\Delta+\kappa^2)\Phi=-\delta.
\]

在真实流体壳中，向外定向的近外壁减近内壁，其周期等于 U；外域取值为 p-U、流体内侧取值为 p，所以 `[C]_int-[C]_ext=U` 的符号正确。这一等式没有调用内部谱逆，没有删掉内壁上的值项，也没有把实壳内的求值标签当成外域解析继续标签。

原软壁是完整三变量映射。对实参数 S、X，冻结 proof 的 Lipschitz 常数 L<1 给出

\[
\Re\bigl(F_\tau(S)-F_\tau(X)\bigr)^2
=|S-X|^2-\tau^2|\theta(S)-\theta(X)|^2
\ge(1-L^2)|S-X|^2.
\]

这个估计作用于完整实壳，而非仅轴线。略增厚实壳后的全部软像仍可留在旧场邻域，原因是初始紧集已有正余量，且增厚可以先取得足够小；它没有假定任何新的场继续域。

完整辅助周期

\[
C_\tau=F_\tau(\Gamma_{-\epsilon})-F_\tau(\Gamma_{\lambda+\epsilon})
\]

与内部目标之间存在正核余量。删去目标附近的小实球并在其软像上使用 Stokes，奇异项的通量为 +1。其根由实球正根沿严格非零的 Jacobian 球面同伦固定，故不是任意选择的负号。第一 Green 项在小球极限中趋零，第二项给出 U。再由全维最大完全实流形上的恒等定理取得环境开集匹配。这部分的“由真实切片推广为全维开集”是有实质理由的，没有只证明 Q 上或一条曲线上的值相等。

N 条带、移位轨道及平面余部使用旧场小球内的固定仿射实球，完整球面 Green 周期表示实际场。紧性只在**已存在、已支付的初始紧族**上使用。这足以产生初始有限图册，但不证明这些不同辅助周期全局同调，也不让它们替换原 Xi。statement 对辅助根、原携带核根、物理 q_D 根及目标多项式根作了必要区分。

## 4. 完整软壁修正与初始法向估计的复核

令 g=tau grad(theta)、a=t·g、n=grad P，其中 g、a、n 在原实参数点取实值。对完整三变量图有

\[
J=I+i t g^T,\quad \det J=1+ia,\quad
n_\tau=J^{-T}n=n-i\frac{g(n\cdot t)}{1+ia}.
\]

这正是 rank-one inverse；将轴上 `det J=1` 的形式用于完整离轴图会错，本轮已修复。场所在解析层应是 `P composed with F_tau^{-1}`，而非原 P。局部逆在有限实紧族附近存在，正实分支的两层根也只在其实际邻域内使用。

写 `A_J=J^T J`，则其 Hermitian 实部为 `I-gg^T`。有限 e 给 |g|<1，因此

\[
\Re(n_\tau\cdot n_\tau)
=(A_J^{-1}n)^*(I-gg^T)(A_J^{-1}n)>0.
\]

proof 使用的更强模估计也成立。设 N=|n|、v=n·t、c=n·g、G=|g|² 和 B=aN²-vc，则

\[
(1+ia)^2(n_\tau\cdot n_\tau)
=C+2(i-a)B,\qquad C=N^2-Gv^2+a^2N^2\ge N^2-v^2.
\]

对实 B，右边到零的距离至少 `C/sqrt(1+a²)`，故

\[
|n_\tau\cdot n_\tau|
\ge\frac{n_h^2+n_\eta^2}{2\sqrt2}.
\]

右帽使用 `n_h>=g_c>0`；左侧 d>b 的正间隙来自实际 E6，辅助层可足够贴近以保留它，所以该侧 |g|<1/2。两者为完整初始闭壁给出正角余量。这里控制的是模，不能恢复早先超出轴线适用范围的实部估计。

上述正量能够通过连续性延及足够小的已付复邻域；它并不自动在未来全部复变形源上保持一致下界。映射参数的 d、r_e 分支点或局部逆失效也不是物理场奇点。作者诊断对这两点的限制是恰当的。

## 5. 局部源运动成立，有限历史预算仍缺

对复法向 n，

\[
\Pi_n=I-\frac{\bar n n^T}{|n|^2}
\]

是切空间 `n^T V=0` 的 Hermitian 正交投影。令 w=S-Z，proof 的

\[
V=\frac{(w\cdot Z')\Pi_n\bar w}{w^T\Pi_n\bar w}
\]

满足 n·V=0 和 w·V=w·Z'。其分母正好是切向投影长度的平方。对 `tau_n=|n·n|/|n|²>0`、`|q|/|w|²<=tau_n/2`，分解 w 为法向和 Hermitian 切向部分可得 `d_n>=tau_n |w|/8`，从而 `|V|<=8|Z'|/tau_n`。冻结 proof 的常数虽不锐，但推导足够。

在小 q 区域使用截断，靠近可能的首次零处保持 `dq/dB=0`；配合完整紧初始周期、原始非零根及足够短的路径，确实有局部非零根、场域和目标开集余量。所有面的同一运动使公共侧面成对相消；这不是省略侧面。

然而每一未来阶段还须有**真正已知场域内**的 clearance rho_stage 与非零角 tau_stage，并证明例如

\[
\frac8{\tau_{\rm stage}}\int_{\rm stage}|Z'(B)|\,dB<\rho_{\rm stage},
\]

或给出足以代替这一充分条件的明确有限转接。初始正数的存在既不决定整个原区间的路径长度，也不产生有限阶段链；在尚未构造的未来源族上先说“紧性给正最小值”会循环论证。本轮没有作这种推广，所以冻结的局部结论可接受，主目标仍未推进。

## 6. 作者诊断中最有价值的两点

### 6.1 特征前沿上的反模型确实有效

作者构造

\[
F(w)=\sum_{n\ge1}e^{-\sqrt n}e^{-nw},\qquad
V(z)=e^{i\kappa z_2}F(z_3-i z_1).
\]

每阶导数级数都在 Re w>=0 一致收敛，但

\[
|F^{(m)}(0)|\ge m^{2m}e^{-m}
\]

违反任何 `M A^m m!` 的 Cauchy 估计。向量 (-i,0,1) 双线性零且与 e_2 正交，所以 V 解原正 κ 的 Helmholtz 方程。它确实反驳“特征前沿处所有有限阶单侧光滑即可推出正解析半径”。我已直接检验这一步。

但它不具有原 D/K 几何、系数一平面波加出射场、原相关实际密度、原 Q 零胚或合法同数据障碍物对。它是**方法命题反例**，不是 T_QN/CB 反例。它要求未来正面证明真正使用物理相关性，排除其导数增长机制。

### 6.2 根无零表示域的边界未必是非特征可跨前沿

0002 的条件性几何诊断有价值：源接触映射 `(Re q, Im q)` 若对源曲面有实 rank 2，IFT 使附近全部目标仍有接触，所以这样的点不是根无零集合的边界。对其另外明确假设的规则单重 rank 1 前沿，消元后的复 conormal 比例于 Z-S，因 q=0 而为 Helmholtz 特征方向。

这说明“切向有导数”与“可套非特征继续定理”不是同一件事。该结论依赖其规则单重假设，不应推广为所有接触的分类。更不能由此说实际场在那里奇异：旧轴向接触正是凭额外 Q 信息已经跨过的例子。此诊断仍是作者研究，不继承 review_001 接受。

## 7. 完整补偿与最先未证箭头

应始终写

\[
P_{\rm in}+P_{\rm complement}=-U_\sigma^G.
\]

右边是非零环境场胚，但这不证明 `P_in` 单独非零，也不决定它在某片 Q 上的值。辅助周期图册只是表示实际 U 的工具；不能将一个零周期端盖或者内部 raw evaluation 当成外部 U 的继续。相位切口和 Cauchy 跳跃只要重写原问题，就没有支付新的场域。

最先未证的是：对固定原 N 内盘及其指定平移历史，实际相关双壁 Cauchy 数据能否产生完整 `K_in^tr` 上的兼容全维外侧场继续，保留每个 μ、两相、开集接合、根、跳跃、全部边界侧面与正余量。等价的周期路线要明确构造未来整个周期族和每次转接，并支付其实际源域。一个足以覆盖固定负 b_s 深度片、且与原场开集匹配的新解析域定理，也可以解决这一步。

当前已证完整 Xi 区间依然是

\[
[b,b+s_{\rm tr}],\qquad
s_{\rm tr}=\min\bigl(s_0,\mu_{\rm src}/(4M_1)\bigr).
\]

没有证明本轮局部区间更长；C0!=0 的限制也没有解除。完整旧图册之外的有用同 Q 中部、其后的物理桥接和终端预算均不能从初始图册推出。

## 8. 对下一轮战略的建议

目前证据足以要求**停止把初始表示、初始法向或外围流的小改进当作主路线进展**。C150 已把真正残项压到完整内盘，C151 把初始周期与局部逆修好；下一项有效成果必须增加实际解析继续信息、严格扩大完整区间，或证明一个直接约束原合法障碍物对的新命题。

我不建议基于这些结果就全面改赌“原猜想为假”。它们主要说明这一表示方法缺一个非局部继续定理。可以并行或在一个明确有限的下一轮内开启**原问题反例可实现性筛查**，但目标必须和已经成功的弱命题反例区分：保持合法完整障碍物、同一个原频率与单位平面波、完全相同复远场；不能用有限角度近似同数据、任意 Herglotz 入射、复障碍物、内谱共振或抽象 Helmholtz 病态解替代。

严格嵌套方向有一个有用的筛查视角：若实际外部 K 散射场能够在 K 内的相应壳区继续，并在某个合法内闭曲面上整场为零，则在证明其对整个 D 外域正规且满足原入射/出射条件后，才有真正的同数据候选。反过来，同数据嵌套对确会给出 K\D 上双边 Dirichlet 零的实际场。仅有一个壳的 Dirichlet 特征函数绝不够，因为它还须与外部系数一入射加出射场的完整 Cauchy 数据匹配。这个物理实现条件正是方法反例与原猜想反例之间的差别。

因此下一轮应由总控选定一个可决断的任务：证明固定新负 b_s 片的实际全场正半径并接上完整内盘，或对一类真正合法原障碍物候选建立可实现性/不可能性结论。若仍只能重新得到起点开集和短程运动，应立即 CHECKPOINT，承认没有主指标增长，而不是继续追加外围变形。现有材料不提供任一方向的必胜保证，也不支持为原猜想真假给出数值概率。

## 9. 可复用不可变主链接

- [C151 完整冻结证明](https://github.com/ddd99-debug/single-far-field-root/blob/67ecee0961dec722f21bd683249a5c8ff57c0d03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_151/activations/20261020T080540Z/publication/archives/candidate_001/files/math/review_001/PROOF.md)
- [C151 冻结 statement](https://github.com/ddd99-debug/single-far-field-root/blob/67ecee0961dec722f21bd683249a5c8ff57c0d03/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_151/activations/20261020T080540Z/publication/archives/candidate_001/files/math/review_001/STATEMENT.md)
- [C151 准确接受范围](https://github.com/ddd99-debug/single-far-field-root/blob/9979ca5d8e043d8aaf968a8fbb2c5d9652b8f456/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_151/activations/20261020T080540Z/publication/archives/math_001/files/math/review_001/ACCEPTANCE.json)
- [C151 最终数学结果](https://github.com/ddd99-debug/single-far-field-root/blob/9979ca5d8e043d8aaf968a8fbb2c5d9652b8f456/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_151/activations/20261020T080540Z/publication/archives/math_001/files/math/FINAL_RESULT.md)
- [有限阶不推出解析半径的精确反模型](https://github.com/ddd99-debug/single-far-field-root/blob/bf471c6c1e17ed15690f30eee63963f4719a881d/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_151/activations/20261020T080540Z/publication/archives/research_checkpoint_002/files/author_math_memory/counterexamples/0001_fixed_order_is_not_analytic.md)

