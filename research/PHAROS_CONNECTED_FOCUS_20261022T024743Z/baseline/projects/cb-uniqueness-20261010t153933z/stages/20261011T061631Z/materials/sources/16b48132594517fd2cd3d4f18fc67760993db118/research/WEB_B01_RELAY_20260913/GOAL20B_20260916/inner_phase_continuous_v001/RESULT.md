# GOAL20B / inner_phase_continuous_v001
# 第11轮：内实性相位的完整有限试探连续评价到原机器块

成稿日期：2026-09-17。Campaign 原始日期及计数保持。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=11/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/amplitude_continuous_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_TERMINAL=UNRESOLVED
```

## 0. 本轮关闭的接口及严格作用域

第10轮已经完成比较中心上物理 Legendre36 幅度在原固定试探上的连续到机器行验收，不重做它。
本轮关闭同一比较中心上另一项尚缺接口：**全部原259个 J=[I;-X] 和原 x_f 的内实性相位，从准确连续函数到原771维机器数组相应内行的误差**。

本轮完整接受量为

    ||Pnu^-1 E_inner||inf
       <= 2.448199767623224487523399847491...e-12 < 2.449e-12。

它包括比较几何相位根、节点位置、完整背景/试探函数、向外舍入FFT、直接原条目比较，以及双侧全部求积余项。
不是仅认证一项求积尾或比较数组的自洽性。原低/高内行与 L、B、C、A_high 的131840个选定条目逐项有理数相等。

逐行加入第10轮的已连接预算后，所得已知部分为

    0.457592696850698523097023452501... < 0.457593 < 0.46。

这个累计数已经包含此前0.457592696848250...，不能重复相加。
**它仍不是总Schur误差。** 外部准确记录表到机器数组的剩余误差、完整连续正/伴随/高右端反馈、实际Schur逆和非线性闭合仍未验收。

P_*仍为第一批第9轮的原无限算子定义端点。完整内迹为零、完整外复迹严格非零；原k,d、源中心、辅助源和物理幅度不变。
本稿没有施加新步，没有新的精确混合源零或原系数一纯平面波终端。继承PDE证据保持作者候选状态。

## 1. 准确比较对象与全行定义

采用r=k|X|、mu=d·X/|X|。原准确a,b=a+2pi、alpha=-1/(ab)、s0=-1/a^2保持。
令A=1.0003、v=1/10、K=A/a。保存源u_g,z_g及512个kappa_g系数是generator_input.txt的准确十进制数。
比较内壁和背景为

    R_g(mu)=a+sum_(n=0)^511 kappa_(g,n)P_n(mu),
    c_g=u_g+i v,
    B_g=phi0+c_g phi3 P3+z_g exp(i r mu)
                      +sum_(n=0)^191(s_n0+c_g s_n1+z_g s_n2)psi_n,
    psi_n=A^-n sqrt(n+1/2) H_n(r)/H_n(a) P_n(mu)。             (1.1)

a不是文件头的舍入a_g。H_n为第一类球Hankel；phi_l满足完整径向Helmholtz方程和phi_l(a)=0、phi_l'(a)=s0。
旧192项系数保持原字节，整个平面指数不是许可入射的有限截断。

令b_g(r,mu)=partial_r B_g(r,mu)。原混合系统的连续内实性行是

    N_g(V)(zeta)=Im_#[b_g^# V](r(zeta),mu(zeta))/v,
    w(zeta)=K zeta R_g(x(w(zeta))),
    r(zeta)=R_g(x(w(zeta))), mu(zeta)=x(w(zeta)),
    x(w)=(w+w^-1)/2。                                      (1.2)

#是物理函数的系数Schwarz；先形成函数再在复坐标评价。特别地

    N_g(V)=(b_g^# V-b_g V^#)/(2iv)。                          (1.3)

不得把b_g在某个复点的普通共轭当成b_g^#在同点的值。

试探仍为

    V=Vscr[x+c_g y]+phi3 P3 dotu
                     +10^-17 exp(i r mu)(dotxi+i doteta)。   (1.4)

phi3 P3是已经识别的原源列低出射剪切，不是新增入射。固定J的场支持是0..255；x_f的支持是128..255。
**只有这些固定试探的定义是有限支持，物理场和完整高块D仍是无限的。**
有限权不变：Wfin=diag(8I128,I128,10^6,100,10)。

原预条件内测试p_(i,m)、0<=m<=255来自Wfin^-1 Rhat[I,-Y]，记

    P_i >= (sum_(m=0)^255 |p_(i,m)|^2)^(1/2),
    U_i :=16P_i >= sum_(m=0)^255 |p_(i,m)|。                 (1.5)

P_i复用第1轮准确整数点积后保存的上界；实际输入Rhat、Y、X的SHA与其原件逐一绑定，不重新求原矩阵逆。

比较端点是原机器mixed_matrix.txt中内行0..255、以下515个基列：

    y0..255 -> 0..255;
    x0..255 -> 384..639;
    dotu,dotxi,doteta -> 768,769,770。                       (1.6)

(1.2)使用比较Bg，不是原真总场U；原U到这一比较中心的背景/表示/几何/源转移继续由既有预算保留。
本稿只新增此连续到机器接口，不删除原U的无限出射校正。

## 2. 明确比较几何的整个相位环带

取sigma=11/10，E_sigma为填充Bernstein椭圆。直接从原512项几何系数计算

    delta=sum |kappa_n|sigma^n <0.000515961034,
    delta_1=sum n|kappa_n|sigma^n <0.020296322804。            (2.1)

Legendre完整正Laurent展开给|P_n(x(w))|<=sigma^n、
|w d_w P_n(x(w))|<=n sigma^n，在1/sigma<=|w|<=sigma上成立。
因此|kappa(x(w))|<=delta、|partial_w kappa(x(w))|<=delta_1/|w|。

本轮取

    rho_+=219/200=1.095,
    rho_-=200/219,
    d_w=1/500=.002。                                       (2.2)

对整个闭环带rho_-<=|zeta|<=rho_+，在盘|w-Azeta|<=d_w中考察

    T_zeta(w)=Azeta+K zeta kappa(x(w))。                    (2.3)

所有这些盘满足

    1/sigma < w_min=A rho_- -d_w
        =0.9115159817351598...,
    w_max=A rho_+ +d_w=1.0973285 < sigma。                  (2.4)

故(2.3)在每个盘内全纯，其像半径和导数满足

    K_hi rho_+ delta < .000801848826 < .002,
    L=K_hi rho_+ delta_1/w_min
        < .034604188345 <1/20。                            (2.5)

每个盘内存在唯一相位根。以Azeta开始的解析迭代一致收敛，给同一整个环带上的单值全纯w(zeta)。
原单位圈的小盘根也落在此盘，故由唯一性识别，不产生另一套相位坐标。
严格余量给闭环带外的开邻域。R_g不为零，因为a_lo-delta>0.7042887442256。

这里只延拓**显式保存多项式比较几何**。未把E_1.1或本环带赋给原未知kappa_*、h_*。
内实性公式(1.3)没有法向分母；穿过|w|=1不产生它的奇点。背景/试探只有r=0的可能径向奇点，已由正下界排除。

## 3. 完整背景与固定试探的函数/偏导界

### 3.1 全次数球函数主控

令

    v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!
          =exp(ir)sum_(j=0)^n c_nj(-ir)^j,
    c_nj=2^j n!(2n-j)!/[(n-j)!(2n)!j!] <=1/j!。             (3.1)

实a处的正平方和给|v_n(a)|>=1。完整Taylor和给|r-a|<=delta时

    V0=1+exp(a_hi)(exp(2delta)-1),
    V1=2exp(a_hi+2delta), V2=4exp(a_hi+2delta)。             (3.2)

它们分别控制v_n(r)/v_n(a)及其前两阶径向导数，所有n包括低源模式都适用。
Hankel奇部没有置零；系数Schwarz伙伴用反号指数和反号多项式独立评价。

令Rlo=a_lo-delta，

    p_n=A^-n sqrt(n+1/2)(a_hi/Rlo)^(n+1)sigma^n,
    M0,n=p_n V0,
    M1,n=p_n[V1+(n+1)V0/Rlo],
    M2,n=p_n[V2+2(n+1)V1/Rlo+(n+1)(n+2)V0/Rlo^2],
    Mmu,n=n(n+1)M0,n/2,
    Mrmu,n=n(n+1)M1,n/2。                                  (3.3)

Pn'的界由完整正系数导数和式给出；不是单个角点估计。

### 3.2 辅助径向和整平面源

phi_l=s0 f_l，f_l(a)=0、f_l'(a)=1。径向ODE的完整积分估计给

    J_l=[1-2delta/Rlo-delta^2(1+l(l+1)/Rlo^2)]^-1,
    |f_l|<=delta J_l, |f_l'|<=J_l,
    |f_l''|<=[2/Rlo+delta(1+l(l+1)/Rlo^2)]J_l。             (3.4)

所有分母均严格为正。平面指数在乘积域以
exp[(a_hi+delta)(sigma+sigma^-1)/2]及其完整偏导控制，没有截断入射。

将原192项仿射系数先在同一u_g,z_g形成，再取模并与(3.3)--(3.4)配对，得到

    |b_g| <= Bb <6.237945978,
    |partial_r b_g| <= Br <21.832130236,
    |partial_mu b_g| <= Bmu <82.040493122。                 (3.5)

原259个试探按其完整低项、高回代-X和三个源特解求权和，记T0,T1,Tmu。源基中y方向的c_g因子完整保留。
于是对整个乘积域

    sum_j w_j|N_g(V_j)| <= MG=Bb T0/v,
    sum_j w_j|partial_r N_g(V_j)| <= MGr=(Br T0+Bb T1)/v,
    sum_j w_j|partial_mu N_g(V_j)| <= MGmu=(Bmu T0+Bb Tmu)/v。 (3.6)

反射域与原域相同，使(1.3)两项的上界相同。所有256个模式、515个基方向、权试探和x_f的对应主控全部保存。
计算得到MG<2.654975484e10，MGr<5.034892336e12，MGmu<2.229497978e14。
这些保守界只用于误差支付，不是物理残差或允许源步。

## 4. 513次直接求值、准确反射及节点位置的全部误差

### 4.1 保存节点不假定准确

对保存标签l=0,...,512，读取原(rhat_l,what_l)，置muhat=x(what)。旧文件另存mu的小数不被无证视为x(what)，其差记录在raw。
计算准确单位根zeta_l=exp(2pi i l/1024)的区间及两个完整残差

    tau_l=|what_l-K zeta_l rhat_l|,
    epsilon_l=|rhat_l-a-kappa(x(what_l))|。                  (4.1)

每个保存点落在第2节的同一盘内。故完整根的误差为

    e_w,l=(tau_l+K_hi epsilon_l)/(1-L),
    e_r,l=(e_w,l+tau_l)/K_lo,
    e_mu,l=(1+w_min^-2)e_w,l/2。                            (4.2)

(4.2)是对已证明存在的整个相位根的后验包含，不重新迭代旧节点。

### 4.2 同点独立计算两个Schwarz解析伙伴

完整Hankel多项式以

    w0=1, w1=1-ir,
    w_(n+1)=w_n-r^2 w_(n-1)/[(2n-1)(2n+1)]                 (4.3)

评价；伙伴使用w1=1+ir及exp[-i(r-a)]，不是对复点函数值普通取共轭。
角向先计算Pn(x(w))/w^n，径向与角向增长配对为[a w/(A r)]^n，避免先舍入指数小量再指数放大。

辅助函数在a处使用25阶递推，但加上整个值/导数Cauchy尾。取delta0=.01，M为完整ODE在该径向盘给出的模界，t=|r-a|/delta0，则尾分别为

    M t^26/(1-t),
    (M/delta0)t^25(26-25t)/(1-t)^2。                        (4.4)

整个指数由缩放后160阶级数加剩余

    t^161/[161!(1-t/162)], t<=1/2                           (4.5)

包围，再逐次平方。所有场和根残差计算使用1024位向外整数区间；原物理常数的512位输入区间没有被缩窄。

每个节点的515个内实性基函数按(1.3)完整评价。若Ap=b_g^# psi、Am=b_g psi^#，则共享乘积的准确源公式是

    N_x=(Ap-Am)/(2iv),
    N_y=u_g N_x+(Ap+Am)/2。                                (4.6)

它只减少重复运算，不删除真正出射相位。dotu、dotxi、doteta三个完整特解另按(1.3)加入。

### 4.3 反射代表点与原表的差不混淆

(1.3)在比较相位上具有实系数，且w(conjugate zeta)=conjugate w(zeta)。故l=513,...,1023可以用j=1024-l的准确反射构造评价代表点，函数值为相应复区间的反射。

本轮的数值积分代表点是：原0..512标签及其准确反射，**不假定原文件后511个标签逐字等于前半圈反射**。
原后半圈与反射代表点的r,w差另逐标签记录。代表点到准确根的误差用(4.2)；原保存点到准确根的误差还加其实际反射缺陷。

最终对原全部1024个保存标签，

    max|w_g-what| <9.925e-34,
    max|r_g-rhat| <5.773e-34。                              (4.7)

这里的g是比较内壁R_g的准确几何相位根，不是原物理内壁R_*。没有更改原节点文件。

数值积分代表点位置变化的权函数误差由完整乘积域均值估计给

    Epos <= max e_r MGr+max e_mu MGmu。                     (4.8)

径向与角向变化同时支付。(4.2)已包含kappa对相位根的依赖；没有漏掉内几何的角输运。

## 5. 全双侧连续系数误差及向外FFT

### 5.1 连续求积不是无限输入采样外推

对任何一个固定试探f_j=N_g(V_j)，第2节环带中的全纯性给完整Laurent展开。Q=1024，0<=m<=255时

    D_(Q,m) f_j - (f_j)_m
       =sum_(l>=1)(f_j)_(m+lQ)+sum_(l>=1)(f_j)_(m-lQ)。     (5.1)

两侧全部尾由Cauchy界求和。因为rho_-=rho_+^-1，令

    a_m=[rho_+^(-m-Q)+rho_-^(Q-m)]/[1-rho_+^-Q]。            (5.2)

对原权试探和，误差<=MG a_m。故第i行可用

    E_quad,i=16P_i MG max_(0<=m<=255)a_m。                  (5.3)

所有负频仍在(5.1)中；常数内实性行m=0也保留。实际最大值

    max_i E_quad,i <1.693e-13。                             (5.4)

这只作用于定义为有限支持的J及x_f，不是把单位圈节点规则延伸为任意无限高输入上的有界算子。
第一批关于无限伴随采样的障碍没有被撤销。

### 5.2 直接与原机器条目比较

完成场区间先向外舍入为192位复矩形。每个矩形存四个整数端点，不用显示小数作输入。
随后对全部515列执行完整1024点FFT：每个加法、减法和复乘法都用整数端点；单位根以完整指数包含，所有递归乘积误差均随区间传播。
最终除以Q也向外舍入。整个FFT参与了所有1024个频率的运算，只把原测试所用0..255系数导出。

连续N_g的系数为实数；对FFT结果取实部不会增加误差。将其与(1.6)的原保存准确有理数逐条相减，得到全部256x515个差包含。
因此旧库函数、舍入常数、反射取值和旧FFT算术的影响由直接比较吸收，不逐项假设它们正确舍入。

有限机器块也直接核对：内行0..127对应原L、B的相应行；128..255对应原C、A_high的相应行。
131840个原条目全部逐个有理数相等。X、Y、x_f、Rhat及各块又与原finite_feedback_certificate中的SHA绑定。

令delta_(m,n)为新完整代表点函数的向外FFT实部到原条目的最大差。计算

    q_n=sum_j w_j |J_(n,j)|,
    T_m=sum_n q_n delta_(m,n),
    E_data,i=P_i sqrt(sum_(m=0)^255 T_m^2)。                 (5.5)

每个高回代-X都在q_n中，三个源权也在其中；没有重求X或一个新逆。
(5.5)来自逐列三角和与连续测试Cauchy--Schwarz。它是对整个原驻定试探族的有效界，不只比较几个条目。

实际最大原始保留条目差<4.521e-31。预条件后的最大数据通道为

    max_i E_data,i <4.923e-22。                             (5.6)

代表点到真相位点的差另外支付，不在(5.6)里重复计算。第i行总界是

    E_i=E_quad,i+E_data,i+16P_i Epos。                       (5.7)

## 6. 完整固定试探接口、原秩一逆与右端

### 定理6.1

在所列准确输入及继承作者前件下，保持原所有试探、有限权和原机器数组，连续内实性相位到原内机器块的驻定中心差E_inner满足

    ||E_inner||inf
       <=1.731169880895256511405711283419...e-12。

它的整个第i行绝对和由(5.7)控制。证明由(1.3)、第2节全域、第3节完整函数主控、(4.2)/(4.8)、双侧(5.1)以及全部向外FFT/原条目差构成。

最大行163（0起算）的三个部分为

    连续全双侧求积       1.69238490191982199062...e-13；
    全函数FFT到原条目    4.92249191393043141675...e-22；
    代表节点到连续根     1.56193139021102512095...e-12。

它们在取总和后共同进入原接受量，不能仅用其中最小的函数评价差宣称整个接口通过。

### 定理6.2

第9轮同一个实际列nu满足|nu_i|<=n_i、1-nu_256>=1-n_256>0，Pnu=I-nu e_256^T的准确逆已证。
本轮直接使用其原逐行包含，不选nu中点。于是

    row_i(Pnu^-1 E_inner)
       <=E_i+n_i E_256/(1-n_256)。                          (6.1)

全部259行实际得到

    ||Pnu^-1 E_inner||inf
       <=2.448199767623224487523399847491...e-12 <2.449e-12。 (6.2)

把(6.1)逐行加到第10轮已经包含幅度通道的已知预算，得到

    eta_known,new
       <=0.457592696850698523097023452501...<0.457593。       (6.3)

新通道和累计通道的最大行均为163。此处已包含第10轮的0.457592696848250...，不能再加一次。
(6.2)也不是D^-1、全Schur或整个DF的逆界。

内相位右端本来是零；对原x_f，新增驻定右端差只来自这次内算子替换作用于[0;x_f]。
用它的准确128..255支持另形成q_n^f及(3.6)、(5.5)对应界，连同同一个秩一逆给

    ||Pnu^-1 delta q_inner||inf <1.745e-28。                 (6.4)

没有重新求高右端。这不是Newton修正大小，不降低第3轮的原背景右端上界，也不修复其旧1e-9试设分配。

## 7. 完整Schur与非线性仍未关闭

本轮从未完成清单中移除：比较中心上固定J、x_f的内相位连续函数到原机器内块。
幅度固定试探接口由第10轮保持。接下来仍须处理

    外准确记录表到原机器数组剩余评价；
    r=C-DX, s_dual=B-YD, r_f=f_H-Dx_f；
    S_phys=S_stat-s_dual D^-1 r；
    f_eff=q_stat-s_dual D^-1 r_f。

这次对J的有限支持验收不删除任意高输入在上述完整反馈中的作用。原p=0、权8高块22.318与有限秩一逆仍属于不同对象。
已知部分<0.46不能替代未知总误差<1。线性门后还需要真实移动域中的非线性闭合、全部c_fin=0及原纯平面波出口。

原(DE)r、g'Dmu、(Dw)g、DB/DQ、完整源约束和物理幅度的高反馈均不被本稿省略。
当前P_*没有新物理步，整个外迹仍非零；比较R_g/B_g的解析性也不被移给原未知物理几何。

## 8. 实际执行与复算边界

- 513个标签直接完整求值；其余511个以准确系数Schwarz结构补齐，原表反射缺陷单独保存。
- 全部515列作向外1024点FFT及256个测试系数的原条目比较，共131840个选定原条目。
- 定义域程序的9项门、汇总程序的5项门通过；每个直接标签的域/尾检查都在执行中通过。
- 另有2540项有限精确回归，检查新整数快路径、复区间乘法、FFT符号、实性源恒等式、双侧混叠和原列映射。它不是独立PDE审查。
- 定义域、9份完整FFT输出和最终接受JSON实际在两个目录执行并逐字节一致；第二次FFT使用同一套直接节点原件，不冒称第二次全513节点求值。
- 0,64,128,192,256,320,384,448,512九个标签另作完整直接复算，每个节点全部记录和515个复区间函数值与原件相同。
- 初次全Fraction幂计算和两个过长前台节点批次被执行窗口中断，未生成完整接受JSON；日志与限制说明单独保留，不由进度行补造证书。

所有检查都是同作者推导/复算。旧根、旧密度/场拟合、原矩阵逆及RH未执行；没有网页GitHub写入或发布工程。
增量只导出新版本、必要前件原字节及允许WEB入口。数据及日志范围见REPLAY.json；EXPORT_READY/PUBLISH_PENDING不等于远端发布。

```text
FIXED_TRIAL_INNER_PHASE_CONTINUOUS_TO_ORIGINAL_MACHINE=ENCLOSED
NEW_INNER_CHANNEL_AFTER_RANKONE=LT_2_449E_MINUS_12
KNOWN_CONNECTED_CHANNELS_AFTER_RANKONE=LT_0_457593
NEW_INNER_RHS_AFTER_RANKONE=LT_1_745E_MINUS_28
DIRECT_NODE_EVALUATIONS=513
SCHWARZ_COMPLETED_LABELS=511
ADDITIONAL_DIRECT_REPLAY_LABELS=9
ARBITRARY_HIGH_INPUT_FEEDBACK_CERTIFIED=false
REMAINING_OUTER_MACHINE_EVALUATION=NOT_CERTIFIED
FULL_CONTINUOUS_FEEDBACK=NOT_CERTIFIED
FULL_PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=11/20
WEB_SESSION_STATE=CONTINUE
```

标准函数规范及准确依赖见SOURCES.md、INPUT_FILES.json；原始整数端点而非显示小数是数值依据。
