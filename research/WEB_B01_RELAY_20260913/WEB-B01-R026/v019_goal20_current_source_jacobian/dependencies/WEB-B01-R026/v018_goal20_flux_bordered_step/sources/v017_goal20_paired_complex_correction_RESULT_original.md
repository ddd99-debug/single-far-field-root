# WEB-B01-R026 / v017_goal20_paired_complex_correction
# GOAL20 第4轮：当前真场的匹配复域、完整外迹的严格非零见证及全高行预校正

日期：2026-09-15。CAMPAIGN_ID=WEB-B01-GOAL20-20260915。
CAMPAIGN_ROUND=4/20。MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT。
INDEPENDENT_AUDIT=NOT_RUN；LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
INPUT_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47。
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED。

## 0. 接续对象与本轮真实结论

保持第2轮 M256 候选的64个内壁系数、原 u,z、全部有限候选场系数不变；不重新拟合或求根。
第3轮已经构造 U=Utilde-W，使整个内壁 Dirichlet 条件精确成立。它只给出了实管 C0/C1 校正界，
没有将该界用于带高频放大的匹配解析范数。本轮完成这个实际断点，而非又证明一般条件局部图。

新增：

1. 在复旋转半径1.02上，实际当前内壁的完整层势算子仍有收敛 Neumann 逆，
   压缩因子<0.953。密度的旋转解析性从整个算子方程推出，不预先假定。
2. 先在包住内壁的实球 r*=a+0.002 上取得真实校正场的全角解析界，再完整向外传播。
   在 |r-b|<=0.01、Bernstein 参数 H=9.95 的 Chebyshev 加权 l1 代数中，
   ||W||_H<2.488e-16。H*a/b>1.00355，确实留下正匹配内宽度。
3. 为 U 重新取整个实投影根外壁，并在同一复域认证全部外迹 F。
   H^67 [Re F]^(Cheb)_67 ∈(-5.748e-8,-5.712e-8)，严格不含0。
   因而当前冻结内壁与原源，不支持实管内的任何完整外零壁。这里否定的是真正内 Dirichlet
   场的双零验收，而不只是旧有限候选场的内迹。它不否定第1轮的定性分支。
4. 给这个完整真残差构造一个收敛定义的全高行线性预校正。冻结线性化在 u_c=1.545345；
   配对的内系数权为rho=1.002，完整高行逆界<4.903，内预校正范数<5.591e-9。
   三个低控制全部保留；没有宣称当前非球 DF 已可逆或更新后 F=0。

本轮没有新的双零点、全部 c_fin=0、新源区间或原系数一平面波终端。
“实管上极小”与“匹配范数上极小”在这个已保存对象上被严格区分。
所有新数值结论来自512位整数端点向外区间；完整 raw 可重放。作者重放不是独立审查。

## 1. 对象、函数空间和原源

使用 y=kX、r=|y|、mu=d·y/|y|。准确沿用已冻结的 a,b、b-a=2pi、alpha=-1/(ab)、beta，
以及

    q_(u,z)=-i H0(a) j0(r)+(u+i/10)[-i H3(a) j3(r)P3(mu)]+z exp(i r mu).

N=64、M=256、Mv=280。候选内壁和有限场为 [S1] §1 的同一函数：

    R(mu)=a+kappa(mu), kappa=sum_(n<64) kappa_n P_n(mu),
    Utilde=phi0+(u+i/10)phi3 P3+z exp(i r mu)
                  +sum_(n<280) w_n H_n(r)/H_n(a) P_n(mu).

每个字符串输入是准确有理数；a,b等数学常数采用第1轮原区间，不重新求根。
只有散射部分 outgoing，完整平面指数未截断为许可源。原点在内障碍物中。
[S1] 已取得 r_minus=Utilde|Gamma 的整个函数包围、B=I/2+K 的实际 C0 逆和

    W=V_Gamma B_Gamma^-1 r_minus, U=Utilde-W, U|Gamma=0。       (1)

