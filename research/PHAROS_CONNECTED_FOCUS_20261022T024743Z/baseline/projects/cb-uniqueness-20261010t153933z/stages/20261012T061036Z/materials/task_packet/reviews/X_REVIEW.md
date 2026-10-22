# 第四阶段 X 数学复核：真正新增的估计、尚未跨过的关口与下一步选择

复核对象：`ddd99-debug/single-far-field-root`，阶段 `20261011T164627Z`；终场固定归档 `d8232887f120456e0b8023d22c08371d3983a63e`。本报告由外部已接触作者材料的技术阅读者撰写，**不是 Pharos 原生验收、盲审、独立 fresh 重建、Lean 形式化或专家终审**。本次没有运行本地 Pharos，没有修改 GitHub，没有构造目标物理反例，也没有选择新物理参数或新起点。

## 一、核心判断

**本轮 X 有真正的数学增量；其中最重要的正向估计是 X21 的全阶、对起点阶数一致的“给定解析轴数据 → 完整双支及双壁输出”定理。它尚未证明所需的实际相容数据具有这个解析界。** X18 也把上轮仅作为建议的联合坐标变换，完成为带真正解析逆、固定损失和完整强迫协变的接受定理，并把首个完整右约化行从二次阶降到一次阶。X20 和 X23 则认真追踪了为什么几种表面上有利的正规化仍不能完成下一步。

因此应同时避免两种误读：本轮并非“什么也没做”；也不能把四项 X 新接受事实解释为已经出现一般两壁唯一性机制。唯一性所需的实际场关系及其全局消费者仍未接上。四项新 X 事实均保留了完整原几何模型、两种非共振次数角色、实际起点集合、后续自由核、强迫和尾项；它们没有把整个一般 X 化归到这个模型。

尤其应调整下一轮投入：**纯旋转的 `epsilon=0` 真暴露领圈，已由旧 C076 直接排除全球原物理对，连中途整圆会穿过材料的访问问题也已解决。** 不应再把大量时间用于该已排除子类的全部规范列或公共对数球。标量子类可以用于短而明确的算子诊断，真正下一目标须针对尚未覆盖的非旋转实际场。

优先建议是先检验一个与唯一性直接相接的目标：**实际解析核的共同物理角迹空间，是否有固定的、非空洞的限制关系及短弧恢复性质？** 这不要求每个独立形式规范列都能收敛。建议把它设为下一阶段前 60–80 分钟的明确研究关卡，而不是预先宣布这样的空间存在。若未产生可估计的关系，报告第一处确切障碍，不自动再回到同一状态的形式左预处理。

## 二、实际阅读范围和接受链

本次全文阅读了下列四项的**完整陈述及完整证明**，包括嵌入的旧作者稿、独立补充、源/延迟行说明；X20 的长有理数表和算法也完整读过，但没有逐个手算所有长分子，也没有重跑其计算。四项原生绑定回执均已阅读。用本次获取的文本去除回执指定的末尾换行后，四份证明 SHA-256 均与回执一致；这证明阅读版本绑定，不额外构成数学验收。

| 新事实 | 本轮 X 增量 | 证明阅读与判断 |
|---|---|---|
| `11da2d95328e9c19`，X18/X19 | 联合角向/横向解析变换及逆；完整带源 Schur 协变；任意同类解析坐标下原始全 gap 障碍不变；首个完整右余行的一次阶界 | 完整约 916 行；正向解析坐标定理成立于所述固定模型；未读出扩张为全列估计的依据 |
| `d4f96bc7e23da36d`，X20 | 全部有序右约化及完整源；指定子族中真正右余行 gap 9 的三次阶；可达无符号路径的阶乘障碍；完整标量支的对数组织 | 完整约 1246 行，包括精确数据与算法；是实质方法排除，不能推出有符号规范列发散 |
| `3a277d1db76a1842`，X21 | 完整角向双支、有限 q 项、两个壁条件；方向性频率预算和混合 Euler 逆产生全阶统一解析 majorant；给定轴对的双壁映射解析 | 完整约 1201 行；本轮最值得保留的正向估计，但输入是已给定的解析轴对 |
| `d293f2d5cf2747e2`，X23 | 离解点的精确 log/物理残差关系；完整源和继承态输运；变换后的全部共振 log 递推；固定 gap 补偿；同状态左处理的右余项/源不变 | 完整约 988 行；形式全阶恒等式严密区分了离解点与解上，没有新的全阶解析范数界 |

