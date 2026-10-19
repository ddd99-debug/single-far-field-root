# R009 A003：反射双端点到原物理内壁的运输与完整源补偿

终端 verdict：**CHECKPOINT**。等级 **D / AUTHOR_RESEARCH**。本稿支付一个 A002 未付的逐路径接口，并完成其原源代入；没有排除任何实际 collar，没有 M/N2/S 或 I 级源排除结论。

同一 activation=CB2D-R009-20261019T044601Z-54288054；T0=2026-10-19T04:46:01.745453+00:00；HARD_END=2026-10-19T10:46:01.745453+00:00，未重置。原 main=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，problem_id=cb2d/CB2D-R001-20261016。RH_MODE=RETHLAS_ONLY；requested gpt-6-astra/ultra，后端权重身份 UNKNOWN。

## 0. 本次准确陈述和读取范围

在原严格嵌套同数据假设下，取原 S 上已实现有限层 Delta 非零 collar 的一个非平凡紧子弧，缩小避开 dz、dw 的离散临界点。保留原单位平面、原两相、完整两壁实际 q、所有共振核、原 S/R/disk/mu。这里只处理这条实际 collar 和有限路径，不预设全部端正规或全内壁解析。

本文实际证明：

1. 若 alpha:s0→s 在原 S 内，s0 为原外壁物理点，则 delta=(sigma alpha)^(-1)*alpha 确可用于**端点随评价坐标移动**的 Riemann 积分。沿 alpha 的前缀逐段粘合，它在目标 (z(s),bar(z(s))) 附近的芽等于原内障碍场 U 的物理芽。
2. 到上述实际 collar 取端点极限，得到原物理内壁上的零值及准确一阶迹。移动源项 i f/(2 tau) 和反射端点的相反半项全部保留。完整源代入后，这些关系恰还原原内壁单层身份和原 Cauchy 迹，没有新增零源矩。
3. 同一双端点构造为 A002 的原平面 Cauchy 反射提供一个**按路径标记的物理内壁值**。该值有显式完整源公式；反射差形式的周期仍在，未构造全环域单值 H² 函数，也没有证明其内壁值为零。

新输入 INTERFACE_CANDIDATE_003.md 是待检建议；本稿独立重算。B002/PERSONAL_DERIVATION_002.md 全文新读，使用其原 sigma、真实源参考、END/层数符号及准确 D 级范围。A002、B001 为同上下文完整已读且 hash 相同的复用。没有以 RESULT 代替证明。

MAIN 的 ACTUAL_OVAL_COVARIANCE_002.md 全文新读；其固定 k 的 -1/4 原 q_+ 局部矩极限仍是作者 D 级反检验。本稿没有从外壁双源乘积零式推出该单源矩为零。四份绑定的 R004 历史正文均全文读：旧二次作用量常值/端点抵消、曲率链式法则、特征面障碍不计本稿新增。C 对 A001 的原首报和单独 scope note 全文读；只保留 A001 指定域的 D 级检查，措辞“当且仅当”按 note 改读充分条件。检查者 C9 未采用或新增认证。

## 1. 原源、原反射和实际端点

记 G=C\overline(D_-)，Omega=G×G*，A=D_+\overline(D_-)。原物理场 U=p+s 在整个 G 中单值，只有 s 出射；U 在真实内、外两壁为零。两相 U_1=U、U_2=U#，在物理对角线上第二相为第一相的共轭。置 epsilon*=3-epsilon，f_{1,j}=q_j，f_{2,j}=bar(q_j)。

\[
 \kappa=k^2/4,\quad\lambda=\frac{ik}{2}(d_1-id_2),\quad
 \eta=\frac{ik}{2}(d_1+id_2),\quad\lambda\eta=-\kappa,
 \quad P_\epsilon=e^{\lambda_\epsilon z+\eta_\epsilon w},
\tag{1.1}
\]

其中 (lambda_1,eta_1)=(lambda,eta)，第二相取两者负值。完整核为

\[
 J(t)=\sum_{m\ge0}\frac{(-\kappa t)^m}{(m!)^2},\qquad
 K_\epsilon(s;a)=E_\epsilon(t_a)-\frac{J(t_a)}{4\pi}\ell_a(s),
 \quad t_a=(z(s)-a)(w(s)-\bar a),
\tag{1.2}
\]

