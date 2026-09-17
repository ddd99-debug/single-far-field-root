# WEB-B01-R022 / v001
# 非共焦外壁的相位适配临界响应：全载荷同构与标量宽度失效

日期：2026-09-14。WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE。
INDEPENDENT_AUDIT = NOT_RUN；LOCAL_RH_ACTION = NONE；CANONICAL_PROMOTION = NOT_PERFORMED。
原始固定 k,d、系数一平面波的全类别唯一性/精确反例终端：UNRESOLVED。

## 0. 本批所解决的实际问题及冻结输入

BATCH_INPUT_HEAD = 2687559312ad98be5ee56457a68b8eebda935714。
HISTORICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead。
输出仍为 research/WEB_B01_RELAY_20260913/，原分支 author/web-b01-relay-20260913、Draft PR94。
R015 活跃保全版及旧字节不变。R021 附件完整原稿直接复用，不重算其共焦谱或旧相容根。

R021 已在共焦参考类得到临界传播；它明确没有推广到一般非共焦邻域。本稿处理球形内壁保持固定、外壁在一个无限维解析径向邻域中改变的真实外问题。得到：

1. 仅在固定物理径向角上调整一个外 Bernstein 宽度，不能维持临界响应。一个任意小的实际外壁变形就给出精确阈值；阈值以下传播紧，以上不有界，在阈值处真实原源形状载荷产生弱零近核。不是重证向内传播无界，也不是否定正确共同子午规范中的 C038。
2. 用完整 outgoing 模式的空间相位构造一张非椭圆解析轮廓，定义独立于解算子值域的 Hardy--Sobolev 目标空间。在足够小的无限维外壁解析邻域内，真实传播到此空间为有界满射同构；将目标用实际 Cauchy 投影识别后，归一化传播算子范数全纯。
3. 内缩损失和外传播在这张同一目标轮廓上精确配对，保留 outgoing DtN 的一阶及两项相关 Cauchy 数据。该同构确实控制原 q 的 -gamma_- h_- 全解析载荷。

局限：内壁仍是球；任意内壁形状同时改变后的临界邻域、完整实两墙 Fredholm/零集继续性和全局取向未取得。外壁邻域中的一般记录不是双零壁，全部外残差保留。没有新原源精确双零点。

## 1. 几何、实际传播与独立定义的空间

先固定任意 0<a<b、k>0，内壁为球 r=a。外壁是

    R_eta(mu)=b[1+eta(mu)],  mu=d dot X/|X| in [-1,1].       (1)

eta#=eta，且在下述固定父椭圆中全纯、小范数。实参数时 R_eta>a，整个外壁为正径向解析嵌入，外域连通；它一般既非椭球也非共焦。

p_n=sqrt(n+1/2)P_n 是 L2(-1,1) 正交归一化 Legendre 基。设 sigma>0、p>=0（包括原 p=1/4），定义

    ||f||_(A_sigma^p)^2 = sum exp(2sigma*n)(n+1)^(2p)|f_n|^2,
    L0=log(b/a), H0=sigma+L0, x(w)=(w+w^-1)/2.            (2)

E_eta f 是 r=a 上具有完整 Dirichlet 数据 f 的唯一真实 outgoing 场，在整个 r=R_eta(mu) 上的迹。不是把目标定义成 E_eta 的值域。对每个有限 Legendre 和，其精确表达为

    E_eta f(mu)=sum f_n H_n(k R_eta(mu))/H_n(ka) p_n(mu),  (3)

H_n=j_n+i y_n 为球 Hankel。实 a>0 时分母不为零，由 Wronskian 即得。有限和的每个模式都是真正的三维出射解；无限和在真实外壁的识别将在下文完成。

固定一个小的 d0>0，例如 d0=min(H0/8,1/8)，父几何空间取 eta 在闭 E_(H0+4d0) 邻域全纯并以 sup 范数控制；E_h 指对数宽度 h 的椭圆。也可用开父椭圆的 H-infinity 空间并严格缩进同样余量。