本稿所有真外迹均属于这个 U，而不是 Utilde。

对 H>1，定义 Banach 代数

    A_H={f=sum_(n>=0) f_n T_n : ||f||_H=sum H^n |f_n|<infinity}。

它控制填充 Bernstein 椭圆 E_H 上的最大模。T_j T_l=(T_(j+l)+T_|j-l|)/2使
||fg||_H<=||f||_H||g||_H。复函数的程序上界用实、虚两项范数之和，因而保守。
系数反射 f#(mu)=overline(f(overline(mu))) 是等距映射；复化还同时反射 r。
它不把共轭场认定为物理 outgoing 解。

程序存储的是 H^n f_n 的整数中点和一个整个加权 l1 误差，不在运算结束后用 H^n
放大旧的无权截断误差。Legendre 级数则使用标准 P_n 归一，和 T_n 系数不混同。

## 2. 当前内壁的复旋转，而非假定密度解析

作一次被动旋转令d=e3。Q_t为绕e2轴、复角t的正交矩阵，满足Q_t^T Q_t=I。
令

    R_t(omega)=a+kappa(d·Q_t omega),
    r_t(omega)=r_minus(d·Q_t omega), omega∈S²(real)。          (2)

当t实，R_t的真实曲面是Q_t^-1 Gamma，数据是相同场缺陷的拉回。
t非实时只是一个在固定实参数球面上的解析积分算子族，不称为物理障碍物。

取 Rrot=1.02，|Im t|<=log Rrot，置

    d_j=sum_(n<64) n^j |kappa_n| Rrot^n, j=0,1,2。             (3)

有 |R_t-a|<=d0、||grad_S R_t||<=d1，且任意单位速实大圆上的二阶导数<=d2。
证明：实t时，P_n(d·Q_t omega)的大圆导数分别<=n,n²，见[S1]的完整积分表示。
固定omega后，这些标量或向量都是t的次数<=n的三角多项式。乘以w^n、w=exp(it)，
用单位盘最大模原理，再在盘外用倒数变量，得到向量范数或方向导数的 Rrot^n 因子。
向量范数用连续复线性泛函取上确界，因此不会漏掉复梯度的两个分量。

### 2.1 复平方距离和正常量的统一分支

对 x=R_t(omega)omega、y=R_t(eta)eta、h=|omega-eta|，准确有

    l²=(R_x-R_y)²+R_x R_y h²。

设pi_up=355/113，定义

    zeta_L=2d0/a+(d0/a)²+(pi_up*d1/(2a))²,
    zeta_D=2d0/a+(d0/a)²+(d1/a)²,
    Dmin=a sqrt(1-zeta_D), Dmax=a sqrt(1+zeta_D),
    A=(a+d0)Dmax,
    e_L=zeta_L/(1+sqrt(1-zeta_L)),
    Delta_D=a zeta_D/(1+sqrt(1-zeta_D))。                       (4)

则 |l²/(a²h²)-1|<=zeta_L、|D_y²/a²-1|<=zeta_D，
D_y²=R_y²+grad R_y·grad R_y。区间严格给两项zeta<0.01。
因此l和D_y可取与参考正实平方根连续的单值分支；
|l|>=a sqrt(1-zeta_L)h、|l-ah|<=a h e_L、|D_y-a|<=Delta_D。
面积拉回因子是R_y D_y，模<=A。nu_y=(R_y eta-grad R_y)/D_y。

仍定义 t_sec=((y-x)·nu_y)/l²、lambda=1/(2a)。第3轮的纯代数弦比身份在复变量下仍准确：

    (y-x)·nu_y-l²/(2D_y)
      =[(R_x-R_y)(omega·grad R_y)
        -(R_x+R_y)(R_x-R_y-omega·grad R_y)]/(2D_y)。

