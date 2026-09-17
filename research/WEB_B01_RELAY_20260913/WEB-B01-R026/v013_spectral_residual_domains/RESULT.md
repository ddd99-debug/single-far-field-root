# WEB-B01-R026 / v013_spectral_residual_domains
# 精确保谱离零残差的真实复极点，与配对有限解析域中的完整高尾重建

日期：2026-09-15。WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE；INDEPENDENT_AUDIT=NOT_RUN。
LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
原固定 k>0、d、系数一平面波的全类别唯一性或精确反例：UNRESOLVED。
BATCH_INPUT_HEAD=29175edf4944ab697b12460ba641f2314c290188。

## 0. 新增的承重箭头及没有声称的结论

本稿从附件 v012_factorial_tail_closure 的完整尾算子接续。远端另有
v012_stable_tail_reconstruction，已读取其新内容；它与附件为不同路径，均保留。
两稿的高尾、整角喷射及极点内壁族结论不重新计作本稿成果。

本稿处理 v012 明确保留的真实问题：非零几何处的整个非线性残差，究竟是否
落在固定阶乘型尾逆的定义域？取得两项相连的结果：

1. 构造一条真正的非球外壁解析族，内球与原源均固定，轴对称壳层的整个二重簇
   精确保持 S=0。但其完整外迹 F 以及用于尾方程的相位残差均有真正的有限复极点。
   这个现象出现在任意小的多项式几何扰动中；每个参数 Taylor 系数却都是多项式。
   所以即使先精确保谱，也不能把固定阶乘型空间当作整个非线性残差的开放值域。
2. 将原同一真实高尾逆扩到配对的有限 Bernstein 域：外数据参数 H、内速度参数
   qH，q=a/b。对上面实际残差完成全部高行的收敛求解、实外速度还原和全部低行
   失配的准确保留；重建内尾的最大 Bernstein 半径恰为 q 乘该相位残差的半径。

第一项不是物理零族，反而证明其整个 F 非零；第二项不是完整非线性 Newton
或低行求零。本稿修复的是参考尾逆对这类实际非线性右端的定义域，不声称未知
非近球分支、所有移动域迭代或原终端已经闭合。没有计算新物理零点。

准确前件：[S1] 附件 v012 的 (5),(12)--(20)；[S2] 原 R002 的精确辅助场及受限
谱二重；[S3] 附件 v011 的完整实际导数和强参数余项；[S4] v004 的公共域谱簇
构造与 Green/Hadamard 公式。只复用这些明确部分，不把 v004 的 z0!=0 主定理
无证搬到 z=0：第2节在辅助场上直接验证所需谱构造和独立性。

## 1. 同一个实际问题与两个不同的解析尺度

用 y=kX、r=|y|、mu=d·y/|y|。k,d及原源中心不变。所有写出的径向壁在物理空间
除以固定 k。冻结原 a,b，0<a<1<b，b-a=2pi，及

    q_(u,z)=A0 j0(r)+(u+i v)A3 j3(r)P3(mu)+z exp(i r mu),
    v=1/10, A0=-i H0(a), A3=-i H3(a), H_l=j_l+i y_l.

原内球的辅助总场是

    U_u(r,mu)=phi0(r)+c phi3(r)P(mu), c=u+i v, P=P3,
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    phi0(a)=phi3(a)=phi0(b)=phi3(b)=0,
    gamma_-=s0(1+cP), s0=-a^-2,
    gamma=alpha+beta cP, alpha=phi0'(b)<0, beta=phi3'(b)>0.     (1)

只让散射部分 outgoing，不要求总场 outgoing。原 a<1、谱二重和这些精确零迹
直接取 [S2]；不重算旧根。原 q=a/b<1/2、beta>|alpha| 已在 [S1] 核对。

对轴对称函数采用标准完整 Legendre 系数 f_n。
对 H>1 定义系数 Banach 空间

    C_H={f=sum f_n P_n : ||f||_H=sup_n H^n |f_n|<infinity}. (2)

这是本稿新记号，不等同于旧 C038 的任意同名空间。其函数在每个严格较小的
Bernstein 椭圆内全纯，并在实段光滑；本稿不要求它在边界 E_H 上连续。
# 表示系数反射。对实解析 f 定义最大 Bernstein 半径

    R(f)=1/limsup_n |f_n|^(1/n),                          (3)

