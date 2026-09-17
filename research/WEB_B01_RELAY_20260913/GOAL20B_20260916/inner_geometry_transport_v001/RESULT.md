# GOAL20B / inner_geometry_transport_v001
# 第5轮：完整内几何／源到保存中心的连续行转移及192项背景的精确投影根

日期：2026-09-16。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=5/20
TOTAL_RESEARCH_REPLIES=20
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
DIRECT_PREDECESSOR=GOAL20B_20260916/representation_bridge_v001
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 这次实际关闭了什么

第4轮已经把当前512项背景到旧192项系数的表示差完整识别，并将此前所有背景／表示中心通道
合并到0.228288以内。它仍未将真实几何、源、外根或连续系数变成旧离散数组。
本稿不重算该表示桥、不求旧根、不拟合新场。新增的是两个准确指定的结果：

1. 在原192项背景表示上，内实性和物理幅度两类行从真实内壁、真实源参数，转移到保存的512项
   几何中心及保存源参数；相位圈随几何变化，源投影及实出射基中的c也变化，均完整计入。
   对全部259条原驻定行及其全部试探，新的预条件中心误差小于0.003180。
   逐行加入前4轮预算后，总已知中心通道小于0.232。
2. 在相同准确a,b、球函数规范和旧192项系数上，构造保存源参数下的一个完整A_9.92投影根h_g。
   它与原真场的真外根h_*相距小于2e-12，具有实际验证过的完整收缩定义。
   这给旧生成器拟求外根的一个明确连续对象，不再把几个舍入节点当成其存在证明。

**没有完成：** 第2项不是复外迹零，也没有把B192的整个内迹变成零。
第1项只变动内实性和幅度行；外部行仍保持第4轮的实际几何、源和真根。
整个外根转移对Schur的作用、保存节点／球函数／Gauss-Fourier规则到连续算子的误差、全部反馈及
完整物理Schur仍未验收。当前物理点P_*未更新，原完整外迹仍严格非零。

本稿不是用一个新定性的局部图重述旧结果；第1项实际支付当前259维接受量的一个原欠项，
第2项给原192系数、保存源和明确半径的完整投影根，但不将这张实投影壁作为新的物理零壁。

## 1. 固定对象和比较中心：不把旧小数当成新精确解

保留同一个固定k,d、源中心、无量纲r=k|X|及mu=d·X/|X|。原源为

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu), v=1/10。

P_*仍是第一批第9轮的原无限算子定义端点；其真实内半径R_*=a+kappa_*，外半径b+h_*，
内迹精确零、外复迹严格非零。a、b=a+2pi、alpha=-1/(ab)、beta采用原准确对象及其保存区间。

旧文件generator_input.txt有7个标量以及512个kappa_g系数。令u_g、z_g为其中的准确十进制源小数，
本稿定义比较内壁

    R_g(mu)=a+sum_(n=0)^511 kappa_g,n P_n(mu)。                 (1.1)

**(1.1)中的a仍是原准确a，不是文件头的舍入a_g。** 同样，本稿不改变原准确alpha、beta、b。
旧代码还使用舍入常数和有限径向Taylor表示；这些数值实现误差仍归入未来的连续数组验收。
本稿没有宣称generator_input每个小数就是原物理端点。

令c=u+iv。旧192项背景的准确连续定义为

    B_lambda=phi0+c phi3 P3+z exp(i r mu)
                  +sum_(n=0)^191(s_n0+c s_n1+z s_n2) psi_n,
    psi_n=A^-n sqrt(n+1/2) H_n(r)/H_n(a) P_n(mu), A=1.0003。  (1.2)

s_nj直接采用原head128_source_outgoing.txt。H_n是真正第一类球Hankel；phi_l为原完整径向函数，
不以旧生成代码的有限Taylor多项式替代。第4轮已证明在P_*上

    U=B_lambda*-(W-Delta)。                                  (1.3)

W保留整个内Dirichlet校正，Delta是已识别的两份有限背景之差。
本轮只读取相应原系数／证书，不重新求W、Delta或物理场。

