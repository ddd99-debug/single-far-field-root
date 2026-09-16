# WEB-B01-R026 / v020_goal20_material_geometry_jacobian
# GOAL20 第7轮：当前非刚性几何导数的整壁认证、混合逆的实际非小性与完整秩一修复

日期：2026-09-16；CAMPAIGN_ID=WEB-B01-GOAL20-20260915。
CAMPAIGN_ROUND=7/20；MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT。
INDEPENDENT_AUDIT=NOT_RUN；LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
INPUT_REMOTE_HEAD=1362f50855041b9506a5b96a18ef6ee3ddfebb15。
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED。

## 0. 本轮关闭的义务与没有关闭的义务

v019已认证当前三个源列，但全部几何列仍冻结。本稿保持同一M256内壁、原u,z和真实总场，
对一条明确的非刚性、保幅度方向xi，计算并认证**当前真实几何导数的整个外场和约化相位列**。
不是只给配点Jacobian，也不把一个未经估计的内法向误差忽略。

关键新恒等式是

    D_R U[xi] = Vhat - E_R e - (D_R E_R)[xi] r,
    e=Vhat|Gamma + Uhat_r|Gamma * xi,
    r=Uhat|Gamma。                                                   (0.1)

E_R是当前完整出射Dirichlet传播，边界数据用固定球面标签拉回。两个误差项都数值包围。
其中传播的几何导数通过保留全部弱奇核、法向、面积的复参数族和Cauchy积分界控制；
没有先假设U-Uhat的边界正常导数已经可用。

在v019相同的乘积范数中，J_hyb^{-1}(D T-J_hyb)沿这个真实几何方向的必要比值严格大于5983。
所以只替换源列后，同一直接Neumann小扰动门仍不成立。这个结论不证明当前完整导数不可逆。
本轮进一步实际替换这一条几何列，认证秩一分母在(1.591168245095,1.591168245098)，
由此构造一个新的、完整高/低/源/幅度系统的有界双侧逆。

**没有取得新的F=0。** 新逆只在xi方向和三个源方向上等于当前导数；其余几何方向仍冻结。
新源修正盒还比v019已验的源盒大，不能移用旧源二阶余项数值。没有接受非线性更新或改变冻结候选。
本稿不是一般纯平面波唯一性或反例；目标保持未完成。

## 1. 固定的物理对象、方向与空间

使用y=kX、r=|y|、mu=d·y/r。准确沿用第1轮冻结常数：

    b-a=2pi, q=a/b, s0=-a^-2,
    alpha=-1/(ab), beta=phi3'(b)>0, v=1/10,
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a), H_l=j_l+i y_l,
    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu),
    a_inc=-iH0(a)j0(r), b_inc=-iH3(a)j3(r)P3(mu)。                   (1.1)

k,d、源中心、a_inc系数1及固定虚系数v均未改变。原内部R^c=a+kappa^c是64个准确有理系数，
kappa^c_36=10^-6。所有候选字符串均解释为其准确有理数，而不是任意重新四舍五入的显示值。

本轮Uhat采用v019已保存的三个384项出射近似的准确组合：

    Uhat=phi0+(u+i v)phi3 P3+z exp(i r mu)
                    +sum_(n<384) w_n H_n(r)/H_n(a)P_n,
    w_n=a_n+(u+i v)b_n+z p_n。

其整个内迹r的实范数及旋转半径1.02范数来自v019的逐源整壁证书。U=Uhat-E_Rr恰为同一原源的
真实内Dirichlet总场。入射平面指数完整保留；只有散射和后面的几何Euler导数是outgoing。

设Yhat为v018保留的220项第四解列。定义

    xi(mu)=sum_(n<220) xi_n P_n(mu), xi_36=0。                    (1.2)

其准确有理系数是data/geometry_direction_M512.json中的字符串。它们由Yhat再编码，
除第36项外，X_1.002中的完整有理再编码误差严格小于10^-130；不是把有限精度再编码认定为字节相等。

xi不是v019的完整混合步k_hyb，二者被明确区分。它是一个实际可用、保持幅度的有限实多项式方向。
已有全尾误差给

    ||k_hyb-xi||_(X_1.002) <1.151e-18,
    ||xi||_(X_1.002) <8.465782e-11,
    xi_67=7.405078952067769...e-11 >0。                          (1.3)

