# R009 R2 — PERSONAL_RECONSTRUCTION_004

RH_MODE = AUDIT_RH。全新非作者；有限 D 级命题的条件性独立重建。
Finding：AUDIT_FINDING_ONLY；终端 verdict：CHECKPOINT。
本文件不改写已冻结的 FIRST_REPORT_004.md，不是整题 blueprint。

受审正文：input/frozen_B_003/PERSONAL_DERIVATION_003.md，
SHA-256 d07164cb06cc4fd94f4f27d7e6bffdc66e770d22c3d0b9d50d723cdf7de6cffe。
首报 SHA-256：2ac14033f638f028e78413ad7c5579bf22a7ee912681633def1b5f7211678d14。

## 0. 依赖与不变对象

原题以 data/cb2d/CB2D-R001-20261016.md 为准，hash 与 ACTIVATION_BINDING 一致。本次仅条件性检查原严格嵌套等数据反证设定中的工具。原 k>0、d、系数一平面、材料、两壁、实际密度、两相、S、R、原 disk/mu 均不改变。

记
\[
G=\mathbb C\setminus\overline{D_-},\quad
G^*=\{\bar z:z\in G\},\quad
\widetilde\Omega=\{(z,w,R):z\in G,w\in G^*,e^R=(z-a_0)(w-\bar a_0)\}.
\]
\(a_0\in D_-\)。覆盖上的 z,w 是局部坐标；对 U 求 z,w 导数时 R 按覆盖关系变化，不把 R 误当第三个独立场变量。

\[
\kappa=k^2/4,\quad
\lambda=\tfrac{ik}{2}(d_1-id_2),\quad
\eta=\tfrac{ik}{2}(d_1+id_2),\quad\lambda\eta=-\kappa,
\]
\[
P_\epsilon=e^{\lambda_\epsilon z+\eta_\epsilon w},\quad
(\lambda_1,\eta_1)=(\lambda,\eta),\quad
(\lambda_2,\eta_2)=(-\lambda,-\eta),\quad
f_{1,j}=q_j,\ f_{2,j}=\bar q_j.
\]
只在物理对角有 \(U_2=\bar U_1\)、\(P_2=\bar P_1\)。仅 \(U_1-P_1\) 出射，不把第二相改为另一项物理入射。

依赖分为三类：

| 输入 | 本次实际处理 |
|---|---|
| 原 S 存在、原外壁零芽与规范 R | 明确继承；全文核对 R002 全源/S 定义与 R003 同源接口，不重审全部旧链 |
| 已实现正规有限层 Delta 非零 collar 的 R007 局部继续 | 明确继承其准确范围；全文读 B002 和绑定首报并核对假设、历史、半项、局部域 |
| B003 新的 delta 运输与各项积分 | 从定义逐步重算，不用作者 RESULT 或旧审查标签作证明 |

R007 实际假设不是一般光滑壁自动解析。它要求原完整固定端历史在共同完整 bidisk 全纯、准确端点演化、实际共轭密度、同一单侧正规图及
\(\Delta=qQ_{\bar q}-\bar qQ_q\ne0\)。其固定空间演化、边界初值、Schwarz/Morera 继续与两臂物理匹配在正文中存在；本次仅核所用接口吻合，不另宣告其更早参考与十九前件全部接受。

R009 A002 全文读取；承重部分为其 (1.3)–(1.6)、(2.1)–(2.5)、(4.3)–(4.4) 的实际 Cauchy 定义。A002 的整环域截断、曲率和光学预算不用于下述证明。

## 1. 全源在总对数覆盖上确实合法

R002 GLOBAL_PRODUCT_SOURCE_GROWTH_002 的定义逐项给出：

对每个 \(a\in\Gamma_-\)，
\[
l_a(z)=\log\frac{z-a}{z-a_0},\quad
l_a^*(w)=\log\frac{w-\bar a}{w-\bar a_0},
\]
取无穷远为零的单值支。理由是原 Jordan 外域的任何圈对 a 与 a0 的绕数相等，故比值的对数周期为零。它们在源参数上光滑，在外域紧集上连同所需导数一致有界。这里没有要求内壁解析。