全文另读了终场 `KEY_PROOFS.md`、`FULL_STAGE_INDEX.json`、`BASELINE_USE.md`、`stage/X_FRONTIER.md`，最新独立未验收 `REMAINING_SIGNED_LOAD.md`，X21 的 `FULL_LOG_LOAD_PROBE.md`，第四阶段 `MAIN_02_TWO_DISTINCT_SOURCE_CONSUMERS.md`、`MAIN_19_RESONANT_LOG_INPUT_LIMIT.md`、`MAIN_20_COLUMNS_VERSUS_LOG_BALL.md`、终场 `OPS_FINAL_COMPONENT_AND_COLUMN_SYNTHESIS.md`。最新宏观文件用于状态核对；不把其审查日志字节绑定当作逐行认知审查。

旧 C076 的 `SUBMITTED_STATEMENT.md`、证明 §§1–7 和 Appendix II 本次重新完整阅读。其 Appendix I 的长基础证明不计为本次重新完整独立重建；本报告复用此前读取和审查过的固定基础版本。旧 `652aba`、`c3b12`、`acf7` 的完整阅读见上一轮 `final_20261011/X_REVIEW.md`，此次按四份新证明的接口逐一对照，没有把检索或名字出现计作新的全文重建。

终场事实图的 22 项是 15 项入轮基础加 7 项本轮事实；其中 X 是上表四项，另三项属于 N。这些计数不衡量离一般唯一性还有多少比例。

## 三、联合坐标探针确实推进了什么

### 3.1 从上轮建议到有界的真实解析变换

固定模型为整圆坐标下的四阶/五阶两壁模型，`alpha` 为 `pi/3` 或 `2pi/3`，`g(theta)=epsilon cos(r theta)`，`D<0`，并保留对所有实数 `x>=n` 的严格斜率条件。X18 对同一组与 q、sigma 无关的函数 u、v，证明

\[
\phi(\theta,z)=(\theta+v(\theta)z^3,\ z+u(\theta)z^4),\qquad
\mathcal T_\phi h=h\circ\phi
\]

具有真正的周期解析逆。给定输入角宽 t 和损失 s，若其明确的系数常数 K 满足 `rho^3 K <= s/64`，则正反替换均有

\[
\|\mathcal T_\phi^{\pm1}h\|_{\rho,t-s}
\le \|h\|_{5\rho/4,t}.
\]

这些损失一次选定，与起点 q、符号及截断阶数无关。频率预算是每增加 3j 次数至多增加 jr 的角频率偏移；它保持每个旧起点锥和后来两个真正核坐标。零角宽通过一个固定径向损失取得正角宽，未使用负宽度。

证明还真正核查了原谐振幅与首壁拉直后的纯轴之间的 `-aqF/2`、`+aqF/2` 抵消。故在首个起点 gap 上消除 `O(q)` 项的是正确轴变量，不是把两种振幅坐标默认为相同。

### 3.2 比首 gap 更强、但仍有限的正结果

对完整原始行在右端除以 `T_p` 后，X18 得到

\[
R'_{p+3,p}=a_p(\theta)+b_p(\theta)\partial_\theta,
\quad \|a_p\|_t\le C_t(p+1),\quad \|b_p\|_t\le C_t.
\]

两个抵消是系数恒等式，在代入特定起点频率之前成立，所以这一步已超出“单列首项看起来变小”。在完整锥上它给一次阶界；仅沿最近邻路径的正 majorant 为 `exp(c rho^3)`，不再有旧的随 q 放大的代价。

然而完整协变式是

\[
E'=\mathcal T_\phi E\mathcal T_\phi^{-1},\quad f'=\mathcal T_\phi f,
\quad \mathcal T'=(N\mathcal T_P N^{-1})\mathcal T\mathcal T_P^{-1},
\]

左端不是简单的 `T_P`。在场重建中，`S T_phi^{-1} h'` 是拉直坐标中的 W；还须作 `Psi_+,Psi_-` 和原物理乘子才能得到物理 U。新稿保留了这些区别。

### 3.3 下一步不能再要求已被否定的包络