\[
 E_1(t)=\left[\frac i4-\frac{\log(k/2)+\gamma_E}{2\pi}\right]J(t)
       +\frac1{2\pi}\sum_{m\ge1}\frac{H_m(-\kappa t)^m}{(m!)^2},
 \quad E_2=E_1-\frac i2J.
\tag{1.3}
\]

这里 ell_a=R+l_a(z)+l_a*(w) 是原实际源对数。各个 log 图转换与 R 的实际整数同步；不只保留 J 或 log 主项。对每个内壁源 a，完整场及其 ambient 导数为

\[
 U_\epsilon=P_\epsilon-\mathcal L_\epsilon,\quad
 \mathcal L_\epsilon=\int_{\Gamma_-}K_\epsilon(\cdot;a)f_{\epsilon,-}(a)ds_a,
 \quad a_\epsilon:=U_{\epsilon,z}
 =\lambda_\epsilon P_\epsilon-\int_{\Gamma_-}K_{\epsilon,z}f_{\epsilon,-}ds_a,
\tag{1.4}
\]

\[
 K_{\epsilon,z}=(w-\bar a)E_\epsilon'(t_a)
 -\frac{(w-\bar a)J'(t_a)\ell_a+J(t_a)/(z-a)}{4\pi}.
\tag{1.5}
\]

K_w 的公式交换两个特征因子。式 (1.4)–(1.5) 在源分离内点使用；源面极限按下述实际半跳项取，不把边界主值当成全值。

原反全纯 involution sigma 满足

\[
 X_{\sigma s}=(\bar w(s),\bar z(s)),\quad
 R(\sigma s)=\overline{R(s)},\quad
 U_{\epsilon,z}(\sigma s)=\overline{U_{\epsilon^*,w}(s)}.
\tag{1.6}
\]

出入射核相应交换，K_epsilon(sigma s;a)=overline(K_epsilon*(s;a))。若比较两个均标为出射的核，必须另留 i J/2；本文始终使用 (1.3) 的两相，不作该删项。

### 1.1 路径与两个局部端点截面

取外壁实际物理点 s0，sigma s0=s0。按 A002/B001 已构造方法，在 S 内取紧分段光滑 alpha:[0,1]→S，避开 dz、dw 的离散零点。记 s_u=alpha(u)，alpha_u 为其前缀，

\[
 \delta_u=(\sigma\alpha_u)^{-1}*\alpha_u:
       \sigma s_u\longrightarrow s_u,
 \qquad X_u=(Z_u,W_u)=(z(s_u),\overline{z(s_u)}).
\tag{1.7}
\]

路径端点匹配。每个 u 的起点位于 w=W_u，终点位于 z=Z_u。在这两个端点附近分别取 w 的局部逆截面 A_u(W) 与 z 的局部逆截面 B_u(Z)。**它们不必属于同一个局部 phi 图。** 给定 X 近 X_u，从 A_u(W) 沿小端段接到 sigma s_u，再走固定 delta_u，再接到 B_u(Z)。这定义 Gamma_u(Z,W) 的实际路径类。

紧中段完全位于原 Omega 的已选 log-cover；小端段留在各自原图。这里只需要有限覆盖，没有把任意基底路径提升到 S，也没有假定 S 的一侧为紧曲面。改变外壁物理基点时沿完整实际 oval 运输原 Cauchy 数据；原 q_+ 不是任选零弧的数据。

## 2. 逐前缀粘合到原物理芽

### 2.1 路径版积分的 Helmholtz 方程

对 S 上局部全纯数据 g、a dz，定义

\[
 \mathcal C_{u}[g,a](Z,W)=g(A_u(W))+
 \int_{\Gamma_u(Z,W)}
 \left[J_X a\,dz-g(Z-z)J'_X\,dw\right],
 \quad J_X=J((Z-z)(W-w)).
\tag{2.1}
\]

这沿用 A002 已付局部 Cauchy 核；本次关键是有限中段、两个不同图的端截面及前缀粘合。固定中段给评价变量的整函数；小端段给局部全纯函数，故 (2.1) 是 X_u 附近的真正全纯芽。

保留端点微分，直接有

\[
 \partial_Z\mathcal C_u=a(B_u(Z))
  +\int_{\Gamma_u}a(W-w)J'_Xdz
  +\kappa\int_{\Gamma_u}gJ_Xdw.
\]

再对 W 微分，第一积分下端的 W-w 为零，最后积分下端给 -kappa g(A_u(W))，因 tJ''+J'=-kappa J，得到

\[
 (\partial_Z\partial_W+\kappa)\mathcal C_u=0.
\tag{2.2}
\]

没有给每条长路径任意新的初值。对于 g=0,a=a_epsilon，记

\[
 H_{u,\epsilon}(Z,W)=\int_{\Gamma_u(Z,W)}J_X a_\epsilon dz.
\tag{2.3}
\]

它与 A002 的固定两端 entire 测试不同：这里移动的两个端截面是识别原 Cauchy 芽所必需的。

### 2.2 相邻前缀为什么给同一继续

u,v 充分接近时，alpha_v=alpha_u*beta_uv，其中 beta_uv 位于一个非临界小图；反射尾段也在对应小图。于是

\[
 \delta_v=(\sigma\beta_{uv})^{-1}*\delta_u*\beta_{uv}.
\tag{2.4}
\]

在 X_u、X_v 共同的足够小评价邻域内，(2.1) 两个路径描述只差这两个端图内的小路径变形。被积一形式在一维 S 的这些小图全纯，具有局部原函数；小圈积分为零。因此两芽在交叠处相等。这里只消去小图内的回走，未删除任何全局 period。

u=0 时中段退化为 s0，两个端截面属于同一原外壁零图。A002 的零数据 Cauchy 公式使 H_{0,epsilon} 等于原 U_epsilon 的外壁邻域芽。原内障碍的 U 在整 G 中单值实解析，沿物理路径 z(alpha(u)) 有其规范物理复化芽；该路径每一点都在 G，尽管可能穿越原外壁。

用 (2.4) 的有限覆盖归纳，H_u 与这个原物理芽在每一步相等。因此

\[
 \boxed{H_{u,\epsilon}(Z,W)=U_\epsilon^{\rm phys}(Z,W)
 \quad\hbox{作为 }X_u\hbox{ 附近的芽}.}
\tag{2.5}
\]

这才支付物理芽识别；单独“有端点/有路径”不支付它。没有假定 X_u 属于 S，更没有在 X_u 上预设 U=0。

若两个 alpha 到达同一 s，(2.5) 给它们的 H 芽相同。因此其差的固定闭路径积分是一个恒零的 entire Helmholtz 函数。等价地，对基于外壁的实际闭圈 beta，

\[
 \oint_\beta J_Xa_\epsilon dz-
 \oint_{\sigma\beta}J_Xa_\epsilon dz=0.
\tag{2.6}
\]

这是特定反射配对的 period 关系；每个单圈积分不必为零。对完整物理外壁 gamma，sigma gamma=gamma 按原参数逐点成立，故配对直接相消，而各自仍为 i B_{+,epsilon}/2。

### 2.3 第二张完整原壁的源入口和过壁参考

在共同真实外域，原全源式为

\[
 U_\epsilon=P_\epsilon-\int_{\Gamma_-}\Phi_\epsilon f_{\epsilon,-}
 =P_\epsilon-\int_{\Gamma_+}\Phi_\epsilon f_{\epsilon,+}.
\tag{2.7}
\]

在完整 Gamma_+ 上 a_epsilon dz=i f_{epsilon,+}ds/2。原外壁的解析性来自它位于内场真实流体，故这组 Cauchy 数据在其每个小图解析。若 alpha 的物理投影穿过 Gamma_+，真实继续由这组实际数据给出；不能换成外障碍的 ii 零支。

更明确，设该外壁小图以原弧长参数 gamma_+(t) 表示，t_z、t_w 是两实际局部逆端点，则真实继续是

\[
 U_\epsilon^{\rm cont}(z,w)=\frac i2\int_{t_w}^{t_z}
 J((z-\gamma_+(t))(w-\overline{\gamma_+}(t)))
 f_{\epsilon,+}(t)dt.
\tag{2.8}
\]

原完整 p-S_+^{ii}f_+ 的值为零；它与 (2.8) 的实际源弧修正一起描述外源参考到真实继续的差。E/Ec、远弧和 p 在这个 ii 身份中完整抵消，不是逐项被删掉。若更换 END 或绕完整源圈，(2.8) 的积分路径及对应完整 B_+ 同步改变，不能固定旧参考再只改 t_z 或 t_w。

本稿长路径运输始终用 (1.4) 的原内源核，故不把外壁源落在 gamma 上的碰撞误当作无端点核继续。完整 q_+ 在 (2.7)、全部起始 Cauchy 数据及 (2.6) 的完整外壁返回中进入。

## 3. 到实际 Delta 非零 collar 的双源面极限

记到达点 s_t 的坐标为 (b(t),c(t))，c(t)=phi(b(t))∈G*，tau=b'(t)，|tau|=1。在所选紧子弧，phi'≠0。用已支付局部源继续取

\[
 z(s_{t,r})=b(t)+r\nu_-(t),\quad r>0,
 \qquad s_{t,r}\longrightarrow s_t,
\tag{3.1}
\]

并将固定内部 alpha 接上这条短尾段；反射尾段同步选定。只在这个实际 collar 上使用局部解析/连续导数，不推广任意特征源面。

完整固定 END 历史为

\[
 F_{\epsilon,t}(z,w)=\mathcal X_{\epsilon,0}(z,w)
 -\frac i2\int_t^T J((z-b(v))(w-\bar b(v)))f_{\epsilon,-}(v)dv
 +\frac{i\nu}{2}B_\epsilon(z,w).
\tag{3.2}
\]

Xcal 含原 P_epsilon、完整 E/Ec/log 和远弧；nu 为实际整数。两相在 (b,c) 为零，且

\[
 a_\epsilon(s_t)=F_{\epsilon,z}(b,c)+\frac{i f_{\epsilon,-}(t)}{2\tau},
 \quad U_{\epsilon,w}(s_t)=F_{\epsilon,w}(b,c),\quad
 a_\epsilon\tau+F_{\epsilon,w}c'=0.
\tag{3.3}
\]

反射端是 sigma s_t=(bar c,bar b)，不是另选的 phi 逆值。其 a_epsilon 由 (1.6) 给出。反射参考中 n_sigma=-n，若反射参考另加 2pi i h，则 n_sigma=-n-h；h 是固定参考差。反射 (3.2) 的弧仍是 [t,T]，i A/2 与 i nu B/2 的共轭符号反转，没有换补弧或重选 nu。

### 3.1 极限与全源积分交换

沿内点路径 (2.5) 已等于原 U，故物理值和物理一阶导数有原平滑单侧极限。积分表达本身也有有限极限：两个实际尾端都具有已支付的局部源芽，a_epsilon dz 沿尾段有界，其余中段固定紧致。

若先展开 (1.4) 再交换源积分，完整 K 的源积分有界，完整 K_z、K_w 的绝对源积分在横截源面的距离 r 处至多 C(1+|log r|)。这是局部源弧中 int (v²+r²)^(-1/2)dv 的直接界；E/J 和远弧在所选紧集一致有界，log 本身可积。积分 int_0^delta(1+|log r|)dr 有限。两个尾端分别应用该估计，支付本条有限路径及固定紧子弧的 Fubini/极限。

不声称所有到达共享此常数，也不对原 mu 进行积分。物理一阶迹通过 (2.5) 和 (3.3) 获取；不把未证明可积的二阶源 Cauchy 因子逐项微分到边界。

于是实际 delta_t=(sigma alpha_t)^(-1)*alpha_t 的闭端点极限满足

\[
 \boxed{\int_{\delta_t}
 J((b-z)(\bar b-w))a_\epsilon dz=0.}
\tag{3.4}
\]

它是对原物理内壁的到达结果；没有断言物理对角点属于 S。

### 3.2 两个端点半项与准确一阶积分关系

令 J_b=J((b-z)(bar b-w))，定义

\[
 Q_{z,\epsilon}=\int_{\delta_t}(\bar b-w)J'_b a_\epsilon dz,
 \quad Q_{w,\epsilon}=\int_{\delta_t}(b-z)J'_b a_\epsilon dz.
\tag{3.5}
\]

终点截面的 z 导数为 1；起点截面的 z 对 W 导数为 bar(c')/bar(tau)。由 (1.6)、(3.3)，

\[
 a_\epsilon(\sigma s_t)\frac{\bar c'}{\bar\tau}
 =-\overline{a_{\epsilon^*}(s_t)}.
\tag{3.6}
\]

因此 (2.3) 的两个物理导数为

\[
 H_{\epsilon,Z}=a_\epsilon(s_t)+Q_{z,\epsilon},\qquad
 H_{\epsilon,W}=\overline{a_{\epsilon^*}(s_t)}+Q_{w,\epsilon}.
\]

原物理内壁 Cauchy 迹是 U_{epsilon,z}=i f_epsilon/(2 tau)、U_{epsilon,w}=-i f_epsilon/(2 bar tau)。完整代入 (3.3) 得

\[
 \boxed{Q_{z,\epsilon}=-F_{\epsilon,z}(b,c),\qquad
 Q_{w,\epsilon}=-\overline{F_{\epsilon^*,z}(b,c)}.}
\tag{3.7}
\]

这些右端没有被假定为零，尤其没有调用 whole OPEN P_hist=0。第一行实际展开为

\[
 Q_{z,\epsilon}=-\mathcal X_{\epsilon,0,z}
 +\frac i2\int_t^T(c-\bar b(v))J'((b-b(v))(c-\bar b(v)))
                         f_{\epsilon,-}(v)dv
 -\frac{i\nu}{2}B_{\epsilon,z},
\tag{3.8}
\]

第二行取准确相交换共轭，i 和实际 nu 的符号随之变化。原 p、全部正则源和固定源弧均仍在 Xcal 及积分内。

对 (3.4) 沿真实内壁参数微分，两个移动端点的总项是

\[
 \tau a_\epsilon-\bar c'a_\epsilon(\sigma s_t)
 =\tau F_{\epsilon,z}+\bar\tau\overline{F_{\epsilon^*,z}}
      +\tfrac i2 f_\epsilon-\tfrac i2 f_\epsilon.
\]

评价核的内部变化由 (3.7) 给出

\[
 \tau Q_{z,\epsilon}+\bar\tau Q_{w,\epsilon}
 =-\tau F_{\epsilon,z}-\bar\tau\overline{F_{\epsilon^*,z}}.
\tag{3.9}
\]

两部分完整抵消。若删去一个实际半项，将会伪造一个 q=0 条件。本次得到的是线性 Riemann 运输的双端点计算；R004 的二次作用量常值和 Wronskian 抵消不作为新增结果。

## 4. 把 (3.4) 完整代回原源：它准确等于哪一个条件？

对任一真实内壁源 a，考虑完整 K_epsilon(s;a) 的普通 Cauchy 一形式

\[
 \theta_{K,X}=J_XK_{\epsilon,z}dz
                    -K_\epsilon(Z-z)J'_Xdw.
\tag{4.1}
\]

在实际无源片上直接微分给 d theta=-J_X(K_zw+kappa K)dz∧dw=0。这里完整 E/Ec 的 D E=J'/(2pi) 正好与 D(J log)=2J' 抵消；单独 E 或 log 不支付这个方程。

不能由片内闭合直接宣布全局路径无关。实际采用 §2 的前缀粘合：以 g=K|S、a=K_z 代入 (2.1)，u=0 是这个真实内源核的物理芽；物理路径 z(alpha) 始终不碰 a∈Gamma_-。于是

\[
 K^{\rm phys}_\epsilon(X;a)
 =K_\epsilon(A_u(W);a)
          +\int_{\Gamma_u}\theta_{K,X}.
\tag{4.2}
\]

这保留实际 ell_a 的整个运输。对原平面，普通形式

\[
 \theta_{P,X}=\lambda_\epsilon P_\epsilon J_Xdz
                    -P_\epsilon(Z-z)J'_Xdw
\tag{4.3}
\]

在整个 C² 闭合且有 entire 原函数；例如用矩形积分与闭合直接构造原函数。因此其相应 (4.2) 不含源周期。

将 (4.2) 在完整 Gamma_- 上乘原 f_epsilon 积分，按 §3.1 交换，再从平面式相减：

\[
\begin{split}
 P_\epsilon(X)-\mathcal L_\epsilon^{\rm phys}(X)
 ={}&[P_\epsilon-\mathcal L_\epsilon](A_u(W))\\
 &+\int_{\Gamma_u}\left[J_Xa_\epsilon dz
                -[P_\epsilon-\mathcal L_\epsilon](Z-z)J'_Xdw\right].
\end{split}
\tag{4.4}
\]

起点与整条路径在同一实际零分量，括号项均为零，故 (4.4) 恰为 (2.5)。到物理内壁，左端是原完整 Sq=p，故 (3.4) 精确为

\[
 P_\epsilon(b,\bar b)
 -\int_{\Gamma_-}\Phi_\epsilon(|b-a|^2,\log|b-a|^2)
                         f_{\epsilon,-}(a)ds_a=0.
\tag{4.5}
\]

这一步计算完了新接口的零值源内容。它没有把某个更强的单源乘积矩迫零。源参考若写成固定 END 的 (3.2)，所有变图整数、源弧与远弧一起进入 (4.2)；(3.3) 正是其边界导数。没有外加“无 period”前提，也没有用外壁 ii 零场替换环域 U。

## 5. 原平面反射的按路径物理内壁值

现在在 (2.1) 取原平面的反射 Cauchy 数据

\[
 g=P_\epsilon|_S,\qquad a\,dz=\eta_\epsilon P_\epsilon\,dw.
\]

从普通平面形式 (4.3) 相减，准确得到候选中的公式

\[
 \boxed{\mathcal R_{\alpha,\epsilon}P_\epsilon(X)
 =P_\epsilon(X)+\int_{\Gamma_u(Z,W)}\Xi_{\epsilon,X},
 \quad\Xi_{\epsilon,X}=P_\epsilon J_X
                 (\eta_\epsilon dw-\lambda_\epsilon dz).}
\tag{5.1}
\]

它是沿物理投影 z(alpha) 从原外壁反射芽继续的齐次 Helmholtz 芽。起始外壁上 h=U+R P 的数据仍为 (p,q_+-partial_nu p)，整个 q_+ 的原数据没有改变。

为与 A002 沿 S 的局部 Cauchy 修正精确连接，可先让两个端点沿同一 alpha 同步到 s，得到 A002 的局部芽；再保持终点 s，令起点沿 alpha^(-1)*(sigma alpha) 到 sigma s。目标沿 (z(s),w(start)) 走到物理对角。这个两端点路径与同步前缀 (1.7) 在两个端点各自的路径空间中由回走消去相接；相邻小图按 (2.4) 粘合。它指定了继续支，不假设一个 phi^{-1} 能在单图覆盖全过程。

### 5.1 不能删除的反射平面周期

普通形式 (4.3) 的 entire 闭合性不转移给 Xi。直接微分是

\[
 d\Xi_{\epsilon,X}
 =P_\epsilon\left[-2\kappa J_X
 -\{\eta_\epsilon(W-w)+\lambda_\epsilon(Z-z)\}J'_X\right]dz\wedge dw.
\tag{5.2}
\]

在 z=Z,w=W 其系数为 -2kappa P_epsilon≠0。故不能在 ambient product 内任意改路径而抹去该积分。

对另一 alpha' 到达同一 s，两个物理反射芽之差为明确的 entire Helmholtz period

\[
 \Pi_{\epsilon;\alpha',\alpha}(Z,W)
 =\oint_{\delta_{\alpha'}*\delta_\alpha^{-1}}
          P_\epsilon J_X(\eta_\epsilon dw-\lambda_\epsilon dz).
\tag{5.3}
\]

因为闭路径固定紧致，差在评价变量上 entire。没有证明此 period 恒零。它不能由 (2.6) 的原 U period 关系置零：两者被积一形式不同。

插入原完整物理外壁圈 gamma 时，sigma gamma=gamma，使 delta 中两圈按实际路径直接相消。单独的平面圈值仍准确为

\[
 \oint_\gamma\Xi_{\epsilon,X}
       =-i\int_{\Gamma_+}J_X\partial_{\nu_+}P_\epsilon ds,
\tag{5.4}
\]

其中 nu=-i tau 支付符号。没有把右边设零；只有它与相同的反射圈贡献抵消。这样完整第二壁、原 p 与真实循环都实际进入，而无紧侧假设。

在物理 X 上，sigma delta=delta^{-1}，且 sigma^*Xi_{epsilon*,X}=-overline(Xi_{epsilon,X})。所以两个按同一路径选定的物理反射相互共轭。该关系不把复杂源权重或两个 mixed 端点变成正平方。

### 5.2 原物理内壁值已支付，其值不是预设的零

由 §3 的有限尾段，(5.1) 在所选实际内壁弧有极限。设 h_alpha=U+R_alpha P，则

\[
 \boxed{g_{\epsilon,\alpha}(b):=
 h_{\alpha,\epsilon}(b,\bar b)
 =P_\epsilon(b,\bar b)+
   \int_{\delta_b}P_\epsilon(z,w)J_b
              (\eta_\epsilon dw-\lambda_\epsilon dz).}
\tag{5.5}
\]

这正是 A002 未支付的逐路径物理内壁值，现在无需同一局部 phi 逆跨全域。它只在给定实际路径及所选紧弧上成立；没有因此获得 h 的全 A 单值 H² 继续。

将 S 上完整 P_epsilon=mathcal L_epsilon 及物理内壁 (4.5) 全部代入，得到仅含原内源的实际公式

\[
\begin{split}
 g_{\epsilon,\alpha}(b)=\int_{\Gamma_-}f_{\epsilon,-}(a)
 \Big[&K_\epsilon^{\rm phys}(b,\bar b;a)\\
 &+\int_{\delta_b}K_\epsilon(s;a)J_b
       (\eta_\epsilon dw-\lambda_\epsilon dz)\Big]ds_a.
\end{split}
\tag{5.6}
\]

所有 E/Ec/log、实际源整数和远弧均保留；Fubini 范围按 §3.1。另一个容易被误当“多一行”的完整导数版本是

\[
 g_{\epsilon,\alpha}(b)=P_\epsilon(b,\bar b)
  +\int_{\Gamma_-}f_{\epsilon,-}(a)
       \int_{\delta_b}J_b(K_{\epsilon,w}dw-K_{\epsilon,z}dz)\,ds_a.
\tag{5.7}
\]

两式的差可以实算：S 上 dU=0，故

\[
 (\mathcal L_w-\eta_\epsilon P_\epsilon)dw
 -(\mathcal L_z-\lambda_\epsilon P_\epsilon)dz
 =-U_wdw+U_zdz=2a_\epsilon dz.
\]

差的积分就是 2H_delta(b,bar b)=0，由已算出的 (3.4) 消去。因而 (5.6)/(5.7) 不是两个独立限制；它们完整相容，没有删除源导数中的半项。

### 5.3 真实壁配对及还未支付的范围

例如对这个固定紧子弧 I 和固定光滑权 chi，第一相的实际配对是

\[
\begin{split}
 \int_I\chi\bar q_-g_{1,\alpha}
 ={}&\int_I\chi\bar q_-p\\
 &+\int_{\Gamma_-}q_-(a)\int_I\chi(b)\bar q_-(b)
       \int_{\delta_b}K_1(s;a)J_b(\eta dw-\lambda dz)
                          \,ds_b\,ds_a.
\end{split}
\tag{5.8}
\]

这保留原复杂密度和真实路径族；没有把第二行丢掉、定号或替换成任意密度。当前没有证明 (5.5) 或 (5.8) 为零。源面限值、端点存在、实际路径均已支付到这个程度。

如果将来另付沿整物理 A 的单值 H² 继续并覆盖整内壁，则完整两壁 Green 式要求

\[
 \int_{\Gamma_-}g_{1,\alpha}\bar q_-ds
       =-\overline{F(d)}\ne0,
\tag{5.9}
\]

外壁迹为原 p、内环域法向为 -nu_-。这是 A001/A002 已有的完整预算；本稿不把它的条件全局使用写成已经具备。当前逐路径构造没有给覆盖/单值/H²，也没有使 (5.9) 的内壁迹为零。通过整个测试或固定物理圈的返回消去部分 period，也不支付其余路径。

## 6. 与旧作用量及主控实际单源矩的准确关系

R004 MIXED_ACTION_FULL_SOURCE 已计算二次流形式 U dU#-U# dU 的完整源作用量及自动端点抵消。其常值、原平面仿射项、源双积分不在本稿重新申报。本稿新增接口是 (2.5) 的**移动双端点物理芽识别**及 (3.7)/(5.5) 的实际内壁值；不是靠旧作用量常值完成这一步。

主控实际 oval 计算用固定 k 的完整核及 g_N=chi exp(iNs)，得到 N² 加权单源矩趋向 -int q_+|chi|²/4。全文证明中的主核 1/(2N)、正则余项 O(N^-2)、两壁分离给内项快速衰减，均有其明确范围；它仍未作独立源排除验收。本稿 (4.5) 是线性完整源身份，(5.6) 是带实际路径的原源反射值。乘两个这样的身份仍有两个独立源变量，未推出主控的单源矩为零。没有把 B002 的双核体项、源弧整数二次项或共端点三重抵消省略。

R004 的特征面反检查也仍有效：本文只在已支付非退化 collar 上取两个端点极限，不从任意光滑单侧迹推出跨特征源面继续。原 R005 C 与 R008 的所有限定范围不变；没有改变原 mu。

## 7. 结果、失败式与下一可执行量

| 对象 | 本次确已支付 | 准确停点 |
|---|---|---|
| delta 的两个逆端点 | 原 sigma 给实际起点，有限前缀粘合给原物理 U 芽 (2.5) | 不需要同一局部逆覆盖全域；不等于全局反射函数存在 |
| 实际内壁到达 | 有限路径端点极限、全源 Fubini、零迹及一阶迹 (3.4)–(3.8) | 完整原源代入恰为原 Sq=p；两个半项与核变化完整抵消 |
| 原平面反射物理值 | 按路径的 g_alpha，完整公式 (5.5)–(5.8) | 其值未被迫零；不同路径有明确 period (5.3) |
| 两壁全局相容 | 完整 q_+ 起始数据、真实外壁圈消去与原源实现均进入 | h 的全环域覆盖/单值/H² 及新的源不相容未付 |

**唯一第一开放箭头：原固定单位平面、两张完整真实壁源及同一 S 的反射双端点关联，对 (5.5)–(5.8) 的实际内壁反射值和 (5.3) 的路径周期给出超出已算自动源关系的限制，从而排除原有限层 Delta 非零 collar。**

若继续本入口，下一项明确计算对象是 g_alpha 的路径差 Pi 及其与真实内壁 q_- 的配对，而不是再次寻找 phi^{-1}(bar b) 或重算曲率项。必须先给实际覆盖/比较路径，才能把局部 (5.8) 合成整壁；若结果只有条件式 (5.9)，则仍未产生排除。当前没有这样的新限制，不能把已付局部接口自动晋为 I/S。

T/S/I：未达成；D：完成本文实际运输、源面极限与完整源抵消。M、一般 N2、原题未证明；X2 未覆盖；无实际类排除。Delta=0、非正规、corner 和无穷类没有因本稿获得新结论。条件原 mu 正下界保持，不因到达物理边界而归零。

## 8. 复现与执行限制

先按 READ_LEDGER_003 的精确 hash/覆盖范围取正文；核对 (1.7) 的端点，再用 (2.4) 的两个真实尾段粘合，而非用闭性抹去全局圈。对 (3.7) 分别保留终点 a=F_z+i f/(2tau) 和反射起点 -bar(a_other)。将 (4.2) 对完整实际源积分检查 (4.4)/(4.5)；再独立微分 (5.2)，最后计算 (5.6)/(5.7) 的差为 2H。所有物理/源面与整体范围均在文中给定。

这是作者自检，非全新非作者首报、Rethlas 或 Lean 认证。没有外部未读定理导入，没有新物理实验、自由 q、参数拟合或数值物理证书。没有启动模型、子 agent、验证器，没有操作 Goal/Git/服务/权限；未重试 native memory/search，未补 R008 记录。所有 001/002 与冻结首报保留原字节；仅新增 003 数学文件。当前返回只结束本子回合，不结束 R009。
