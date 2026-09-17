# GOAL20B / amplitude_continuous_v001
# 第10轮：物理 Legendre36 幅度泛函到原机器行的完整连续验收

成稿日期：2026-09-17；Campaign 原日期及计数不变。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=10/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/rankone_resolvent_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_TERMINAL=UNRESOLVED
```

## 0. 新关闭的具体接口

第9轮已认证准确秩一因子 Pnu=I-nu e_256^T 的逆，但明确留下内连续相位、物理幅度、外记录表到机器数组及完整反馈。
本稿关闭其中一项：**保存中心上的连续物理 Legendre36 幅度，作用于全部原 J=[I;-X] 和 x_f，到原771维机器数组幅度行的误差**。
这里包括准确 Gauss 规则到保存节点/权重、完整函数评价与原数组之间的算术/常数/函数差，而不只给求积尾。

实际得到

    eta_amplitude_before_rankone < 5.475e-14,
    eta_amplitude_after_rankone  < 5.475e-14。

第二个更细的上界是 5.47448002902455179979...e-14。
新增驻定右端在同一秩一逆后小于 2.939e-30。
把新通道逐行加到第9轮已连接预算后，最大值为

    0.457592696848250323329400228013... < 0.457593 < 0.46。

这不是总 eta_total：内相位和外记录表的剩余机器评价、完整 r,s_dual,r_f 及其高反馈仍未验收。
原物理点 P_* 不改变，完整内迹零、完整外迹严格非零；没有新 F=0、所有 c_fin=0、非线性零或纯平面波端点。
所有继承 PDE 证据保持作者候选状态，本次不是独立审查。

## 1. 连续幅度的准确对象

沿用无量纲 r=k|X|、mu=d·X/|X|，同一个原固定 k,d、源中心及准确 a,b,alpha。
原关系 b=a+2pi、alpha=-1/(ab)、s0=-1/a² 保持。
保存源 u_g,z_g 取 generator_input.txt 的准确十进制数，不作为新的原物理解。
保存比较内壁是第5轮已定义的

    R_g(mu)=a+kappa_g(mu),
    kappa_g(mu)=sum_(n=0)^511 kappa_(g,n) P_n(mu)。                 (1.1)

这里 a 是原准确参数；文件头的舍入 a_g 不代替它。
固定 A=1.0003、v=1/10、c_g=u_g+i v；原192项背景完整函数为

    B_g=phi0+c_g phi3 P3+z_g exp(i r mu)
             +sum_(n=0)^191(s_n0+c_g s_n1+z_g s_n2) psi_n,
    psi_n=A^-n sqrt(n+1/2) H_n(r)/H_n(a) P_n(mu)。                (1.2)

H_n 是第一类球 Hankel，phi_l(a)=0、phi_l'(a)=s0 并满足完整径向 Helmholtz 方程。
phi_l 不被换成未经余项验证的有限 Taylor。全部192x3原系数不拟合、不更改。

先对物理函数取系数 Schwarz 分解，再在复域延拓，定义

    P_g V=(Re_# V-(u_g/v)Im_# V)/alpha,
    d_g(mu)=P_g B_(g,r)(R_g(mu),mu)。

第5轮的同一个比较幅度泛函为

    a_g(V)=(73/2) int_(-1)^1 P36(mu)
                      [-P_g V(R_g(mu),mu)/d_g(mu)] dmu。         (1.3)

这是物理 Legendre36 系数，不是相位 Fourier36。
(1.3)在本稿的比较背景/比较几何上定义；不能把 B_g 称作原真总场 U。
原 U 中完整出射校正的影响已经在前轮中心链中单独支付，本稿不删除其无限尾，也不重复支付那些预算。

原试探为

    V=Vscr[x+c_g y]+phi3 P3 dotu
                  +10^-17 exp(i r mu)(dotxi+i doteta)。          (1.4)

phi3 P3 是此前准确识别的源列出射剪切，不是新的许可入射。
J=[I;-X]的全部259列和x_f取原feedback256准确数组。
它们的场支持是0..255；这只是这些固定试探的定义。未知物理场及 D^-1 的模式仍无限。
有限权依然是 Wfin=diag(8I128,I128,10^6,100,10)。

## 2. 整个填充椭圆内的幅度单位及全部试探主控

### 2.1 明确的比较几何域

令 sigma=11/10，E_sigma为标准填充Bernstein椭圆。有限多项式(1.1)满足

    delta=sum_(n=0)^511 |kappa_(g,n)| sigma^n
           <0.000515961033587265,
    Rlo=a_lo-delta>0。                                         (2.1)

全部512项直接进入(2.1)。这是显式比较几何的域，不给原未知 h_* 或 kappa_* 扩域。
在这个域中径向点属于 |r-a|<=delta，所有原球函数的奇点r=0被排除。

### 2.2 不删除出射部分的全次数径向主控

原规范

    v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!
          =exp(i r) sum_(j=0)^n c_(n,j)(-i r)^j,
    c_(n,j)=2^j n!(2n-j)!/[(n-j)!(2n)!j!] <=1/j!               (2.2)

包含真正出射相位，n=0取(-1)!!=1。实a处的正平方和给 |v_n(a)|>=1。
由(2.2)逐次求导及完整Taylor级数，有

    |v_n(a+h)/v_n(a)|<=V0=1+exp(a_hi)(exp(2delta)-1),
    |v_n'(a+h)/v_n(a)|<=V1=2exp(a_hi+2delta)。                 (2.3)

所有 n 都适用；不把只限高模式的界移到低源。
Legendre的正Laurent系数给 |P_n|<=sigma^n。置

    p_n=A^-n sqrt(n+1/2)(a_hi/Rlo)^(n+1) sigma^n,
    M0_n=p_n V0,
    M1_n=p_n[V1+(n+1)V0/Rlo]。                                (2.4)

(2.4)控制完整psi_n及其径向导数。

### 2.3 投影分母在全域无零

写 phi_l=s0 f_l，f_l(a)=0、f_l'(a)=1。径向ODE的完整积分主控为

    J_l=[1-2delta/Rlo-delta²(1+l(l+1)/Rlo²)]^-1,
    |f_l|<=delta J_l, |f_l'|<=J_l。

对l=0，|f0'-1|<=[2delta/Rlo+delta²]J_0。
因为P_g(c_g phi3 P3)=0准确成立，

    d_g=s0 f0'/alpha+P_g[sum t_n psi_n,r+z_g i mu exp(i r mu)],
    t_n=s_n0+c_g s_n1+z_g s_n2。                                (2.5)

同一u_g,z_g先形成t_n，再取模。令Cp=(1+|u_g|/v)/|alpha|_lo，Xsigma=(sigma+sigma^-1)/2，
Mplane=exp[(a_hi+delta)Xsigma]，可得

    min_Esigma |d_g| >= (b/a)_lo
       -(|s0|/|alpha|)_up[2delta/Rlo+delta²]J0
       -Cp[sum_(n<192)|t_n| M1_n+|z_g| Xsigma Mplane]
       >4.52195463080771203628 >4.5219。                         (2.6)

所有严格分母检查均写入raw。反射对称域保证系数Schwarz两个分量使用相同的模界。
因此(1.3)的每个有限试探被积函数在整个E_1.1及其一个开邻域全纯。
没有假定背景已满足任一复零壁条件。

对基函数及每列J，记

    f_j(mu)=P36(mu)[-P_g V_j(R_g(mu),mu)/d_g(mu)],
    M_j>=sup_Esigma |f_j|。

原完整源特解也加入这些界；dotu项采用准确的P_g(phi3 P3)=phi3 P3/alpha。
512个场基方向加3个源方向、全部259个J列和x_f分别有原始主控。
实际加权和为

    M_J=sum_j w_j M_j <235786824270。                            (2.7)

数值程序保持全部符号约定；这里的保守M_j只用于误差估计，不改造原试探。

## 3. 原512个保存节点与真正Gauss规则的关系

原mixed_amplitude_quadrature.txt包含512条(t_hat,lambda_hat,d_hat)记录。
本轮不重新迭代这些节点；每个原准确十进制t_hat只进行一次完整函数评价。

### 3.1 从残差证明全部根，而非相信原Newton迭代

对N=512，通过完整三项递推包围P_N(t_hat)和P_N'(t_hat)。
实区间上

    sup |P_N''| <= N(N+1)(N-1)(N+2)/8 = M2。                    (3.1)

证明(3.1)可用P_n'=sum_(j=n-1,n-3,...)(2j+1)P_j及|P_j|<=1，
再微分一次；正系数和等于P_N''(1)，给出(3.1)。
令D_hat为|P_N'(t_hat)|的严格下界，先取epsilon0=10^-30。
每个节点都实际通过

    M2 epsilon0 <D_hat,
    |P_N(t_hat)|+M2 epsilon0²/2 <D_hat epsilon0。                 (3.2)

Taylor余项说明两端符号相反，且导数不变号，故每个闭区间内恰有一个实根。
全部区间位于(-1,1)、两两不交，共有512个。次数等于512，故它们就是完整Gauss-Legendre节点集。
没有把仅抽查若干标签或原浮点求根状态当成证明。

在已经证明存在的区间内，再用实均值定理得到

    |t-t_hat|<=|P_N(t_hat)|/(D_hat-M2 epsilon0)=epsilon_l。      (3.3)

(3.3)不求新根，也不重新评价P_N。实际

    max_l epsilon_l <5.479e-35。                                (3.4)

### 3.2 完整权重差

准确Gauss权为

    lambda_l=2/[(1-t_l²)P_N'(t_l)²]>0，sum_l lambda_l=2。         (3.5)

用(3.3)、P_N'(t_l)∈P_N'(t_hat)±M2 epsilon_l，对(3.5)作完整向外包含。
所有512个原权重的总误差满足

    sum_l |lambda_l-lambda_hat_l| <1.793e-26。                   (3.6)

旧记录中的d_hat不作真实分母假设；本轮完整计算新的d_g(t_hat)，并单独记录二者的区间差。

## 4. 原完整函数在全部保存节点的实际评价

全部512标签均直接评价，没有用反射代替一半函数值。保存几何含奇Legendre项，不能假定函数偶对称。
每个t_hat处以完整P_0,...,P_512递推形成准确R_g(t_hat)。
接受算术使用1024位整数端点，以避免512阶实多项式区间递推中的累计舍入放大。
原a、alpha等仍取继承512位区间，不因新的工作精度而缩小原物理不确定性。

写 v_n=exp(i r)w_n，使用准确递推

    w0=1，w1=1-i r，
    w_(n+1)=w_n-r² w_(n-1)/[(2n-1)(2n+1)]。

在r=a+kappa处，指数比用整个exp(i kappa)。径向衰减与规范一起计算，Hankel虚部始终保留。
利用 v_n'=r v_(n-1)/(2n-1)（n>=1；n=0单独为iv0），得到完整psi_n,r。

辅助f_l在a展开至25阶，但加入全部值和导数Cauchy余项：
在delta0=.01的完整径向盘，取

    M=delta0/[1-2delta0/(a_lo-delta0)
                  -delta0²(1+12/(a_lo-delta0)²)]。

若t=|kappa|/delta0，则所有遗漏项分别不超过

    M t^26/(1-t),
    (M/delta0)t^25(26-25t)/(1-t)²。                             (4.1)

完整平面指数使用带全余尾的缩放幂级数。没有任何未付款的球函数截断或许可入射截断。
源c_g的辅助项在d_g中按(2.5)准确相消，不用不相关区间抹去该相关性。

对模式psi，实物理mu处的两个幅度基列准确为

    a_y(psi)=(u_g²+v²)Im(psi)/(v alpha d_g),
    a_x(psi)=-(Re(psi)-u_g Im(psi)/v)/(alpha d_g)。               (4.2)

还完整计算dotu的phi3P3列和两个10^-17平面列。
实际保存的是全部515个完整保存节点积分区间，以及每块的515项部分和；不是只保存最大误差。

## 5. 连续积分到准确保存节点公式：全部求积与位移余项

### 5.1 整个Gaussian积分余项

若f在E_sigma解析且|f|<=M_f，则其Chebyshev系数满足|c_n|<=2M_f sigma^-n（n>=1）。
截到1023阶后的整个一致余项至多

    2 M_f sigma^-1024/(1-sigma^-1)。

512点Gauss规则对所有1023次以下多项式准确，且积分/正权规则的范数各为2。
因此对幅度(1.3)，完整求积差不超过

    E_G(f)=292 M_f sigma^-1024/(1-sigma^-1)。                    (5.1)

(5.1)的所有更高系数均已求和，不把它们设为零。
对全部J列加权后，本次得到

    E_G,J <3.114e-28。                                          (5.2)

这里只对明确的有限试探族使用其E_1.1解析性，不对任意临界无限输入套固定节点规则。

### 5.2 节点与权重的完整误差

取delta_C=.001。椭圆半轴ax=(sigma+sigma^-1)/2、by=(sigma-sigma^-1)/2满足

    (1+delta_C)²/ax²+delta_C²/by²<1。

因此[-1,1]每点的delta_C圆盘包含在E_sigma内，|f'|<=M_f/delta_C。
用(3.3)--(3.6)、准确正权和2得到

    E_node(f) <= (73/2)M_f
           [2 max_l epsilon_l/delta_C+sum_l|lambda_l-lambda_hat_l|]。 (5.3)

(5.3)同时包含节点移动与权重差，没有只检查节点残差而忘记权。
对全部J列的实际加权界为

    E_node,J <1.542775e-13。                                    (5.4)

此处较保守的权重/位移界是主要开销。无需继续缩小这个已能通过本通道的界。

## 6. 直接与原机器幅度行比较，不逐项假设旧算术正确

原机器数组mixed_matrix.txt尺寸为771x771，模式数384。
本稿比较其准确保存小数，而不是重运行旧生成器或依赖libquadmath的未证误差保证。
从最后幅度行准确选取

    y模式0..255       -> 原列0..255，
    x模式0..255       -> 原列384..639，
    三个原源         -> 原列768,769,770。                        (6.1)

低头选择为y0..127、x0..127及三个源；高试探选择为y128..255、x128..255。
这些低/高幅度条目分别与原feedback256的schur_L最后一行、schur_B最后一行**逐个有理数相等**。
X、x_f、Rhat又与原finite_feedback_certificate的SHA绑定。
因此不是把另一版归一化或新的机器矩阵移来充当旧候选。

令a_tab为原机器幅度行在(6.1)的准确515项，a_nodes为第4节完整函数在保存节点/权重上的积分。
所有差区间先形成，再按同一个J作带符号点积。得到

    sum_j w_j |(a_nodes-a_tab)J_j| <1.480e-29。                  (6.2)

(6.2)是直接的完整函数包含到保存有理条目之差，不把机器误差默认为零。
它吸收了该幅度行的舍入常数、背景/试探函数计算和有限求和相对于本稿准确函数的影响，
不需要分别假定每个旧库函数正确舍入。它不认证旧矩阵的其他行。

将(5.1)、(5.3)逐个基方向加回a_nodes，得到连续幅度a_g的515项区间。
对每个原J列保持全部-X高项，再求加权行和，有

    T_A=sum_j w_j |(a_g-a_tab)J_j|
        <1.542775e-13。                                         (6.3)

n>=256在这些固定J列中为零，是原J的定义；完整高反馈中这些模式并非为零。
本稿没有把(6.3)扩展到任意无限高输入，也没有删去其在s_dual D^-1r中的作用。

### 定理6.1：完整幅度到原数组的驻定中心通道

令e_amp为有限输出的第258个单位向量（0起算），a_i=|Rhat_(i,258)|/w_i。
只替换这一条幅度行时，E=[I,-Y]给出的准确中心差为

    E_amp=Wfin^-1 Rhat e_amp (a_g-a_tab)J Wfin。                 (6.4)

Y不产生额外漏项，因为幅度是低输出；但高输入反馈-X已经在(6.4)中。
各行绝对和至多a_i T_A。因此实际

    ||E_amp||inf
      <=5.47447802987822363249...e-14 <5.475e-14。                (6.5)

所有515个差区间、259个完整J差区间和259条最终行预算均在raw中。

## 7. 原秩一逆和驻定右端

第9轮给同一个实际nu的逐行模界n_i和1-nu_256>=1-n_256>0。
不重新计算这些旧界，不把nu的中点当作实际列。
准确Pnu^-1=I+nu e_256^T/(1-nu_256)给

    row_i(Pnu^-1 E_amp)
      <=[a_i+n_i a_256/(1-n_256)]T_A。

全部259行实际得到

    ||Pnu^-1 E_amp||inf
       <=5.47448002902455179979...e-14 <5.475e-14。                (7.1)

最大新幅度行是258；累计已知通道的最大行仍是163。将第9轮每行已知预算加上本轮对应行，

    max_i known_after_inverse_i
       <=0.457592696848250323329400228013... <0.457593。           (7.2)

(7.2)包含第9轮的0.457592696848199...，不能再次重复加这个旧累计数。
它仍不包含剩余连续相位/机器评价与完整高反馈。

幅度右端恒为0。对保存x_f的完整128..255高支持，有准确差

    delta q_amp=-e_amp (a_g-a_tab)_H x_f。

相同有符号区间回代与秩一逆后得到

    ||Pnu^-1 Wfin^-1 Rhat delta q_amp||inf <2.939e-30。           (7.3)

这不降低或撤销第3轮原背景右端1.236e-8的上界及未过的1e-9试设分配。
它不是Newton修正范数，也不是完整s_dual D^-1r_f。

## 8. 第10轮检查点：完成的一项与尚未完成的主门

本轮从未完成清单中移除的是：**同一保存中心上的物理幅度连续积分/节点/权重/完整函数到原机器幅度行，
在全部原固定驻定试探和x_f上的误差验收**。
不是仅认证Gauss余尾，也不是只证明一条数组恒等式。原高输入在X之外的反馈仍另列。

仍须共同控制

    连续内相位到原机器行；
    已有外准确记录表到机器数组的剩余评价；
    r=C-DX，s_dual=B-YD，r_f=f_H-Dx_f，
    S_phys=S_stat-s_dual D^-1r，
    f_eff=q_stat-s_dual D^-1r_f。

这些量尚未共同通过总门。已知通道小于0.46不等于整个误差小于1。
第9轮Pnu逆只用于指定有限权；原128高块逆22.318仍是另外的算子。

十轮以来尚无新增精确混合源零点或原平面波零壁。当前原非零残差配置保持；不能把比较背景/比较几何称作新物理解。
已知具体缺项有所减少，因此下一次应优先将剩余相位连续评价接到已保存数组，并控制完整正/伴随反馈，
而不是继续收紧本稿已经远低于分配的幅度小量。若该反馈成为主导，使用它的实际数据决定表示/截点，不盲目提高旧逆精度。
线性门之后仍须真实合法移动域中的非线性闭合，以及辅助源消失的纯平面波出口。
(DE)r、g'Dmu、(Dw)g、DB/DQ、全部源约束、物理幅度高反馈及所有c_fin=0始终保留。

## 9. 执行、失败记录与恢复范围

域与完整Gauss余项计算一次，后在新目录完整复算；全部512标签的场值、P512残差和导数直接计算一次。
其中0..15及464..511共64个标签作了第二次完整直接评价；对应节点块JSON逐字节相同。
没有将聚合重放称为第二次全512标签求值。
完整聚合、全部原机器行比较、J/xf回代与秩一预算在两个目录执行；相关JSON相同。
672项有限精确回归检查递推、Legendre导数/正交、源投影、幅度高反馈及向外算术；它们不是一般PDE证明或独立审查。

初次把每点10^-30存在括号同时用于权重误差，幅度预分配1e-10未通过，显示的充分界约4.19243705e-9。
这不是实际误差下界。失败源码/日志保留在development/coarse_gauss_bracket。
随后仅用同一批完整P512残差和导数，通过(3.3)细化已有根的包含，未改原节点、输入、门限或重跑旧求根。
最终门通过。一次组合前台复算驱动超时；没有将其未收集的进程退出状态当作已记录成功，后续单独重放补全。
所有实际执行/比较范围以REPLAY.json为准。

依赖原件逐项核对大小及SHA。已恢复旧文件从原字节读取；没有历史归档恢复、权限检查、GitHub写入、模型代理或RH。
增量按WEB_GIT_PAYLOAD_V1，仅含本稿、新代码/raw、必要前件原字节及六个允许入口。
没有递归旧ZIP，没有新发布器；EXPORT_READY/PUBLISH_PENDING不表示远端发布。

```text
FULL_FIXED_TRIAL_PHYSICAL_AMPLITUDE_TO_ORIGINAL_MACHINE_ROW=ENCLOSED
AMPLITUDE_CHANNEL_AFTER_EXACT_RANKONE_INVERSE=LT_5_475E_MINUS_14
KNOWN_CONNECTED_CHANNELS_AFTER_RANKONE=LT_0_457593
NEW_AMPLITUDE_RHS_AFTER_RANKONE=LT_2_939E_MINUS_30
DIRECT_GAUSS_NODE_EVALUATIONS=512
ADDITIONAL_DIRECT_REPLAY_NODE_EVALUATIONS=64
ARBITRARY_HIGH_AMPLITUDE_FEEDBACK_CERTIFIED=false
REMAINING_INNER_PHASE_AND_OUTER_MACHINE_EVALUATION=NOT_CERTIFIED
FULL_CONTINUOUS_FEEDBACK=NOT_CERTIFIED
PHYSICAL_SCHUR_AND_FULL_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=10/20
WEB_SESSION_STATE=CONTINUE
```