实参数大圆的Taylor积分给
|R_x-R_y|<=pi_up d1 h/2，|omega·grad R_y|<=d1 h，
|R_x-R_y-omega·grad R_y|<=pi_up²(d2+d1)h²/8。
因此全部复核都有

    |t_sec-lambda|<=e_sec,
    e_sec=[pi_up d1²/4+(a+d0)pi_up²(d2+d1)/8]
                  /[Dmin*a²*(1-zeta_L)] +Delta_D/(2a Dmin)。  (5)

这是包括近对角的界；两个h²先准确相消，不把弱奇项删掉。

### 2.2 全积分算子的压缩与解析性

保持第3轮同一平衡层势，拉回到实S²：

    B_t=I/2+K_t,
    K_t kernel=e^(i l)/(4pi)[i t_sec+(lambda-t_sec)/l] R_y D_y。

因为 integral_S² |omega-eta|^-1 d eta=4pi，(4)--(5)给

    ||2K_t||<=eta_rot
      =2 exp(2a e_L) A[lambda+e_sec+e_sec/(a sqrt(1-zeta_L))]。
                                                                    (6)

全输入区间实际得到

    eta_rot<0.952536<0.953,
    ||B_t^-1||<=2/(1-eta_rot)<42.138。                       (7)

核对t全纯，近对角被统一可积的C/h核控制，所以K_t在C0算子范数全纯。
也可在稍大的t小圆上用同一支配函数并以Cauchy公式给参数导数，直接证明范数全纯。
Neumann级数 B_t^-1=2 sum(-2K_t)^j 一致收敛。

因r_t亦解析，phi_t=B_t^-1 r_t在t中为C0值全纯。
实t时真实层势唯一性给 phi_t(omega)=phi_0(Q_t omega)，故这不是另外任意选的密度。
没有引用“密度解析”作为前提；它从这个实际、统一可逆的完整族得出。

## 3. 旋转数据的完整解析界

第3轮 raw 保存了 r_minus 的有限 Chebyshev 中点多项式和全局l1误差。
本稿没有把那个无权误差直接当加权误差。

在旧径向Taylor至14阶、平面级数至160阶的评价中，去掉平面整尾后，准确有限多项式的
次数不超过

    D=14*63+max(279,160+14)=1161。

旧程序所有误差递推都是非负绝对误差传播，因此其记录的E亦覆盖这个有限多项式的舍入/
标量区间误差（原E还多包含平面尾，取它只是更保守）。这一有限部分可安全用Rrot^D E。
真正的无穷部分重新按新复域包围：

    plane_tail <= |z|_1 exp(a m) (a m)^161/161! exp(m d0),
    m=(Rrot+Rrot^-1)/2。

完整候选场在|r-a|=0.01、mu∈E_Rrot的上界M_rot，由完整有限Hankel式、P_n的Rrot^n界、
原两个辅助场及完整exp(ir mu)取得。径向剩余为

    radial_tail <= M_rot (d0/0.01)^15/(1-d0/0.01)。

所有系数/标量/径向尾进入程序的 de 字段，最终

    ||r_t||_C0(S²) <7.458e-27                                   (8)

对整个闭旋转带成立。没有重新求场系数、旧根或旧两壁预测器。

## 4. 外采样球与径向增益：实际越过 b/a 的全角域

取 r*=a+0.002。它包住当前内壁，是外部观察球，不是新的声软壁，也不是第7节的内部辅助球。
对真实 t，V_t phi_t(r*d)=W(r* Q_t d)，等于轴对称函数 W(r*,cos t)。
现在给这个函数在整个复t带的界。

固定实x=r*d、实eta，令 L0=|r*d-a eta|、g0=r*-a，

    zeta_E=2d0/g0+(d0/g0)²<0.1,
    s_E=sqrt(1-zeta_E),
    delta_E=(2d0+d0²/g0)/(1+s_E),
    Vnu=(a+d0+d1)/Dmin,
    Cvec=(1+d0/g0)/s_E。

