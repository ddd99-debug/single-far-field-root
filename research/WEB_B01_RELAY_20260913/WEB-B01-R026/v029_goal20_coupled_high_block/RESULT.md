# WEB-B01-R026 / v029_goal20_coupled_high_block
# GOAL20 第16轮：不先消去出射状态的完整两壁实相容高块及有效截点

日期：2026-09-16。
CAMPAIGN_ID=WEB-B01-GOAL20-20260915；CAMPAIGN_ROUND=16/20。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT。
INDEPENDENT_AUDIT=NOT_RUN；LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
INPUT_REMOTE_HEAD=b788dccc2421f320faf5f7f7b6e296c5c82b5ba0。
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED。

## 0. 准确新增：完整实相容高块，不是又一个 Dirichlet 迹逆

第15轮已经给两端完整出射迹的高输入误差。未解决的组合是
`K_j A_-^{-1} Q_N`：内迹逆会将高输入送回低频，不能把它换成
`K_j Q_N A_-^{-1}Q_N`。本轮不作这次提前消元，而保留完整出射系数为内部未知量。
这不是增加入射控制，也不改变真实物理方程。

在第9轮同一个实际下降端点，构造两条完整的**实相容方程**：
一条保证内壁 Euler 场能由实径向速度消去；另一条是外实根后的完整相位导数，
包括非零残差的外相位输运。与原三个实源参数和物理幅度合并的全系统，
通过有界的输入/输出变换，与原当前导数加一个恒等块等价。

本轮认证：在这个未消元实现中，以两组出射输入的第 N 项、内相容输出的第 N 项、
外相容输出的第 N+3 项为高块，取 N=65536 后，完整高块有有界双侧逆。
在第7节明确的归一化乘积 L2 范数中，

    ||I - B_ref^{-1} E_N|| < 0.762,
    ||E_N^{-1}|| < 5.05.                                      (0.1)

这包含真实径向数据、全部出射偶/奇部分、实际两端迹余项和移动输出；不是只对主符号求逆。
同一安全界适用于所有更大 N。

**不升级：** 这是扩展状态实现的具体高块，不是第14轮已消元几何实现的 D_HH。
完整系统等价并不使这两种高/低划分相同。本轮没有计算 131075 维的完整有限 Schur 块，
没有认证整个 DF 可逆、非线性迭代或全部 c_fin=0。没有施加新物理步，端点 F 仍严格非零。

## 1. 同一场、输入及归一化

沿用 y=kX、r=|y|、mu=d·y/r，原 k,d、源中心与

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu),  v=1/10

不变。a_inc、b_inc、完整球函数规范来自原件；不以任何新入射替换它们。
当前端点仍为 R_-=R^c+k、u=u^c+du、z=z^c+dz，整个 k 和源增量保持旧无限算子定义。
(R_--a)_36=10^-6。U 的整个内迹为零，R_+=b+h 是同一个真实外实根。

冻结的参考常数为

    alpha=-1/(ab)<0,  s0=-a^-2<0,  beta=phi3'(b)>0,
    c=u+i v,  A=1.0003,  B=Ab/a,  K=A/a,  d0=s0/alpha>0.

这里 alpha 是原辅助径向斜率，不是源紧化变量。相位圈
`w_j/R_j(x(w_j))=K zeta`、`x(w)=(w+w^-1)/2` 直接复用已认证的真实圈。
本轮没有重新赋给未知尾更宽的复域。

定义第15轮的完整出射算子

    W[x](r,mu)=sum_(n>=0) x_n A^-n H_n(r)/H_n(a)
                                      sqrt(n+1/2) P_n(mu).     (1.1)

这是与合法内部辅助球 c_aux 的载荷规范等价的完整算子；a 不被假定为内含球。
对实序列 X,Y，令纯出射 Euler 场

    V=alpha W[X]+c W[Y].                                      (1.2)

