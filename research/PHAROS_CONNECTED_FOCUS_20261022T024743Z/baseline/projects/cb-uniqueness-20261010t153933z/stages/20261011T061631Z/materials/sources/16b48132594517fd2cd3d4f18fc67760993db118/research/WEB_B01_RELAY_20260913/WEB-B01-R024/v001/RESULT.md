# WEB-B01-R024 / v001
# 非小扰动相位几何类的全载荷匹配：能量排核、有限极限稳定与共同宽度阶梯

日期：2026-09-14。执行 WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE。
INDEPENDENT_AUDIT = NOT_RUN；LOCAL_RH_ACTION = NONE。
CANONICAL_PROMOTION = NOT_PERFORMED；ORIGINAL_TERMINAL_A_B = UNRESOLVED。

## 0. 本批准确差分

BATCH_INPUT_HEAD = aeebed3e76a072c7f33e6d91c885093795726ed2。
HISTORICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead。
输出仅为 research/WEB_B01_RELAY_20260913/，分支 author/web-b01-relay-20260913、Draft PR94。
R015活跃保全版及其既定决定不变。R023及附件R022“相位轮廓”稿均按原字节放入sources；不将它们与远端R022“协变复外域”稿混用。

R023通过两个辅助球迹同构处理了独立双壁，但两个同构最终仍用近球小扰动、参考逆和Neumann级数保证。这里删除该近球小量前件。对一个由正径向壁自身定义的、可用全角几何不等式检验的相位类，先证明完整归一化迹为零指数Fredholm，再以解析边界的能量恒等式和真实出射唯一性排除核，得到全空间满射。没有将所求传播逆或真实符号非零放进新假设。

新增结果还有：在保留这些几何余量的有限极限中，全载荷逆不能单独爆炸；同一相位参数产生严格嵌套的移动域和定量Cauchy缩宽损失。给出一个完整通过几何门的非球双壁例子，不声称它是原源双零壁。

未做：未知分支是否满足这些几何条件、真实实两墙符号非退化、有限失配全部为零、尺度Newton闭合、旧+2指标传递。以下是实际任意载荷响应定理，不是原题终端或新物理零点。

## 1. 不依赖响应值域的几何类

固定原k>0、共同轴d；被动旋转取d=e3。用一个任意但固定的长度单位写公式。令

    x(w)=(w+w^{-1})/2,
    E_h = 由x(e^{h+i theta})围成的填充椭圆，h>0。

给两张实解析正径向壁r_j(mu)，j=-,+，r_-<r_+于[-1,1]。真实障碍物为沿射线0<=R<r_j(d·omega)的内体，外域连通。以下H_j是给定的几何外域宽度，不预设为共形模数之和。

(G0) r_j在闭E_{H_j}的一个共同外邻域全纯、系数实，且在闭E_{H_j}无零；r_j在整个实径向区间严格正。

定义几何函数和其对数径向导数

    P_j(w)=w/r_j(x(w)),
    Z_j(w)=[(w-w^{-1})/2] r'_j(x(w))/r_j(x(w)),
    Lambda_j(w)=w P'_j(w)/P_j(w)=1-Z_j(w).             (1)

(G1) 在1<=|w|<=e^{H_j}，有一个严格常数nu_j>0使

    Re Lambda_j(w)>=nu_j.                             (2)

(G2) 存在共同实数K>0（量纲为长度的倒数），使两个j均满足

    max_theta 1/r_j(cos theta) < K
       < min_theta |P_j(e^{H_j+i theta})|.             (3)

(G3) 若使用物理正常速度和法向迹的同一解析空间，另要求

    g_j(mu)=r_j(mu)^2+(1-mu^2)r'_j(mu)^2

在闭E_{H_j}无零。实轴上的平方根取正。Dirichlet传播与径向图残差定理只需G0--G2；G3只用于法向版本。一项完全几何的充分条件是sup|Z_j|<1，因为g_j=r_j^2(1-Z_j^2)。

这些是不含gamma、PDE逆、出射响应或失配的几何条件。Re Lambda>0不是“实际符号Delta非零”；Lambda也不是DtN。没有要求r_j相对于球的范数小于某个未知e_*。

由(3)可以选择一次

    K^{-1}<c<min_mu r_-(mu),
    tau=log(cK)>0.                                    (4)