最终为零的序列取 R=infinity。R(f) 等于实段芽所能全纯延拓的最大开 Bernstein
椭圆参数：一向由 Legendre 全级数在较小椭圆正规收敛得到；另一向在任意严格
内椭圆用 Chebyshev--Cauchy 逼近，再用 Legendre 正交性，得
|f_n|<=C_H(2n+1)H^-n。令 H 增大即得等式。该论证与 [S1,S3] 的系数规范一致。

任一固定有限指数型阶乘权 w_n(T)=T^n/(2n-1)!! 都给 R=infinity。
反之 R 有限的函数不属于任何这样的阶乘空间。有限 Bernstein 域和整个函数
指数型是不同尺度；后者不能从每阶参数系数的整性自动传给非零参数值。

## 2. 一个精确保谱而非全零的真实非球几何族

固定内球 r=a。对实参数 epsilon,t0,t1,t2，取外壁

    R_(epsilon,t)(mu)=b+epsilon mu+t0+t1 P(mu)+t2 P(mu)^2. (4)

参数充分小时它正径向、光滑、严格包含内球，两个外域和壳层均连通。
它是整个角变量上的多项式，但这不预先规定场的解析延拓域。

### 引理2.1：可精确保留整个轴对称二重簇

存在 epsilon=0 附近的唯一实解析 t(epsilon)，满足

    t(0)=0, t'(0)=0,
    S(R_epsilon)=0,
    R_epsilon=R_(epsilon,t(epsilon)),                    (5)

其中 S=I-H，H 为从原特征值1分裂出的完整轴对称二重簇矩阵。
不是仅保留特征值和或行列式。

证明。原受限特征空间由 phi0(r)、phi3(r)P(mu) 张成 [S2]。
取归一化实框架 e0,e3，其外径向导数为 d0、d3 P，d0 d3!=0。
这两个函数来自准确辅助场；z=0 时 Re U_u、Im U_u 仍因 v!=0 而独立。

采用 [S4] 第2节的公共域构造：沿径向将小形变壳层拉回原壳层，乘 Jacobian
平方根作 L2 酉识别。拉回 Dirichlet Laplacian 在固定 H2∩H01 轴对称域到 L2
之间实解析。围住1、避开其他受限谱的固定圆上，用参考预解式与小扰动 Neumann
级数取得 Riesz 投影；投影原实框架并以有限 Gram 逆平方根正交化，得到实解析
对称 H。这里不使用在1处不存在的完整壳层逆。

由同一完整 Hadamard 公式，在参考球只动外壁 h 时

    DS[h]_(i,j)=b^2 integral_(S²) h (partial_r e_i)(partial_r e_j).
                                                                  (6)

三行是非零常数乘 integral h、integral hP、integral hP²。
关于 t0,t1,t2 的三列矩阵因而是 diag(d0²,d0d3,d3²) 乘
[1,P,P²] 的完整积分 Gram 及正几何因子；它可逆，因为这三个多项式线性独立。
这只是实例化既有谱块，不把其正定当作 F=0。

epsilon 方向 h=mu 满足所有三项积分为零：第一、第三项由奇偶性；第二项
由 P1 与 P3 的准确正交性。所以 DS[mu]=0。有限维实解析 IFT 解 S=0 得 (5)，
且 t'(0)=0。保持谱隙后，这仍是整个受限二重空间，无额外轴对称同频模。
证明只需谱本身，不需要主符号、匹配几何逆或非零平面源。证毕。

R_epsilon 的 P1 系数恰为 epsilon（P²为偶函数，P=P3），故每个 epsilon!=0
时 R_epsilon 真正非球、不是重标号。三个补偿函数为固定多项式，故每个
R_epsilon 的角度数至多6；其系数随 epsilon 解析，趋于常数 b。
这是实际非刚性谱族的存在性构造；本稿不数值计算 t(epsilon) 或新谱值。

## 3. 整个辐射与相位残差确实具有有限复极点

始终使用固定内球对原源 q_(u,0) 的同一个真实总场 (1)。外壁不充当该正问题
的新散射边界，只有当它的整个迹零时才成为第二张声软墙。实际外失配是

    F_epsilon,u(mu)=phi0(R_epsilon(mu))
                          +c phi3(R_epsilon(mu))P(mu).   (7)

这保留全部两种原辅助源及真实出射散射；z=0 是一个合法原参数，而非改变
终端为辅助入射。本节只检验后续算法必需处理的离零记录。

