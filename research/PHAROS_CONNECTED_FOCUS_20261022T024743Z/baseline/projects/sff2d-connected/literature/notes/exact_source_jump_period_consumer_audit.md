# U2：精确原源的完整跳跃／周期消费者审查

2026-10-22（香港时间）；sub7。执行 [指定任务](../../tasks/helper_exact_source_jump_period_consumer_20261022.md)。本件为 **ADVICE**，不是 fact、native PASS 或原题反例。保持原 k、d、系数一 p、完整复远场和全部连通几何条件。

**结论：本轮建议 worker probe 为 0。** 可以把完整源关系组织成原曲面上的跳跃与周期问题，但没有找到独立于既有源方程、且能限制完整补偿的新对偶条件。具体障碍不是“尚未选用 cohomology 语言”：周期类本来就由实际前向远场支付；精确互反平面只是一个全局可逆的全纯规范变换，不自动令这个类消失。所查跳跃定理要么预设相关正交／零周期条件，要么显式保留全局周期修正。有限型有界环域也没有绕过这一步。

本轮有用的交付是明确区分三件事：**值跳跃可拼接、微分有全局原函数、拼接属于原实际源类**。它们并不等价。下文给出准确接口和剩余泛函；不把历史 C008/C010/C011 再登记为新进展，也不判定一般 M 失败。

## 1. 已接受输入与实际读取范围

| 来源 | 本轮读取及使用范围 |
|---|---|
| task、PROBLEM、GUIDANCE | 全文。helper home 没有独立 PROBLEM，按任务读取所属项目根。OPERATOR 读取当前命令及语言偏好；其长历史输出部分截断，不算全文。当前 3C+3U 和任务的无新增 actor／gate 约束保持。 |
| **64f1f0a8e3cfe9d0** | pinned `fact_get` 完整接受陈述。完整实际 p+h 分量、真实盘、两个 Mixed 各 1/2、全矩／全面积、非 proper 单坐标投影及完整点极补偿均按接受范围使用。没有重读 742 行证明。光学／周期式不在其接受陈述内。 |
| **62d3bf00a06845a8** | 完整接受陈述；proof §§1、4、5、7，重点是核、反射、ambient 对数支、完整源迹和真实整数。一般情形只选定另一原壁的一个解析零弧，不把整条另一壁放进 G。 |
| **45afb76ace565c1e** | 完整接受陈述；仅使用原坐标对数的零奇异损失。未重读证明，未从中推出源导数能量、半矩或零 Mixed。 |
| **1a8e9272aeee0a0b** | 完整接受陈述；仅为 §6 的独立校准读取基底 s0、section 的 Cauchy 连续性及缩放。未重读其证明。 |
| 既有入口报告 | [双色源对照](two_color_native_source_revisit.md) §§1–7；[加权计数](original_surface_weighted_counting_audit.md) §§1–9；[历史覆盖](planar_positive_history_coverage.md) 的 R001–R017 主表、E12 及审查边界，前次组合输出截断处已定向补读；不声称重审其所有链接。 |
| 新例的旧 advice | [section 反检验](section_original_surface_countercheck.md) 第 200–392 行，含完整 §§5–7 和 §6.3。§6.3 的式子在本件另作符号／范围检查，不倒灌进 native64。 |
| 三维机制 | [C093–C095 正面接口](c093_c095_positive_interfaces.md) 的 LOCAL section、有限实际远材料、联合反馈及连通性范围；未重读 2044 行三维原证明。 |

历史原件均来自本项目供应的 `materials/rethlas-history-20261021/repository.git`，固定平面树 **a3331d9111f12cbdccee1ec8171929016b26866d**。以下路径相对于 `research/CB2D_UNIQUENESS/rounds/`。

