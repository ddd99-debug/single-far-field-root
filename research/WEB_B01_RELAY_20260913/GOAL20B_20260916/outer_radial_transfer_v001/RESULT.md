# GOAL20B / outer_radial_transfer_v001
# 第2轮：同一真外根上的径向背景替换、连续分圈行估计与两墙中心预算

日期：2026-09-16。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=2/20
TOTAL_RESEARCH_REPLIES=20
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
DIRECT_PREDECESSOR=GOAL20B_20260916/density_jet_v001
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 实际完成的范围

原端点 P_*、源和几何都不改变。原完整内迹为零，完整外复迹仍严格非零。
本稿不把有限生成中心、舍入参数或新中间算子改称物理解。

第1轮已经控制“仅替换内径向背景数据及其幅度分母”的驻定中心误差，所有259行最大值小于
0.181899。这里在同一个真实外根上，进一步替换外径向背景数据，并将该通道真正送入原行权与原试探。

本稿的实际新结果是：

- 外径向背景通道的全部259行误差 <0.043140；
- 两墙径向背景及物理幅度分母通道合计 <0.225039<1/4；
- 对这个准确指定的径向背景中间算子，原128截点混合高块仍有完整有界逆，其上界 <22.319。

这些结论保留外实根速度、源投影变化和当前非零 g 的移动输出项。低阶测试系数用合法的内侧
输出轮廓估计，高阶测试用原单位相位圈的连续 L2 范数；没有延伸固定节点采样到无限输入。

**本稿没有替换真实几何、外根或零阶残差 m、g、g'；没有完成它们到保存数组的误差。**
故0.225039不是完整 eta_center，更不是 eta_total。完整物理 Schur、右端、正/伴随反馈、
非线性闭合和原系数一平面波终端仍未完成。当前点没有更新，也没有新 F=0。

## 1. 固定对象、直接前件与中间算子的定义

采用原无量纲变量 y=kX、r=|y|、mu=d·y/r。原固定 k,d、源中心和

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu), v=1/10

不变。a、b、u、z 从原完整区间读取；b=a+2pi 是原辅助双球的准确关系，不是本次重求根。
令 c=u+i v、alpha=-1/(ab)、s0=-a^-2、A=1.0003、B=Ab/a、K=A/a。
当前 P_* 仍为第一批第9轮的原无限算子定义端点，内壁物理 Legendre36 系数为10^-6。

直接前件：

- [B1] density_jet_v001：同一完整密度与内径向校正，以及259条原预条件内行的实际界；
- [S22] v022_goal20_verified_joint_descent：同一端点的完整外校正及真外根；
- [S24] v024_goal20_same_phase_fredholm：同一场的两壁径向数据、合法相位域与实际移动输出；
- [S30] v030_goal20_abel_normalized_high_block：原同空间完整高逆22.318与未投影高迹界；
- [S31] v031_goal20_schur_feedback：原混合坐标、完整幅度行等价变换、有限原源剪切及 X/Y/Rhat。

各件全文、raw、数组的准确路径、字节数和SHA256在 INPUT_FILES.json。旧数学保持作者候选状态。
这里只核对本次实际使用的16个输入，不运行旧求根、场拟合、密度解算或历史审计。

同一原场表示是

    U=U_tilde-W,
    W=(D_Gamma+lambda S_Gamma)varphi,
    lambda=1/(2a), varphi=B_Gamma^-1 r_-,
    r_-=U_tilde|Gamma_-, U|Gamma_-=0。                         (1.1)

U_tilde 是[S24]所用有限表示加整个原入射，在实际 P_* 上评价；它不是第12轮的有限生成中心。
W 包含整个真实出射校正，不能以试探列的有限支持将它截断。
令 b_j=U_r|Gamma_j、btilde_j=U_tilde,r|Gamma_j，则 b_j-btilde_j=-W_r|Gamma_j。