X18 证明原始 Schur 行的固定频率主项在任意所述 cubic-compatible 解析坐标下仍为非零 `p^(h+2)`。X20 又把障碍推进到**真正完成全部右约化后的行**：在指定 `a=epsilon=0, alpha=2pi/3` 子族，固定原 k、kappa，

\[
R'_{p+9,p}=-\frac{9\kappa^{11}b^3(b-1)}{64}p^3+O(p^2).
\]

存在起点时 b 不等于 1，故不能建立这个表示中的全 gap 二次行包络。其 epsilon 扩展准确保留了“至多两个未分类例外值”的范围；没有将其写成每个非零 epsilon 均已分类。

更强的方法结论是：通过非零最近邻桥后反复走 gap 9，逐边绝对值至少给阶乘增长。因此**先对每条路径取绝对值再加和**的方法已不适用。它并非完整有符号列发散：完整列的次数 4、5 非共振成分，在对数中可抵消次数 8、9 的过大项。下一轮不能删掉这些分量，也不能把这条诊断路径当作可独立调整的物理系数。

## 四、X21 的真正全阶解析 lemma

这是本轮最应突出的一段，而不是仅复述“forward map 已解析”。

### 4.1 输入和权重

对一个实际存在的形式起点 `(q,sigma)`，去掉 `F=exp(i sigma mu(q)theta)/(2i)`。给定正次数轴 log

\[
f(\theta,x)=\sum_{u\ge1,\nu} f_{u,\nu}x^u e^{i\nu\theta},\qquad
|\nu|\le c u,\quad c=r/3,
\]

以及给定解析范数界

\[
\|f\|_{R,\tau}=\sum_{u,\nu}|f_{u,\nu}|R^u e^{\tau|\nu|}\le M.
\]

这是偏移频率，不是物理频率 `sigma mu(q)+nu`。构造完整 Goursat 支 `Y_+=G(F x^q exp(qf))`，定义 `chi=q^{-1}Log(Y_+/(F x^q))`。完整积分递推证明了比总次数锥更强的支持：

\[
\chi_{u,v,\nu}\ne0\Longrightarrow |\nu|\le c u.
\]

原因是 bulk 系数 A、B 在**首壁拉直但尚未做联合角剪切的精确坐标**中与 theta 无关，每次 Goursat 积分又增加 x 指数。支的指数化、求解和取 log 都保存这一加法预算。负支同理，预算改为其 y 指数；实际 A、B 的次序不交换。

### 4.2 混合项确实抵消一个角微分损失

完整有限 q 方程含有 `4x chi_xy/q`。记 `D_x=x partial_x`、`L_q=1+D_x/q`，先保留这一项，再用其正对角逆作用于整个乘积。来自 `chi_(u0,v0,nu)` 的 `x B chi_thetatheta/q` 项，输出 x 指数 u 满足 `u>=u0+1`，其乘子为

\[
\frac{\nu^2}{q+u}\le c^2u_0.
\]

于是以 # 表示逐系数 Fourier l1 取模，得到真正的全阶系数估计

\[
\big[L_q^{-1}(xB\chi_{\theta\theta}/q)\big]^\#\le c^2x B^\# D_x H.
\]

这里逆作用于完整 `xB` 乘积，没有与 B 交换。这使单独看起来无界的二阶角项，变成正 majorant 方程的一阶横向导数。其余所有有限 q、角漂移、二次项、k² 势项均留在同一个主要方程中。

取

