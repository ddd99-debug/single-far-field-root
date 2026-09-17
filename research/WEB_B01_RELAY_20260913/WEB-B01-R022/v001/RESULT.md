# WEB-B01-R022 / v001
# 旋转协变的复外域无极点定理：去掉全宽预解式相对小扰动前件

日期：2026-09-14；执行 WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE。
INDEPENDENT_AUDIT = NOT_RUN；LOCAL_RH_ACTION = NONE。
CANONICAL_PROMOTION = NOT_PERFORMED；ORIGINAL_TERMINAL_A_B = UNRESOLVED。

## 0. 固定输入、路线选择与净增量

BATCH_INPUT_HEAD = 2687559312ad98be5ee56457a68b8eebda935714。
HISTORICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead。
输出限 research/WEB_B01_RELAY_20260913/；原分支 author/web-b01-relay-20260913，Draft PR94。
R015 活跃版本 exported_v001_20260914 及两份原字节不改。

本批已读附件 R021 全文及交接。最初考虑重新从球外逆和小系数扰动构造非共焦临界响应；对照固定历史 C038/A §1–5 后，确认该近球论证与其已完成部分重合，不计为新成果。本稿转向 C038/A 仍明确作为前件的全复旋转宽度预解式条件(c)：

    sup_zeta ||a_ref^(-1)(a_zeta-a_ref)|| < 1.

新的内容不是假定这个逆存在然后再构造图，而是：对下述**旋转协变的完整外域延拓**，只用显式几何/系数的全宽椭圆性、真实实外域唯一性和解析 Fredholm 论证，证明复外域逆在整个闭旋转带上存在且一致有界，完全不要求上述相对小扰动不等式。

关键机制是准确的实平移协变性：一个复参数奇点若存在，就沿水平实线产生一段奇点；而具有一个真实可逆点的单复参数解析 Fredholm 族只允许孤立奇点。端宽度只需连续极限；以有限 Schur 行列式的零边界反射补齐，不额外要求 H+epsilon 的几何。

随后给出实际出射终端 DtN 估计和一条直接的全模式 Volterra 还原，得到该类的临界传播同构；内缩与外传使用同一场精确配对。没有新增两个永久入射控制，也没有形成新的双零壁点。

**不能偷换的条件：** 原 C038 使用的某个“先旋转、再截断差值”的延拓未必满足本稿的平移协变性。本稿要求先选完整实延拓、再整体旋转，并对这个新延拓核验几何条件。旧延拓的系数证书不能原封不动移给另一延拓。该限制与删除(c)同时保留。

## 1. 实际外域、完整旋转延拓与纯几何前件

固定原 k>0、d；实旋转只用于共同坐标，原入射始终

    q_lambda=a_inc+(u+i/10)b_inc+z p_d, p_d(X)=exp(ik X dot d).

以下复参数记 zeta，绝不与平面波系数 z 混用。考虑给定同轴解析嵌套两墙 Gamma_-、Gamma_+，Q in(0,1)、L=log(1/Q)，其共同子午表示为 Phi。原外域和完整零迹条件在需要称为物理解时仍全部要求；传播定理本身允许任意解析 Dirichlet 数据。

固定 sigma>0，H=sigma+L。采用 C038/A 的实际共同子午几何：Phi 在 e^-H<|w|<e^H 全纯，有保留的 C^32 端圈极限；全部使用的 divided differences、P、导数积及其平方根有非零一致界。实壳层规则、嵌入、外域连通。此为明确几何前件，非 R010 的逐壁小椭圆结论。

在外壁附近取 s=log r，写实际轴对称坐标

    X(s,omega)=(P(s,mu)omega_1,P(s,mu)omega_2,Z(s,mu)), mu=d dot omega.

用 s=0 的 P,Z 三阶 Taylor 多项式构造 X^J。这正保留实际边界位置、第一法向/规范以及下面需要的三阶径向 jets，不在原域之外评价 Phi。

取一个固定的圆球参考环域

    O_0={x in R^3:1<|x|<R}, R>1,
    V={v in H^1(O_0):v|S_1=0}.

提供一个完整实 C^12（实际可取光滑）微分同胚 Xi:closure(O_0)->closure(B_R\D_+)，满足：靠近 |x|=1 时 Xi(e^s omega)=X^J(s,omega)；靠近 S_R 时 Xi(x)=x。它可使用径向截断连接，但所有截断先固定在 Xi 内。其角变量具有下面所需复旋转延拓。存在这个实延拓及其复域仍是可核验的几何前件，不作为任意有限极限的既成事实。

