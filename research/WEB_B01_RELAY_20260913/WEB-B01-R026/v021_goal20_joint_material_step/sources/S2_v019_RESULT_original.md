# WEB-B01-R026 / v019_goal20_current_source_jacobian
# GOAL20 第6轮：当前真源导数、原预条件器的实际非小扰动与源列更新后的完整增广修正

日期：2026-09-15。
CAMPAIGN_ID=WEB-B01-GOAL20-20260915；CAMPAIGN_ROUND=6/20。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT。
INDEPENDENT_AUDIT=NOT_RUN；LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
INPUT_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47。
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED。

## 0. 接续、净增量与未完成项

固定 v015/M256 的64项内壁和原 u,z。v016/v017 已用完整层势定义其真实内 Dirichlet 场 U，
v017 已严格证明当前外实根上的整个 F 不恒零。v018 解的是冻结几何和冻结源列的增广模型，
明确没有证明其等于当前导数。本稿从这个差接续，不重新找根、重跑两壁预测器或重证 R026 图。

本轮取得：

1. 原三条整入射的当前非球内 Dirichlet 响应 A,B,P 均以完整层势校正构造并认证。
   在固定同一几何上，U=A+(u+i/10)B+zP 是精确身份。全部源响应不是有限配点场。
2. 在已合法 A_H、H=9.95 中，认证外根移动后的全部三个真实源导数，保留投影的 u 导数。
3. 相同坐标下，原 v018 逆作用于“当前源列替换”误差的源子块范数严格大于1.1394。
   因而该原 sup 范数的直接 Neumann 小扰动门不能靠更紧上界变为小于1。
   这是当前实际场上的预条件器反检验，不是当前完整导数不可逆或物理解不存在。
4. 以这些真源列替换旧列，保留完整冻结几何 G，新的增广系统有完整无限维逆。
   它同时解所有高行、两个正低行和幅度条件；新的有限 Schur 行列式与逆已认证。
5. 对这一步的整个源参数盒，内壁固定时的真实非线性余项已给全函数上界。

仍未完成：当前几何列与冻结几何列的差、纯几何及几何—源混合余项、联合迭代。
本稿不称 J_hybrid 为完整当前 DF，不接受新的 F=0，不裁决纯平面波终点。

## 1. 准确物理对象与三个源响应

使用 y=kX、r=|y|、mu=d·y/r。a,b,alpha,beta 采用第1轮原整数区间，原常数不重求：

    b-a=2pi, q=a/b, alpha=-1/(ab), v=1/10,
    a_inc=-iH_0(a)j_0(r), b_inc=-iH_3(a)j_3(r)P_3(mu),
    p_d=exp(i r mu), c=u+i v,
    q_(u,z)=a_inc+c b_inc+z p_d.

当前实内壁 R=a+sum_(n<64) kappa_n P_n 及 u,z，始终绑定
candidate_M256_original.json 原字节。大致 u=1.54539561254054、
z=(3.0016113+3.5484602i)e-23；这些只标识输入，不是新参数验收。

