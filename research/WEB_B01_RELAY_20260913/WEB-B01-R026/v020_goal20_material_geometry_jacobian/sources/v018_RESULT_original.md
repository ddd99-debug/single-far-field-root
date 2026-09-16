# WEB-B01-R026 / v018_goal20_flux_bordered_step
# GOAL20 第5轮：当前真场的正权通量零行、全部正相位/源/幅度预校正与可接纳更新

日期：2026-09-15；CAMPAIGN_ID=WEB-B01-GOAL20-20260915。
CAMPAIGN_ROUND=5/20；MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT。
INDEPENDENT_AUDIT=NOT_RUN；LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
INPUT_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47。
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED。

## 0. 准确断点和本版交付

接续 v017 已定义的真实内 Dirichlet 场，而不是重新求一个配点场。该版本已经证明：当前冻结的
M256 内壁/原源，在指定外实管内不支持完整外零壁。这个非零结论保留，不覆盖冻结候选。

本版完成三项相连的工作：

1. 对当前真场及其精确外实根，给出正权的完整 Green 通量关系。它证明：第零相位行受全部
   非零阶相位行控制；完整正相位全零当且仅当整个 F=0。切向项是准确相消，不是离零删项。
2. 不仅解高行。将完整高行、两项正低行、原复平面系数增量、原实 u 增量及固定幅度
   kappa_36=10^-6 合并，构造并区间验证一个完整冻结模型增广逆。它作用于当前真场的完整残差。
   对高频校正不确定性使用同一个 outgoing 校正的系数结构和完整伴随泛函，不将所有尾误差
   粗糙地当作独立 A_H 噪声。所得全部源/幅度预校正存在且唯一，并有有效完整尾界。
3. 由这个精确定义的无限尾增量，给出更新后的合法内壁、仍为原许可源的参数和真实内零场；
   证明其近外实根仍存在且唯一。这是更新可接纳性，不是外复迹为零。

尚未完成的是当前非球导数与预校正模型的差、完整非线性余项的联合吸收。下面的三维矩阵
绝不称为当前 DF 的已验证 Schur 补；本版没有新的双零点、已认证有限幅度继续或纯平面波端点。
零行的准确处理不使两项正低行或其余无限高行自动消失。

全文来源在 sources/ 原字节保全：[S1] v017、[S2] v016、[S3] v014。输入身份见 INPUT.json 和
INPUT_FILES.sha256。旧图、旧根及旧预测器均未重跑；本版新生成的是完整增广预校正的近似列与伴随列。

## 1. 同一个实际对象与规范

使用 y=kX、r=|y|、mu=d·omega。全部球函数、源中心、a,b、alpha、beta、s0 按冻结原输入：

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu),   v=1/10,
    a_inc=-i H0(a)j0(r), b_inc=-i H3(a)j3(r)P3(mu),
    q=a/b, s0=-a^-2, alpha=-1/(ab)<0, beta>0,
    gamma_-u=s0(1+(u+i v)P3), gamma_u=alpha+beta(u+i v)P3。       (1)

这里小写 q 在算子公式中是半径比；q_(u,z) 才是入射。H_n=j_n+i y_n，P_n 为标准 Legendre 多项式。

当前实内壁 R_-^c=a+kappa^c，其中 kappa^c 是 inputs/candidate_M256_original.json 的64系数多项式。
所有字符串均作为准确有理数；kappa^c_36 恰等于10^-6。当前 u^c、z^c 仍为该文件值，约为

    u^c=1.545395612540543634866959...,
    z^c=(3.0016113078168651+3.5484601989703430 i)10^-23。       (2)

不把近似显示值另行选作新源。完整有限候选 Utilde 依照 [S2] 定义，只有散射部分 outgoing。
[S2] 已构造

    U=Utilde-W,   W=V_Gamma B_Gamma^-1 r_-,
    r_-=Utilde|Gamma,   U|Gamma=0，                         (3)

其中 Gamma 是当前非球内壁、B 为整个层势边界算子。W 是全部校正，不作模式截断。