则复杂距离|l|>=s_E L0，|l-L0|<=delta_E，
||x-R_t eta||/|l|<=Cvec，||nu||<=Vnu。
使用两个完整面积积分而不是最坏点值：

    (1/4pi)int_S² L0^-1=1/r*,
    (1/4pi)int_S² L0^-2=[1/(2ar*)]log((r*+a)/(r*-a))。

log项由exp(7)>(r*+a)/(r*-a)严格包围。于是

    E*=A exp(delta_E)[(Vnu Cvec+lambda)/(s_E r*)
                   +Vnu Cvec*7/((1-zeta_E)2ar*)],
    |W(r*,cos t)|<=M*=E* [2/(1-eta_rot)] ||r_t||。           (9)

本次M*<1.557e-24。实t的协变身份和解析恒等定理确定这是同一实际W的延拓。
关于t的偶性、2pi周期性及在0、pi附近的偶性，给关于mu=cos t的单值椭圆全纯函数，
两轴可去；没有丢掉端点。

### 4.1 从观察球到外壁的全部球波

由完整真实出射球面分离及唯一性，若 f(mu)=W(r*,mu)=sum f_n P_n(mu)，则

    W(r,mu)=sum f_n H_n(r)/H_n(r*) P_n(mu)。                (10)

对f(cos t)的Laurent-Cauchy估计给Chebyshev系数<=2M*Rrot^-n。
用小于n次的多项式逼近f，并用Legendre正交性，得到所有n>=0的保守界

    |f_n|<=C*(2n+1)Rrot^-n,
    C*=2M*/(1-Rrot^-1)。                                   (11)

这里C*只是本节系数上界，不是前版的临界尾常数。
完整Hankel有限式和实r*分母的正项下界给，在|r-b|<=d=0.01中

    |H_n(r)/H_n(r*)|
      <=exp(b+2d)[r*/(b-d)]^(n+1)。                         (12)

分子允许复r，分母实且非零；所有n包括低阶保留。由于||P_n||_H<=H^n，
令H=9.95、t_*=H r*/[(b-d)Rrot]，区间严格给t_*<1。因此

    ||W(r,·)||_H
      <=C*exp(b+2d)r*/(b-d) (1+t_*)/(1-t_*)²
      <2.488e-16。                                         (13)

径向级数在该Banach代数中局部正规收敛；更小径向圆的各阶导数由Cauchy界取得。
当前可用的外角半径至少是 Rrot(b-d)/r*>10.0700，而H=9.95。
重要的净预算为

    H*a/b >1.0035513>1。

所得域严格超过只凭实C0密度的b/a阈值：旋转角宽度支付了r*大于a的代价，再保留正内宽度。
没有把第3轮的实管小量直接改名为匹配小量，亦没有把外采样球误作内缩积分面。

## 5. 在匹配代数内重新计算整个外迹

令v=1/10、c=u+i v，保持常数实投影

    P_u V=(Re_coeff V-(u/v)Im_coeff V)/alpha。

准确有 P_u Uaux=phi0/alpha。在A_H中，对候选场求

    P_u Utilde(b+h0,mu)=0。

weighted_trace.py将每个系数先按H^n缩放，再进行整个Chebyshev代数的区间运算。
T_jT_l乘法的低差频项带H^(-2min(j,l))；该因子及全部舍入都有向外误差。
Legendre模态使用 P_n/H^n 作基、H^n乘到径向系数上，避免先下溢后再乘H^n。

原平面项按完整Legendre展开评价：计算前320项，其后用球j_n完整幂级数上界及几何项比界包围。
320是验算截点而非物理场截点。有限出射候选仍严格是280项。
在b处径向Taylor到4阶，整个半径0.01上的Banach代数Cauchy尾明确保留。
复平面项的代数上界使用其Laurent分解

    exp(ir(w+w^-1)/2)=exp(irw/2)exp(ir/(2w)),
    ||exp(ir mu)||_H<=2exp(|r|(H+H^-1)/2)，

而不是错误地把实角最大模1用在复域中。

