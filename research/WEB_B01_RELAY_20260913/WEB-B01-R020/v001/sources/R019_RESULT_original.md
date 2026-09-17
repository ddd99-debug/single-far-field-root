# WEB-B01-R019 / v001
# 由内缩深度与法向弦偏差取得整圈实际场域：穿过 h=L 的全角证书

日期：2026-09-14。执行 WEB_CHAT_RESEARCH。
数学状态：AUTHOR_CHECKED_CANDIDATE；无非作者独立审查。
LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
原始固定 k>0、d 与系数一平面波的完整唯一性/精确反例终端：UNRESOLVED。

## 0. 精确接续与净增量

BATCH_INPUT_HEAD=14a6f1dacc70c8e96cc5f12143c38cfeb50be992。
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead。
输出：research/WEB_B01_RELAY_20260913/；author/web-b01-relay-20260913；Draft PR94。
R015 活跃保全版及其原字节不变；本稿不调用其参数解析图来补定义域。

R018 修复了两轴复杂路径上的原积分面特征接触，但没有整圈域。本稿的新增步骤是：把一般角点处的共形弦偏离内壁法向的代价写成一个几何量；用凸支撑面与实际可用的内缩深度比较；然后对复平方距离使用环域最小值原理。这样只核验端圈的有限维几何表达，就控制全部源点、全部角度以及整个中间环域，并取得一段严格跨过 L=log(1/Q) 的实际外法向解析域。

这不是假设整个核已经无零；核的正实部下界由下述支撑与弦偏差不等式推导。也没有把它叫作完整 C038 证书：给定有限源空间的场域，不等于任意边界载荷的终端宽度传播同构或复杂外域 resolvent。

主定理要求凸内壁、几何 Phi 的指定环域延拓和一个明确内缩预算。未证明所有 R010 极限满足这些几何条件，未对新的远处实际点验收该预算。另一个净增量是：固定内壁时，所需内侧 Cauchy 环带可对原三个整源同时选择，故不依赖 u,z 的数值；这来自实际有限源线性性，不声称对任意变化几何统一。

## 1. 实际对象、所需几何与源共同内侧环带

固定原坐标轴 d=e3 仅为共同被动实旋转。原源仍为

    q_lambda=a_inc+(u+i/10)b_inc+z p_d, p_d(X)=exp(ik X dot d).

给定一对已经存在的精确、解析、同轴、严格嵌套径向声软壁，内体记 K，外体记 Dplus。U=q_lambda+s 在整个内体连通外域满足 Helmholtz，s 出射，两个完整 Dirichlet 迹为零。该主域论证也适用于尚未外零的原源内体总场；后续称为精确记录时仍须保留外零前件。

增加下述明确几何条件，不能从径向紧性自动推出：

(G1) K 是含原点于内部的凸体，边界解析光滑；不需要严格正曲率。
(G2) 已给的共同子午参数化 Phi 具有实系数 Schwarz 对称性，且在一个包含闭环域 exp(-(L+r0))<=|w|<=exp(L+r0) 的开集全纯，r0>0。Phi' 在该闭环域无零；在 Q<=|w|<=1 上它仍给原嵌入壳层与正确向外的径向方向。这里 L=log(1/Q)>0。仅有两张实壁解析不保证 G2。

记 P(zeta)=(Im zeta,0,Re zeta)，这是从复数到实子午平面的实线性等距识别。对实 theta 定义

    B_theta=P(Phi(Q exp(i theta))) in partial K,
    A_theta=P(Phi(Q^-1 exp(i theta))),
    c_theta=A_theta-B_theta,
    n_theta=原内壁在 B_theta 的实单位外法向,
    s_theta=n_theta dot B_theta>0.                     (1)

凸性和原点内含给 s_theta>=r_in>0，其中 B(0,r_in)subset K。A_theta 只是几何延拓所得的实子午点，不是另加物理墙。