旧高试探X、Y、x_f和Rhat以及有限权不变：

    Wfin=diag(8 I128, I128, 10^6, 100, 10),
    J=[I;-X], E=[I,-Y], S_stat(M)=E M J。                     (1.4)

低场次序为y_0..127、x_0..127，然后dotu、10^17 dotRe(z)、10^17 dotIm(z)。
高试探支撑128..255，这是J和x_f的定义，不是物理场或完整高逆的截断。
原高逆22.318、所有有限失配、外移动项和通量条件均不在本轮被删除。

## 2. 从已有完整端点差取得两条真实内相位圈的差

[S13]的原连续提升证书和input_gap_certificate给出，在s=1.001的完整系数范数中，

    eps_j >= sum_(n>=0) n^j |kappa_*,n-kappa_g,n| s^n,
    j=0,1,2,                                                (2.1)

其中eps0<4.972e-19、eps1<2.290e-17、eps2<3.745e-15。
它包含原X_1.0033的无限余尾；不是仅比较前512个数。
原原始数据还给E_s中D_w(R_*-a)的界a_hi eta_D，eta_D<.000761。
Legendre的完整正Laurent系数和保证

    |w d_w(R_*-R_g)| <= eps1, 1/s<=|w|<=s。

设d0为原R_*-a在E_1.003中的界，d=d0+eps0，K=A/a。
对每个|zeta|=1同时考察

    w=K zeta R_j(x(w)), x(w)=(w+w^-1)/2, j=*,g,             (2.2)

在盘|w-A zeta|<=5e-5中求解。盘全部落在1<|w|<1.001且|w|<1.0006。
令wlo=A-5e-5。新自映及Lipschitz界为

    map_image <= A d/a_lo <2.2795540e-5<5e-5,
    L=(A/a_lo)(a_hi eta_D+eps1)/wlo
                         <.000760935<.001。                 (2.3)

所以两个准确相位根均存在且唯一，原根由唯一性识别，不从节点插值获得。
比较两个固定点，或比较对应物理r=w/(Kzeta)，得到

    |r_*-r_g| <= eps0/(1-L)=delta_r,
    |w_*-w_g| <=(A/a_lo)delta_r,
    |mu_*-mu_g| <=(1+wlo^-2)|w_*-w_g|/2=delta_mu。           (2.4)

向外验算给

    delta_r <4.975759e-19,
    delta_mu<7.060122e-19。                                  (2.5)

连接两个w根的线段仍在同一盘内；连接mu根的线段位于凸的E_1.0006内。
以下有限背景及试探的径向／角导数在整个乘积域|r-a|<=d、mu∈E_1.0006有界，故均值估计合法。
这里未改变原物理K或高块角宽度；只是把真实内圈与保存几何中心的连续圈对应到相同zeta。

源差由原source整数区间与保存十进制中心**重新准确相减**取得：

    delta_u=max|u_*-u_g|, delta_x=max|Re z_*-Re z_g|,
    delta_y=max|Im z_*-Im z_g|, delta_z=delta_x+delta_y。

它们约为3.100e-15、7.033e-37、4.977e-37。程序用连接两套源的区间包络，
不把实际参数改成中心。旧源差记录与这次直接减法有约1e-124级的编码差，不能假设逐字或上界相等；
本次始终使用直接差的准确分数。该区别没有隐藏到零误差内，原比较值也写入raw。

## 3. 整个有限试探族的径向／角向导数主控

### 3.1 不删出射相位的全n径向界

原规范v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!具有准确有限式

    v_n(r)=exp(ir)sum_(j=0)^n c_nj(-ir)^j,
    c_nj=2^j n!(2n-j)!/[(n-j)!(2n)!j!] <=1/j!。             (3.1)

实a处的正平方和给|v_n(a)|>=1。逐项微分(3.1)，对于所有n,k>=0，

    |v_n^(k)(a)/v_n(a)|<=2^k exp(a)。                        (3.2)