球 ||h||_H<=1e-8 被 h->h-P_u Utilde(b+h)严格映入自身，Lipschitz常数<0.01。
五次加权多项式迭代与完整Cauchy尾给近似 hhat、||h0-hhat||_H<5.870e-22。
程序保存每个加权整数系数和整个误差；复外迹的候选加权上界为

    ||Utilde(b+h0)||_H<4.167e-7。

这不与第3轮实C0界6.044e-39冲突，两个范数差别极大。

### 5.1 真正内Dirichlet场的整角根

以(13)的径向圆盘代数上界记为 M_W。令 h_*=1e-8、d=0.01。
在真实移动壁代入 r=b+h(mu) 时，必须按完整Cauchy级数支付

    ||W(b+h,·)||_H <= M_W/(1-h_*/d),
    ||partial_r W(b+h,·)||_H <= (M_W/d)/(1-h_*/d)^2。

这里没有把逐个常数r上的圆盘上界直接当成函数h复合后的同一个上界。
同一个代数球内，h->h-P_u U(b+h)仍压缩且映入自身。
其唯一实系数根记h1；它相对于候选根的整个加权位移小于2.017e-14。
因此 R_+=b+h1 是一张完整实解析径向壁；与第3轮最后选择的“径向相位对齐根”可以不同。
本稿明确使用新的常数投影真根，不混用两个外壁的证据。
在实球面它和整条实管中的P_u U根相同，因为第3轮的全实管导数界减去完整W_r误差仍严格正。

定义整个实际外迹

    F(mu)=U(b+h1(mu),mu)。

F=c m，其中m=Im(F)/v为实系数全函数。这只是一个准确剩余函数，没有将它置零。
联合候选多项式误差、W、h1-h0和全部径向导数给

    ||F||_H<4.169e-7。                                      (14)

同时保存的候选外迹加权多项式 Fhat 满足

    ||F-Fhat||_H <1.759e-10，                              (15)

其中Fhat中点自己的算术球另明确计入。这些界覆盖整个内问题的无穷校正，不只是配点行。

## 6. 当前冻结几何/源的真正物理非零见证

从(15)对单个系数取界，加上该系数的整数中点误差，证书严格得到

    H^67 [Re F]_(67,Chebyshev)
         ∈(-5.748e-8,-5.712e-8)。                         (16)

因此F不恒零。原第3轮只有上界，本轮才完成对真正内Dirichlet场的这个非零判定。
系数基底是Chebyshev，不是第2轮配点预测器的Legendre第67行。
它们不能逐项比较或把一个系数编号等同于旧遗漏行；相同编号不改变基底差异。

这还排除了同一冻结内壁、同一原u,z在 r∈[b-1e-6,b+1e-6] 内拥有另一张完整外零壁：
任何完整零都先满足P_u U=0，而该实管中每个角只有上述唯一实根，所以必须是h1。
(16)已使这个根的全复迹不为零。此结论只针对这个精确冻结的候选内壁和源，
不排除改变内壁全尾或源之后的相邻真实零，也不反驳第1轮局部存在性。

为了说明为何不能误用实小量，(16)虽在加权域约为10^-8，在实域对应的系数因子要再除H^67。
不需要把它解释为一个很大的物理点值。它严格不为零，才是本轮验收结论。

## 7. 当前几何确有可用的相位Jordan域

这一节只实例化已经保存的R025域前件，不重复其全载荷定理，也不预设当前形状符号非零。
取共同相位水平 K=1.001/a。内部辅助球取 c_aux=0.9995 a；它与第4节外采样球r*不同。

    c_aux<min R_-,
    exp(tau)=c_aux K=1.0004995>1。                          (17)

真实两端相位曲线由

    w_-/R_-(x(w_-))=K exp(i alpha),
    w_+/R_+(x(w_+))=K exp(i alpha), x(w)=(w+w^-1)/2