对足够小的复 eta，定义 w_eta(alpha) 为下式在 e^(H0+i alpha) 附近的唯一解：

    w_eta/[1+eta(x(w_eta))] = e^(H0+i alpha).             (4)

令 mu_eta(alpha)=x(w_eta(alpha))。实 eta 时这是包围 [-1,1] 的正向解析 Jordan 曲线 Gamma_eta，内部记 O_eta。它只由 a,b,sigma,eta 决定，与 f 或 PDE 的实际解无关。

目标 B_(eta,sigma)^p 定义为 O_eta 中全纯函数的 Hardy 边界迹类，范数是

    ||F||_B = ||F(mu_eta(alpha))||_(H^p(S1)),              (5)

其中 H^p 的 Fourier 权取 (1+|j|)^p。边界迹可等价地定义为下文实际 Cauchy 投影的值域；并非任意 L2 函数均是目标。实子空间由 F#=F 定义。p>=0 保证至少 L2 边界迹。

### 定理1（真实非共焦外壁的全载荷匹配同构）

存在 e_*>0，依赖 a,b,k,sigma,p,d0，但不依赖 f，使对所有 ||eta||_parent<e_* 的实 eta：

    E_eta: A_sigma^p -> B_(eta,sigma)^p                  (6)

为有界双射，逆有界且可在更小固定 eta 球中一致控制。实际目标经几何 Cauchy 投影与 eta=0 的目标识别后，(6)及其逆对 eta 范数实解析，且有共同复全纯延拓。

这删除了本参考类中“外壁改变后仍有临界载荷空间/实际传播逆”的独立前件。新空间通过(4)--(5)事先定义，没有偷用待证的传播算子或其值域。e_* 是存在性半径，未数值化；不声明所有 R010 极限均可进入该邻域。

## 2. 两个全次数基础估计：完整 Hankel 与 Legendre，而非截断替代

### 2.1 outgoing 径向比值在完整复紧集上的主项

球 Hankel 的精确有限式倒序可写为

    v_n(z):=i z^(n+1)H_n(z)/(2n-1)!!
      =e^(iz) sum_(j=0)^n a_(n,j)(-iz)^j/j!,
    a_(n,j)=product_(s=0)^(j-1) 2(n-s)/(2n-s).            (7)

n>=1 时 0<=1-a_(n,j)<=j(j-1)/[2(n+1)]。这由逐因子缺陷之和得到，不将固定 z 的渐近直接当成复域一致渐近。对 |z|<=M，完整指数尾给

    |v_n(z)-1| <= (3/2) M^2 e^(2M)/(n+1).                (8)

理由：有限头与 exp(-iz) 的差用上述缺陷求和；j>n 的尾用 j(j-1)>=n(n+1) 控制。n=0 单独保留；任何有限低 n 都使用原精确函数，不舍去。

所以 R 在一个有界、避开0的复紧集时

    H_n(kR)/H_n(ka)=(a/R)^(n+1)[1+O(1/n)]              (9)

一致成立。全部固定阶 R 导数的余项也 O(1/n)，由稍大紧集的 Cauchy 估计得到。分母 H_n(ka) 永不为零，有限头没有例外的极点。DLMF10.49.1、10.49.6 用于核对(7)的准确有限式；(8)由本文完整求和。

### 2.2 完整 Legendre 轮廓渐近及边界范数等价

令 a_j=binom(2j,j)/4^j。生成函数直接给精确 Laurent 式

    P_n(x(w))=sum_(j=0)^n a_j a_(n-j) w^(n-2j).         (10)

a_n=(pi*n)^(-1/2)[1+O(1/n)] 是标准 Stirling 比值。在任何紧环域 1<r<=|w|<=R，(10)于是给

    p_n(x(w))=A(w)w^n[1+O(1/n)],
    A(w)=1/[sqrt(pi)*sqrt(1-w^-2)].                     (11)