实际源对数是
\[
\ell_a=R+l_a(z)+l_a^*(w),\qquad
d\ell_a=\frac{dz}{z-a}+\frac{dw}{w-\bar a}.
\]
物理点取 \(R=\log|z-a_0|^2\) 时它恰为 \(\log|z-a|^2\)，不是任选 Hankel 支。

设 \(T_a=(z-a)(w-\bar a)\)，
\[
J(t)=\sum_{m\ge0}\frac{(-\kappa t)^m}{(m!)^2},
\]
\[
E_1(t)=\left[\frac i4-\frac{\log(k/2)+\gamma}{2\pi}\right]J(t)
+\frac1{2\pi}\sum_{m\ge1}\frac{H_m(-\kappa t)^m}{(m!)^2},
\qquad E_2=E_1-iJ/2.
\]
完整源为
\[
U_\epsilon=P_\epsilon-
\int_{\Gamma_-}\Phi_\epsilon(T_a,\ell_a)f_{\epsilon,-}(a)\,ds_a,\qquad
\Phi_\epsilon=E_\epsilon-\frac{J\ell_a}{4\pi}. \tag{R1}
\]

其 PDE 可以直接从级数核对。若 \(j_m=(-\kappa)^m/(m!)^2\)，则
\((m+1)^2j_{m+1}+\kappa j_m=0\)。
谐和数差 \(H_{m+1}-H_m=1/(m+1)\) 给
\[
(t\partial_t^2+\partial_t+\kappa)E_\epsilon=J'/(2\pi),\qquad
(t\partial_t^2+\partial_t+\kappa)(J\log t)=2J'.
\]
所以 \(\Phi_{\epsilon,zw}+\kappa\Phi_\epsilon=0\) 于每个实际支。
源壁与覆盖紧集的两个坐标分离，允许全源积分与这些导数交换。
故 U 两相是同一总对数覆盖上的单值全纯 Helmholtz 场。

令 \(B_\epsilon=\int_{\Gamma_-}J(T_a)f_{\epsilon,-}(a)ds_a\)，改变总层 R 为
\(R+2\pi iN\) 时 \(U_\epsilon\) 改为 \(U_\epsilon+iNB_\epsilon/2\)。
这解释了为什么仅证明中间点坐标等于物理坐标不够。没有删除任何 E、Ec、远弧或周期。

## 2. 同一 S 的交换共轭及合法路径

原 S 是原第二物理壁零芽所选分量的连通正规化，不是任意 determinant 根或新拼零曲面。交换共轭
\[
\rho(z,w,R)=(\bar w,\bar z,\bar R)
\]
交换完整两相的零方程。它固定起始物理零芽，因而保留承载该芽的同一不可约分量；正规化上的提升给反全纯 involution sigma。平方在初始芽为恒等，继续后仍为恒等；并有
\[
(z,w,R)(\sigma s)=(\bar w(s),\bar z(s),\overline{R(s)}). \tag{R2}
\]
这里使用已给定正规化的自然提升接口，不重新证明其全局存在链。R003 angular 正文 §6 有这个准确接口；其 disk/mu 结论不参与本次运算。

起始物理外壁在真内场流体区域内。旧 signed-radius 证明的要点是：非零实相最低齐次项调和，角零点简单；光滑零曲线用带符号半径的同一切向参数化，解析隐函数定理识别两侧同一解析分支。故这张外壁的局部 Schwarz 芽合法，不向原内壁作相同推断。完整物理圈的各局部芽沿实际壁胶合，回到同一正规化点和芽，R 始终为真实物理对数。

z,w 在 S 上非常数，因为在原外壁芽上非常数；其临界点离散。给定两个正规点，连通 Riemann 面中的紧路径可在有限局部盘内绕开遇到的临界点。这仅是有限路径的选择，不是全局有限支数或坐标 properness。

固定物理基点 \(s_0\)，\(R_0=\log|z_0-a_0|^2\)，以及合法
\(\alpha:s_0\to s\)。取
\[
\delta=(\sigma\alpha)^{-1}*\alpha:\sigma s\longrightarrow s, \tag{R3}
\]
星号按行走次序。初端的 w 为 \(\bar z_s\)，末端的 z 为 \(z_s\)。
两端可以是不同图甚至不同根，构造没有把它们误认成一个局部逆图。