采用 [S1] 的精确外根 R_+^c=b+h1，满足

    P_u U(R_+^c,omega)=0,
    P_u V=(Re V-(u/v)Im V)/alpha。

这里 u=u^c。因此整个外迹 F=(u+i v)m，m=Im(F)/v 实值。该根与 [S2] 最后另取的相位对齐根不混用。
实管内常数投影根唯一；[S2] 保存的同一常数投影真根的较粗全实界可与 [S1] 加权界同时使用。

固定计算预条件参数

    u_c=1.545345, rho=1.002, H=9.95,
    A_H={f=sum f_n T_n: sum H^n |f_n|<infinity},
    X_rho={x: sup_(n>=0) rho^n |x_n|<infinity}。             (4)

A_H 用 Chebyshev 系数；X_rho 用 Legendre 系数，不能逐项互换。[S1] 已有 qH>rho>1 及
||G(u_c)^-1||_(X_rho->X_rho)<4.903。后文数值均继续使用该完整无限逆证书；旧程序主入口不执行。

## 2. 当前完整非线性零行：正权 Green 关系

本节适用于任意光滑星形外壁 R(omega)，真实内零总场 U，及一个实际常数投影根 P_u U(R,omega)=0。
只在需要正权时再要求 d=P_u(U_r)(R,omega)>0。这些条件已由 [S1] 在当前对象上验证。
不要求整个 F 已零，不使用壳层 Dirichlet 逆。

令 F=U(R,omega)=c m，c=u+i v，m实；J=R²+|grad_S R|²，D=sqrt(J)。完整正常导数是

    U_nu=(D/R)U_r-[grad_S R·grad_S F]/(R D),
    dS=R D d omega。                                      (5)

证明：在 r 固定的角导数与整个壁迹导数间有
 grad_S F=U_r grad_S R+grad_S U|_(r fixed)。代入真实法向 (R omega-grad_S R)/D 得 (5)。

两道壁之间的整个 Green 身份，因内迹精确为零且 k² 实，给

    Im integral_(Gamma_+) F conjugate(U_nu)dS=0。

使用 (5)，其切向项为 -|c|² m grad_S R·grad_S m，逐点实值，因而准确相消。其余部分满足
 Im(c conjugate(U_r))=v Re U_r-u Im U_r=alpha v P_u U_r。于是

    integral_(S²) J d m d omega=0,   d=P_u U_r。           (6)

这是真实非球、非零残差处的完整身份。它不是将参考球第零行恒等式移到非球，也没有删除切向输运。

