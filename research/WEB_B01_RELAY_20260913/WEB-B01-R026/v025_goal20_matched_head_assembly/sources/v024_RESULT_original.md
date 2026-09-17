# WEB-B01-R026 / v024_goal20_same_phase_fredholm
# GOAL20 第11轮：实际下降端点的同相位完整导数、整圈主符号认证与有限指数

日期：2026-09-16。
CAMPAIGN_ID=WEB-B01-GOAL20-20260915；CAMPAIGN_ROUND=11/20。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT。
INDEPENDENT_AUDIT=NOT_RUN；LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
INPUT_REMOTE_HEAD=1362f50855041b9506a5b96a18ef6ee3ddfebb15。
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED。

## 0. 本次实际结论及其边界

接续第10轮的明确断点：不再将强重建 X_1.0033 与弱输出 X_1.0003 拼成固定空间 Newton 逆。
本稿仍使用第9轮同一个真实下降端点 P_*，不重新拟合几何、源、场或旧根，不把该端点当作零点。
其完整外迹已严格非零；本轮没有更换这个物理对象，也没有第二个下降步。

本稿在该点已经合法的同一个 K 相位圈上，得到以下**实际而非待验前件**：

1. 认证同一真场的内壁径向导数。新增弱奇核恒等式控制完整层势校正的内边界导数，
   无需假定此前未认证的内正常导数误差，也没有丢掉无限出射响应。
2. 在两张实际相位圈上计算完整当前几何导数的 Toeplitz 主符号，**包含非零残差的移动输出项**。
3. 512位向外区间与全圈解析界给：归一主括号最小模 >499.7，完整主符号最小模 >.38，绕数恰为3。
4. 当前径向几何导数的同相位 Hardy 实现 Fredholm，实指数为 -3；去掉输出常数后加原三个实源参数
   和原物理幅度行，完整实现的指数为0。所有真实低模式及辐射紧余项都保留。

**没有认证完整导数可逆。** 主符号的 .38 下界不是完整算子的下界；有限维核/余核、实际相容矩阵
仍可能存在。本稿也没有在临界 Hardy 空间的整球上证明非线性映射的同宽可微性或 Newton 收缩。
所得是实际物理导数从解析稠密方向到匹配 Hardy 空间的有界 Fredholm 实现，不是新的 F=0 图。
原全部 c_fin=0、原源和纯平面波终点保持未完成。

## 1. 精确物理对象、前件和域

采用 y=kX、r=|y|、mu=d·y/r，原 k,d 不变。沿用已固定的

    b-a=2pi，q=a/b，s0=-a^-2，alpha=-1/(ab)<0，beta=phi3'(b)>0，v=1/10，
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a)，H_l=j_l+i y_l，
    a_inc=-iH0(a)j0(r)，b_inc=-iH3(a)j3(r)P3(mu)，
    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu)。                       (1.1)

端点是旧无限秩一步定义的同一个

    R_-=R^c+k，u=u^c+du，z=z^c+dx+i dy，(R_--a)_36=10^-6。        (1.2)

完整 k 和三个源增量不是区间中点；本稿在包围它们的原区间上作估计。内外壁几何、严格间隙、
实际出射性及整个内迹零继承第8--10轮原证明/证书，不由本次有限浮点模型决定。

同一个端点总场表示为

    Uhat=phi0+c phi3 P3+z exp(i r mu)
                     +sum_(n<512) w_n H_n(r)/H_n(a) P_n(mu)，
    c=u+i v，w_n=a_n+c b_n+z p_n+V_n+Q_n，
    U=Uhat-W，W=E r_-，r_-=Uhat|Gamma_-。                        (1.3)

a_n,b_n,p_n是第6轮384项表示，V_n,Q_n是第8轮512项联合表示；短序列以0补齐。
(1.3)不是重新生成场。E是当前非球内壁的完整出射 Dirichlet 算子，故 W 包含所有未显式写出的模式，
U|Gamma_-=0 精确成立。只有散射部分和 W 出射，原完整平面指数不作许可源截断。

