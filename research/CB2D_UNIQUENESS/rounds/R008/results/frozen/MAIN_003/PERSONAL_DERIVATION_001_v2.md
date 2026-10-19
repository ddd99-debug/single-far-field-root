# R008 MAIN001：非退化实际领圈的原角测度与两壁源采样

日期：2026-10-19。排版修订 v2：修复生成字符串中丢失的行内数学分隔符和 quad/qquad 反斜杠；不改变数学推理，v1 与其实际 memory 返回保留。RH_MODE=RETHLAS_ONLY。同一 RUN_ID `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，同一 problem `cb2d/CB2D-R001-20261016`。本稿为 **AUTHOR_RESEARCH**；是本子回合的数学检查点，不是 R008 终止决定。无整题验证或 Lean 认证。

## 0. 精确问题、复用边界与本稿工作

条件性假设原严格嵌套同数据对 $D_-\Subset D_+$ 存在。固定原 $k>0,d\in S^1,p(x)=e^{ikd\cdot x}$，保留不同的实际密度 $q_-,q_+$、完整两壁与相同远场 $F$。令 $G=\mathbb C\setminus\overline {D_-}$。以下 $S,R,\pi:\mathbb D\to S,\pi(0)=s_0$ 始终是 R002 M004/R003 angular 的实际正规化、规范对数与原 disk 覆盖；$\mu$ 是该覆盖的归一化 Lebesgue 角测度的到达推前。没有换覆盖或条件化再归一。

R005 C 仅沿其先前冻结审查范围复用：在上述假设下，**同一** $q_-,S,\mu$ 满足 $\mu(\mathrm {Mixed})>0$。本稿重新读了其准确 PROOF 和依赖条目，但没有重审全部 19 个前件；不把这次阅读登记为新全链认可。C 不说明非退化混合类正质量，也不说明角点零质量。

已全文核对的 R007/B002（SHA256 `8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb`）及其 R1 首报（`5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b`）支付：在实际正规混合领圈上，若
\[
 A=\partial_w U_n,\qquad B=\partial_w U_n^\#,\qquad
 \Delta=q_- B-\overline {q_-}A\ne0,                 \tag{0.1}
\]
则完整源历史系统在该接触附近给出内壁局部解析性、图的实际继续及两相继续。这里下标 $n$ 是原到达层。这个局部结果的既有审查是 AUDIT_FINDING_ONLY，不是 M/N2。

本稿执行两个不同机制：(i) 用原单位平面构造事件依赖的整 Helmholtz 源测试，计算两套实际源留下的共项；(ii) 从实际领圈提升到**原** disk，证明其原到达质量的条件性正下界。第二项补上“辅助 cap 的质量如何关联原 disk”的具体步骤，但一般调和测度不等式是标准工具，不能登记为新的实际源排除。

## 1. 选择实际事件，明确两种边界

若存在一个满足 (0.1) 的实际正规 $z$-混合接触，取 R003 M004 给出的同一分支一侧领圈
\[
 \eta(z)=(z,\phi(z))\in S,\quad z\in Z_e\subset G,\qquad
 R=L_0(z,\phi(z))+2\pi i n.                          \tag{1.1}
\]
这里 $\phi(Z_e\cup\Gamma_0)\Subset G^*$，两个**完整**到达相位为零。R007/B002 使这一个源弧及图局部解析；并未给整个内壁添加解析性。缩小后取非平凡紧弧 $I\Subset\Gamma_0$，使 $ |\Delta|\ge\delta>0$，图的另一坐标距其源壁至少 $\delta$，所有坐标和本地 $R$ 有界，实际整数 $n$ 固定。

定义 $E_I$ 为原 disk 的好到达角中满足
\[
 z_b=b\in I,\quad w_b=\phi(b),\quad
 R_b=L_0(b,\phi(b))+2\pi i n                         \tag{1.2}
\]
的事件；也把其到达推前记为 $E_I$。这只是选择真实到达子类，**尚未先假定它有正质量**。角极限给出可测映射，故此紧图条件定义可测事件。后面的源积分均用原 $\mu|_{E_I}$，不除以 $\mu(E_I)$。

用已支付的局部解析边界坐标，把 (1.1) 参数化为上半单位圆盘
$V=\{u:|u|<1,\operatorname {Im}u>0\}$ 中的嵌入 $\eta:V\to S$，把 $I$ 对应为实直径中的紧区间 $I_0\Subset(-1,1)$。源边界是 $I_0$；半圆及其余直径是人工 cap 边界，不能丢弃，也不称为原 $S$ 的新物理出口。

## 2. 第一攻击：原平面锁定的完整两壁源采样

### 2.1 整核与实际远场

置 $\kappa=k^2/4$，$J(t)=\sum_{m\ge0}(-\kappa t)^m/(m!)^2$。对 $\theta\in S^1$，
\[
 e_\theta(z,w)=\exp\{\tfrac{ik}{2}[(\theta_1-i\theta_2)z+
 (\theta_1+i\theta_2)w]\},\qquad e_d=p.
\]
在物理点及其整复化上直接展开角积分得
\[
 J((z-a)(w-\bar a))={1\over2\pi}\int_{S^1}
 e_\theta(z,w)e_{-\theta}(a,\bar a)\,d\theta.        \tag{2.1}
\]
因此对**任意一套原实际壁** $j\in\{-,+\}$，
\[
 F(\theta)=-\int_{\Gamma_j}q_j(a)e_{-\theta}(a)ds_a,\quad
 B_j(z,w)=\int_{\Gamma_j}J((z-a)(w-\bar a))q_j(a)ds_a
 =-{1\over2\pi}\int F(\theta)e_\theta(z,w)d\theta.  \tag{2.2}
\]
完整两壁的 $B_j$ 因而相同，且 $B_j=-H$。此等式是旧源表示的复用，不是新发现。

### 2.2 新事件的两个测试及未抵消项

对本事件定义
\[
 a_I^+(\theta)=\int_{E_I}{e_\theta(z_b,w_b)\over p(z_b,w_b)}d\mu,\qquad
 a_I^-(\theta)=\int_{E_I} e_\theta(z_b,w_b)p(z_b,w_b)d\mu. \tag{2.3}
\]
紧图上指数有界，所以各角导数、所有壁积分与此有限测度积分可交换；不存在丢弃模式。原**系数一且固定方向**直接给出
\[
 a_I^+(d)=a_I^-(-d)=\mu(E_I).                       \tag{2.4}
\]
令
\[
 T_I^+(a)=\int_{E_I}{J((z_b-a)(w_b-\bar a))\over p(z_b,w_b)}d\mu,\quad
 T_I^-(a)=\int_{E_I}J((z_b-a)(w_b-\bar a))p(z_b,w_b)d\mu.
\]
这些是对源点的整 Helmholtz **测试函数**，没有为它们解新的物理散射问题。两套实际源逐项给出
\[
 \int_{\Gamma_j}q_j T_I^+ds
 =-{1\over2\pi}\int_{S^1}F(\theta)a_I^+(\theta)d\theta
 =-\int_{E_I}{H(z_b,w_b)\over p(z_b,w_b)}d\mu,       \tag{2.5}
\]
\[
 \int_{\Gamma_j}\bar q_j T_I^-ds
 =-{1\over2\pi}\int_{S^1}\overline {F(-\theta)}a_I^-(\theta)d\theta.
                                                               \tag{2.6}
\]
式 (2.6) 中的反向角及共轭来自
$\int\bar q_j e_{-\theta}=-\overline {F(-\theta)}$，不是把混合点的 $\#$ 当同点共轭。两式均是双线性配对；没有模平方替换。

**第一条失败箭头：** 从两壁 (2.5) 相等、(2.4) 非负，推出 $\mu(E_I)=0$。其缺口是共同量
\[
 \mathcal R_I^+=-{1\over2\pi}\int F a_I^+,\qquad
 \mathcal R_I^-=-{1\over2\pi}\int\overline {F(-\theta)}a_I^-
                                                               \tag{2.7}
\]
并未为零，也没有受控符号。消去两壁只得到 $\mathcal R_I^\pm-\mathcal R_I^\pm=0$。点值 $a_I^+(d)$ 不等于上述全角配对，不能用光学定理把它们识别。

### 2.3 完整正则项、对数与实际整数没有消失

为了明确 (2.5) 不是完整零场方程，写
\[
 \Phi_\pm(t,\ell)=E_\pm(t)-{J(t)\over4\pi}\ell,\quad
 E_+(t)=\left[{i\over4}-{\log(k/2)+\gamma\over2\pi}\right]J(t)
 -{1\over2\pi}\sum_{m\ge1}{(-1)^{m+1}H_m(\kappa t)^m\over(m!)^2},
 \quad E_-(t)=\overline {E_+(\bar t)}.              \tag{2.8}
\]
其中 $H_m=\sum_{r=1}^m r^{-1}$，$\gamma$ 为 Euler 常数。

对实际内源点 $a\in\Gamma_-$，取源比值的原归一化对数 $l_a,l_a^*$，其到达边值使用
\[
 \ell_a=R_b+l_a(z_b)+l_a^*(w_b),\quad
 R_b=L_0(z_b,w_b)+2\pi i n.                         \tag{2.9}
\]
两相真实零迹给出的是
\[
 \mu(E_I)=\int_{\Gamma_-}q_-(a)
   \left[\int_{E_I}{\Phi_+(t_a,\ell_a)\over p(z_b,w_b)}d\mu\right]ds_a,
                                                               \tag{2.10}
\]
\[
 \mu(E_I)=\int_{\Gamma_-}\bar q_-(a)
   \left[\int_{E_I}\Phi_-(t_a,\ell_a)p(z_b,w_b)d\mu\right]ds_a.
                                                               \tag{2.11}
\]
源弧上的单对数奇性在 $a$ 可积；光滑紧弧的一致局部弧长估计给
$\sup_{b\in I}\int_{\Gamma_-}|\log|b-a||ds_a<\infty$，其余参数紧且离另一壁，故 Fubini 有充分绝对控制。这里 $n$ 从同一到达图继承，不能重新选择。

改换固定参考对数 $L_0'=L_0+2\pi i m$ 时，$n'=n-m$，故完整 $R_b,\ell_a$ 不变；若改变切口，$l_a$ 的补偿项也须同步保留。在固定参数的本积分中没有移动端点；任何后续参数微分仍须对完整源历史及其端点微分。

外源 $q_+$ 的物理壁条件仍是完整 $S_+q_+=p$，第二相相应为 $p^{-1}$。但 (1.2) 一般不在外源的原生产品外域，所以不能把 (2.10) 的积分壁未经合法延拓改成 $\Gamma_+$。整测试 (2.5)–(2.6) 对两壁合法，完整核换壁则存在源切口/连接项债务。特别没有设旧 $K_{\rm tr}=0$，也没有识别隐藏流体中的两场。

## 3. 第二攻击：把实际局部质量送回原 disk，而不是抹掉它

### 3.1 条件性命题

在 §1 的**实际**非退化领圈假设下，取 $u_*\in V$，任取通过原覆盖提升的
\[
 f:V\longrightarrow\mathbb D,\qquad \pi\circ f=\eta,\qquad
 \xi_*=f(u_*).
\]
令 $\nu=\omega_V^{u_*}$ 为整个 cap 边界上的调和概率；不把它替代原 $\mu$。则
\[
 \boxed{\quad\mu(E_I)\ \ge\ {1-|\xi_*|\over1+|\xi_*|}\,
                    \nu(I_0)\ >0.\quad}            \tag{3.1}
\]
常数依赖实际 cap 和原覆盖中的提升位置，没有几何统一下界。它不证明此类领圈一定存在；也不是 M。下面的证明特别支付角极限在复合中的相容性，不能只假定 $f$ 的趋近为非切向。

### 3.2 提升与边界推前的支配

cap 单连通，覆盖提升定理给上述全纯 $f$。可用显式保角映射把上半圆盘变成 disk：先 $u\mapsto(1+u)/(1-u)$ 到第一象限，再平方到上半平面，再 Cayley 变换。因此 cap 上的有界全纯/调和边界定理由 disk 的 Poisson 证明给出，不需新的端点分类。

有界 $f$ 在 $I_0$ 上 $\nu$-几乎处处有非切向极限。如果 $f^*(t)\in\mathbb D$，则连续的 $z\circ\pi$ 会把 $\eta(t)$ 的源壁坐标解释成 $G$ 内点，矛盾。因此
\[
 |f^*(t)|=1\quad\text{for }\nu\text{-a.e. }t\in I_0.
\]
对非负连续圆周函数 $a$，其 Poisson 延拓 $P[a]$ 与 $f$ 复合是有界非负调和函数。整个 cap 的均值公式（保留人工边界）给
\[
 \int_{I_0}a(f^*(t))d\nu(t)\le P[a](\xi_*).
\]
于是测度
\[
 \sigma=(f^*)_*(\nu|_{I_0})\le P_{\xi_*}(\zeta)\,d\lambda(\zeta)
 \le {1+|\xi_*|\over1-|\xi_*|}\,d\lambda(\zeta),     \tag{3.2}
\]
其中 $\lambda$ 是**原覆盖**圆周归一化角测度。连续测试再经测度正则性给 Borel 集上的支配。这里是下界 (3.1) 所需方向，而非把局部 Poisson 保质量叫作矛盾。

### 3.3 原角极限与 cap 极限的相容性

证明一个所需的有界复合引理。设 $H\in H^\infty(\mathbb D)$，$H_r(\zeta)=H(r\zeta)$。有界全纯函数的 disk Poisson 表示与次调和性给
\[
 |H-H_r|^2\le P[|H^*-H_r^*|^2].
\]
复合 $f$，对 cap 边界应用 Fatou 和均值公式得
\[
 \|(H-H_r)\circ f\|_{L^2(\partial V,\nu)}^2
 \le\int_{\partial\mathbb D}|H^*-H_r^*|^2P_{\xi_*}d\lambda\longrightarrow0. \tag{3.3}
\]
边界左侧理解为其几乎处处极限。对固定 $r<1$，$H_r$ 连续到闭圆盘，故
$(H_r\circ f)^*=H_r(f^*)$。另一方面 (3.2) 使
$H_r(f^*)\to H^*(f^*)$ 于 $L^2(I_0,\nu)$。和 (3.3) 比较得
\[
 (H\circ f)^*=H^*\circ f^*\quad\nu\text{-a.e. on }I_0. \tag{3.4}
\]
这一步没有假设 $f$ proper、有有限度、具有角导数，或保持所有非切向路径。

在 (3.4) 中依次代入原 $S$ 的三个已定义有界坐标的覆盖拉回：
\[
 H_1={\rho\over z\circ\pi-a_0},\quad
 H_2={\rho\over w\circ\pi-\bar a_0},\quad
 H_3={1\over1+R\circ\pi-2\log\rho}.                \tag{3.5}
\]
其中 $\overline B(a_0,\rho)\subset D_-$。这些在原 disk 有界，且在本紧源图的 cap 边值非零。其逆公式因而恢复 $z_b,w_b,\mathbf{R_b}$ 本身，而非仅恢复 $e^{R_b}$。这保留实际 $n$。原 angular 定理的零测例外经 (3.2) 的原测度支配仍为 cap 零测例外。由 (3.4)–(3.5)，$f^*(I_0)$ 几乎处处落入 (1.2) 的**原事件**。于是
$\nu(I_0)=\sigma(E_I)\le [(1+|\xi_*|)/(1-|\xi_*|)]\mu(E_I)$，证明 (3.1)。

### 3.4 实际含义与标准工具边界

对于由上述实际领圈组成的非退化类，任何一个非空紧源子弧都给正原质量。因此要证明该类零原质量，必须排除所有这样的实际接触；单纯合法穿过内壁不会抹掉原 $S$ 的边界事件。反过来，没有这种实际领圈自然没有这种子类。此处没有把任意正测集变成区间；区间来自已经证明的局部领圈定理。

一般调和测度支配是已知工具。原生检索找到 Benini–Evdoridou–Fagella–Rippon–Stallard, arXiv:2203.06235v3, Theorem 2.7：具有 full radial extension 的两单连通域间全纯映射，将边界 Borel 集的逆像调和测度控制在目标集调和测度之下。本轮读了网页版该陈述及完整证明（lines 302–342），但不导入其 general access/extension 技术；本文 (3.2)–(3.4) 对 disk/cap 自证。完整论文和它的全部前件未读，故不以它为新外部承重黑箱。原始检索及 web 返回见 runtime/SEARCH_RETURN_001.json、WEB_RETURN_001–002.json；保存 web JSON 的一次 PowerShell 字符解析失败亦已留存，随后直接保存原返回，没有重放代替原返回。

相较 R007 MAIN005 的“辅助 cap 保质量仍欠原覆盖关联”，这里补上的是 (3.3)–(3.5) 和带真实 $R$ 的事件识别。不是新一般调和测度定理，也不是新的原源上界。

## 4. 两攻击合流、精确未付步骤与下一计算

本稿现有实际关系是
\[
 a_I^+(d)=a_I^-(-d)=\mu(E_I)
 \ge c_f\nu(I_0)>0,\qquad c_f={1-|\xi_*|\over1+|\xi_*|}, \tag{4.1}
\]
同时完整两壁仅给 (2.5)–(2.7) 的相同双线性共项，内源两相完整式是 (2.10)–(2.11)。这使局部继续路线的逻辑方向明确：非退化继续支付一个正质量实际子事件，而不是零质量估计。角点可以与该事件共存；没有套用 C 的 corner-only 矛盾到单个角点。

**唯一第一开放箭头：** 原单位平面及两套完整实际源条件，是否排除这里的实际混合领圈/正原测度见证（并最终覆盖退化类），而不只是使两壁源采样共项相等。目前不能推出 $\mu(E_I)=0$。

再实际检验一个可能的修补：把 (2.3) 与原反射事件 $E_I^\#$ 配对。R003 angular 给原测度在 $(z,w,R)\mapsto(\bar w,\bar z,\bar R)$ 下不变。逐项计算，不在同点取共轭，得
\[
 a_{I^\#}^-(-\theta)=\overline {a_I^+(\theta)},\qquad
 \mathcal R_{I^\#}^-=\overline {\mathcal R_I^+}.       \tag{4.2}
\]
证明：$e_{-\theta}(\bar w,\bar z)=\overline {e_\theta(z,w)}$，且 $p(\bar w,\bar z)=\overline {p(z,w)^{-1}}$；代入 (2.3)，再在 (2.7) 换元 $\theta\mapsto-\theta$。完整核同样满足 $\Phi_-$ 的反射等于 $\Phi_+$ 的共轭，真实 $R_b$ 同时共轭，故反射后的 (2.11) 只是 (2.10) 的共轭。**反射差仍是零恒等式，并未产生符号。** 因而不能把这一步重新派成“待算的新源关系”。

下一可执行的不同全局攻击是**实际全源历史的非闭合返回关系**：在某个上述实际领圈可沿内壁继续一周的那部分轨道上，先保留是否能走完、终点根是否返回这两个事件，不假定全局覆盖。用 B002 的固定切口历史
$\mathcal F_t=\widehat V-\tfrac i2\mathcal A_t+\tfrac {in}2\mathcal B$，
$\mathcal A_t=\int_t^{P}J\mathbf q$，$\mathbf q=(q_-,\bar q_-)^T$，精确计算一周后的
\[
 \mathcal F_{t+L}(z,w)-\mathcal F_t(z,w)
       ={i\over2}\mathcal B(z,w),                  \tag{4.3}
\]
这里采用展开的弧长参数、固定参考端点和同一参考 lift；若参考整数改记则须同时补偿，不能把 (4.3) 擅置零。下一步应代入**连续跟踪的**终点零根及两壁整个连接项，研究其能否产生实际根轨道限制。它用完整源周回而非本稿已失败的全角测试；若轨道走不完，必须记录是 $\Delta\to0$、另一源壁、无穷或历史失控，不能宣称已有 return map。这是下一子回合的明确攻击入口，尚无返回根矛盾或全局可达性结论；(4.3) 本身是旧源历史的复用，不计新成果。

本子回合把两个已执行机制、已筛掉的反射修补及上述残余交给下一次真实 A/B/C 冻结合流，不因本稿返回终止 R008。

## 5. 状态、依赖与复现

|对象|本子回合状态|
|---|---|
|R005 C 的同源/S/原 mu 正混合质量|保留原 AUDIT_FINDING_ONLY 范围；本轮未重审全链|
|R007/B002 的 Delta 非零局部继续|复用准确稿及其 R1 scoped AUDIT_FINDING_ONLY；不是一般排除|
|两壁全角源采样、完整残余 (2.5)–(2.11)|本稿直接计算；AUTHOR_RESEARCH，未独立审查|
|实际领圈到原 mu 的条件性下界 (3.1)|本稿完整证明候选；AUTHOR_RESEARCH，未独立审查|
|角点尾部/退化混合类|本稿不新增排除；允许共存|
|M / 一般 N2|UNPROVED|
|X2|本子回合 NOT_COVERED|
|原 CB2D|UNPROVED；整题验证 NOT_COVERED|

承重读取详见 READ_LEDGER_001.json。核心定义为 R002 M004/global source、R003 angular/mixed collar、R007 B002/R1；原核常数在 §2 完整列出。复现先检查全角展开符号及原单位平面点值，再验证 cap 提升、(3.2)、H2 复合估计和三个有界坐标恢复。无数值证书、自由密度、辅助物理照明、有限层数、共振核删除、隐藏流体识别或新反例构造。