原外壁是 P_u U=0 的精确根，其中

    P_u V=(Re_# V-(u/v)Im_# V)/alpha,
    I V=Im_# V/v,
    F=c m, g=Hc m, Hc=alpha v+beta v(u_c-u)P3, u_c=1.545345,
    d=P_u b_+,
    chi=S/(R_+-S R_+'), S=(w_+-w_+^-1)/2。                  (1.2)

# 始终是系数 Schwarz；相位复化时保持原实结构，不是复点的普通实部或共轭。

混合系统采用[S31]已经证明等价的物理幅度行 h_P=-P_u V_-/P_u b_-。
dotu 特解用 phi3 P3，只差原 b_inc 一个已知纯出射第3模；该源列低坐标剪切在父稿已识别。
原三个源参数不变。有限坐标次序为

    (y_0..127, x_0..127, dotu, 10^17 dotRe(z), 10^17 dotIm(z)),
    Wfin=diag(8I128,I128,10^6,100,10)。                       (1.3)

令 M 是这个真实完整系统。M_in 只将内实性和 h_P 幅度中的 b_- 换成 btilde_-，如[B1]。
再定义 M_flat：在 M_in 的外行中也将 b_+ 换成 btilde_+。
**R_j、相位圈、u,z、Hc、chi 和实际 m,g,g' 在三个算子中完全相同。**
M_in、M_flat 仅是误差分解算子，不要求它们各自来自某个新物理总场。

## 2. 外径向替换的完整源—移动输出身份

对任意完整 Euler 试探 V（含原源特解），外根速度为

    h_+=-(P_u V_+-dotu*m/alpha)/d。

原未投影外行是

    Graw=Hc[I V_++(I b_+)h_+]-beta v P3 m dotu+chi g' h_+。

置

    Kout=(Hc I b_++chi g')/d。

直接代入得

    Graw=Hc I V_+-Kout P_u V_+
                         +(Kout/alpha-beta vP3)m dotu。       (2.1)

若 Kflat 用 btilde_+ 代替 b_+，其余真实量不变，则

    Graw-Graw_flat=-(Kout-Kflat)(P_u V_+-m dotu/alpha)。        (2.2)

(2.1)--(2.2)保留了全部实际 g'Dmu=chi g'h_+ 和离零源项，不仅适用于源增量为零的方向。
因此把 b_+ 的误差传播到 (2.2)，不需要无证删除外根速度或先分别粗放地估计大虚部。

令 Cp=(1+|u|/v)/|alpha|。在任一所用外轮廓上，若

    |b_+-btilde_+|<=omega,
    |d|>=dmin=.99996,
    |Kout|<=K0,

则 |P_u btilde_+|>=dmin-Cp omega。代码严格验证所有这些分母为正。
由商的准确差，得到

    |Kout-Kflat|
       <=[(|Hc|/v)+K0 Cp] omega/(dmin-Cp omega)。             (2.3)

例如写 N=Hc I b_++chi g'、Nflat相应定义，则
Kout-Kflat=[(N-Nflat)-Kout(d-dflat)]/dflat，直接给出(2.3)。
注意输运项在 N-Nflat 中相消，但它仍在 K0 中；不能在总公式中把它删除。

## 3. 同一外相位分支的连续积分环带

保留原 K，不改变物理外壁。考虑原方程

    w=B zeta(1+epsilon), epsilon=h(x(w))/b,
    x(w)=(w+w^-1)/2, R_+=b+h。

从[S22]继承

    H=9.92,
    ||h||_A_H <=h0=2.3704443992397601e-10,
    ||g||_A_H <=g0=2.4769023470123473e-9。                     (3.1)

[A_H范数的定义为 sum H^n|Chebyshev coefficient_n|。]
取 epsilon 球半径10^-10和 w-Cauchy圆盘半径cw=.001。
在1/5<=|zeta|<=1上，代码验证 w及整个cw圆盘处于 (1/H,H) 的Laurent环域，且 |w|>1。
固定点像界 h0/b 严格小于球半径，导数界

    Lip <= B(1+10^-10) h0/(cw b) <3.365e-7。                 (3.2)

故存在同一个单值全纯分支，并因单位圈上的唯一性与原相位根相同。严格余量给闭环带的开邻域。
用 |w h_w|<=wmax*h0/cw，另得 R_+-w h_w 无零，故 chi 在该环带全纯。
原 d 和 Hc 的填充域无零性及下文 dflat 的控制保证所用商函数也在此处全纯。

对外径向差(2.2)的任意一个固定试探列 f_j，原相位正系数因而准确有

    (f_j)_m=(1/(2pi i)) int_(|zeta|=rho) f_j(zeta)zeta^(-m-1)dzeta,
    |(f_j)_m|<=rho^-m sup_(|zeta|=rho)|f_j|,                 (3.3)

其中1/5<=rho<=1。负Laurent幂一直保留；不要求zeta=0处全纯。
这里是同一连续系数的轮廓变形，不是更换目标相位水平、缩小物理半径或边界点求积。
以下只对实际固定的有限支撑试探使用内圈；任意高输入的算子转移在第7节仍使用原单位圈L2界。

## 4. 同一整个校正场在小输出轮廓上的径向导数

### 4.1 原实密度的完整层势，不需要新密度求解

密度的实壁界继承为 Mphi<3.685765565878e-17，实壁面积至多4pi*Area，
Area取[B1]已经验证的全几何面积Jacobian上界。令 Rb=a+d0，d0为原完整内径向偏差界。
源积分面仍是实际的实内壁，外法向是实单位向量；不把复杂方向的Hermitian单位法向拿来替代它。

对所选rho<1，令

    wlo=B rho(1-h0/b), whi=B rho(1+h0/b),
    X=(whi+whi^-1)/2, Y=(whi-whi^-1)/2,
    Q=sqrt((whi^2+whi^-2)/2)。                               (4.1)

复方向 q=(sin(theta-i log|w|),0,cos(theta-i log|w|))满足q·q=1，
|Re q|<=X、|Im q|<=Y、|q|Herm<=Q。目标为 x=(b+h(q))q，源点 y=R_-(p)p，p实单位。
置

    ds2=h0(2b+h0+2Rb Q),
    D0=(b-Rb whi)(b-Rb/whi)-ds2。                           (4.2)

代码逐圈验证 D0>0、Rb<bX、Rb whi<b；这些保证在允许实源半径和原 b 区间上的单调下界方向正确。
因为

    (x-y)·(x-y)=b^2+R_-(p)^2-2bR_-(p)q·p
                        +h[2b+h-2R_-(p)q·p]，

有 Re(s^2)>=D0，s采用与真实正距离连续的分支。故

    |s|>=sqrt(D0)=smin,
    |Im s|<=[2bRbY+ds2]/(2smin)=I_s,
    |exp(i s)|<=exp(I_s)。                                  (4.3)

q·q=1还给比直接Cauchy--Schwarz更锐的

    |q·(x-y)|<=b+h0+RbQ=Lq,
    |x-y|Herm<=(b+h0)Q+Rb=L。                               (4.4)

这些界先沿实球到该复轮廓延拓；严格Re(s²)>0避免核支路歧义。
由原完整出射场的唯一解析延拓，它与[S22]在共同外域内定义的同一 W 一致。
不要求直接核的这个Re(s²)界一直延到rho=1；单位圈使用原完整解析圆盘证据。

### 4.2 径向导数的完整Helmholtz核估计

取 G=e^(is)/(4pi s)。在固定方向q下对目标半径求导：

    |partial_r partial_ny G|
      <=exp(I_s)/(4pi){Q(smin^-2+smin^-3)
                     +Lq L(smin^-3+3smin^-4+3smin^-5)},
    |partial_r G|
      <=exp(I_s)/(4pi) Lq(smin^-2+smin^-3)。                 (4.5)

这是直接微分的结果。混合二阶项含
G''/s²-G'/s³=e^(is)/(4pi)(-s^-3-3i s^-4+3s^-5)，
所以(4.5)没有把Helmholtz核替换为静态核。积分(4.5)并加入lambda单层，得

    omega(rho)=Area Mphi exp(I_s)
       *{Q(smin^-2+smin^-3)
           +Lq L(smin^-3+3smin^-4+3smin^-5)
           +lambda Lq(smin^-2+smin^-3)}。                    (4.6)

它控制全部W_r，不作出射模式截断，也没有近似执行密度积分。

单位圈上原完整 W 的A_H、径向delta=10^-4圆盘界为 Mw<1.543879647479e-14。
完整径向Taylor级数后代入h，给

    omega(1)=Mw/[delta(1-h0/delta)^2]
              <1.543886966866e-10。                         (4.7)

方括号中的全部复合因子保留，不仅取第一个径向项。
本轮没有要求所有测试阶都付出这个最外层较粗的导数界。

### 4.3 实例化(2.3)的乘子

每个圈上 P3模取其准确正Laurent绝对和

    P(s)=(5/16)(s^3+s^-3)+(3/16)(s+s^-1)。

采用

    Hc_up=|alpha|v+beta v|u_c-u|P(whi),
    |g_mu'|<=2g0/[cw(1-wlo^-2)],
    |R_mu'|<=2h0/[cw(1-wlo^-2)],
    |chi|<= (whi+wlo^-1)/[2(b-h0)-(whi+wlo^-1)|R_mu'|],
    |I b_+|<=beta P(whi)+Eplus/v,
    K0=(Hc_up*|I b_+|+|chi|*|g_mu'|)/dmin。                 (4.8)

Eplus取[S24]完整径向误差0.0238892以内的原端点。其原证明的正Laurent及径向主控
覆盖|w|<=B+10^-6，故覆盖这里全部更小的外圈；不是从有限采样点最小值推广。
原d的全A_H接近1界保持。所有分母的正性均由新程序严格验证。

## 5. 原259列的投影迹：保留径向传播、实虚相关与原源

### 5.1 完整有限Hankel式及稳定接受实现

试探[I;-X]的出射系数只支撑0..255，这是试探的定义，不是截断真实背景 W。
令 p_n=sqrt(n+1/2)P_n。原规范模式在实际外相位圈上准确为

    psi_n=zeta^n(a/R_+) L_n(w) v_n(R_+)/v_n(a),
    L_n(w)=sqrt(n+1/2)sum_(j=0)^n a_j a_(n-j)w^(-2j),
    a_j=binom(2j,j)/4^j,
    v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!。                        (5.1)

DLMF球Hankel有限式给

    v_n(r)=exp(ir) sum_(j=0)^n c_(n,j)(-ir)^j,
    c_(n,j)=2^j n!(2n-j)!/[(n-j)!(2n)!j!]<=1/j!。            (5.2)

因原 b-a=2pi，两个参考半径处的exp因子准确相消。
本轮对0..255每个完整有限多项式，以512位向外区间计算 v_n(b)/v_n(a) 的系数实/虚部分。
每个分母的正下界单独验证；所有模式，尤其真实出射虚部，都保留。
在 |R_+-b|<=h0 上，又由(5.2)与|v_n(a)|>=1得到

    |v_n(R_+)/v_n(a)-v_n(b)/v_n(a)|
                 <=2 exp(b+2h0)h0=:Delta_v。                 (5.3)

(5.3)是完整径向余项，不是有限Taylor残差。将其与(5.1)的正角和配对，得到每个n和rho的
系数Schwarz实/虚迹上界 aR_n(rho)、aI_n(rho)。它们的定义在raw逐项保存。

数值实现用递增幂项

    term_0=1,
    term_j=term_(j-1)*r*2(n-j+1)/[j(2n-j+1)]，               (5.4)

按(-i)^j相位加入两个分量。原先从最高次项向下Horner的固定绝对dyadic包围，会把已小于最小网格的
最高次系数上界反复乘b，造成过宽区间；该尝试未通过接受门。改为(5.4)后，输入与门限不变。
这个变化只是同一准确多项式的区间评价方法，不是重拟合场或提高旧相容根精度。

### 5.2 不丢掉c方向在P_u下的准确抵消

对于实序列x,y，在同一实际c=u+iv下，完整有

    P_u Vscr[x+c y]
      =alpha^-1{Vscr_R x-(u/v)Vscr_I x
                              -(u²+v²)/v Vscr_I y}。         (5.5)

因此每个x模式使用 (aR_n+|u|aI_n/v)/|alpha|，每个y模式使用 |c|²aI_n/(v|alpha|)。
不能先以|x+cy|粗放估计再抹去这一对应。实际u仍在整个原区间中，未换成中点。

每个试探j的低部分是单位y或x系数，高部分是-X_y,-X_x，源列另加原dotu/dotz特解。
由phi3(b)=0、phi3'(b)=beta及完整径向ODE，原dotu特解的投影迹满足

    |P_u(phi3(R_+)P3)|
      <= h0*beta*P(whi)/{|alpha|[1-2h0/(b-h0)-h0²(1+12/(b-h0)²)]}。

在(2.2)中还加入真正的 |m|/|alpha|，不能把dotu只当出射高系数变化。
实际m=g/Hc在原填充域有界，其Hc下界由原多项式和实际u区间重新包围，不增加假设。
两个dotz列保持原10^-17缩放，整个平面指数用

    |exp(iR_+mu)|<=exp[(b+h0)Y+h0X]

控制，未作许可入射截断。

由此得到每个圈上259个完整试探分子界 T_j(rho)：

    |P_u V_j-m dotu_j/alpha|<=T_j(rho)。

先保留X的准确十进制有理值，按(5.5)分解，再计算

    Tsum(rho)=sum_(j=0)^258 w_j T_j(rho),
    E(rho)=Delta_K(rho)*Tsum(rho)，                           (5.6)

其中Delta_K为(2.3)。没有用求积节点估计Tsum，所有259列和完整有限多项式都在raw中。

## 6. 连续分圈行估计：两墙径向背景合计小于1/4

### 6.1 原全部行的准确相位系数

原Rhat为259x259，Y文件存储256x259的Yrow转置。外相位测试p_i系数为

    1<=m<=130: p_(i,m)=Rhat_(i,128+m-1)/w_i,
    131<=m<=258: p_(i,m)=-(sum_j Rhat_(i,j)Y_(128+m-131,j))/w_i。 (6.1)

所有点积先作整数求和，才取绝对值或平方和。内相位与物理幅度不混入(6.1)。
将同一个p_i分为1..18及19..258；没有删除任何非零高系数。

对于前18阶，由(3.3)和(5.6)，任选一个已认证rho都有

    sum_j w_j |(Graw_j-Graw_flat,j)_m|<=rho^-m E(rho)。

在固定有限集合

    rho in {1/5,1/4,3/10,7/20,2/5,9/20,1/2,11/20,3/5,13/20}

中取上界的最小值，记为e_m。对其余阶直接在原单位圈用连续Cauchy--Schwarz：

    outer_i <= sum_(m=1)^18 |p_(i,m)| e_m
                 +sqrt(sum_(m=19)^258 |p_(i,m)|²)*E(1)。       (6.2)

取min是从多个分别有效的界中选择，不是改变物理目标或用有利采样代替全范数。
后项控制整个所余测试函数，不存在“只看前18个相位就算相容”。

### 6.2 全部原行的实际接受量

新准确区间程序得到：

| rho | 整个 W_r 的上界（向外安全显示） | E(rho)上界 |
|---:|---:|---:|
|1/5|2.756690e-17|1.327984e-13|
|1/2|8.169712e-16|2.392307e-10|
|13/20|8.072728e-15|1.113025e-8|
|1|1.543887e-10|0.005114041|

前18阶实际选择依次为

    .2,.2,.2,.2,.2,.2,.25,.3,.35,.4,.45,.5,.55,.55,.6,.6,.65,.65。

所有259行的第19阶以上完整测试系数L2范数均小于3.768709。
(6.2)的最大行是163（0起算），两部分的准确上界分别为

    low=0.02386664445889187624980501091806170686838...,
    high=0.01927333075231672354374484360395937550059...。

所以

    eta_outer_radial <=0.043139975211208599793549854522021082369...
                      <0.043140。                            (6.3)

对同一行加上[B1]已经保存的内实性及物理幅度误差，再对全部行取最大，得到

    ||Wfin^-1 Rhat [S_stat(M)-S_stat(M_flat)] Wfin||infinity
       <=0.225038093855143427279966677204314587570...
       <0.225039<1/4。                                       (6.4)

这里 S_stat(M)=[I,-Yrow]M[I;-X]。外通道不再变化内幅度，所以没有重复计算幅度误差。
最大合计仍在163行；计算按每一行真实的两个上界相加，不假定不同最大同时出现。

### 定理6.1

在所列继承作者PDE前件下，对原259条Rhat/Yrow、原259列[I;-X]及原Wfin，
同一真几何、真根和真m,g,g'上的两径向背景替换满足(6.4)。所有源项及移动输运完整保留。

本定理关闭的是一项实际驻定中心物理误差，不是重新认证保存数组的逆。
0.225039不包括 M_flat 到旧771维数组/旧Schur的差，不能据此宣布完整中心验收。

## 7. 同一个径向替换对整个128高块的作用

本节不借用第6节有限支撑列覆盖任意高输入，而使用[S30]原未投影高迹的完整L2界。
在原两通道范数 max(||y||2/8,||x||2) 中，对实际高输入source=0有

    ||(Delta inner-realness)||/8
       <= delta_bminus*Tminus*(1+8|c|)/(8v),

其中delta_bminus取[B1]完整内校正界。
令 T_R、T_I 为外完整高迹的系数实/虚L2算子界，I项始终保持正的原向外界，
(5.5)给

    ||P_u V_+||2
       <=[T_R+(|u|/v+8|c|²/v)T_I]/|alpha|=:T_P。

于是外行高块差不超过Delta_K(1)T_P。取两行最大，有

    ||D_flat-D||_8 <3.492609e-7,
    22.318 ||D_flat-D||_8 <7.794804e-6。                      (7.1)

实际内行部分界为2.166804e-10，外行部分为3.492609e-7。
这里D和D_flat的高输入仍从128开始，外输出仍从131开始；幅度是有限输出，其高反馈没有被删除。

由原完整||D^-1||<22.318和(7.1)，准确有

    D_flat^-1=[I+D^-1(D_flat-D)]^-1 D^-1,
    ||D_flat^-1||_8
       <22.318173965770608639<22.319。                       (7.2)

完整Neumann尾由(7.1)直接给出；它不是有限128维数组逆。
这个附加结论允许在后续有界误差分解中使用 M_flat 的高块，但不使其有限Schur自动可逆。
M_flat仍不是新物理导数，亦没有将p=0常数移到半阶或同宽非线性几何球。

## 8. 剩余总门、物理状态和下一断点

在原充分条件中，现在可支付一个统一小于1/4的两径向背景中心子项：

    eta_total <= eta_array + eta_radial_background
                     + eta_center_remaining + eta_feedback,
    eta_radial_background <0.225039。                         (8.1)

eta_center_remaining须另外比较S_stat(M_flat)与保存hatS。它包含原生成中心到实际 P_* 的变换，
同一有限背景表示到旧192项表示的差，真实零阶外迹/外根/相位坐标与连续评价，以及其他未覆盖的物理项。
本稿保持m,g,g'和实际根不变，所以不能把它们到旧数组的差偷偷列为已通过。

原完整关系仍为

    S=S_stat(M)-(B-Yrow D)D^-1(C-DX),
    r_f=f_H-Dx_f,
    f_eff=f_L-Bx_f-Yrow r_f-(B-Yrow D)D^-1r_f。               (8.2)

连续正、伴随残差和右端的共同接受仍未完成。(7.2)只提供一种合法高块变换，不能删除(8.2)的反馈。
第1轮内背景门与本轮外背景门都不是全Schur、全DF逆或非线性收缩。

下一具体工作应针对(8.1)剩下的驻定中心及(8.2)全反馈，而非再优化已足够小的滤波尾。
允许改进表示或参考点，但不能将有限中心改名为原P_*，也不能由改变有限行范数声称物理零。
所有c_fin、材料恢复V_M-Ee_M-(DE)[h]r_M、外输运g'Dmu、通量(Dw)g及谱表示DB/DQ仍保留。
原系数一平面波端点未完成；没有新增混合源零点、下降步或可达源区间。

## 9. 实际计算与交付

新主程序检查16项准确输入身份，读取实际整数端点并做向外512位分数运算。
256个有限Hankel多项式是在新的试探误差估计中实际需要的评价；未重跑原相容根或旧数值拟合。
323项严格比较通过；完整raw保存所有256个参考商区间、259条准确外行系数、11个全圈界、
全部11x259列界、逐模实虚迹界及259条最终预算，不只保存汇总。

另一个程序的2457项精确有限代数回归检验(2.1)--(2.3)、完整核导数、稳定有限和及行索引。
它们不是一般PDE证明或独立审查。两份最终JSON及其stdout在两个输出目录重算并逐字节一致。
一次前台重放中断的stdout和未通过的Horner上界尝试原样保留在development，未被算成通过。

本轮没有读取发布权限、写GitHub、启动RH或创建发布器。旧输入继续引用固定提交；
第1轮尚无本轮实际读取的发布收据，其五个真正直接依赖文件按原字节附带，未重写、未递归包含旧ZIP。
WEB根只更新六个许可入口。EXPORT_READY/PUBLISH_PENDING不等于已发布；机械发布不阻塞正常研究。

```text
OUTER_RADIAL_BACKGROUND_CENTER_CHANNEL=LT_0_043140
COMBINED_RADIAL_BACKGROUND_CENTER_CHANNEL=LT_0_225039
RADIAL_SHADOW_COMPLETE_HIGH_INVERSE=LT_22_319
FULL_ETA_CENTER=NOT_CERTIFIED
FULL_ETA_FEEDBACK=NOT_CERTIFIED
PHYSICAL_SCHUR_AND_FULL_DF_INVERSE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=2/20
WEB_SESSION_STATE=CONTINUE
```