平方根取其在无穷远趋1的分支，A无零。证明的一致性：j<=n/2 时 sqrt(n+1/2)a_(n-j)=pi^-1/2[1+O((j+1)/n)]；j>n/2 的部分由 r^(-2j) 与多项式因子完整控制。固定阶 w 导数使用再宽一点的环域，余项导数仍 O(1/n)。这是全 n 主控，不以有限图形猜测。

还需准确的空间事实：对 h>0、p>=0，

    ||F||_(A_h^p) ~ ||F(x(e^(h+i alpha)))||_H^p.        (12)

这里只比较解析函数的完整边界，不说一般 L2 圈函数都来自 F。给出证明以免把点值渐近误用成空间等价：取边界正 Fourier 投影，输入第n列按 exp(hn)(n+1)^p 归一化。由(10)，其主矩阵为

    pi^-1/2 sum_(j>=0) a_j e^(-2hj)(S*)^(2j)
      = pi^-1/2(I-e^(-2h)(S*)^2)^(-1/2),               (13)

这是可逆有界算子。真实列与(13)的差在 l2 中为 O(1/n)，对多项式权同样成立：j<=n/4 的权比差 O_p(j/n)，其余由指数尾控制。因此差为 Hilbert--Schmidt。若正 Fourier 投影为0，F(x(w))=F(x(1/w)) 使负 Laurent 系数也全为0，故核为0。Fredholm 指数0给满射。负 Fourier 模由相同 Laurent 系数乘 e^(-hn) 得到，不增加无界项。这证明(12)，也证明椭圆 Hardy 边界空间等于 A_h^p 的迹空间。

## 3. 实际相位轮廓的构造，不是重新假定匹配域

令 z_alpha=e^(H0+i alpha)。式(4)等价于

    w=z_alpha[1+eta(x(w))].                             (14)

在 |Im alpha|<d0 的固定条带、w在z_alpha附近的固定小圆盘，x(w)落入父椭圆的严格内部。Cauchy估计使右端 w 导数至多 C||eta||_parent。取 e_* 先足够小，使此值<1/2且右端把同一圆盘严格映回自身。逐次迭代因此取得唯一 w_eta；所有迭代在同一参数球/角条带全纯且一致收敛。所以 w_eta 对 Banach 参数 eta 范数全纯，并具有统一角导数界。

eta=0 时 mu_0=x(e^(H0+i alpha)) 是正规椭圆。进一步缩小同一 e_*，其 C1 小扰动仍为简单正向 Jordan 曲线，包围实段，且 R_eta 在闭内部及一个外邻域无零。实 eta 的系数反射给 mu_eta(-alpha)=conj(mu_eta(alpha))；实外半径仍严格大于a。这里所有小性条件是明确几何/复函数条件，不是两墙算子逆条件。

由(4)，真实完整径向/角向指数恰配平：

    a*w_eta/R_eta(mu_eta) = e^(sigma+i alpha).           (15)

轮廓不必是一个 Bernstein 椭圆。例如 eta(mu)=epsilon*mu^2 时，其径向 log|w| 在 epsilon=0 的一阶改变量为

    Re[x(e^(H0+i alpha))^2]
      =1/2+(cosh(2H0)/2)cos(2alpha),                    (16)

有真正角依赖。不能用一个移动标量模数替代这项。

## 4. 完整临界同构及算子参数连续性：实际值域也已证明

将输入以 f_n=exp(-sigma*n)(n+1)^(-p)c_n 表示。式(9)、(11)、(15)给完整边界列

    (E_eta f)(mu_eta(alpha))
       =sum_n c_n (n+1)^(-p) e^(in alpha)
                       [A_eta(alpha)+r_(n,eta)(alpha)],
    A_eta=(a/R_eta(mu_eta))*A(w_eta),
    ||r_(n,eta)||_C^j <= C_j/(n+1)                    (17)