固定参考 gamma=alpha+beta cP，定义整个实相位残差

    g_epsilon=Im(gamma# F_epsilon,u)
       =v P [alpha phi3(R_epsilon)-beta phi0(R_epsilon)]. (8)

右边是准确 meromorphic 延拓；g_epsilon 与 u 无关。Im 在实段取，再按系数
反射延拓，不在复角点直接取普通虚部。

### 定理3.1：精确保谱并不使阶乘型残差空间非线性封闭

对每个充分小的 epsilon!=0，F_epsilon,u 与 g_epsilon 都有有限复极点。
二者的极点集合恰为 R_epsilon 的复零点。若 rho 是 R_epsilon 的 m 重零点，
则该处两者均有准确的 4m 阶极点，主系数非零。

证明。整数球函数 phi_l 在整个复 r 平面 meromorphic，唯一可能有限奇点为0。
完整小 r 式 [E1] 给

    phi3(r)=15 j3(a) r^-4+O(r^-2),
    phi0(r)=j0(a) r^-1+O(1).                             (9)

j3(a)!=0 不需新数值：0<a<1 时，完整交错幂级数首项为 a³/105，后项绝对值
递减且第一相对项为 a²/18，因此 j3(a)>=a³(1-a²/18)/105>0 [E2]。

R_epsilon 是非恒定多项式，所以至少有一个有限复零点。它在整个 [-1,1]
严格为正，故任何零点 rho 都不属于该区间。P3 的所有三个零均在区间内，
从而 P(rho)!=0。写 R_epsilon(mu)=d(mu-rho)^m(1+O(mu-rho))，d!=0。
(7),(8) 的最高极点系数分别为

    15 c j3(a) P(rho) d^-4,
    15 v alpha j3(a) P(rho) d^-4.                        (10)

它们均非零；phi0 的低阶极点不能抵消。其他有限角点 R!=0 时两函数全纯。
这证明所有有限极点及其重数，无数值根定位或采样。证毕。

因此整个 F_epsilon,u 不为零。另一方面 (5) 严格成立。对任何当前壳层的
真实特征函数 e_a 用第二 Green 公式，内壁总场迹恒零、两壁 e_a 迹恒零，得

    B_R F_epsilon,u=0,  r=Q_R F_epsilon,u=F_epsilon,u.    (11)

这正是谱保持片上的全部辐射余项，不是遗漏的谱失配。无需用非零残差场冒充
二维特征函数组合；U_u 此时一般不属于 H01 壳层特征空间。

在每个固定复角紧集上，R_epsilon->b，故其全部零点逃向无穷。
令 chi(rho) 为 rho=(w+w^-1)/2 对应的 |w|>1 根的模，则

    R_epsilon^*=min_(R_epsilon(rho)=0) chi(rho),
    R(F_epsilon,u)=R(g_epsilon)=R_epsilon^*<infinity,
    R_epsilon^* ->infinity as epsilon->0.                 (12)

这个半径是函数芽的精确半径，不是预选充分证书。

### 3.2 极点不是来自一个被遗忘的一阶外壁项

径向 ODE 给 phi_l''(b)=-2 phi_l'(b)/b，及

    phi_l'''(b)=[(6+l(l+1))/b²-1]phi_l'(b).

故对 h=R_epsilon-b，准确 Taylor 展开为

    alpha phi3(b+h)-beta phi0(b+h)
          =(2 alpha beta/b²)h³+O(h^4),
    g_epsilon=(2 v alpha beta/b²)epsilon³ mu³P(mu)
                                                   +O(epsilon^4). (13)

余项在每个事先固定的复角紧集上成立；不能据此对全复平面统一。
这只是为检查域问题新用的三阶恒等式，不计算旧二阶响应或分支。
(8) 已把全部实外壁一阶项精确消掉，极点依然真实存在。

R_epsilon 关于 epsilon 的每个 Taylor 系数是多项式，(7),(8) 的每个参数
系数也为多项式。然而每个非零 epsilon 的 g_epsilon 非 entire。这给同一
真实谱保持族中的严格反检验：全阶整角喷射不意味着非零参数残差 entire。

任取一个固定有限阶乘型几何范数。因为 R_epsilon-b 的次数至多6，其范数
随 epsilon 趋零；但 g_epsilon 不在任意有限指数型目标中。所以没有一个
包含这些谱保持扰动的开放邻域，能使这个完整非线性相位残差映入固定
有限指数型阶乘空间。这不否定 v012 对明确整角右端的线性定理；它否定
的是把该定理不改空间地用于上述离零非线性记录。

## 4. 定义域修复：同一个全尾算子在配对有限解析宽度中求逆

仍为参考辅助双球的真实线性化，而不是当前非球几何导数。保留 [S1] 的

    K_u kappa=Im[gamma# E(gamma_- kappa)],
    (K_u kappa)_(n+3)/d_n=kappa_n+sum_j Q_nj(u)kappa_j,
    d_n=s0 v M_(n+3,n)(alpha q³-beta)q^(n+1).              (14)

每行只含 j∈[n-3,n+9]，全部 Hankel 实虚部保留。其已证结构为：三个前向
主移位 +2,+4,+6 的绝对行和最终小于1/2；对角误差 O(1/n)；所有负移位
都带比任意固定指数与幂更快衰减的 chi_n。这里直接复用，不重做高行证明。

### 引理4.1：几何权中的真实尾逆

固定 rho>=1。在系数尾范数 sup_(n>=N) rho^n|x_n| 下，充分大的 N 可使

    sup_(n>=N) sum_(j>=N)|Q_nj| rho^(n-j)<=3/4.           (15)

证明。前向移位被 rho^-2,rho^-4,rho^-6 缩小；对角仍 O(1/n)。负移位最远
-3，仅被 rho³ 放大，固定 rho 时仍被 chi_(n+O(1))压到零。有限带宽给 (15)，
u 在固定紧 I 内一致。rho 处于任意固定紧区间时亦可统一 N；不声称对
rho->infinity 使用同一截点。

故完整逆 (I+Q_N)^-1=sum_(j>=0)(-Q_N)^j 收敛，范数<=4。
截到幂 m 后的算子余项<=4(3/4)^(m+1)。不是截断球谐阶后的近似逆。

### 定理4.2：实际有限复域右端的全部高行与全部低行

固定 H>1/q，令 rho=qH>1。对任意 f∈C_H 及任意实内前缀
p=(kappa_0,...,kappa_(N-1))，存在唯一有界系数尾解所有高行

    (K_u kappa)_l=(Im(gamma# f))_l,  l>=N+3.              (16)

它实际属于 C_rho。定义全部低行多项式

    ell=K_u kappa-Im(gamma# f), deg ell<=N+2,
    Z_u ell=c ell/(alpha v).                             (17)

则存在实 h∈C_H，满足整个实两墙增广关系

    E(gamma_- kappa)-gamma h=f+Z_u ell.                  (18)

有完整范数估计

    ||kappa||_rho+||h||_H+|ell|_(finite)
                      <=C_(H,I)(|p|+||f||_H).           (19)

任何固定更短前缀与更大的后续截点均按同一有界尾唯一性相容。
(18) 的原线性相容条件恰是 ell=0；ell 只是残差坐标，不是许可的新入射。
其条数可能冗余，未计算低行秩或转移任何旧指标。

证明。乘 gamma# 的有限带矩阵在 C_H 有界。令 g=Im(gamma# f)。归一右端
在 C_rho 有界，因为

    rho^n |g_(n+3)|/|d_n| <= C_H ||g||_H,
    rho=qH.

这里使用 d_n 是非零常数乘 M_(n+3,n) q^(n+1)，而 M_(n+3,n)有正下界。
有限低前缀只强迫前三行。引理4.1给高尾；其在无权 l∞ 中的唯一性正是
[S1] 已证的唯一性。多项式乘法在 C_rho 有界，真实 E 将 C_rho 有界送到
C_(rho/q)=C_H，因为完整 |e_n|<=exp(b)q^(n+1)。这不是两种方向分别粗估。
全部低系数因而给 (17) 及其范数界。

准确的相位提升恒等式为

    Im[gamma# Z_u ell]=ell.                              (20)

因为 gamma# c-gamma conjugate(c)=2i alpha v。
令 N=E(gamma_- kappa)-f-Z_u ell，则 gamma# N=gamma N#。不在复杂角零点
除法，而以常数 Bezout 式定义

    h=[conjugate(c)N-cN#]/(-2i alpha v).                 (21)

它满足 h#=h、gamma h=N，并属于同一个 C_H，得到 (18)--(19)。所有外角点
和全部低行均保留；没有把仅高行通过当原源或原增广失配已清零。证毕。

若换一个辅助内球 c0<a，整个 e_n 仍为
H_n(c0)/H_n(a)乘H_n(b)/H_n(c0)，所以(14)--(21)完全不变。
用对数宽度写 (rho,H) 的配对是 log H-log rho=log(b/a)。
DtN 若另行使用仍为一阶；本稿不把该多项式阶数因解析半径讨论而删除。

## 5. 重建尾的最大复域恰好移动：有限前缀不能修掉该障碍

### 定理5.1：精确半径传输

令 g 是实系数的实解析相位右端，1/q<R(g)<infinity。固定一个无权尾逆的
截点和任意有限前缀，用其求解全部高行 K_u kappa=g；低行可不满足。
则该唯一尾的整段内系数满足

    R(kappa)=q R(g).                                     (22)

证明。任取 1<rho<qR(g)，可以选 rho/q<H<R(g)。g∈C_H，因此在更高截点
固定已重建的真实前缀，用引理4.1得到 C_rho 尾。它同时有界，故与原无权
解由唯一性相同。令 rho 上升到 qR(g)，得 R(kappa)>=qR(g)。

若严格大于，取 qR(g)<r<R(kappa)。完整传播和有限乘子、系数反射给
R(K_u kappa)>=r/q>R(g)。但 K_u kappa-g 只是一份有限低行多项式，不能
移除 g 的最近复奇点或改变其有限 Bernstein 半径，矛盾。故 (22)。
证明不要求最近极点唯一、实位置或简单，也不把可能的系数相消忽略掉。证毕。

将其用于第3节的真实残差 f=F_epsilon,u（或其相反数）。epsilon 足够小时
R_epsilon^*>1/q，可在任意一个固定 1/q<H<R_epsilon^* 上执行定理4.2。
全部高行现已真的有定义并可重建，而不是把实际右端假定为 entire。
无论有限内前缀如何选择，都有

    R(kappa_tail reconstructed)=q R_epsilon^*<infinity.  (23)

因此这一修正方向不可能属于任何有限指数型阶乘空间。
修改有限前缀不能消除此事实；全部低行仍要求实际求 ell=0。

这给出的修复是有限解析域中的参考线性增广解，并不是在新几何处求了
D_R F 的完整逆。若将它用于迭代，还必须控制真实移动导数与参考导数之差，
为所有低行取得相容解，并累计匹配域变化。第4节没有替代这些非线性义务。

## 6. 与原研究目标的准确关系

本版没有再以三项谱 Gram、S=0 或复传播可逆宣称物理零。
第2--3节恰给一条 S=0、原源固定、内壁全零而 F=r!=0 的真实几何族，且证明
其完整残差不是整角函数；这不是任意算子反模型。新障碍位于后续算法的
实际非线性右端定义域，不是某个数值截断的残差大小。

第4--5节修复了对这类实际右端的完整高行求解及有限低行还原，给准确
复域损失。它不能被记为一次原物理零继续，也不能把 ell 视为永久控制。
原先任何 F=Z c_fin 都仍须全部 c_fin=0。旧非近球图、v011源紧化及所有
已更新结果均保持原范围；没有覆盖或晋升旧稿。

非零残差移动项仍是 D(C_R F)=C_R DF+(DC_R)F；谱族上
(DB_R)F+B_R DF=0，Dr=Q_R DF+(DQ_R)F。全文 (7),(8)用完整真实评价，
(17)--(21)在固定参考标签中的准确算子恒等式，并没有在当前非球几何处
无证沿用冻结导数。也不转移旧 Q、好圈或 +2 取向。

首个仍未证义务：在保留有限解析域的实际非零形变处，控制匹配导数及其
变化，并同时解全部低行与非线性高行，而不把参考高尾逆直接当全迭代。
本版没有求解实际低行矩阵、未知余核、新源区间、一般无条件继续或纯平面波终端。

## 7. 检查范围与状态

新标准库代码只核验本版的精确代数：谱切向 mu 的三项完整积分、径向 ODE
导致的三阶相位项、r=0 的非零最高极点、常数相位提升/Bezout 实还原，以及
几何权的移位和配对恒等式。S=0 族由上面的解析 IFT 构造，代码未数值求它；
没有计算实际epsilon、补偿系数、复根、截点N、谱值或新PDE场。
有限重放不替代本稿一般证明的独立审查。数学状态保持作者候选。

    EXACT_SPECTRUM_PRESERVING_NONLINEAR_RESIDUAL_WITH_FINITE_COMPLEX_POLES = PROVED
    FIXED_FINITE_EXPONENTIAL_TYPE_RESIDUAL_NEIGHBORHOOD = IMPOSSIBLE_FOR_STATED_SPECTRAL_FAMILY
    PAIRED_FINITE_BERNSTEIN_HIGH_TAIL_AND_FULL_LOW_REMAINDER = CONSTRUCTED
    EXACT_RECONSTRUCTED_INNER_RADIUS = q_TIMES_PHASE_RESIDUAL_RADIUS
    LOW_COMPATIBILITY_SOLVED_OR_NEW_PHYSICAL_ZERO = false
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