令 R_zeta 为绕固定垂直于 d 的实轴的复正交旋转，R_zeta^T R_zeta=I、det R_zeta=1。定义**整个**延拓

    Xi_zeta(x)=R_-zeta Xi(R_zeta x).                    (1)

径向截断只依赖 |x|；在复角延拓中径向变量保持不变。因 Xi 在外球旁等于恒等，Xi_zeta 在那里仍为恒等。对实 zeta，Xi_zeta 映向绕同一轴旋转后的实际障碍物外域，并非虚构边界条件。

设 S={zeta:|Re zeta|<a, |Im zeta|<H}，a>0。要求：

(Ga) (1)及空间导数在 S 中对 zeta 范数全纯，至 |Im zeta|=H 连续；Jacobian、其逆及所需有限空间导数统一有界，Jacobian 不为零，平方根/规范分支一致。

(Gb) 置 J_zeta=det D Xi_zeta、A_zeta=J_zeta D Xi_zeta^-1 D Xi_zeta^-T。对闭旋转带和所有复向量 xi，

    Re [sum_ij (A_zeta)_ij xi_j conjugate(xi_i)] >= lambda |xi|^2,
    lambda>0.                                         (2)

A_zeta,J_zeta 及有限导数有统一界。仅在紧实子带 |Re zeta|<=a'<a 取最终一致常数即可。J_zeta 不要求实数，不另假定 Re J_zeta>0。

(Gc) 在共形壳层的匹配角路径，P、实际规范和下文零阶势具有所需保留有限光滑界。这是原几何/乘子条件，不是完整传播逆、DtN 界或符号非零条件。

本稿**不要求**任何 sup||a_ref^-1(a_zeta-a_ref)||<1，也不预设复杂外域可解。Ga–Gc 全部是给定坐标、系数和几何的条件。它们可能在某个真实有限极限失效；没有从“壁解析”直接推出它们。

## 2. 完整变分族是 Fredholm，而不是先假定可逆

在外实球使用频率 k 的**精确** outgoing 球面 DtN T_k，包含全部球谐和全部低模态。取反线性对偶 V'，定义

    a_zeta(u,v)= integral_O0 A_zeta grad u dot grad(conj v)
       -k^2 integral_O0 J_zeta u conj(v)
       - <T_k u|S_R, v|S_R>.                           (3)

A_zeta:V->V' 是(3)对应的算子。无穷远未被局部吸收边界或有限 DtN 截断替代。实际 f、源和法向只在后面从该完整解还原。

T_k 在第 l 模上的值是 k h_l^(1)'(kR)/h_l^(1)(kR)。实 kR>0 时分母无零，且 Re T_k<0：完整球 Hankel 平方模等于正系数的有限逆幂和，随正半径严格递减；Re(h'/h)为该模平方对数导数的一半。标准式见 NIST DLMF 10.49.17–18。因而 -Re<T_k f,f>>=0；T_k:H^(1/2)->H^(-1/2) 有界。

由(2)，(3)加一个足够大的实正 L^2 项具有统一 Gårding/强制界。V 嵌入 L^2(O_0) 紧，质量项 V->V' 紧；因此每个 A_zeta 都是指数0的 Fredholm 算子，包括连续端带极限。这里没有假定复波数问题可逆；仅由完整主部、精确球面边界及紧扰动得到 Fredholm 性。

Ga 使 A_zeta 在 S 中为范数全纯族。zeta=0 是真实外域拉回；齐次零迹加精确 outgoing 附着的核由真实外域唯一性为0。Fredholm 指数0给 A_0 真正可逆。这是唯一作为起点使用的实物理逆，不是调节过的 Robin 或壳层本征值逆。所需固定实外域强迫问题与 H^2 正则性按 Koyama (2007), Theorem 1、精确 DtN 变分等价和式(29)使用；本稿不执行其 FEM。

## 3. 完整延拓的协变性排除所有内部复极点

令 C_t u(x)=u(R_t x)，t实。由于参考域是圆球环域，C_t 在固定旋转不变 H^1 范数下为酉算子，保持 V。对所有 zeta、zeta+t 留在 S 的实 t，(1)精确给

    Xi_(zeta+t)(x)=R_-t Xi_zeta(R_t x),
    J_(zeta+t)(x)=J_zeta(R_t x),
    A_(zeta+t)(x)=R_-t A_zeta(R_t x) R_t.              (4)

