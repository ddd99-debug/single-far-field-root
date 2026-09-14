# WEB-B01-R020 / v001
# 固定解析几何类上的统一内侧延拓：有限极限 Cauchy 稳定性与整圈预算

日期：2026-09-14。执行 WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE。
INDEPENDENT_AUDIT = NOT_RUN；LOCAL_RH_ACTION = NONE。
CANONICAL_PROMOTION = NOT_PERFORMED；ORIGINAL_TERMINAL_A_B = UNRESOLVED。

## 0. 接续点、输入与本稿增加的内容

BATCH_INPUT_HEAD = 9fef3952bebc86c67ae58d06edeb95966c27c16e。
HISTORICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead。
输出仅在 research/WEB_B01_RELAY_20260913/，沿用 author/web-b01-relay-20260913 和 Draft PR94。
R015 活跃目录 exported_v001_20260914 及既定选择不变，不重新比较两个版本。

承接的是附件 R019 的整圈积分面定理。其具体尚未闭合预算是 chi<epsilon<epsilon0：chi 是几何弦偏差，epsilon0 是真实内零场能够跨壁延拓的深度。R019 只在固定内壁上通过有限源取交得到 epsilon0，没有排除它在变化几何的有限极限中趋零。

本稿在 R010 已明确规定的固定解析径向类内，证明统一正的内侧延拓深度和统一 Cauchy 数据界，并证明这些延拓数据随物理极限连续。这里不要求内壁凸，不要求第二张零壁，不要求任何匹配主符号或原两控制可逆。新的一致性不由“各点解析＋紧性”直接猜测；使用已核对的一手解析估计的常数依赖，再逐项证明其在本几何类中受控。

进一步给出完整径向 Taylor 递推及两项 Cauchy 数据的无穷尾界。将统一深度接入 R019 后，在极限几何的弦偏差严格小于该深度、且子午延拓保持的范围内，整圈实际场域可以统一通过有限极限。仍不取得任意边界载荷的 C038 同宽传播同构；第7节给出这个区别的全次数检验。

三个旧全文原字节放在 sources/ 并由 INPUT.json 绑定。特别是 R018_RETREAT_RESULT_original.md 对应附件“内缩积分面”稿（blob cd71a1945879b85fc1a51e2ef5126328d27dc717），不是当前远端同号“源二次符号”稿。没有覆盖或混用两者。

## 1. 实际单壁类和准确命题

保持原 k>0、d 和三条固定整个入射 q0=a_inc、q1=b_inc、q2=p_d。后面的估计可在线性空间中写为

    q_c = c0*q0+c1*q1+c2*q2, c in C^3, |c|_1=sum |cj|.

用于原研究时始终代入 c=(1,u+i/10,z)；估计整个三维源空间不改变原许可源，更不改变终端系数一平面波。