其完整径向Taylor和给，在|r-a|<=d中

    V0=1+exp(a_hi)(exp(2d)-1),
    V1=2 exp(a_hi+2d), V2=4 exp(a_hi+2d)。                  (3.3)

它们依次控制v_n(r)/v_n(a)、其一、二阶导数。
(3.1)--(3.3)包含完整有限式及全Taylor余项，不把H_n换成实驻波。
[EXT1]只提供标准规范与恒等式，本稿的范数组合在这里展开。

对s>=1，|P_n|<=s^n，|P_n'|<=n(n+1)s^n/2；后式可由准确导数和式及正Laurent展开推出。
置Rlo=a_lo-d，并定义

    p_n(s)=A^-n sqrt(n+1/2)(a_hi/Rlo)^(n+1)s^n,
    M0,n=p_n V0,
    M1,n=p_n[V1+(n+1)V0/Rlo],
    M2,n=p_n[V2+2(n+1)V1/Rlo+(n+1)(n+2)V0/Rlo²],
    Mmu,n=n(n+1)M0,n/2, Mrmu,n=n(n+1)M1,n/2。              (3.4)

它们控制原规范psi_n及其所列偏导。s=1.0006用于两条复圈，s=1用于物理幅度。
程序保存0..255全部五类上界，不从高模式定理外推低模式。

### 3.2 原源的完整径向部分

phi_l(a)=0、phi_l'(a)=s0。径向ODE

    phi_l''=-2phi_l'/r-[1-l(l+1)/r²]phi_l

沿完整径向线段积分给

    J_l=|s0|/[1-2d/Rlo-d²(1+l(l+1)/Rlo²)],
    |phi_l'|<=J_l, |phi_l|<=d J_l,
    |phi_l''|<=[2/Rlo+d(1+l(l+1)/Rlo²)]J_l。                (3.5)

l=0,3的所有分母严格为正。平面波始终是整个exp(ir mu)，在矩形域中用
exp[(a_hi+d)(s+s^-1)/2]控制，原三个源增量从未变成有限许可入射。

结合原192x3复系数、同一个u,z区间相关性和(3.4)--(3.5)，取得整个背景b=partial_r B的
B_b、B_rr、B_rmu、B_u、B_z上界。程序每次先形成sc0+c sc1+z sc2再取模；不是把共享参数独立相减。

每个J列的试探记为V_j。低出射系数为单位x/y，高系数为-X_x-cX_y；
dotu列另有原phi3P3特解，dotz列含准确10^-17平面项。该phi3剪切已在原输入中识别，
不增加许可入射，也不将有限权10^6称为实际源步。

程序形成每列的V_j、V_rj、V_muj以及Y_j=sum|y_n|M0,n。由于c的基点也变化，准确需要

    delta V_j <= delta_r V_rj+delta_mu V_muj+delta_u Y_j,
    delta b <= delta_r B_rr+delta_mu B_rmu
                                    +delta_u B_u+delta_z B_z。 (3.6)

源特解的空间移动也包含在V_rj、V_muj内。没有删除混合基点变化的delta_u Y_j。

## 4. 内实性／物理幅度的全部259行接受

定义M_ic：从第4轮M192,*出发，**仅**内实性及物理幅度行改用(R_g,lambda_g)及其连续内相位圈；
外部行仍使用M192,*的真实外几何、源、根和背景数据。原所有代数未知坐标和X/Y保持不变。
这种分行中间算子是误差分解工具，不要求它是某个单一新物理解的导数。

内行的差由完整恒等式

    b_*#V_*-b_g#V_g=(b_*-b_g)#V_*+b_g#(V_*-V_g)

给出，于是第j列未投影内相位差的连续L2范数不超过

    e_I,j=(delta b V_j+B_b delta V_j)/v。                    (4.1)

系数Schwarz在反射对称域上的上界相同；这里不是复点的普通共轭。
令P_i为原第i条预条件内相位测试的完整L2范数、a_i为物理幅度系数绝对值。
两者直接读取[B1]对全部Rhat、Y的准确整数组合；所有高测试次数128..255仍在P_i内。
则相位中心通道第i行上界为

    P_i sum_j w_j e_I,j。                                   (4.2)