定义。内参考圆半径1.001，取w盘半径1e-4。全部盘位于1<|w|<1.02；
固定点式w=1.001 exp(i alpha)(1+kappa(x(w))/a)自映，导数界<0.057306。
外参考圆半径1.001 b/a，取盘半径1e-7，仍在|w|<H。由h1的整个A_H范数及

    |h1'|_(E_R)<=||h1||_H/H * (1+R/H)/(1-R/H)^3

得外固定点导数界<0.002800，且自映。以上全部均是区间严格门。

每个alpha的根唯一且对alpha解析。若两个w相同，准确相位身份强迫alpha相同mod2pi，
所以全圈单射；|w|>1使Joukowski映射单射，且相位微分给正规导数。
小盘同伦保持正向绕实段一次，故两条mu圈都是正规正向Jordan圈，内部包含[-1,1]。
反射对称来自原实系数及根唯一性。两半径在闭域及稍外邻域全纯、无零。
程序还以

    |R_j²+(1-mu²)(R_j')²|
          >=(base_radius-||deviation||)²
                         -(1+max|mu|²)||R_j'||²>0

认证两个正常平方单位无零。
因此现有R025的几何输入条件、正辅助输入宽度在这对实际几何上均已满足。
它为全部载荷响应提供合法的域接口；不代表当前实两墙导数已认证可逆，尤其不能越过(16)称F=0。

## 8. 把这个完整真残差送入全高行逆

现在真正的右端F已在A_H中，不是先前只有实管界的未知函数。
选择第1轮已经认证的冻结线性化点 u_c=1.545345，保留当前源u_1=1.5453956125...不变。
冻结算子只用作求解器的线性预校正，不把实际原源改成u_c。

令G(u_c)是[S2]的完整归一高行矩阵，第n行对应相位行n+3，
预条件子mathcal R的前128行是原保存有理矩阵，其后为原准确对角。
原完整证书给E_head、E_tail、||mathcal R||。在rho=1.002的加权系数sup范数中，
准确得到

    ||I-mathcal R G||_rho
       <=max(rho^127 E_head,rho^3 E_tail)<1,
    ||mathcal R||_rho<=rho^127||mathcal R||,
    ||G^-1||_rho<4.903。                                    (18)

前128行的全部跨截点耦合在旧E_head内，权比至多rho^127；尾的后移最远3，故权比至多rho^3。
没有只验证有限方阵而漏掉整体余项。原预条件子完整文件随本稿携带；旧求根/求逆程序没有重跑。

由于当前根有F=(u_1+i v)m，精确相位右端为

    g=Im_coeff(gamma_(u_c)# F)
       =[alpha v+beta v(u_c-u_1)P3]m。                      (19)

u_c-u_1项不能删。程序先计算整个m的加权多项式及误差；前160个Chebyshev系数准确转换为
Legendre系数，其后和全部场/根/舍入误差合并。
若e∈A_H，则

    |e_l|_(Legendre)<=(2l+1)H^-l||e||_H。

这是以次数<l的完整Chebyshev多项式作逼近，再用Legendre正交性；没有采样。
因此对 y_n=q^(-n-1)g_(n+3)、q=a/b，

    ||y_error||_rho
      <= [2/(1-t)+7]/(qH³) ||g_error||_H,
    t=rho/(qH)<1。                                          (20)

界使用n t^n<=1/(1-t)，留足整个高频尾。实际结果为

    已转换前缀的||yhat||_rho <5.563e-11,
    全部未求值误差 ||y-yhat||_rho <1.085e-9,
    ||delta kappa||_rho <5.591e-9。                           (21)

全高行预校正定义为

    delta kappa=sum_(j>=0)(I-mathcal R G)^j mathcal R y。    (22)

该级数在rho加权空间绝对收敛，完整处理真实F的全部高相位行。每个严格内椭圆都有光滑解析壁速度。
这是一个收敛定义的全函数线性预校正；本轮没有数值执行这个无限矩阵级数，也没有声称生成了
新的零几何。其确切右端F由第3轮全层势级数和本轮外根定义，所以(22)不是仅依赖一个摘要数。

### 8.1 全部低行和非线性误差仍在哪里

令 Z_j=q^(j-2)(u_c+i v)P_j/(alpha v), j=0,1,2。
准确有 Im(gamma_(u_c)#Z_j)=q^(j-2)P_j。
选择完整低残差eta，使

    K_(u_c) delta kappa=Im(gamma_(u_c)#(F-Zeta))。

由常数Bezout公式恢复真实外壁速度delta h，得到整个线性恒等式

    L_(u_c)(delta kappa,delta h)=-F+Zeta。                  (23)

三个eta是全部实际低行，不设为零。因为K的第零行恒零，eta0尤其不能在这里任意删除。
常数Bezout恢复式不除角函数gamma，不产生额外复极点。

把(23)用于当前几何仍有两项尚未认证：

    [DF_current-L_(u_c)](delta kappa,delta h),
    F(current+delta)-F(current)-DF_current delta。

以及幅度/源的全部有限相容条件。现有rho范数小，不足以证明这些误差在同一移动尺度中被吸收。
本轮未验证这两项、未把eta全部消除、未应用(22)后宣称F=0。
下一轮应在本稿已认证的实际相位域和完整残差上处理这些具体误差与低行，
而不是继续用只对实角的小量或有限配点Jacobian验收。

## 9. 执行、证据及终端边界

新证书代码仅依赖标准库；旧区间辅助代码被原字节复制，只导入算术/球函数函数，不调用旧main/run。
weighted_trace.py的缩放代数、完整角尾、径向Cauchy余项、真根比较和coefficient witness均由整数端点检验。
high_pre_correction.py保留了完整右端误差与旧无限预条件证书；phase_domain_check.py只认证实际几何域，
没有把域合法换成形状可逆。verify_algebra.py的有限恒等式检查不替代上述全分析证明。

本轮没有实际执行密度积分迭代或无限高行矩阵迭代；两者各有明确收敛定义及截断误差。
本轮实际执行的是完整函数包围、正宽度域核验、严格非零见证和全高行预校正的范数证书。
没有新F=0、没有新增纯平面波反例、没有一般唯一性。该固定候选被严格拒收，不代表邻近真正分支不存在。
原第一轮定性混合源分支及其待审状态保持；没有独立审查或正式状态晋升。

所有场保持原k,d、原源系数、原出射性。变形时仍须
Dphi=B^-1(Dr_minus-(DB)phi)、DW=(DV)phi+V Dphi，连同外点评价与D(CF)=C DF+(DC)F；
谱表示的(DB_R)F、(DQ_R)F不与这里的层势B混同。当前内迹虽已精确为零，Green通量也不能代替所有eta=0。
原平面波端点仍要求辅助源相对消失并保持两个不同合法障碍物，本稿固定源远未达到。

    CURRENT_TRUE_FIELD_MATCHED_ANALYTIC_DOMAIN = CERTIFIED
    POSITIVE_AUXILIARY_INPUT_WIDTH = CERTIFIED
    CURRENT_FIXED_PAIR_FULL_OUTER_ZERO = STRICTLY_FALSE_FOR_THE_NEW_EXACT_ROOT
    ANY_FULL_ZERO_OUTER_WALL_IN_THE_REAL_TUBE_FOR_FIXED_INNER_AND_SOURCE = EXCLUDED
    FULL_FROZEN_HIGH_PRECORRECTION = DEFINED_BY_CONVERGENT_SERIES_WITH_NORM_BOUND
    ALL_LOW_CONTROLS_ZERO = NOT_CERTIFIED
    CURRENT_NONLINEAR_TWO_WALL_NEWTON_CLOSURE = NOT_CERTIFIED
    NEW_PHYSICAL_DOUBLE_ZERO = NOT_CONSTRUCTED
    ORIGINAL_PLANE_WAVE_TERMINAL = UNRESOLVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE

CAMPAIGN_ROUND = 4/20
WEB_SESSION_STATE=CONTINUE