\[
H_y=\frac{x}{4(1-p)}\left\{A^\#/n^2+
\kappa^2B^\#\left[b_*+(2cM_m+c^2)p+c^2p^2\right]\right\},
\quad p=xH_x,
\quad H(x,0)=\frac{Mx}{R-x}.
\]

其中 `b_*`、`M_m` 是证明中对 `b(1+3/q+2/q²)`、`mu(q)/q` 的统一上界。X21 用特征线的复 ODE、Picard 收缩以及参数逆映射，内部证明了这个单一正 majorant 在一个共同正半径解析。之后逐总次数比较给出

\[
\|\chi_+\|_{\rho,\tau}\le C,
\]

负支同样成立。半径和 C 与实际 q、sigma、输入球内数据及截断阶数无关。所有阶次共用同一半径，未在每阶重新消费一段角宽。

### 4.3 它的两壁作用与边界

对两个**已经给定**并有共同范数界的轴 log，用完整 Goursat 分支和完整壁参数代入，X21 给出完整双壁映射 `(C1,C2)` 的统一有界性、Lipschitz 界及 Banach 解析性。证明明确给出扩大输入球后的共同尾界，因而不是仅有逐阶系数解析。

但这是一条输入到输出的估计。它没有证明：

* 两壁输出为零的特定规范输入落在任何这样的公共解析球；
* 完整非共振消元或变换后的 resonant log 是有界解析坐标；
* 对未知规范输入的解析逆；
* 真实物理角迹在一个固定适合传播的限制空间中。

对任意实际场的多起点、两符号叠加，甚至不能直接取这一定理的逐列单位 log：其首角系数可能有零点，且一个叠加并非单一 `F x^q` 乘正次数单位。要研究实际解析核，应首先使用 `652aba` 的完整**线性** S 和物理迹映射。X21 可以供给适当已给 log 坐标内的 forward 控制，不能用来假定该实际场已有逐列解析分解。

## 五、X23 与最后一份未验收笔记

### 5.1 完整离解点残差没有丢

令 `C_f=S h|wall`、`Y_f=G M_a h|wall`、`v_f=C_f/Y_f`。X23 证明对每个给定形式 f，

\[
\mathcal B[f]=q^{-1}\Log(1+v_f),\qquad
C_f=qY_f J_{\rm unit}(q\mathcal B[f])\mathcal B[f].
\]

离解点导数保留

\[
D\mathcal B[f]\varphi=
\frac{S(h\varphi)|_{wall}-v_f\,G M_a(h\varphi)|_{wall}}
{Y_f(1+v_f)}.
\]

第二项及分母不能仅因“以后要令残差为零”而预先省略。重参数化、联合变换和右约化均作用在**整个乘积残差**上；全强迫的各角色、底部兼容性、最后三次数延迟都明确保留。

分离起点后 `a'=e+w`，在真正零残差处仍是

\[
(D-R')w=R'e,
\]

不是无源方程。有效种子 `R'e` 包含每一个更高行。

### 5.2 换状态确实补偿一项，但没有控制全部负担

取真正共振振幅单位 `E_ell=a'/(Fz^q)=exp(q ell)`，则

\[
(A_q-\widehat R)E_\ell=J_f,
\quad A_q=\kappa^2[\partial_\theta^2+2i\sigma m\partial_\theta+
bD_z(D_z+2q+3)].
\]

在规范零处的递推是

\[
A_{q,s}\ell_s=
\left[q^{-1}e^{-q\ell}\widehat R e^{q\ell}
-q\kappa^2(\ell_\theta^2+b(D_z\ell)^2)\right]_s.
\]

原起点 q 固定，当前输出阶数是 `q+s`，不能每行重新把 `T_(q+s)` 当成零。严格锥只支付对角逆；`widehat R1/q` 仍是整个源的一部分。

标量诊断中，某个 raw log gap 6 的二次增长，经真正换状态和完整行/源处理后变成有界；下一个 gap 9 的当前系数仍线性增长。这个补偿是真实的，但只是在所述标量子族、固定实际 q、固定 gap、固定有限偏移频率集合的范围内。它不是对增长锥、所有 gap、所有 q 的统一解析估计。

`ell=q^{-1}Log(P0 exp(q f_phi))` 的单位首项为 1，只保证形式可逆。MAIN19 的给定输入例子说明共振投影可产生趋近零点的复零，不能由 full log 有界推得公共 resonant log 球。MAIN20 进一步说明一个振幅列可以满足固定损失的指数 q 界，而规范单位的零点却趋近原点；所以公共 log 球对允许无界起点族的策略可能是额外要求。两份例子都是输入坐标诊断，不是实际规范列或物理反例；固定模型是否有无界起点集合不能擅自假定。

### 5.3 同一状态的 arcsinh 左预处理已被准确限定

形式 `Psi(R)=2arsinh(R/2)/R` 能消去每个固定 gap 的最高径向次数。实际完整源也乘同一个 `Psi(R)`。完整右约化后，**同一状态的右余矩阵与完全约化的源都不变**。X23 还补了离解点的 `D Psi` 项及指定非线性平均表示中的完整继承源，没有用解上的线性化替代非线性残差。

这排除了再花主要预算“写一个同状态左函数，再显示几项消失”的做法。它没有排除在未约化完整方程上采用新的有符号估计，但那需要真正的定量证明，不能由形式函数演算推出。

### 5.4 最新 L1–L3 的技术检查

最后的 `REMAINING_SIGNED_LOAD.md` **不在 d293 接受载荷内**。我独立用乘积法则复核其离解点导数：

\[
\mathcal C(\ell)=q^{-1}e^{-q\ell}(A_q-\widehat R)e^{q\ell},
\]

\[
D\mathcal C(\ell)\varphi=A_q\varphi+
2q\kappa^2[\ell_\theta\varphi_\theta+b(D_z\ell)(D_z\varphi)]
-e^{-q\ell}\{\widehat R(e^{q\ell}\varphi)-\varphi\widehat R e^{q\ell}\}.
\]

两份 `varphi e^{-q ell} A_q e^{q ell}` 正好抵消，不需要 `C(ell)=0`。故它确实可以在离解点使用。逐截断的多项式基本定理也给出

\[
(A_q-B_{\rm av}(\ell_0,v))v=-\mathcal C(\ell_0).
\]

当 `ell0=0`，右侧是 `widehat R1/q`。如果 `ell0` 是已经算出的有限规范头部，右端是它的**全部高阶残差**；不能只留前几个余项，也不能把平均矩阵替换为初值处的导数。

在固定状态下，矩阵每个离对角条目的角微分阶至多为 1，这个说法也与定义相符。然而它不限制条目随输入次数增长的多项式阶，更不使整个无限矩阵成为有界的一阶算子。gap 9 的径向次数增长仍在。该笔记没有证明源收敛、收缩估计、符号不等式、公共半径或规范列发散，应归类为**正确性尚未原生验收的完整剩余源组织**。

## 六、为什么现在的 (21) 不等于最终唯一性所必需的步骤

当前标准目标

\[
\sum_{d=q}^{M}s_0^d
\|[H'(I-K'_{\rm red})^{-1}e_{q,\sigma}]_d\|_{\tau'}
\le C R_0^q e^{\tau\mu(q)}
\]

要求每个存在的独立形式起点、两个符号、所有截断均受控。完成它是相当强的正结果，并且 `652aba` 已经支付之后的整个局部场重建。

一般唯一性逻辑上只须排除原单位平面波产生的实际同数据对，不要求每个形式允许的独立起点都能单独成为解析局部场。因此可以直接限制

\[
\ker E\cap\{\text{实际收敛的解析轴数据}}
\]

或来自原物理场的更小子集，而不支付全部规范列的收敛。不能反过来从“实际场当然在流体里解析”推出其形式独立列可逐列收敛或重组有界：这正是未支付的分解问题。

即使 (21) 成功，仍至少缺少以下几条不同的箭头：

1. 从**恢复原物理坐标的完整实际场**中生产非空洞的关系。`T_phi` 是轴数据上的联合替换，不是已证明的 Euclidean 旋转对称。
2. 把关系放进**同一个**角迹空间，证明足以在任意安全短弧恢复的闭性/下界及局部解析提升。每个规范列可解析、线性带宽或某个角色缺失都不自动给出它。
3. 沿各自真正连通流体传播，并与原单位平面波加完整出射响应不相容。不能借辅助代表给固体内赋值；也不能只检查入射波而删除响应。
4. 从整圆、三分角、固定四/五阶 profile 和严格斜率条件走到一般光滑暴露横交 X。当前定理不覆盖任意交线、任意有理角或全部高阶非旋转几何。

所以不能诚实地说“只差最后一个技术估计”或给出离一般 X 的完成百分比。局部解析相容性与全球单波唯一性之间还有结构性距离。

## 七、旧 C076 已经排除了哪些标量子类

精确固定源为：

* [C076 完整陈述](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/phase070/SUBMITTED_STATEMENT.md)
* [C076 完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/phase070/SUBMITTED_PROOF.md)

它的物理假设是**整圆**上的两片实际墙、它们的单侧材料/流体 germs 都精确局部旋转，整个规定公共扇区领圈属于无界共同外部 E，无其他墙进入小领圈。二、三阶壁系数为零，四阶缺陷 D4 为负；更高壁 profile 可以是任意 theta 无关的光滑函数，不要求整个障碍旋转，也不要求当前的严格斜率。

对 `epsilon=0` 的当前 exact 模型，`f1(t)=a t^4`、`f2(t)=a2 t^4`，只要它作为上述实际暴露整圆领圈出现，就满足该模型部分；`D4=D<0`。因此该物理情形已经排除。局部形式模型本身没有材料侧和 E 的信息，应用时仍须核对这些真实几何条件，不能只看两个多项式等式便称已有物理假设。

旧证明不是仅排除一份指定的分离局部场。它对实际场的每一个角 Fourier 模态合法地在真实小整圈流体中平均，再用有限边界阶和首共振条件证明实际迹属于

\[
H_{S_b},\quad S_b=\{\pm m:m^2=1/4+b(n+1)(n+2),\ 3\mid n,\ n\ge3\}.
\]

该谱省去零模、尾间距趋于无穷，允许无限 Pell 型起点，不把解空间错误地裁成两维。其短弧限制有下界，且一个成员在短弧上解析便在全圈解析。

随后 §§2–3 通过实际 G 去掉轴线后的 safe product boxes 推进闭限制空间。中途不要求整个旋转轨道留在流体；辅助全圈函数仅用于角限制恢复，不被称为材料里的物理解。由于 G 去掉直线仍连通，这一步没有遗留“旋转扫掠补集必须连到无穷”的访问假设。

在远处，实际 U 的旋转平均及径向平均导数为零，而完整出射 DtN 关系的原入射球谐零通道是

\[
\sqrt{4\pi}\,e^{ik o\cdot d-ikL}/L\ne0.
\]

这是原单位平面波的完整非齐次 Cauchy 数据，给出直接矛盾。结论也处理轴向入射，不留下“若 d 恰沿轴怎么办”的缺口。

**研究分配含义：** `epsilon=0` 全规范列收敛可用于认识形式方程，但并非该标量物理子类唯一性的欠债。下一轮若保留标量计算，必须说明它将在非旋转全源估计中检验哪个不可替代的步骤，并限制在该目的之内。

## 八、下一阶段首选的具体数学交付

### 8.1 定义真实的核和同一个迹空间

固定目前未被 C076 覆盖的同一非旋转几何和原物理场，不选新参数、不改入射波。令

\[
\mathcal X_{R,\tau}=\left\{h:h_{<n}=0,
\operatorname{supp}\widehat h_p\subset\{|m|\le\mu(p)\},
\sum_{p,m}|h_{p,m}|R^pe^{\tau|m|}<\infty\right\},
\quad\mathcal K_{\rm an}=\ker E\cap\mathcal X_{R,\tau}.
\]

这里 E 是完整的首壁求解后第二壁残差，不是只留几项的矩阵；`h_{<n}=0` 是必须保留的域条件。将实际场放入此域，需要其精确已知的边界/解析入口及形式分类，不能只用开放流体内解析作替代。若只能在真实侧的安全域建立解析入口，就先在该真实域定义对应核，明确哪个 E/迹接口尚需证明。

在真实公共流体的一个全圆小产品 `V0 × S1` 中，令 `mathsf T_b h` 为用完整 S、原逆横向坐标与物理乘子恢复后的角迹。若使用 primed h，则先用已接受的 `T_phi^{-1}`。定义候选最小共同空间

\[
\mathscr M=\overline{\operatorname{span}}^{L^2(S^1)}
\{\mathsf T_bh:b\in V_0,\ h\in\mathcal K_{\rm an}\}.
\]

这一定义不假定 M 真小于 L2。第一任务就是判断 g 的完整耦合是否使它过大，或是否有一个新机制把它限制在可传播的固定空间。不能给每个 b 单独另选 `M_b`，也不能仅对一份迹而非整个共同线性空间声称限制估计。

可检验的主不等式是：对任意非空短弧 I、任意有限个实际收敛核元素及 meridian 点，

\[
\left\|\sum_{j=1}^J\mathsf T_{b_j}h_j\right\|_{L^2(S^1)}
\le C_I
\left\|\sum_{j=1}^J\mathsf T_{b_j}h_j\right\|_{L^2(I)}.
\tag{K-Obs}
\]

常数不能依赖 J、选取的解、Taylor 截断或所选种子数。对有限和的版本使闭包 M 的限制映射真正有界下方；单列的界不足。

还需一项与 C076 完全相接的解析恢复性质：若 `f in M` 在 I 上等于一个解析函数，则 f 有全圈解析代表。可以尝试证明一个带明确正角宽损失的有界恢复估计，也可以给足够的谱/算子结构来推出它。不能以“M 本来定义为解析迹的闭包”代替证明：L2 闭包可能包含不解析的成员。

### 8.2 不预设全规范列收敛的定量切入式

如果已提出一个有消费者的候选固定 M，可先争取下列**商空间响应估计**，其目标是只估计实际关系的缺陷：

\[
\operatorname{dist}_{L^2}(\mathsf T_bh,\mathscr M)
\le C_b\|Eh\|_{\mathcal Y}.
\tag{K-Quot}
\]

Y 必须明确为保留全部角色和延迟的完整壁残差空间；E、S 的固定半径/角宽损失按接受定理列清。右端为零时即得实际解析核的迹包含，不要求为任意 formal 独立种子构造一个解析解，也不要求对 E 建立完整任意强迫逆。

更具体地，可以从完整 E 的伴随/对偶核尝试构造：对 `psi in M^perp`，

\[
\langle\mathsf T_bh,\psi\rangle
=\langle Eh,\lambda_{b,\psi}\rangle,
\qquad \|\lambda_{b,\psi}\|_{\mathcal Y^*}\le C_b\|\psi\|_{L^2}.
\tag{K-Dual}
\]

整个旧源、角微分与非共振响应必须在 `E^*` 内。若已有 K-Quot，Hahn–Banach 可把对 ran E 的有界泛函延拓为这种 lambda；反向则对 psi 取上确界。因此二者是同一具体定量要求的两种表达，**Hahn–Banach 本身不证明这个要求**。要么从完整核实际构造 lambda，要么证明该商估计，而不是重新命名待证关系。

X21 的现有成果能支付某些已给 log 输入下的 forward 范数、尾界和依赖解析性；它没有提供 K-Quot、K-Dual 或 K-Obs 的下界。对多起点实际解析核，仍以 `652aba` 的线性算子为默认入口。这正是新估计与旧成果之间需要跨过的方向，不应写成已经自动完成。

### 8.3 与已有物理消费者如何闭合

若同一个 M 的包含、K-Obs 与解析恢复成立，C076 §3 的 safe-box 证明几乎原样适用：闭限制空间的正交检验在 meridian 变量中解析延拓，角向解析代表使相交短弧一致，真实 G 去轴的连通性完成传播。这里不必把 M 预先写成 Fourier 稀疏空间，但必须真有那两项性质。

然后必须明确给一个**实际原源分离条件**。最直接的是 `M subset {1}^perp`，这能复用 C076 的完整 DtN 零球谐矛盾。若使用别的固定空间，应写出它排斥原平面波加完整出射 Cauchy 数据的证明；非轴向平面迹的紧图消费者仍须另外处理轴向常量。仅说空间 proper、缺失一个有限角色，或者给定输入的局部 trace 较小，均不能代替这一项。

只有零模缺失而 M 过大时，短弧闭性/注入性可能完全失败；第四阶段 MAIN02 已给出 `ker Pi_c` 在短弧上满射的明确诊断。不能单独拿“局部旋转平均为零”绕过传播关口。

若标量共同迹空间确实过大，可考虑一组**明确的物理状态**（例如 U 及指定真实导数）的固定关系，但先写出其 safe-box 恢复与完整 DtN/出射消费者。有限状态化不是自动换一个名称：不能只把所有 formal 系数列成向量，仍保留同一无法控制的无限源。

### 8.4 首关卡应输出什么，哪些工作不再重复

前 60–80 分钟输出一个完整研究判断：

* 指定固定 M 或有限物理状态关系、精确实际解析入口、完整源映射，以及它要接的旧消费者。
* 至少完成一项真正新的定量界/可核查对偶恒等式，或定位第一处明确失败。若只得到有限阶检验，写清它只能诊断策略，不能宣布 actual kernel 含有未收敛的 formal 模态。
* 若没有可行固定关系，说明究竟缺 properness、统一短弧下界、解析恢复还是原源分离，而非仅报告“还差一个桥”。

不再安排：重复首 gap；尝试已否定的 raw 或 right 二次全行包络；无符号路径 majorant；在同一状态上再做左函数预处理并把源一起忘掉；为已由 C076 排除的 scalar 真领圈承诺全部 log 逆。

备选仍可保留**完整有符号实际源响应**路线，但需改变研究单位：对一个继承兼容头部，形成完整高阶残差，连同全部两角色重建一起估计其相关响应。若使用 `C(ell0)` 或原线性 `E h0`，必须明确哪个源空间有界、哪些解析半径一次选定、为什么不依赖未获界的 log 单位。下一项验收应针对一个能闭合该估计的完整对象，而不是再为相邻两个 gap 的代数重述分开增加事实。

## 九、证据链接与精确范围

终场索引：[KEY_PROOFS](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/KEY_PROOFS.md)、[BASELINE_USE](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/BASELINE_USE.md)。

* X18：[完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/X18/CANDIDATE_PROOF.md)，[原生/main 绑定](https://github.com/ddd99-debug/single-far-field-root/blob/dd75b82e44a1fedc18a55b5a98d1e7887cb1b2ad/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T180707Z/receipts/FACT_BINDING_11da_MAIN.json)。证明原生 SHA-256：`e0d5b7208ed1d238cc387942ae5c12b52e2327ffd3002073ebada9aba3c5c53d`。
* X20：[完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/3d9f446cdba1932885dfb4c8381e0f1e4aff0f8d/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T183158Z/X20/FROZEN_PROOF.md)，[原生/main 绑定](https://github.com/ddd99-debug/single-far-field-root/blob/7d2f844d063ccd70ee2fffb69694b31d58b252a3/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T184010Z/X20/MAIN_INDEPENDENT_BINDING.json)。证明原生 SHA-256：`03ba7bdaf0c27e2728fd799e68512e369b74affe7117dbfc8f07558ea6d1d046`。
* X21：[完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/d9ceb0de0e2de709f58716256ac85dfaeda08550/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T193700Z/X21/FROZEN_PROOF.md)，[原生/main 绑定](https://github.com/ddd99-debug/single-far-field-root/blob/a39318e2fe0034ece9dd6d3b26b2fa29f7917289/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T194039Z/X21/MAIN_INDEPENDENT_ACCEPTANCE_BINDING.json)。证明原生 SHA-256：`d3fd6a04e6660d3edb01544a73b542b14ede6ac9ec527cf34a8f3a74c6d136b8`。
* X23：[完整证明](https://github.com/ddd99-debug/single-far-field-root/blob/9b23b8030e322e63c6a83d210be34ff2ca9ad53b/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T202937Z/stage/results/max2/round23/CANDIDATE_PROOF.md)，[终场原生/main 绑定](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/stage/control/FACT_BINDING_d293f2d5cf2747e2_MAIN.json)。证明原生 SHA-256：`1b4e6352b57562f039428e3606961add1e813f5278c41086e89487e586ee930a`。
* 最新未验收源组织：[REMAINING_SIGNED_LOAD](https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/stage/results/max2/round23/REMAINING_SIGNED_LOAD.md)。
* 本轮消费者复核：[MAIN02](https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/math-main/MAIN_02_TWO_DISTINCT_SOURCE_CONSUMERS.md)，未验收建议，不能替代上面精确 C076 原证明。
* 给定输入坐标限制：[MAIN19](https://github.com/ddd99-debug/single-far-field-root/blob/9b23b8030e322e63c6a83d210be34ff2ca9ad53b/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T202937Z/stage/math-main/MAIN_19_RESONANT_LOG_INPUT_LIMIT.md)、[MAIN20](https://github.com/ddd99-debug/single-far-field-root/blob/9b23b8030e322e63c6a83d210be34ff2ca9ad53b/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T202937Z/stage/math-main/MAIN_20_COLUMNS_VERSUS_LOG_BALL.md)，均未原生验收。

本报告的新研究式 K-Obs、K-Quot、K-Dual 是**下一有限研究任务的候选陈述**，不是已证明的新事实，也不是对其必然可行的承诺。一般 N、X、CB、SC 均保持 OPEN。
