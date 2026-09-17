# WEB-B01-R026 / v002_reciprocal_symbol
# 原源真实符号的倒数径向坐标：合法两轴喷射、临界零消因子与径向零图接口

日期：2026-09-15。执行 WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE；INDEPENDENT_AUDIT=NOT_RUN。
LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
原固定 k>0、d、系数一平面波的全类别唯一性/精确反例：UNRESOLVED。

## 0. 本版净增量及准确依赖

BATCH_INPUT_HEAD=299a664d01ee57c4f59fc079e01ba197608c5e6b。
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead。
同一研究段、原 author/web-b01-relay-20260913 分支、Draft PR94；输出限 research/WEB_B01_RELAY_20260913/。
旧 R026/v001、R025 及 R015 既定活跃选择原样保留。

R026/v001 已完成具有实际好圈的非近球完整零图，本版不重证同一个尺度定理。新增的是它尚需的真实符号入口：

1. 从 R025 几何相位条件证明一个全环域的实际坐标识别，而非假定旧共形 Q 仍适用。相位图把外叶角域双射到两条明确边界之间的倒数径向环域。由此在现有合法数据域内部定位两轴喷射点。
2. 对原源、同一真实双零壁的径向导数，证明一个可消去两侧有限临界零的相位喷射判据，并给出更高的三阶相容条件。它们一旦通过就排除本域内的恒等符号退化；不假定未知物理非退化。
3. 明确识别径向符号和 R026 正常符号的单位因子；给出合法换圈的相对 Fredholm 指数公式。径向完整方程还显示：构造径向零图本身不必验证复法向平方根，不能把其坐标奇点自动称为物理障碍。

本稿不证明未知起始分量上的这些喷射一定非零，不取得远处新零点，不将新坐标的反射合成冒称常数 Q^2 的乘法周期，不搬运旧 +2 指标。主交付是原源真实符号的坐标/定义域/有限喷射桥，不是新增响应几何例子。

直接承重全文按 INPUT 绑定并保存在 sources：R025_JORDAN、R026_v001、准确 R023 附件及 R022_PHASE。依赖仍为作者候选，未作独立审查。复分析中的辩值原理、反函数和 Taylor 恒等式作为基础；实例化证明在下文完整展开。

## 1. 实际源、几何及不用法向平方根的完整导数

固定原源与原有限参数

    q_lambda=a_inc+(u+i/10)b_inc+z p_d,
    z=x+i y, lambda=(u,x,y), p_d(X)=exp(ik X dot d).       (1)

给两张真实正径向解析壁 R_-(mu)<R_+(mu)，mu=d dot omega，整个内外域按旧合同合法。采用 R025 的同一个辅助 c>0、tau>0、K=exp(tau)/c。两端满足

    x(w)=(w+w^-1)/2,
    mu_j(alpha)=x(w_j(alpha)), |w_j|>1,
    w_j(alpha)/R_j(mu_j(alpha))=K exp(i alpha).            (2)

mu_j 是正向一次正规 Jordan 圈，内部 O_j 包含 [-1,1]；R_j 在闭 O_j 无零、系数实，实 R_j>c。可以用 R025 的解析边界，或 R026 的 C^32 端轮廓。端点情形只在圈内及实段附近作解析运算；不附加外圈以外的解析域。