固定 A>1、M<infinity 和 0<r_*<R_*<infinity。E_A 是 Bernstein 椭圆，其参数是 A，不是对数宽度。令

    Rcal = { r holomorphic in E_A, sup_E_A |r|<=M,
             r([-1,1]) subset [r_*,R_*], r#=r }.

记 X_r(omega)=r(d dot omega)omega，Gamma_r=X_r(S^2)，K_r 为其内体。它们是同一原点下的正径向解析球型障碍物。R010 §2 的完整论证给出本类的紧性、统一弦长和导数非退化，以及固定实 k 的真实 combined-potential 密度逆一致有界性；本稿复用这些证明，不重报它们为新增。

对每个 r,c，令 U_{r,c}=q_c+s_{r,c} 是整个 K_r 外域中的真实零 Dirichlet 总场，s 出射。只在整个 Gamma_r 上取零边界；未引入第二道任意边界数据。

### 定理1（统一内侧复带及 Cauchy 数据）

存在 tau>0、sigma>0、epsilon_c>0 和有限常数 C,C_j，依赖固定 k、A、M、r_*、R_* 及固定 q0,q1,q2，而不依赖 r,c，具有以下性质。

1. 轴对称拉回

       V_{r,c}(t,mu)=U_{r,c}((r(mu)+t)omega), d dot omega=mu

   在真实 t>=0 侧定义后，有到闭乘积 {|t|<=2tau} times closure(E_[exp(2sigma)]) 的一个邻域的单值全纯延拓，并满足

       sup |V_{r,c}| <= C |c|_1.                         (1)

   此处 E_[exp(h)] 用下标明确表示对数宽度 h；与上面的 E_A 不混淆。

2. 可以选择

       0<epsilon_c<=min(1/8, tau/(8M)).                   (2)

   对全部 0<=epsilon<=epsilon_c，S_{r,epsilon}=(1-epsilon)Gamma_r 位于同一实际延拓带内。两个完整 Cauchy 数据

       f_{r,c,epsilon}=U_{r,c}|S,
       g_{r,c,epsilon}=partial_(nu_S) U_{r,c}|S

   拉回 S^2 后，在一个共同的较小正角宽度中解析，且所有固定阶实导数都有统一界 C_j |c|_1。

3. 若 r_n 在 R010 的局部一致解析拓扑中趋于 r、c_n趋于c，则 V_{r_n,c_n} 在严格较小的上述乘积域中连同任意固定阶导数一致收敛到 V_{r,c}。两项内缩 Cauchy 数据也收敛；可对 epsilon in [0,epsilon_c] 一致。

所有常数均为本稿证明给出的存在性常数。没有数值认证一个通用 epsilon_c，也没有从本定理声称未知整个分支已经满足 Rcal 的固定界。零源 c=0 情形平凡，允许之；物理双零壁应用仍要求其原非零源和全部外零条件。

## 2. 统一解析几何和实际外侧能量界

### 2.1 两轴在内的固定解析坐标

选择一次 1<A1<A2<A。单位球可用有限个固定实解析坐标 omega=Omega_j(y), y in R^2 覆盖，并选紧内子图及稍大图。可用有理球面坐标，因此在一个固定的小复杂邻域内，其系数、导数与面元分母均有界。

在实子图上 d dot Omega_j(y)属于[-1,1]。由固定坐标的连续性，一次缩小复杂 y 邻域，使其整个像落在 E_A2。于是所有 r in Rcal 的 r(d dot Omega_j(y)) 在同一复杂域有界 M。Cauchy公式给全阶、统一的几何导数模，而不是只有有限 C^m 范数。

以物理长度 t 为径向横向坐标，定义

    Psi_{r,j}(y,t)=[r(d dot Omega_j(y))+t]Omega_j(y).     (3)

在实 t 小邻域，Jacobian 的精确行列式为

    det D_(y1,y2,t) Psi = (r+t)^2
                      Omega_j dot (partial_1 Omega_j cross partial_2 Omega_j).
                                                                    (4)

r 的切向导数项在这个行列式中严格抵消。由 r>=r_*、固定球面子图的非退化，以及所有一阶导数的上界，真实 Jacobian 的最小奇异值具有统一正下界。r+t保持正；(3)的 t>0侧确实是物理外域。

再次缩小同一个复杂盒，利用全阶几何界和实分母下界，Jacobian及其逆、拉回 Laplacian 的所有系数都在共同复杂盒内全纯有界。故存在统一 B0,B1，使任意拉回系数 a满足

    sup |partial^alpha a| <= B0 B1^|alpha| alpha!。     (5)

真实主矩阵一致强椭圆，法向主系数的倒数一致有界。Dirichlet算子就是 v(y,0)=0，覆盖条件不退化。没有使用共形 Q、匹配外宽度或复杂远处外域证书。

### 2.2 真实外问题的统一低范数

R010 的真实边界密度逆给

    ||varphi_{r,c}||C0 <= C_density |c|_1.               (6)

固定源在所需有界实区域上的完整值也满足线性界。为把(6)推进到边界旁的体能量，而不假定该能量另有控制，使用真实 combined potential。

统一 C^2 边界和弦长下界给一个共同实管半径。评价点距壁为 a>=0时，以最近边界点为局部中心，源点到中心的切向半径记s。完整双层核分子有界于 C(a+s^2)，距离平方有下界 c(a^2+s^2)；Helmholtz的其他因子在固定区域受控。所需绝对积分由

    integral_0^b a*s/(a^2+s^2)^(3/2) ds <=1,
    integral_0^b s^3/(a^2+s^2)^(3/2) ds <=b

及单层核的可积界控制。远离对角的部分由统一弦长处理。所以真实总场在共同外侧实管中有

    ||U_{r,c}||C0 <= C0 |c|_1.                          (7)

这只是实评价点的核估计；不把它用于 R018 已指出的远处复特征点。

在较小外侧半图取固定截断 chi，利用完整零 Dirichlet 条件，将 chi^2*conj(U) 作为局部弱测试函数。实部 Green 等式和 Cauchy 不等式给

    integral chi^2 |grad U|^2
      <= C integral (k^2 chi^2+|grad chi|^2)|U|^2.

与(7)结合，所有拉回解在固定较大半图具有

    ||V_{r,c}||H1 <= C1 |c|_1.                          (8)

域和常数均统一。固定半图上的边界H2估计也一致：切向差商能量由统一实椭圆性控制，方程解出第二横向导数；低阶k^2项保留，固定截断的项由(8)控制。其常数只依赖本节已有的椭圆余量、有限系数模和固定图半径。这为下一节提供真正的低阶估计常数，而非预设解析半径。

## 3. 从准确的一手常数依赖得到统一延拓，而非仅取逐点半径的下确界

本节唯一新的非初等外部输入是 Costabel--Dauge--Nicaise, *Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains*, hal-00453934 v2。

实际核对范围：§2.6 的 Proposition 2.6.4及其法向阶数递推、Remark 2.6.8，和 Theorem 2.7.1(i)及其局部展平/有限覆盖证明。特别是 Remark 2.6.8 明确：解析估计常数连续依赖图半径、基础 H2 估计常数、法向主系数逆上界及系数解析模。这是本次一致化比 R010 的逐点调用新增的承重信息。SOURCES.md给精确页码和读取状态。

在第2节的固定半图上，所有这些量已有统一界：(4)--(5)控制几何/系数及非特征性，(8)及其H2估计控制基础常数。由上述结果并在一次固定较小半图取值，存在 C_a,H_a独立于r,c及m，使

    |V_{r,c}|_(Hm) <= C_a H_a^m m! |c|_1,
    m=0,1,2,...。                                      (9)

Lu=0，边界数据也为0，因而有限解析估计右端的全部高阶数据项消失。算子是实际拉回的 Delta+k^2，不把它改成Laplace，不使用频率趋无穷的一致估计。

这里的“统一”不是仅由各r有一个常数推出：Remark 2.6.8的每项依赖都已被固定。其嵌套递推中的系数可和级数由同一个几何比主控；法向递推中的非特征逆界一致。因此全阶常数不会在这类变化几何上失控。返回物理坐标的高阶变换也有共同全纯域与(5)，可以使用该书的解析换元估计；本稿主要保留拉回坐标，避免不必要的换元损失。

在再小一点的固定半图，Sobolev嵌入作用于m+2阶给边界处逐点界。因(m+2)!/m!仅为二次多项式，它可以吸收进新的指数常数。因此存在C_b,H_b，使

    sup |partial^alpha V| <= C_b H_b^|alpha| |alpha|! |c|_1
                                                                    (10)

在包括t=0的闭实半图成立。对任意边界中心展开全部(y,t) Taylor级数。多重指标求和的精确主控为

    sum_(|alpha|=m) (m!/alpha!) |z|^alpha
       =(|z1|+|z2|+|z3|)^m.

所以只要 H_b sum|zj|<1/2，Taylor级数一致绝对收敛且范数<=2C_b|c|_1。它在外侧与原解相同，并通过同一解析方程延拓到t<0及复杂t。

有限个固定球面子图共享这个半径。真实重叠上所有延拓与原外侧解相同，恒等定理使它们在较小管上相容；不会为同一物理点产生不同内侧场。可先在实径向管中拼接，再在相邻固定复杂子图中以相同Taylor芽识别。

轴对称性由真实外域唯一性和旋转不变性得到，并在解析延拓中保持。沿 omega(theta)=(sin theta,0,cos theta)复化，有限子图给一个共同的theta条带。函数2pi周期，且在theta->-theta及theta->2pi-theta下不变；在0和pi的偶Taylor展开下降到mu=cos theta，两轴处不除以零的sin theta。缩小一次得到定理1所述固定mu椭圆和t圆盘，并可留一层严格外余量。

这证明(1)。为在复杂角域也评价t=-epsilon*r(mu)，同时使用|r|<=M，并选择(2)；故|t|<=tau/8。在同一较小角域，r和

    a0=r^2+|grad_S r|^2

的代数全纯延拓无零（复杂角点用不取共轭的双线性平方；模号只是实切片记号）：实区间a0>=r_*^2，由已有统一复杂导数模一次缩小角宽度即可。因椭圆单连通，sqrt(a0)取真实正根的同一分支。完整法向和内缩Cauchy数据因此解析有界。

本证明不要求U沿实外壁的一阶导数处处非零；没有法向除零，也未为每个c分别缩小半径。半径是几何/算子量，幅度通过|c|_1保留。

## 4. 变化几何下，内缩 Cauchy 数据确实收敛

设r_n->r按R010拓扑、c_n->c。定理1(1)使全部V_n在同一个乘积复域局部一致有界。任取子列，在较小域用Cauchy估计、等度连续和对角抽取取得全纯极限W。

对实t>0及mu属于(-1,1)，评价点(r_n(mu)+t)omega在极限内壁外侧。R010已证明的真实密度逆连续性与外场连续性，识别W(t,mu)=V_{r,c}(t,mu)。先固定实mu用t恒等定理，再固定复杂t用mu恒等定理，得到整个乘积域W=V_{r,c}。所有可能子列极限相同，故原序列在严格较小复域一致收敛；Cauchy公式给所有固定阶导数收敛。

t=-epsilon*r_n(mu)保持在更小圆盘，且r_n连同角导数收敛，故组合后的f与g收敛。epsilon留在[0,epsilon_c]时上述余量一致，给关于epsilon的一致收敛。

因此，在固定R010几何类内，一个有限源物理极限不能仅因为“选取的真实内零场内侧解析半径趋于零”或“固定较薄内缩面上的归一化Cauchy范数爆炸”而退出本构造。这里排除的是这些具体机制，不是所有匹配图退出机制。

## 5. 可复现的完整径向递推及两项 Cauchy 尾

统一存在定理还需要接到R018的可核验Cauchy误差，而不是把内侧值当作新输入公理。以下给出从实际完整边界法向导数到内缩值的解析递推。

写r=r(omega)，R=r+t，g0=|grad_S r|^2，a0=r^2+g0。原Euclidean方程在V(t,omega)=U(R omega)中精确是

    [(r+t)^2+g0] V_tt
    +[2(r+t)-Delta_S r]V_t
    -2 grad_S r dot grad_S V_t
    +Delta_S V+k^2(r+t)^2 V=0.                          (11)

角导数在这里固定t。该式来自在固定物理半径下的角微分 grad_S -> grad_S-(grad_S r)partial_t；两次微分产生 -Delta_S r*V_t 项。包括全部角度和两轴，不用仅径向场近似。

令V=sum_(n>=0) v_n(omega)t^n，则

    v0=0, v1=[r/sqrt(a0)]gamma_-,                       (12)

并设v_-1=v_-2=0。系数完整递推为

    a0(n+2)(n+1)v_(n+2)
      =2(n+1)grad_S r dot grad_S v_(n+1)
       -(n+1)[2r(n+1)-Delta_S r]v_(n+1)
       -[Delta_S+n(n+1)+k^2 r^2]v_n
       -2k^2 r v_(n-1)-k^2 v_(n-2).                    (13)

在轴对称坐标中 grad_S f dot grad_S h=(1-mu^2)f'h'，Delta_S f=(1-mu^2)f''-2mu f'，无极点分母。a0只按上一节合法的非零解析单位求逆。

由于已证明在t圆盘|t|<=2tau和较宽角域有完整界，Cauchy公式给有限C0及一阶球面导数常数M0,M1（均<=C|c|_1），使

    ||v_n||C0 <= M0 tau^-n,
    ||grad_S v_n||C0 <= M1 tau^-n.                     (14)

取N>=1，V_N=sum_(n=0)^N v_n t^n，theta=epsilon R_*/tau<1。完整尾满足

    E_V = M0 theta^(N+1)/(1-theta),
    E_t = (M0/tau) theta^N[(N+1)-N theta]/(1-theta)^2,
    E_ang = M1 theta^(N+1)/(1-theta).                   (15)

这里的所有n>N均由(14)计入，没有把边界法向截断以后未控制的高模删去。

S_epsilon的单位法向和Gamma_r相同。完整链式表达是

    f_epsilon=V(-epsilon*r,omega),
    g_epsilon=[(r+g0/R)V_t - R^-1 grad_S r dot grad_S V]/sqrt(a0),
          R=(1-epsilon)r, t=-epsilon*r.                (16)

式(16)中的角导数仍固定t，不能误换成组合后的grad_S f；这样才保留变动评价点的切向贡献。令

    B_t=sup_S |r+g0/R|/sqrt(a0),
    B_ang=sup_S |grad_S r|/[R sqrt(a0)],

则精确系数计算时

    ||f-f_N||C0 <= E_V,
    ||g-g_N||C0 <= B_t E_t+B_ang E_ang.                 (17)

若v0,...,vN只是包围/近似，须把这些有限系数及角导数误差逐项加上；(15)只负责完整剩余尾。若(14)的实际常数尚未数值化，(17)仍是解析误差公式，不是一个通过了的数值证书。

本批只检查(11)--(17)的精确代数和全尾公式，不执行某个旧基点高阶装配，也不把此内侧Taylor计算说成新双零壁构造。其用途是为R018真正的Cauchy数据误差提供可执行来源。

## 6. 接入 R019：一个有限极限的整圈数据域稳定定理

考虑真实记录P_n，内壁r_n留在本稿Rcal，源系数有有限极限，且r_n->r_infty。另假设其凸内体、共同子午规范满足以下明确几何前件：

- Q_n->Q_* in(0,1)，L_n=log(1/Q_n)；
- Phi_n在含{ |log|w||<=L_*+r0 }的一个共同开环域有一致全纯界、非零导数及所需规范下界，并在其紧子域连同必要导数收敛；
- R019的几何量chi(P_*)严格小于本稿构造的epsilon_c。

取一次 chi(P_*)<epsilon<epsilon_c。完整弦、实际法向及正支撑函数随上述几何收敛，所以chi(P_n)->chi(P_*)。对尾序列有一个共同正数delta使

    epsilon s_n(theta)-d_n(theta)>=delta>0

对全部theta成立。原点内球r_*给支撑函数下界；分母不会消失。定理1和第4节使同一S_{n,epsilon}上的两项真实Cauchy数据都有统一界并收敛。

R019的全角支撑定理现在有了统一、已证明的内侧深度前件。因此其完整端圈核正实部下界在尾序列中一致。Phi的共同几何上界又使其跨端圈常数D_*,V_*一致，给一个共同eta0>0。

缩小尾序列，使|L_n-L_*|<eta0/4，选H=L_*+eta0/2。于是H>L_n且H<L_n+eta0。完整实际外法向gamma_+,n在同一个E_[exp(H)]的较小闭域全纯有界，并由全Cauchy积分收敛；可再留严格余量而使必要固定阶导数也收敛。内法向在共同小角域有相同性质。若还需由物理径向角换到共同子午角，使用已假设收敛且非退化的Phi规范作解析组合，缩小一次即可。

这给真正的“Cauchy数据匹配环域”在这些有限极限上的稳定性，不是先假定字段已经在该大外椭圆连续。

仍未证明全部R010极限满足子午环域条件、凸性或chi<epsilon_c；epsilon_c也未数值化。净增量在于：不再分别假定各P_n的内侧半径有正下界，亦不再分别假定内缩Cauchy范数有界。它们已由固定R010几何界与真实PDE推出。

## 7. 为什么这仍不等于任意载荷的同宽逆

一个必须避免的晋升是：零Dirichlet总场有统一内侧带，所以任意解析边界载荷也能在同宽下有界内延拓。

球面上已有完整出射径向比值给一个精确限制。固定球半径a及0<c<a，对一项zonal边界数据Y_l0，其出射延拓的c球迹是

    [H_l^(1)(kc)/H_l^(1)(ka)]Y_l0.

DLMF 10.47.5 的球Hankel与半整数阶Hankel关系，以及10.19.2的固定非零自变量、大阶数渐近，直接给

    H_l(kc)/H_l(ka)=(a/c)^(l+1)[1+o(1)].               (18)

这里仅需要渐近比趋于1，不引入未经使用的误差率。具体取单位输入 exp(-sigma*l)(l+1)^(-p)Y_l0，在A_sigma^p中的范数恰为1，而内延拓的同宽范数就是(18)的模，趋于无穷。若希望从角宽度sigma映到sigma'，有界性至少要求sigma-sigma'>=log(a/c)；当严格小于这个差时，全次数序列已经给出反证。删掉或附加有限个模态都不改变该指数序列。

本稿的均匀估计针对的是整个边界为零且保持给定整个入射的实际总场；(18)针对任意非零Dirichlet载荷。二者没有矛盾。给定有限源的数据域、无穷维载荷的算子域、真实符号非退化和有限源方向的兼容性仍是四个不同问题。

(18)这里只检验空间推论，不重新运行旧径向求解器，也不构造新的物理反例。尚无完整C038传播/复杂resolvent证书时，不能用本稿数据域或R019的D值宣布Fredholm；没有把积分表示的成功当成全非线性继续。

## 8. 实例、反检验和精确未证步骤

已存在的原起始辅助双球属于适当的Rcal且chi=0；本稿统一深度对它及留在同一解析类的变化内壁适用。这只说明新的几何门非空，不重报旧局部存在、不增加旧数值范围。

本批真正新增：

1. 固定R010解析类中，真实内零场的内侧复带、幅度与两项内缩Cauchy数据的统一估计；原R019只证明固定内壁。
2. 这些延拓和数据在实际有限物理极限下稳定，而非逐点任意选取半径。
3. 完整变动径向坐标的Taylor递推和同一内缩面上两项Cauchy尾，保留全角及全部混合项。
4. R019预算前件中的“真实内侧深度”不再是对每个记录的独立未知；在本固定类内可以用同一个epsilon_c。剩余的chi比较和子午几何域仍须实际验证。

一般匹配域、原源z非零的恒等符号普遍排除、跨圈指标与全局取向、u到区间端点及未知整个分支的R010界都未闭合。无新的数值双零点，无|z|无界序列，无原系数一平面波终端候选。

下一具体工作是对一个目标有限记录给统一估计中可用的实际常数并比较chi，或者把已稳定的有限源数据域接到真正的载荷空间。不能仅以更多结构自检代替这一实际比较。

## 9. 证据和审查范围

verify_uniform_collar.py只核对新的完整径向换元、系数递推、真实径向Helmholtz函数的有限系数实例、Taylor无穷尾代数，以及(18)的指数范数诊断。计算中使用的有理参数不是目标分支的已认证几何或新非零物理解。

本稿一般统一估计依赖第3节准确引用的一手解析正则性及第2节逐项一致化，不由有限代数检查代替。三个旧来源仅绑定实际字节，未执行旧代码。新代码、完整raw、stdout、来源、INPUT和作者第二目录重放记录均单独保存。

    UNIFORM_INTERIOR_COLLAR_ON_FIXED_R010_CLASS = PROVED_IN_STATED_SCOPE
    NORMAL_DATA_ON_FIXED_RETREAT_SURFACES = UNIFORMLY_BOUNDED_AND_CONTINUOUS
    UNIFORM_CONSTANTS_NUMERIC = NOT_CERTIFIED
    FULL_CAUCHY_TAYLOR_RECURSION_AND_TAIL = PROVIDED
    R019_RETREAT_RADIUS_CAN_COLLAPSE_IN_FIXED_CLASS = EXCLUDED
    R019_GEOMETRIC_CHI_BUDGET_FOR_UNKNOWN_LIMIT = NOT_VERIFIED
    FULL_C038_OPERATOR_DOMAIN = NOT_OBTAINED
    UNIVERSAL_z_NONZERO_IMPLIES_D_NONIDENTICAL = NOT_PROVED
    NEW_PHYSICAL_DOUBLE_ZERO_POINT = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