对每个固定j成立，常数在小复杂eta球内一致。有限低模放入余项，不要求(8)对它们小。A_eta无零、统一解析。将 e^(in alpha)的导数一并保留后，归一化第n误差列的 H^p 范数 <=C/(n+1)：整数阶直接微分，分数 p 用相邻整数 Sobolev 插值。故

    T_eta:=trace_(mu_eta) E_eta
      = M_(A_eta) I_+ + K_eta,                         (18)

其中 I_+ 把加权l2系数送入 H^p 的非负 Fourier 子空间，K_eta是Hilbert--Schmidt（有限低列包括在内）。(17)给共同可和尾，所有有限列对eta全纯，所以K_eta在算子范数、甚至Hilbert--Schmidt范数中全纯。这不是由逐模式连续性无证推出算子范数连续性。

尚须证明T_eta onto正确解析目标，而非仅有一个闭像。设 P_eta 是沿真实几何曲线 mu_eta 的内部Cauchy投影，拉回alpha：

    P_eta v(alpha)=v(alpha)/2
      +(1/(2pi i)) PV int v(beta)mu_eta'(beta)
                              /[mu_eta(beta)-mu_eta(alpha)] d beta.  (19)

其值域就是(5)的解析边界迹。Cauchy公式及局部小半圆的半跳跃给P_eta^2=P_eta。与P_0相减时，两个核的1/(beta-alpha)奇项精确抵消，差在整张双圈上光滑，所有固定阶范数为O(||eta||_parent)。离对角部分用Jordan分离；对角部分用Taylor除法。周期端点使用同一cot核。因此P_eta-P_0在H^p上的范数趋零且范数全纯。固定cot奇算子按Fourier在H^p有界，光滑差核由分部积分有界；无需引用未建立的“复杂外域逆”。

对有限输入，(3)是O_eta闭包附近全纯函数，所以P_eta T_eta=T_eta；用(17)连续性推广到全部输入。在真实外壁上，此函数正是实际外Dirichlet解的迹：多项式输入逼近在A_sigma、因而C^m实边界收敛；标准实出射唯一性及解的连续性识别极限。也可以对内部点直接用(19)的Cauchy积分和L2迹收敛识别。没有遗漏无限尾。

eta=0时，(9)给全部 n 的正上下界

    0<c<=exp(L0*n)|H_n(kb)/H_n(ka)|<=C<infinity.

与(12)结合，T_0是 A_sigma^p 到 Ran P_0 的有界双射：任意目标椭圆函数按其全部Legendre系数除以真实非零Hankel比即可恢复输入。低模也保持非零。

定义完整投影识别

    S_eta=P_eta P_0+(I-P_eta)(I-P_0).                    (20)

S_0=I，故小eta时S_eta可逆；P_eta S_eta=S_eta P_0，因此S_eta把RanP_0双射到RanP_eta。归一化实际映射 S_eta^-1 T_eta 是从 A_sigma^p 到固定 RanP_0 的范数全纯映射，并在eta=0等于T_0。对

    T_0^-1 S_eta^-1 T_eta = I+O_operator(||eta||)

使用真正的Neumann级数，得到(6)的全空间双射、统一正逆界及逆的参数全纯性。这里没有以单列下界、稠密值域或某个有限矩阵冒充onto。定理1证毕。

## 5. 内缩与外传在同一几何轮廓上完整配对

