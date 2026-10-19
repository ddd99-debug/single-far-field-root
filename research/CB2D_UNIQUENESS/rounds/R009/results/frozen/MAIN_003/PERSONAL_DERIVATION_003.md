# R009 MAIN003 — 反射双端点的物理芽粘合及完整源迹

2026-10-19，第三次聚焦子回合。原 main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf；problem cb2d/CB2D-R001-20261016；activation CB2D-R009-20261019T044601Z-54288054。RH_MODE=RETHLAS_ONLY，requested gpt-6-astra/ultra，后端权重 UNKNOWN。原 HARD_END=2026-10-19T10:46:01.745453Z 不变。

**CHECKPOINT；D / AUTHOR_RESEARCH。** 下文付清候选 delta 在一条有限、非临界、实际路径上的物理芽连接，并计算其原内壁值、两相正常跳跃与路径缺陷。没有排除任何实际领圈，不声称 I/S/T。001/002 不改；本次不是整轮终止或独立审查。

## 0. 原对象、准确假设与跨稿差分

假设原严格嵌套等数据对存在。记真实环域 A=D_+\setminus cl(D_-)，原内场 U=p+s，两个实际相 u_1=U、u_2=U#，物理对角上才有 u_2=bar U。两完整壁均为 U 的零壁；f_{1,j}=q_j，f_{2,j}=bar q_j，q_- 与 q_+ 不相等。材料法向 nu=-i tau，环域内壁法向为 -nu_-。原固定
\[
 \kappa=k^2/4,\quad \lambda={ik\over2}(d_1-id_2),\quad
 \eta={ik\over2}(d_1+id_2),\quad\lambda\eta=-\kappa,
 \quad P_\epsilon=e^{\lambda_\epsilon z+\eta_\epsilon w},
\quad(\lambda_2,\eta_2)=(-\lambda,-\eta).
\tag{0.1}
\]
整个 J、E_1、E_2=E_1-iJ/2 及 Phi_epsilon=E_epsilon-J ell/(4pi) 按原规范保留。

S 是原外壁物理零芽的连通正规化，R、原 disk 覆盖及 mu 不变。sigma 是其交换共轭反射，sigma(s0)=s0 于原外壁物理卵形，
\[
 (z,w)(\sigma s)=(\bar w,\bar z)(s),\qquad R(\sigma s)=\bar R(s).
\tag{0.2}
\]
本稿先取 S 内一条有限分段光滑路径 alpha:s0→s，避开 dz、dw 的离散零点；不填充 S、不要求坐标 proper。对已实现的 Delta非零 collar，最后取其可缩小的非临界子弧，并用 R007 B002 的**准确**局部继续范围付清端点附近的图、两相及源密度延拓。这是条件子类，不从正测 E 取开弧，不宣称一般奇异端可用。非恒定的 w 不会在一个已延拓开图恒定；其孤立临界点可避开，但不由此作全局覆盖声明。

新读三包逐个核验 31+29+31 个文件，四个历史原件亦匹配。数学正文全文读取范围见账本；清单核验不算读完清单所有正文。

| 固定对象 | 此次重核后的准确用途 |
|---|---|
| A002，ff66505a4bb1db22d7f806fb8f9a498123b631a667e17cbdf34595b08b10f253 | 已给非局部 Cauchy 公式、整个路径测试、实际反射/曲率/薄管强迫；这些不是待执行计划。其 §4.1 没有支付物理内壁第二逆端点。 |
| B002，5b7719d3ee8f3196e84d2540a1c7c45c0ab4b9eba10967322d3bac2ed4411fcd | 真实 sigma、两相整数、两点乘积、二次源弧修正和共端点三重抵消；不把它们简化成无缺陷正量。 |
| C 首报 e77cc1cef833aa4a5dad73699836981c00434b4648115dc7eff5c8d6ec6d4095 及 SCOPE_NOTE | 仅 A001 的限定 D 级非作者检查。合法 ii 参考保证源值等于 p 是充分条件，不是排他 iff。C 重建 §9 是新作者补充，不继承独立认可。 |
| MAIN002 与 ACTUAL_OVAL_COVARIANCE_002 | 双源 tensor 差为零不迫单源矩为零；固定 k 的准确极限 -1/4 int q_+ |chi|² 全文重核，仍作者级 D。 |
| R004 完整混合作用量及反射诊断 | 两相作用量的常值和移动端点取消、曲率强迫、特征面边界障碍均是旧计算。本稿不重新登记。 |