由于 alpha!=0、v!=0，(X,Y) 到任意复出射系数的变换是有界实线性同构。
加入源时使用

    V_lambda=V+delta u b_inc+delta z p_d.                       (1.3)

(1.3) 中只有两项原许可入射变化，X,Y 仅描述出射散射的变化。
场系数的基变换 c 固定为基点值；不让它随 delta u 变化而遗漏乘积项。

以下 `P f=(Re_#f-(u/v)Im_#f)/alpha`，`I f=Im_#f/v`。
因此每个复函数准确分解为 `f=alpha P f+c I f`。
# 始终为系数 Schwarz，先在实参数/实物理壁上定义，再解析延拓。

## 2. 内实相容方程与整个几何恢复

令 b_j=U_r(R_j,mu)、d_j=P b_j、m_j=I b_j。
第11轮的完整内径向误差给

    ||d_-/d0-1|| < delta_D <0.029278,
    |d_-| >9.62                                               (2.1)

在实际内圈及其填充域成立。该界由
`delta_D <=(1+|u|/v)||b_--gamma_-||/|s0|` 得到；
P gamma_-=s0/alpha 准确为常数，故这里不产生虚构的轮廓移动差。

对任意 V_lambda 定义

    iota=(d_-/d0) I(V_lambda|Gamma_-)
                         -(m_-/d0)P(V_lambda|Gamma_-),
    h=-P(V_lambda|Gamma_-)/d_-.                               (2.2)

完整代数身份为

    V_lambda|Gamma_-+b_- h=c(d0/d_-) iota.                    (2.3)

所以 iota=0 当且仅当整个内边界 Euler 条件能以唯一**实**径向速度 h 消去。
不存在只检验有限内行就用(2.3)删去全内迹的问题。
由于 d_- 在填充域无零，所有乘法和除法均在原真实 Hardy 类中有界。

记 J_j=P_+ tau_j 为原几何预定义 Hardy 识别。取参考共解析因子

    c_-(zeta)=1/[sqrt(pi)sqrt(1-A^-2 zeta^-2)],
    c_+(zeta)=(a/b)/[sqrt(pi)sqrt(1-B^-2 zeta^-2)].             (2.4)

c_j 与其倒数都只有非正 Fourier 频率、具有系数实结构，并有完整有界 Toeplitz 逆。
定义归一化内行

    r_i=T_(1/c_-) J_- iota.                                  (2.5)

(2.5)=0 等价于 iota=0：两个外部识别都是真正同构。
本轮不需要 A_-^{-1} 的有效数值范数来估计高块。

## 3. 外实根、移动输出和原源列的完整式