### 引理1.1：原有限源空间共享一个实际内侧环带

固定这张内壁。对 f1=a_inc、f2=b_inc、f3=p_d 分别解真实内障碍物零 Dirichlet 出射问题，记总场 U1,U2,U3。每个场都在整张解析内壁上为零。R010 的已读解析边界估计及 R018 的薄管拼接给各自一个真实内侧环带。取三个环带的公共较薄部分，存在 epsilon0 in(0,1)，使对所有 0<epsilon<epsilon0，曲面

    S_epsilon=(1-epsilon)partial K

与它到原壁的整个径向带均在三个延拓域内。

由实际外域唯一性与线性性，原源的总场精确为

    U_lambda=U1+(u+i/10)U2+z U3.                        (2)

这条等式也在共同内侧延拓成立。因此 epsilon0 与 u,z 无关。固定 epsilon 后，两项 Cauchy 数据的完整范数有

    ||U_lambda||_(C0(S))+||partial_nu U_lambda||_(C0(S))
       <= C_S[1+|u+i/10|+|z|],                         (3)

C_S 可由三个真实基础场的对应范数之和取到。证明只用了有限交、同一场的解析唯一性及三角不等式，没有从任意密度的实 C0 范数推出内侧解析延拓。

epsilon0 和 C_S 在本稿只保证存在，不宣称它们对未知变化几何类已有共同数值下界/上界。整个 source span 被保留，而不是替换原指定源。以下选一个实际可用 epsilon<epsilon0。

## 2. 全角复杂点的几何：特征球及法向弦偏差

外壁的复杂角表达为

    X(w)=((Phi(w)-Phi(w^-1))/(2i),0,
          (Phi(w)+Phi(w^-1))/2).                       (4)

对 w=Q^-1 exp(i theta)，实系数对称性给 Phi(w^-1)=conj(Phi(Q exp(i theta)))，所以

    Re X=(A_theta+B_theta)/2,
    Im X=J c_theta/2,                                 (5)

其中 J(x,0,z)=(-z,0,x) 是子午平面的直角旋转。因此 |Im X|=|c_theta|/2。

对任意实源点 Y，复平方距离始终用无共轭双线性积：

    Z(w,Y)=(X(w)-Y) dot (X(w)-Y),
    Re Z=|Re X-Y|^2-|Im X|^2.                          (6)

其真实特征集合还需满足 Im Z=0；仅 Re Z<0 不等于核有真实奇点。本稿构造较强的正实部证书，不混淆这两件事。

定义非负的法向弦偏差

    d_theta=(|c_theta|-n_theta dot c_theta)/2,
    chi=max_theta d_theta/s_theta.                    (7)

当 c 的外法向分量 c_n=n dot c 为正时，有完整恒等式

    d_theta=|c_tan|^2/[2(|c|+c_n)].                    (8)

因此这个代价对小角度偏转是二次的；它不是整个 Phi 必须靠近某个球的范数假设。两轴上 c 与外法向一致时 d=0，解释了 R018 两轴论证中缺少的全角代价。

## 3. 主定理：一次内缩预算控制整圈、整带和越过 L 的实际场

### 定理3.1（整圈内缩证书）

在第1节的实际场与 G1--G2 条件下，如果能取一个真实可用的 epsilon，满足

    chi<epsilon<epsilon0,                             (9)

则存在 eta>0，使同一个实际 U_lambda 及实际外法向 gamma_+ 有单值全纯延拓到完整外角椭圆 E_(L+eta)。这个域对固定 K、Phi 和原三个整源共同有效，且给全边界的有限范数界。

这里 E_h 的边界为 mu=(exp(h+i theta)+exp(-h-i theta))/2；h 是对数宽度。该结论不要求 z非零、外法向无临界零或原两控制可逆。

**端圈的实际核下界。** 置

    delta=min_theta(epsilon s_theta-d_theta)>0.        (10)

