# WEB-B01-R023 / v001
# 两壁同时形变的相位匹配响应：共同内部参考球、完整非线性失配与实际实符号

日期：2026-09-14。WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE。
INDEPENDENT_AUDIT = NOT_RUN；LOCAL_RH_ACTION = NONE；CANONICAL_PROMOTION = NOT_PERFORMED。
原始固定 k>0、d、系数一平面波的全类别唯一性或精确反例：UNRESOLVED。

## 0. 实际差分及承重依赖

BATCH_INPUT_HEAD = 2687559312ad98be5ee56457a68b8eebda935714。
HISTORICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead。
输出限于 research/WEB_B01_RELAY_20260913/，原 author/web-b01-relay-20260913 分支及 Draft PR94。
R015 活跃 exported_v001_20260914 的既定选择不变。

R022 定理1已证明：固定参考内球到一张小解析扰动外壁的真实全载荷评价，映到一个由几何相位预先定义的 Hardy--Sobolev 空间，是有界同构，固定目标识别后算子及其逆范数全纯。其完整证明、主项、紧余项和 Cauchy 投影已实际读完，原文按内容哈希保存在 sources/R022_RESULT_original.md。本稿承接这一作者候选，不重算其 Hankel/Legendre 估计，不把候选审查状态升级。

新步骤不是把任意内壁继续当作球，而是把同一个参考球放在两张真实变形壁内部；对两壁分别使用已证评价，再精确消去参考球载荷。由此证明两壁可独立作无限维小解析变化时的真实传播同构、参数解析性及完整失配公式。然后从这两个评价的全部主项和紧余项推导实际实两墙符号，区分复传播可逆与实几何导数 Fredholm。

R020 的特定零迹场内带不作为任意载荷逆使用；这里的任意载荷向内延拓实际支付正指数宽度。sources/R020_RESULT_original.md 只绑定这个范围对照，不作为新逆的前提。所有结论是球对附近的明确解析几何邻域结论，不证明未知全分支满足这种邻域条件。

## 1. 独立的几何空间与共同参考球

固定任意 0<a<b、k>0、sigma>0 和 p>=0。令

    L=log(b/a), H_-=sigma, H_+=sigma+L,
    r_v=a*exp(-sigma/2), s=sigma/2,
    0<d0<min(sigma/16,1/16).

r_v 是数学表示用的内部参考球半径，不是新的声软障碍物，也不是额外源。两个真实物理壁为

    R_-(mu)=a[1+eta_-(mu)], R_+(mu)=b[1+eta_+(mu)],
    X_j(omega)=R_j(d dot omega)omega.                    (1)

eta_j 在父椭圆 E_(H_j+8d0) 的 H-infinity 范数小；E_h 总表示对数宽度 h、焦点 +/-1 的 Bernstein 椭圆。实物理参数取 eta_j#=eta_j，其中 f#(mu)=overline(f(overline mu))。所有父域、宽度和范数先于解算子确定。

取一次充分小的 e>0。除以下证明中的算子条件外，先要求

    e<min(1/4,(a-r_v)/(4a),(b-a)/(4(a+b))).              (2)

于是整个实参数球中 r_v<min R_-、max R_-<min R_+，两壁正径向、解析、嵌入且严格嵌套；两个外域连通。不要求凸性或两壁共焦。可分别改变 eta_-、eta_+ 的任意解析系数。

对 j=-,+，令 w_j(alpha) 是下式在 exp(H_j+i alpha) 附近的唯一解：

    w_j/[1+eta_j(x(w_j))]=exp(H_j+i alpha),
    x(w)=(w+w^-1)/2, mu_j(alpha)=x(w_j(alpha)).          (3)

R022 §3 的完整压缩证明适用，因为 H_j=s+log(r_j/r_v)，r_-=a,r_+=b。父域余量还允许把 s 替换为 s+d0、s+2d0，分别应用同一证明后取有限个小邻域的交；不作无穷缩宽。

实参数时 mu_j 是包围 [-1,1] 的解析 Jordan 曲线，记内部 O_j。定义

    B_j^p={F holomorphic on O_j with Hardy trace},
    ||F||_(B_j^p)=||F(mu_j(alpha))||_(H^p(S1)).           (4)

H^p 的 Fourier 权为 (n+1)^p；B_j 的实子空间由 F#=F 给出。p=1/4 包括在内。两空间都是从(1)--(4)独立定义的，不以任何 PDE 值域定义。

## 2. 双壁全载荷同构：参考球载荷被精确消去