在原精确外根上 F=c m，

    Hc=alpha v+beta v(u_c-u)P3,  g=Hc m,  u_c=1.545345,
    d_+=P b_+,  m_+=I b_+,
    chi=(w_+-w_+^-1)/[2R_+-(w_+-w_+^-1)R_+'].

chi g' 按当前实际外圈取值。它是圈上乘子，不假设它在填充域中无分支。
外壁速度和完整相位微分为

    h_+=-[P V_lambda-delta u m/alpha]/d_+,
    Dg=Hc[I V_lambda+m_+ h_+]-beta v P3 m delta u,
    D(J_+g)=P_+[tau_+Dg+chi g' tau_+h_+].                    (3.1)

这里 V_lambda 已包含完整场变化；最后一项是另一个不可省略的输出圈输运。
令

    eta=Hc/(alpha v),
    M_o=[eta m_++chi g'/(alpha v)]/d_+.

(3.1) 准确化为

    r_o=T_(1/c_+) P_+{
         eta I V_lambda-M_o P V_lambda
                    +(m/alpha)(M_o-beta P3)delta u }.        (3.2)

r_o 是完整 `D(J_+g)/(alpha v)` 经固定共解析变换的表达。
在高块中 delta lambda=0；在全部有限行/右端中仍须保留(3.2)最后一项。

共解析 Toeplitz 算子将常数映到常数，其逆也如此。因此去掉 r_o 的 Fourier 常数
与原去掉 D(J_+g) 常数的商空间完全等价。不能把这一点用于删除其他低行。
固定参考 c_j 不随几何变化，不会漏掉一个 Dc_j；实际移动圈已全部在(3.1)中。

### 3.1 与原完整当前导数的等价性

由 R025，任意合法复内迹均对应唯一完整出射系数。对任意实 iota,h 和原源增量，
取整个内迹

    V_lambda|Gamma_-=-b_-h+c(d0/d_-)iota,

减去(1.3)的原入射迹后，用该真实同构确定出射系数。故
`(X,Y,delta lambda) <-> (iota,h,delta lambda)` 是有界实线性同构。
在这些变量中，扩展系统的内行是 iota 的同构像，外行是原当前导数加一个有界 iota 项，
幅度仍是物理 h 的 Legendre36 系数。通过输出三角消元，该系统等价于

    identity_on_inner_residual  direct_sum  original_current_derivative.

这是全算子等价，保留全部无限模式、源列及幅度；不是把 A_- 的低频反馈设为零。
本轮数值门不调用这个同构中未知的逆范数，只用它证明构造目标未被放宽。

## 4. 将上一轮完整迹界用于未投影的实/虚算子

写全部圈迹（此处尚未 P_+ 投影）为

    tau_j W = M_(a_j) I_+ + R_j,
    a_j=c_j psi_j,
    ||psi_j-1||infinity <= nu_j,
    ||R_j Q_N||_(l2 -> L2_circle) <= eps_j.                    (4.1)

第15轮§3--4的每一乘法/对角/嵌入级数，先在整个 L2 圈上估计，最后才作范数不增的 P_+。
所以同一 eps_j 适用于这里的未投影 R_j；不是从只知道正投影小反推完整迹小。
本轮使用 N=65536 处的原整数端点：

    nu_-<.040312, nu_+<3.428e-11,
    eps_-<.175210, eps_+<2.705715e-5,
    C_-:=||1/c_-||infinity<2.506253,
    C_+:=||1/c_+||infinity<17.662611.                         (4.2)

### 4.1 不删出射虚部，但利用其真正的高阶界

自然反射使 a_j 为实结构乘子，故 `R_j=R_(j,R)+iR_(j,I)`。
有 `||R_(j,R)Q_N||<=eps_j`，但不能对小 v 用粗实虚混合把 eps_j 全放大。
归一 Hankel `v_n=E_n+iO_n` 中，全部偶系数 E_n 实，全部奇系数 O_n 实。
第15轮的准确分解

    L_n(w) [v_n(R)-v_n(a)]/v_n(a)

之偶差的虚部额外乘
`Im(1/v_n(a))=-O_n(a)/|v_n(a)|^2`。
由实 a 处 |v_n(a)|>=1，这个系数的模 <=|O_n(a)|。
奇差的虚部乘 Re(1/v_n(a))，其模<=1。所有几何因子也尊重自然反射。
因此若 e_even,j、e_odd,j 为原证书在乘 a/Rmin 前的完整界，

    ||R_(j,I)Q_N|| <= epsI_j
       :=(a/Rmin,j)[ e_even,j 2^-512+e_odd,j ].              (4.3)

这里 n>=65536 时 |O_n(a)|<=2^-512：原 n=64 的完整主控<1，后续比值<1/2，
且 N-64>=512。真正奇部仍按原 e_odd,j 保留。新的严格界在两端均为正且小于10^-150。
(4.3) 没有把 outgoing 变成 standing wave；低模式没有在本式中被近似处理。

### 4.2 固定实基变换的准确分量

若 W 的实/虚算子为 W_R,W_I，则从 V=alpha W[X]+c W[Y] 得

    P V=W_R X-(u/v)W_I X-|c|^2/(alpha v) W_I Y,
    I V=W_R Y+(alpha/v)W_I X+(u/v)W_I Y.                     (4.4)

所以大的 u/v、|c|^2/(alpha v) 只乘真正很小但非零的高阶 W_I，
不乘整个 Legendre 迹余项。这是本轮完整高块门能够通过的相关结构。
# 不作用于复角点的通常数值实部；(4.3)--(4.4) 先在系数实空间推导，随后复化估范数。

## 5. 参考实两行及其三次移位高块

定义参考圈上的两个实结构 Laurent 多项式

    k_i=alpha P3(x(A zeta)),
    k_o=beta P3(x(B zeta)),
    D3=(5/16)(beta B^3-alpha A^3)>0,
    d(zeta)=zeta^-3(k_o-k_i)/D3.                              (5.1)

d 是常数1加三个非正频项；第11轮完整 Laurent 比较给

    ||d-1||infinity <= nu0 <.006217,
    Ld:=||T_d^-1|| <=1/(1-nu0)<1.006256.                     (5.2)

其逆由完整 Neumann 级数定义。令 Ki=||k_i||infinity。

以 S 为单侧移位，对高输入 X=S^N x、Y=S^N y，先取完整 r_i,r_o，再定义归一高输出

    E_N(x,y)= (
      (S*)^(N+3)(r_i-r_o)/D3,
      (S*)^N r_i ).                                         (5.3)

这由原高输出“内 N、外 N+3”作有界可逆的行变换取得；其逆恢复
`inner=y2, outer=(S*)^3 y2-D3 y1`。此变换不是舍弃低行。

在参考两行 r_i^0=Y-T_(k_i)X、r_o^0=Y-T_(k_o)X 上，(5.3)准确等于

    B_ref(x,y)=(T_d x, y-T_(k_i)x),
    B_ref^-1(f,g)=(T_d^-1 f, g+T_(k_i)T_d^-1 f).              (5.4)

Toeplitz 压缩与 N 的等式逐矩阵项成立。没有把完整算子改成主符号；
(5.4)只是下一误差比较的参考。乘积范数是 `max(||x||l2,||y||l2)`，故

    ||B_ref^-1|| <=max(Ld,1+Ki Ld).                           (5.5)

## 6. 当前真实两行的完整误差：每个项均可复算

令 q_i=D_i I V-M_i P V，q_o=D_o I V-M_o P V，其中

    D_i=d_-/d0, M_i=m_-/d0, D_o=eta.

实际 r_j=T_(1/c_j)P_+q_j。参考 D=1、M=k_j。
设 `||D_j-1||<=deltaD_j`、`||M_j-k_j||<=deltaM_j`，
记 `Db_j=1+deltaD_j`、`Mb_j=Kj+deltaM_j`。

内壁的 D 误差由(2.1)。内壁 M 的误差包含真场误差及参考圈到实际圈的位移：

    deltaM_i <= E_bminus/(v d0_lower)+|alpha|upper deltaP3_minus. (6.1)

deltaP3 不是采样值。若实际 w=A_j zeta(1+epsilon)、|epsilon|<=rho_j，
Wlo=A_j(1-rho_j)>1、Whi=A_j(1+rho_j)，则整圈和连接线段上

    delta_mu <=(1+Wlo^-2) A_j rho_j/2,
    deltaP3 <=[(15/2)((Whi+Whi^-1)/2)^2+3/2]delta_mu.          (6.2)

源、相位和半径的不确定性均按原512位端点取不利方向。

外壁用 delta_d=||d_+-1||、delta_H=||eta-1||，
`delta_m=E_bplus/v+beta_upper deltaP3_plus`，以及**完整**输运 `Tg=||chi g'||/(|alpha|v)`。
于是

    deltaD_o=delta_H,
    deltaM_o <=[delta_H Ko+(1+delta_H)delta_m+Tg+Ko delta_d]
                                                   /(1-delta_d). (6.3)

不能把当前 eta 设为1：本点 delta_H约 .658333，全部支付。

共解析因子在左保证
`T_(1/c_j)P_+ q=P_+[(1/c_j)q]`，无遗漏的投影交换项。
利用(4.1)--(4.4)完整计算每行相对参考的两列界：

    eX_j=nu_j Kj+(1+nu_j)deltaM_j
          +C_j[Mb_j eps_j+(Db_j |alpha|/v+Mb_j |u|/v)epsI_j],
    eY_j=nu_j+(1+nu_j)deltaD_j
          +C_j[Db_j eps_j+(Db_j |u|/v+Mb_j |c|^2/(|alpha|v))epsI_j]. (6.4)

(6.4)覆盖全部高输入线性组合。它在乘法之前已经分开了算子范数和固定的圈乘子；
不从单列小量推出全矩阵小量。任何负频生成部分直到最终 P_+ 才投影。

本轮原始证书保存(6.1)--(6.4)的每一中间有理上/下界。

## 7. 对完整物理高块的数值接受

设

    a=(eX_i+eX_o)/D3_lower,
    b=(eY_i+eY_o)/D3_lower.

由(5.3)--(5.4)，`B_ref^-1(E_N-B_ref)` 被下面的非负2×2矩阵逐分量支配：

    G=[ Ld*a                 Ld*b
        eX_i+Ki*Ld*a         eY_i+Ki*Ld*b ].                  (7.1)

这里2×2只是两个**无限维**Hilbert分量的范数主控，不是被截断成两个模式的物理方程。

用精确 Fraction 运算和向外512位二进制取整，新证书得到

    G_11 < .667580,   G_12 < .000456,
    G_21 < .238294,   G_22 < .522837,
    theta:=max_row_sum(G) < .761131 < .762,
    ||B_ref^-1|| <1.204309.                                  (7.2)

实际安全主控约 theta=.7611308872794722。故整个高块的双侧逆是

    E_N^-1=sum_(r>=0)[-B_ref^-1(E_N-B_ref)]^r B_ref^-1,
    ||E_N^-1|| <=||B_ref^-1||/(1-theta)
                                         <5.041711<5.05.    (7.3)

截到 r=J 的完整误差至多

    ||B_ref^-1|| theta^(J+1)/(1-theta).                       (7.4)

本轮明确验证了20项严格数值门；217项有限有理回归只检查代数和投影次序，
不是(7.3)的一般PDE证明。没有数值执行无限矩阵/积分级数的全部项。
所有实际算子均由原完整收敛表示和本节两级级数定义，截断误差明确。
第15轮 eps_j(N) 的上界随 N 不增，(4.3)亦不增，因此 N>=65536 全部适用。

## 8. 全部低频反馈现在落入一个明确的扩展 Schur 块

完整未知量为两组实出射序列和三个原源参数；有限输入有 2N+3 个坐标。
完整输出为：所有内相容行、除常数外的所有外相位行、物理幅度一行。
在上述高块下，有限输出为内0,...,N-1、外1,...,N+2以及幅度，共2N+3项。

将高输出按(5.3)归一化后，记完整分块为

    M=[M_LL M_LH; M_HL E_N].

所有有限源的高行、以及物理幅度对高出射系数的作用均在 M 中。
当前完整线性可解性准确等价于

    S_N x_L=f_L-M_LH E_N^-1 f_H,
    S_N=M_LL-M_LH E_N^-1 M_HL,
    x_H=E_N^-1(f_H-M_HL x_L).                               (8.1)

(7.3)已为这里的 E_N 取得一个**具体截点的有效逆**，不再只引用最终可逆性。
随后通过§3.1的同构，(8.1)与原实两墙线性相容具有相同核/余核及可解性。
整个内响应逆产生的低频反馈没有被删除，而是保留在(8.1)的完整矩阵块中。

准确边界：N=65536 时低块是131075维。本轮没有生成或认证这个巨型有限块，
也不建议把它盲目稠密化。原131维候选不是 S_N。后续可以用结构化中段消元、
更贴近完整迹的预条件器或其他严格压缩，但每个新消元都须保留原源和幅度反馈。

本轮并未证明第14轮**已消去出射状态、以几何为输入**的 N到N+3高块在65536可逆；
输入同构可能混合高/低频，不能传递某个具体高块的可逆性。
证明的是一个与完整物理导数等价的扩展实现，其具体高块现在已被验证。

## 9. 原非线性目标和所有失配没有改变

可以把内部出射状态理解为实际散射场的未知系数，而不是永久控制源。
在允许的强解析邻域中，令

    U_new=U+delta u b_inc+delta z p_d+W[alpha X+cY].

它始终具有原更新后的入射与真实出射散射。对这同一场解两张完整实投影根
`P_(u+delta u) U_new(R_j_new)=0`。本点两壁投影径向导数严格非零，
实管、嵌入和间隙的严格余量给足够小变化时的完整根；不预先认定整个临界 Hardy 球都是合法几何。
在这些真实根上

    U_new|Gamma_j_new=(u+delta u+i v) m_j_new,

所以两道完整复零迹当且仅当两个完整实相位函数同时为零。
这仅说明未消元状态没有放宽物理零关系，不是新非线性零图或收缩定理。
若以后在复匹配域中迭代，仍须支付移动域/可和宽度，保留全部外坐标输运、
有限表示的 `V_M-E e_M-(DE)[h]r_M` 及源—几何混合。

正权通量只有在完整内迹与全部正外相位条件满足后才恢复外常数行。
所有 c_fin 必须全部为零。谱坐标的(DB)F、(DQ)F若被使用也不能删除。
本轮没有新混合源零点或可达参数区间，原系数一纯平面波终点依旧未完成。

## 10. 证据、重放及发布边界

`inputs/BOUND_INPUTS.json`保存本轮读取的全部原整数端点；`inputs/parents/`保存三个完整父JSON。
`verify_parent_extract.py`逐项比较提取记录与父文件并校验原字节；不是重新审查父PDE证明。
`certify_coupled_high.py`只使用Python标准库Fraction与向外二进制舍入，不调用旧求解器。
`run1`和`run2`重新执行完整新证书、217项有理回归和父记录身份检查；其JSON与stdout逐字节一致。

另提供 `code/replay_core.py` 与完整 `CORE_INPUTS.json`：后者是相同原端点的向外24位十进制有理包围，
全部舍入方向已逐项核对。该自含程序用精确Fraction及向外60位十进制网格重算全部两行误差，
同样通过theta<.762、逆<5.05；不依赖远端尚未上传的父大数组即可重放这项继承界计算。
其完整输入和输出都保存，不以一个最终汇总数字替代计算。父PDE证书本身仍是继承前件。

父文件仍保持各自作者候选状态。新证明不是非作者审查、没有真实子智能体或本地RH运行。
第15轮ZIP按原字节保留，父包CRC和41项清单已验证。
数学提交、分支回读和发布范围另记 `publication/`；不以本地入口更新冒充远端发布。
未修改任何旧版本、PR91、main/control、规则、权限或CI。

    COMPLETE_REAL_COMPATIBILITY_WITH_OUTGOING_STATE = EXACT
    COUPLED_HIGH_CUTOFF = 65536
    COUPLED_COMPLETE_HIGH_INVERSE = CERTIFIED_LT_5_POINT_05
    REDUCED_GEOMETRY_HIGH_CUTOFF = NOT_CERTIFIED
    FULL_PHYSICAL_FINITE_SCHUR = NOT_CERTIFIED
    FULL_CURRENT_DF_INVERSE = NOT_CERTIFIED
    NEW_F_ZERO_OR_ALL_c_fin_ZERO = NOT_CONSTRUCTED
    ORIGINAL_PLANE_WAVE_TERMINAL = UNRESOLVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE

CAMPAIGN_ROUND = 16/20
WEB_SESSION_STATE=CONTINUE