外壁 R_+=b+h 是该 U 的精确常数投影根：

    P_u U(R_+,mu)=0，P_u f=(Re_# f-(u/v)Im_# f)/alpha。
    F=U(R_+,mu)=c m，m为实系数函数，
    gamma_c=alpha+beta(u_c+i v)P3，u_c=1.545345，
    g=Im_#(gamma_c# F)=H_c m，H_c=alpha v+beta v(u_c-u)P3。
                                                                    (1.4)

# 为系数 Schwarz 反射；在复杂角点上绝不换成普通共轭。下文 b_+=U_r(R_+)、d=P_u b_+。
第10轮认证 ||d-1||A_9.92<3.966907e-5；原正权 Green 关系 int w g=0、w>0 仍有效。

使用已经实际认证的相位几何：

    K=1.0003/a，c_aux=.9999a，exp(tau)=c_aux K=1.00019997>1，
    w_j/R_j(x(w_j))=K zeta，zeta=exp(i theta)，x(w)=(w+w^-1)/2。
                                                                    (1.5)

内圈 w_- 距 1.0003 zeta 小于5e-5，外圈 w_+ 距 (1.0003/q)zeta 小于1e-6。
整个圈正规、正向、单射，|w_j|>1；mu_j=x(w_j)的内部 O_j 包含[-1,1]。
R_j 在闭域及邻域全纯无零，正常平方单位无零。直接输入 phase_domains_original.json 是第8轮
对整个材料段的证书；本次逐项检查相位水平、辅助球、两个中心和盘半径的身份，以及其严格自映/非零门。
不是重新以 qH>1 代替上述几何前件。

[R025] 的全载荷响应及正确 Hardy 目标识别来自准确原文：
WEB-B01-R025/v001_jordan_index/RESULT.md，Git blob
23346ddd8b1addb84dd835f9ceec8b86dc797ed3；本次按固定远端SHA读取承重段，且保留完整原字节。
其 [R022_PHASE] 全次数余项原文一并保留，不混用其他同号稿。旧证明仍按作者候选状态引用，未作独立审查。

## 2. 新取得的完整内边界径向导数界

旧材料导数公式可以避免内法向误差；本稿为了实际同相位符号，需要控制它，不将其假设为已知。
以下先在真实闭光滑内壁 Gamma 上推导，再利用原复旋转算子族解析延拓。

### 2.1 将超奇导数化成弱奇核的准确身份

令 Phi(x,y)=exp(i|x-y|)/(4pi|x-y|)，S,D 为正号核的单、双层势，法向指向障碍物外部。
W=(D+lambda S)varphi，lambda=1/(2a)，varphi=B^-1 r_-。
固定观察点的向量 a_x=nu_x。记 H_Gamma=div_Gamma nu、S_Gamma=D_Gamma nu。
在 x 不在 Gamma 时，利用 Delta_y Phi=-Phi，分解 a_x=a_T+a_N nu，得到

    partial_(nu_x) partial_(nu_y) Phi
      =a_N(Phi+H_Gamma Phi_n+Delta_Gamma Phi)
                        -a_T·grad_Gamma Phi_n+(S_Gamma a_T)·grad_Gamma Phi。

积分时 div_Gamma a_T=-a_N H_Gamma，因此曲率乘 Phi_n 的两项准确相消。
再用 grad_Gamma a_N=S_Gamma a_T，使含 grad Phi 的两项合并为
-int a_N grad varphi·grad Phi。第二次分部积分给完整身份

    T varphi(x)=int_Gamma Phi(x,y){(a_x·nu_y)(Delta_Gamma varphi+varphi)
                         +a_x·D_(grad_Gamma varphi)nu_y} dS_y
              +int_Gamma partial_(nu_y)Phi(x,y)
                                      (a_x·grad_Gamma varphi(y)) dS_y，  (2.1)

其中 T=partial_(nu_x)D。闭曲面无边缘项。取外侧边界极限时，最后一个双层密度在目标点为
nu_x·grad_Gamma varphi(x)=0，因此其半跳跃项准确为零；不能把其他核项删掉。

单层的外法向极限为 (-I/2+K')varphi，所以

    W_nu=T varphi+lambda(-varphi/2+K'varphi)。                    (2.2)

符号与正号基本解一致。[EXT2]给同号核、W_hyp=-partial_n D 的定义及 Maue 弱形式；
(2.1)的点态弱奇表示及上述两次分部积分为本稿展开的推导，非把其弱形式直接当作点态公式。
实解析数据下所有所需导数光滑，(2.1)的各核至多弱奇，可直接估计。

由整个壁迹 f=W|Gamma=r_- 的链式法则，径向导数准确满足

    W_r=(R/D_R)W_nu+(grad_S R·grad_S r_-)/D_R²，
    D_R²=R²+grad_S R·grad_S R。                                (2.3)

第二项仍保留。#或复旋转只用于延拓估计，不把共轭场解释成出射场。

### 2.2 密度导数的合法域与统一界

原完整旋转逆在 E_sd、sd=1.003 中给

    ||r_-|| <= M_r <3.032435e-18，
    ||varphi|| <= M_phi=K_phi M_r，K_phi<12.154478。

这来自已验证的全算子逆，不是先假定密度解析。取 si=1.0006、epsilon=.002，
程序严格验证 si exp(epsilon)<sd。对 E_si 中的复杂单位向量再作任意单位大圆方向的复旋转，
参数半径epsilon内仍落在E_sd：若复单位向量的实/虚长度为cosh(delta)、sinh(delta)，
继续旋转虚角eta后，虚部长度至多cosh(eta)sinh(delta)+sinh(eta)cosh(delta)。
因而旋转宽度最多相加，不会产生未认证的复域。

Cauchy公式给每个单位切方向的密度一阶导数<=M_phi/epsilon，二阶<=2M_phi/epsilon²。
两轴同样使用大圆坐标，不除以sin(theta)。r_-的一阶估计完全相同。

令 d0 为已有端点旋转偏差界；新边界导数估计将原 d1,d2 各乘2，保守覆盖方向导数到张量范数。
令 Rb=a+d0，Rlo=a-d0。沿用前件的整个复距离/正常支路界 zL,zD,Dmin,Dmax、eL 和 es，
其中 es 控制 |t_sec-1/(2a)|。它们在本稿输入下仍严格有 zL,zD<.01。
设 A=Rb Dmax、lambda=1/(2a)，完整弱奇核积分给

    I_S=A exp(2a eL)/(a sqrt(1-zL))，
    K_D=A exp(2a eL)(lambda+es)(1+1/(a sqrt(1-zL)))。           (2.4)

I_S 控制单层核的绝对积分，K_D 同时控制双层和伴随双层；交换两目标点用相同的弦比界。

给出代码实际使用的可重算几何上界。令

    ginv=(1+d1²/Dmin²)/Rlo²，Y1=Rb+d1，Y2=Rb+2d1+d2，N0=Y1/Dmin，
    N1=(Rb+2d1+d2)/Dmin+Y1(Rb d1+d1 d2)/Dmin³，
    Gphi=2Y1 ginv M_phi/epsilon，
    Lphi=8ginv M_phi/epsilon²+16ginv²Y1Y2 M_phi/epsilon，
    Sphi=4N1 ginv M_phi/epsilon。                              (2.5)

这些分别控制 |nu|、单位球参数法向导数、表面梯度、表面Laplace及 D_(grad varphi)nu。
例如 g_ij=R²delta_ij+R_iR_j，Sherman--Morrison的准确式给ginv；在球面测地坐标中，
连接差 g^kl<Y_;ij,Y_l> 给 (2.5) 的第二个 Laplace 项。逐项求和常数8、16、4为保守二维张量界。
于是

    ||Tvarphi|| <= I_S[N0²(Lphi+M_phi)+N0 Sphi]+K_D N0 Gphi，
    ||W_nu|| <= ||Tvarphi||+lambda(1/2+K_D)M_phi，
    ||W_r|| <= (Rb/Dmin)||W_nu||+2d1 M_r/(epsilon Dmin²)。      (2.6)

完整旋转族中的距离平方根和正常根采用原连续分支；(2.1)--(2.6)先在实旋转成立，
所有参数范数全纯且弱奇核有统一可积主控，故延拓到同一复旋转域。
其输出是同一实际 W 的边界径向导数，轴对称性和端点可去使之在 E_si 单值全纯。

新的整数端点证书给

    ||W_r|Gamma_-||E_1.0006 <1.056e-10。                        (2.7)

这个保守值已足够关闭本轮符号义务；未重新计算密度积分或旧候选场。

## 3. 两道实际壁的整个径向数据误差

令

    b_-=U_r(R_-,mu)，b_+=U_r(R_+,mu)，
    gamma_-=s0(1+cP3)，gamma_+=alpha+beta cP3。

下面控制的是这同一个 U 的数据，不是任选两个法向函数。

### 3.1 完整有限表示与真正无限校正的配对

[EXT1]的准确球Hankel有限式可写为

    H_n(r)=-i(2n-1)!! r^(-n-1) exp(ir) P_n^H(r)。

P_n^H 的r^j系数的模为 2^j(n)_j/[(2n)_j j!]<=1/j!，因此对所有n
|P_n^H(r)|、|(P_n^H)'(r)|<=exp(|r|)。同一文献10.49.17--18的正平方和给

    j_n(a)²+y_n(a)²
      =a^-2 sum_(j=0)^n (2j)!(n+j)!/[2^(2j)(j!)²(n-j)!] a^(-2j)，

最高次项使 |P_n^H(a)|>=1。由此，对r0=a或b、|r-r0|<=delta，

    |d_r[H_n(r)/H_n(a)]|
      <=exp(r0+2delta)(a/(r0-delta))^(n+1)[2+(n+1)/(r0-delta)]。
                                                                    (3.1)

所有低阶和出射虚部保留。程序逐项计算(1.3)全部512项并保存每项上界。
这512项是 Uhat 的准确有限表示，不是把 U 的物理散射截断；W 的全部导数用(2.7)及外径向圆盘界补回。
原 exp(ir mu) 用整个指数与完整源盒估计，不将其截成有限平面波。

辅助径向移位不用粗糙的大场二阶主控。若phi_l(r0)=0、phi_l'(r0)=d_l、rl=r0-delta，则其ODE给

    M1<=|d_l|/[1-2delta/rl-delta²(1+l(l+1)/rl²)]，
    M2<=[2/rl+(1+l(l+1)/rl²)delta]M1。                          (3.2)

分母逐项严格为正；以 |phi|<=delta M1 和积分形式证明，未假设未知收敛。
于是 |phi_l'(r)-d_l|<=M2 delta。

### 3.2 实例化到当前完整端点

内侧用 E_si 和已有整个 d0，外侧用实际相位圈所在 w盘 |w|<=1.0003/q+1e-6 及
真实 h 的 A_9.92 范数。外校正 W 在径向半径10^-4上的全函数界来自第9轮，
取导数并代入 h 时支付 [10^-4(1-||h||/10^-4)²]^-1，而不删去变量径向复合。

严格安全取整为

    ||b_--gamma_-||E_1.0006 <.0035820，
    sup_actual_outer_contour |b_+-gamma_+| <.0238892。          (3.3)

第一项包含(2.7)。第二项包含完整外校正和未截断平面指数。
在实际圈换到参考圈时还分别支付

    |gamma_-(mu_-)-gamma_-(x(1.0003 zeta))| <.00149030，
    |gamma_+(mu_+)-gamma_+(x((1.0003/q)zeta))| <.00134890。       (3.4)

证明用 |x'(w)|<=(1+|w|^-2)/2、|P3'(mu)|<=(15/2)|mu|²+3/2及完整w盘。
(3.3)--(3.4)覆盖全圈、全数据及未知尾；没有有限角网格或点态采样代替。

## 4. 在正确同相位空间中的完整当前导数

### 4.1 几何预定义的目标与真实传播

令 B_j^0 为 O_j 中全纯函数的 L² Hardy 迹，范数按同一实际 theta 参数。
实空间 B_j,R^0 由 f#=f 定义。令

    tau_j f=f(mu_j(theta))，J_j=P_+tau_j，H_+=非负 Fourier Hardy空间。

[R025]证明 J_j:B_j^0->H_+ 为有界同构，保留常数；反射对称使它也识别实系数子空间。
P_+不是从全部任意L²函数取一个值域作为定义域；原B_j在求物理传播之前由几何定义。

同一个辅助输入宽度tau与两个完整T_j给 E=T_+T_-^-1:B_-^0->B_+^0。
引用准确全模式估计后，固定上述识别有

    J_+ E J_-^-1 = T_e + K_E，K_E紧，
    e=(R_-(mu_-)/R_+(mu_+)) sqrt[(1-w_-^-2)/(1-w_+^-2)]。       (4.1)

T_e=P_+M_e|H_+。公式(4.1)的e来自两个真实主振幅的比，不由旧共形Q或原球面权猜测。
推导：J_jT_j=T_(a_j)+紧，a_j=c_aux A(w_j)/R_j；T_-有完整物理逆，
因此其在Calkin代数中的逆为T_(1/a_-)；Toeplitz乘积模紧给(4.1)。
E的所有低模式、Hankel虚部和有限响应全部存在于 K_E 及准确全算子中，没有被丢掉。

对任何光滑圈乘子f，P_+M_f与 J_j 的乘法识别模紧。理由是
P_Gamma-P_+平滑，tau_j J_j^-1-I 的负频部分因而为平滑算子。
Toeplitz乘积交换误差也由完整Fourier尾逼近有限Laurent多项式证明为紧。

### 4.2 真实径向速度、外根与离零坐标输运

先对在闭域邻域解析的实速度 h 求物理导数。内壁的整个 Dirichlet 条件给

    V=D_RU[h]=-E_exterior(b_- h)。                            (4.2)

它是纯出射 Euler 场，外迹为 -E(b_-h)。这一步使用整个内迹为零，不需要外迹为零。
与旧材料公式一致：对 U=Uhat-E r 求导，边界微分恰好还原(4.2)，不删掉 (DE)[h]r。

源固定时外根速度和物理相位导数为

    h_+=P_u E(b_-h)/d，
    D_Rg[h]=-H_c/(alpha v d) Im_#(b_+^# E(b_-h))。             (4.3)

所有右端先是原mu变量中的整函数，再按相应实际圈取迹。

现在输出坐标也随 R_+ 变化。记

    S_+=(w_+-w_+^-1)/2，
    chi_+=S_+/[R_+(mu_+)-S_+R_+'(mu_+)]。

对固定K的完整相位方程微分，得到

    Dmu_+=chi_+ tau_+h_+，
    D(J_+g)=P_+[tau_+Dg+(tau_+g')chi_+tau_+h_+]。             (4.4)

chi是环带上的光滑符号，不需要它在填充域中无分支；不得将它无证当作一个全域乘子。
(4.4)第二项是本次实际非零g的坐标输运，完整保留。
输入实现使用参考点固定J_-作用于物理速度h；并未把它误称为非线性坐标R->R(mu_R)的导数。

(4.2)--(4.4)的每个因子在本点有界：b_-、b_+分别在比实际圈更大的域全纯，d逆全纯，
E在真实匹配B_j中有界，圈乘子光滑，P_+有界。因此这些公式从解析稠密方向唯一延伸为
B_-,R^0 到实系数 H_+ 的有界算子 L_K。这是本文所谓“当前导数的匹配实现”。
本稿不假定原非线性映射在一个无外部余量的 B_-^0 整球中处处有同宽 Fréchet 导数。

### 4.3 原源三列与完整零关系

对于当前端点的原源响应 B_*,P_*，令 V=B_*delta u+P_*delta z，完整公式是

    h_+=-[P_uV-delta u*m/alpha]/d，
    Dg=H_c/(alpha v d) Im_#(b_+^# V)
          +[H_c Im_#b_+/(alpha v d)-beta vP3]m delta u。       (4.5)

再加(4.4)的移动输出项。(4.5)在当前非球内壁上以同一个完整出射问题定义，
不是把第6轮旧点的数值源列直接当作新端点源列；本轮未重算新端点三条源列的数值数组。
它们是三个有界有限维输入方向，指数计数不要求预先假设它们满秩。

令 pi_>=1 去掉J_+g的 Fourier 常数。对任一附近合法记录，

    pi_>=1 J_+(R_+)g=0  iff  g为常数  iff  g=0  iff  F=0。      (4.6)

第一步使用 J_+ 的完整单射性和 J_+1=1，第二步使用真实正权 int w g=0；
不能把去Fourier常数简单认作去旧Chebyshev常数。加上真实幅度泛函 (R_--a)_36-10^-6 后，
(4.6)是所有相容条件的准确零关系，仍非只检查两个低行。

## 5. 完整主符号及全圈严格下界

系数反射在圈上为 f^natural(theta)=conj(f(-theta))。在 Fourier 坐标上它共轭系数，
e^natural=e。故传播的实/虚分解在主部按e乘法，所有不交换部分仍是紧算子。
从(4.3)--(4.4)得到

    L_K = T_sigma + K_full，K_full紧，
    sigma=e H_c(mu_+)/[alpha v d(mu_+)] * Bcal，
    Bcal=Delta + [alpha v/H_c(mu_+)] chi_+ g'(mu_+) P_u b_-(mu_-)，
    Delta=b_-,R(mu_-)b_+,I(mu_+)-b_-,I(mu_-)b_+,R(mu_+)。       (5.1)

这里所有 b 都是同一真实场的边界径向数据。P_u b_- = (b_-,R-(u/v)b_-,I)/alpha。
Delta的两端角点不同，不能改成同一mu，也不能改成复角点的普通实虚行列式。
移动输出不是“一个自动紧项”：它确实进入 Bcal 的主符号，下面实际包围其大小。

### 5.1 辅助参考仅用于全圈比较，不替换实际符号

取 A_-=1.0003、A_+=1.0003/q。准确P3 Laurent式给

    Delta_ref=s0 v[beta P3(x(A_+zeta))-alpha P3(x(A_-zeta))]
             =a3 zeta³+a1 zeta+a_1 zeta^-1+a_3 zeta^-3，        (5.2)
    a3=s0 v(5/16)(beta A_+³-alpha A_-³)，
    a1=s0 v(3/16)(beta A_+-alpha A_-)，
    a_1=s0 v(3/16)(beta/A_+-alpha/A_-)，
    a_3=s0 v(5/16)(beta/A_+³-alpha/A_-³)。

未知u在参考行列式中准确消去；这是同一个实际u的比较，不重新寻找辅助根。
向外区间给

    |a3|>525.10694，|a1|+|a_1|+|a_3|<3.26424，
    |a3|-(其他三项模之和)>521.84270。                          (5.3)

设 E_-、E_+为(3.3)加上(3.4)的总误差，M_-、M_+是参考gamma的全圈模界。
用 Delta=(b_-# b_+-b_- b_+#)/(2i)，完整反射对称误差满足

    |Delta-Delta_ref|<=E_- M_+ +E_+ M_-+E_-E_+<22.039262。      (5.4)

这里1/(2i)与两项共同控制，未遗漏复分量因子。

### 5.2 移动输出项的实际包围

令 wp,min=A_+-1e-6、wp,max=A_++1e-6，H=9.92。对完整 A_H 函数f，由
f(x(w))=sum c_n(w^n+w^-n)/2，保留正、负Laurent幂并除以 |x'(w)| 的下界，得

    |f'(mu_+)| <= C_der ||f||A_H，
    C_der={1/[2wp,min(1-wp,max/H)]
           +1/[2wp,min(1-1/(wp,min H))]}/[(1-wp,min^-2)/2]。   (5.5)

用n t^n<=1/(1-t)得到(5.5)，不要求未知角系数有限支撑。
第9轮g和h的完整范数给

    |g'(mu_+)|<1.119894e-6，|chi_+|<.716844，
    min_filled_outer |H_c|>.00693716，
    |P_u b_-(mu_-)|<10.205069。

chi分母用 R_+ -S_+R_+' 的整个下界认证；H_c由常数项严格占优，保证填充域无零。
最后一式用 P_u gamma_-=s0/alpha 的准确抵消，再加(3.3)误差；不粗估两个大项的差。
于是

    |(alpha v/H_c)chi_+g' P_u b_-|<2.397808e-5。                (5.6)

整圈同伦到 a3 zeta³ 的间隙因此严格为正：

    min|Bcal| >= 521.842708677...-22.039261002...-.000023979...
              >499.8034>499.7，wind(Bcal)=3。                  (5.7)

这是通过的全圈门，不是新增“若该符号非零”的假设。

### 5.3 完整主符号的下界与绕数

R_j在单连通填充域无零，|w_j|>1，故(4.1)的e具有周期对数，wind(e)=0。
H_c常数严格占优，d距1范数<.00004，二者也有零绕数。
完整下界采用

    |e| >= (a-d0)/(b+||h||)
       *sqrt[(1-(A_--5e-5)^-2)/(1+(A_+-1e-6)^-2)]
       >.002243436，
    min|sigma| >= min|e| min|H_c| min|Bcal|/[|alpha|v(1+.00004)]
                >.383088>.38。
    wind(sigma)=3。                                          (5.8)

(5.7)--(5.8)只控制 Toeplitz 主符号。它们不使 K_full 消失，不是完整 L_K 的最小奇异值。
所有用于数值接受的比较在整数端点上执行；显示小数不是权威端点。

## 6. 当前匹配实现的 Fredholm 指数及完整有限部分

### 定理6.1

在(1.5)已经认证的两个实际相位域内，L_K 的实系数 Hardy 实现为 Fredholm，指数 -3。
在输出去掉 Fourier 常数、加入原三个实源参数并附加真实幅度行后，完整实现

    D_K: B_-,R^0 ⊕ R³ -> H_+,>=1,R ⊕ R

是指数0的 Fredholm 算子。

证明。光滑无零符号的Toeplitz乘积 T_(1/sigma)T_sigma 和反序均为I加紧算子，
因为有限Laurent乘子与P_+的交换差有限秩，完整Fourier尾在算子范数趋零。
故T_sigma Fredholm。由(5.7)，Bcal可在无零符号中直线同伦到a3 zeta³；
e、H_c、d的周期对数使其余因子在无零符号中同伦到非零常数。
Fredholm指数沿该连续路径不变。T_(zeta³)是单侧移位三次，核0、余核维数3，所以指数 -3。
(5.1)保留的 K_full 紧，不改变指数。

所有算子尊重系数反射，实系数空间复化为通常H_+，实指数等于该复化的复指数。
去一个输出常数增加指数1；增加三个原实源输入增加3；增加一个实幅度输出减少1。
这些有限列即使相关，也不改变这项指数计算。因此

    index D_K=-3+1+3-1=0。                                   (6.1)

幅度是原物理mu的第36个Legendre系数评价，不是第36个相位Fourier系数。
它在B_-^0上连续，因为[-1,1]严格在O_-内，Cauchy估计将Hardy迹控制传到整段。
证毕。

这个实际实现有闭值域、有限维核与有限维余核；因此第10轮强—弱配对的紧性不是本配对的障碍。
这里没有移入旧C038的共形Q、旧+2或全局取向；(6.1)完全由本端点的新符号与具体有限行重新计算。

**没有证明核为0。** 在该指数0实现中，核/余核维数相等但尚未算出，当前源—几何有限相容矩阵
尚未认证。原第6--8轮冻结/秩一矩阵作用在不同算子与空间上，不能将其行列式搬到 D_K。
Fredholm性也不保证当前非零残差落在其值域中。

## 7. 从本结果到完整 F=0 尚缺什么

本次实际关闭了当前点的同相位高频非Fredholm障碍，并取得可以用于有限维核/余核处理的完整实现。
并不是再次证明“如果域和符号合格则有局部图”：域沿用实际证书，符号已由真场和移动项直接验过。
新增接受量(5.7)--(5.8)属于当前已知非零端点，没有假设一个未构造的远处零记录。

下一构造步骤必须对 D_K 的**完整紧余项**和原源/幅度行作有限部分的可靠装配，确认是否可逆，
或准确构造保留全部失配的加边系统。不能以T_sigma的参数子代替完整逆；不能把几何指数-3误读为
原三个源一定补满真实余核。输入/输出虽在同一个相位水平，非线性变化还须处理端轮廓、真实源响应、
外根、D(Cg)=C Dg+Cg' Dmu以及完整可和宽度预算，不能直接套一个尚未证明的同宽Banach IFT。

若作数值有限截断，需同时包围K_full在该同相位实现中的剩余算子尾。现有弱范数尾界不能在这里
重新无证升格。之后还须在真实邻域中验证完整非线性余项及所有有限相容，才能得到新F=0。

原正权通量沿实际合法记录成立，(4.6)保留整个零关系。所有c_fin仍须为零；本稿没有新增永久控制源。
(Dw)g、谱表示的(DB_R)F/(DQ_R)F及输出输运均不能因主符号已有间隙而省略。
旧下降端点的非零结论、第1轮混合源定性分支及其原审查状态不变；纯平面波终点仍未取得。

## 8. 实际计算、重放和发布

`code/certify_same_phase.py`先核验16项原文件的SHA256，才导入原512位区间助手；不调用其旧main。
它重新计算完整弱奇边界导数界、所有512项有限表示的径向误差、两个圈的全部变化、移动项、
四项Laurent比较、主符号间隙与零绕数因子的门。39项严格比较均以向外整数端点完成。
完整raw保存1024项径向项上界及全部输入身份，不只有汇总常数。

`verify_identities.py`另外作81项有限有理检查：完整P3 Laurent式、0--32阶Hankel平方式和
系数界、24组移动根/源代数、23组相位速度身份。一般全阶证明在正文，不从有限测试外推。
两次最终证书、有限代数JSON及标准输出逐字节一致，见REPLAY.json；全部是同作者复算，不是独立审查。
初始探索和增加原相位身份门之前的输出保留为开发记录，不冒称其替代最终接受代码。

完整第10轮原ZIP逐字节携带；新直接依赖另独立提供，重放本轮接受量无需重新运行前十轮求解器。
这些原前件仍作为已给定作者证书使用，本稿没有重做全历史独立审计。

本次实际可用GitHub目录为48项读/搜索，没有仓库或PR写入动作；不换接口、提取凭据或绕过限制。
发布状态和最后只读状态另存publication/；本地入口更新不代表远端更新。
未修改PR91、main/control、规则、权限、CI或旧版本；本地RH及独立审查均未运行。

    CURRENT_INNER_RADIAL_TRACE_WITH_COMPLETE_CORRECTION = CERTIFIED
    ACTUAL_SAME_PHASE_FULL_PRINCIPAL_SYMBOL = ZERO_FREE_WINDING_3
    NONZERO_RESIDUAL_MOVING_OUTPUT_TERM = INCLUDED
    CURRENT_MATCHED_DERIVATIVE_REALIZATION = FREDHOLM
    FULL_SOURCE_AMPLITUDE_REALIZATION_INDEX = 0
    FULL_CURRENT_DERIVATIVE_INVERSE = NOT_CERTIFIED
    NONLINEAR_CRITICAL_SPACE_IFT = NOT_CLAIMED
    NEW_F_ZERO_OR_ALL_c_fin_ZERO = NOT_CONSTRUCTED
    ORIGINAL_PLANE_WAVE_TERMINAL = UNRESOLVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE

CAMPAIGN_ROUND = 11/20
WEB_SESSION_STATE=CONTINUE