记 V_v[f] 为 r=r_v 上给定完整 Dirichlet 数据 f 的唯一真实出射场。令

    T_j f=V_v[f](R_j(mu),mu),
    T_j:A_s^p -> B_j^p.                                 (5)

A_s^p 是 R022 的完整正交 Legendre 指数空间。R022 定理1分别用于 (r_v,a)、(r_v,b)，证明 T_-、T_+ 都是有界双射，且在实际几何识别后与逆一起范数全纯。这里没有假定真实变形内障碍物的传播可逆；所用两个逆都是已经证明的球到变形面的评价逆。

### 定理2.1（两真实壁同时形变的临界传播）

在一个统一的充分小双参数球中，真实内障碍物 K_- 的完整出射 Dirichlet 传播为

    E_{-+}=T_+ T_-^{-1}: B_-^p -> B_+^p,                (6)

是有界双射，逆为 T_- T_+^{-1}。几何空间识别后，E、E^{-1} 在两个独立的无限维父解析参数 eta_-、eta_+ 上范数全纯，并在更小球中一致有界。

**实际场证明。** 给任意 f in B_-，取 g=T_-^{-1}f，并定义 v=V_v[g]。因参考球严格在 K_- 内，v 在整个 K_- 连通外域是无奇点的 Helmholtz 出射解；在整个真实内壁上的迹由(5)恰为 f。因此真实外 Dirichlet 唯一性识别 v 为 K_- 的实际解，不是一个替代的有界壳层解。它在外壁的完整迹是 T_+g，证明(6)。对任意指定外目标 y in B_+，取 g=T_+^{-1}y，再令 f=T_-g；同一个场给 E f=y，证明 onto。所有低模式、全角及辐射项都在 T_j 中，没有截断。

**共同固定目标。** 记 P_j 为沿 mu_j 的内部 Cauchy 投影，P_{j,0} 为参考椭圆投影。R022 构造

    S_j=P_j P_{j,0}+(I-P_j)(I-P_{j,0}),                 (7)

使 S_j 可逆且把 Ran P_{j,0} 送到 Ran P_j。记 C_j F=S_j^{-1}(F o mu_j)，则

    Ehat=(C_+T_+)(C_-T_-)^{-1}.                         (8)

每个因子与逆在固定 Hilbert 空间间全纯，所以(8)及其逆全纯；统一范数界直接为两个评价范数的乘积。取 R022 的真实 Neumann 邻域的有限交即可得到本稿 e；不把目标逆作为独立前件。证毕。

相对 R022 删除的正是“真实内壁仍必须是球”这一限制。被保留的是球对附近的强解析几何小性；没有推广到所有 R010 有限极限。

## 3. 一个方便实符号计算的固定识别

记 Pi_+ 为保留 alpha 的 Fourier 次数 n>=0 的投影，H_+^p=Ran Pi_+。定义

    J_j F=Pi_+[F(mu_j(alpha))].                         (9)

它也在小几何球中把 B_j^p 有界同构到固定 H_+^p，且与逆范数全纯。

证明：参考椭圆时由 R022 §2.2 的完整 Legendre/Fourier 证明可知 Pi_+:Ran P_{j,0}->H_+^p 是同构。将 Pi_+ S_j 与它比较，(7)给同一对空间中的小算子差，Neumann 级数证明结论。实参数时 mu_j(-alpha)=overline(mu_j(alpha))，所以 J_j 将 F#=F 精确映为“所有正 Fourier 系数为实数”的实 Hilbert 空间，逆也保持此性质。这里的实化不是在复角点普通取实部。

还需一个将用于第6节的紧性事实。P_j-Pi_+ 是光滑核算子：真实 Cauchy 核

    mu_j'(beta)/(mu_j(beta)-mu_j(alpha))

与标准圆核在 beta=alpha 处的 1/(beta-alpha) 项精确相同；相减后 Taylor 除法得到可去光滑核，离对角由 Jordan 单射性处理。周期接缝用相同 cot 核。于是 P_j-Pi_+ 在所有固定 Sobolev 阶上平滑。若 v in Ran P_j，

    (I-Pi_+)v=(I-Pi_+)(P_j-Pi_+)v,

所以 (trace_j) J_j^{-1}=I_+ 加一个平滑算子。对整个轮廓邻域解析的 m，

    J_j M_m J_j^{-1}=Toeplitz(m o mu_j)+compact.        (10)

在 H_+^p 与 l2 之间作多项式权识别不会改变主符号：有限 Laurent 带上的权比趋1，其差紧；光滑 Fourier 尾在算子范数可求和。此证明适用于全部 p>=0，不以单点渐近替代算子结论。

