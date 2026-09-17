# GOAL20B / zero_trace_moments_v001
# 第3轮：完整校正场的连续层势矩、离零源相消与背景数据的驻定中心转移

日期：2026-09-16。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=3/20
TOTAL_RESEARCH_REPLIES=20
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
DIRECT_PREDECESSOR=GOAL20B_20260916/outer_radial_transfer_v001
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 准确增量与未通过部分

第2轮把两墙径向数据替换的驻定中心误差合并至0.225039以内，但仍保留真正的外零阶数据m、g、g'。
本稿在同一个实际端点、同一个真实外根上，进一步替换这些数据。新的接受量为

    eta_zero_order_transport <0.003244,
    eta_all_background_data <0.228282<0.23。                  (0.1)

第二项包含前两轮已保存的径向/幅度通道，不再重复加一次旧0.225039。
这里“所有背景数据”准确指b_-、b_+、m、g'在下述混合行公式中的替换，
**不指真实几何、外根、相位识别或生成中心已经替换**。

新估计没有重新求解密度、拟合场或减小原残差。它使用整个实际层势校正的出射矩：
先保留源列中准确的P3²因子并与259条原行组合，再控制完整连续系数。
源点积分面仍是真实非球内壁；比较球只用于提取同一场的连续系数，不是新物理墙。

相应驻定右端的背景转移也已作全行包围：

    ||Wfin^-1 Rhat(q_stat-q_stat_sharp)||inf <1.236e-8。        (0.2)

试设的1e-9右端分配未通过。这说明本估计尚不能满足该试设预算，不说明实际误差大于1e-9；
也不因(0.1)通过就接受Newton步。

**仍未完成：** S_stat(M_sharp)到保存数组hatS的连续/几何/表示误差，完整正/伴随反馈和右端反馈，
259维真实Schur逆、合法移动域非线性闭合及原平面波终端。当前完整外迹仍严格非零，无物理更新。

## 1. 同一个实际点和明确的中间算子

采用原无量纲变量y=kX。原固定k,d、源中心和

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu), v=1/10,
    c=u+i v, alpha=-1/(ab), A=1.0003, K=A/a, B=Ab/a

保持不变。a,b、u,z均取原完整整数区间；b-a=2pi是继承准确关系，不是本轮求根。
当前点P_*仍是第一批第9轮原无限算子定义的下降端点；内壁物理Legendre36幅度10^-6，
整个内迹零，整个外复迹非零。未选参数区间中点作为新物理解。

沿用同一个表示

    U=U_tilde-W,
    W=(D_Gamma+lambda S_Gamma)varphi,
    varphi=B_Gamma^-1 r_-, r_-=U_tilde|Gamma_-, lambda=1/(2a)。 (1.1)

U_tilde是S24/S22已经固定的有限表示加整个原入射，评价在真实P_*；不是第12轮192项生成场。
W是当前非球内壁上的整个出射校正，其未知密度和所有遗漏出射模式均保留。
本稿使用的父PDE证据保持给定作者候选状态，不登记独立审查。