每个 Y in S_epsilon 都满足凸支撑不等式

    n_theta dot Y <= (1-epsilon)s_theta.

令 T=|c_theta|/2。由(5)--(7)得到

    n_theta dot(Re X-Y)
       >= c_n/2+epsilon s_theta
       = T+epsilon s_theta-d_theta >= T+delta.

故对全部 theta 和整个实积分面 S_epsilon，

    Re Z(Q^-1 exp(i theta),Y)
       >=(T+delta)^2-T^2 >=delta^2.                   (11)

这保留所有源点方位角，不是只在子午截面上积分。凸性仅用于支持平面，不需相位正性或 Hopf 引理。

**从端圈到整个环域。** 实结构给

    X(1/conj(w))=conj(X(w)),

所以同一下界在 |w|=Q 也成立。对每个固定 Y，Z(w,Y) 在 Q<|w|<Q^-1 全纯；其真实部是调和函数。环域最小值原理因此给

    Re Z(w,Y)>=delta^2,
       Q<=|w|<=Q^-1, Y in S_epsilon.                  (12)

这一步关闭了 R018 未处理的中间角度/中间宽度。只检验 |w|=Q^-1 的支持预算即可；不需要另行假设所有 0<h<L 的核已良好。

**严格跨越端宽度。** 在 G2 的一个较小闭环域上，取完整几何上界

    D_*=sup_(w,Y)||X(w)-Y||, V_*=sup_w||w X'(w)||.

沿实 log|w| 微分，|partial_h Z|<=2D_*V_*。因而可取

    0<eta<=min(r0/2, delta^2/(4D_*V_*)),               (13)

使整个 exp(-(L+eta))<=|w|<=exp(L+eta) 上 Re Z>=delta^2/2。V_*=0 的退化记号可将其替换为 1+V_*，得到始终有效的更小 eta。为有开邻域，实际使用(13)的严格一半。

**真实场识别。** 在内缩面上保留 f=U_lambda|S、g=partial_nu U_lambda|S。R018 的完整 Green 表示是

    U_lambda(X)=q_lambda(X)
       +integral_S [f(Y)partial_nuY G_k(X,Y)-g(Y)G_k(X,Y)]dS.
                                                               (14)

Re Z>0使 sqrt(Z) 有唯一正实部主支，且与真实外域的正距离支相同。整个核、任意固定阶评价导数在所述紧域一致全纯有界；积分因此给单值全纯延拓，绝对收敛。在 |w|=1 上它就是原真实外域总场；没有改变入射、出射部分或原两张物理墙。S 只是表示面，其 f 一般不为零。

**真实法向及两轴。** 定义

    N(w)=((w Phi'(w)-w^-1 Phi'(w^-1))/(2i),0,
          (w Phi'(w)+w^-1 Phi'(w^-1))/2),
    Jg(w)=Phi'(w)Phi'(w^-1).

Jg 在 G2 域内无零，在单位圈为 |Phi'|^2>0，其绕数为0；所以存在在单位圈取正的单值全纯 sqrt(Jg)。真实法向的延拓为 nu=N/sqrt(Jg)，标量 gamma_+(w)=nu(w) dot grad U_lambda(X(w))。

w->1/w使 X和N的横向分量同时反号。原实场轴对称，(14)的完整旋转积分也满足该对称，所以 gamma_+(1/w)=gamma_+(w)。它沿 Joukowski 映射下降为 E_(L+eta) 中的全纯函数。mu=±1处使用 w=±exp(s)，偶 Taylor 级数是 s^2 的全纯函数，而 mu∓1为 s^2乘非零解析单位；因此两轴没有遗漏。实际外壁的全部临界法向零被保留。证毕。

## 4. 完整边界范数与符号的可读场域，不冒称算子匹配证书

取严格较小外宽度 H<L+eta，(12)--(14)可用 R018 已证明的一至三阶完整核界。其参数可取 d0=delta/sqrt(2)，另保留全域 D0>=||X-Y||、V0>=||Im X||。