### 4.1 物理幅度须使用实mu而非相位Fourier36

两张实内壁均按同一物理mu∈[-1,1]评价；这里delta_r=eps0、delta_mu=0。
但P_u随源变化，故令C_P=(1+max|u|/v)/|alpha|_min，有

    delta d <= C_P delta b +delta_u B_b/(|alpha|_min v),
    delta N_j <= C_P delta V_j+delta_u V_j/(|alpha|_min v),
    d_*=P_u b_*, d_g=P_ug b_g。                              (4.3)

[B4]给d_*的完整实域下界d_min>9.62450987016；新下界

    |d_g|>=d_min-delta d>9.62450987015。                      (4.4)

由分式的准确差及|f_36|<=73||f||C0，幅度差第j列不超过

    e_A,j=73[delta N_j/d_min
            +C_P V_j delta d/(d_min(d_min-delta d))]。       (4.5)

全部高出射系数对该物理泛函的作用保留，没有因为128>36而删除它们。

### 定理4.1

在明确的继承PDE前件及原准确数组下，

    ||Wfin^-1 Rhat[S_stat(M192,*)-S_stat(M_ic)]Wfin||inf
      <=max_i[P_i sum_j w_j e_I,j+a_i sum_j w_j e_A,j]
      <=0.003178383211182889815385723492...
      <0.003180。                                           (4.6)

最大行163(从0计数)，相位部分为0.0031780262417798761...，幅度部分为3.56969403013699e-7。
所有模式主控、全部259试探列和全部259行均在raw，不只保存最大值。

[B4]的已知预算按同一行加上(4.6)，给

    ||Wfin^-1 Rhat[S_stat(M_phys)-S_stat(M_ic)]Wfin||inf
      <=0.231466156805743070637221668634...
      <0.232。                                              (4.7)

(4.7)已经包含前4轮的0.228288，不重复相加。它不是总eta_center：M_ic的外部行仍未转移到保存中心，
内外连续评价也没有被认作旧采样数组。

### 4.2 右端

f的内行及幅度恒为零；本次外部行不变，故中间右端可保持f不变。
对原x_f按实际128..255支持零延拓，计算-E(M192,*-M_ic)[0;x_f]。
相同的(3.6)、(4.1)、(4.5)逐行给出

    ||Wfin^-1 Rhat(q192,*-q_ic)||inf <7.278e-21。             (4.8)

这只是新增内几何／源通道的右端开销，不降低第3轮原1.236e-8背景上界；
原试设1e-9的分配仍未通过，完整sD^-1r_f仍未验收。

## 5. 原192项背景在保存源下的一个精确全壁投影根

这里只固定lambda_g=(u_g,z_g)，继续使用原准确a,b,alpha,beta。B_g指(1.2)的完整函数，
不是旧代码的有限Taylor或节点值。目标是构造完整实解析函数h_g，满足

    P_ug B_g(b+h_g(mu),mu)=0。                               (5.1)

此处u_g是保存的源中心，**不是**用于原相位乘子的u_c=1.545345。
(5.1)只有实投影条件；不等于B_g复零迹，更不证明B_g在任何内壁上为零。

在A_H、H=9.92中，以原真实h_*为中心取闭球

    ||h-h_*||A_H<=r_*=2e-12。                                (5.2)

定义T(h)=h-P_ug B_g(b+h)。有限源/出射表示在|h|A_H<=h0+r_*<10^-4的Banach球全纯；
所有分母b+h均为单位。#运算在这里先对原物理函数作系数分解，再作h的全纯延拓，
不能对任意复杂h采用普通点态共轭。

### 5.1 源投影变化须先消去准确辅助项

对所有源u与所有径向点，准确有

    P_u[phi0+(u+i v)phi3P3]=phi0/alpha。                     (5.3)

令H_lambda=H_A+cH_B+z(p_d+H_P)为(1.2)的其余部分。对其第k阶径向导数，

    partial_u(P_u H_lambda^(k))
       =P_u H_B^(k)-Im_# H_lambda^(k)/(alpha v)。             (5.4)