| 原件 | 本轮读取与证据边界 |
|---|---|
| R005 `results/lanes/C/OVAL_DEGREE_AND_SOURCE_PERIOD_008.md` | 全文；blob `5411558abb1f45a6eb2d15c7d4839c06bf05de7a`。已含 ambient 覆盖的任意闭圈周期公式，不能算本轮新发现。AUTHOR。 |
| R005 `results/lanes/C/FULL_JUMP_CYCLE_PERIOD_010.md` | 全文；blob `47973032199e7fffd303fdd3351ca7fb616eb4e0`。完整弧、移动端点、切口增量及复合项均在。AUTHOR。 |
| R005 `results/lanes/C/ANNIHILATOR_CURRENT_AND_PERIOD_011.md` | 全文；blob `0ca546f552ceb5bd3812194239a1abbc3e395019`。有限常系数平面湮灭算子同时消去此原平面周期。AUTHOR。 |
| R005 `results/lanes/C/ACTION_MULTIPLIER_CRITERION_009.md` | §§1–6；仅去重 bounded multiplier／Fubini 不等于源消失的接口。没有重提矩问题。 |
| R012 `results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md` | 1–218 行：精确有限几何、P1 的完整构造、单位原源矩、闭合支撑障碍。P1 的已审范围沿原 C003／现有地图保留。 |
| R012 `results/frozen/MAIN_002/PERSONAL_CONFLUENCE_002.md` | 105–250 行：整个体源／埋藏迹、全核修正及法向跳跃；另全文读取 `C_004/FIRST_REPORT_004.md` 绑定其限定审查。没有把 MAIN003 或别的作者增补升级。 |

`fact_get` 显式 project 参数报错后，省略该参数的本 home pinned 调用成功。fact／GM 查重只用于定位，没有从搜索排名声称全库不存在结果。

## 2. 合法跳跃对象：先在完整源对数覆盖上定义微分