若 K1,K2 是 R018 的梯度与 Hessian 核上界，A_S为真实面积，M0=||f||、M1=||g||，Q1为原整个入射的完整梯度上界，则

    sup_(E_H)|gamma_+|
       <= N0[Q1+A_S(K2 M0+K1 M1)],                   (15)

N0是上节整个复域内 ||nu|| 的上界。式(3)使右侧可按原三个基础场给线性源系数界；没有把未计算的 C_S 当成数值证书。更小椭圆内的全部固定阶角导数由 Cauchy 估计取得，不对极点直接除 sin(theta)。

固定内壁的实际法向 gamma_- 也在某个正小角椭圆 E_a 全纯，这来自同一内侧解析带和几何参数化。取

    0<sigma<min(a,H-L).

则同一真实 Cauchy 数据的

    D(w)=gamma_-R(x(w))gamma_+I(x(w/Q))
           -gamma_-I(x(w))gamma_+R(x(w/Q))             (16)

在 |log|w||<sigma 的全环域有定义，且所用两法向都是同一实际场。这样取得的是一个“Cauchy 数据匹配环域”，不是已经证明 C038 的“全边界载荷算子可接纳域”。

区别不可删除：本稿用的是三个特定内零场的跨壁延拓，不能由此推出任意 A_sigma 边界数据也能同样内延拓，或归一化 E对整个目标满射。C038 的复杂 exterior certificate、Green 全高频估计及所需规范条件仍须独立建立。没有那个算子前件时，即使能计算(16)，也不声称已取得 Fredholm 逆或其指数。

### 全模态证书接口

设实际内、外法向在 E_a、E_H分别有完整上界 Ma,Mb。以完整 Chebyshev 级数截到 N阶，各自尾在 E_s、E_(s+L)满足

    ea=2Ma exp(-(a-s)(N+1))/(1-exp(-(a-s))),
    eb=2Mb exp(-(H-L-s)(N+1))/(1-exp(-(H-L-s))),         (17)

0<s<min(a,H-L)。这来自整圈 Cauchy 系数界及全部几何尾求和，不只考察采样点。真实系数 Schwarz 部分有相同界。若 DN用两条完整级数的前N系数构造，则整圈上

    |D-DN|<=2(Mb ea+Ma eb+ea eb).                     (18)

右侧稍有冗余但保持所有乘积误差。只有已对整个圈证明 |DN| 下界超过(18)，才认定该实际D在该圈无零。DN的系数、Ma,Mb和求积误差都需实际认证；本批没有这样的新远处数据。

如果另有与本稿延拓相容的 C038 合法算子区间，(16)的非恒等性才能与 R016 自适应选圈结合。孤立坏圈、恒等D零、根本缺算子域与 u到区间端点保持分开。

## 5. 明确非球几何检验：两轴成功不保证整圈正实部

本节只检验几何，未声称该椭球对在原源下是新精确双零壁。取

    Phi(w)=w+kappa/w, Q=1/2, kappa=1/16.

Phi在 |w|>sqrt(kappa)=1/4 的所需环域单射：Phi(w1)=Phi(w2)且w1!=w2强制w1w2=kappa，与两模都>1/4矛盾。导数无零。内壁是旋转椭球，横向半轴3/8、轴向半轴5/8，凸且含原点；两轴的 R018 几何条件成立。

对一般 0<kappa<Q^2，记 Kq=Q^-1-Q，s=sin(theta)、c=cos(theta)。内径向法向向量与跨壁弦的子午分量分别为

    W=((Q+kappa/Q)s,(Q-kappa/Q)c),
    C=Kq((1+kappa)s,(1-kappa)c).

n=W/|W|，支持函数 h=(Q^2-kappa^2/Q^2)/|W|。完整行列式给

    det(W,C)=2kappa Kq^2 s c.