第一式另计被置零的Yhat_36（约3.565e-33）及上述有理再编码误差。本稿的导数认证首先仅针对xi；不因(1.3)就把它
冒充任意方向或完整k_hyb的认证。当前源和几何始终不变，(1.2)只定义求导方向。

使用先前的两类空间：

    A_H={sum c_n T_n : sum H^n|c_n|<infinity}, H=9.95,
    X_rho={x: sup rho^n |x_n|<infinity}, rho=1.002。              (1.4)

X使用Legendre系数，A使用Chebyshev系数；qH>rho>1。实范数证书中的多项式误差只标作C0误差，
不会被升格为完整Chebyshev-l1正则性。

在当前精确外根r0=b+h上，P_uU(r0)=0，P_uV=(Re_#V-(u/v)Im_#V)/alpha。令

    F=U(r0)=(u+i v)m, gamma_c=alpha+beta(u_c+i v)P3,
    u_c=1.545345, H_c=alpha v+beta v(u_c-u)P3,
    g=Im_#(gamma_c# F)=H_c m, d=P_uU_r(r0)。                      (1.5)

#是系数Schwarz反射，不能用复杂点的普通共轭替代。v019已认证d在A_H中可逆。
完整约化T取所有l>=1的q^(2-l)g_l，另加幅度kappa36-10^-6。
v018的正权Green身份仍保留：int w g=0、w>0；只有全部正行确为零才恢复g0并得F=0。
离零微分还含int(Dw)g，不把它硬设为零。

## 2. 不需要未认证内法向的准确几何导数

对固定源的实径向族R_t=R^c+t xi，保持Uhat这个空间函数不变。定义

    r_t(omega)=Uhat(R_t(omega),omega),
    E_t=V_(Gamma_t) B_(Gamma_t)^-1,
    U_t=Uhat-E_t r_t。                                           (2.1)

E_t的输入始终按同一个omega标签拉回。V为双层加lambda单层，lambda=1/(2a)，
B=I/2+K是完整外侧迹算子。第3节给本次实际族的统一逆及解析性，因此(2.1)在共同外域可微，
实t时整个内迹为零且散射出射，真实外Dirichlet唯一性识别其物理身份。

在固定观察点作Euler导数：

    Udot=-E'_0 r_0-E_0[Uhat_r(R^c)xi]。                           (2.2)

生成器给一个纯出射有限近似

    Vhat=sum_(n<512) v_n H_n(r)/H_n(a) P_n(mu)。                    (2.3)

它的系数只是待验数据。令bhat=Vhat|Gamma、e=bhat+Uhat_r(R^c)xi。
Vhat本身在整个外域出射，故E_0bhat=Vhat。代入(2.2)恰得(0.1)。这证明了：
**导数的认证只需整个e和E'_0作用于整个旧r；不需要先对旧r校正场求一个未经控制的边界正常导数。**

也可写成完整材料算子微分：phi=B^-1r，

    phi'=B^-1(r'-B'phi),
    Udot=-(V'phi+Vphi'),
    phi''=B^-1(r''-B''phi-2B'phi'),
    U''=-(V''phi+2V'phi'+Vphi'')。                              (2.4)

B'、V'包含核、法向、面积的全部变化。(2.4)只是后续二阶接口，本稿没有由它虚报当前全非线性
余项的数值闭合。以下直接以复材料族包围(0.1)的E'_0r，避免丢项。

## 3. 本次材料族的完整解析域与Cauchy导数界

取复正交旋转Q_theta。对实omega参数球，把R_t和xi同时拉回为R_t(d·Q_theta omega)。
对|Im theta|<=log s、|t|<=T，以准确系数和定义

    d_j=sum n^j|kappa_n^c|s^n +T sum n^j|xi_n|s^n, j=0,1,2。       (3.1)

三角多项式最大模与先前已证的单位大圆导数n,n²给完整C0/C1/C2界。
复参数曲面仅是估计工具；只在实t上解释为物理障碍物。

对拉回核的两点，h=|omega-eta|，准确有l²=(R_x-R_y)²+R_xR_y h²。
令

    zL=2d0/a+(d0/a)²+(pi*d1/(2a))²,
    zD=2d0/a+(d0/a)²+(d1/a)²,
    Dmin=a sqrt(1-zD), Dmax=a sqrt(1+zD), A=(a+d0)Dmax,
    eL=zL/(1+sqrt(1-zL)), dD=a*zD/(1+sqrt(1-zD)),
    es=[pi*d1²/4+(a+d0)pi²(d2+d1)/8]/[Dmin*a²(1-zL)]
                                          +dD/(2aDmin)。        (3.2)

代码以355/113作pi的向上界。所有z均严格小于.01，l、D取与参考正平方根相连的单值全纯分支。
真实弦比t_sec=((y-x)·nu_y)/l²满足|t_sec-lambda|<=es。其近对角估计先约去h²，
不将当前非球的弱奇项置零。完整边界核是

    exp(i l)/(4pi) [i t_sec+(lambda-t_sec)/l] R_yD_y。            (3.3)

使用int_(S²)h^-1=4pi，得到

    ||2K||<=eta=2 exp(2a eL)A[lambda+es+es/(a sqrt(1-zL))],
    ||B^-1||<=2/(1-eta)。                                       (3.4)

在所有参数上核受同一个可积C/h函数控制；离对角全纯，故积分算子范数全纯。
统一Neumann级数给B^-1全纯。至此没有要求密度的旋转解析性为假设；它由同一个全算子族导出。

### 3.1 匹配外复域中的完整传播

保留v019准确层势矩：

    (V phi)_l(r)=iH_l(r)[(A_l)_l-(2l+1)/(2l-1)(B_l)_(l-1)],
    A_l=phi[R² j_l'(R)+lambda R D j_l(R)+l mu R' j_l(R)],
    B_l=l phi R'j_l(R)。                                       (3.5)

l=0的第二项为零。R'、D和面积已在(3.5)中，不忽略切向法向项。
所有Legendre系数是完整函数的系数。旋转界M对其给

    |f_l|<=2sqrt(2l+1) M s^-l/(1-s^-1)。                        (3.6)

这由Chebyshev尾逼近和Legendre L2正交性得出。
令Rb=a+d0、Rp=sum n(n+1)|kappa_n^c+txi_n| s^(n-1)/2，mu模上界m_s=(s+s^-1)/2。
完整j_l幂级数及H_l有限式给

    |j_l(R)|<=Rb^l exp[Rb²/(2(2l+3))]/(2l+1)!!,
    |j'_l(R)|<=Rb^(l-1)[l+Rb²/(2l+3)]exp[Rb²/(2(2l+3))]/(2l+1)!!,
    |H_l(r)|<=(2l-1)!!(b-d)^(-l-1)e^d[|P_l^H(b)|+d e^(b+d)]     (3.7)

于|r-b|<=d=.01。分母双阶乘相消成1/(2l+1)。代码逐项计算l<192，其后使用

    tH=H Rb/[(b-d)s]<1,
    sum_(l>=N)sqrt(2l+1)tH^l
      <=tH^N sqrt[(2N+1)/(1-tH)²+2tH/(1-tH)³]。                 (3.8)

这包围整个无穷角尾，不是把192视为物理截点。

对实际方向xi、s=1.02、T=128，严格得到

    eta<0.968328,
    sup_(|t|<=128) ||E_t||_(rotated datum -> A_9.95, |r-b|<=.01)
                                                        <3301426。 (3.9)

于是对固定材料数据r，Cauchy公式给

    ||E'_0 r||_(A_H,disk) <=3301426 ||r||_rot/128。               (3.10)

这不是冻结E，也没有使用有限差分。导数的完整定义可由Cauchy积分与各t处的全Neumann级数恢复。

### 3.2 实外管的更锐界

对s=1、T=2048，同样有eta<0.876517。在实外观察管[b-.01,b+.01]，x实而y可因t复化：
取g=b-.01-a、zE=2d0/g+(d0/g)²、sE=sqrt(1-zE)、

    dE=(2d0+d0²/g)/(1+sE), Cvec=(1+d0/g)/sE,
    Vnu=(a+d0+d1)/Dmin。

对整个面积积分可保守使用

    ||V_t|| <= A e^dE[(Vnu*Cvec+lambda)/(sE*g)
                                           +Vnu*Cvec/(sE*g)²]。

乘B逆后sup||E_t||<2.398410。因此实外管内||E'_0r||<=2.398410||r||C0/2048。
两个导数界针对同一几何方向、同一数据，只是在不同输出范数中选用不同的合法Cauchy参数圆。

## 4. 整壁导数载荷误差与整个当前Euler场

出射近似(2.3)由当前非球512个配点产生，但配点只生成猜测。接受门重新处理

    e=Vhat(R^c,mu)+Uhat_r(R^c,mu)xi(mu)

作为整个函数：20阶径向递推、全部Chebyshev系数、512位向外舍入。
有限多项式的次数上界为1862；所有角系数都进入l1误差球。
径向尾使用完整球函数ODE和|r-a|=.01上的全函数Cauchy主控；Uhat_r的尾使用导数级数

    (M_U/.01) x^(J+1)[(J+2)-(J+1)x]/(1-x)²,
    x=||kappa^c||/.01,

而不是错用函数值的尾。平面指数的整个尾在旋转域重新估计，不把无权无穷尾直接乘有限次数权。
得到

    ||e||C0 <9.553e-53,
    ||e||_(rotated 1.02) <8.677e-49。                            (4.1)

结合v019更精确的旧r界、(3.9)--(3.10)和当前E逆，完整(0.1)给

    ||Udot-Vhat||_(real outer tube) <2.274e-44,
    sup_(|r-b|<=.01) ||Udot-Vhat||_(A_9.95) <4.289e-34。          (4.2)

这里包含两个不同误差：E_0e和E'_0r。即使r极小，也没有将后一项删掉。
M=512不是Udot的物理模式截点；(0.1)的两个全层势项恢复所有模式。
没有数值声称已执行无限积分级数的每一项；完整函数通过已证收敛算子和Cauchy积分定义。

### 4.1 可核验的整数卷积加速

新程序不以浮点FFT计算接受量。对整数多项式，选基数2^(8w)大于每个可能卷积系数和，
分别编码正、负部分，四次大整数乘法给准确有符号卷积；没有进位污染。
Chebyshev乘法用T_iT_j=(T_(i+j)+T_|i-j|)/2，分别进行卷积和相关。
加权差频项含H^(-2min(i,j))，其区间中点用于整数卷积、全部误差用后缀绝对和准确累加。
逐项向外误差传播与原慢实现完全相同。新测试覆盖60组无权和16组加权的中点及误差半径一致性。
这些有限代数检查不是PDE独立审查。

## 5. 真实外根上的完整几何列及同范数失败

固定源时E=Udot；当前外根微分恰为

    hdot=-P_uUdot/d,
    D_R g[xi]=H_c/(alpha v d) Im_#(U_r# Udot)。                 (5.1)

(5.1)由完整壁点评价微分得到，不把Udot单独在参考b球的值当作全部导数。
v019当前U_r、d^-1、真根误差与(4.2)一起在A_H中计算。
另计算同一函数的多项式+C0误差表示，用于完整伴随误差，不将C0误差当Chebyshev-l1正则性。

冻结几何列为-K_(u_c)xi，其中K=Im_#(gamma_c# E_sphere gamma_-c)。
球面传播保持全部H_n相位；e0=q、e3=-1/(b² beta)是旧准确恒等式。
定义整个几何差

    e_geom=(positive normalized coefficients of D_Rg[xi]+K_(u_c)xi, 0)。 (5.2)

末项是幅度行0。完整包围包括

    ||D_Rg[xi]||A_H <1.060e-8,
    ||D_Rg[xi]+K_(u_c)xi||A_H <5.472e-9,
    ||normalized high part of e_geom||X_rho <3.697e-11。        (5.3)

A_H误差不是只在有限角点测得。前512个Chebyshev中点准确转换为Legendre；其后的全部误差按

    |f_l|<= (2l+1)min(E_real,H^-l E_analytic),
    ||q^(-n-1)f_(n+3)||X_rho
     <=[2/(1-rho/(qH))+7]/(qH³) ||f||A_H                      (5.4)

处理。分别使用实与解析误差时，两者必须包围**同一个解析多项式中心**，代码显式计入两个中心之差。

让J_hyb为v019完整混合逆的算子，并令eta=J_hyb^-1 e_geom。
用其已有三个完整伴随泛函（两低行和幅度）及完整误差，得到源分量：

    10^17 eta_x in (1.5202253994e-11,1.5202253998e-11),
    10^17 eta_y in (-6.7496875e-12,-6.7496874e-12),
    eta_u in (-5.06556515e-7,-5.06556514e-7)。                   (5.5)

具体上下整数端点在action_final/中。源子空间没有被当作余核满射的新假设；这里确实使用
v019已认证的完整混合系统，对当前一个完整几何差求逆。

取原乘积范数

    ||(k,dx,dy,du)||=max{||k||X_rho, |10^17 dx|,|10^17 dy|,|du|}。

由(1.3)、(5.5)，

    ||J_hyb^-1 (D T-J_hyb)(xi,0)|| / ||(xi,0)|| >5983。        (5.6)

严谨解释：(5.6)首先是一个合法方向上的不等式。即使尚未证明D T在整个固定空间有有界延伸，
任何与该真实方向相容的有界延伸也不可能满足同一个Neumann小扰动范数<1。
因此不假定未知完整当前D T已经存在于这对固定宽度空间，仍可排除这个直接验收门。
该结论不证明当前导数不可逆、不证明分支终止，也不否定改用移动域或别的预条件器。

## 6. 实际替换这一几何列：完整秩一逆及新线性修正

选择有界实泛函

    ell(k,lambda)=k_67/xi_67,
    J1=J_hyb+e_geom ell。

ell(xi,0)=1，而三个源方向的ell均为0，所以

    J1(xi,0)=D T(xi,0),
    J1的三个源列=当前三个真实源列,
    幅度行仍为k_36。                                         (6.1)

在ell的核上，几何列仍冻结。没有把一个方向的替换说成全部当前Jacobian。

令eta=J_hyb^-1e_geom，delta=1+ell eta。为实际验证delta，新生成了220项的e67 G^-1伴随近似；
完整残差检查至所有跨截点列228，用X_rho对偶范数取得

    ||e67 G^-1-lambda_hat||X_rho* <4.966e-105。                  (6.2)

再对(5.2)和v019全部当前源列求完整泛函值。若m_e=lambda67 y_e、m_j=lambda67 P_H,j，
则准确有

    eta_67=-m_e +sum_j m_j eta_lambda,j。

这同时保留无限高尾和源坐标缩放。向外计算严格给

    1.591168245095 <delta<1.591168245098。                        (6.3)

由直接两侧乘法，完整逆为

    J1^-1 y =J_hyb^-1 y-eta*(ell J_hyb^-1 y)/delta。             (6.4)

所有因子都是已定义的有界算子/泛函，delta避零，所以这是有界双侧逆，不是有限矩阵截断的逆。
本版不报告一个未经计算的“完整当前DF逆范数”；J1也不是完整当前DF。

对原同一个真残差，v019已定义Delta0=J_hyb^-1[-T(current)]。本轮定义

    Delta1=Delta0-eta*(ell Delta0)/delta。                       (6.5)

于是J1 Delta1=-T(current)，包含所有无限正相位行、两项正低行和幅度条件。
由(1.3)，以Yhat_67/xi_67为准确区间中心（不把再编码误差置零），ell Delta0可包围在1附近；源分量严格满足

    delta_u^1 in (3.1835508e-7,3.1835511e-7),
    delta_Re(z)^1 in (-9.5541465e-29,-9.5541458e-29),
    delta_Im(z)^1 in (4.2419694e-29,4.2419700e-29)。              (6.6)

这些是完整算子定义的唯一线性修正的区间，不是随意选择的更新中点。
它们不同于v019几乎包含零的旧源修正；真正几何列的影响不能继续忽略。
原u仍实，a_inc系数仍1，b_inc虚系数仍1/10，不使用额外许可入射。

**(6.5)尚未应用并接受为新的物理几何。** 本轮没有认证其全部几何增量的共同移动域、
也没有算更新后的整个F。新的du盒大于v019的旧源盒约八个数量级，旧源余项数值界不能照搬。

## 7. 原问题与完整非线性断点

新结果是当前真实几何方向的全场导数、该方向的实际大误差检测，以及已经认证的全系统秩一修复。
不是新增响应几何模型排除，也没有重证旧局部图、重求旧根或声称降低显示残差就是F=0。

只有在拟采用的更新及其共同域确实合法时，才能写

    T(current+Delta1)= [D T(current)-J1]Delta1
        +[T(current+Delta1)-T(current)-D T(current)Delta1]。     (7.1)

这个更新域前件本轮尚未验收。第一项对span{xi,三个源方向}精确消失，但对剩余几何补空间尚未控制。
第二项还含纯几何、几何—源混合及新源盒的非线性余项；本版没有把它们设零。
必须连同移动域的宽度损失、完整正相位和幅度同时验收，不能由(6.3)推出非线性路径。

第零行继续由真实正权通量恢复，而不任意丢弃。离零的(Dw)g、输出D(CF)=C DF+(DC)F以及
谱表示(DB_R)F、(DQ_R)F全部保留；层势B不是谱通量B_R。
当前v017已知非零记录不被覆盖；v014的新混合源定性分支按其原待审范围保留。
没有新的原纯平面波双零壁、相同纯平面远场反例、一般唯一性或终端候选。

下一承重工作应批量取得其余真正几何列/补空间的完整尾估计，并重新验证**联合**非线性盒，
而非再把同一个J_hyb的差上界收紧，或每轮只补一个未闭合的小矩阵。
本轮材料残差恒等式提供可复用的当前几何列验算接口；仍须保持全部F与c_fin。

## 8. 执行、复算与发布范围

新生成器只产生不可信有理近似。接受量全部用512位整数端点向外运算，特殊函数有限式和完整
幂级数尾；浮点LU/多精度点值不承担接受结论。新精确卷积不改变原误差算术。
前台超时、矩阵缓存序列化失败和初次慢卷积中断只保留为未接受运行；最终目录另行完成。
临时matrix.pkl可由生成器重建，不是接受证书或缺失的物理尾。

完整恢复包包含本轮RESULT/HANDOFF、512项出射导数近似、完整方向、生成/验算代码、所有原始
多项式与整数区间、重放输出，以及第6轮原ZIP字节。必要旧全文在sources中，其他准确依赖从
原ZIP解压即可。不声称仅有一个汇总JSON就能重放。

当前GitHub可调用完整目录只有读取/搜索动作；create_tree发现为空，没有实际写请求或新提交。
因此本轮NOT_PUBLISHED，不冒称安全拒绝，也不换接口绕过。远端仍为v019的部分证据发布。
本地LATEST/HANDOFF更新与远端状态分开。本地RH、旧根、旧二阶响应和旧两壁预测器主入口未运行。
所有检查均为同一作者的计算与证明检查；INDEPENDENT_AUDIT=NOT_RUN。

    CURRENT_NONRIGID_GEOMETRY_DIRECTION = FULL_FIELD_AND_MOVING_ROOT_CERTIFIED
    GEOMETRY_DERIVATIVE_OMITS_OLD_INNER_DEFECT = false
    HYBRID_DIRECT_SAME_NORM_NEUMANN_TEST = STRICTLY_FAILS_ABOVE_5983
    EXACT_CURRENT_GEOMETRY_RANK_ONE_REPLACEMENT = CERTIFIED_BOUNDEDLY_INVERTIBLE
    ALL_GEOMETRY_COLUMNS_CURRENT = false
    JOINT_NONLINEAR_STEP_ACCEPTED = false
    ALL_c_fin_ZERO = NOT_CERTIFIED
    NEW_PHYSICAL_DOUBLE_ZERO = NOT_CONSTRUCTED
    ORIGINAL_PLANE_WAVE_TERMINAL = UNRESOLVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE

CAMPAIGN_ROUND = 7/20
WEB_SESSION_STATE=CONTINUE