固定 native62 的同一 D、Γ、q、G、a0、S、R 和原盘。写
\[
\lambda=\frac{ik}{2}e^{-i\alpha},\quad
\eta=\frac{ik}{2}e^{i\alpha},\quad p=e^{\lambda z+\eta w},\quad
\lambda\eta=-k^2/4.
\]
完整核为
\[
K_a=E_k(t_a)-\frac{J(t_a)}{4\pi}\{R+l_a+l_a^*\},\qquad
K_a^c=K_a-iJ(t_a)/2,
\quad t_a=(z-a)(w-\bar a).
\]
原两行是 \(\int_\Gamma K_aq\,ds=p\)、\(\int_\Gamma K_a^c\bar q\,ds=p^{-1}\)。保留 native62 的符号 \(H=-\int_\Gamma J(t_a)q\,ds\)、\(H^\#=-\int_\Gamma J(t_a)\bar q\,ds\)。所有源积分均为整张 Γ 的正弧长积分。第二行是物理共轭的继续，不是新增反向入射正问题。

考虑辅助 ambient 空间
\[
X=\{(z,w,L)\in G\times G^*\times\mathbb C:
 e^L=(z-a_0)(w-\bar a_0)\}.
\]
原曲面有固定提升 \(s\mapsto(z(s),w(s),R(s))\in X\)。这只用于定义原场的支，**没有替换 S 或 μ**。在 X 上置
\[
\mathcal U=V-HL/(4\pi),\qquad
\mathcal U^\#=V^\#-H^\#L/(4\pi).
\]
偏导总是在局部 ambient 对数图中先取，再限制到 S；不能把 \(\mathcal U|_S=0\) 当作两个偏导均为零。

对任意两 Helmholtz 解定义
\[
\omega(u,v)=(vu_z-uv_z)\,dz-(vu_w-uv_w)\,dw.
\]
因为 \(u_{zw}=\lambda\eta u\)、\(v_{zw}=\lambda\eta v\)，
\[
d\omega=2(uv_{zw}-vu_{zw})\,dz\wedge dw=0.
\]
因此候选承重对象确为全局全纯一形式
\[
\Omega_+=\omega(\mathcal U,p^{-1})|_S
 =2p^{-1}\mathcal U_z\,dz=-2p^{-1}\mathcal U_w\,dw,
\quad
\Omega_-=\omega(\mathcal U^\#,p)|_S
 =2p\mathcal U_z^\#\,dz.
\tag{1}
\]
式 (1) 不除以投影导数或 H，故分歧点、梯度零点和正规化上的重复分支不能被删掉。局部原函数的差是常数 cocycle；源面上的微分迹则须使用下节的全部跳跃。

### 原周期的准确范围

单 Jordan 源使 \(\pi_1(G\times G^*)=\mathbb Z^2\)，X 对应核 \(m_z+m_w=0\)，其基本群由物理 \((1,-1)\) 圈生成。对 S 内任意分段光滑紧闭圈 γ，记
\[
\nu(\gamma)=\frac1{2\pi i}\oint_\gamma\frac{dz}{z-a_0}
 =-\frac1{2\pi i}\oint_\gamma\frac{dw}{w-\bar a_0}\in\mathbb Z.
\]
保持实际 L 的闭圈才是这里的圈；同一个坐标端点而换了 deck 的路径不是闭圈。

在物理 CCW 曲线上，单位切向 τ、材料到流体法向 \(\nu_D=-i\tau\)，有
\[
\omega(U,v)=i(v\partial_{\nu_D}U-U\partial_{\nu_D}v)\,ds.
\]
在原零壁取极限得 \(iqv\,ds\)。用 native62 的
\(F_{\rm old}(\theta)=-\int_\Gamma e^{-ik\theta\cdot a}q(a)ds\)、
\(F_{\rm new}=c_kF_{\rm old}\)、\(c_k=e^{i\pi/4}/\sqrt{8\pi k}\)，得到
\[
\boxed{\oint_\gamma\Omega_+=-i\nu(\gamma)F_{\rm old}(d),\qquad
\oint_\gamma\Omega_-=-i\nu(\gamma)\overline{F_{\rm old}(d)}.}
\tag{2}
\]
这是 C008 §4 已有机制在当前原对象上的核对。无限型 S 的所有圈仍由 ambient 周期计算处理；额外内部圈若 ν=0，两个周期均零。无需假设 γ 与物理外壁在 S 内同调，也无需有限亏格。

反射关系为 \(\Omega_-=-\iota^*\overline{\Omega_+}\)，其中 \(\iota\) 是原反射提升。它交换两源面，不把同一 Mixed 点变成物理对角线或正平方。精确原平面的光学式给
\[
\Im F_{\rm old}(d)=k\|F_{\rm new}\|_2^2
 =\|F_{\rm old}\|_2^2/(8\pi)>0.
\tag{3}
\]
所以若 ν=1，\(\Re\oint\Omega_+>0\)，并非零。形式
\(\Omega_++F_{\rm old}(d)dz/[2\pi(z-a_0)]\) 才有零周期，因而有全局原函数；减去的系数恰是所需的实际源信息，不能把这个正规化再当作对它的排除。

native62 的一般入口没有保证 S 含 ν=1 圈；只给一个物理零弧和正 Mixed 到达。若 \(\nu(H_1(S))=0\)，(1) 已有原函数，仍不能据此令 Mixed 质量为零。把原盘上可积一形式的原函数当成 S 上自动下降的原函数，则会漏掉 (2) 的 deck 增量。

## 3. 完整跳跃及没有消失的泛函

取 native62 §7 的同一个 CCW 弧长参数 \(\gamma:[0,T]\to\Gamma\)、源割及相容参考日志。令
\[
A_t[q](z,w)=\int_t^T J((z-\gamma(s))(w-\overline{\gamma(s)}))q(s)\,ds.
\]
在 z-source 面以及 w-source 面，原两相值方程分别为
\[
0=U^{ie}-\frac i2A_t[q]-\frac{in}{2}H,
\quad 0=U^{\#;ie}-\frac i2A_t[\bar q]-\frac{in}{2}H^\#,
\tag{4z}
\]
\[
0=U^{ei}+\frac i2A_u[q]-\frac{in}{2}H,
\quad 0=U^{\#;ei}+\frac i2A_u[\bar q]-\frac{in}{2}H^\#.
\tag{4w}
\]
n 是 \((R-L_0)/(2\pi i)\) 的实际尾部整数。换参考图时全部项按原转换一起改变，不重选 n。corner 保留
\[
0=\frac i2\int_u^t J((\gamma(t)-\gamma(s))
 (\overline{\gamma(u)}-\overline{\gamma(s)}))q(s)\,ds-\frac{in}{2}H
\tag{4c}
\]
及完整共轭密度行。一般 \(u\ne t\)，没有正性。

这些是真实单侧迹；光滑原壁本身不保证每个到达簇成为可双边全纯继续的缝。原 μ 的边缘调和测度支配也没有把 μ 变成 q ds，或给出整个端点集合的光滑曲线参数。

为了精确指出剩余量，先使用历史 C010 的**条件子类**：存在 C1 紧 z-source 闭圈 B，带实际闭合流体提升，源坐标正走一周，另一坐标绕数 −1。这个子类额外假设不是从正 Mixed 推出的。把一个图上的初始 n 项吸收进 \(\widehat U^{ie}=U^{ie}-inH/2\)，则微分跳跃为
\[
\mathcal U_z^{\rm arr}
 =\widehat U_z^{ie}+\frac{iq(t)}{2\gamma'(t)}-\frac i2(A_t[q])_z,
\qquad
\mathcal U_w^{\rm arr}=\widehat U_w^{ie}-\frac i2(A_t[q])_w.
\tag{5}
\]
弧导数的下标 z、w 固定移动端点 t。令 \(b(t)=\gamma(t),c(t)=w(B(t)),h(t)=p(b(t),c(t))^{-1}\)。所缺独立控制的完整泛函是
\[
\boxed{\mathfrak C_z[B;q]=
 2\int_B h\,\widehat U_z^{ie}\,db
 +i\int_0^T hq(t)\,dt
 -i\int_B h(A_t[q])_z\,db.}
\tag{6}
\]
所有正则 E 核、日志、整壁整数项都在 \(\widehat U^{ie}\) 中。多图／多次走行按实际提升分段并保留每个接头；不能只取一次源覆盖的像。

设 \(f(t)=\widehat U^{ie}(b(t),c(t))\)。完整方程给 \(f=iA/2\)，而
\[
A'=-q+b'A_z+c'A_w,
\quad A(T)-A(0)=H,
\quad f(T)-f(0)=iH/2.
\]
于是精确分部积分只给
\[
\mathfrak C_z
=2[hf]_0^T-i[hA]_0^T+\int h'(-2f+iA)dt
 -2\int h(\widehat U_w^{ie}-iA_w/2)\,dc
=-2\int_Bp^{-1}\mathcal U_w^{\rm arr}\,dw
=-iF_{\rm old}(d).
\tag{7}
\]
这里切口两侧 \(A(0)=-H\)、\(A(T)=0\)，与上面的 H 符号一致。两个端点增量互相补偿；不是分别为零。可见的局部 q 项也只有保留 A′ 中的 −q 后才补偿。共轭行做相同操作给 (2) 的另一周期，并不多出一个 Hermitian 正性关系。

**仍未支付的是 (6) 整体的独立值域／符号限制。** \(U^{ie}\) 在其内侧 z 变量全纯，不意味着 \(U^{ie}(z,\phi(z))\) 在 D 全纯；\(\phi\) 只在原外侧图存在。对复合项直接施内域 Cauchy，正是 C010 已识别的缺口。仅声称“证明 \(\Re\mathfrak C_z\le0\)”仍是原未解排除的重述，本件不将它列为新小问题。

在一般 S 上，准确对象是 (1) 的全部圈周期，而不是擅把整个 μ 写成 (6)。用相对紧曲面耗尽可逐片记账，但必须保留人工边、w-source 段、corner、每个 source-cut 接头和所有返回。没有已付理由让这些边的极限只剩一个紧 B。

## 4. 互反平面和跳跃理论的真实接口

### 4.1 精确 p 的规范变换没有新增拓扑条件

令 \(\varphi=\lambda z+\eta w\)。在同一 S 上
\[
\operatorname{diag}(p^{-1},p)
 =\operatorname{diag}(e^{-\varphi},e^{\varphi})
\tag{8}
\]
全局可逆且有全局全纯对数；\(\oint d\log p=\oint d\varphi=0\)。它把原入射两行正规化为 (1,1)，也同时乘到 (4z)–(4c) 的**全部**源项上。对不带增长限制的全纯向量层，这只是可逆换元，不产生新的 index／holonomy 障碍。

这不等于说精确 p 不重要。它使两源积分的乘积确为 1，并固定 (3) 和点极矩；p+h 不满足这些准确身份。但把“乘积为 1”重新写成一个乘法跳跃，仍没有从原两行之外加入关系。在 Hardy／Dirichlet 等指定空间中，(8) 是否有界可逆还要证明；一般原 S 上 p 及其逆都可能增长。即使在 native64 的有界环域中这一步有界，也不会令 (2) 的周期消失。

### 4.2 Additive Cousin：可拼接不等于保留同一微分的原函数

取 \(dQ_i=\Omega_+\) 的局部原函数。差 \(Q_i-Q_j\) 局部常数，沿圈的总和是 (2)。若用全纯修正 \(b_i\) 解出值的拼接，\(Q_i-b_i\) 的微分已改成 \(\Omega_+-db_i\)。只有允许的修正同时保留原微分／源条件，才可能推出原周期为零。这正是需要额外证明的部分。

作为工具范围核查，Majcen 的 [math/0702870v1](https://arxiv.org/abs/math/0702870v1)，Theorem 1，允许 Stein 流形的任意一阶上同调类有无零点闭全纯一形式代表；开放 Riemann 曲面属于此类。其证明用紧耗尽、局部原函数拼接，并在新增一维 handle 上调一个参数以保持指定周期。本轮读取该机制，不将其变成原 Helmholtz 源可自由修改的许可。最简单的有限环域 \(dt/t\) 已显示：全纯、有限能量和非零周期完全相容。

### 4.3 精确 primary 跳跃定理保留了什么

Schippers–Staubach 的 [2019 正式版本](https://uu.diva-portal.org/smash/get/diva2%3A1372167/FULLTEXT01.pdf) Definition 4.12、Theorems 4.13、4.22、4.26，把紧 Riemann 面由一条 quasicircle 分成两连通域。数据属于有限 Dirichlet 能量空间；其可解子空间预先要求
\[
\lim\int_{\Gamma_\epsilon}h\alpha=0
\quad\text{对每个全局全纯一形式 }\alpha\in A(\mathscr R).
\tag{9}
\]
证明先在 collar 保留这些矩，再用有限维投影和有界传递取极限。它没有从任意给定源数据推出 (9)。

较新的 [2506.08160v1](https://arxiv.org/html/2506.08160v1#S4.SS1) §1.3、Definition 2.1、Theorems 3.18、4.7、4.12，允许有限多条互不相交 quasicircles，仍在紧母面和相应有限型／L2 空间中。其关键式是
\[
\mathbf T_{1,2}\bar\alpha+
 \overline{\mathbf R}_2\overline{\mathbf S}_1\bar\alpha
 =d\mathbf J^q_{1,2}h,
\qquad \bar\partial h=\bar\alpha.
\tag{10}
\]
第二项是保留的全局周期修正。只有在指定正交补上，Schiffer 像才是 exact forms。证明通过完整 Cauchy–Royden 导数和调和传递建立 (10)，不是删去该修正。

本题的适用性判断是：物理 Γ 光滑不保证原到达边界是 S 的有限 quasicircle 系统；native62 未给紧 double、有限端或 \(\Omega_\pm\in L^2(S)\)。即使这些在某子类都成立，还要把原 **完整** 跳跃映到定理的 admissible 子空间并计算 (9)/(10) 的修正。把正交条件放进假设，等价于预付欲证的周期湮灭；把修正留下，则回到 (6)。这两篇研究的是调和一形式的 conformal “scattering”，不是声软 Helmholtz 出射散射定理。

### 4.4 Schottky double 与有限环域子类

原反射 \((z,w)\mapsto(\bar w,\bar z)\) 交换 Mixed 两面；Mixed 面通常不是该反射的固定边界。它没有把两个源面封成一个无源紧曲面。给一个已知有限 bordered 子面取 abstract double 是合法几何操作，但原坐标、原场导数和其原源跳跃未必按所需迹延拓到另一半。

即使 S 是完整有界环域、两坐标单叶、所有值／导数迹足够光滑，double 也有亏格 1，周期修正不会自动消失；环域补上切口后得到的只是 (7)。C008 的更强 compact-side 假设已通过 argument principle 给 degree-one annulus；本轮没有更小的新子类排除。因而不以“先做有限型”重新派历史同一问题。

## 5. 原源对偶条件与 R012 的精确边界

真正区分原 p 的完整输入条件包括
\[
\int_\Gamma vq\,ds=\Pi_p(v):=\sum_\ell a_\ell p(y_\ell),
\quad v=\sum_\ell a_\ell\Phi_k(\cdot,y_\ell),\quad y_\ell\in D,
\tag{11}
\]
及 (3)。这些已由实际原场支付，不是本轮新约束。需要的是一个对**全部实际补偿**有效的独立湮灭泛函，仍保留 (11) 的非零值；当前跳跃框架未给出它。

R012 在非嵌套 X0、有限完整 Lipschitz 胞腔及共同材料球的范围内已经成功构造每一单色的全核点极测试，\(\Pi_p(v_j)=1\)，整张 Σ、Γ1、Γ2 源配对均为 1。完整另一色修正却满足
\[
\sum_{C\in\mathcal C_{3-j}}\langle q_*,d_C\rangle=1,
\qquad\langle q_*,v_j-\sum_Cd_C\rangle=0.
\tag{12}
\]
故“把所有相容矩投影为零”恰会减去该非零量。合法值拼接还留下
\(\gamma_C=\partial_{\nu_*}z_E-N_Cz_C\)，并支付
\[
k\|F_{z_E,\rm new}\|_2^2
 =\Im\sum_C\langle\gamma_C,\bar\chi\rangle.
\tag{13}
\]
将这些修正称作 Cousin cocycle、Schiffer finite-rank part 或 dual defect，均没有改变 (12)/(13)。两色核也不等于同一源的共轭两行。对一般 native62 几何，还不能删隐藏共同流体或无条件套 X0 的两色表示。

有限常系数导数的捷径同样已由 C011 结算：对每个多项式 P，
\[
[\omega(P(\partial_z,\partial_w)\mathcal U,p^{-1})]
 =P(\lambda,\eta)[\omega(\mathcal U,p^{-1})]
\tag{14}
\]
在实际覆盖的闭形式周期空间成立。杀掉原平面的算子也杀掉此次使用的前向周期；不能同时保留它的严格正值。这里没有推广到变量系数或全部其他源流；本轮不介入另一个 Moutard 任务。

## 6. 对 native64 的独立符号／范围校准

下列校准是本轮 ADVICE 的推导，不是 native64 新增结论。

对完整实际 \(f=p+h\)、\(U=f+s\)，p 的倒数仍是合法测试，故 (1)/(2) 的闭形式与周期计算仍成立，右端使用该 f 的实际远场。变掉的是严格原源身份：
\[
\int_\Gamma vj\,ds=\Pi_p(v)+\Pi_h(v),\qquad
\Re I=\Im F_{\rm old}(d)
=k\|F_{\rm new}\|_2^2+\Im\int_\Gamma\bar h j\,ds.
\tag{15}
\]
核对最后一式：\(s=-f\)、\(\partial_\nu s=j-\partial_\nu f\)，整 f 的内部 Green 虚部为零，外部出射通量给
\(-\Im\int\bar f j=k\|F_{\rm new}\|^2\)。没有把 \(f^\#\) 当 \(p^{-1}\)，也没有漏 incoming 修正。native64 已接受 \(h(0)=-ie^{i\chi}H_0^{(1)}(a)/\epsilon\ne0\)，所以原点极的实际配对已明确不等于 1。

该例的源周期也确实可独立检查为非零。1a8e 的显式基底 s0 和固定阶 [Hankel 渐近式](https://dlmf.nist.gov/10.17.E5) 给
\[
F_{0,\rm old}(e_1)=4e^{i\chi}\{J_0(a)+i\zeta J_3(a)\}\ne0.
\tag{16}
\]
这里 \(\zeta=(1+i)/10\)。括号为零会强迫 J0(a)=J3(a)=0。由 [Bessel 递推](https://dlmf.nist.gov/10.6.E1)，这进一步给 a²=8（J0 与 J1 不同零，由二阶方程初值唯一性）；但 [原级数](https://dlmf.nist.gov/10.2.E2) 在 √8 为前三项相消、随后负首项的严格交错递减余和，故 J0(√8)<0。无需数值计算。

section 的固定外圈 Cauchy 连续性经 Green 远场表示给 \(\epsilon F_{\epsilon,\rm old}(d)\to F_{0,\rm old}(e_1)\)。物理缩放的 k−1/2 同时出现在 Fnew 与 ck 中，Fold 无额外缩放因子。因此小 ε 时，真实环域生成圈的 \(I=-iF_{\epsilon,\rm old}(d)\ne0\)。这排除了“有限坐标／面积加完整跳跃就使此周期为零”的源盲断言。它不排除精确原 p 的额外约束，也不反驳 native45/62。

已接受 native64 的正 Mixed、全部有限矩和 Green 面积并没有给 (11) 的原单位矩。反过来，即使日后给原 p 支付同样的矩条件，(6)/(12) 仍需独立处理；本件不制造另一个矩消费者。

## 7. 连通性位置、最终缺口与交接

二维单 Jordan 的确用在统一锚点、所有源日志零绕数，以及 X 的单一物理周期生成元。这是实质输入。但“只有一个生成元”仍允许其系数为非零的 \(-iF_{\rm old}(d)\)，不提供相反符号。完整第二壁在一般 native62 中只经物理入口选出芽；其余拓扑不能用 compact double 替代。

三维 C093–C095 的有限分离机制保留精确原平面，却用全部共同远材料产生中央的有效补偿。只依赖原平面、出射被动性和局部双壁跳跃的普适排除会漏掉这些源。这里二维单 Jordan 的统一日志结构不直接迁移到该三维几何，故三维例不是二维反例；它要求任何新的对偶排除明确控制**完整连通支撑上的所有源**，不能只控制中央局部输入。native64 则在二维连通几何内明确指出精确入射代表的缺失，两个反检验分工不同。

当前准确的剩余量是 (6) 的完整复合／弧／整数相关泛函，或一般 S 上 (1) 的实际源周期类连同所有真实边界补偿。原输入已给 (2)/(3)/(11)；新工具没有再给一个与之冲突的独立值域条件。正 Mixed 也尚未被转成可由一个紧圈周期检测的对象。

**建议新探针：0。** 本轮不提出“证明零周期”“找 opposing sign”“证明有限 double”或“再证半矩”等改名任务。若以后已有具体源对偶见证，能在合法函数空间中湮灭完整补偿且保持原单位矩／前向正量，才值得针对该见证重新打开此接口。当前没有这样的见证，连有限环域子类也只回到历史 C008/C010。

### 公共文献保存与精确阅读

在上述缺口明确后才做窄检索：两次 `search_arxiv_theorems`（开放曲面闭形式周期；紧曲面跳跃对偶），随后按作者／标题定位 primary 全文。检索正常，没有把空结果或工具错误当不存在定理。三个 arXiv 页面核对当时仅有 v1；2019 条目另用正式发表版本。未上传私有数学。

| 文献／本地文件 | 实际阅读 |
|---|---|
| [Schippers–Staubach 2019](../papers/schippers_staubach_2019_jump.pdf)，arXiv 1811.10715v1 的正式版本，DOI 10.1007/s00208-019-01922-4 | 引言；Def.4.12，Thm.4.13 及 Lemma4.14／投影证明；Thm.4.22 的值域证明段；Thm.4.26、Cor.4.28 及证明。未宣称重建整篇 41 页。 |
| [Schippers–Staubach 2506.08160v1](../papers/2506.08160v1.pdf)，2025-06-09 | §1.3、Def.2.1、2.9–2.12；Thm.3.18 完整证明；Cor.4.5、Lemma4.6、Thm.4.7、4.11、4.12 及证明，Cor.4.13；另用原 HTML 核对丢失的共轭横线。未使用正文中无关 genus-zero 下标笔误或后续 index 结论。 |
| [Majcen math/0702870v1](../papers/math-0702870v1.pdf)，2007-02-28 | Thm.1/2、§2 的耗尽纲要、非临界 bump 拼接、§2.2 的一维 handle 周期参数及 §2.3 的极限构造前段。未复查全部外引存在定理；本报告不依赖该文构造任何实际源。 |

三份 PDF 及各自一次提取的同名 `.txt` 已保存在 `literature/papers/`。文献技术库存为本件 §§4.2–4.4 的限定说明；未改 SURVEY、ROUTES、GM 或主记录。除本报告和三份公共文献及文本外无写入；无数学程序计算、fact_submit、派工、actor／gate、worker 私有记忆、Goal／模型／账户变更、外部消息或发布。本有界审查自然结束。