选任意 0<c<a 使 sigma_s=sigma-log(a/c)>0。球面真实内缩给

    f_s=sum f_n H_n(kc)/H_n(ka) p_n,
    g_s=sum f_n [k H_n'(kc)/H_n(ka)] p_n.                (21)

(9)及其固定阶导数给 f_s in A_(sigma_s)^p、g_s in A_(sigma_s)^(p-1)，并有联合上界；g_s=Lambda_c f_s，不是独立Cauchy数据。其完整外Green表示的两项均保留。

端点配对精确为

    [H_n(kc)/H_n(ka)] [H_n(k R_eta)/H_n(kc)]
                     =H_n(k R_eta)/H_n(ka),
    sigma_s+log(b/c)=sigma+log(b/a)=H0.                (22)

所以按第3节为从c外传播所构造的目标轮廓，恰是原同一个mu_eta，并非另选更宽或更窄空间。两个方向由同一个outgoing解相乘，指数净损失严格为0，DtN一阶仍在(21)。改变中间c不会改良或恶化第6节的真实阈值；对c微分时两个DtN项精确抵消，不能先粗估后丢掉此相关性。

这不是R020三个特定场的统一内带被当作任意载荷逆：任意f的内缩需要实际支付sigma-sigma_s，且只取sigma_s>0。对于三维非轴对称数据尚未声明相同结论。

## 6. 原源实际形状载荷的反检验：所有标量外宽度均不够

### 6.1 真实原源，不另造一个法向模型

只为本节取历史C035的无量纲 k=1双球a,b及原源 q_(u,0)=a_inc+(u+i v)b_inc，v=1/10，u固定实数。既有完整场是

    U0=phi0+(u+i v)phi3 P3,
    gamma_-(mu)=G(mu)=gamma[1+(u+i v)P3(mu)], gamma=-a^-2.

原定义与phi_l'(a)=gamma直接复用R002/C035；不重算半径或根。外壁改为实际R_epsilon=b(1+epsilon mu^2)，epsilon>0。这张壁一般不为零壁；整个真实F_epsilon=U0|Gamma_epsilon保持为残差。

当内球作任意实解析正常速度h、外壁固定、源固定时，实际Euler形状场w满足整个r=a上w=-Gh且outgoing，因此

    D_inner F_epsilon[h]=-E_epsilon(Gh).               (23)

这里不存在被删的非零残差切向项：选取的是外壁完全不动的方向。对每个固定光滑h，可直接证明(23)：U0+t w在r=a+t h上的全迹为O(t²)，实际扰动实外问题的连续逆消去该迹，误差在固定外壁附近为O(t²)。这只识别真实逐方向导数，不先假定它在待测指数范数中有界。

恢复原k时长度和正常速度除以k、法向乘k，(23)及下列指数结论不变。入射仍是原允许的辅助族，z=0；本节不是带z!=0反例，也不是新原题终端。

### 6.2 完整标量阈值

设 h_zero=asinh(epsilon^-1/2)。对0<h<h_zero，精确全圈最小值是

    min_(|w|=e^h)|1+epsilon x(w)^2|=1-epsilon*sinh(h)^2. (24)

证明：置X=cos(2theta)，A=1+epsilon/2，B=(epsilon/2)cosh(2h)，C=(epsilon/2)sinh(2h)。模平方为A²+C²+2AB X+(epsilon²/4)X²，在[-1,1]严格递增；最小X=-1，且两处极小theta=pi/2,3pi/2均非退化。

定义

    beta(h)=h-H0-log(1-epsilon*sinh(h)^2).              (25)

它严格递增，beta(0)=-H0，至h_zero趋正无穷；存在唯一h_c in(0,min(H0,h_zero))满足beta(h_c)=0。并有

    h_c=H0-epsilon*sinh(H0)^2+O(epsilon²).              (26)

### 定理2（固定物理径向角的标量宽度三分律）

对每个p>=0及上述实际原源，令K_epsilon=E_epsilon M_G，定义在实A_sigma^p的多项式稠密子集。

(a) 若0<h<h_c，K_epsilon到复杂A_h^p有紧延伸。
(b) 若h_c<h<h_zero，它不可能有有界延伸；h>=h_zero时甚至有多项式输入的像不属于目标。
(c) 在h=h_c，有实单位弱零速度

    h_n=e^(-sigma n)(n+1)^(-p)p_n

使

    ||K_epsilon h_n||_(A_hc^p) <= C n^(-1/4) ->0.      (27)

故任何在这些固定径向角空间中包含(23)的完整实两墙导数，都不能由添加有限源列、有限约束或有限秩修正成为有界Fredholm算子。如果临界端点的整个K尚不有界，这个结论当然更强；本稿不需要另行主张其端点有界性。

**证明。** 球Jacobi矩阵的系数 (n+1)/sqrt((2n+1)(2n+3))=1/2+O(n^-2)。乘固定三次G时只连接n-3,...,n+3，完整连接系数趋于G(x(z))的Laurent系数。结合(9)、(11)，在固定1<|w|及R_epsilon非零的复紧环带：

    K_epsilon h_n(x(w))
     =e^(-sigma n)(n+1)^(-p) A(w)(a/R_epsilon)
       [a w/R_epsilon]^n
       {G(x(a w/R_epsilon))+O(1/n)}.                   (28)

固定阶角导数的余项仍O(1/n)。全部有限偏移模式均计入，不以主项替代无误差的等式。

在w=i e^h处，a w/R_epsilon=i e^(sigma+beta(h))。置s=sinh(sigma+beta(h))。当h>=h_c时s>0，且

    G(i s)=gamma[1+v(5s³+3s)/2 -i u(5s³+3s)/2] !=0.    (29)

非零由原固定v>0保证，不假定未知物理非退化。若h>h_c，选择h' in(h_c,h)，(28)在内点i sinh h'指数增长。A_h^p对严格内点评价有界，遂得(b)的无界性；输入h_n都是真实正常速度且范数1。若h>=h_zero，R_epsilon在mu=±i/sqrt(epsilon)为0；最高n+3模式产生非零最高阶极点，P_(n+3)在非实点不为零，较低模式不能消去。这些像不属于A_h^p（边界极点在p>=0时也不具有L2迹）。

若h<h_c，选h<h2<h1<h_c。全模式界在E_h1给e^((sigma-c)n)的列上界，c>0。对加权输入用Cauchy--Schwarz完整求和，得到A_sigma^p到H-infinity(E_h1)的有界性；再经更小宽度的系数界和紧限制取得(a)。并非有限矩阵紧性。

在h_c，式(24)的两处非退化极小给统一c>0，使(28)的指数绝对值至多

    exp[-c n dist(theta,{pi/2,3pi/2})²].

固定阶j角导数至多C_j(n+1)^(j-p)乘同一个高斯包络。完整积分遂给H^j范数<=C_j n^(j-p-1/4)。p为整数时直接取j=p；其余p在相邻整数间插值。再用(12)得(27)。对于p=0，(29)还给相反的常数倍n^-1/4下界，说明这是实际局部化而非遗漏余项。

向量(h_n,0,0)在两墙/有限参数Hilbert定义域单位且弱趋0；任何有界有限秩项在它上面趋0。Fredholm算子在有限维核的正交补必须有下界，与(a)/(27)冲突。若有限规范先限制为有限余维子空间，用趋零的有限基修正h_n即可得到同样序列。证毕。

这个结论是针对固定物理径向角的一标量宽度方案，不是C038共同子午角的否证。非平凡的解析重参数化未必是上述同宽空间中的有界同构；不能由“它只是坐标变换”忽略这一差别。正是第3--4节的相位轮廓修复了本节的指数局部化。

## 7. 对原完整两墙问题已取得什么、仍未取得什么

在定理1外壁邻域内，原三个整个源在内球的真实总场及其全部自然角数据在每个有限椭圆解析，物理法向因子也在当前所需较大域有界：plane的全部球系数是阶乘衰减，两个辅助源有限。R_eta无零及实外表面的几何metric非零，在充分小复杂eta球保持。因此对任何固定原u,z，gamma_-是A_sigma^p的有界乘子，外壁的完整径向导数是B_(eta,sigma)^p的有界乘子。

所以实际完整径向图导数

    DF[h_-,h_+,dotlambda]
       =-E_eta(gamma_- h_-)
        +[partial_r U(R_eta(mu),mu)]h_+
        +sum dotlambda_j R_j                          (30)

是所构造空间中的有界算子，控制任意实解析内球正常速度h_-，而不只是eta族的少数参数方向。R_j是原源的完整响应；不得新增永久入射。外径向运动的切向部分已包含在完整partial_r U评价中；若改用正常图和别的标签，必须恢复T_+ dot grad F，而不在非零残差点删去。 几何参数eta的全纯性使用较强的固定父解析范数；(30)同时给较低响应范数中稠密光滑速度的有界延伸。尚未将所有低空间速度当作父几何邻域内可作任意有限步的参数，也未在该低空间直接套非线性隐函数定理。

新域覆盖全部所需Dirichlet载荷，不是三个特定场的域。内缩所需sigma_s>0及DtN阶数保留，且目标轮廓由(4)独立计算，不要求H>L足以容纳h+2L的第二轮廓。

但是(6)是复传播同构，不等于(30)的实两墙Fredholm性或可逆性。更一般内壁形状改变后，球面全模式的(3)不再对角；当前证明没有给这种无限维内壁变化的完整临界邻域。也没有在本相位空间与C038规范之间建立全部真实零集/指标识别。不能从本稿推出R009的+2指标保持、|z|无界或原题终端。

本外壁邻域包含原辅助双球以及其真正非球、非共焦的任意小解析外变形；一般外变形只有真实残差，不是新双零壁。对这个实际非线性残差邻域，新增的是全载荷响应和目标空间的参数解析估计，而不是新的物理零点。

## 8. 检查、引用、保存状态

新verify_phase_matched_boundary.py只核对：(7)的精确有限系数及完整主控代数；(10)的Laurent生成恒等式；(24)的全角极小多项式；(29)的原源非抵消；(4)/(16)的几何一阶关系；完整中间半径相消与新四次阈值关系。没有求旧根、计算旧二阶响应、离散目标PDE或取得数值e_*。

一般有界性、满射性、弱零序列和闭目标识别由正文的全域证明承担。代码通过不是非作者认证。R002与R021正文原字节保存在sources并由INPUT绑定；本次旧文件不执行。有限式/生成函数/基本Stirling比值核对NIST DLMF，详见SOURCES。没有全球优先权主张。

    NONCONFOCAL_OUTER_GEOMETRY_MATCHED_FULL_LOAD_ISOMORPHISM = PROVED_NEAR_SPHERICAL_INNER
    TARGET_SPACE_DEFINED_BY_GEOMETRIC_CONTOUR_NOT_OPERATOR_RANGE = true
    MATCHED_NORMALIZED_RESPONSE_IN_OUTER_ANALYTIC_PARAMETER = NORM_HOLOMORPHIC
    PAIRED_INWARD_OUTWARD_BUDGET_WITH_DTN_ORDER = EXACT
    RADIAL_ANGLE_SCALAR_WIDTH_FREDHOLM_EXTENSION = DISPROVED_BY_ACTUAL_ORIGINAL_SOURCE_LOADS
    GENERAL_SIMULTANEOUS_INNER_SHAPE_NEIGHBORHOOD = NOT_PROVED
    FULL_REAL_TWO_WALL_INVERSE_OR_ZERO_CONTINUATION = NOT_PROVED
    NUMERICAL_MATCHED_RADIUS = NOT_CERTIFIED
    NEW_ORIGINAL_SOURCE_DOUBLE_ZERO_POINT = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

下一承重步骤是在几何适配目标中处理真正的内壁形状变化，或与共同子午规范建立完整响应和实失配的等价；不得再只调固定径向角的一个指数宽度，也不以复传播同构替代实两墙零关系。

WEB_SESSION_STATE=CONTINUE