球r=c严格位于真实内障碍物内部；它只是表示面。给定固定p∈R，辅助输入

    A_tau^p={v=sum v_n p_n:
         sum e^{2tau n}(n+1)^{2p}|v_n|^2<infinity},
    p_n=sqrt(n+1/2)P_n。

任何这种输入在真实球上光滑，因为tau>0。下文目标在p<0时使用分布Hardy迹；原p=1/4不变。

## 2. 几何相位圈的全局构造

### 引理2.1

G0--G2给唯一正向解析Jordan曲线w_j(alpha)，包围单位圆且位于1<|w|<e^{H_j}，满足

    P_j(w_j(alpha))=K e^{i alpha},
    mu_j(alpha)=x(w_j(alpha)).                         (5)

mu_j是包围[-1,1]的解析Jordan曲线；其内部O_j包含整个实角区间，闭包紧含E_{H_j}。它对保持严格几何余量的r_j扰动局部范数全纯，对K实解析。实几何有mu_j(-alpha)=conj(mu_j(alpha))。

**证明。** G0在单连通E_{H_j}上给r_j的全纯对数，取其在实区间实值的支。写w=e^{s+i theta}，

    u(s,theta)=s-Re log r_j(x(e^{s+i theta})),
    v(s,theta)=theta-Im log r_j(x(e^{s+i theta})).

它们是log P的实虚部。由(2)，u_s=Re Lambda>=nu_j>0。由(3)，对于每个theta，u(0,theta)<log K<u(H_j,theta)，所以存在唯一s=s_K(theta)∈(0,H_j)。隐函数定理及紧角圈给一个解析周期函数；这是标量几何导数非零，不是待证算子逆。

沿此等值圈，Cauchy--Riemann关系给

    s'_K(theta)=Im Lambda/Re Lambda,
    d_theta v(s_K(theta),theta)=|Lambda|^2/Re Lambda>0. (6)

因log r_j的该支单值周期，v(theta+2pi)=v(theta)+2pi。故alpha=v是整个圆周的正向解析微分同胚。其逆给(5)，而不是局部解之后无证假定单值。theta=0处r_j在对应实轴仍正，故alpha=0的规范一致。

w曲线是单位圆外的严格径向图，故简单并绕原点一次。Joukowski映射x在|w|>1单射，导数不为零；它把外部单位圆映到C\[-1,1]，所以mu曲线简单，包围该线段，且内部在E_{H_j}内。严格紧包含由上面的严格端值余量给出。

在该曲线上P'_j=K e^{i alpha}Lambda_j/w_j无零。r_j的小复杂Banach扰动时，逐点解析隐函数构造可在固定角条带内统一进行；紧圈及原全局唯一性把局部解拼接成一个周期解。小C1变化保持简单性和方向，且R_j在内部仍无零。由此得到参数范数全纯性；只在实切片使用物理障碍物。系数实结构给最后的反射关系。证毕。

定义独立目标空间

    X_j^p={F holomorphic in O_j:
               F(mu_j(alpha))∈H^p(S1) as a Hardy trace},
    ||F||X_j^p=||F(mu_j(alpha))||H^p.                  (7)

p<0时用该曲线内部Cauchy投影在H^p上的闭值域定义分布边界迹，Cauchy积分给内部全纯函数。定义完全由几何决定，不调用下面的T_j或E。

## 3. 正Fourier投影的排核：不需要曲线接近椭圆

记Pi_j为沿mu_j曲线的内部Cauchy投影（拉回alpha），Pi_+为标准非负Fourier投影。对任意固定实p，二者均在H^p有界，且

    Pi_j-Pi_+ : H^p -> C^infinity                       (8)

为平滑算子。理由是完整核mu'_j(beta)/(mu_j(beta)-mu_j(alpha))与圆核的1/(beta-alpha)奇项精确相同；相减后对角点由Taylor除法光滑延拓。离对角由Jordan单射性保证分母无零。周期端点用相同cot核识别。平滑周期核由Fourier衰减在所有H^p有界并紧；没有假定差的范数小。

令

    C_j F=Pi_+[F(mu_j(alpha))]。

### 引理3.1（能量排除投影核）

C_j在X_j^p上单射，对所有实p成立。

**证明。** 设g=trace F∈RanPi_j且Pi_+g=0。则g=(Pi_j-Pi_+)g，由(8)为光滑。因此F在闭内部光滑，可用完整复Green恒等式：

    (1/(2i)) integral_(partial O_j) conj(F)dF
          = integral_(O_j)|F'(mu)|^2 dA >=0.           (9)