源区间路径仍为原实u、复z。设A_k,B_k,P_k分别控制三个剩余源响应的A_H范数，则源投影差不超过

    E_source,k =delta_u[C_P B_k+(A_k+Cmax B_k+Zmax P_k)/(|alpha|v)]
                       +C_P(delta_x+delta_y)P_k。            (5.5)

此式同时保留了源响应变化与P_u本身变化。没有把大的辅助phi3项分别取绝对值后相加。

### 5.2 原平面指数的A_H范数：整个指数而非截断展开

取辅助估计椭圆参数10>H。exp(i b mu)在该椭圆上模不超过exp[b_hi(10-1/10)/2]。
对其全Chebyshev系数，Laurent-Cauchy公式给|f_0|<=M、|f_n|<=2M 10^-n(n>=1)，于是

    ||exp(i(b+h)mu)||A_H
      <=exp[b_hi(10-1/10)/2](1+2H/(10-H)) exp(H||h||A_H)。   (5.6)

这没有要求未知h延拓到E_10：只有整入射exp(i b mu)使用该较大椭圆，
exp(i h mu)在原A_H代数中按完整幂级数控制。

对所有n和k，(3.1)同样给

    ||v_n^(k)(b+h)/v_n(a)||A_H <=2^k exp(b_hi+2||h||A_H)。   (5.7)

结合||P_n||A_H<=H^n、完整(b+h)^(-n-1)级数，得到全部192个源系数的A_k、B_k、P_k。
没有重算旧精细Hankel商；(5.7)较保守但足以完成这里的根接受门。
phi0、phi3在b的零值及斜率alpha、beta通过完整径向ODE给出背景二阶导数界M_rr。
所有源、出射相位及指数余项均在raw的old192_all_mode_bounds和源三列中保留。

### 5.3 完整根收缩的有效数值

原真根满足P_u U(b+h_*)=0。由(1.3)，

    P_u B_lambda*(b+h_*)=P_u(W-Delta)(b+h_*)。

原完整W在径向delta=10^-4圆盘、A_H中有界M_W，故

    W_value<=M_W/(1-h0/delta),
    W_radial<=M_W/[delta(1-h0/delta)^2]。

前4轮的Delta值/径向A_H界直接复用。于是

    eta=C_P(W_value+Delta_value)+E_source,0,
    q=q_parent+C_P(W_radial+Delta_radial)
                         +E_source,1+r_* C_P M_rr。          (5.8)

q_parent是原真场外根映射的完整A_H导数缺陷，不是节点最大值。
(5.8)分别控制||T(h_*)-h_*||和整个(5.2)球上的||DT||。

准确向外验算得到

    eta <1.251967e-12,
    q   <0.000040058912 <.00005,
    eta+q r_* <1.252047e-12
                                                    <2e-12。 (5.9)

因此T在完整闭Banach球内收缩，存在唯一h_g满足(5.1)。从h^(0)=h_*开始的整个函数迭代满足

    ||h^(j+1)-h^(j)||<=eta q^j,
    ||h_g-h^(j)||<=eta q^j/(1-q)。                            (5.10)

这是具有验证收敛率的构造定义，不是执行了j次节点Newton的声明。
实系数结构给h_g实解析；b+h_g保持正且与原内壁严格分离，故它是完整光滑径向壁，
不是局部零帽。没有数值计算h_g的系数或节点。

在这张准确投影壁上，旧组合Q_u f=I f-beta P3 P_u f确实满足

    Q_ug B_g=I B_g。                                        (5.11)

这只在(5.1)成立时使用；在原真U的外根上，一般P_ug B_g不为零，不能提前套(5.11)。
旧生成器的有限节点、有限phi_l Taylor、舍入a_g等仍需要到这里的连续对象做真实误差验收。
本稿也**没有**把从h_*到h_g的变化传入全部外Schur行；那是下一完整中心通道的一部分。

## 6. 第5轮检查点与真正剩余的接受门