外球 DtN 与实旋转交换，所以

    a_(zeta+t)(u,v)=a_zeta(C_-t u,C_-t v).             (5)

用固定旋转不变的 Riesz 同构把 V' 识别回 V 后，记所得有界 Fredholm 算子为 T(zeta)，则

    T(zeta+t)=C_t T(zeta) C_-t.                       (6)

注意：(6)中的平移 t 始终为实数，C_t 只是实旋转酉算子。没有把 C_zeta 声明为 V 上的有界算子，也没有用未经允许的复旋转相似变换直接反演。(6)对复基点 zeta 成立；仅仅知道“实 zeta 时物理问题可解”不够。

### 引理3.1：单复参数 Fredholm 协变族的无极点性

在连通开域 S 中，设 T(zeta)范数全纯、每点 Fredholm 指数0、某点可逆，并满足(6)的局部实平移协变，则每一点可逆。

证明：先说明使用的解析 Fredholm 事实。于任一点选闭补空间，T 的无限维大块是同构。邻域内该块的逆由真正局部 Neumann 级数取得，余下可逆性等价于一个有限方阵 Schur 补的行列式不为零；矩阵和行列式全纯。若邻域含一个可逆点，行列式不恒零，奇点孤立。沿连通域中的一条有限覆盖路径，从已知可逆点逐邻域延伸，这给通常的二择一：全域都奇异，或奇点离散。前一可能由 T(0) 可逆排除。

反设 zeta_* 奇异。由(6)，所有足够小实 t 的 zeta_*+t 都奇异。这是一段有内点积聚的奇点，与上述离散性矛盾。证毕。

应用第2节即得 A_zeta 在整个开旋转带可逆。此证明没有估计或假定相对同一个参考逆的全带差值小于1；局部大块 Neumann 仅用于解析 Fredholm 的有限化，不能与被删除的全带条件混称。

### 必须采用协变截断

若先取 Xi_zeta 的局部差，再以未旋转的非球 Xi 为基准截断，所得扩展一般不满足(4)。不能把以上证明用于这样的族而不核对恒等式。正确操作是先选择完整实 Xi（包括其径向截断），再按(1)旋转；球外恒等部分天然保持。这个改变不改变 zeta=0 的真实场，也不改变近壁的实际三阶 jets，但其全复域椭圆性需要对新扩展独立核验。

## 4. 精确端宽度仍无极点，不偷加 H+epsilon

只知开带无极点尚不足以取得临界宽度 H 上的范数；逆可能在边界趋于无穷。这里利用同一协变性和 Ga 的端带连续性补齐。

取 zeta_*=x_*+iH（下端同理），假设连续极限 T(zeta_*)奇异。它由第2节仍 Fredholm 指数0。选该点的固定补空间，使无限大块可逆。算子连续性给一半圆邻域内的同一大块逆，Schur 行列式 d(zeta)在半圆内部全纯、到直边连续。

边界版(6)使 d(x+iH)=0 对 x_* 附近全部实 x 成立。将变量平移到实轴，d 的连续边界值是实数0。Schwarz 反射（可直接由三角形 Morera 积分证明）把 d 延拓到整小圆盘；延拓在一段内实线为0，恒等定理使 d 在半圆内部恒为0，和第3节可逆性矛盾。

