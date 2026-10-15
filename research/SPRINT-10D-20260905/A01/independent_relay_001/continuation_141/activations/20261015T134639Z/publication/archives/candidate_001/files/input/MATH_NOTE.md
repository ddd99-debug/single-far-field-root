# C141 新数学入口：全复角二次曲面上的两族直线替代轴对称

证据等级 NEW_CANDIDATE_NOT_REVIEWED。下列分离公式需逐项核对，全 m 的一致估计尚未成立；后半部是建立在明确增长条件之上的新增候选证明，不是 C140 的既有接受结论。目的不是仅把 m=0 改成求和，而是补上非轴向时缺失的真实壁刚性机制。

## 1. 实轴方向与入射方向分开；使用完整复角空间

取第三坐标轴为固定椭球轴 b，d=(d1,d2,d3) 是同一个任意实单位入射方向。令

    f=sqrt(a_parallel²-a_perp²), kappa=kf,
    xi0=a_parallel/f>1, P(xi)=xi²-1,
    Omega=C\[-1,1],
    Q={omega∈C³:omega·omega=1}。

omega·omega 是复双线性二次式；||omega||=(sum|omega_j|²)^(1/2)。在 Omega 上取 s(xi)=sqrt(xi²-1) 满足 s(xi)/xi→1 于无穷。定义

    D(xi)=diag(s(xi),s(xi),xi),
    X(xi,omega)=c+f D(xi)omega,
    Phi(xi,omega)=kappa d·D(xi)omega。

实 xi>1、omega∈S² 给焦线补集的真实坐标，包含两条实轴射线，无需除以某个方位角。原 p(X)=exp(ikd·c)exp(iPhi)。复映射 X 可能有临界集；全纯场 W 建立于 Omega×Q，不先声称它能下降为全 C³ 上的单值函数。实域的坐标映射是微分同胚即可完成物理比较。

有用且需核查的固定代数：令 zeta=xi+s(xi)，则 zeta^(-1)=xi-s(xi)。在 Omega 上 |zeta|>1，因为 |zeta|=1 的 Joukowski 像为 [-1,1]，而无穷处选择外分支。因此

    h(xi):=s(xi)-xi=-1/zeta,  |h(xi)|<1。             (1)

这不是把非轴向几何误差设零，而是保留一个全域有界的相位修正。

## 2. 完整 (n,m) 表示与需要实际支付的增长

在完整 L²(S²) 上使用

    A_kappa=-Delta_S²+kappa² omega3²。

按方位 m∈Z 分解，每个子空间中以 n≥|m| 标号，取正交规范 Y_nm，使

    A_kappa Y_nm=Lambda_nm Y_nm,
    -i partial_phi Y_nm=m Y_nm,
    n(n+1)≤Lambda_nm≤n(n+1)+kappa²。

两符号和全部重数均保留。可先采用复方位基，sharp 在整个场上定义，勿将复基误当实基。这里的 Lambda 等于常用 DLMF 特征值加 kappa²，导入公式时匹配。

固定真实原壁入射系数

    a_nm=integral_S² exp(iPhi(xi0,omega))
                         conjugate(Y_nm(omega)) d omega。