令

    I f=Im_# f/v,
    P_u f=(Re_# f-(u/v)Im_# f)/alpha,
    b_j=U_r|Gamma_j, btilde_j=U_tilde,r|Gamma_j,
    F=c m, g=Hc m,
    Hc=alpha v+beta v(u_c-u)P3, u_c=1.545345,
    chi=S/(R_+-S R_+'), S=(w_+-w_+^-1)/2。                  (1.2)

#是系数Schwarz反射。W#的估计使用反射对称域，不将W#称为出射场。

M为真实混合算子，变量为两条实出射序列y,x和原三个实源增量，场

    V=q_dotlambda+Vscr[x+c y]。

幅度行沿用原完整等价行h_P=-P_u V_-/P_u b_-。dotu的phi3 P3特解仅是已证明的低出射坐标剪切。
输出包含整个内实性、全部正外相位和物理幅度；没有只保留两项低行。

[B2]的M_flat仅在这些行中以btilde_j替代b_j，真实根和m,g,g'不变。
现在在**同一真实外根**上定义

    m_sharp=I U_tilde(R_+(mu),mu),
    g_sharp=Hc m_sharp,
    e=m-m_sharp=-I W(R_+(mu),mu)。                           (1.3)

M_sharp在M_flat中进一步用m_sharp、g_sharp'代替m、g'。
所有实际几何、相位圈、源、Hc、chi完全不变，内行和幅度不在本步再次改变。

重要：一般P_u U_tilde|Gamma_+不为零，故U_tilde|Gamma_+不等于c m_sharp。
g_sharp只是(1.3)明确指定的代数中间量，不冒充U_tilde的新真实零壁残差。
M_sharp不被声称是某个新的物理导数，也不被认作旧771维数组；其用途是可靠误差分解。

## 2. 完整外行差及需要保留的源相消

置dtilde=P_u btilde_+，并令

    K_flat=(Hc I btilde_++chi g')/dtilde,
    K_sharp=(Hc I btilde_++chi g_sharp')/dtilde。

[B2]给出的完整外行是

    G=Hc I V-K P_u V+(K/alpha-beta vP3)m dotu。

直接相减，得到

    G_flat-G_sharp
      =-(chi/dtilde)(g'-g_sharp') (P_u V-m dotu/alpha)
        +(K_sharp/alpha-beta vP3)e dotu。                    (2.1)

源投影变化m dotu/alpha、原g'Dmu和其与m的乘积均在(2.1)中。
因为g-g_sharp=Hc e，角导数包含Hc'e和Hc e'，e'又包含W_r R_+'。
不能只微分W的显式角变量而删去外壁复合。

对同一btilde定义

    Q_b=I btilde_+-beta P3 P_u btilde_+,
    sigma=beta² v(u_c-u)/alpha。

则准确有

    K_sharp/alpha-beta vP3
       =sigma P3²+(Hc Q_b+chi g_sharp')/(alpha dtilde)。      (2.2)

辅助径向数据gamma_+=alpha+beta cP3满足Q_gamma=0。
(2.2)在取绝对值前保留相消；用|K_sharp/alpha|+|beta vP3|代替会显著放大源列。
本稿也不把Q_b直接置零，它含全部有限背景修正。

记T_reg=(Hc Q_b+chi g_sharp')/(alpha dtilde)。
对于原试探J=[I;-X]，仅第256列(0起算)有dotu=1；原有限权w_256=10^6。
其它列的源和高场支持仍按原X精确定义，不把该权当成允许物理源步10^6。

## 3. 同一个完整W的外圈值和角导数

[B2]已经证明1/5<=|zeta|<=1上的同一外相位分支

    w=B zeta(1+h(x(w))/b), R_+=b+h,
    ||h||A_9.92<=h0。

本稿直接复用；只对所用常数半径比较的极小扩大量检查域包含。
同一W在|r-b|<=delta=10^-4的A_9.92范数上界为M_W。
密度原界M_phi、面积4pi*A_s及内半径Rlo<=R_-<=Rb均读取准确父端点。

### 3.1 整个层势的完整梯度界

对于任一所用rho<1，沿用[B2]的真实源点y、复目标x=(b+h)q及正距离支s。
其严格上下界给

    Re(s²)>=D0>0, |s|>=smin, |exp(i s)|<=E_s,
    |x-y|_Herm<=L, |q|_Herm<=Q, |q·(x-y)|<=Lq。

对正号Helmholtz基本解G=exp(i s)/(4pi s)，直接微分得到

    |partial_ny G| <= E_s/(4pi) L(smin^-2+smin^-3),
    ||grad_x partial_ny G||
       <=E_s/(4pi){smin^-2+smin^-3
                     +L²(smin^-3+3smin^-4+3smin^-5)}。

加入lambda S后，定义

    M0=A_s M_phi E_s{L(smin^-2+smin^-3)+lambda/smin},
    M1=A_s M_phi E_s{smin^-2+smin^-3
             +L²(smin^-3+3smin^-4+3smin^-5)
             +lambda L(smin^-2+smin^-3)}。                  (3.1)

则|W|<=M0、||grad_x W||<=M1。它们包围全部层势，不是密度节点求积。
真正Helmholtz的每个径向核项均保留。

若Smin=(wmin-wmin^-1)/2，则在完整外图上

    |d_mu W(R_+(mu),mu)|
       <=M1{Q|R_+'|+(b+h0)Q/Smin}。                         (3.2)

这是对q_mu的准确控制：||q_mu||<=Q/Smin；不存在实极点除以sin(theta)的操作。
圈上min|w|>1是已验证前件。与系数Schwarz反射后的场相同的界一起给

    |e|<=M0/v,
    |g'-g_sharp'| <= |Hc'| M0/v+|Hc| M_mu/v。              (3.3)

单位相位圈上不强行用直接核延拓；使用继承的完整径向圆盘：

    M0(1)=M_W/(1-h0/delta),
    M_r(1)=M_W/[delta(1-h0/delta)^2],
    M_mu_fixed(1)=2M0(1)/[cw(1-wmin^-2)], cw=.001,
    M_mu(1)=M_mu_fixed(1)+M_r(1)|R_+'|。                     (3.4)

所有w-Cauchy圆盘均严格在已有A_9.92域内。最后的R_+'项仍保留。

### 3.2 有限背景中的Q_b

[S24]原raw保存U_tilde全部512项径向贡献的正主控t_n，它们采用w_ref=B+10^-6。
对较小wmax，准确使用

    E_out(rho)<=sum_(n=0)^511 t_n [wmax/(B_min+10^-6)]^n。

每个t_n的原证明显式含w_ref^n，故这个缩放是同一有限场的有效界，
不是对任意解析函数把全圈sup机械按n缩放。
另加原径向ODE控制的辅助位移和整个平面指数，得到E_btilde(rho)，于是

    |Q_b| <=(1/v+beta|P3| C_P)E_btilde,
    C_P=(1+|u|/v)/|alpha|。                                 (3.5)

dtilde的同域下界由[B2]继承。以(3.3)--(3.5)即可控制T_reg、
chi(g'-g_sharp')/dtilde及(2.1)的非多项式部分。所有259个原试探迹使用[B2]原完整界，不重新拟合。

## 4. 层势连续矩：控制源P3²项，而非粗乘小圈sup

(2.2)中的sigma P3² e是本通道的主要开销。其系数必须先和原行相乘，再取范数。
为有效包围e的低连续系数，本节直接提取同一个W的完整出射矩。

### 4.1 真实非球源面积分的准确系数

轴对称密度与实际非球面都关于原轴不变，实际法向仍指向外域。
Helmholtz加法定理[EXT1]在实r>Rb上给

    W(r,mu)=sum_(n>=0) c_n(r) P_n(mu),
    c_n(b)= i(2n+1) H_n(b)/(4pi)
       *int_Gamma {partial_nu[j_n(R)P_n(p·d)]
                         +lambda j_n(R)P_n(p·d)} varphi dS。 (4.1)

n=0的(-1)!!按1解释。这里c_n采用标准P_n系数，区别于试探空间的sqrt(n+1/2)P_n规范。
(4.1)首先由绝对收敛的Green展开和轴对称球谐投影得出；真实源点积分不被替换成辅助球积分。
没有计算这些积分的数值，也不声称已取得实际c_n的带符号区间；下述是它们的严格模上界。

[EXT2]的完整j_n级数给

    |j_n(R)| <=Rb^n/(2n+1)!! exp[Rb²/(2(2n+3))],
    |j_n'(R)| <=上述右端 *{n/Rlo+Rb/(2n+3)}。

对实径向面，|nu·p|<=1、||nu_tan||/R<=d1/Rlo²，且
|grad_S P_n|<=n(n+1)/2。因此令

    J_n=n/Rlo+Rb/(2n+3)+lambda+d1*n(n+1)/(2Rlo²),
    v_n(b)=i b^(n+1)H_n(b)/(2n-1)!!,
    t=Rb/b_min<.102，

得完整模式主控

    |c_n(b)|<= L_n
      := A_s M_phi/b_min *t^n exp[Rb²/(2(2n+3))]
                                |v_n(b)|_upper J_n。         (4.2)

因(2n+1)(2n-1)!!/(2n+1)!!=1，两个相反阶乘准确配对。
梯度界可由P_n'=sum_(j=n-1,n-3,..)(2j+1)P_j直接得到，不假设新几何正则性。

n<256时，以[B2]已经准确包围的v_n(b)/v_n(a)和|v_n(a)|<=exp(a)求|v_n(b)|。
n>=256时使用完整偶系数界和严格正的奇部上界：

    |v_n(b)|<=1+49/[2(511)(1-49/512)]+2^-192。

代码重新用完整j_n级数验证奇部起点及相邻比值<1/2，未将出射奇部写成0。
因此L_n的全部n>=256尾由一个常数乘t^n(a2 n²+a1 n+a0)控制，
其零、一、二次无穷几何和全部准确求出。向外舍入后的极小尾仍严格正。

### 4.2 比较圆上的准确正负Laurent系数

取明确有理数B0逼近原B，程序验证|B-B0|<10^-23；这只选一个计算比较圆，不选择新物理参数。
令

    W0(zeta)=W(b,x(B0 zeta)), x(w)=(w+w^-1)/2。

a_j=binom(2j,j)/4^j，Legendre完整生成式[EXT3]给

    |[zeta^k]W0|
      <= B0^k sum_(n>=|k|, n-k even) L_n a_((n-k)/2) a_((n+k)/2)。 (4.3)

**(4.3)没有假定只用实密度的粗界就能让Legendre级数在B0圈绝对收敛。**
正确顺序是：先在|w|=2上提取系数，那里2Rb/b<1且完整加法级数绝对收敛；
再用继承的W在A_9.92中的完整解析性，把同一Laurent系数识别到B0圈。
高n仍在(4.3)完整求和中，B0^k只与固定输出k有关，不能改为B0^n。

对k=-5,...,24，代码计算n<256部分并加上整个n>=256尾，得到30个连续系数模上界。
例如

    |[zeta^-5]W0| <2.418e-26,
    |[zeta^8]W0|  <9.141e-17,
    |[zeta^9]W0|  <7.023e-17。                               (4.4)

这些不是点值，亦不是以有限n近似替代完整物理W。
其余测试频率用原完整||W0||L2<=M_W，不把k>24的贡献删除。

### 4.3 从比较圆回到真正外根，所有输出移动均付费

真输出满足w=K zeta R_+(x(w))；w0=B0 zeta。沿两点间解析路径，

    delta_w <=rho(B_max*h0/b_min+|B-B0|),
    delta_mu <=(1+wmin^-2)delta_w/2,
    |W(R_+,mu)-W(b,x(B0 zeta))|
         <=h0*M_r+delta_mu*M_mu_fixed=:E_transfer(rho)。     (4.5)

小圈的M_mu_fixed来自(3.1)梯度，单位圈来自(3.4)。连接路径均在已经有余量的域内；
没有把真外根替换成球形外墙。

P0=P3(x(B0 zeta))，则

    |P3(mu)-P0|<=((15 Xmax²+3)/2)delta_mu=:delta_P,
    |P3(mu)^2-P0²|<=delta_P(2|P0|+delta_P)。                 (4.6)

于是P3² e与-P0² I W0之间的整个误差不超过

    |P0|² E_transfer/v+delta_P(2|P0|+delta_P)M0/v。            (4.7)

(4.5)--(4.7)在数值门里实际支付；不把比较圆和真实相位圈认作同一个圈。

## 5. 全部259行的中心接受量

令p_i的次数1,...,258是[B2]已经以准确整数计算出的外预条件测试系数，
对应Wfin^-1 Rhat[I,-Y]；不是单位圈节点规则的无限延伸。
P0²是准确有限Laurent多项式。先形成

    q_(i,k)=sum_j p_(i,k+j) [zeta^j]P0²,
    k=-5,...,264。                                          (5.1)

所有(5.1)点积先准确有理求和，再取绝对值。原始输出用共分母整数数组保存全部系数，
不以小数截断或若干测试节点代替。

以M_k表示(4.3)的上界，源主项的第i行预算是

    E_src,i=10^6 |sigma| [sum_(k=-5)^24 |q_(i,k)| M_k/v
                  +sqrt(sum_(k>=25)|q_(i,k)|²) M_W/v]。       (5.2)

负频k=-5,...,-1完整保留。这里10^6来自唯一dotu低列的原有限权，不改变原源。

对(2.1)的其余部分，结合(3.3)、(3.5)和(4.7)，在每个[B2]合法rho上建立

    E_reg(rho)
     = |chi(g'-g_sharp')/dtilde| Tsum(rho)
       +10^6 |T_reg| M0(rho)/v
       +10^6 |sigma|[(4.7)的右端]。                         (5.3)

Tsum仍包含全部259个原试探及m dotu/alpha；没有删去高反馈列。
前18个连续输出系数分别用min_rho rho^-m E_reg(rho)，
第19至258阶用整个剩余测试函数的L2范数乘E_reg(1)。因此

    E_new,i=E_src,i
       +sum_(m=1)^18 |p_(i,m)| min_rho rho^-m E_reg(rho)
       +sqrt(sum_(m=19)^258 |p_(i,m)|²) E_reg(1)。             (5.4)

每个候选rho都是此前独立合法的连续积分圈；min只选择较好的上界。
没有把某18个系数通过解释为原全部方程通过。

对全部259行，向外512位有理验算得到

    max_i E_new,i
       <=0.003243312355581661701508983788... <0.003244。        (5.5)

最大行163(0起算)的分解为

    source polynomial + full moments   <0.002607431045,
    remaining low continuous outputs  <0.000145461926,
    remaining complete L2 test         <0.000490419386。

和[B2]同一行已保存的径向/幅度误差相加后再对所有行取最大，得到

    ||Wfin^-1 Rhat [S_stat(M)-S_stat(M_sharp)] Wfin||inf
      <=0.22828140621072508898147566099... <0.228282<0.23。    (5.6)

这里S_stat(M)=[I,-Y]M[I;-X]。旧0.225039是(5.6)的组成部分，不再单独重复计入总门。

### 定理5.1（本轮接受的范围）

在所列继承作者PDE前件下，(5.5)--(5.6)适用于原同一个真实点、所有原有限行和试探。
它们包含内外径向背景、物理幅度分母、外m/g'及离零源乘积的替换；
不包含真实几何/外根到有限生成中心、另一有限场表示或连续求积到旧数组的误差。

## 6. 完整高块与驻定右端

### 6.1 非有限试探的高块转移

对任意原n>=128高输入，source=0，M_sharp-M_flat的新增项只有

    -(chi/dtilde)(g_sharp'-g') P_u V_+。

本节使用原全高迹算子，而不拿256项试探支持覆盖任意高载荷。
同一p=0权8范数下，本轮重新由原Abel高迹证书计算

    ||P_u V_+||L2 <=0.315830770 ||(y,x)||8。

出射虚部的原严格正界保留。得到

    ||D_sharp-D_flat||8 <2.379e-12,
    ||D_flat^-1|| ||D_sharp-D_flat||8 <5.309e-11。

由[B2]的完整D_flat逆和准确Neumann级数，

    ||D_sharp^-1||8
       <22.318173966955287067 <22.319。                       (6.1)

这只是M_sharp的完整高块逆，不是259维Schur、全DF或同宽非线性逆；没有改变角宽度。

### 6.2 右端不是自动一起通过

取原x_f并按零延拓保留其全部128..255高支持。令

    f=(0,-pi_>=1 g,0), f_sharp=(0,-pi_>=1 g_sharp,0), E=[I,-Y],
    q_stat=E f-E M[0;x_f],
    q_stat_sharp=E f_sharp-E M_sharp[0;x_f]。

则准确有

    q_stat-q_stat_sharp
       =E(f-f_sharp)-E(M-M_sharp)[0;x_f]。                   (6.2)

f_sharp仍仅是账目中的代数中间右端，不将它认作U_tilde精确满足内边界之后的物理残差。
原x_f的SHA重新与原有限证书绑定；本稿不重新解高右端。

第一项是同一个Hc I W。Hc的常数部分和P3部分用(4.3)及全部有限行组合，
比较圈误差按(4.5)--(4.6)完整加回。第二项的内实性/幅度使用[B1]全模式迹界，
外项使用全部x_f系数和各圈的完整径向/零阶商差。
得到

    ||Wfin^-1 Rhat(q_stat-q_stat_sharp)||inf
       <=1.2353343749815481433e-8 <1.236e-8。                (6.3)

其中最大行的算子作用于x_f部分仅有约5.35e-20；主要上界来自真实相位右端的背景替换。
尝试的1e-9右端分配未满足。raw保留rhs_trial_allocation=1e-9及rhs_trial_allocation_met=false。
不改变门限来声称它已通过，也不由一个过宽上界推断真实差必须超过1e-9。
(6.3)不是原高反馈sD^-1r_f的界，更不是Newton修正范数。

## 7. 实际未闭合义务和研究断点

原完整关系仍是

    r=C-DX, s=B-YD,
    S=S_stat(M)-sD^-1r,
    f_eff=q_stat-sD^-1(f_H-Dx_f)。                            (7.1)

现在总中心估计可以使用

    eta_center <=0.228282
      +||Wfin^-1 Rhat[S_stat(M_sharp)-hatS] Wfin||inf。        (7.2)

后项尚未认证，且M_sharp没有被命名为旧771维数组。它仍评价在原实际点和真外根，
U_tilde也仍是S24/S22的完整有限背景表示，不是旧192项生成场。
剩余几何/源区间到生成中心、真实外根/相位坐标、连续有限段和幅度积分、有限表示身份，以及(7.1)的
完整正/伴随与右端反馈，都必须继续实际包围。

新信息是：全部依赖真正W的背景数据替换已有明确矩阵预算；其连续低矩不会被粗小圈sup放大。
右端上界的主导来源也已辨明。后续应针对仍未识别的有限表示/真实根及完整反馈进行连续验收，
而非继续单独优化本稿已足够小的矩阵通道或重新认证旧有限数组逆。

即便线性门随后通过，还须合法移动域的联合非线性收敛及原辅助成分消失的纯平面波出口。
V_M-E e_M-(DE)[h]r_M、g'Dmu、(Dw)g、原源—几何混合与DB/DQ仍保留。
没有把临界L2整球当成已证的光滑几何同宽IFT球；当前点不是F=0，无新实际源区间。

## 8. 执行、复算和导出事实

主程序核对13项准确输入，使用标准库Fraction、512位向外开方/初等界和完整级数尾。
没有运行旧求根、旧密度/场拟合、旧预测器、旧二阶主程序、RH、独立代理或GitHub写操作。
计算的是层势矩模上界，不是实际未知密度的矩值；没有求新的PDE节点或生成新的Schur矩阵。

69项必需严格比较通过；445项有限精确回归检查源恒等式、含负频卷积、阶乘配对、几何和以及右端差。
一般PDE/全尾结论依靠上面的证明，有限回归不替代它们。
最终两份JSON及对应stdout/stderr在两个目录重算并逐字节一致。试设右端门的未通过记录另存development。

增量遵守WEB_GIT_PAYLOAD_V1。前两轮尚未读取发布回执，因此五个真正直接依赖原件按原字节附带；
不嵌套旧ZIP、不重建发布器、不更改旧证据。更早已发布证据按固定提交/路径/hash引用。
仅导出不代表远端已发布，发布仍归已授权本地唯一发布者。

```text
COMPLETE_ZERO_ORDER_AND_MOVING_OUTPUT_CHANNEL=LT_0_003244
COMBINED_BACKGROUND_DATA_CENTER_CHANNEL=LT_0_228282
FULL_BACKGROUND_SHADOW_HIGH_INVERSE=LT_22_319
STATIONARY_RHS_BACKGROUND_CHANNEL=ENCLOSED_LT_1_236E_MINUS_8
TRIAL_RHS_ALLOCATION_1E_MINUS_9=NOT_MET_BY_THIS_BOUND
FULL_ETA_CENTER=NOT_CERTIFIED
FULL_ETA_FEEDBACK=NOT_CERTIFIED
PHYSICAL_SCHUR_AND_FULL_DF_INVERSE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=3/20
WEB_SESSION_STATE=CONTINUE
```

完整外部来源、固定输入身份、实际复算命令和范围分别见SOURCES.md、INPUT_FILES.json、README_REPLAY.md。