## 4. 原源、完整非线性残差与真实形状导数

原源保持

    q_lambda=a_inc+(u+i/10)b_inc+(x+i y)p_d,
    lambda=(u,x,y) real.                               (11)

令 q_j(mu)=q_lambda(R_j(mu)omega)。原三个入射是整个轴对称 Helmholtz 解；其 Cartesian 级数只用 Z=R mu、X_perp^2=R^2(1-mu^2)，所以 q_j 在实际父域内全纯，没有轴点平方根缺口。

设 g=-T_-^{-1}q_-。同一个真实总场和完整外迹为

    U=q_lambda+V_v[g],
    F=q_+-T_+T_-^{-1}q_-.                              (12)

内壁完整为零，散射仍在整个实际内障碍物外域出射。J_+F=0 当且仅当 F=0；不存在新增整源控制或少量点值替代全迹。两壁同远场的原物理解释因此不变。

取 J_j 识别，记 A_j=J_jT_j、Q_j=J_jq_j（本节 Q_j 只是迹坐标，不是历史整源控制 Q_j^*）。则固定目标中的完整非线性方程是

    Fhat=Q_+-A_+ A_-^{-1}Q_-.                          (13)

所有因子对强父几何参数和复化的 lambda 全纯。为证明场的法向系数是低空间有界乘子，使用第1节预留的 s+2d0 评价逆来解同一 q_-。其更强输入也在低空间；实际唯一性使两个解一致。故 g 在 A_(s+2d0)^p，场及径向导数在(3)的严格外邻域解析。物理法向的 metric

    kappa_j=R_j/sqrt(R_j^2+(1-mu^2)(R_j')^2)            (14)

在复邻域选择延续正实分支，因小几何而无零。于是法向和径向导数均为 B_j^p 上的有界乘子。没有从低空间的一般数据假定其额外正则性；额外余量只用于原整个源的实际系数。

**完整方向导数。** 对实径向速度 h_j，记 b_j=partial_R U(R_j(mu),mu)。固定源时在整个内壁微分 U(R_-)=0，Euler 场 w 的真实边界为 -b_- h_-，散射导数出射，唯一性给其外迹 -E(b_-h_-)。故

    DF[h_-,h_+,dotlambda]
      =-E(b_-h_-)+b_+h_++R_Gamma(dot q).                (15)

R_Gamma(dot q) 是同一真实内问题的完整源响应。这里内迹对整个邻域始终为零，外迹一般非零。以独立正常图改写时，(15)恰是

    -E(gamma_- h_-^N)+gamma_+h_+^N
       +T_+ dot grad_Gamma F+R_Gamma(dot q).            (16)

径向运动的切向分量含在(15)的完整 b_+ 中，不能在离零点将其删去。内壁切向项因整个内迹为零而为零。

在固定目标中还必须保留

    D(Fhat)=J_+ DF+(D J_+)F.                            (17)

若用(13)计算，可令 G=-A_-^{-1}Q_- 并使用全部算子顺序：

    dG=-A_-^{-1}(dQ_-+(dA_-)G),
    dFhat=dQ_++(dA_+)G+A_+dG.                         (18)

(18)自动包含(17)的输运。它不能将矩阵或算子不交换的乘积改序。

**真实二阶余项，而不是已完成低范数Newton。** 在一个已证复父参数球 B_r 上取 M>=sup||Fhat||，在 B_(r/2) 中且 ||v||<=r/4，一变量 Cauchy 级数给

    ||Fhat(P+v)-Fhat(P)-D Fhat(P)v||
          <=8M ||v||^2/r^2.                            (19)

M 有限由(13)和评价逆统一界得到。这里范数是强父几何及有限源参数范数；不把它改写成低 B_- x B_+ 形状范数余项。p 较低的速度仍先从稠密解析方向得到(15)，再作有界延伸。本稿没有在尚无完整定义域的低形状空间套非线性隐函数定理。

## 5. 内缩损失与外传精确相消，参考球不改变物理映射

令另一个内部球 0<c<r_v，并要求

    s_c=s-log(r_v/c)>0.                                (20)

还要求相同实际几何位于两个评价定理的共同小邻域；对 c 在一个固定允许紧区间可取有限统一小邻域。真实向内出射传播是

    P_{v,c}:A_s^p -> A_(s_c)^p,
    (P_{v,c}f)_n=[H_n(kc)/H_n(kr_v)]f_n.               (21)

R022 的完整全阶球比值给有界同构，同时相伴法向数据 Lambda_c P_{v,c}f 属于 A_(s_c)^(p-1)。它们是同一个场的 Cauchy 对，不可独立选择。

两个真实壁的相位参数完全不变，因为

    s_c+log(r_j/c)=s+log(r_j/r_v)=H_j.                  (22)

记从 c 出发的评价为 T_j^c。先对有限球模态，逐项保留完整 Hankel 得

    T_j^c P_{v,c}=T_j.                                  (23)

由已证有界性和稠密性推广到全空间。于是精确地

    T_+^c(T_-^c)^(-1)=T_+T_-^(-1).                     (24)

故(6)不是通过选择内部球制造的另一个物理问题。向内损失 log(r_v/c) 及向外增益一次配对，法向的一阶损失保留。对中间半径的导数可在光滑稠密域计算两个 DtN 项的相反符号，再由(23)推广；不单独把一阶 DtN 当作零阶有界项估计。

这种任意载荷延拓与 R020 的三源零迹统一内带是不同机制。R020 不必提供(21)，也不能用其半径将(20)删除。

## 6. 两壁形变后的真实实主符号，不预设物理非退化

本节用 J_j 及源 A_s^p 的标准加权系数将所有低空间识别到 l2。R022 §4 的完整列估计给

    A_j=Toeplitz(m_j)+K_j, K_j compact,
    m_j(alpha)=[r_v/R_j(mu_j(alpha))]
                /[sqrt(pi)*sqrt(1-w_j(alpha)^(-2))].    (25)

平方根取延续基准外环的分支。它全圈非零，几何小邻域中连续；实 eta 时 m_j(-alpha)=overline(m_j(alpha))，故其 Fourier 系数实。辐射的复数低项仍在 K_j 中，不被设为零。

Toeplitz 乘积满足 T_f T_g-T_(fg) 紧：Laurent 多项式时由单侧移位乘积的有限秩缺陷直接得；用光滑符号的 Fourier 绝对可和逼近及算子范数闭性推广。(25)及 A_- 的真正可逆性遂给

    J_+ E J_-^{-1}=Toeplitz(t)+compact,
    t=m_+/m_- !=0.                                     (26)

注意 t 一般不是常数，但它的 Fourier 系数实。

以 b_j=partial_R U|Gamma_j、b_{jR}=(b_j+b_j#)/2、b_{jI}=(b_j-b_j#)/(2i)。由(10)、(15)、(26)，实际径向形状导数的实复化主符号为

    M(alpha)=
      [ -t(alpha)*b_-R(mu_-(alpha)),  b_+R(mu_+(alpha));
        -t(alpha)*b_-I(mu_-(alpha)),  b_+I(mu_+(alpha)) ]. (27)

这是同一个实际 U 的两壁数据，所有复点都已由第1--4节构造合法。系数 Schwarz 对实 Fourier 系数识别后的实化相容；不是普通复点共轭。法向版本在精确零点由(14)把两个列各乘一个合法无零几何单位，所以同样的非退化条件成立。非零残差则使用完整(15)/(16)，不自行删除输运。

令

    Delta_ad=b_-R(mu_-)b_+I(mu_+)-b_-I(mu_-)b_+R(mu_+). (28)

### 定理6.1（已建立算子域中的完整实Fredholm判据）

实际径向形状导数 B_-^p(real) x B_+^p(real) -> B_+^p(complex viewed real) 是有界算子，而且

    it is Fredholm iff Delta_ad(alpha)!=0 for all alpha. (29)

任意有限个原源方向或有限秩加边不改变这个必要充分的 Fredholm 性质。它们可改变有限核余核，不可修补真正的符号零。

**证明。** 在第3节的实 Fourier 坐标中，实际导数的复化是矩阵 Toeplitz T_M 加紧算子。若 det M=-t Delta_ad 无零，则 M^-1 为光滑矩阵符号；上述乘积紧性构造左右逆模紧算子，故 Fredholm。

反之，设 M(alpha0)v=0、|v|=1。在解析 Hardy 空间中取归一化 Fejer/Dirichlet 波包 q_N(alpha)=N^(-1/2)sum_(n=0)^(N-1)exp(in(alpha-alpha0))，再乘 exp(iN^2 alpha)。其 L2 质量集中于 alpha0，全部频率趋无穷，所以在归一化 l2 中单位弱零，且 ||T_M(q_N exp(iN²alpha)v)||<=||M q_N v||->0。所有紧余项也趋零；Fredholm 算子在其有限核补上的下界给矛盾。先按 Sobolev 权识别到 l2 后作这一构造，故没有丢掉 p 阶。实算子 Fredholm 当且仅当复化 Fredholm；必要时取复包的实/虚系数部分中范数不趋零者，得到真实速度弱零序列。有限列或有限余维约束也只能产生趋零修正。证毕。

没有在此证明 Delta_ad 必非零。在 eta_-=eta_+=0 时，mu_-=x(exp(sigma+i alpha))、mu_+=x(exp((sigma+L)+i alpha))，(28)回到原球基点使用的真正 Schwarz 行列式；away from spheres 不宣称它与某个未构造的共同子午 C038 图已全等价。

若一个实际参数路径在本邻域中保持(28)整圈非零，固定 Hilbert 识别下实际导数连续，故 Fredholm 指数沿该路径不变。这是局部/路径指数不变性，不是跨零圈或非Fredholm点的指标传递，也不是全局行列式线可定向。R009 的 +2 不由(29)自动搬过来。

## 7. 有限极限稳定性、准确适用范围与未证步骤

取上述充分小参数球的一个严格内闭子球；若两壁和源在所用强父解析范数中趋于有限极限，则(8)、(13)给匹配响应、其复逆及完整物理残差在固定目标中算子范数/函数范数收敛。故在这个双壁邻域内，不会仅因“实际内壁一离开球，所有配对载荷域都失效”而产生退出。两壁可同时非球且非共焦。

这是实际扰动邻域而不是零壁存在定理。原辅助双球取其真实a,b及eta_-=eta_+=0，确属本邻域，非零原源的残差函数也完全定义；未声称任意邻近几何为双零壁。要说R004某段整零曲线已经以这里的强父范数进入，需要核对那条曲线的对应宽度；本稿不靠聊天摘要或仅C1实收敛补这个义务。

本稿主要删除的旧限制是 R022 的“真实内壁固定为球”。没有删除父解析几何小性，不提供未知整个分支的共同复几何界，不证明实际 Delta_ad 非退化，不证明实两墙有限失配全为零的无限步迭代。低空间速度有界导数与强父空间(19)之间仍有尺度义务；不能用(19)冒充低空间同宽Newton闭合。

不使用不存在的R018原源仿射线，不违反R002谱二重源刚性；本稿不在固定几何上制造多源零纤维。没有使用h+2L轮廓，故不把H>L当成R017两轮廓预算。u到源区间端点、恒等符号退化、孤立圈上零和整体未知匹配域分别保留。原题的唯一性全类别和系数一平面波反例合同不变。

## 8. 检查、来源及状态

verify_bilateral_transfer.py 仅检查本批的非交换评价/逆消元、完整离零一二阶导数代数、参考球更换不变性、两端配对预算及(27)的实符号行列式；它不验证R022的一般PDE分析，不计算新的物理点。全部有理输入、原始结果和stdout保留；作者在独立目录重复运行同一个程序以检查字节重放，不是非作者审查。

R022 承重原文逐字节保存在 sources/，R020 原文只用于说明特定场与任意载荷的区别。标准球Hankel式的来源仍是 NIST DLMF §10.49；本稿不重跑旧径向脚本。连续矩阵Toeplitz的判据属于经典理论，上面已经提供实际用到的左右参数子和弱零序列证明；没有从仅取得摘要的其他Toeplitz论文移入未读定理。无全球优先权声明。

    BOTH_INNER_AND_OUTER_ANALYTIC_SHAPE_VARIABLE = true
    ACTUAL_FULL_LOAD_TRANSFER = T_plus * inverse(T_minus)
    TARGETS_DEFINED_BEFORE_OPERATOR_RANGE = true
    MATCHED_RESPONSE_AND_INVERSE = NORM_HOLOMORPHIC_IN_TWO_PARENT_SHAPES
    FULL_ORIGINAL_SOURCE_NONLINEAR_RESIDUAL = PROVIDED_WITH_TRANSPORT
    REAL_FREDHOLM_CRITERION = ACTUAL_ADAPTED_SCHWARZ_DETERMINANT_NONZERO
    ACTUAL_SYMBOL_NONDEGENERACY = NOT_PROVED
    LOW_SPACE_NONLINEAR_ZERO_CONTINUATION = NOT_PROVED
    UNKNOWN_FULL_COMPONENT_ENTERS_NEIGHBORHOOD = NOT_PROVED
    NEW_ORIGINAL_SOURCE_DOUBLE_ZERO_POINT = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