本次不同输入是：在同一 S 上同时使用 s 和 sigma(s) 作**两个不同局部逆截面**，而不是强迫一个 phi^{-1} 跨全程。下面亲自支付其 PDE 和物理芽；没有把 coordinator 提案当结论。

## 1. 两端 Riemann 积分：PDE 包括全部移动端点

用 X=(Z,W) 表示场变量，t∈S 的坐标为 (z_t,w_t)。令
\[
 J_X(t)=J((Z-z_t)(W-w_t)),\qquad a_\epsilon(t)=(u_\epsilon)_z(t).
\]
a 是原全源场在原 lift 上的导数，不是自由 Cauchy 数据。选终端截面 v(Z) 近 s，z(v)=Z；初端截面 u(W) 近 sigma(s)，w(u)=W。dw 在 sigma(s) 非零由 dz(s) 非零保证。两截面不必在同一个图。

按 travel order 定义
\[
 \delta_s=(\sigma\alpha)^{-1}*\alpha:\sigma(s)\to s.
\tag{1.1}
\]
在两个端点小盘内变动路径，固定中间有限路径的同伦类。对任意 S 上全纯一形式 omega（与 X 无关），置
\[
 I_\omega(X)=\int_{u(W)}^{v(Z)}J_X(t)\,\omega(t).
\tag{1.2}
\]
在有限路径的紧邻域，J 的整级数一致收敛；局部积分原函数与固定中段说明 I 全纯。写 omega(v)=c_v(Z)dZ、omega(u)=c_u(W)dW，直接 Leibniz 得
\[
 (I_\omega)_Z=c_v(Z)+\int_\delta(W-w_t)J'_X\,\omega,
\quad
 (I_\omega)_W=-c_u(W)+\int_\delta(Z-z_t)J'_X\,\omega.
\tag{1.3}
\]
混合微分时第一式的 c_v 与 W 无关，初端积分项含 W-w(u)=0；第二式的末端项同理含 Z-z(v)=0。故
\[
 (I_\omega)_{ZW}
 =\int_\delta[J'_X+(Z-z_t)(W-w_t)J''_X]\omega
 =-\kappa I_\omega.                                      \tag{1.4}
\]
这里不是“端点全为零”：一阶端点 c_v,-c_u 完整存在，只有混合微分的指定两个因子为零。若两端不满足各自坐标条件，此证明不能使用。

特别
\[
 H_{\alpha,\epsilon}(X)=I_{a_\epsilon dz}(X)
\tag{1.5}
\]
是端点邻域的真齐次 Helmholtz 函数。

## 2. 沿物理 z(alpha) 的芽粘合确实可以付清

这一步区别于“有两个端点，所以是物理场”的未证推断。

令 alpha_r 是 alpha 到参数 r 的初段，s_r=alpha(r)，
\[
 X_r=(z(s_r),\overline{z(s_r)}),\qquad
 \delta_r=(\sigma\alpha_r)^{-1}*\alpha_r.
\]
因为 z(s_r)∈G_-，X_r 始终是**原内场真实外域**的物理点；可以穿过 Gamma_+，原内场仍光滑。每个 r 的 (1.2) 在 X_r 邻域定义。

在 r=0 附近，两个逆截面来自同一个原外壁解析零芽。零长度 Cauchy 公式给 H=0 于该复化壁，H_Z=a_epsilon；其唯一性由 A002 (2.3) 的 Taylor 递推直接重证：在 v=w-phi(z) 中，零值与零 z-Cauchy 导数使系数 h0=h1=0，
\[
 (n+1)h'_{n+1}-\phi'(n+2)(n+1)h_{n+2}+\kappa h_n=0
\]
迫全部系数零。候选本已全纯，无形式级数收敛漏洞。因此初始 H 是原 u_epsilon 芽。

相邻 r 的路径中段与端段仅作小同伦；J_X a dz 是 S 上的全纯一形式，局部 Cauchy 定理使积分在重叠场邻域相等。紧路径可用有限这样的邻域链。另一方面原 u_epsilon 在每个物理 X_r 有全纯复化芽，邻接物理开片使这些原芽相等。由初始相等、重叠身份定理逐段归纳，
\[
 \boxed{\quad H_{\alpha,\epsilon}(Z,W)
       =u_\epsilon^{\mathrm{phys}}(Z,W)
 \quad\hbox{在 }(z(s),\bar z(s))\hbox{ 的一个邻域。}\quad} \tag{2.1}
\]
这没有为任意物理路径构造 S 的提升，只证明已经给出的有限 alpha；没有从该局部命题得到覆盖或全 annulus H²。

如 alpha 终段趋于一个已付 regular collar 点 s_b=(b,c)，R007 B002 的两相/图延拓在 s_b 和 sigma(s_b) 给有限端点图。最后一小段可取横向源弧的非切向靠近。相同构造延至物理 (b,bar b)，与原外侧物理芽相等，从而
\[
 \int_{\delta_b}J_{(b,\bar b)}a_\epsilon dz=0.             \tag{2.2}
\]
本式不等于把实际到达点 s_b 认作物理角点；两个不同端点经积分连接后才评价物理场。S、mu 没有扩域替换。

## 3. 实际源端点与原法向：两个跳跃均保留

当前固定 END 图中
\[
 F_{\epsilon,t}=\mathcal X_{\epsilon,0}
 -\frac i2\int_t^T J((z-b(r))(w-\bar b(r)))f_{\epsilon,-}(r)dr
 +\frac{i\nu}{2}B_{\epsilon,-},\qquad
 F_{\epsilon,t}(b(t),c(t))=0,
\tag{3.1}
\]
且在到达边界
\[
 a_\epsilon=F_{\epsilon,t,z}+\frac{i f_{\epsilon,-}}{2\tau},
 \qquad (u_\epsilon)_w=F_{\epsilon,t,w},
 \qquad a_\epsilon+\phi'(b)(u_\epsilon)_w=0.              \tag{3.2}
\]
T 固定，nu 为同两相的实际整数。完整 Xcal 含 p/p^{-1}、E/Ec、源 log 与全部远弧。

记 epsilon* 为另一相。交换共轭在真正反射点给
\[
 a_\epsilon(\sigma s)=\overline{(u_{\epsilon^*})_w(s)}
             =-\frac{\overline{a_{\epsilon^*}(s)}}{\overline{\phi'(z(s))}},
\quad
 {dz(u(W))\over dW}\bigg|_{W=\bar b}=\overline{\phi'(b)}.
\tag{3.3}
\]
因此 (1.3) 的**初端负号**不能省去：
\[
 H_{\epsilon,Z}=a_\epsilon(s_b)+
       \int_{\delta_b}a_\epsilon(W-w_t)J'_X dz_t,
\quad
 H_{\epsilon,W}=\overline{a_{\epsilon^*}(s_b)}+
       \int_{\delta_b}a_\epsilon(Z-z_t)J'_X dz_t.
\tag{3.4}
\]
在物理内壁，原 U 的零切向导数与材料法向给
\[
 (u_\epsilon)_Z={i f_{\epsilon,-}\over2\tau},\qquad
 (u_\epsilon)_W={-i f_{\epsilon,-}\over2\bar\tau}.
\]
结合 (2.1)、(3.2)，得到完整的两个残余式
\[
 \boxed{F_{\epsilon,t,z}+
       \int_{\delta_b}a_\epsilon(W-w_t)J'_X dz_t=0,}
\]
\[
 \boxed{\overline{F_{\epsilon^*,t,z}}+
       \int_{\delta_b}a_\epsilon(Z-z_t)J'_X dz_t=0.}       \tag{3.5}
\]
注意 bar f_{\epsilon*}=f_epsilon，但 mixed 点的 a2 不是 bar a1。

沿内壁全导数的两个端项为
\[
 \tau a_\epsilon+\bar\tau\overline{a_{\epsilon^*}}
 =\tau F_{\epsilon,t,z}+
      \bar\tau\overline{F_{\epsilon^*,t,z}}
      +\frac{i f_{\epsilon,-}}2-\frac{i f_{\epsilon,-}}2.
\tag{3.6}
\]
后两个原源项相消；在分别计算正常导数时却正好留下原 q。故“积分物理迹为零 ⇒ a=F_z ⇒ q=0”的第一步错误。新连接没有给原 q 额外零条件；(3.5) 是已有物理 Cauchy 数据的完整积分形式。

### 3.1 源展开、合法 Fubini 和参考

在原 Omega 的每个匹配图
\[
 a_\epsilon=\lambda_\epsilon P_\epsilon
 -\int_{\Gamma_-}\left[
 (w-\bar a)E_\epsilon'(t_a)
 -{(w-\bar a)J'(t_a)\ell_a+J(t_a)/(z-a)\over4\pi}
 \right]f_{\epsilon,-}(a)ds_a.                           \tag{3.7}
\]
ell_a=R+l_a(z)+l_a^*(w)，不将整个 log 只写成末端 nu。将 (3.7) 代入 (2.2) 得实际、全源、两相关系
\[
 0=\lambda_\epsilon\int_{\delta_b}P_\epsilon J_X dz
 -\int_{\Gamma_-}f_{\epsilon,-}(a)
       \int_{\delta_b}J_X\,\partial_z\Phi_\epsilon(t_a,\ell_a)dz\,ds_a.
\tag{3.8}
\]
每个内层核沿实际 delta 继续，末端及初端都有原历史。

先截去两端 epsilon 段，紧路径与原内壁分离，Fubini 直接合法。横向靠近最后源面时 Cauchy 因子的源绝对积分为 O(1+|log epsilon|)，log 项源绝对积分有界；反射端同样或更弱。有限受控路径的 epsilon 积分可积，故此**固定路径**极限合法。未证明所有到达的统一常数或对原 mu 的可积性。

正 deck ell→ell+2pi i 使原场增 iB_f/2。重叠固定 END 图改变部分弧 C_f 时，Xcal 参考增 iC_f/2 并同步改变 nu，正如固定切点勘误 E8–E10；a 的源弧微分与参考微分相消。(3.7) 是同一实际 a，(3.1) 只是其边界表示，不能在中途重选整数。反射参考若 L^sigma=bar L+2pi i m，则 nu^sigma=-nu-m；两相同规。

第二张完整壁真实进入初始数据
\[
 a_\epsilon dz\big|_{\Gamma_+}=\frac i2f_{\epsilon,+}ds.   \tag{3.9}
\]
在共同外域复开片也有 (3.7) 的完整 q_+ 表示。沿 alpha 跨外源面后，只能写
\(I_{+,\epsilon}^{cont}=I_{+,\epsilon}^{ref}+\mathcal H_{+,\epsilon}^{path}\)，
并保留
\[
 a_\epsilon=\lambda_\epsilon P_\epsilon
       -\partial_z I_{+,\epsilon}^{ref}
       -\partial_z\mathcal H_{+,\epsilon}^{path}.          \tag{3.10}
\]
Hpath 是该继续与所选完整参考的差，包含实际源弧、END、整连接；没有证明其为零或一个可随意删去的全壁整数。若把 (3.10) 代入 (3.8)，额外项正是
\(-\int_{\delta_b}J_X\partial_z\mathcal H_+^{path}dz\)。
本稿不声称已经为每条 alpha 的所有外源碰撞构造统一参考割线图。物理外壁的零延拓分支从未替代真实环域 U。

## 4. 原平面的校正：具体物理内壁值现在可写出

定义路径一形式
\[
 \beta_\epsilon(X;t)=P_\epsilon(z_t,w_t)J_X(t)
                       (\eta_\epsilon dw_t-\lambda_\epsilon dz_t).
\tag{4.1}
\]
(1.2)–(1.4) 直接说明其双端积分满足 Helmholtz。准确校正为
\[
 \boxed{\mathcal R_\alpha P_\epsilon(X)
       =P_\epsilon(X)+\int_{\delta_\alpha(X)}\beta_\epsilon(X;t).}
\tag{4.2}
\]
不是单点 Schwarz 反射；不是新物理入射。

为核对 Cauchy 值及常数，普通平面的形式为
\[
 \theta_\epsilon=P_\epsilon
 [\lambda_\epsilon J_X dz_t-(Z-z_t)J'_X dw_t].
\]
直接算
\[
 \partial_{z_t}[-P_\epsilon(Z-z_t)J'_X]
 =-\lambda_\epsilon P_\epsilon(Z-z_t)J'_X-\kappa P_\epsilon J_X
 =\partial_{w_t}[\lambda_\epsilon P_\epsilon J_X].
\]
所以 theta 在整个 C² 闭且有整原函数：例如沿矩形先水平后竖直积分，微分验证其微分为 theta。由初端 w=W、末端 z=Z，
\[
 P_\epsilon(u(W))+\int_\delta\theta_\epsilon=P_\epsilon(Z,W).
\tag{4.3}
\]
反射平面的 Cauchy 数据是沿零图 g=P_epsilon、a dz=eta_epsilon P_epsilon dw。其一般 Cauchy 积分减 (4.3)，正好给 (4.2)，没有遗漏初端 P(u)。

在初始外壁，R P 的值为 P，z 导数为 eta phi' P；法向导数为 -partial_nu P。因此
\[
 h_{\alpha,\epsilon}=u_\epsilon^{phys}+\mathcal R_\alpha P_\epsilon
\]
确是 A002 非局部修正的同一芽，沿 z(alpha) 继续到当前物理端点。原内壁局部迹为
\[
 \boxed{g_{\epsilon,\alpha}(b)
 =P_\epsilon(b,\bar b)+
       I_{\epsilon,\alpha}(b),\quad
 I_{\epsilon,\alpha}(b)=
 \int_{\delta_b}P_\epsilon(t)J_{(b,\bar b)}(t)
                    (\eta_\epsilon dw_t-\lambda_\epsilon dz_t).}
\tag{4.4}
\]
这支付的是 A002 未给出的**分支性、局部物理值**，不是 g=0。两相满足 g_2=bar g_1 于物理点：sigma delta=delta^{-1}，同时 sigma 拉回 beta_2 等于 -bar beta_1（评价点也交换共轭）；两个负号相消。没有把单个 mixed 点作同点共轭。

如需法向迹，所有移动端点仍显式存在。写终端 w=phi(Z)、初端 z=psi(W)，则
\[
 (\mathcal RP_\epsilon)_Z
 =\lambda_\epsilon P_\epsilon(X)
  +P_\epsilon(v)(\eta_\epsilon\phi'-\lambda_\epsilon)
  +\int_\delta P_\epsilon(t)(W-w_t)J'_X
                  (\eta_\epsilon dw_t-\lambda_\epsilon dz_t),
\]
\[
 (\mathcal RP_\epsilon)_W
 =\eta_\epsilon P_\epsilon(X)
  -P_\epsilon(u)(\eta_\epsilon-\lambda_\epsilon\psi')
  +\int_\delta P_\epsilon(t)(Z-z_t)J'_X
                  (\eta_\epsilon dw_t-\lambda_\epsilon dz_t). \tag{4.5}
\]
这里不对 J 的零点作除法。法向为 -i tau times 第一式 +i bar tau times 第二式，partial_nu h=f_epsilon,-+partial_nu RP。没有一个端点项已被原零图消去。

## 5. 真正的路径改变：原场与平面校正不能混同

对两条同基点、同末点的实际路径 alpha1,alpha2，令 beta_loop=alpha1*alpha2^{-1}。积分差是 beta_loop-sigma(beta_loop) 的整周期。于是
\[
 \Delta H_\epsilon(X)=
 \oint_{\beta_{\rm loop}-\sigma\beta_{\rm loop}}
                       J_X a_\epsilon dz=0.             \tag{5.1}
\]
理由不是“全纯1形式周期零”：两次 (2.1) 都等于同一原物理场芽，所以差在物理点复邻域为零；固定紧循环积分是整个 X 函数，身份原理给全 X 为零。不同末根的比较不是此闭圈，须保留端点弧，不能用 (5.1)。

平面校正则有未付周期
\[
 \boxed{\mathcal M_{\epsilon,\beta}(X)=
   \oint_{\beta-\sigma\beta}
      P_\epsilon J_X(\eta_\epsilon dw-\lambda_\epsilon dz).}
\tag{5.2}
\]
theta 的整原函数不适用于 beta_epsilon；后者的 ambient 微分为
\[
 d_t\beta_\epsilon
 =P_\epsilon[-2\kappa J_X
 -\eta_\epsilon(W-w_t)J'_X-\lambda_\epsilon(Z-z_t)J'_X]\,
                         dz_t\wedge dw_t,               \tag{5.3}
\]
一般非零。拉回 S 是闭1形式，但不支付周期为零。此处没有删掉 ambient 强迫，也没有构造紧填充域。

(5.2) 不是自由非物理状态的反配置。用原完整源及 d(u_epsilon|S)=0，在同一实际 S 上逐项得到
\[
 P_\epsilon(\eta_\epsilon dw-\lambda_\epsilon dz)
 =-2a_\epsilon dz
 +\int_{\Gamma_-} f_{\epsilon,-}(a)
       [\partial_w\Phi_\epsilon\,dw-\partial_z\Phi_\epsilon\,dz]ds_a.
\tag{5.4}
\]
(5.1) 因而给其**原源实现**
\[
 \mathcal M_{\epsilon,\beta}(X)=
 \int_{\Gamma_-}f_{\epsilon,-}(a)
   \oint_{\beta-\sigma\beta}J_X
     [\partial_w\Phi_\epsilon\,dw-\partial_z\Phi_\epsilon\,dz]ds_a.
\tag{5.5}
\]
紧的实际循环使 Fubini 合法；全 E/Ec/log 和规范 lift 一项未删。(5.5) 没有给零值或正性。用外源替换时还须保留 (3.10) 的相应
\(\oint J_X[(\mathcal H_+^{path})_w dw-(\mathcal H_+^{path})_z dz]\)。

对已知真实外壁圈 gamma，sigma gamma=gamma（逐点，不反转其行走参数），故 (5.2) 为零。但单个原场周期
\[
 \oint_\gamma J_X a_\epsilon dz
 =\frac i2\int_{\Gamma_+}J_X f_{\epsilon,+}ds
 =\frac i2 B_{\epsilon,+}(X)=\frac i2B_{\epsilon,-}(X)      \tag{5.6}
\]
一般不为零。把 gamma 当可填充圈会漏掉这项。其它实际闭圈未被 gamma 生成的结论没有证明；更没有给所有物理路径的 S 提升或全物理 annulus 覆盖。原 R 有界不能补这些前提。

## 6. 立即检验内壁值与原两相强迫：残余没有消失

若额外付清 h 在整个真实 A 单值 H²，才可对完整两壁使用无切口 Green。对 b=1,2、epsilon=1,2，
\[
 \int_{\Gamma_-} f_{b,-}g_{\epsilon,\alpha}ds
 =\int_{\Gamma_+}f_{b,+}P_\epsilon ds
 =:C_{b\epsilon}.                                       \tag{6.1}
\]
完整矩阵（行 b，列 epsilon）为
\[
 (C_{b\epsilon})=
 \begin{pmatrix}-F(-d)&-F(d)\\
                -\overline{F(d)}&-\overline{F(-d)}
 \end{pmatrix}.                                         \tag{6.2}
\]
F(-d) 是同一原入射列的观察值；没有第二次物理照明。由原规范 Im F(d)=||F||²/(8pi)>0，两个前向配对不为零。

因为 P_epsilon 本身是整 Helmholtz 解，两真实壁已有
\(\int_- f_bP_\epsilon=\int_+ f_bP_\epsilon\)。故代入 (4.4) 后 (6.1) 仅变成
\[
 \int_{\Gamma_-}f_{b,-}I_{\epsilon,\alpha}ds=0.            \tag{6.3}
\]
不是 g_epsilon=0，也不是 C=0。这个源迹修正可以与原实际两相正交，而完整 g 仍承担非零前向预算。没有符号、模平方或独立估计使 (6.3) 不可能。若声称全 inner trace 为零，(6.1) 才会矛盾；该声称没有由 (2.2)（U 的迹）推出。

当前只付一个路径管及局部内壁弧。不能先使用 (6.1) 为全局事实。合法替代是取该物理管域 Omega_alpha（有限开集链的局部支），在其边界保留物理壁段及人工侧面；逐相完整式为
\[
 0=\int_{\partial\Omega_\alpha}
       (u_b\partial_n h_\epsilon-h_\epsilon\partial_nu_b)ds.
\tag{6.4}
\]
人工侧面的 h、partial_n h 由 (4.2),(4.5) 给定，不为零。若用分片选择支覆盖更大域，还增加所有周期切口
\[
 \mathcal J_b(h)=\sum_e\int_e
      \{u_b[\partial_{n_e}h]-[h]\partial_{n_e}u_b\}ds,
\]
其中同末点换路 [h]=M_e 按 (5.2)/(5.5)，不同末根另含开端点弧。若在实际奇性处截洞，保留
\(\mathcal E_b=\sum\int_{hole}(u_b\partial_n h-h\partial_nu_b)\)；
本稿不证明所有这些洞极限存在。准确全域预算若可定义为
\[
 \int_-f_b h-\int_+f_b h
 =\int_A u_b Lh+\mathcal J_b(h)-\mathcal E_b(h).           \tag{6.5}
\]
已付路径管内 Lh=0；为零延拓/截断加入 chi 时，则保留
\(L(\chi h)=2\nabla\chi\cdot\nabla h+(\Delta\chi)h\)。
这不是再做 A 的薄管试验；这里明确指出新实际 h 缺少全覆盖时的未抵消项。不能把管内齐次性和全壁零迹从两个不同对象拼接。

原共振空间仍是完整 ker(-Delta_A^D-k²)。没有逆算子，没有只保留 U 一模或简单谱。对于每个核 e，合法全域 h 还须满足全壁 h∂n bar e 的相容式；没有由(4.2)自动把所有这些残余置零。

## 7. 结果、第一失败行与单一决定

准确新增是 (2.1) 的有限实际路径物理芽粘合、(3.4)–(3.8) 的双端原源正常数据、(4.4) 的分支性内壁值，以及 (5.5) 的完整实际源周期。它们实质支付了候选的一个域连接，但**不**是原源不相容或质量估计，故保持 D。

这与旧 R004 两相作用量不同：旧量为 alpha(U,U#) 的 primitive 常值；这里使用场变量依赖的 Riemann J 与不同坐标端点，所得物理芽由实际路径归纳识别。不过一旦识别为原场，(2.2)/(3.5) 正常重现原 Cauchy 数据，不能再次计为独立排除。曲率链式法则及其非局部修正已由 A002 完成，本稿不重复声称为新路线。

**第一明确失败推断：**从已付 \(H_{\alpha,\epsilon}|_{\Gamma_-}=0\) 推
\(h_{\alpha,\epsilon}|_{\Gamma_-}=0\)。两者差是完整原平面反射
\(P_\epsilon+I_{\epsilon,\alpha}\)，精确给在 (4.4)，未被任何两相零式消去。
后续还独立欠全覆盖、同根/同芽粘合及 (5.5) 周期控制；不把这些欠项假设为已付。

唯一目标第一开放箭头：
**原固定单位平面、两完整实际源及同 S 关联，迫使已实现有限层 Delta非零 mixed collar 的明确迹/周期残余不相容，因而排除该实际类。**

单一数学决定：**本次 delta 接口在“据此获得源排除”的主张上有界冻结为 D，保留已付的分支连接；不再重复其 Cauchy 微分、Green 改写或把 h 擅升为全域分离函数。** 理由是新物理内壁值已实际算出且不为已证零值，完整源周期仍为 (5.5)，即使赠予全域继续也只得到相容的 (6.3)。这不是因为某角色返回、时间或额度。此子回合返回不关闭 R009；其它实际新稿若付清一个不同的明确残余，需按其原件另行合流，不能预判。

| 原对象/层级 | 本次状态 |
|---|---|
| 有限层 Delta非零 collar | 路径性物理连接及局部迹已算；未排除，原条件正 mu 下界不变 |
| 有限层奇异/非正规 mixed | 未新增一般继续或排除；whole OPEN 前提不变 |
| finite-base/high-layer、corner、坐标无穷 | 仅保留旧准确范围，未新增尾或普通质量结论 |
| R005 C | 同 q、同 S、原 mu 的条件正 Mixed，旧 scoped AUDIT_FINDING_ONLY；未新审十九前件 |
| I / S / T | 本稿均未取得 |
| M / 一般 N2 / 原 CB2D | UNPROVED |
| X2 | NOT_COVERED；隐藏流体两场不识别 |
| 本文新证明、重算与修补 | AUTHOR_RESEARCH；无新非作者验收、Rethlas 或 Lean 认证 |

## 8. 依赖、复现与执行

先核原题及实际冻结哈希，再读 A002/B002/C 首报与 scope note。按 (1.3) 保留两个移动端点；用实际路径前缀而非抽象根覆盖验证 (2.1)；按 sigma 的交换两相算 (3.3)；固定 END 检查 (3.6) 的两个相反原密度项。对 theta 与 beta 分别算 ambient 外微分，不混淆其闭性；最后分别检查局部管 (6.4) 与附加全域前提下的 (6.1)。全部计算是解析证明，没有数值散射或辅助物理实验。

R007 B002 及其准确 R1 依相同哈希、已有全文读取账本复用；本次另重看边界端点及 §§5.4–6。R002 S/log、完整源、R001 常数按 MAIN002 全文读取证据复用。R005 C 不重新接受其全部链。C 的首报只检查 A001，不覆盖 A002/B002/MAIN002 或本文；其 C9 仍是检查者作者补充。

使用工作区 direct-proving、identify-key-failures 流程；未引入新的外部黑箱定理。按当前明确限制没有重试 memory_init/search、未调用另一模型、子 agent 或验证器，没有 Goal/Git/服务/权限操作。数学文件不冒充 native memory。初次合并工具输出截断已单独补读 B 的后半正文及 C 的完整重建；读取账本按实际范围记录。