利用(8)、|s c|<=1/2、C dot n>=Kq(1-kappa)(Q-kappa/Q)/|W|，有整圈界

    d_theta/s_theta
       <= kappa^2 Kq^3 /
          [4(1-kappa)(Q+kappa/Q)(Q-kappa/Q)^2].        (19)

在指定有理几何上右侧恰为1/25。若实际基础场允许 epsilon=1/20 的内侧表示，则(9)整圈通过，delta>= (1/20-1/25)*(3/8)=3/800。这里的“若”是实际场内延拓深度，不是新造的物理解；几何代数自身精确、无角网格遗漏。

反检验使用同一几何的 w=2(3+4i)/5，原圈源点取内椭圆另一有理角：tan(beta/2)=49/100，再把源面缩至 epsilon=1/1000000。新脚本直接计算这个点的 Re Z，结果严格负。相反，两个轴上的同样内缩仍有 R018 的正下界。

所以“内壁凸且两轴能过L，任意小内缩便使整圈 Re Z>0”不成立。这里仅否定这条正实部证明捷径；Re Z<0本身不等于Z=0，更不证明真实场奇异或原源双墙不存在。

这也说明(7)的全角弦偏差不是装饰性前件。支持门是充分条件，不是核无特征的必要条件；其失败仍可用更精细复路径、其他表示面或真正复杂源轮廓另行研究。

## 6. 本批关闭与尚未关闭的实际箭头

相对R018，本稿从两轴路径升为完整外圈/中间环域，并严格穿过L；关键是端圈支持预算和复平方距离的环域最小值原理，而不是增加旧相位公式的变体。它可用于已有精确有限记录，只需要原实际内零场、真实可用内侧带和可检查几何不等式，不假定符号非退化。

尚未证明：任意R010有限极限具有 G1/G2；其实际可用 epsilon0 大于几何chi；这些数在未知变化几何族中统一；全 C038 传播/复杂resolvent；原源z!=0普遍排除D恒等退化；全局取向及跨圈指标；u不离开原区间；|z|无界或指定数值新零点。

尤其，原三个内零场的共享内带是固定内壁结论，不直接提供整个分支的统一Cauchy半径。E_H中的实际法向域不是新的声软解，也不是任意边界数据的解析逆。所有原外零、入射、出射条件仍保持其原义。

## 7. 证据与状态

主承重输入：R018/v001 的实际内侧带、完整Green表示和全核导数界；R016只用于(16)及自适应宽度的准确使用范围；R010解析边界估计作为R018明确前件。原R015决定直接复用，不重新版本工程。

本批新标准库脚本只检验新几何分解、支撑预算、Joukowski共轭、明确椭球全角界的有理常数及反检验、全模态尾乘积误差代数。理论全角结论由正文证明，有限实例不是PDE离散化或独立审查。旧脚本不运行，旧文件只作字节绑定。源码、完整raw、stdout、INPUT与作者重放均保存。

    WHOLE_OUTER_CAUCHY_DOMAIN_ACROSS_L = PROVED_UNDER_G1_G2_AND_RETREAT_BUDGET
    RETREAT_BUDGET = chi < epsilon < epsilon0
    FIXED_INNER_WALL_FINITE_SOURCE_COMMON_COLLAR = PROVED
    FULL_C038_OPERATOR_CERTIFICATE = NOT_OBTAINED
    UNKNOWN_PHYSICAL_LIMIT_BUDGET_EVALUATED = false
    NEW_ORIGINAL_SOURCE_DOUBLE_ZERO_POINT = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

下一承重步骤：对目标实际有限记录比较真实epsilon0与几何chi，或将这个已取得的全角Cauchy域接到任意边界数据的终端宽度算子估计。不要因完整数据域成立就跳过后者，也不把域门失败宣布为物理分支停止。

WEB_SESSION_STATE=CONTINUE
