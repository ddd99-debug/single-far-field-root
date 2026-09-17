# GOAL20B / full_amplitude_feedback_v001
# 第13轮：原物理幅度在完整高空间上的对偶残差与反馈系数

成稿日期：2026-09-17。Campaign 日期和原计数不变。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=13/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/outer_table_machine_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_TERMINAL=UNRESOLVED
```

## 0. 新增层级：由固定试探转向真正的无限高输入，但尚未关闭全部反馈

第12轮已经在原实际端点证明259维驻定中心可逆，剩余的第一义务是完整反馈，不再是中心节点精度。
第10轮的幅度证书只作用于既有有限支持的J和x_f；它没有控制任意高输入在反馈中的幅度作用。
第一批第19轮已经定性说明该幅度高模序列可和。本轮不是重新宣称首次有界，而是把它定量化、接回真实物理背景，
并保留原Y的幅度行与完整D，实际取得该对偶残差的一行。

对原全部n>=128的两条实出射序列，记

    X_H = { (y,x): y,x in real l2, n>=128 },
    ||(y,x)||_8=max(||y||_2/8,||x||_2),
    ||(ell_y,ell_x)||_(8,*)=8||ell_y||_2+||ell_x||_2。

在以下明确的继承作者前件下，本轮证明并向外计算：

    ||a_phys|X_H||_(8,*) < 2.825e-6，
    ||s_amp||_(8,*) < 3.002e-6，
    s_amp = a_phys|X_H - Y_amp D_phys。                         (0.1)

Y_amp D_phys没有删除。它的完整贡献上界为1.7760314617017997888...e-7。
令Rpre=Pnu^-1 Wfin^-1 Rhat，则原259条预条件行中的幅度输出分量满足

    ||Rpre e_amp s_amp||_(X_H -> linf) < 1.066e-6，             (0.2)
    ||Rpre e_amp s_amp D^-1 r Wfin||_inf
                   <= g_amp ||r Wfin||_(linf -> Y_H)，
    g_amp=2.37741724360784133547...e-5 < 2.378e-5。              (0.3)

右端同样有 ||Rpre e_amp s_amp D^-1 r_f|| <= g_amp ||r_f||_YH。
**(0.3)中的正残差范数没有在本轮被认证。g_amp是反馈系数，不是已完成的反馈误差。**
不能将2.378e-5直接加到旧0.45759后宣布总门通过。

新工作同时包含：256项以后全部幅度模态的连续正交估计、从比较幅度到实际幅度的完整高空间转移、
原Y_amp的全部系数，以及同一个实际D的两通道连续响应。它不是重复Gaussian节点或只计算一个尾的显示数。

仍未完成：完整正残差r、相位输出部分的有效伴随残差、完整右端反馈、S_phys逆及非线性闭合。
P_*没有更新，整个外迹仍非零；原平面波终点未解。全部父PDE结论继续是继承作者前件，不是独立审查通过。

## 1. 原物理对象、比较对象与幅度行的准确含义

仍采用r=k|X|、mu=d·X/|X|，原k,d、源中心不变。源为

    a_inc+(u_*+i/10)b_inc+z_* exp(i r mu)。

原实际内壁R_*=a+kappa_*，比较内壁R_g=a+kappa_g；kappa_g为原512项准确保存多项式。
比较源u_g,z_g也是原保存小数。a、alpha=-1/(ab)等始终是原准确常数，不替换成文件头舍入值。

固定A=1.0003、v=1/10，规范单模是

    psi_n(r,mu)=A^-n sqrt(n+1/2) H_n(r)/H_n(a) P_n(mu)。        (1.1)

H_n是第一类球Hankel。对X_H中的实系数，V_*=Vscr[x+(u_*+iv)y]，V_g=Vscr[x+(u_g+iv)y]。
高输入本来没有三个有限源增量；它们仍完整保留在C、r、原有限Schur和后续非线性系统里。

令

    P_j f=(Re_# f-(u_j/v)Im_# f)/alpha，
    d_*=P_* U_r(R_*,mu)，d_g=P_g (B_g)_r(R_g,mu)。

U是真实总场，B_g是原192项比较背景。#始终先按物理函数的系数定义，再解析延拓。
原混合系统选定的幅度行是

    a_j(y,x)=(73/2) int_(-1)^1 P36(mu) [-P_j V_j(R_j,mu)/d_j(mu)] dmu。 (1.2)

它是物理Legendre36条件的既有代数延伸；当完整内实性方程成立时，-P_jV_j/d_j恢复实壁速度。
**任意X_H输入不自动是合法的物理形状导数。** 本稿估计的是原混合线性系统的这一行，不添加这种假设。

从[ B1, B4, B5, B10 ]复用：整个真实内校正W、完整表示差Delta、源／几何差，以及比较幅度分母。
具体身份为

    U=U512-W=B_lambda*-(W-Delta)。                            (1.3)

所有W和Delta对本行的贡献在第4节支付。未知物理出射尾不因B_g有限而消失。
原有限权Wfin=diag(8I128,I128,10^6,100,10)，e_amp=e_258，均用0起算索引。

## 2. 比较幅度的完整高模尾：先利用正交，不将Pn当作独立大因子

### 2.1 原有比较解析域

[B10]对显式比较对象已证明，在sigma=11/10的整个填充椭圆上

    delta_sigma=sum |kappa_g,n| sigma^n <.000515962，
    Rlo_sigma=a_lo-delta_sigma>0，
    |d_g| >= d_sigma >4.5219。                               (2.1)

这里只复用该域，不扩展原未知kappa_*。全部源和背景的正确分母在父证书中保留。
球Hankel准确有限式及实a处正平方和给

    v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!，|v_n(a)|>=1，
    |v_n(a+h)/v_n(a)| <= V_sigma
       :=1+exp(a_hi)(exp(2delta_sigma)-1)。                    (2.2)

同一界适用于独立的Schwarz伙伴。它来自完整有限式加全部径向Taylor和，不把出射相位设为零。[EXT1]

### 2.2 依赖n的径向乘子同样可以使用Legendre正交

令q_n^R(r)=Re_#[H_n(r)/H_n(a)]，先在物理r定义后解析延拓。
把x列中的实部贡献记为

    A_n^R=-(73/(2alpha)) A^-n sqrt(n+1/2)
           int P_n(mu) F_n(mu) dmu，
    F_n=P36(mu) q_n^R(R_g(mu))/d_g(mu)。                      (2.3)

F_n虽依赖n，但每个F_n都在同一个E_sigma中全纯，并有

    |F_n| <= M_n
       := sigma^36 (a_hi/Rlo_sigma)^(n+1) V_sigma/d_sigma。   (2.4)

以F_n的Chebyshev多项式截到次数n-1，完整一致尾界是

    ||F_n-p_(n-1)||C0 <=2M_n sigma^-n/(1-sigma^-1)。           (2.5)

所有次数低于n的多项式与P_n正交，且

    int |P_n| <=2/sqrt(2n+1)，
    sqrt(n+1/2)/sqrt(2n+1)=1/sqrt2。

故(2.3)--(2.5)严格推出，对所有n>=1，

    |A_n^R| <= C_A tau^n，
    C_A=73sqrt2 sigma^36 (a_hi/Rlo_sigma)V_sigma
                    /[|alpha|_lo d_sigma(1-sigma^-1)]，
    tau=a_hi/(A Rlo_sigma sigma)<1。                         (2.6)

本轮tau约0.90948406。这里没有把|P_n|<=sigma^n再乘到M_n上，否则会失去需要的正交衰减。
(2.5)已包含所有未保留Chebyshev系数，(2.6)不由有限测试外推。[EXT2]

因此整个n>=256实部尾满足

    ||(A_n^R)_(n>=256)||_2
                    <= C_A tau^256/sqrt(1-tau^2)。           (2.7)

### 2.3 真正出射虚部的独立完整正上界

需要保留的投影式在实mu、实r上准确为

    P_j Vscr[x+(u_j+iv)y]
     =alpha^-1[(psi_R-u_j psi_I/v)x
                       -(u_j^2+v^2)psi_I y/v]。              (2.8)

不将psi_I置零。记统一实径向管Rlo<=r<=Rb覆盖R_*、R_g及其连线，N>=128。
完整j_n幂级数和|H_n(a)|>= (2n-1)!! a^(-n-1)给

    |Im[H_n(r)/H_n(a)]|
      <= |j_n(r)|/|H_n(a)|
           +|H_n(r)/H_n(a)| |j_n(a)|/|H_n(a)|。               (2.9)

这是实径向点上的准确比值恒等式的模界，不用于复点普通取虚部。
令D_n=(2n-1)!!(2n+1)!!，并定义

    t1=a_hi Rb/A， t2=a_hi^3/(A Rlo)，
    c1=a_hi exp[Rb^2/(2(2N+3))]，
    c2=a_hi(a_hi/Rlo)V0 exp[a_hi^2/(2(2N+3))]，
    I_n^+ =sqrt(n+1/2)(c1 t1^n+c2 t2^n)/D_n。

这里V0使用第3节同一整个实管的完整径向界。由(2.9)、|Pn(mu)|<=1，有|psi_I,n|<=I_n^+。
对所有n>=N，其相邻主控比至多

    rho_I=sqrt[(2N+3)/(2N+1)] max(t1,t2)/[(2N+1)(2N+3)]<1。

因此作为l2到C0的算子，整个虚部尾有

    J_I(N)=I_N^+/sqrt(1-rho_I^2)>0。                         (2.10)

两个阶乘、两个完整指数界及严格正尾在raw中保留。没有指数小量舍为零后再放大的操作。

将(2.10)用于n>=256，以比较实分母d_g,real>9.6245得到尾的其余部分

    Tx,I =73 |u_g| J_I(256)/(v |alpha|_lo d_g,real)，
    Ty   =73 (u_g^2+v^2) J_I(256)/(v |alpha|_lo d_g,real)。   (2.11)

### 2.4 已有有限部分与整个剩余尾共同组成对偶范数

[B10]已经保存每个n=128,...,255的准确连续y、x幅度区间。本轮逐个读取原区间，不重算Gaussian节点。
令fy、fx为这些原系数绝对上界的平方和平方根。由于支持互不相交，完整比较高幅度满足

    ||a_g|X_H||_(8,*)
       <=8 sqrt(fy^2+Ty^2)
          +sqrt(fx^2+[C_A tau^256/sqrt(1-tau^2)+Tx,I]^2)
       <=2.61546215182023570695...e-6。                        (2.12)

原界中128项有限系数的全部端点，以及所有n>=256的整个尾，均可由本轮raw恢复。
256只是新估计与旧已验证有限系数的接口；物理高块仍从128开始，未将其后的未知量补零。

## 3. 所有高输入在真实内壁上的值和径向导数：不套有限试探界

令d为[B5]覆盖两张实内壁的完整高度界，Rlo=a_lo-d、Rb=a_hi+d，

    t=a_hi/(A Rlo)<1，
    V0=1+exp(a_hi)(exp(2d)-1)，V1=2exp(a_hi+2d)。

由(2.2)的完整径向有限式，对每个n>=128以及实mu，

    |psi_n| <= (a_hi/Rlo) t^n sqrt(n+1/2)V0，
    |partial_r psi_n|
       <=(a_hi/Rlo)t^n sqrt(n+1/2)[V1+(n+1)V0/Rlo]。          (3.1)

令S_j=sum_(n>=128)n^j t^(2n)。本轮对j=0,1,2,3使用准确有理闭式：
若z=t^2，e0=1/(1-z)、e1=z/(1-z)^2、e2=z(1+z)/(1-z)^3、e3=z(1+4z+z^2)/(1-z)^4，则

    S_j=z^128 sum_(l=0)^j binom(j,l)128^(j-l)e_l。

全部无穷和在这里准确求出。由逐点Cauchy--Schwarz及Minkowski，

    T0=(a_hi/Rlo)V0 sqrt(S1+S0/2)，
    T1=(a_hi/Rlo){V1 sqrt(S1+S0/2)
                +(V0/Rlo)sqrt(S3+(5/2)S2+2S1+S0/2)}。        (3.2)

它们分别控制完整Vscr: l2->C0和partial_r Vscr: l2->C0，
不是把原J的0..255支持当成任意高输入。当前T0<1802.214、T1<11321260。
这些值只用于连续泛函比较，不是物理残差或几何步。
(3.1)的几何率严格小于1，保证从有限序列到整个l2的统一延拓；不需假定临界l2整球都对应合法非线性几何。

## 4. 比较幅度到原物理幅度的完整高空间转移

已知实际几何差eps>=||R_*-R_g||C0来自[B5]的完整无限尾证据。
B_g与U的径向背景差不只是一份有限背景差。由(1.3)及此前源／几何比较，整个真实分母差满足

    |d_*-d_g| <= dd
      := Cp (||W_r||+||Delta_r||)+dd_geometry_source，
    Cp=(1+max(|u_*|,|u_g|)/v)/|alpha|_lo。                    (4.1)

[B1]的完整W_r、[B4]的Delta_r和[B5]的dd_geometry_source分别独立保留；新raw给dd<2.984e-11。
实际d_*下界采用[B1]真实值，不把比较B_g改称U。

令N_*=P_*V_*(R_*)、N_g=P_gV_g(R_g)。对任意||(y,x)||8<=1，由准确(2.8)、第3节和(2.10)，

    ||N_*-N_g||C0 <= DN
      :=|alpha|_lo^-1{eps T1
          +[|u_*|+|u_g|+8(u_*^2+u_g^2+2v^2)]J_I(128)/v}，
    ||N_g||C0 <= NG
      :=|alpha|_lo^-1{T0+[|u_g|+8(u_g^2+v^2)]J_I(128)/v}。   (4.2)

源基点的变化没有省略。由于x+(u+iv)y与P_u共同变化，实模式的y投影准确消去，
源差只在(2.8)的完整出射虚部系数中出现。此处不把Re/Im当作独立任意入射。

用分式差恒等式及物理Legendre36泛函的C0范数上界73，得

    ||a_*-a_g||_(8,*)
       <=73{DN/d_phys +NG dd/(d_phys d_g,real)}
       <=2.08927920761268700025...e-7。                        (4.3)

(4.3)是对整个原X_H的算子估计，不是再次作用于固定259条J。结合(2.12)，

    ||a_*|X_H||_(8,*) <=2.82439007258150440698...e-6。         (4.4)

原真实无限校正、表示差、源与几何差均进入(4.1)--(4.3)。没有把比较几何的E_1.1扩给原实际几何。

## 5. 原Y幅度行与完整D的复合项必须保留

原Y文件以256x259列数组保存。本轮准确取其第258列，视为Y的幅度输出行，
高输出支持为内相位128..255、外相位131..258；其外部零延拓只是原有限Y的定义。
绝不是把D或B的其余高模设为零。

[S19]对**同一个实际物理端点、同一个原X_H范数**已给完整两通道响应

    ||(M_phys)_inner,H|| <= Mi=25264.7968669805625...，
    ||(M_phys)_outer,H|| <= Mo=5787.43139043215179...。         (5.1)

这是输出未按8除的各自L2界；本轮按各自通道使用，不再重复引入或漏掉权8。
它们包含真实外根与离零移动项。高源输入本来为0，原有限源列没有被删去。

从原Y的准确有理字节取两段l2范数yi、yo，投影不能增加L2范数，故

    ||Y_amp D_phys||_(8,*) <= yi Mi+yo Mo
        <=1.77603146170179978887...e-7。                      (5.2)

这里没有用有限高矩阵A_high替代D_phys，也没有把旧有限高逆1.874搬进来。
因此原伴随残差s_dual=B-YD的准确幅度行

    s_amp = e_amp^T s_dual = a_*|X_H-Y_amp D_phys

满足

    ||s_amp||_(8,*) <=3.00199321875168438586...e-6。            (5.3)

该行的定量连续验收覆盖所有n>=128输入。其余258条相位输出行并未由(5.3)自动得到小残差。

## 6. 原全部259个预条件输出中的幅度反馈分量

令e=e_258，Pi=I-ee^T（仅作用于259维低输出），Rpre=Pnu^-1 Wfin^-1 Rhat。
原s_dual有准确分解

    s_dual=Pi s_dual+e s_amp，
    Rpre s_dual=Rpre Pi s_dual+(Rpre e)s_amp。                (6.1)

先分输出，再作原Rhat；没有把Rhat与投影交换。
由[B9]同一个实际nu的逐行包含|nu_i|<=n_i及1-n_256>0，置

    a_i=|Rhat_(i,258)|/w_i，
    u_i=a_i+n_i a_256/(1-n_256)。                            (6.2)

全部a_i从原Rhat准确读取，并与[B10]原幅度列身份核对。因此|Rpre e|_i<=u_i。
准确Pnu未知列没有选中点，原dotu没有删除。对所有259个输出，

    ||(Rpre e)s_amp||_(X_H->linf)
       <=max_i u_i ||s_amp||_(8,*)
       <=1.06524654700593302960...e-6。                        (6.3)

该幅度分量的最大行是258，而旧驻定中心总预算最大行是163，两者不混同。

原高块逆仍为[S17]的同一D_phys，||D^-1||8<22.318。原始证书的字节同时与[S19]使用的高块证书绑定。
于是对完整真实正残差r=C-DX，有

    F_amp := Rpre e s_amp D^-1 r Wfin，
    ||F_amp||inf <=g_amp R，
    R=||r Wfin||_(linf->Y_H)，
    g_amp=22.318 max_i u_i ||s_amp||_(8,*)
         <=2.37741724360784133547...e-5。                      (6.4)

对r_f=f_H-Dx_f，同样有||Rpre e s_amp D^-1 r_f||<=g_amp||r_f||YH。
(6.4)作用于真正的完整D^-1，因而没有因其产生新的高频而丢掉幅度项。

### 定理6.1（本轮接受的完整作用域）

在INPUT_FILES和SOURCES所列继承作者前件下，(4.4)、(5.3)、(6.3)--(6.4)对原实际P_*、原归一化和原Y/Rhat成立。
它们给出了完整伴随反馈中幅度输出分量的连续控制，不限于原有限J或原有限高壳层。
一般证明是第2--6节；新计算仅把准确原数据送入这些全模式公式。

**未声称：** R或||r_f||已取得本轮数值证书，全部相位伴随残差已验，或总反馈已小于第12轮的剩余预算。
本轮不能给完整S_phys或DF盖可逆章。

## 7. 现在的总接受门，以及本轮不能被误加的小量

第12轮的已验驻定中心缺陷eta_stat保持原准确数

    eta_stat=0.457592696856038889208767082738...，
    1-eta_stat=0.542407303143961110791232917262...。

本轮没有改变或重新求该中心逆。完整反馈应按(6.1)写成

    eta_feedback <= eta_phase_feedback+g_amp R，
    eta_phase_feedback >=||Rpre Pi s_dual D^-1 r Wfin||。

下一充分门是

    eta_stat+eta_phase_feedback+g_amp R<1。                    (7.1)

**g_amp是乘R的系数，不是已经可直接相加的常数反馈。**
也不把这里的幅度通道和第10轮固定试探的幅度中心评价通道重复相加：它们分别位于S_stat与s_dual D^-1 r。

相位高反馈和完整r、r_f仍是主要未完成的接受量。第18轮保存壳层可用于诊断选取计算方法，
但有限机器壳层的范数或矩阵积不代替连续真实全高反馈。本轮初步浮点壳层探测只用于选择工作，未用于接受。

当前没有新精确混合源零、物理继续区间、纯平面波双零壁或全类别唯一性候选。
合法移动域中的联合非线性闭合仍在完整线性验收之后；保留c_fin、(DE)r、g'Dmu、(Dw)g、DB/DQ及原源约束。

## 8. 实际计算与可恢复范围

新程序只读原字节，不导入任何旧研究main，不调用Gaussian节点、旧FFT、背景/密度拟合或旧矩阵求逆。
使用标准库Fraction、完整正幂级数余项、512位向外平方根/上舍入。所有输入原区间保持，不因工作精度而缩窄。

输出保留：128组原比较高幅度复核区间、完整n>=256尾，n>=128的全部值/径向几何和及严格正出射奇部，
完整真实背景／源／几何转移分项，原256项Y_amp，259行Rpre幅度系数和反馈系数。
不是只给一个汇总常数；更不是伪造未知物理密度矩或完整Schur条目。

本轮22项列明的严格比较及800项有限精确代数回归通过；回归只检查公式实现，不代替一般PDE证明。
两个最终程序各在两个目录重新执行，完整数值JSON与标准/错误输出逐字节核对，详见REPLAY.json。
早期一次合并重放中断，没有产出第二份完整接受结果，不作为最终证据。最终成对运行中，第二次接受程序已完成且退出码已保存；其后的回归遇到执行窗口边界，另以前台调用完成并记录退出码。不是两次不间断整包装运行。
初次源区间格式解析不兼容在数值接受前退出，修复只支持两种原准确端点编码，未改变输入或数学门限。

所有检查都是作者自检，不是独立审查。无GitHub写入、发布工程或本地RH操作。
每份未回读前件按原字节携带；已恢复旧文件按固定提交引用；不嵌套任何旧ZIP。

```text
COMPLETE_PHYSICAL_HIGH_AMPLITUDE_ROW=BOUNDED_LT_2_825E_MINUS_6
COMPLETE_AMPLITUDE_ADJOINT_RESIDUAL_ROW=BOUNDED_LT_3_002E_MINUS_6
AMPLITUDE_COMPONENT_OF_PRECONDITIONED_DUAL=LT_1_066E_MINUS_6
AMPLITUDE_FEEDBACK_GAIN_MULTIPLYING_FULL_PRIMAL_NORM=LT_2_378E_MINUS_5
FULL_PRIMAL_AND_HIGH_RHS_NORMS=NOT_CERTIFIED
FULL_PHASE_FEEDBACK_ACCEPTANCE=NOT_CERTIFIED
COMPLETE_HIGH_FEEDBACK=NOT_CERTIFIED
FULL_PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=13/20
WEB_SESSION_STATE=CONTINUE
```