另一方面g只有严格负Fourier系数，故同一积分恰为

    pi sum_(n<0) n |g_n|^2 <=0.                        (10)

两式迫使所有负系数为零；其非负系数本已为零，故g=F=0。证明没有对散射场用正性，也没有用未证的Cauchy投影近邻同构。能量只作用于一个普通全纯函数。证毕。

这里暂不宣称C_j满射。满射将在下一节由整个真实传播和Fredholm替代得到，避免循环定义目标。

## 4. 全模式Fredholm＋真实唯一性：删除近球Neumann前件

### 定理4.1（任意载荷的几何类匹配）

满足G0--G2的每张实际壁及(4)的辅助球，真实outgoing迹映射

    T_j:A_tau^p -> X_j^p

是有界双射，逆有界。两个实际障碍物之间的完整Dirichlet传播为

    E_{-+}=T_+T_-^{-1}:X_-^p -> X_+^p,                 (11)

亦为有界双射。所有结论对任意固定实p成立。G3成立时正常Cauchy迹损失一阶但不损失这里已经配平的指数宽度。

### 4.1 复用哪些精确全模式输入

只复用附件R022 §2的两个已展开估计，不复用其小扰动满射结论：

    H_n(kR)/H_n(kc)=(c/R)^{n+1}[1+O((n+1)^{-1})],
    p_n(x(w))=A(w)w^n[1+O((n+1)^{-1})],
    A(w)=1/[sqrt(pi)sqrt(1-w^{-2})].                    (12)

第一式在R的任意有界避零复紧集统一；第二式在1<r<=|w|<=R统一。稍大复域给所有固定阶角导数的相同余项阶数。两式包含全n尾，有限低n用精确Hankel函数。实kc>0使H_n(kc)由Wronskian永不为零。

本几何圈因引理2.1与两个端圈有严格距离，所以(12)确实适用。r_j在闭O_j无零、界有限。这些域不是从解的未知值域取得。

用u_n=e^{tau n}v_n把输入识别为H_+^p。真实有限和的边界为

    tr_j T_j v = sum_n u_n e^{in alpha}
                        [a_j(alpha)+b_{n,j}(alpha)],
    a_j=(c/r_j(mu_j)) A(w_j),
    ||b_{n,j}||C^m <= C_m/(n+1).                       (13)

指数严格相消，因为c w_j/r_j(mu_j)=cK e^{i alpha}=e^{tau+i alpha}。实际k及出射低阶部分全部保留在b_{n,j}。

更精确地，b_{n,j}在一个固定角条带解析有界O(1/(n+1))。其Fourier系数因此满足C(n+1)^{-1}e^{-d|ell|}。Peetre不等式

    (1+|n+ell|)^p/(n+1)^p <= (1+|ell|)^{|p|}

对任意实p成立（取适当无害常数亦可）。所以输入单位列(n+1)^{-p}e_n的H^p余项范数<=C_p/(n+1)。全部列的平方和收敛，给Hilbert--Schmidt算子，而非有限模式逆。

有限输入的像在O_j闭包附近全纯，故Pi_j tr T_j=tr T_j；对完整输入用(13)连续延伸。真实外壁上的识别如下：A_tau^p的球面数据在全部固定C^m中收敛；其真实出射解在任何c球外紧集上收敛。有限和与完整边界表达的极限相同，所以T_j确为该出射场的整个实际壁迹。

### 4.2 主标量具有零绕数，而且有完整参数子

由(13)，

    B_j:=C_j T_j I_tau^{-1}=T_{a_j}+K_j
       :H_+^p -> H_+^p, K_j Hilbert--Schmidt,           (14)

I_tau v的系数为e^{tau n}v_n。a_j处处非零，并有周期光滑全纯角对数

    log a_j = log c-log r_j(mu_j)-0.5 log pi
                           -0.5 log(1-w_j^{-2}).       (15)

最后的log由|w_j|>1的收敛级数固定，log r_j由G0固定。因此a_j绕数为0，不能漏掉这项指数判定。

将(15)的完整Fourier级数分成ell_-（严格负频）和ell_+（非负频），令a_-=exp ell_-、a_+=exp ell_+。它们及倒数在对应半侧为有界平滑乘子。

    T_a=T_{a_-}T_{a_+},
    T_a^{-1}=T_{a_+^{-1}}T_{a_-^{-1}}.                 (16)