对固定 gamma_c=alpha+beta(u_c+i v)P3，定义当前相位函数

    g=Im_coeff(gamma_c# F)=H_c m,
    H_c=alpha v+beta v(u_c-u)P3。                          (7)

# 为系数 Schwarz，实段上才等于通常共轭。当前输入的向外区间证明 H_c<0 于整个实球面，且
 d>0.99995。J>0 由正径向几何自动成立。因此

    w=J d/(-H_c)>0,
    integral_(S²) w g=0。                                 (8)

记 g0=(4pi)^-1 integral g，Pi g=g-g0。直接由 (8) 得

    g0=-integral(w Pi g)/integral w,
    |g0|<=||Pi g||_C0,
    ||F||_C0 <= [2|c|/min|H_c|] ||Pi g||_C0。              (9)

故全部非零 Legendre 阶的相位为零，当且仅当完整 F=0（本稿当前对象轴对称）。三维版本把
Pi 换成去掉常数球谐的完整投影，证明相同。有限个正系数为零仍远远不够。

移动时仍有完整微分

    (integral w) Dg0=-integral(w D(Pi g))-integral((Dw)g)。 (10)

Dw 包含两壁、真实场、源及输出改变；g非零时最后一项不能消去。物理X坐标的Green身份多一个
共同正的1/k因子，不改变(6)--(10)。新参数只要保持 H_c<0 和 d>0，同一关系继续成立。

## 3. 完整正相位、源与幅度的冻结模型

本节故意冻结球面导数；准确标明它与当前 DF 的差仍未认证。

令 K_u kappa=Im_coeff(gamma_u# E(gamma_-u kappa))，E P_n=e_n P_n，e_n=H_n(b)/H_n(a)。
其所有矩阵元按 [S3] 的完整实虚式，M_lj=(P3 P_j)_l：

    k_lj=s0{alpha Im(e_l)delta_lj
          +M_lj[v(alpha Re(e_l)-beta Re(e_j))
                  +u(alpha Im(e_l)+beta Im(e_j))]
          +beta(u²+v²) sum_r M_lr Im(e_r)M_rj}。           (11)

M只有±1、±3带宽，但没有将E的任何高模或虚部删除。令

    A_lj=q^(2-l) k_lj(u_c), G_nj=A_(n+3,j),
    R_l=( Im[q^(2-l)(gamma_c# V)_l],
           Re[q^(2-l)(gamma_c# V)_l] )，                  (12)

其中 V 是原a球对系数一平面波的完整总场在b球上的迹。

原 u 增量进入冻结相位喷射的完整一阶列

    D_l=sum_j (partial_u A_lj)(u_c) kappa^c_j
                          -(partial_u R_l)(u_c) z^c_vec。 (13)

这是 u↦K_u kappa^c-Im(gamma_u# z^c V) 的导数，保持全部u²、源—几何混合和出射虚部。
它不是当前非球外问题关于u的已认证导数；这一点是本版最重要的未证边界之一。

对于真实当前g，置 y_n=q^(-n-1)g_(n+3)，g_l^N=q^(2-l)g_l。求以下整个冻结系统：

    G delta_kappa-R_H delta_z_vec+D_H delta_u=y,          (14a)
    A_l delta_kappa-R_l delta_z_vec+D_l delta_u=g_l^N,
                                           l=1,2,       (14b)
    (delta_kappa)_36=0。                                 (14c)

(14a)包含全部n>=0，不仅220行。第零行不被硬设为零：对实际更新后的真实外根应使用(8)，
而不是把(14)的冻结零行当物理恒等式。第14c保留当前准确幅度，源中 Im coefficient(b_inc)=1/10不变。

定义完整解列与响应

    X=G^-1 R_H， Q=G^-1 D_H， Y=G^-1 y。

则 delta_kappa=Y+X delta_z_vec-Q delta_u。令 sigma=10^17，delta_zeta=sigma delta_z_vec。
将两项低行乘sigma，得到三维实系统

    B (delta_zeta_x,delta_zeta_y,delta_u)^T = bvec，       (15)

    B_i,0:1=C_i,0:1， C=R_L-A_L X，i=1,2,
    B_i,2=sigma(A_i Q-D_i)，
    B_3,0:1=X_36,0:1/sigma， B_3,2=-Q_36，
    bvec=(sigma(A_1 Y-g_1^N),sigma(A_2 Y-g_2^N),-Y_36)。

这不是再次求旧相容根。由于幅度固定，第三列用当前非零几何/源产生的u喷射；当前三维块与
辅助点的二乘二C行列式是不同对象。全部无限尾进入X、Q、Y和bvec。

### 定理3.1：本次冻结完整增广求解

对本版固定输入，(15)的完整矩阵严格满足

    797815447 < det B < 797815450,
    ||B^-1||_infinity < 3.548562。                         (16)

故(14)对当前完整真场的右端有唯一收敛定义的解。这里可逆的是明确的完整冻结模型，
不是当前非球DF，也不是一个通过有限行测试就接受的物理解。第4节给完整无限验证。

## 4. 有限近似只作输入；所有无限尾与伴随误差都验算

新近似器生成四条220项列：X的两条、Q一条、Yhat一条；Yhat右端为已保存g中前160个Chebyshev
中点的完整Legendre转换。还有三个220项伴随行，目标为A_1、A_2和第36系数评价。
近似器使用多精度点运算、浮点LU及迭代细化；它本身不认证任何结论。
验算器把所有保存字符串视为准确有理数，使用共同分母2^512的向外dyadic区间。

对每个完整列x=G^-1r和有限近似xhat，准确使用

    ||x-xhat||_rho <= ||G^-1||_rho ||G xhat-r||_rho。       (17)

从n=0至222逐项计算完整带状残差，跨220截点的耦合全在内；n>=223时有限列贡献准确为零，
平面源/源导数的整个尾由 [S3] 的阶乘界及单调项比控制。Q的几何部分有限支撑，其他尾是
完整源导数乘当前z，不删除。旧G逆及其无限预条件尾直接复用，不重新求旧相容根。

实际四列的误差上界分别为

    X_real: 4.447e-16， X_imag: 5.827e-16，
    Q: 1.338e-38， Yhat: 1.787e-115。                      (18)

全精度区间矩阵及逆保存在raw，近似显示为

    B ≈ [  423555.462408721   -358242.098278975    -60.8125783458
         -1254444.54007738    1061006.00096095   -6504.013060528
             -.0192791526822       .298110679177    .000000684529267 ]。

(16)由(17)包围所有列、回代有限低行及严格区间行列式/余子式运算取得，非由上面显示矩阵推测。
行尺度已写明；逆界仅属于这一个尺度，不冒充其他范数的同一数值。

为了控制bvec，不用 ||A_i|| ||G^-1|| 这个粗积。若L_i=A_i或第36评价，求完整伴随泛函
 lambda_i G=L_i。有限近似lambda_hat的残差是L_i-lambda_hat G；它只有有限支撑，但必须包括
所有越过220截点的列直到228。X_rho对偶范数为 sum |ell_j|rho^-j，故

    ||lambda_i-lambda_hat_i||_(X_rho^*)
       <= ||G^-1||_rho sum_j rho^-j |(L_i-lambda_hat_i G)_j|。 (19)

三条实际上界分别小于1.931e-107、9.177e-106、3.145e-105。
这条伴随验证只为完整低行/幅度求值，不是虚构独立审查，也不是用有限测试代替全F。

## 5. 同一真场的不确定性：保留 outgoing 结构和外根移动

直接把 [S1] 全部A_H误差视为任意噪声，会在源尺度sigma放大后只给很粗的delta_u界。
本轮没有重新拟合候选或压低原残差；改为保留造成误差的那个实际W的完整系数结构。

设h0为Utilde的精确P_u根，h1为U的精确P_u根，s=h1-h0，W_b=W(b,mu)。令
 mtilde=Im(Utilde(b+h0))/v。完整根身份给

    m-mtilde = -Im_coeff(gamma_u# W_b)/(alpha v)+e_m。    (20)

证明：沿h0到h1积分，写 P_u Utilde(b+h1)=s+e_P，|e_P|<=L|s|，因为参考根值为零。
真实根使这项等于P_uW(b+h1)。所以
 s=P_uW_b+e_s，|e_s|<=L_u|W(b+h1)-W_b|+L|s|。
另对整个虚部展开：

    m-mtilde=beta P3 s-Im W(b+h1)/v+e_gamma/v,
    |e_gamma|<=sup_path|Utilde_r-gamma_u| |s|。

主项 beta P3 P_uW_b-Im W_b/v 恰等于(20)第一项，剩余全计入e_m。加权Banach代数中同一
微积分、乘法和完整Cauchy界成立；不把复点普通实部当全纯函数，而对系数实虚分量实施。

由(7)、(20)，整个真相位是

    g=H_c mtilde-[H_c/(alpha v)]Im_coeff(gamma_u# W_b)+H_c e_m。 (21)

H_c/(alpha v)=1+(beta/alpha)(u_c-u)P3；源差乘子不能省略。两个P3乘法均完整保留。

### 5.1 e_m 的两类完整上界

令s0b、sHb为已保存的实C0和A_H根差上界，h0b、hHb为两根整段上界，
D_W0、D_WH控制W(b+h)-W_b，D_gamma0、D_gammaH控制Utilde_r(b+h)-gamma_u。
L0、LH为候选根固定点的完整Lipschitz界。则分别有

    E_m,0=|beta|(L_u D_W0+L0 s0b)+D_gamma0 s0b/v+D_W0/v,
    E_m,H=|beta| ||P3||_H(L_u D_WH+LH sHb)
                              +D_gammaH sHb/v+D_WH/v。    (22)

D_W0由全实管W_r界乘h0b给出；D_WH由M_WH (hHb/d)/(1-hHb/d)给出，d=.01。
D_gamma在b处保留全部有限出射/完整平面的一、二阶导数；辅助二阶为-2gamma_u/b。
更高项由完整径向Cauchy导数尾
 M_full/d * x²(3-2x)/(1-x)²（x=hHb/d）覆盖。因此(22)包含非线性根移动，不只冻结线性项。

将(21)的候选多项式截成原前160中点，候选根近似误差、全部径向尾、系数舍入以及160后的
完整多项式余项另计为E0、EH。实际得到

    ||remainder||_C0 <1.363822e-37,
    ||remainder||_(A_9.95) <2.327652e-16。                 (23)

其中EH里根移动的贡献小于2.229823e-16。两个上界作用于同一个剩余函数，可以对每个系数取较小者；
没有说真实残差本身变小，也没有将其负的第67加权系数重新置零。

### 5.2 完整W的系数界和归一化

[S1] 的真实外采样球r*=a+.002给全部系数界及完整向外传播。令Rrot=1.02，
C_*为原保存的Legendre系数上界常数，则

    |(W_b)_n| <= (2n+1) min{ W0,
      C_* (r*/b) min(e^b,e^(b²/(n+1))) [r*/(b Rrot)]^n }。 (24)

W0是整个外实管原界，第二项含全部n的Hankel模平方估计；低高n都保留，不选未知真实系数的符号。
程序在归一化后直接计算(24)，避免先算极小q^n再除的下溢：

    q^(-n-1)|(W_b)_n|
      <=(2n+1)min{ W0 q^(-n-1),
        C_* (r*/a) min(e^b,e^(b²/(n+1))) [r*/(aRrot)]^n }。

用(21)的两个完整P3带状乘法得到B_l^W，包围相应归一q^(2-l)的主W相位系数。
逐项至n=219，其后用单调的(2n+19)t^n、t=rho r*/(aRrot)<1，保留全部尾，得到

    ||normalized leading W phase||_rho <2.800192e-18。     (25)

(23)的整个剩余系数有

    |e_l| <=(2l+1)min(E0, H^-l EH)，

所以高归一系数满足

    |y_n-yhat_n| <=B_(n+3)^W
              +(2n+7)min(E0 q^(-n-1),EH/(qH³)(qH)^(-n))。 (26)

整个rho范数中(26)小于3.050241e-15。这里yhat是原前160中点的精确转换，不假设真密度的
积分迭代已经运行。W是已证明收敛的完整层势函数，本版对其线性结构作包围。

### 5.3 向全部低行和幅度传递

将(26)逐项作用于lambda_hat，并把(19)乘完整||y||_rho，取得lambda_i y的整个误差。
低l=1,2再减去g_l^N的完整(23)--(24)界；最后乘sigma。幅度行是负lambda_3 y。
因此bvec的包围同时含真正的W、两个精确外根、全部无限角尾和伴随截断误差。

(16)乘这个完整bvec给

    |delta_zeta_x| <3.230317e-12,
    |delta_zeta_y| <2.096236e-13,
    |delta_u|      <1.138828e-9，                          (27)
    |delta_z|_1   <3.439941e-29。

raw的带符号区间均包含零；未认证其方向，不把区间中点当作已求得的真参数值。
代回完整Y+Xdelta_z-Qdelta_u后

    ||delta_kappa||_rho <2.738129e-10。                     (28)

利用保存的四列中点与全系数误差，而不是对(28)简单乘最坏Cauchy因子，得到更实用的全实界

    ||delta_kappa||_C0       <8.003630e-10,
    ||grad_S delta_kappa||   <6.280821e-8,
    ||Hess_S delta_kappa||   <8.203816e-6。                 (29)

逐项使用 [S2] 的大圆导数界n、n²。完整误差的几何和分别为
 1/(1-t)、t/(1-t)²、t(1+t)/(1-t)³，t=1/rho；有限列按其实际n求和。
因此(29)覆盖整个无限尾，不是220系数模型的几何估计。

## 6. 更新的物理可接纳性：不是新F=0

由(14)--(15)定义精确的、可以用完整收敛算子恢复的增量。置

    R_-^new=R_-^c+delta_kappa,
    u^new=u^c+delta_u, z^new=z^c+delta_z。                  (30)

(14c)保持kappa_36=10^-6。内壁实解析、严格正且为嵌入径向面；(27)保证Re z^new>0，源不是
意外退回z=0。a_inc系数仍一、b_inc虚系数仍v，固定k,d及中心均不变。

把(29)加到当前几何的d0,d1,d2，代入 [S2] 已展开的完整弱奇核估计，得到

    ||2K_(Gamma_new)|| <0.821484,
    ||B_(Gamma_new)^-1|| <11.203427。                      (31)

没有假设新几何的曲率由C0小性控制；(29)提供了所需完整二阶界。

为使构造不依赖一个尚未验证的形状逆，定义

    Utilde_new=Utilde+delta_u phi3(r)P3+delta_z exp(ir mu)。 (32)

phi3-b_inc为出射函数，因此(32)仍是原q_(u^new,z^new)加出射散射。用当前有限场在内径向圆
|r-a|=.01上的完整Cauchy主控及(29)，直接得到其在新内壁的全迹上界

    ||Utilde_new|Gamma_new|| <4.356111e-9。                (33)

详细估计为旧r_-界，加当前场在内管的一阶径向界乘||delta_kappa||，再加
 |delta_u| sup|phi3(a+kappa_new)|+|delta_z|；phi3(a)=0、phi3'(a)=s0，剩余用完整Cauchy尾。
(33)是保守的更新可接纳性上界，不是已计算的新残差值，也不据此判断比旧值好或坏。

用(31)的完整Neumann级数校正(32)，得到唯一真实原源内Dirichlet场U_new，整个内迹精确为零。
它在外实管的场与径向导数由完整积分核上界控制。在同一原管[b-10^-6,b+10^-6]内，对
P_(u^new) U_new，辅助部分仍准确为phi0/alpha；非辅助部分的完整投影扰动小于5.842892e-7。
参考两个端点的绝对值大于9.9999985689e-7；全管径向投影导数大于0.9999989。
因此整张新的外实根存在、唯一且光滑，保持严格嵌套和连通外域。

(30)--(32)是本版已经定义且证明可接纳的非线性更新候选，输入中没有非物理额外入射。
然而本版未数值计算新密度积分，也未求新外复迹及其全部系数。没有把预校正输出写回冻结候选，
没有将这个更新接受为一个成功的非线性Newton步或新物理双零点。

## 7. 仍缺的恰是哪一项，而不是把冻结块当当前导数

在合法实根邻域定义完整非线性剩余映射

    T(kappa,u,z)=( all positive normalized coefficients of
         Im_coeff(gamma_c# F^flat(kappa,u,z)), kappa_36-10^-6 )。

F^flat来自当前实际内问题及其精确P_u外根。只要保持第2节正权条件，T=0当且仅当完整F=0和幅度成立。
这并不把无限正系数压缩成几个有限测试。若使用匹配范数，必须再指定共同合法的较低复域；
本版不假定T在所有更新几何的原固定宽度上都具有同一有界导数。

令J_model的正相位块为(14a,b)左侧的负号、幅度块为第36评价。本次精确解满足

    J_model Delta = -T(current)。

在真实共同可用域中，代数上应有

    T(current+Delta)
      =[DT(current)-J_model]Delta
       +[T(current+Delta)-T(current)-DT(current)Delta]。  (34)

两项均尚未以能闭合迭代的有效匹配范数同时包围。尤其(13)的u列只是冻结相位喷射，
不是当前非球源响应；(31)的内问题逆也不是实两墙形状逆。

真实导数应从全部层势求导：Dphi=B^-1(Dr_--(DB)phi)、DW=(DV)phi+V Dphi，再包括外根移动。
Pu自身依赖u，故外根微分也保留 -(delta_u)Im(U)/(alpha v)；换标签还有(DC)F。
谱表示的(DB_R)F、(DQ_R)F不能与层势B混同，正权通量的(Dw)g项见(10)。

本次没有证明(34)收缩、没有报告新全F=0或全部c_fin=0。现有R026完整图按原前件和作者候选状态保留；
当前有效幅度能否进入其可数值验收的邻域，仍需真正的当前DF和无限形状尾控制。

## 8. 第5轮短决策检查

相对campaign启动，第1轮新增了混合源定性分支；第2--4轮建立了一个非零幅度候选、整个真内场、
有效匹配域并严格拒收原冻结点。本轮进一步把完整真残差的源、幅度及全部正低行纳入有证书的
预校正，并保证其更新可接纳；不是再解一个相容根。终端仍未前进到纯平面波，新增有限幅度F=0
也尚未验收。继续此对象，但下一步必须以包含整个内校正的当前Jacobian有限头和完整移动尾
检验(34)，不能再以冻结矩阵的一个更好条件数或更小有限行残差充当进展。

## 9. 执行、复现和范围

新近似生成器实际执行；输出全220项的四列与三条伴随列、生成日志均保存。它的浮点部分仅为
不可信近似，源相位和生成舍入的偏差由标准库验算器的完整残差重新包围。旧源根与旧主流程未重跑。
原实际生成器另按原字节保存；可移植入口只改变路径和删去不影响数值的未使用诊断读取。

certify_flux_border.py仅用标准库及原字节区间助手。先验证所有输入哈希，再导入助手；不调用其run/main。
structured_forcing.py保留全W的系数相关性；step_admissibility.py只检查已定义模型更新的物理可接纳性。
对每个对外显示的主要数值门，代码用整数端点作严格比较；decimal_preview不是权威区间端点。

两次最终验算属于同作者重放，不是非作者审查。没有实际评估无限密度积分或完整矩阵级数的全部项；
它们的精确解用已经证明收敛的算子定义。有限近似列、其完整残差、尾误差和相应收敛界则已计算。
没有新双零壁、一般唯一性或原系数一平面波反例；源仍混合，不能通过除以一个非零z删除辅助源。

发布与数学分开。当前GitHub48项工具只提供读/搜索，无仓库或PR写入；无写请求、无新提交、
无本轮服务端安全拒绝，也没有绕过。完整本地检查点与未发布待办保留。旧版本、R015、PR91、
main/control、权限、CI均不修改。独立审查及本地RH都未运行。

    CURRENT_NONLINEAR_POSITIVE_FLUX_IDENTITY = PROVED_FOR_THE_ACTUAL_ROOT
    NONCONSTANT_PHASE_ZERO_IFF_FULL_F_ZERO = PROVED_WITH_POSITIVE_WEIGHT
    COMPLETE_FROZEN_SOURCE_AMPLITUDE_BORDER = CERTIFIED_INVERTIBLE
    COMPLETE_TRUE_FORCING_AND_INFINITE_TAIL_INCLUDED = true
    PROPOSED_UPDATE_ORIGINAL_SOURCE_AND_GEOMETRY = ADMISSIBLE
    PROPOSED_UPDATE_TRUE_INNER_TRACE = EXACT_ZERO_BY_FULL_LAYER_SERIES
    PRECONDITIONER_IS_CURRENT_DF = false
    CURRENT_DF_DIFFERENCE_AND_NONLINEAR_CLOSURE = NOT_CERTIFIED
    NEW_DOUBLE_ZERO_OR_ALL_c_fin_ZERO = NOT_CERTIFIED
    ORIGINAL_PLANE_WAVE_TERMINAL = UNRESOLVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE

CAMPAIGN_ROUND = 5/20
WEB_SESSION_STATE=CONTINUE