记 A,B,P 是该内障碍物对 a_inc,b_inc,p_d 的真实总场，全部内迹零，只有散射部分 outgoing。
真实外域唯一性给 U=A+cB+zP。整个外根 r0=b+h 是 P_u U(r0,mu)=0 的近根，其中

    P_u V=(Re_# V-(u/v)Im_# V)/alpha.

# 始终是系数 Schwarz 反射。在实球面与通常实虚部相同；复域上不使用点态非全纯实部。
该根与 v017 的真根是同一个：内障碍物、原源及其真实解没有改变，实管内根唯一。
F=U(r0)=c m，m 实系数；g=Im_#(gamma_c# F)=H_c m，其中

    gamma_c=alpha+beta(u_c+i v)P3, u_c=1.545345,
    H_c=alpha v+beta v(u_c-u)P3.

v018 的完整正权 Green 身份仍适用，所以整个正阶相位零等价于整个 F=0。
离零时 D(∫wg)=0 仍含 ∫(Dw)g。本文只在这个完整约化中使用正阶目标。

### 1.1 三条当前响应的构造，不改变原源

新点算术生成器只在当前固定内壁上生成384项出射近似，不拟合形状或源：

    Ahat=phi0+sum_(n<384) a_n H_n(r)/H_n(a) P_n,
    Bhat=phi3 P3+sum_(n<384) b_n H_n(r)/H_n(a) P_n,
    Phat=exp(ir mu)+sum_(n<384) p_n H_n(r)/H_n(a) P_n,
    phi_l=j_l(r)y_l(a)-y_l(r)j_l(a).

所有已存十进制数按准确有理数接受为近似输入；不相信配点方程或生成器舍入。
phi_l-(-iH_l(a)j_l(r))=i j_l(a)H_l(r)，故这三个有限场具有准确的原入射和真实出射散射。

对每条近似，整个内迹 r_A,r_B,r_P 用512位向外 Chebyshev-l1运算验证。
径向 Taylor 到20阶、角多项式全部保留，完整径向 Cauchy 尾与整个平面角尾另行包围。
复旋转半径1.02的有限多项式误差按其最高次数1643加权，无穷尾在新复域重新估计。

安全外取整结果：

| 场 | 整个内迹 C0 上界 | 旋转半径1.02的整个内迹上界 |
|---|---:|---:|
| Ahat | 8.142e-42 | 8.118e-39 |
| Bhat | 6.851e-42 | 5.173e-39 |
| Phat | 1.375e-41 | 1.290e-38 |

当前几何的层势 B_Gamma=I/2+K_Gamma 及其复旋转族，正是 v016/v017 已验证的完整算子。
其逆作用于全部边界函数，不只三个源。定义

    A=Ahat-V_Gamma B_Gamma^-1 r_A,
    B=Bhat-V_Gamma B_Gamma^-1 r_B,
    P=Phat-V_Gamma B_Gamma^-1 r_P.

每个逆均为已经证明收敛、尾误差明确的 Neumann 积分级数。于是整个内迹准确零，PDE和出射性保留。
本次没有数值执行这个无限积分级数；数值执行的是近似生成和完整误差/算子界验算。
Uhat=Ahat+cBhat+zPhat 是对同一 U 的更精确表示，不是新的几何或源候选。

## 2. 直接层势矩：避免把密度误差当成任意外场噪声

为了认证敏感的 u 列，本稿不再经一个近观察球二次估计全部角系数，而直接使用真实层势的完整矩。
G=e^(i|x-y|)/(4pi|x-y|)，V_Gamma=D_G+lambda S_G，lambda=1/(2a)。
令 D=sqrt(R^2+(1-mu^2)(R')^2)，phi 为同一层势密度。轴对称性由数据及逆的唯一性保持。

完整球函数加法式及方位平均给，对全部 r>max R，

    W(r,mu_x)=sum_(l>=0) W_l(r)P_l(mu_x),
    W_l(r)=i H_l(r)[ (A_l)_l - (2l+1)/(2l-1) (B_l)_(l-1) ],             (2.1)

第二项在 l=0 解释为0，括号下标为完整标准 Legendre 系数，

    A_l(phi)=phi [R^2 j_l'(R)+lambda R D j_l(R)+l mu R' j_l(R)],
    B_l(phi)=l phi R' j_l(R).

证明：nu dS=(R^2 omega-R grad_S R)domega；对 j_l(R)P_l 求真正空间法向导数，得到
R²j_l'P_l-j_l grad R·grad P_l。使用
(1-mu²)P_l'=l(P_(l-1)-mu P_l)，完整保留切向一项，便得(2.1)。
球函数加法式先在真实分离的点成立；全角界与正常收敛随后给所用复域延拓。
没有在一个复杂球面上对未证明可达的点直接套积分核。

若 f 在 E_s、s=1.02 上全纯且 |f|<=M，则 Chebyshev 尾及 Legendre L2 正交性给

    |f_n| <= 2 sqrt(2n+1) M s^-n/(1-s^-1).                         (2.2)

具体地，减去次数<n的 Chebyshev 和，再用 ∫|P_n|<=2/sqrt(2n+1)。
当前密度满足 ||phi||_(E_s)<=K_s ||r||_(E_s)，K_s 为原复旋转逆上界；这是原全算子方程的结果。

令 Rb=a+d0(s)，R1=sum n(n+1)|kappa_n|s^(n-1)/2，D_b为原复正常量上界。
P_n' 的正系数递推给 |R'|<=R1。对任意l，完整 j_l 幂级数给

    |j_l(R)| <= Rb^l/(2l+1)!! exp(Rb²/[2(2l+3)]),
    |j_l'(R)| <= Rb^(l-1)/(2l+1)!!
                 [l+Rb²/(2l+3)] exp(Rb²/[2(2l+3)]).                (2.3)

在复径向盘 |r-b|<=d=.01，写正归一 Hankel 多项式为 P_l^H。
准确有限式及 |(P_l^H)'|<=exp(b+d) 给

    |H_l(r)| <= (2l-1)!! (b-d)^(-l-1)
                      exp(d)[|P_l^H(b)|+d exp(b+d)].               (2.4)

这里没有将 outgoing 虚部设为零。
将(2.2)--(2.4)代入(2.1)，(2l-1)!!/(2l+1)!!准确变成1/(2l+1)。
程序对 l<192 保留逐项界。尾部使用 t=H Rb/[(b-d)s]<1，H=9.95，以及

    sum_(l>=N) sqrt(2l+1)t^l
      <=t^N sqrt((2N+1)/(1-t)^2+2t/(1-t)^3).                       (2.5)

Hankel归一模的整个尾用 |P_l^H(b)|<=exp(b²/(l+1))，其正项证明已在v014展开。
故完整层势映射的 A_H 范数每单位旋转密度小于52097.320；每单位旋转边界缺陷小于2195230.430。
原同一 W 因此取得上界1.638e-20，而三条新近似的校正更小。采用第1节的精确线性组合后，
U 的新表示误差、外根误差及其导数由完整原始端点计算，见源导数证书。

本节没有改变 W 或真实物理解，只给适合源导数认证的直接矩估计。所有模态在(2.1)、(2.5)中保留。

## 3. 当前真实源导数：外根和投影一起微分

固定内壁，源增量为 du, dz=dx+i dy。真实 Euler 场增量正是

    E=B du+P dz.

记在当前精确外根上 A_r=U_r（这里 A_r 是记号，不指第1节 a_inc 响应的导数），
并在本节简写为 a_r；d=P_u a_r。外根微分为

    dh= -[P_u E-du*m/alpha]/d.                                    (3.1)

第二项来自投影对u的导数，不能省略。
因为 m=Im_# F/v、g=H_c m，有完整恒等式

    Dg=H_c/(alpha v d) Im_#(a_r# E)
        +[H_c Im_#(a_r)/(alpha v d)-beta vP3]m du.                  (3.2)

在所用A_H中d与1之差范数小于.01，逆用完整Neumann级数包围。
因此三个实际源列为

    C_u=factor Im_#(a_r# B)+(factor Im_#a_r-beta vP3)m,
    C_x=factor Im_#(a_r# P),
    C_y=factor Re_#(a_r# P),
    factor=H_c/(alpha v d).                                        (3.3)

证明(3.2)：将(3.1)代入 Im(E+a_r dh)/v；
Im(E)d-Im(a_r)P_uE=Im(a_r#E)/alpha，余项来自m du和D H_c=-beta vP3 du。
没有在离零场上用F=0；m及其全部高尾在公式中保留。

### 3.1 数值证据的作用域

源导数接受门使用全部源近似、完整层势校正、真外根球、径向 Taylor全尾和 A_H 系数代数。
另在无权代数独立计算同一个当前根，以同时保留实误差与解析误差。两种代表多项式的差全计入。
全正相位不是前若干行。代码输出每列的完整有限多项式中点及一个控制所有剩余系数的范数球。

这里得到的是当前导数的三个**完整源列**；不是全部形状列，也不是一个有限采点Jacob矩阵。
字段 all_geometry_columns_certified 和 current_complete_DF_inverse_certified 均保持 false。

## 4. 原预条件器在当前真源方向上的具体非小性

使用与v018完全相同的坐标：(1e17 dx,1e17 dy,du)、两个低行乘1e17、幅度行kappa36。
冻结几何块为G=G(u_c)，其完整逆与伴随误差直接复用；G仍不是当前几何导数。
将(3.3)的全部源列代入第5节的Schur构造，得到 B_cur。令 B_old 为v018的原完整Schur块。
认证给

    1.13943 < ||I-B_old^-1 B_cur||_infinity < 1.13945.                (4.1)

实际向外区间约为1.1394395897048073。完整矩阵和端点在raw，不从显示小数决定不等号。

(4.1)为何直接相关：在输入几何速度为0的源子空间，旧完整增广逆作用于当前源列差后，
其源坐标输出正是这个3x3误差矩阵（总体符号不影响范数）。所以在上述未改的乘积sup范数中，
旧完整预条件器的直接 Neumann 差范数至少为(4.1)，不可能通过“补上更紧上界”变成小于1。
这一结论不需要先知道几何列；几何输入为0时它们根本没有进入测试。

这是一次真实当前场的反检验。它不证明完整当前DF不可逆，不阻止换预条件器、换等价范数或用尺度法，
也不证明物理分支终止。本文实际采用下面的源列更新，而不继续使用已经被(4.1)否定的同一门。

## 5. 源列更新后的完整高/低/幅度系统

对j=u,x,y，把C_j的第l个Legendre系数乘q^(2-l)，高行l=n+3记为P_H,j，低行l=1,2记为P_L,j。
准确定义

    J_hyb(k,lambda)=(-Gk+P_H lambda,
                      -A_low k+P_L lambda, k_36).                  (5.1)

lambda中的x,y是物理源增量；有限矩阵显示时按第4节缩放。A_low仍为完整冻结几何的两个低行。
这个混合算子几何列冻结，源列当前；既不是全冻结模型，也不是完整当前导数。

对当前整个正相位y_H,g_low，令Y=G^-1 y_H。解 J_hyb Delta=-T_current 先给

    k=Y+G^-1P_H lambda,
    (P_L-A_low G^-1P_H)lambda=A_low Y-g_low,
    (G^-1P_H lambda)_36=-Y_36.                                     (5.2)

所有无限高行都在(5.2)内。相应三个实源未知的矩阵就是 B_cur。
每列属于配对解析空间：H=9.95、rho=1.002、rho<qH。完整Chebyshev误差e满足

    sup_n rho^n |q^(-n-1)e_(n+3)|
       <=[2/(1-rho/(qH))+7]/(qH^3) ||e||_(A_H).                    (5.3)

通过512项准确Chebyshev-Legendre多项式转换，所有其余函数误差由(5.3)进入高范数。
对低泛函，使用v018的三个完整伴随（A_1G^-1,A_2G^-1,e_36G^-1）。
其220项近似和完整伴随误差不重算。对同一误差函数的第l项，使用

    |e_l| <=(2l+1) min(E_real, H^-l E_analytic).                     (5.4)

这不是在不同函数间取较小误差。两套多项式中点在整个实段的差也已加入E_real。
伴随截点之外的全部误差按其已认证对偶范数乘完整高右端范数进入结果。

### 定理5.1：完整混合增广逆及其对当前真残差的修正

认证得到

    500637.965712 < det B_cur < 500637.965715,
    ||B_cur^-1||_infinity <388.833.                                 (5.5)

例如矩阵中点约为

    [ 419329.04378496,  -363443.28951672,  -15.7695845242374 ]
    [-1242180.13009570, 1077091.93501899,   44.1315418527908 ]
    [ .173434117009308, .310580836815410, 1.058834930165194e-6 ].

这只是便于阅读的中点；所有证明使用完整整数端点。(5.5)与完整G逆联合，给(5.1)的有界双侧逆，
不是只验证有限矩阵而忽略无限尾。388.833仅为这个有限Schur逆界，不能改名为完整DF逆界。

以第1节同一真实U的完整相位作右端，(5.2)的唯一解有

    |du| <3.055552e-15,
    |dx| <6.921666e-37, |dy|<4.906890e-37,
    ||k||_(rho,sup)<8.465782e-11,
    ||k||C0<7.848402e-10, ||grad_S k||C0<5.877495e-8,
    ||Hess_S k||C0<4.444048e-6,
    k_36=0 exactly.                                               (5.6)

这些增量由完整算子和真右端定义；区间包含0，不将中点或端点当作精确更新。
几何界以原有限Y近似加完整误差得到：剩余n阶系数用rho^-n界，n和n²加权和全部解析求和。
(5.6)比v018已验证的更新可接纳盒逐项更小，因此它定义的实际新内壁、原源和外实根仍合法；
这只复用那个可接纳盒，不重新计为新的双零构造。新整个外复迹尚未为零。

## 6. 当前源方向的完整非线性余项

本节只固定当前内壁，沿任意满足(5.6)源界的方向lambda(t)=lambda0+t d_lambda，|t|<=1。
真实场准确为U_t=U+tE，E=B du+P(dx+i dy)，但外根仍变化。
令r0为当前真外根，在r0+s处定义

    N(s,t)=P_(u+t du)[U(r0+s)+t E(r0+s)]
          =P_uU(r0+s)+tQ1(r0+s)+t²Q2(r0+s),
    Q1=P_uE-du Im_#U/(alpha v),
    Q2=-du Im_#E/(alpha v).                                       (6.1)

此处完整源仍严格满足固定a_inc系数1与b_inc虚部1/10。三个场的线性组合不会引入新控制源。
Q1和Q2先按真实径向Taylor系数形成，保留辅助主项的准确抵消。
对源盒，Q2中的du²、du dx、du dy三项分别取范数后求和，不能假定它们同号而利用相消。

设d0=N_s(0,0)，其A_H逆已在第3节取得。用全径向系数、完整Cauchy尾和源盒上界，
程序证明s->s-d0^-1N(s,t)在一个A_H球内压缩并自映，对全部|t|<=1一致。
于是存在唯一的完整实系数根s(t)。以下准确微分身份及所有项均使用：

    s'=-N_s^-1 N_t,
    s''=-N_s^-1[N_ss(s')²+2N_st s'+N_tt],
    F''=(U_rr+tE_rr)(s')²+2E_r s'+(U_r+tE_r)s''.                    (6.2)

因此源约化相位g(t)=Im_#(gamma_c#F(t))的整个Taylor余项满足

    ||g(1)-g(0)-D_lambda g(0)d_lambda||_(A_H)<3.997e-26,
    对应完整归一高范数 <5.233e-25.                                 (6.3)

根位移上界为1.867e-19，预条件根映射Lipschitz上界小于5.131e-19。
这些是整个外壁及全部角尾的界，不是少数源测试的界。

必须保留范围：(6.3)固定内壁；不能将它当作内壁也同时改变后的联合余项。
若采用(5.6)的几何增量，整个余项还精确分成

    [D_R T-J_geom]k + R_R + R_lambda + R_mix,
    R_mix=int_0^1 int_0^1 D_R D_lambda T(R+s k,lambda+t d_lambda)
                                      [k,d_lambda] ds dt.          (6.4)

本轮只闭合R_lambda，且J_hyb的源列已经准确等于D_lambda T，所以不再有冻结源列差。
(6.4)的几何导数差、纯几何余项和混合项仍未得到可接受的匹配尺度总界。
不能把这些项写成0，也不能因(5.5)、(6.3)成立就宣称F=0。

## 7. 实际执行、可重放性与影响边界

新源生成器使用mpmath及数值线性代数，仅产生可替换的有理近似；它不承担任何接受结论。
全部接受程序只用Python标准库及原字节整数区间/多项式助手。每条源的完整内缺陷均重新验算，
全部新增矩、移动根、源导数、伴随误差与二阶余项均以向外整数端点计算。
旧root、二阶solver、两壁predictor main、RH与独立审查未运行。

若中间算术/程序修订失败，不保留其结论为接受结果。记录包括：前台超时的未完运行；
一次负幂先下溢导致区间除零（改为先取倒数再作正整数幂）；
对称源盒的混合项必须先逐项取范数的修正。最终结果与这些未接受运行分目录保存。
这是同一作者的检查和重放，不是新独立审查。

当前冻结几何、原u,z和真实U均未改变；新响应近似只是同一场的新表示。
v017对当前F非零的结论仍保留。第1轮混合源定性分支没有被回滚。
新修正满足完整混合线性系统，但没有被实际联合非线性求解接受为双零点。

下一具体义务是针对已修复源列的J_hyb，计算当前真实几何列（含完整内Dirichlet校正）与全部尾，
并完成(6.4)剩余项的联合闭合。不得再次用第5轮原源列或(4.1)已否定的同一sup门。
当前量词仍是辅助混合源附近；原固定k,d、系数一纯平面波终点未取得。

    CURRENT_ORIGINAL_SOURCE_COLUMNS = FULL_FIELD_AND_MOVING_ROOT_CERTIFIED
    OLD_DIRECT_SUP_NORM_NEUMANN_SOURCE_TEST = STRICTLY_FAILS
    HYBRID_FULL_HIGH_LOW_AMPLITUDE_SYSTEM = CONSTRUCTIVELY_SOLVED
    HYBRID_EQUALS_FULL_CURRENT_DF = false
    SOURCE_ONLY_COMPLETE_NONLINEAR_REMAINDER = CERTIFIED
    GEOMETRY_AND_MIXED_NONLINEAR_CLOSURE = NOT_CERTIFIED
    NEW_PHYSICAL_DOUBLE_ZERO = NOT_CONSTRUCTED
    ORIGINAL_PLANE_WAVE_TERMINAL = UNRESOLVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE

CAMPAIGN_ROUND = 6/20
WEB_SESSION_STATE=CONTINUE