因右因子解析，第一等式精确；同为负频或正频的两因子乘积在对应Toeplitz算子中也精确，故确为双侧逆。该论证在H^p上成立。于是B_j为零指数Fredholm，无需K_j小或几何靠近球。

### 4.3 核由实际PDE排除，目标满射才随之成立

若B_j u=0，引理3.1先给T_jv=0，其中v=I_tau^{-1}u。由上一小节的真实识别，同一个outgoing球外场W_c[v]在整个Gamma_j上为零。外域Dirichlet唯一性使它在K_j外部为零；Helmholtz唯一延拓再使它在整个|X|>c为零。因此v=0。这里使用的是实际外问题，不是内部本征值排除；全体实k>0都允许。

B_j零指数且单射，故满射。给任意F∈X_j^p，令u=B_j^{-1}C_jF。则C_j(T_jI_tau^{-1}u-F)=0，由引理3.1得到T_jI_tau^{-1}u=F。这证明全部X_j^p目标满射，目标始终是(7)，并非响应值域重命名。

也同时得到C_j:X_j^p->H_+^p为同构：其逆等于tr_j T_j I_tau^{-1} B_j^{-1}（在函数或迹的适当识别中）。到此没有把所需投影onto当作前提。

对于两个实际壁，给内迹f取v=T_-^{-1}f。W_c[v]在整个真实非球内壁上为f，出射唯一性识别其为真实内障碍物解；取外迹得到(11)。反向按T_+^{-1}构造便给满射。证毕。

## 5. 有限几何极限的全载荷稳定，而非特定三个场的稳定

局部固定两个父几何域，扰动r_j保持G0--G3的严格余量。引理2.1给共同角条带中的参数全纯曲线；(13)的全模式HS尾可统一求和，(15)主符号也范数全纯。因此固定空间中的B_j局部范数全纯。定理4.1已经在中心用真实PDE证明其可逆；只在此后使用局部解析逆恒等式，取得B_j^{-1}的参数全纯性。不再要求相对某个球面逆全程小。

两壁的固定空间响应为

    Ehat=C_+ E C_-^{-1}=B_+ B_-^{-1},                  (17)

故联合范数全纯，完整导数为

    D Ehat=(D B_+)B_-^{-1}-Ehat(D B_-)B_-^{-1}.         (18)

内壁变化项不省略。局部强父范数复球半径r内有界M时，半球内||h||<=r/4的全余项满足

    ||Ehat(e+h)-Ehat(e)-D Ehat(e)h||<=8M||h||^2/r^2.    (19)

这是强几何范数中的真实二阶余项，不是在低速度空间直接套用IFT。

**有限极限推论。** 若r_{j,n}在共同父椭圆上一致有界，并在严格内子域正常收敛到r_{j,*}，而实半径/壁间距、r_j与g_j的避零下界、Re Lambda_j的正余量、(3)的两端余量均一致保持，则极限仍满足上述条件。选同一个c,K，所有B_{j,n}在算子范数趋于B_{j,*}，B_{j,*}由定理4.1可逆；逆恒等式遂给B_{j,n}^{-1}->B_{j,*}^{-1}。整个紧几何类的逆范数一致有限。

这是本批排除的一个实际有限出口机制：只要上述纯几何余量仍保持，任意载荷的复传播逆不能独自爆炸或失去满射。它不要求第二壁为零；应用于精确零记录时仍保留原全零条件。未知R010极限是否有足够大的父域与正相位斜率尚未证明，不从R020的特定场内带推出它们。

## 6. 同一相位参数的严格嵌套与可用缩宽损失

固定r_j，把K改为e^h，h属于(3)允许的一个紧内区间。长度单位固定，h只是相位尺度坐标。前面构造给

    ds_K(theta)/dh=1/Re Lambda_j>0,
    partial_h w_j=w_j/Lambda_j,
    partial_alpha w_j=i w_j/Lambda_j.                 (20)

故两个壁的O_j(h)都随同一个h严格嵌套，辅助输入宽度为tau(h)=log c+h；没有把名义半径差当成形变后的共形模数。

在共同紧h区间及严格父余量内，存在d_sep>0使

    dist(partial O_j(h), partial O_j(h+delta))
                                >=d_sep*delta         (21)

对足够小delta>0成立。证明：在所扫过的紧复角环带上，函数log|P_j(w(mu))|光滑，其梯度统一有界；对于足够近的两点，线段留在该环带的小邻域，均值不等式给delta<=C|mu-mu'|。对于不够近的两点，其固定正距离也吸收成(21)。Joukowski分支在该紧环带上避开[-1,1]，没有轴点退化。更长delta用紧性或有限分段后缩小常数。