这5次回复的差分不是新的物理零点：当前端点及其F非零状态保持。
但具体欠项有所减少：整个校正背景、两份有限表示、现在的内几何／源中心转移均已进入
同一原有限权下的有效通道；旧192项背景的连续投影根也已获得明确的全函数定义。

当前可以写

    eta_center <=0.232+
      ||Wfin^-1 Rhat[S_stat(M_ic)-hatS]Wfin||。               (6.1)

右边剩项尚未认证，不能将M_ic称为旧771维数组。它至少还含：

- 外部几何／源及真实外根到保存源的背景根的完整转移，以及相位坐标变化；
- 连续内外系数与物理幅度积分到旧数值节点／求积的误差；
- 旧舍入常数和有限径向Taylor表示相对本文准确函数的评价误差。

(5.9)提供第二个明确根对象和误差半径，不使这些算子差自动为零。
原完整反馈和右端仍为

    r=C-DX, s=B-YD, S=S_stat(M_phys)-sD^-1r,
    r_f=f_H-Dx_f, f_eff=q_stat-sD^-1r_f。                    (6.2)

(6.2)的连续残差／全部无限输入仍需真正验收。矩阵背景通道已知之和小于1不等于总门小于1。
下一步骤使用(5.9)的完整h_g及已锁定192系数处理外根／源和连续评价，不再优化已足够小的
内径向喷射界、不再重拟合表示。若组合后费用仍不可接受，可换合法积分或预条件；不是因已投入多轮而锁死。

线性门以后仍须真实移动域中的非线性闭合及纯平面波端点。
当前源仍含a_inc、b_inc，不会因投影根、有限中心或一个预算通过而消失。
所有c_fin、V_M-Ee_M-(DE)[h]r_M、g'Dmu、(Dw)g、DB/DQ继续保留。
本次未建立临界L2整球中的物理同宽IFT，也没有声称原Schur/DF全逆或新可达源区间。

## 7. 真实执行、证据及交付

主程序核验18项准确输入及10项绑定关系，使用标准库整数/Fraction和512位向外初等运算。
所有259列、额外x_f列、256个内模式在两个域中的主控，以及192个外模式与整个指数的根预算均保存。
20项列明的严格比较通过。216项有限精确回归仅检查新源投影、幅度分式、行选择和级数尾身份，
不以有限测试证明一般PDE，也不称独立审查。

两次完整新计算的JSON及stdout/stderr逐字节相同；root本身未数值迭代或节点评价。
初次程序把旧舍入源差强制视为本次准确中心差的上界，绑定检查失败；随后改为直接从准确原源区间与原小数相减。
原输入、物理参数和门限未改，初始源码及失败stderr保留；没有从那次失败接受结果。
数值探索中exp(b H)的粗平面范数曾导致不够用的上界，最终使用(5.6)的完整解析Cauchy界，
探索文件明确为浮点诊断，不是接受证书。

网页未读权限、未写GitHub、未运行归档恢复、旧研究主流程、旧密度／场拟合或本地RH。
本轮必需的前轮原件按原字节随增量携带，其余已发布原文件按固定提交/路径/hash引用；不嵌套旧ZIP。
PUBLISH_PENDING只表示等待原本地唯一发布者，不中断数学，也不伪称已经远端回读。

```text
INNER_CONTINUOUS_GEOMETRY_SOURCE_CENTRE_CHANNEL=LT_0_003180
COMBINED_KNOWN_CENTRE_CHANNELS=LT_0_232
NEW_INNER_TRANSFER_RHS_CHANNEL=LT_7_278E_MINUS_21
EXACT_192_BACKGROUND_PROJECTED_ROOT=CONSTRUCTED_WITH_RADIUS_2E_MINUS_12
EXACT_ROOT_IS_PHYSICAL_COMPLEX_ZERO=false
OLD_STORED_ROOT_NODES_CERTIFIED=false
FULL_CONTINUOUS_ARRAY_TRANSFER=NOT_CERTIFIED
FULL_PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=5/20
WEB_SESSION_STATE=CONTINUE
```