令 R_nm^+ 为同参数的真实出射径向解：

    (P R')'+[kappa²xi²-Lambda_nm-m²/P]R=0,
    R_nm^+(xi)=exp(ikappa xi)/xi [1+O_nm(1/xi)]。

规范系数非零、定义域、单值性和导数均须证明。实轴流 P Im(conj(R)R')=kappa 给 R_nm^+(xi0)≠0，但不是统一分母下界。定义 r_nm=R_nm^+/R_nm^+(xi0)。目标全场为

    S_out=sum_{n≥0} sum_{m=-n}^n a_nm r_nm(xi)Y_nm(omega),
    W=exp(iPhi)-S_out,
    A_out=exp(-ikappa xi)S_out。                       (2)

a_nm 来自同一个 p；不假设每个系数非零，不除以它，不将 m 投影后的场当在任意未知壁上仍满足零值。

### 充分的全场估计 H（尚待证明）

证明 W,S_out 全纯于 Omega×Q，实域为原实际场的焦线外延拓，并且存在本固定问题的 R≥4、C≥1、B>0，使

    max(|A_out(xi,omega)|,|A_out^sharp(xi,omega)|)
       ≤ C exp(B(1+||omega||))/|xi|,
       |xi|≥R, omega∈Q。                             (H)

sharp 是完整变量系数反射 F^sharp(xi,omega)=overline(F(bar xi,bar omega))。Omega、Q与s的选择对共轭相容。

H 是一条明确的充分路线，不是必须证明的最强版本。后面只需要对每个经过实角点的两族复直线有同等的线性指数增长和径向局部有界；线别常数允许依赖该直线。不要求临近退化角点时常数一致。若能直接取得足够的实际共同零集估计，可绕过分别对各项取绝对值的强估计。

### 可执行的全 m 估计方案

乘 omega3² 在球谐 Y_lm 中只耦合 l,l±2，算子范数≤1。沿 C140 的压缩谱投影法，核对其大 n 泄漏界能否统一于 |m|≤n，不能只证明固定 m。

球谐多项式在 Q 上满足复角增长界，可由加法公式或显式齐次多项式证明；例如以 M=C(1+||omega||) 控制 |Y_lm(omega)|≤C sqrt(l+1)M^l。低有限段加高阶阶乘尾应给候选

    |Y_nm(omega)|≤C(n+1)^r M^n exp(CM),
    |a_nm|≤C B0^n/n!。                                (3)

第二式用 xi0 处的实际平面 exp(ikappa v0·omega)，v0=D(xi0)d 是固定实向量，先用球谐平面波系数，再用完整带状泄漏；不把待求和的范数命名为常数。

对径向初值，复用固定参考椭球外域的完整 outgoing DtN 逆。对 lift chi(xi)Y_nm，完整角能量及 m²/P 项给 H¹ 控制；Green 配对可争取

    |P(xi0) r_nm'(xi0)|≤C(1+Lambda_nm)。               (4)

其推导只用已经存在的单模实际外域解，不用未知全模延拓范数。对 sigma_nm=sqrt(1+Lambda_nm) 使用状态

    (r_nm, P r_nm'/sigma_nm)，
    derivative matrix =
    [0, sigma_nm/P;
     (Lambda_nm+m²/P-kappa²xi²)/sigma_nm, 0]。

因 m²≤Lambda_nm，这个矩阵在任何固定径向紧路径上的范数可由 C_K sigma_nm 控制，而非 C_K sigma_nm²。争取 r_nm≤poly(n) exp(C_K n) 及导数界。

须另证 exp(-ikappa xi)xi r_nm 在复无穷处全纯。C140 的 m=0 Hankel 重建不能原样使用。DLMF 30.11.3 给含 (1-xi^-2)^(|m|/2) 的径向 Bessel 级数，系数规范不同；可从带状角展开重建、验证递推，并证明每个(n,m)在共同外半径上的收敛，再用完整初值传播和圆周最大值取得统一(n,m)增长。固定m的多项式损失若随m增大，必须在最终常数中控制；形式出射渐近不足以使用最大模。

单值化入口：把正则角因子写为 (1-z²)^(|m|/2)F_nm(z)，尝试证明 F_nm entire 且有确定奇偶性；在 Omega 上 T_nm=P^(|m|/2)F_nm 满足径向方程。约化积分为 1/(P T_nm²)。非端点简单零点的留数由 ODE 消去，端点总留数可由奇偶性比较。奇m的平方根因子和两个端点绕行应整体核实，不凭 m=0 结论推断。

若(3)(4)及无穷幅值均付清，求和还含每个n的2n+1项，但多项式因子可吸收到指数生成函数。得到正规尾、任意固定阶导数、H，以及完整辐射与实际场识别。此链目前是研究计划，不是已证结论。

## 3. H 如何给出可用的两相位限制

在共同零点 W=W^sharp=0 上，由(2)有

    exp(ig)=A_out, exp(-ig)=A_out^sharp,
    g=Phi-kappa xi
      =kappa xi(d·omega-1)+kappa h(xi)d_perp·omega_perp。 (5)

原中心相位在定义W时仅提取非零常数，物理原p未改变。最后一项由(1)模不超过 kappa||omega||，不能删除。

H给出大|xi|共同零点上的

    |xi| exp(|Im g|)≤C exp(B(1+||omega||))。

故共同零集在有界omega上局部径向有界，且将小|xi|≤R的平凡界合入后，存在 L>0 满足

    |Im(kappa xi(d·omega-1))|≤L(1+||omega||)。          (6)

这一界针对同一原场的真实相关系数，不来自任意独立模态或自由源。下一步不使用高维次调和Liouville，而是回到一维复基变量。

## 4. 两族复直线：完整保留非轴向空间相关性

取任意实 omega0∈S² 且 omega0≠±d。在其实切平面选实正交单位向量 u,v，设

    ell_+=u+i v, ell_-=u-i v。

有 omega0·ell_±=0，ell_±·ell_±=0，所以

    L_±={omega0+s ell_±:s∈C} ⊂ Q。                    (7)

这是复二次曲面的两族仿射直线，不是真实新入射或空间旋转。因为d为实向量且omega0≠±d，

    d·ell_±=d·u ±i d·v ≠0。

因此可用 mu=d·omega 作整条直线的复参数：

    omega_±(mu)=omega0+ell_±(mu-d·omega0)/(d·ell_±),
    ||omega_±(mu)||≤A_line+B_line|mu|。                (8)

将完整W和完整W^sharp限制到同一 omega_±(mu)。重要：

    W^sharp(xi,omega_±(mu))

一般不等于 W(xi,omega_±(mu)) 作为两变量函数后再取系数共轭；后者会把 ell_+ 换成 ell_-。实际原壁的复化使前者与W同时为零，正是要使用的相位对。

(6)(8)给线上的

    |Im(kappa xi(mu-1))|≤L_line(1+|mu|)，

并给有界mu上的局部径向有界。可将L_line加大到至少4kappa。限制后的共同零集不是整个 Omega×C，因为在mu=d·omega0、xi→+infinity处，对应实角omega0，真实入射模为1而散射O(1/xi)。故每个非恒定共同germ位于一个闭纯一维解析分支。

C140 Lemma 5.2 是关于任意满足这些条件的解析曲线的引理，不只关于它的m=0场。准确复用它保留非零[-1,1]端值的最大值比较与取底包络，可得：

    在线上通过实 xi=b0>1 的非恒定共同germ，xi恒定。 (9)

不要求两族常数一致、不要求有限全局张数，也没有在切口上把场设零。

## 5. 从任意实际原壁得到二维共同零超曲面

设假想同远场，且H之前的焦线外实际延拓已付清。C140的去闭线段连通论证给

    U_D=U_tilde_E 于 G_D\Sigma。

在原壁远离Sigma的点，U_tilde_E=0，grad U_tilde_E=q_D nu。q_D非零点在整壁稠密，证明用原实际场的零Cauchy延拓，不使用参考场在焦线上的值。

避开Sigma以及omega=±d对应的两条实坐标曲线。它们在实空间至多一维，不含任何二维开壁片，因此剩余q_D≠0的点仍稠密。

取这样的实正规点 (b0,omega0)。实映射 X:(1,infinity)×S²→R³\Sigma 在该点是局部微分同胚。选择常相位theta，使 Re(exp(-itheta)W)的实梯度不为零。原光滑壁局部包含于这个实解析零超曲面，两者同维且正规，故局部相等。将两个实壁参数一起复化，得到复二维光滑超曲面 H_wall⊂Omega×Q。

W在实壁为零，多个变量的恒等定理使其在H_wall为零；W^sharp同样为零。须用局部解析图及两个实参数逐次恒等证明此点，不把一条实曲线的零值误当二维恒等。由于dW≠0，H_wall局部就是W=0的正规超曲面。

## 6. 条件性的角向刚性：同时使用两族切片

此节是本次新推导，须独立核验。固定上一节的实正规点。

情形一：W_xi=0。则角向微分beta=d_omega W非零。ell_+、ell_-张成T_omega0 Q，至少一条满足 beta(ell)≠0。限制到 Omega×L，W=0与H_wall相交为正规曲线；隐函数定理将mu写成xi的全纯函数，xi可作该曲线的局部参数。因此xi非恒定。H_wall上W^sharp也为零，于是与(9)矛盾。故

    W_xi≠0。                                             (10)

情形二：利用(10)，两条Omega×L_±中的交曲线都可将xi写成mu的函数，且都是非恒定的完整空间曲线。由(9)其xi均恒定。在原点微分曲线方程得

    d_omega W(ell_+)=d_omega W(ell_-)=0，
    因而 d_omega W=0。                                   (11)

这不是说全场角向恒定；(10)(11)仅在假想原壁的每个适用正规点成立。它们说明该处的共同零超曲面切平面等于角向切平面，因此 dxi 在原壁切平面上为零。

这些适用条件在原点附近的真实壁中开放成立。在一个小的连通正规壁片上逐点应用(10)(11)，得xi是常数b0。不能只在一个点证明切向导数为零就推整片常数。

于是W(b0,omega)在一个实S²开片为零。全纯函数限制到最大实子流形的局部实开片为零，意味着在Q的复邻域为零，再由Q连通得到整Q为零；或者先用实角解析唯一延拓取得完整S²零迹。需要写明这个二维唯一延拓步骤。

此时才得到了第二张完整共焦壁，而不只是一个复直线的零值。

## 7. 任意原d的完整共焦分类与全材料闭合

不能将C048的轴向陈述直接扩大为任意d。可在新稿中重建其实际包含全m的短证明：

若1<a<b、完整场在两张共焦壁均零，对全角模的径向系数R_nm有

    integral_a^b P|R_nm'|²
       +integral_a^b [Lambda_nm+m²/P]|R_nm|²
       =kappa² integral_a^b xi²|R_nm|²。

故Lambda_nm>kappa²b²的所有系数精确为零，只剩有限(n,m)。这是精确消失而非观测截断，且只在两张整壁已建立后使用。

每个留下的径向解令v=sqrt(P)R，得到

    v''+[kappa²+(kappa²-Lambda_nm)/P+(1-m²)/P²]v=0。

后两项在实xi无穷处可积，能量估计给R=O(1/xi)。有限和在整个焦线补集继续并在远处O(1/r)。从实际较小共焦障碍外域中的一个开壳继续到无穷远，就与同一个任意实方向的p+O(1/r)、|p|=1矛盾。无需p轴对称；完整非轴向模式已经全数保留。也可改用经过准确核对的C136任意d共焦结论，不能只用旧标签。

由此上一节的b0只能等于xi0。稠密正规壁点都在参考椭球上，xi(x)的连续性把结论推广到整壁，同时排除焦线上的潜在壁点。完整光滑二维边界嵌入参考椭球的开闭性给partial D=partial E，再由非空、有界、单侧完整边界得到D=E。未知D不需要轴对称。

## 8. 本轮还没有证明什么

目前H、其全m构造及条件切片链都只是待核方案；不能由这份札记宣称T_pro_all成立。最具体待攻箭头是完整实际(n,m)响应→足够的复直线增长控制及单值延拓。随后还必须核实真实壁复化、两族横截性和共焦终端的方向量词。

若H的某种绝对值估计失败，可寻找针对同一场的更弱相关估计；若切片方案失败，保存精确失败环节，不能以更大状态空间替代新约束。不重开一般辅助入射的奇异角谱商空间秩论断。

复直线与原方向点积只作数学分析工具，不增加任何观测方向。即使本轮完成任意d的长旋转椭球可识别性，一般三轴参考、两任意非球形原对和CB总目标仍需独立研究。