## 3. Riemann 一形式的闭合与产品同伦

评价变量 \(Q=(Z,W)\) 固定，路径变量仍为 z,w。置
\(x=Z-z,\ y=W-w,\ T=xy\)。
若 \(v_{zw}+\kappa v=0\)，定义
\[
\Omega_v^Q=v_zJ(T)\,dz-vxJ'(T)\,dw.
\]
由于
\[
\partial_w(v_zJ)=-\kappa vJ-v_zxJ',\quad
\partial_z(-vxJ')=-v_zxJ'+v(J'+TJ'')=-v_zxJ'-\kappa vJ,
\]
其外微分为零。对原 U，这个证明是在真实覆盖局部坐标中进行，故给全覆盖闭形式；它不证明覆盖上 exact。

对 P，定义域是整个 \(\mathbb C^2\)，径向积分
\(\int_0^1 \Omega_P^Q(tz,tw)(z,w)\,dt\)
给全局原函数。对终点求导，闭合性把被积式变成 t 的全导数，端点项即原系数。这是本次用到的平面 exactness。

将 delta 投影写成 \((z_\delta(t),w_\delta(t))\)。
方形
\[
F(u,v)=(z_\delta(u),w_\delta(v))
\]
完全留在 \(G\times G^*\)。其对角路径可相对端点同伦为下边加右边，即先走 z 投影，再走 w 投影。
方形可缩，指定实际起点 \(\overline{R_s}\) 后唯一提升到总对数覆盖。原 delta 的提升由唯一性与 S 上实际 R 相符。
所以 \(\Omega_U\) 的积分在这两条提升路径上相等。

这里没有在 S 中填一个紧面，没有宣称 z/w 投影单连通，也没有用源边界之外的场。

## 4. 中间点的实际 R 与物理 U

记
\[
A_z=\int_\alpha\frac{dz}{z-a_0},\qquad
A_w=\int_\alpha\frac{dw}{w-\bar a_0},\qquad R_s=R_0+A_z+A_w .
\]
delta 的 z 投影先反走 \(\overline{w\circ\alpha}\)，再走 \(z\circ\alpha\)，增量是
\(A_z-\overline{A_w}\)。因而折线中间点为
\[
Q_s=(z_s,\bar z_s),\qquad
R_Q=\overline{R_s}+A_z-\overline{A_w}
=R_0+A_z+\overline{A_z}
=\log|z_s-a_0|^2. \tag{R4}
\]
最后一步使用
\(\operatorname{Re}A_z=\log|z_s-a_0|-\log|z_0-a_0|\)，实际绕数虚部相消。
后续 w 段增量 \(A_w-\overline{A_z}\) 又给回原 \(R_s\)。
即使 alpha 前接原物理圈使两坐标绕数分别增减 1，此计算仍给零物理 deck 差。

在 S 上 \(U_\epsilon=0\)，故
\(\Omega_{U_\epsilon}^Q|_S=a_\epsilon J\,dz\)，其中 \(a_\epsilon=U_{\epsilon,z}\) 是实际 ambient 导数。
折线第一段 \(w=W\)，J=1，其积分是 \(U_\epsilon(Q)-U_\epsilon(\sigma s)\)；
第二段 \(z=Z\)，dw 系数为零。初端为原两相零点，得到
\[
\int_\delta a_\epsilon J((z_s-z)(\bar z_s-w))\,dz
=U_\epsilon^{\mathrm{phys}}(z_s,\bar z_s). \tag{R5}
\]

芽的匹配还需说明：在固定路径附近，末端取 z 的全纯局部 section \(s(Z)\)，初端取 w 的全纯局部 section \(r(W)\)，中心分别是 s 与 sigma(s)。小端点段与固定中段构成全纯参数积分。提升至中间 Q 的支与物理芽的局部复化支在中心由 (R4) 相同；同一小邻域内的整数差连续而离散，仍为零。也可对 \(W=\bar Z\) 的小物理片先逐点用 (R4)，再由其全纯复化识别。由 alpha 前缀给邻接芽匹配，从 s0 的外壁芽沿实际物理路径 \(z\circ\alpha\) 继续。自交按路径继续，不推全局单值性。

## 5. 两张 section 的非局部 Cauchy 式

在同一实际 S 上取固定中段及小端点段，写
\[
C[g,a](Q)=g(r(W))+
\int_{r(W)}^{s(Z)}[aJ\,dz-g(Z-z)J'\,dw]. \tag{R6}
\]
g,a 是沿这些图的全纯数据；反射平面的 \(a\,dz\) 直接取全纯一形式，路径可避开坐标临界点。

完整求导：
\[
C_Z=a(s(Z))+\int[a(W-w)J'\,dz+\kappa gJ\,dw].
\]
末端 z=Z 给 \(a(s)\)；初端仅依赖 W，所以不贡献 Z 端项。再求 W 导数：
\[
C_{ZW}=-\kappa g(r(W))
-\kappa\int aJ\,dz+\kappa\int g(Z-z)J'\,dw=-\kappa C. \tag{R7}
\]
初端 \(-\kappa g(r)\) 来自 \(\kappa gJ\,dw\) 的移动下限，因 \(w(r(W))=W\)。
漏掉它不能满足原 PDE。这个计算不需要初末端在同一图。

在起始小外壁图两 section 重合时，零长度积分给 \(C=g,\ C_Z=a\)。
局部 Cauchy 唯一性也可直接核对：令 \(v=w-\phi(z)\)，差写成
\(\sum h_n(z)v^n\)；零值与零 ambient z 导数因 \(\phi'\ne0\) 给 \(h_0=h_1=0\)，PDE 递推
\[
(n+1)h_{n+1}'-\phi'(n+2)(n+1)h_{n+2}+\kappa h_n=0
\]
使各项为零。这只是已有全纯函数的 Taylor 比较，不假装形式级数已收敛。
于是有限参数路径的构造从 A002 原 Cauchy 芽出发。

对普通平面，\(g=P_\epsilon,\ a\,dz=\lambda_\epsilon P_\epsilon dz\)；
(R6) 的积分就是 \(\Omega_P\)，exactness 给 \(C=P_\epsilon(Q)\)。
对数学反射，\(a\,dz=\eta_\epsilon P_\epsilon dw\)，相减得
\[
D_{\alpha,\epsilon}(Q)=\mathcal R_{\delta,\epsilon}P_\epsilon(Q)
=P_\epsilon(Q)+\int_\delta \chi_\epsilon^Q,\quad
\chi_\epsilon^Q=P_\epsilon J(\eta_\epsilon dw-\lambda_\epsilon dz). \tag{R8}
\]
由 (R5) 与线性性，
\(h_\epsilon=U_\epsilon^{\mathrm{phys}}+D_{\alpha,\epsilon}\)
就是具有 A002 原起始数据并沿所选物理路径继续的那个局部齐次芽。没有求解另一个自由 h。

## 6. 反射差形式不闭；根返回周期的准确范围

直接微分 (R8) 得
\[
d\chi_\epsilon^Q
=P_\epsilon[-2\kappa J-(\eta_\epsilon y+\lambda_\epsilon x)J']\,dz\wedge dw. \tag{R9}
\]
在路径变量等于 Q 时系数为 \(-2\kappa P_\epsilon(Q)\ne0\)。
因此不能把上一节的产品方形挪用于 chi。拉回 S 后全纯一形式在一维局部闭合；这只支付 S 内的固定端点同伦不变，不支付其所有周期为零。

若 \(\ell:s\to s\) 返回同一正规化点和芽，令 \(\alpha'=\alpha*\ell\)，则
\[
\delta_{\alpha'}=(\sigma\ell)^{-1}*\delta_\alpha*\ell,
\]
\[
D_{\alpha',\epsilon}-D_{\alpha,\epsilon}
=\oint_\ell\chi_\epsilon^Q-\oint_{\sigma\ell}\chi_\epsilon^Q. \tag{R10}
\]
固定紧圈的这两个周期是 Q 的 entire Helmholtz 函数，因为 Q 只进入全 J 核。将基点沿小弧移动，圈以短路径共轭运输，正逆短段积分相消，因此仍能用固定圈算其周期。
只有根返回时才有这个固定闭圈化；不同根见单独 REVIEWER_SUPPLEMENT_004.md，其新增推导不纳入作者原证接受。

在物理 Q 上，完整系数关系给
\[
\sigma^*\chi_\epsilon^Q=-\overline{\chi_{\epsilon'}^Q},\qquad \epsilon'=3-\epsilon.
\]
由于 \(\sigma\delta=\delta^{-1}\)，
\(D_{\alpha,2}(Q)=\overline{D_{\alpha,1}(Q)}\)。
闭圈差是 \(\Pi_\epsilon+\overline{\Pi_{\epsilon'}}\)，不是正范数。

实际圈上 R 单值给 \(m_z+m_w=0\)。反射圈的绕数为
\((-m_w,-m_z)=(m_z,m_w)\)。
这控制总 log 层，却不控制非闭 ambient chi 的积分。不能把同调信息强行变成其 exactness。

## 7. 实际非退化内壁弧上的固定路径族

在给定实际 Delta 非零 collar 内，利用明确继承的 R007 结论，取足够小的解析壁弧 I 和同一图 \(\phi\)，其中 \(\phi'\ne0\)，且 \(\phi\) 值与原源壁的共轭保持正距离。
\(I_0\Subset I\) 固定。选择固定内部路径到 collar 的一个点，再沿固定正高度的小曲线连接不同 b 上方的点，最后走
\[
z_b(r)=b+r\nu_-(b),\qquad 0<r\le r_0
\]
至 b；必要时缩小图。其 w 为 \(\phi(z_b(r))\)。反射给另一端的 w 横截段。
有限覆盖或进一步缩弧使所有中央路径紧离源，长度和核在本次族上有统一界。
这里的“有限”是所选紧路径族，不是 S 的全局有限层数/根数。

平面 (R8) 的被积式 entire，已继续的端点 section 全纯，故在
\(Q_b=(b,\bar b)\) 附近有分支全纯极限。
(R5) 的物理 U 极限有原 Dirichlet 迹零，得到
\[
g_{\epsilon,\alpha}(b)=h_\epsilon(b,\bar b)
=p_\epsilon(b)+\int_{\delta_b}P_\epsilon J_b
(\eta_\epsilon dw-\lambda_\epsilon dz). \tag{R11}
\]
它不是 mixed 值 \(P_\epsilon(b,\phi(b))\)，也没有自动为零。

记 \(c=\phi(b),\tau=b'(t),c'=\phi'(b)\tau\)，
\(P_s=P_\epsilon(b,c), P_r=P_\epsilon(\bar c,\bar b)\)。分别保留两个端点，得到
\[
\begin{aligned}
g'={}&(\lambda_\epsilon\tau+\eta_\epsilon\bar\tau)p_\epsilon
+P_s(\eta_\epsilon c'-\lambda_\epsilon\tau)
-P_r(\eta_\epsilon\bar\tau-\lambda_\epsilon\bar c')\\
&+\int_{\delta_b}P_\epsilon J'
[\tau(\bar b-w)+\bar\tau(b-z)](\eta_\epsilon dw-\lambda_\epsilon dz).
\end{aligned} \tag{R12}
\]
初末 P 是不同 mixed 点的值，不能都换为 p(b)。

令反射初端 \(z=\psi(W)=\overline{\phi(\bar W)}\)，则中心
\(\psi'=\overline{\phi'(b)}\)，不是把同一图的全局逆当作已存在。两个导数为
\[
D_Z=\lambda_\epsilon p_\epsilon+
P_s(\eta_\epsilon\phi'-\lambda_\epsilon)
+\int_{\delta_b}P_\epsilon(\bar b-w)J'(\eta_\epsilon dw-\lambda_\epsilon dz),
\]
\[
D_W=\eta_\epsilon p_\epsilon-
P_r(\eta_\epsilon-\lambda_\epsilon\psi')
+\int_{\delta_b}P_\epsilon(b-z)J'(\eta_\epsilon dw-\lambda_\epsilon dz). \tag{R13}
\]
对正向单位弧长 \(\nu_-=-i\tau\)，
\[
\partial_{\nu_-}h_\epsilon
=f_{\epsilon,-}+\nu_-D_Z+\bar\nu_-D_W.
\]
零 Dirichlet 迹并不删除实际 f。

## 8. 全源路径积分、换序和局部配对

由 \(S_\epsilon=P_\epsilon-U_\epsilon\) 及 S 上
\(U_{\epsilon,w}dw=-a_\epsilon dz\)，逐项得到
\[
\chi_\epsilon^Q
=J_Q[(S_\epsilon)_w\,dw-(S_\epsilon)_z\,dz]-2a_\epsilon J_Q\,dz.
\]
代入 (R5)，
\[
h_\epsilon(Q)=P_\epsilon(Q)-U_\epsilon^{\mathrm{phys}}(Q)
+\int_{\Gamma_-} f_{\epsilon,-}(a)
\int_{\delta_Q}J_Q(\Phi_{\epsilon,w}dw-\Phi_{\epsilon,z}dz)\,ds_a. \tag{R14}
\]
完整源微分为
\[
\begin{aligned}
\Phi_{\epsilon,w}dw-\Phi_{\epsilon,z}dz
={}&\left(E_\epsilon'(T_a)-\frac{J'(T_a)\ell_a}{4\pi}\right)
[(z-a)dw-(w-\bar a)dz]\\
&-\frac{J(T_a)}{4\pi}
\left[\frac{dw}{w-\bar a}-\frac{dz}{z-a}\right].
\end{aligned} \tag{R15}
\]
这与 B003 (6.4) 的各符号吻合。完整 E2 而非 E1 参与第二相。

换序的实际证明如下。所有中央路径与源紧分离。末端 z 横截到 b 时，局部源参数 s 与正距离 r 满足
\[
|z_b(r)-a(s)|\ge c\sqrt{(s-t_b)^2+r^2}
\]
（缩小固定光滑壁图后，常数对 I0 一致）。
因另一坐标紧离源，只有这个 Cauchy 分母及一个 log 奇性。
实际 log 的虚部在所选有限 lift/图族上有界，实部为普通距离 log 加有界项；故
\[
\int_{\Gamma_-}|\ell_a|\,ds_a\le C,\qquad
\int_{\Gamma_-}\frac{ds_a}{|z_b(r)-a|}
\le C(1+|\log r|).
\]
完整 J、E 及其本次所用有限导数、q、路径速度在这些紧集中有界。
初端反射给相同估计。因此
\[
\sup_{b\in I_0}\int_{\delta_b}\int_{\Gamma_-}
|f_{\epsilon,-}(a)J_b(\Phi_{\epsilon,w}dw-\Phi_{\epsilon,z}dz)|\,ds_a
<\infty, \tag{R16}
\]
其中沿路径取绝对线积分。可先截断端点，然后用这个估计取极限并作 Fubini/Tonelli。再乘紧支撑的有界实际 \(\zeta(b)\bar q_-(b)\) 对 b 积分，也绝对可积。
没有沿整段源面先赋值后交换 \(1/(z-a)\) 的做法。单独源积分的端点值按既有单侧实际继续处理。

极限中 \(U_\epsilon^{phys}(b,\bar b)=0\)。所以对实
\(\zeta\in C_c^\infty(I_0)\)，
\[
\begin{aligned}
\int_{I_0}\zeta\bar q_-g_{1,\alpha}\,ds_b
={}&\int_{I_0}\zeta\bar q_-p\,ds_b\\
&+\int_{\Gamma_-}q_-(a)\int_{I_0}\zeta(b)\bar q_-(b)
\int_{\delta_b}J_b(\Phi_{1,w}dw-\Phi_{1,z}dz)\,ds_b\,ds_a .
\end{aligned} \tag{R17}
\]
第二相配对是其复共轭，理由为实际反射路径和物理评价点，不是 mixed 点上的同点共轭。
\(\Delta\ne0\Rightarrow q_-\ne0\)；p 也不为零。取足够小非负非零 ζ，将
\(\bar q_-p\) 乘固定相位后其局部实部为正，则 (R17) 的第一项非零。
这是该复数项的非消失性，不使右边第二项有符号，更不使整个配对成为正范数。
若要主张 g 在整个弧为零，必须对所有所需测试权支付精确负对齐；一个权的等式也不充分。

## 9. 固定 END 与两端半项

在末端 \(s_b=(b(t),\phi(b(t)))\)，原实际固定 END 历史为
\[
F_f(t;z,w)=\widehat V_f(z,w)-\frac i2
\int_t^T J((z-b(r))(w-\bar b(r)))f(r)\,dr+\frac{in}2B_f(z,w).
\]
T、n 和完整参考均固定。其端点导数
\(\partial_t F_f=(i/2)J((z-b(t))(w-\bar b(t)))f(t)\)
给沿零图的
\[
\tau F_{\epsilon,z}+c'F_{\epsilon,w}+if_{\epsilon,-}/2=0.
\]
源继续的实际 ambient 导数为
\[
a_\epsilon(s_b)=F_{\epsilon,z}+\frac{i f_{\epsilon,-}}{2\tau},\qquad
U_{\epsilon,w}(s_b)=F_{\epsilon,w}. \tag{R18}
\]
这个接口见已全文核对的 R007 B002 (4.1) 与其首报 (103–117 行)，不是由忽略移动端点得到。
反射原两相及实际 log 给
\[
U_{\epsilon,w}(\sigma s_b)=\overline{a_{\epsilon'}(s_b)}
=\overline{F_{\epsilon',z}}-\frac{i f_{\epsilon,-}}{2\bar\tau}. \tag{R19}
\]

沿小弧微分 (R5) 的物理零迹。aJdz 在 S 上对固定 Q 闭合，路径变化只有端项；Q 的导数仍进入核。初端的负路径下限与
\(U_zdz=-U_wdw\) 相乘给正号。因此
\[
0=\tau a_\epsilon(s_b)+\bar\tau\overline{a_{\epsilon'}(s_b)}
+\int_{\delta_b}a_\epsilon[
\tau(\bar b-w)+\bar\tau(b-z)]J'\,dz. \tag{R20}
\]
(R18)–(R19) 的显式密度项恰为
\[
if_{\epsilon,-}/2-if_{\epsilon,-}/2=0 .
\]
没有迫使 q=0。所有剩余项就是原物理 U 的零切向导数条件。

若在某图用 \(\ell^{act}_a=\ell^{ref}_a+2\pi i m(a)\)，则
\[
S^{act}=S^{ref}-iM/2,\quad
M=\int_{\Gamma_-}m(a)J(T_a)f(a)\,ds_a,
\]
且 (R14) 的差导数形式相应减
\((i/2)J_Q(M_wdw-M_zdz)\)。
m(a) 是实际源弧上的整数数据；不一般等于全壁单整数。若弧端移动，其额外项仍由完整 END 演化给出。平面反射式无 log，不代表原 U 的 history 可删。

## 10. 第二张真实壁的实际使用

原完整外壁 \(\Gamma_+\) 在内场真流体内，U=0。
对正向单位弧长，\(\nu_+=-i\tau_+\)。物理零切向导数和实际法向密度给
\[
a_\epsilon dz=\frac i2f_{\epsilon,+}ds. \tag{R21}
\]
平面 Cauchy 反射在起始图的导数是
\(D_z=\eta_\epsilon P_\epsilon\phi'\)、
\(D_w=\lambda_\epsilon P_\epsilon/\phi'\)；
由于外壁 \(\phi'=\bar\tau_+/\tau_+\)，其物理法向导数为
\(-\partial_{\nu_+}p_\epsilon\)。所以
\[
h|_{\Gamma_+}=p_\epsilon,\qquad
\partial_{\nu_+}h=f_{\epsilon,+}-\partial_{\nu_+}p_\epsilon. \tag{R22}
\]
这正是原散射场反射校正的实际数据。

物理圈 gamma 的完整源积分为
\[
\oint_\gamma a_\epsilon J_Qdz
=\frac i2\int_{\Gamma_+}J((Z-a)(W-\bar a))f_{\epsilon,+}(a)\,ds_a
=\frac i2B_{+,\epsilon}(Q). \tag{R23}
\]
两壁 \(B_+=B_-\) 可直接由实际环域 U 与整个 J 测试的 Green 恒等式核对：
U 的两壁值为零，环域内壁法向为 \(-\nu_-\)，故
\(\int_{\Gamma_+}Jq_+-\int_{\Gamma_-}Jq_-=0\)，两相均如此。
不需要删共振核，也不把 B 设为零。

直接计算
\[
\eta_\epsilon\bar\tau_+-\lambda_\epsilon\tau_+
=\varepsilon k(d\cdot\nu_+),\qquad\varepsilon=1,-1,
\]
于是
\[
\oint_\gamma\chi_\epsilon^Q
=\varepsilon k\int_{\Gamma_+}(d\cdot\nu_+)p_\epsilon J_Q\,ds.
\tag{R24}
\]
该值本身不预设零。若 alpha 前接 gamma，sigma 逐点固定这个真实物理圈，故
\[
\delta_{\gamma*\alpha}
=(\sigma\alpha)^{-1}*\gamma^{-1}*\gamma*\alpha.
\]
中间的正逆路径完全抵消。这个抵消只处理所构造物理圈，不把全部基本群或所有根归入它。

对根返回圈，(R10) 给 (R17) 左端的改变量
\[
\int_{I_0}\zeta\bar q_-
\left(\oint_\ell\chi_1^{Q_b}-\oint_{\sigma\ell}\chi_1^{Q_b}\right)\,ds_b .
\tag{R25}
\]
固定圈虽给整个齐次函数，其全壁 annihilator 不支付这个局部带 ζ 配对为零。
外壁完整源没有被错误穿越：本次内源表示在穿过外物理壁时仍是内场的真实流体解；
若改用外源表示继续到环域，则必须另付其源弧、参考和整数，不能代入外源 ii 零支。

## 11. 首个未付箭头与复现

在固定分支的 (R1)–(R25) 内未找到未付承重行。首报判断不变。
不同根的开路径补充不被 (R10) 覆盖；后续单独文件给审查者推导并标明未独立再审。

唯一第一开放箭头仍是：完整原固定平面、两张完整真实壁源和同一 S 的全局历史，
能否为这些具体开弧残余提供额外限制，足以排除该实际有限层 Delta 非零 collar。
这不是 (R17) 自动蕴含的结论。

复现不需要模型或数值：
从冻结全文与上述明确继承接口开始；逐项求导 (R1)、(R6)、(R8)；
做总覆盖方形和 (R4) 的实际积分；选横截路径族并核 (R16)；
最后检查 (R18)–(R25) 的法向、共轭、两端和物理圈方向。
本次未调用整题验证，也没有完整原题 proof blueprint。

## 12. 最后给出所检查的有限命题

**条件命题。** 在原严格嵌套等数据设定中，明确继承原实际 S 及其总对数 lift、
交换共轭 sigma、原物理外壁零芽，以及已实现正规有限层 Delta 非零 collar 的准确局部继续前件。
对选定正规根和从原物理基点到该根的合法有限路径，反射拼接 delta 的 Riemann 积分等于原物理 U 芽。
由原固定平面的数学 Cauchy 反射所得 h 沿该物理路径有局部齐次继续。
在选定小内壁弧和固定横截路径族上，其分支迹、导数、完整实际源积分及实际 q 配对由 (R11)–(R20) 给出；
返回同一正规化点/芽的路径变化由 (R10)、(R25) 给出；原第二物理壁的输入由 (R21)–(R24) 保留。

**检查结论。** 冻结作者稿在这个条件范围内未发现承重错误，限于 AUDIT_FINDING_ONLY。
没有推出不同根相等、所有周期消失、全环域单值 H2、实际 collar 排除、原 mu 零质量或 M/N2/X2/CB2D 完成。