本稿第1--5节不要求

    J_j=R_j^2+(1-mu^2)(R'_j)^2                            (3)

在复域无零。它在整个实段当然严格正，但复域内的性质不可由此推断。

复用完整全载荷同构 T_j 与 E=T_+T_-^-1。原散射场由辅助球载荷 v=-T_-^-1 q_-^tr 构造，实际内迹精确为零；整个外迹为

    F=q_+^tr-E q_-^tr.                                   (4)

记同一个总场的完整径向导数

    b_j(mu)=partial_r U(R_j(mu),mu).                      (5)

b_j 是 O_j 内的全纯函数。具体理由：q_j^tr 是原整轴对称源的复角表达，轴的平方根通过整个 Cartesian 偶次横向展开消去。用 R026 的 q=8 全载荷逆取得 v in A_tau^8；完整球模态径向微分只增加一阶 n，故评价在端圈有 H^7 迹。有限和全纯，H^7 收敛经 Cauchy 积分识别为 O_j 内全纯 b_j，并在所需较低圈至少 C^2。有界场域不是仅凭三个源作出的任意载荷逆声明：逆先由 R025 对全部载荷证明。

对实径向增量 k_-,k_+，微分整个移动内壁的零迹给 Euler 形状场

    w|Gamma_-=-b_- k_-,  w outgoing.

真实外域唯一性遂给完整内禀导数

    DF[k_-,k_+,dotlambda]
       =-E(b_- k_-)+b_+ k_++sum dotlambda_l R_l.         (6)

R_l 是原三个源方向的完整总响应；仅散射部分出射。式(6)无需除以 J_j；在非零外残差点也成立，外项始终是完整 partial_r U。

若改用正常速度/其他标签，须保留 T_+ dot grad F；若识别移动输出，须保留

    D(C_R F)[k]=C_R DF[k]+(DC_R[k])F.                    (7)

只有在 F=0 才可将对应项删去。本版后续所有符号命题明确在 F=0 的实际记录处使用。

此时两个 b_j 都不恒零。若某个 b_j 恒零，因整张零壁上切向导数为零，整个 Dirichlet 与 Neumann Cauchy 数据皆零；唯一延拓使 U 在整个内障碍物外域为零。于是非零原整入射成为整个出射解，矛盾。原源非零由 a_inc 系数一及三个整源线性独立保证。无需 z!=0；不得将总场本身称为出射场。

## 2. 全环域坐标定理：倒数径向曲线，而不是旧共形 Q

定义两条真正由实壁确定的平面曲线

    Sigma_j(theta)=exp(i theta)/R_j(cos theta).          (8)

它们是正向正规星形 Jordan 圈；半径严格正且辐角恰为 theta。由 R_-<R_+，Sigma_+ 严格位于 Sigma_- 内部。又因 R_j>c、K>1/c，两圈都严格位于 |zeta|=K 内。

令 W_j={w:|w|>1, x(w) in O_j}，这是外圈 w_j 与单位圆之间的环域。置

    Phi_j(w)=w/R_j(x(w)).                               (9)

### 定理2.1

Phi_j 将 W_j 共形双射到 A_j：Sigma_j 与 |zeta|=K 之间的环域。逆 w_j(zeta) 在 A_j 全纯、单值，且

    Psi_j(zeta)=x(w_j(zeta))                            (10)

与原端圈参数化相同。两个壁的共同区域是 A_-=A_inner，且 A_- subset A_+。

**证明。** Phi_j 在闭环域连续、内部全纯、无极点。它在外边界一次正向映到 K 圆，在内单位圆上恰为(8)，也是一次正向参数化。对避开两目标边界的任意 zeta，辩值原理在环域中给

    # {Phi_j(w)=zeta, with multiplicity}
      =wind(K circle,zeta)-wind(Sigma_j,zeta).           (11)

该数在 A_j 为1，在 Sigma_j 内部及 K 圆外部为0。因此 A_j 的每点有唯一简单原像，其余两开区域无原像。内部点也不可能映到目标边界，否则全纯开映射性质会产生一个被(11)排除的邻点。故像恰为 A_j，且导数无零；得到共形逆。这里没有用“边界非零导数所以内部单射”的错误推论，而是完整计数给全局单射和满射。

Joukowski 映射在 |w|>1 单射，给 W_j 的拓扑。端圈只有 C^32 时，辩值原理可先向内逼近圈，再利用边界非零余量；结果不变。

内单位圆处 R_j 在实段附近全纯，且

    Phi'_j(e^{i theta})
      =R_j(cos theta)^-1
        [1-i sin(theta) R'_j(cos theta)/R_j(cos theta)] !=0.   (12)

因此逆在每个 Sigma_j 点的一个邻域解析延拓。紧圈给一条薄邻域；不需要延伸外端圈。系数实结构给 w_j(conj zeta)=conj w_j(zeta) 在对称域成立。证毕。

### 2.2 可用的整圈层和辅助内缩预算

对每个 K' in (1/c,K)，|zeta|=K' 在两个 A_j 内。其逆像是新的合法 Jordan 相位圈，内部 O_j(K') subset O_j。R_j 在新闭域无零。R025 定理可重新用于同一 c、tau'=log(cK')>0，处理全部解析载荷；这是同一实际解在不同域中的识别。

在任意紧 K' 子区间，圈和逆连续且余量保持。极限 K'=1/c 不在声明中，不能让正辅助指数无声消失。点值喷射访问下面的更内侧 zeta 点，仅使用原已经存在的场函数解析延拓，不是宣称该点也对应一个正 tau 的整圈算子。

改变辅助 c 为 c' 时必须保持 K 不变、tau_c'=log(c'K)>0；原全 Hankel 因子与 DtN 一阶按 R025/R026 精确配对。本稿不会从域 K 大于某阈值推断两轮廓 h+2L 已合法。

## 3. 同一个真实径向符号、正常单位识别与换圈指数

系数 Schwarz 定义为 f#(mu)=conj(f(conj mu))，f_R=(f+f#)/2、f_I=(f-f#)/(2i)。在 A_- 定义

    D_r(zeta)=b_-R(Psi_-(zeta)) b_+I(Psi_+(zeta))
                -b_-I(Psi_-(zeta)) b_+R(Psi_+(zeta)).   (13)

这是一个全纯函数，不随圈 K' 再定义。每个实零记录的实际 b_j 固定；每个 Psi_j 也由(9)同一逆固定。系数反射与复化不能换成圈上点态共轭。

在(6)的低 Hardy 空间中，用 R025 正 Fourier 识别及真实完整模式主项，径向两列的主符号是

    M_r=[[-v b_-R(Psi_-), b_+R(Psi_+)],
          [-v b_-I(Psi_-), b_+I(Psi_+)]],              (14)

其中 v 是两个非零传播主振幅之比，具有系数实结构并有周期对数。真实辐射、低模式和全部紧余项保留。该步骤是 R026 §4 已证明 Toeplitz 识别对(6)这两个实际径向乘子的直接应用，不把旧 C038 符号重新命名。

因而径向几何导数 Fredholm 当且仅当 D_r 在所用整圈非零；源有限列和有限规范不改变这个判别。指数为

    ind_R L(K')=-wind(D_r(K'e^{i alpha}),0).            (15)

可直接证明(15)：对可逆光滑2x2符号，极分解和行列式把符号同伦到 diag(exp(i n alpha),1)；SU(2) 圈可缩，正定部分可缩。非负 Fourier 上 exp(i n alpha) 的 Toeplitz 是移位，指数 -n。光滑尾逼近保持模紧乘积；真实紧余项不改变指数。实算子的复化具有相同 Fredholm 指数，不另乘二。

当 R026 正常单位合法时，取 kappa_j=sqrt(J_j)/R_j，实段正支。精确零壁上

    gamma_j=kappa_j b_j,
    Delta_normal(K'e^{i alpha})
       =kappa_-(Psi_-) kappa_+(Psi_+) D_r(K'e^{i alpha}). (16)

kappa_j 是其填充域内的无零全纯单位且 kappa_j#=kappa_j，所以该因子的绕数为零。真实正常/径向速度变换也是这个单位的乘法。故(15)与 R026 在同一域内的指数一致。它不证明全局取向，更不识别旧共形 Q 的圈。

若 K1<K2 为两个合法好圈，D_r 在闭中间环域全纯且边界无零，辩值原理给严格相对公式

    ind L(K2)-ind L(K1)
       =-N(D_r; K1<|zeta|<K2),                         (17)

N 包含重数。故“同一场换圈”并不保证指标不变。这里已经给出当前坐标的确切变化量，但没有把不同宽度的所有非线性零图无证等同。

## 4. 两轴测试点现在由合法域自动取得

令 epsilon=+1 或 -1，并定义

    zeta_epsilon=epsilon/R_-(epsilon),
    nu_epsilon=Psi_+(zeta_epsilon).                    (18)

### 定理4.1：点值和全部有限喷射的实际可达性

zeta_epsilon 位于 Sigma_- 上，却严格位于 A_+ 内；nu_epsilon 是 O_+ 内的实点且 epsilon*nu_epsilon>1。Psi_+ 在该点导数非零。Psi_- 经(12)延拓到该点，满足

    Psi_-(zeta_epsilon)=epsilon,
    Psi_-'(zeta_epsilon)=0,
    Psi_-''(zeta_epsilon)=epsilon R_-(epsilon)^2,
    Psi_-'''(zeta_epsilon)
       =3 R_-(epsilon)^2[epsilon R_-'(epsilon)-R_-(epsilon)]. (19)

**证明。** 对同一轴向角，Sigma_+ 的半径较小，而 |zeta_epsilon|<1/c<K；因此 zeta_epsilon 在 A_+ 严格内部。对称性和单射性使 w_+(zeta_epsilon) 为实数且与 epsilon 同号，|w_+|>1，故所述 nu_epsilon 位于外于实段的一侧。x' 在该外叶非零，Phi_+' 非零，所以 Psi_+' 非零。

在内轴 w=epsilon，x'=0、x''=epsilon、x'''=-3；Phi_-'=1/R_-，Phi_-''=-R_-'/R_-^2。逆函数微分立即给(19)。所有 R 值/导数在 epsilon 评价。

b_+ 及其任何有限阶导数在 O_+ 的严格内点 nu_epsilon 存在，由第1节全场 Cauchy 表示获得。b_- 在实端点 epsilon 的有限阶喷射亦存在。它们属于同一个原源实际场，不从虚构远处几何或额外入射取得。证毕。

这一步不要求 R019 的凸支撑、额外内缩深度、原边界核的绝对可积性、或新构造比已有 O_+ 更大的复域。也不把点 nu_epsilon 当成实三维壁上角点：它是合法复角表达中的一个实数坐标。

仅当两壁为同心球 a,b，(18)才直接化为

    zeta_epsilon=epsilon/a,
    nu_epsilon=epsilon*(b/a+a/b)/2.                    (20)

一般 R_j 下必须解已证明单值的(9)。不得用旧 Q 或名义宽度将(18)替成 cosh L。

## 5. 有限临界零消因子后的必要条件与实际非退化门

在实点 t 处，非零全纯 b 的 b# 有相同零阶，故 b_R,b_I 的共同零阶是 ord_t b，有限。允许其中一个实分量恒零，以另一项确定共同阶。

令 m 为 b_- 在 epsilon 的零阶，n 为 b_+ 在 nu_epsilon 的零阶，按完整局部因子分出

    b_-(mu)=(mu-epsilon)^m a(mu),
    b_+(nu)=(nu-nu_epsilon)^n d(nu),
    a(epsilon)!=0, d(nu_epsilon)!=0.                  (21)

这里临界重数需要精确认证；近似为零不允许用于除法。若两值非零，m=n=0，无此额外义务。

定义消因子后的实际相位 Wronskian

    W_epsilon=d_R(nu_epsilon)d_I'(nu_epsilon)
                       -d_I(nu_epsilon)d_R'(nu_epsilon). (22)

### 定理5.1

    D_r identically zero ==> W_+=W_-=0.               (23)

因此(22)任意一个非零即可排除恒等退化。更具体地，W_epsilon!=0 时，D_r 在 zeta_epsilon 的解析延拓满足

    ord D_r <= 2m+n+1.                               (24)

**完整证明。** 将(21)代入(13)，因子为

    [Psi_--epsilon]^m[Psi_+-nu_epsilon]^n,

其阶数由(19)及 Psi_+'!=0 恰为 2m+n。剩余行列式是

    H(zeta)=det[(a_R,a_I)(Psi_-),(d_R,d_I)(Psi_+)].

在 zeta_epsilon，第一列非零，且其导数为零；第二列非零。若 H 值非零，其阶为0；若 H 值为零，两列成非零比例，而第二列导数与第二列的行列式为 Psi_+' W_epsilon，不为零。因此 H' 非零，阶为1。得到(24)，从而(23)。没有在临界法向上直接除法，没有删除任一共零因子。证毕。

未消因子的旧形式 W(b_+) 在 n>0 时可能自动为零，而(22)仍可能非零。这个改进需要阶数和除后喷射的真实证据，不能靠增加小数位猜阶数。

### 5.2 首阶测试为零时仍可检查三阶相容性

在两个实评价点约去共同零后，rho_j=b_j/b_j# 是无零全纯芽。令

    H_+(zeta)=rho_+(Psi_+(zeta)),
    C_epsilon=3[R_-'(epsilon)-epsilon R_-(epsilon)].

若 D_r identically zero，则 H_+=rho_-(Psi_-)；(19)给

    H_+'(zeta_epsilon)=0,
    H_+'''(zeta_epsilon)-C_epsilon H_+''(zeta_epsilon)=0. (25)

这是同一实际场的必要条件。两项中任一非零亦排除恒等退化，后者可在前者为零时提供新信息。若已知 H_+'=0，可按 Psi_+ 的真实导数计算第二项：

    rho_+'''(nu) u1^3+
       rho_+''(nu)[3u1 u2-C_epsilon u1^2],
    u1=Psi_+'(zeta_epsilon), u2=Psi_+''(zeta_epsilon).  (26)

全部根分支由定理2.1固定；任何共零因子须先消去。C_epsilon 中的 R_-' 项不可在一般非球几何中删除。代码核对该项，另用形式芽演示首阶门为零不强制三阶门为零；该形式芽不是物理反例。

相容性的完整局部来源是几何全纯对合

    I_j(zeta)=Phi_j(1/w_j(zeta))
              =zeta/[w_j(zeta)]^2.                    (27)

它在 Sigma_j 的薄邻域定义，I_j^2=id，Psi_j I_j=Psi_j；固定点是两轴。恒等退化时共同相位芽必须满足这个真实对合。球面时 I_j=1/(a_j^2 zeta)，两次合成为常数倍；一般式(27)不是常数除法，不推出旧乘法周期或旧椭圆零点格。

## 6. 接回 R026 完整零集：删除的是一项符号前件，不是证明新源都有解

### 6.1 已合法域中的实际好圈取得

若(22)或(25)任一严格测试通过，D_r 在连通 A_- 非恒零。每个紧的合法 K' 区间（1/c<K'<K）中只有有限个圈穿过零点。故可选好圈，D_r 有严格正最小模；这不是事先假定实际符号非退化。

前件仍包括已成立的 R025/R026 Jordan 相位域。没有域时不使用本节。点值门通过也不自动给原 C038 的另一个空间证书。

若 J_j 无零在所需填充域，(16)使 R026/v001 的正常好圈前件成立。其完整有限失配图、c=0 等价和有限极限接纳直接复用。于是，在 R026/v001 的几何极限类中，可以将“极限整圈符号非零”替换为上述真实有限喷射的严格非零性。点在合法内部自动确定，但喷射数值不被虚构。

对 m=n=0 的门，实际几何/源有限极限中的 b 值与一阶导数连续；所以一个严格余量在实际近邻保持。高重数消因子的门若用于变化几何，还须认证保持所用除法的共零结构，或直接对已得到的好圈最小模使用连续性；不能把固定点的重数当成自动稳定。

### 6.2 径向版本不必把复 J 避零作为独立条件

R026/v001 的 Dirichlet端点定理及相位层构造本来不使用 J。以(6)替换其正常/径向转换后，完整实导数只含两个实际径向乘子 b_j；其 H^7/C^2 界来自第1节模式径向评价，无需 J。真实径向图的嵌入和实外域连续性只需 R>0、实 C^2 和严格嵌套；实 J>=R^2>0 自动保证实曲面正规。

因此其后续有限加边可以直接由(14)在径向空间构造；固定多项式失配、实段评价规范、共同物理角的二次余项和可和缩宽保持原证明。其余步骤逐项只用 R 避零、相位管分母、Dirichlet全载荷逆和 b 的乘子界，未用复 sqrt J。因此，在径向表述中可以把 v001 的复 J 条件删去，而将符号条件准确改为 D_r 的好圈。

这是对旧证明依赖的显式替换，不声称任何复 J 零都已在当前起始物理分量上实现，也不声称一般原源双零壁已新增。若 J 有零，不得仍称正常 Hardy 算子本身存在；使用的是这里不同的完整径向表述。与旧正常图重叠时，(16)及真实方程给精确识别；跨域全局取向仍不由此自动产生。

完整方程始终为

    F(R,lambda)=Z c_fin,
    Lambda(R-R_*)=beta,
    original-source physical zero <=> c_fin=0.          (28)

c_fin 与辅助球半径 c 不同。非零残差的(7)及切向项不删除。测试只让完整图的真实符号前件有一个合法有限检查入口；它不使(28)的全部失配自动为零、不保证向指定 u 或 |z| 方向通过。

## 7. 与原实例及下一障碍的关系

本版不重新计算原辅助双球、相容根或二阶响应。纯几何球限(20)与旧轴点一致，表明新坐标并非任意改名；非球情况下必须用(18)--(19)。旧已读 R026/v001 的非空物理实例与同一原源继续保留，但不计为本版新零点。

本版新增的可执行义务已经明确：对当前实际精确记录，在(18)给出的两个已合法内点评价 b_+ 的真实喷射；没有临界零时直接检查(22)，临界时认证共零阶与消因子；首阶失败可检查(25)。可由辅助球完整载荷和内点 Cauchy 公式取得严格误差。这里没有执行任何新的 PDE 喷射认证，也没有证明未知分支必通过这些门。

恒等退化若存在，必须满足两轴的全部上述相容关系；本稿未把“有限必要条件很多”当成排除恒等退化的证明。一个孤立好圈与跨圈指标不同；式(17)还显示跨越复零点的整数损失。无原全局 +2 传递、无 |z| 无界、无 |u|/|z| 趋零结论。原始系数一平面波终端未完成。

## 8. 计算及独立审查范围

verify_reciprocal_symbol.py 只执行本版所需的有限精确代数：一般轴点反函数二/三阶喷射、局部对合、消因子后的零阶上界及三阶相容式。全部有理运算；不计算新的物理解、未知场值、逆界或相位宽度。四份旧全文只核对字节，不运行旧程序。一般共形双射、真实径向导数及好圈桥由本文证明承担，不由脚本认证。

主要独立复核点：第2节环域完整原像计数与边界延拓；第1、3节真实径向响应/正常单位识别；第5节两侧共零因子及三阶系数；第6.2节旧尺度证明中正常单位的依赖替换。全部仍为作者候选。未核验全球优先权。

    RECIPROCAL_RADIAL_ANNULUS_IDENTIFICATION = PROVED_FROM_EXISTING_PHASE_GEOMETRY
    AXIS_JET_POINTS_IN_ACTUAL_DATA_DOMAIN = PROVED
    DEFLATED_AXIS_TEST = SUFFICIENT_NOT_VERIFIED_AT_UNKNOWN_NEW_RECORD
    THIRD_ORDER_COMPATIBILITY = NECESSARY_FOR_IDENTICAL_DEGENERACY
    RADIAL_NORMAL_SYMBOL_IDENTIFICATION = EXACT_WHERE_NORMAL_UNIT_EXISTS
    LEGAL_CIRCLE_RELATIVE_INDEX = MINUS_INTERVENING_ZERO_COUNT
    RADIAL_FORMULATION_REQUIRES_COMPLEX_NORMAL_SQRT = false
    FINITE_MISMATCH_ZERO_AUTOMATIC = false
    NEW_PHYSICAL_ZERO_OR_PDE_JET_CERTIFICATE = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