若F∈X_j^p(h+delta)，p>=0，Cauchy积分及(21)给

    sup_(closure O_j(h)) |partial_mu^m F|
       <= C_m delta^{-(m+1)} ||F||X_j^p(h+delta).       (22)

积分用完整外圈，长度/参数导数一致有界，L1由L2控制。对内圈再微分q=ceil(p)次并用H^p<=C^q（可用整数Sobolev范数），得到一个安全但非最佳的尺度估计

    ||partial_mu^m F||X_j^p(h)
       <= C_{m,p} delta^{-(m+ceil(p)+1)}
                                      ||F||X_j^p(h+delta). (23)

所有端点几何曲线由(20)控制。此处只是导数/限制估计，不声明对未经证明的几何Newton修正已有闭合逆。若使用无限迭代，仍必须证明完整实加边、修正的几何余量和总宽度预算；不能把(23)单独称为零集继续性。

## 7. 内缩配对、全部Cauchy阶数和原源完整残差

换辅助球c为c'时，必须同时改tau'=log(c'K)>0；并要求c'小于实际内半径。真实球面转换

    (I_{c,c'}v)_n=H_n(kc')/H_n(kc) v_n

将A_tau^p双射到A_tau'^p，且同一场的完整相消为

    T_j^{c'} I_{c,c'}=T_j^c,
    E^{c'}_{-+}=E^c_{-+}.                              (24)

几何圈P_j(w)=K e^{i alpha}完全不变。指数关系tau'-tau=log(c'/c)恰支付内缩损失；没有通过内缩偷偷取得额外净宽度。

完整球面Cauchy对为v,Lambda_c^out v，其中Lambda_c^out p_n=kH'_n(kc)/H_n(kc)p_n，损失一阶。全模式(12)在稍大复紧集可微，给径向及角导数迹A_tau^p->H^{p-1}。G3下实际非球法向为

    partial_nu W=(D_r/r)W_r
           -(1-mu^2)r' f'/(r D_r),
    D_r=sqrt(r^2+(1-mu^2)r'^2),
    f(mu)=W(r(mu),mu).                                (25)

故实际DtN X_j^p->X_j^{p-1}有界；任意载荷f的切向导数项不能删除。两个Cauchy数据来自同一个outgoing解，不独立选择。R020有限三个场的统一内侧带没有在本定理中充当任意载荷逆。

原源严格保持

    q_lambda=a_inc+(u+i/10)b_inc+(x+i y)p_d。

其两个实际壁迹q_j^tr由整个Cartesian正则表达取得。在(3)内选一个稍大的K，两个T_j也可用于较高目标；唯一性识别为同一个实际场，这给全部低域法向/径向乘子必要的外层解析余量。完整非线性外迹是

    F=q_+^tr-T_+T_-^{-1}q_-^tr.                        (26)

散射用v=-T_-^{-1}q_-^tr构造，整个真实内迹恰为零；F是整个外壁残差，F=0才是指定源的完整双零壁。固定目标识别时仍有d(C_+F)=C_+dF+(dC_+)F。

真实正常形状载荷仍为

    D_NF=-E(gamma_- h_-)+gamma_+ h_+
                                      +sum dotlambda_l R_l,

其他参数化另保留T_+·grad F；真实径向变动用完整partial_r U。G3只提供正常/径向解析乘子，不能让非零残差输运消失。源列仍仅为原b_inc、p_d、i p_d的响应。

高模式几何主振幅之比a_+/a_-无零，且有系数实结构。故R023§6的完整Toeplitz识别在本几何类同样适用：实两正常列是否Fredholm，仍由已经合法的两曲线上的完整系数Schwarz行列式决定。这里不重证或假定该行列式非零，不搬运旧+2指标。复传播双射只关闭响应空间前件。

## 8. 一个完整通过新几何门的明确非球双壁

为避免只写抽象几何条件，固定原k，用k^{-1}作长度单位，取

    r_-(mu)=2(1+mu^2/8)/k,
    r_+(mu)=3(1+mu^2/10)/k,
    e^{H_-}=e^{H_+}=3,
    c=7/(4k), K=3k/5, tau=log(21/20)>0.               (27)

r_+-r_-=(1+mu^2/20)/k>=1/k，真实内半径至少2/k>c。两壁均正径向、非球，彼此独立且不要求可分离；本例不声称原入射使它们成为双零壁。

对r=r0(1+e mu^2)，0<e<=1/8，在1<=|w|<=3有

    |x(w)|<=5/3,
    |1+e x(w)^2|>=1-25e/9,
    |Z(w)|<= [e(9+1/9)/2]/[1-25e/9].                 (28)

于是内壁|Z_-|<=41/47，外壁|Z_+|<=41/65。所以Re Lambda_-≥6/47，Re Lambda_+≥24/65；全角G1成立。同时(1-Z²)的模下界给

    |g_-|>=11/(27 k^2),
    |g_+|>=212/(75 k^2).                              (29)

两正常metric的全复域G3也通过，不只是实轴非零。

单位圈max|P_-|<=k/2、max|P_+|<=k/3，都小于3k/5。外圈有

    min|P_-|>=108k/97,
    min|P_+|>=18k/23,

都大于3k/5。因此G2整圈通过。多项式在所有更大椭圆全纯，且本处严格下界为稍外父域留下正余量。

还可显式保证相位圈离单位圆有距离。对|w|=11/10，

    Re x(w)^2>=-[(11/10-10/11)/2]^2=-441/48400。

故P_-的模至多(212960/386759)k<3k/5，P_+更小；两相位圈都位于11/10<|w|<3。这是全角不等式，不用求解有限角网格。

本例的内形变量mu²/8在实mu=1已等于1/8，不满足R023针对同一参考a=2/k的显式e_*<1/8条件；新几何门却严格通过。不据此断言任何重新选择球面中心的旧定理都无法应用，或该例位于原精确分支。它仅表明本定理可以凭可计算的非小扰动几何条件验收一个具体非球响应域，无需猜测旧e_*。

## 9. 净增量、未证义务与证据边界

净删除的旧前件：T_j必须位于球面同构的未知Neumann小邻域。替代证明是(8)--(16)的全模式零指数Fredholm、解析能量排核和真实出射唯一性；几何域由(1)--(6)构造，不由所求逆定义。

有限极限方面：在保持本几何相位余量的固定解析类中，完整任意载荷响应及其逆保持连续、有界。它删除一项实际可能的响应退出机制，但不排除相位斜率趋零、r或metric在复域出现零、父域消失、真实两墙符号退化、有限控制退化或u到区间端点。

尺度方面：(20)--(23)给共同相位参数下嵌套域与真实缩宽损失。没有把强父范数解析性和低速度响应直接说成完整尺度Newton；其全部实失配、隔离域、全局取向及未知分支的几何先验仍未完成。无新指定源双零点、无|z|无界、无原始终端A/B。

代码verify_phase_admissible.py仅核对本批(27)--(29)的全域有理主控、能量符号与相位导数/度量分解代数。它不重跑R022/R023或旧求解器，不数值验算一般Fredholm定理，不以计数实例冒充独立审查。新正文的能量、Fredholm、唯一性、目标满射和有限极限论证由上述完整证明承担。

主承重旧输入仅为附件R022§2的准确全模式渐近及真实球外问题基础；其完整正文原字节随包保存。R023用于作用域对照、Cauchy阶数和完整残差的已有推导，新满射论证并不调用其近球结论。未用远端另一R022的未读证明。没有新的非作者审查或正式数学晋升。

    NON_NEUMANN_GEOMETRIC_PHASE_CLASS_TRANSFER = PROVED_IN_STATED_SCOPE
    ACTUAL_TWO_BOUNDARY_FULL_LOAD_TRANSFER = BIJECTIVE
    TARGET_DEFINED_WITHOUT_RESPONSE_RANGE = true
    FINITE_LIMIT_INVERSE_STABILITY_WITH_GEOMETRIC_MARGINS = PROVED
    MOVING_PHASE_SCALE_NESTING_AND_CAUCHY_LOSS = PROVIDED
    EXPLICIT_NONSpherical_GEOMETRIC_GATE = VERIFIED_EXACTLY
    EXAMPLE_IS_ORIGINAL_SOURCE_DOUBLE_ZERO_PAIR = false
    REAL_TWO_WALL_SYMBOL_AUTOMATICALLY_NONZERO = NOT_PROVED
    FULL_NONLINEAR_ZERO_CONTINUATION = NOT_PROVED
    GENERAL_R010_LIMITS_SATISFY_PHASE_GEOMETRY = NOT_PROVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