故两端 T 都可逆。连续逆定理随后给到端带的算子范数连续性。于任何 a'<a，紧性得

    sup_(|Re zeta|<=a', |Im zeta|<=H)
           ||A_zeta^-1||_(V'->V) < infinity.          (7)

这个有限常数不是数值证书。端点证明反射的是**有限 Schur 行列式**，不是未知物理解或整个复杂算子，因而没有增加几何解析域。

### 有限物理极限的一致性

若一个紧的实际几何参数族可在同一参考环域上选择上述协变 Xi_P，Ga–Gc的界共同有效且系数在闭旋转带共同连续，则全部 A_(P,zeta) 都可逆，逆在该紧参数积一致有界。若 P_n->P_* 于这些系数拓扑，真实复杂外域逆也在闭旋转带一致收敛。

所以在这个明确类中，单纯的“原全带 Neumann 比率达到1”或“出现复杂外域孤立预解式极点”不能成为有限极限的退出原因。几何/主部椭圆性是否保持仍是独立前件；不能从 R010 紧性自动得到它。

对于系数具有统一 C^2 参数依赖的族，实际逆微分为

    dR=-R(dA)R,
    d_i d_j R=R A_i R A_j R+R A_j R A_i R-R A_ij R.   (8)

(7)及系数界控制这些完整项。这里参数可以是物理几何参数；不假称已得到所有低正则形状变量上的非线性 Banach 逆。

## 5. 从实际复外域逆到终端 DtN：只复用已证明的 jet 计算

本节说明被删除前件实际进入了哪一个匹配估计。C038/A §2 的完整轴正则度量表达和三阶 jet Taylor 计算保留：用 y=sqrt(P)U 规范后，在真实 jet collar 中

    L_J=partial_s^2-A^2+V0(mu)+s V1(mu)+s^2 Q2,
    A=N+1/2,                                          (9)

Q2为系数有界的二阶球面/径向算子。两轴的 apparent sin(theta) 分母已在完整坐标表达中可去。该有限计算只用 Ga–Gc 的系数/规范界，不用旧条件(c)。本稿对这一已完成计算不重新计数。

由(7)、复杂强椭圆性(2)和真实零内迹，固定参考边界差商估计给

    ||w||H^(m+2)(collar) <= C ||f||H^m,
    m=0,1,                                            (10)

并有相应 normal trace H^(m+1/2) 界。证明：切向差商的能量取实部，由lambda吸收最高梯度项；系数交换项由有限C^j模控制；用方程解出第二法向导数。一次再微分给m=1。低H^1项由已证明的(7)控制。外球邻域坐标恒等，精确 outgoing 附着允许普通局部估计跨越该球，没有近似边界误差。

对一个 zonal 多项式 g，取真实试探 y_app=chi(s)e^-sA g，chi 在0附近为1、支撑于固定 jet collar。整个剩余是远离0的截断项、(V0+sV1)y_app，以及 s^2 Q2 y_app。其复旋转副本使用 g composed R_zeta；(4)和物理旋转协变保证同一算子恒等式，不把一般非zonal场当成原zonal方程。

全部高模式所需的积分是

    integral_0^infinity s^(4-2j) lambda^(2m+4-2j)
                exp(-2lambda s) ds
       =(4-2j)! lambda^(2m-1)/2^(5-2j),
    j=0,1,2; lambda=l+1/2>=1/2.                        (11)

故实际体力H^m范数被C||g composed R_zeta||H^m控制。以(10)解真实出射零迹修正后，所得场在整张外壁的值是g，其自然规范导数为

    B_Phi g=-Ag+C_Phi g.                              (12)

系数同物理正问题由唯一性识别；没有用另一个辐射条件选径向支。

对于正交归一 zonal 球谐，复旋转保持每个有限degree空间、不同degree仍正交，且

    ||Y_l0 composed R_(ih)||L2^2=P_l(cosh(2h))
                asymp exp(2hl)(l+1)^(-1/2).

等式可由球谐加法公式在两个变量中的全纯延拓取得；比较界由 Legendre 的正积分表示在theta=0附近的二次上、下界得到，对正紧h区间一致。输出的复旋转不预设已存在：先在实旋转上逐degree取系数等式，再通过实际逆的全纯性延拓；统一Sobolev界恰好证明全部系数可和。

因此(10)在m=0,1及Hilbert插值给

    C_Phi:A_H^(1/4)->A_H^(3/4) bounded.                (13)

所用 A_h^p 为完整Legendre平方权 exp(2hl)(l+1)^(2p)。由第4节，(13)成立到保留端宽度H，不再依赖旧全带Neumann前件。高低全部模态保留。

## 6. 一个直接的配对传播还原：有界反向解加物理唯一性给满射

为避免把终端DtN界直接叫作两墙逆，下面给出完整还原。实际共形壳层内令s in[-L,0]、P=横向坐标/sin(theta)。轴对称欧氏方程在 y=sqrt(P)U 中精确为

    y_ss-A^2 y+V(s,mu)y=0.                            (14)

写 M(s,theta)=|partial_s Phi(e^(s+i theta))|^2 的系数双线性延拓，

    V=k^2 M+(M/P^2-1)/(4(1-mu^2)).                    (15)

在实片 M 是通常正度量；复片不取点态共轭。(15)轴点的分子可去性和全部界由 Gc 保留。对 h(s)=H+s，V(s)是A_h(s)^(1/4)上的统一有界连续乘子。无需额外指数宽度：保留C^32端圈界给加权Fourier系数的可和多项式尾；完整Legendre/偶Fourier同宽等价见C038/A §6。

给外规范值g in A_H^(1/4)，其实际outgoing Cauchy对是 y(0)=g、y_s(0)=(-A+C_Phi)g。置r=-s、z(r)=e^-rA y(-r)，并定义

    K_r=(I-e^(-2rA))/(2A),
    W_r=e^-rA M_(V(-r)) e^rA.

W_r在固定A_H^(1/4)上的范数，正是V(-r)在A_(H-r)^(1/4)中的乘子范数。完整Duhamel式为

    z(r)=g-K_r C_Phi g
      - integral_0^r K_(r-v) W_v z(v)dv.              (16)

没有将W与指数交换。K_r范数<=min(r,1)，在r>=0算子范数连续，r>0时紧，K_0=0。标准Volterra逐次积分的L^j/j!界给唯一完整z及

    sup_r ||z(r)|| <= (1+||C_Phi||) exp(L sup||W||)||g||.

这不是小势假设。定义 T g=z(L)。由(16)，T=I+紧算子：K_L C_Phi紧；积分项由算子范数连续的紧算子Riemann和逼近，包括端点K_0=0。故T是指数0的Fredholm算子。

若Tg=0，将(16)的壳层解和第5节的真实outgoing外解拼接，值及规范一阶导数相同，因此没有任何界面delta源。物理U在整个内障碍物外域满足Helmholtz、真实出射，并在整个Gamma_-为0；实际外域唯一性给U=0，因而g=0。于是T单射，Fredholm替代给满射及有界逆。

令P_-=P(-L)、P_+=P(0)，实际复杂Dirichlet传播精确为

    E_-+ = M_(P_+^-1/2) T^-1 e^-LA M_(P_-^1/2)
         :A_sigma^(1/4)->A_H^(1/4).                  (17)

所有因子均有界同构。指数恰为H-sigma=L；没有把值域定义成目标空间，也没有用原三个源的有界性替代任意载荷。

### 内缩损失必须完整配对

若共同实子午壳层可稍向内延到s_s=-L-a，0<a<sigma，且该辅助面规则嵌入，则把(16)延长到L+a，目标余宽为sigma_s=sigma-a>0。几何评价仍在同一匹配环域中：s-h(s)=-H。相同紧性/物理零核论证给辅助面与外面之间的满射。

因三个传播都是同一个actual outgoing场的迹，严格有

    E_(-L->0)=E_(s_s->0) E_(-L->s_s),
    H=sigma-a+(L+a).                                  (18)

辅助面不是新声软墙。由微分(16)，规范自然法向保留一阶A损失，实际Cauchy对在辅助面满足

    U=P^-1/2 y,
    partial_nu U=(MP)^-1/2 [y_s-(P_s/(2P))y],
    ||U||A_sigma_s^(1/4)+||partial_nu U||A_sigma_s^(-3/4)
          <=C||g_inner||A_sigma^(1/4).                 (19)

两项不能独立选取；完整Green表示恢复(18)。没有要求h+2L<H，也没有声称本证书提供那两条更大轮廓。

## 7. 真实形状导数与有限极限中净删除的退出机制

(17)控制所有所需解析载荷，不仅原三个特定场。原实际源的完整法向和外迹按同一真实问题取得；保留的高几何正则性保证所需乘子。对真实法向速度的完整导数仍为

    D_xi F[h]=-E_-+(gamma_- h_-)+gamma_+ h_+
                     +T_+ dot grad_Gamma F.           (20)

源变化仅加原许可源响应。只有精确外零点才可删除最后一项。正常与共形坐标的转换包含移动模数dQ，沿用已完成的同宽完整转换；不把dQ设为0来宣称一般结论。若比较不同Q的函数空间，(16)必须用r=L v及H=sigma+L归一化；本稿(18)保持这个完整指数关系，不把未归一化的径向导数当成零阶算子。

对于系数在闭旋转带有共同C^2参数控制的固定宽度族，第4节真实逆变化和同一jet/体力论证给终端DtN的相应参数控制。本文不单独宣称所有低正则形状变量或任意移动宽度族已经具备完整非线性Newton余项和累计宽度预算。

本稿删除的前件是**协变几何类中的全宽预解式相对小扰动条件**。即便原条件(c)未通过，也不再据此判为复杂外域无解；协变Fredholm族不可能在内部或端宽度出现逆极点。旧有限jet强椭圆条件仍须真实核验，而且必须针对同一个协变完整延拓。

若一个有限物理极限有这样的共同几何证书，且规范/系数连续到极限，则其actual outgoing inverse不会单独失效，临界传播(17)仍然有定义并为同构。原两个控制的秩损失、同一合法域中的D恒等退化或某个圈上零、以及u到原区间端点，都不是这个预解式问题，不在本稿被合并或消除。

(17)是复Dirichlet传播，不是实两墙形状逆。实形状Fredholm性仍需真实Schwarz行列式；所有有限失配仍须精确为零。没有新增一个可保持非零的永久控制。

## 8. 反检验、与已有工作的差分及第一未证步骤

实参数都可逆加解析Fredholm本身不足够：在任意无限维Hilbert空间取秩一投影P，T(zeta)=I+zeta^2 P。所有实zeta时可逆，但zeta=±i有核。它不满足(6)。这是对拟用推论的精确算子反检验，不是原物理符号反例。

同样，“只旋转局部差值”的非协变截断不能用于本证明；完整协变身份必须在实际系数层面核对，不能由一个形式矩阵同谱样例代替。

本稿前半的无极点定理适用于远离球形的几何，只要Ga–Gc在所需旋转带成立；没有要求整个系数族接近球或同一个参考逆。本文没有构造一个已知小分支以外的新数值几何通过这些条件，也没有证明未知R010所有物理极限都有该类扩展。它不与R021的共焦z!=0双壁排除矛盾：传播证书不制造物理零解。

当前首要未证项：对实际待接续有限极限构造并认证协变完整外域延拓的全宽Jacobian/强椭圆余量；或证明一个足以替代它的实际匹配机制。R020只给特定零Dirichlet场的统一内侧带，不能单独补Ga–Gc。若几何证书成立，复杂逆条件(c)不再是另一项独立待证假设；之后仍须解决真正的符号/有限失配和指标问题。

没有取得新的数值双零壁，没有证明|z|无界或|u|/|z|趋零，没有原系数一平面波终端A/B。普通候选不停止研究。

## 9. 实际核验、来源与发布

新verify_covariant_resolvent.py只检查(4)的矩阵/实平移组合、Fredholm反模型、全Volterra核和配对宽度、完整jet积分恒等式。一般无极点证明由§2–4承担，实际PDE识别由§5–6承担；有限检查不等于独立审查或外域数值验收。所有新raw、stdout、复现记录及真实输入身份单独保存，旧solver不运行。

主要标准外部输入是固定实外域的真实outgoing唯一性、强迫解及普通边界H^2正则性，和完整球面DtN。已核对Koyama(2007)的Theorem1、精确DtN变分等价和式(29)，以及DLMF球Hankel模平方公式。解析Fredholm的有限化、端点反射和新的协变无极点论证在正文展开，不依赖未读取的复谱黑箱。C038/A §1–6用于准确对照旧条件、有限jet身份和已完成的轴/同宽基础；本批未重跑旧检验或宣称其候选已独立通过。

    COVARIANT_COMPLEX_EXTERIOR_POLES = EXCLUDED_UNDER_Ga_Gb
    WHOLE_STRIP_RELATIVE_NEUMANN_SMALLNESS = NOT_ASSUMED
    ENDPOINT_WIDTH_EXTRA_GEOMETRY = NOT_REQUIRED_BEYOND_STATED_CONTINUOUS_LIMITS
    ACTUAL_CRITICAL_DIRICHLET_TRANSFER = CONSTRUCTED_UNDER_STATED_GEOMETRY
    PAIRED_INWARD_OUTWARD_CAUCHY_DATA = PRESERVED_WITH_ONE_DERIVATIVE_LOSS
    ALL_R010_LIMITS_HAVE_COVARIANT_GEOMETRY_CERTIFICATE = NOT_PROVED
    GENERAL_SYMBOL_NONDEGENERACY = NOT_PROVED
    NEW_PHYSICAL_DOUBLE_ZERO_POINT = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
