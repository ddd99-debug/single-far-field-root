# GOAL20B / source_covariance_v001
# 第7轮：固定真实外根的完整源参数转移，准确多项式协变与驻定中心接受量

日期：2026-09-16。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=7/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/outer_continuous_nodes_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 本轮实际接受，以及没有跨过的门

第5轮的中心链止于 M_ic：内行和物理幅度已经在保存中心，外行仍在原真实外根 h_*、原实际源 lambda_*。
第6轮另已接受 Bg 的比较根 h_g 上连续外行到准确记录表的评价通道；两条链之间的根／源连接尚未验收。

本轮实际关闭这项连接中的**全部外部源参数转移**。保持真实外根 h_*、相位几何及旧192项原系数不动，
将外行的源基点从实际 lambda_* 转到保存的准确小数 lambda_g；背景、投影 P_u、出射基 x+(u+iv)y、
Hc、m、g' 和离零源项一起变化。没有仅替换一个乘子而冻结其他依赖。

实际全行接受量：

    eta_source < 0.007307,
    eta_previous_plus_source < 0.238773 < 0.239。

更细原始上界为

    eta_source = 0.00730610095437973581762602872299...,
    eta_previous_plus_source = 0.238772257760122806454847697357...。

这里第二项已经包含第5轮的 0.231466156805743...，不再重复相加。

**仍未完成：** h_* 到 h_g 的完整外行转移；内连续相位／幅度到数组；准确记录表到旧机器数组；
完整连续 r,s,r_f 及反馈；真实259维 Schur、全部DF逆和非线性闭合。
第6轮的0.007025不能越过仍缺的根转移直接拼成总中心证书。
当前物理端点、原入射和完整外迹严格非零的状态没有更新。本轮不是新的物理源步、零点或可达源区间。

新接受并非提高旧数组逆精度。关键是将源差的准确 P3、P3² 因子先与完整连续测试及全部试探合并，
再取范数；余下的真实几何、背景及源特解误差另行完整包围。

## 1. 固定对象、连续算子与误差端点

采用原无量纲变量 r=k|X|、mu=d·X/|X|。原固定 k,d、源中心、a、b=a+2pi 和

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu), v=1/10

保持。alpha=-1/(ab)、beta=phi3'(b)、A=1.0003、K=A/a、u_c=1.545345 均用原准确对象。
source 区间来自第5轮原证书，不把保存小数或区间中点改称实际物理解。

本稿引用 [B2] outer_radial_transfer_v001、[B4] representation_bridge_v001、
[B5] inner_geometry_transport_v001、[B6] outer_continuous_nodes_v001 的指定全文／raw。
它们保持给定作者候选状态。实际13个直接文件的路径、大小和SHA256列于 INPUT_FILES.json；
没有重新运行旧求根、节点、密度／场拟合、历史归档或权限检查。

旧192项背景在任意本次源参数 lambda=(u,z) 下为

    B_lambda=phi0+(u+i v)phi3 P3 + H_A+(u+i v)H_B+z P0,
    H_A=sum s_(n,0) psi_n, H_B=sum s_(n,1) psi_n,
    P0=exp(i r mu)+sum s_(n,2) psi_n,
    psi_n=A^-n sqrt(n+1/2) H_n(r)/H_n(a) P_n(mu), 0<=n<192。    (1.1)

s_(n,j) 是原 head128_source_outgoing.txt，不重新生成；H_n 为第一类球 Hankel。
[B4] 已识别此背景与原真实 U 的完整出射校正关系。本稿不重新支付那项表示桥。

始终在同一真实外壁 R_*=b+h_* 上评价，且

    ||h_*||A_H <= h0=2.37044439923976007295...e-10, H=9.92,
    w=K zeta R_*(x(w)), x(w)=(w+w^-1)/2。                     (1.2)

对每个源基点，置

    I f=Im_# f/v,
    P_u f=(Re_# f-(u/v)Im_# f)/alpha,
    Q_u f=I f-beta P3 P_u f,
    H_u=alpha v+beta v(u_c-u)P3,
    m_u=I B_lambda(R_*,mu), g_u=H_u m_u,
    b_u=B_lambda,r(R_*,mu), d_u=P_u b_u,
    chi=S/(R_*-S R_*'), S=(w-w^-1)/2。                      (1.3)

# 为系数 Schwarz；所有实虚分解先在物理变量中形成，再解析延拓。h_* 具有实系数，故
phi_l(b+h_*) 具有实系数。不能在复杂目标点用普通点态共轭代替 #。

原 Euler 试探为

    V_u=phi3 P3 dotu+10^-17 exp(i r mu)(dotxi+i doteta)
                              + Vscr[x+(u+i v)y]。            (1.4)

phi3 P3 与原 b_inc 只差已识别的纯出射第3模，这是原有限源列剪切，不是新增许可入射。
259个 J=[I;-X] 试探的出射支持为0..255，x_f 的支持为128..255；这是这些试探的定义，
不是把物理校正、完整未知出射场或高逆截断为256项。

有限权仍为

    Wfin=diag(8 I128,I128,10^6,100,10)。                      (1.5)

X,Y,Rhat 均保持原 feedback256 字节。连续外测试 p_i,m，1<=m<=258，直接读取 [B2]
已用准确整数形成的 Wfin^-1 Rhat[I,-Y] 外行系数；以原有限证书哈希绑定它们所用的 X/Rhat/Y。
没有重新计算旧逆或把其有限有理可逆性晋升为PDE逆。

由原完整混合外行，准确有

    K_u=(H_u I b_u+chi g_u')/d_u,
    G_u(V_u)=H_u I V_u-K_u P_u V_u
                           +(K_u/alpha-beta vP3)m_u dotu。   (1.6)

(1.6)包括真实外根速度、m_u dotu/alpha 和非零残差的 chi g_u'。
在这里 B_lambda 通常不满足 P_u B_lambda(R_*)=0，故 m_u 不等于 Q_u B_lambda，
也不声称 B_lambda(R_*)=(u+iv)m_u。

定义 M_src：从 [B5] 的 M_ic 出发，仅将其外部行由 (1.6) 的 lambda_* 改成 lambda_g，
仍在 h_* 及原相位圈评价；内行与幅度仍为原保存中心，不在本次再次改变。
M_ic 与 M_src 都是误差分解算子，不要求各自是某个新的完整物理解的导数。

## 2. 原源与投影协变：先准确相消，再取绝对值

写 delta u=u_g-u、delta z=z_g-z；dotu 仍表示试探的源方向，二者不能混同。
所有估计对原实际源区间同时成立；delta u 可以为零，不对它作区间除法。

### 2.1 主要源差是低次多项式乘完整出射模式

定义

    Qb_u=I b_u-beta P3 d_u,
    T_u=(H_u Qb_u+chi g_u')/d_u,
    sigma_u=beta^2 v(u_c-u)/alpha。

则 K_u=H_u beta P3+T_u，(1.6)准确变为

    G_u=H_u Q_u V_u-T_u P_u V_u
                         +(T_u/alpha+sigma_u P3^2)m_u dotu。 (2.1)

对一个完整模式 psi，记 psi_R、psi_I 为系数 Schwarz 实虚分量（此处未除 v）。
直接展开 P_u[psi(x+(u+iv)y)] 和 I[psi(x+(u+iv)y)] 得

    P_u[psi(x+(u+iv)y)]
       =alpha^-1[(psi_R-u psi_I/v)x-(u^2+v^2)psi_I y/v],
    I[psi(x+(u+iv)y)]=psi_I x/v+(psi_R+u psi_I/v)y。           (2.2)

因此 H_g Q_g V_g-H_u Q_u V_u 的出射场部分等于 delta u 乘以下完整模式列：

    F_X=(beta^2/alpha) P3^2
                      [v psi_R+(u_c-u-u_g)psi_I],            (2.3)

    F_Y=-beta v P3 psi_R
       +{alpha+beta u_c P3+(beta^2/alpha)
          [(u_c-u)(u+u_g)-u_g^2-v^2]P3^2}psi_I。             (2.4)

证明。例如 x 列的直接差为

    delta H psi_I/v -(beta/alpha)P3 delta H psi_R
                 +(beta/(alpha v))P3(H_g u_g-H_u u)psi_I。

用 delta H=-beta v delta u P3，以及
H_g u_g-H_u u=delta u[H_u-beta v u_g P3]，一次合并给(2.3)。
y 列同样先合并 H_u(u^2+v^2) 的差，其P3一次项恰为 beta u_c P3，给(2.4)。
所有出射虚部仍在其中，没有将高模式换成驻波。

两个纯平面试探的主差也服从(2.3)，将 psi 换成10^-17 p_d 或 i10^-17 p_d。
纯 dotu 的 phi3 P3 是实系数函数，其主差是

    delta u (beta^2 v/alpha) phi3(r)P3^3 dotu。               (2.5)

它在比较球 r=b 上为零，但在真实 r=b+h_* 上一般不为零，后文完整计入。

### 2.2 背景源变化不含假的辅助大项

(1.1)的辅助项满足

    P_u[phi0+(u+i v)phi3P3]=phi0/alpha。

在同一个固定 R_* 上，准确有

    delta m =delta u Im_# H_B/v+Im_#(delta z P0)/v,
    delta(I b)=delta u Im_# H_(B,r)/v+Im_#(delta z P0,r)/v,   (2.6)

    delta d= -delta u/(alpha v)
        [Im_# H_(A,r)+(u+u_g)Im_# H_(B,r)+Im_#(z P0,r)]
                         +P_ug(delta z P0,r)。               (2.7)

(2.7)保留 P_u 本身的变化和出射基 c 的变化；它不是把 delta B_r 简单乘一个固定投影。
同理对试探有

    delta(P_u V_u)=-delta u/(alpha v)
      [Vscr_I x+(u+u_g)Vscr_I y+Im_# q_dotlambda]。            (2.8)

这里 phi3 P3 dotu 的 Im_# 为零；两个整平面源方向不为零，照常保留。

角导数始终是沿 R_* 的全导数，故

    m_u'=I(B_lambda,mu)+I(b_u)h_*',
    delta m'=I(delta B_mu)+delta(I b)h_*',
    delta g'=delta H' m_u+H_g' delta m
                            +delta H m_u'+H_g delta m'。     (2.9)

(2.9)含径向复合项，不能只微分显式 mu。chi 在本次源比较中相同，但 chi g'并非相同。

最后，完整商差给

    delta Qb=delta(I b)-beta P3 delta d,
    delta T=[delta H Qb_u+H_g delta Qb+chi delta g'
                                      -T_u delta d]/d_g。   (2.10)

这说明移动输出并未因主差是多项式而消失。

## 3. 连续比较球系数：全部有限试探先组合，再取范数

取比较球 r=b、w=B zeta，其中 B=A b/a、q=a/b。它只用于评价(2.3)--(2.4)的一个中间项，
不是把真实外墙改成球。

令 a_j=binom(2j,j)/4^j。完整 Legendre Laurent 式为

    P_n(x(w))=sum_(j=0)^n a_j a_(n-j) w^(n-2j)。             (3.1)

P3(x(w))=(5/16)(w^3+w^-3)+(3/16)(w+w^-1)。因此 P_n P3^k (k=0,1,2)
的单位 w Laurent 系数 c_(n,k,m) 都可作准确有理卷积。负幂保留到乘积之后才提取正输出。

原出射规范给准确配对

    [zeta^m](P3^k psi_n)|_(r=b,w=B zeta)
       =sqrt(n+1/2) q B^(m-n) [v_n(b)/v_n(a)] c_(n,k,m),
    v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!。                        (3.2)

v_n(b)/v_n(a) 的0..255个原实／虚区间直接取 [B2] 已保存结果，不重算已闭合径向商。
B^(m-n)来自径向衰减与角增长的准确配对，不先将极小 q^n 舍为零再放大。
(3.1)的生成式及球 Hankel 有限式规范分别参见[EXT2]、[EXT1]；(3.2)在此直接从原定义推出。

程序构造(2.3)--(2.4)的全部连续输出1..258，然后按次序执行：

1. 与每条准确 p_i,m 作带符号整数点积；
2. 以原 J 的全部0..255场系数作带符号点积，保留高项 -X_y、-X_x；
3. 对由此得到的每个完整矩阵条目取区间绝对上界，并乘原输入权；
4. 乘原 delta u 的准确最大模，形成行和。

所有低场列、三个源列中的高反馈场，以及全部有限高段都参与。纯源特解留在第4节另外支付。
该计算的259x259实区间矩阵按共同2^512尺度保存原整数端点，不只保存最大值。
它是源差主项的连续系数矩阵，不是新PDE逆或新物理 Schur。

实际得到

    eta_principal <=0.006836067623961695875748123368...
                                       <0.007。             (3.3)

最大行163（0起算）。其原源区间依赖用区间包围，未选u区间中点作为真值。

## 4. 真几何、实际背景和整个源特解的完整余项

### 4.1 原域与模式主控

复用 [B2] 已验证的同一真实相位分支 1/5<=|zeta|<=1。对本次每个 rho，

    wlo=B_lo rho(1-h0/b_lo), whi=B_hi rho(1+h0/b_lo),
    X=(whi+wlo^-1)/2, Y=(whi-whi^-1)/2,
    |h_*'|<=2h0/[cw(1-wlo^-2)], cw=.001。                   (4.1)

全部 Cauchy 圆盘留在已有 A_9.92 的 Laurent 环域内。用 Smax=(whi+wlo^-1)/2，
|chi|<=Smax/(b_lo-h0-Smax|h_*'|)。全环带统一的分母正性单独列为严格门，
不是从14个圈的抽查推断其间没有零。

[B4] 已给同一真实根上 d_u=P_u B_lambda,r 的填充域下界。
对 delta d，以下单位外圈估计本身是填充椭圆与整个径向盘的主控，所以它同时控制所有内侧圈间的域。
新程序用该统一界证明 d_g 仍在整个所用环带无零，随后连续系数的轮廓变形才有合法性。

对所有 n（包括 n<128），原准确有限式

    v_n(r)=exp(i r)sum_(j=0)^n c_nj(-i r)^j,
    c_nj=2^j n!(2n-j)!/[(n-j)!(2n)!j!]<=1/j!

以及实a处 |v_n(a)|>=1，给完整径向余项

    |v_n(b+h)/v_n(a)-v_n(b)/v_n(a)|<=2 exp(b_hi+2h0)h0,
    |v_n'(b+h)/v_n(a)-v_n'(b)/v_n(a)|<=4 exp(b_hi+2h0)h0。   (4.2)

n>=1 时 v_n'=r v_(n-1)/(2n-1)，故原b处的导数商模可取
b_hi exp(a_hi)|v_(n-1)(b)/v_(n-1)(a)|/(2n-1)；n=0单独取1。
这些式子保留完整出射奇部，不调用新拟合。

以 pref_n=A^-n sqrt(n+1/2)(a_hi/(b_lo-h0))^(n+1)whi^n，
原商的实／虚模界 Rn、In 加上(4.2)，得到

    aR_n=pref_n(Rn+Delta_v), aI_n=pref_n(In+Delta_v),
    aRr_n=pref_n Vprime_n+(n+1)aR_n/(b_lo-h0),
    aIr_n=pref_n Vprime_n+(n+1)aI_n/(b_lo-h0),
    aRmu_n=n(n+1)aR_n/2, aImu_n=n(n+1)aI_n/2。               (4.3)

(4.3)在相应填充椭圆和整个径向盘有效。对192项源响应，以实际复系数先组合共同u,z，
再按 Im(s psi)=Re(s)psi_I+Im(s)psi_R 取界；不把共享参数当成两个不相关区间相减。
平面部分使用整个指数的界 exp[(b_hi+h0)Y+h0 X]，没有许可入射截断。

### 4.2 背景 Qb 的辅助相消与非主项差

令 f0=phi0/alpha、f3=phi3/beta。两者在b的值为0、导数为1。
由径向ODE，w=f3-f0满足

    w''=-2w'/r-w+12 f3/r^2, w(b)=w'(b)=0。

若 |h|<=h0，令 Rlo=b_lo-h0，
J=[1-2h0/Rlo-h0²(1+12/Rlo²)]^-1，则 |f3(b+h)|<=J|h|。
对完整径向线段积分并使用 |w|<=h0 sup|w'|，得到

    |f3'-f0'| <=6 J h0²/[Rlo²(1-2h0/Rlo-h0²)]。             (4.4)

所以 Qb 的辅助部分是 beta P3(f3'-f0')，不是两个各约beta P3的量之和。
其余全部有限出射／整平面部分由(4.3)控制。结合(2.6)--(2.10)，得到每个圈的

    M=|m_u|_up, MIr=|I b_u|_up, Mmu=|m_u'|_up,
    dm,dIb,dd,dm_mu,dg_mu,dT,T, dgmin>0。                     (4.5)

它们的逐项原分数全部在raw。尤其 m_u'中包含 I b_u h_*'；g'和所有源—移动乘积未删除。

从(2.1)扣除主项H_uQ_uV_u后，准确非主项差为

    -delta T P_u V_u-T_g delta(P_u V_u)
    +[(delta T/alpha+delta sigma P3²)m_u
                 +(T_g/alpha+sigma_g P3²)delta m]dotu。      (4.6)

原全部259个试探的加权 |P_uV_u| 和 |delta(P_uV_u)| 分别记 TP、dTP，
其中后者直接按(2.8)保留c基点变化的抵消。w_dotu=10^6是原坐标权，不是许可物理步长。
由(4.6)可用完整界

    Ereg=dT TP+(T+dT)dTP
      +10^6{(dT/|alpha|+|delta sigma|P3²)M
                   +[(T+dT)/|alpha|+|sigma_g|P3²]dm}。       (4.7)

(4.7)不是高输入全算子界，只用于原实际有限试探族；它包含每条试探的整个源特解。

### 4.3 主项从比较球回到真实根

真实相位点与 w0=B rho exp(i theta) 的差满足

    |r-b|<=h0,
    |mu-x(w0)|<= (1+wlo^-2)(A/a_lo)rho h0/2 = delta_mu。      (4.8)

连接路径在同一合法乘积域。对(2.3)--(2.4)逐项用(4.3)及
|P3'|<=(15X²+3)/2，形成所有场试探的加权径向与角向导数和 Fr,Fmu。
因此主项几何评价误差不超过

    Egeo=|delta u|(h0 Fr+delta_mu Fmu)。                      (4.9)

此处并未将物理根移到b；先计算比较球主项，再完整加回(4.9)。

纯源探针另付

    Eu=10^6 |delta u| (beta² v/|alpha|) |P3|³ J3 h0,
    Ez=110*10^-17 |delta u| (beta²/|alpha|)|P3|²
                        [v+|u_c-u-u_g|] M_plane。            (4.10)

J3=beta J 控制完整phi3'，M_plane控制整个指数。
(4.10)分别覆盖(2.5)及两个全平面方向，绝非把 dotu 列因phi3(b)=0而删掉。

令 E(rho)=Ereg+Egeo+Eu+Ez。它控制真实源差与第3节参考主项之差的全部加权试探值。
其对原连续系数的界为 rho^-m E(rho)，负 Laurent 幂一直存在，不要求zeta=0处全纯。

## 5. 全259行的新接受量

本轮使用有限集合

    rho∈{.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.8,.9,1}。

对前18个输出系数取上述分别合法圈给出的最小上界 e_m；其余19..258阶使用原单位圈完整L2测试。
第i行余项为

    er_i=sum_(m=1)^18 |p_i,m| e_m
                       +sqrt(sum_(m=19)^258 |p_i,m|²) E(1)。 (5.1)

每个源、几何、移动项都先进入E，之后才选择圈；这不是只验18个方程。
没有固定节点无限延伸、未知输入尾补零或改变原相位水平。

程序以(3.3)对应的每行主项加(5.1)，对全部259行计算：

    ||Wfin^-1 Rhat[S_stat(M_src)-S_stat(M_ic)]Wfin||inf
       <=0.00730610095437973581762602872299... <0.007307。    (5.2)

其中最大行163的主项为0.00683606762396169...，完整余项为0.00047003333041804...。
每个主矩阵条目、每圈每模界、全部行预算均可读取。

加入[B5]同一行的已有通道，而不是再加一次旧的累计上界，得到

    ||Wfin^-1 Rhat[S_stat(M_phys)-S_stat(M_src)]Wfin||inf
       <=0.238772257760122806454847697357... <0.238773。      (5.3)

### 定理5.1

在 INPUT_FILES 所绑定的继承作者PDE前件下，(5.2)--(5.3)对原算子定义的同一个实际端点成立，
包含所有259条原有限行、所有259个原试探、外部原源参数与投影／基变换、离零源项及移动输出。
它只将**外源参数**接到保存源，真实外根和相位几何始终不动。

证明。完整代数是(1.6)、(2.1)--(2.10)。第3节用(3.1)--(3.2)准确连续评价主差；
第4节在已合法原域上控制其余全部项；(5.1)给连续测试泛函的完整误差。
带符号点积与向外区间运算将全部量送入原有限加权范数，实际给(5.2)。
与[B5]按相同输入、输出、原端点及相同试探的望远镜分解给(5.3)。证毕。

## 6. 驻定右端同时转移，但不是完整修正验收

原x_f不重求，按其128..255支持使用。两种中间源下的外右端分别为 -pi_>=1 g_u。
故驻定右端差的外部贡献准确是

    q_src-q_ic=E_out[-(g_g-g_u)-(G_g(V_g,xf)-G_u(V_u,xf))]。 (6.1)

delta g=delta H m_u+H_g delta m；场部分用同一(2.3)--(2.4)的完整连续主矩阵作用于x_f，
其余用(4.7)、(4.9)的x_f版本（dotu=0）。没有只估计g后删去算子作用项。

实际得到

    ||Wfin^-1 Rhat(q_src-q_ic)||inf
       <7.543e-13。                                         (6.2)

(6.2)是新增源参数转移的右端开销。第3轮原背景右端的1.236e-8上界和未通过的1e-9试设分配均保持；
完整高反馈 sD^-1 r_f 尚未包围。(6.2)不是Newton步大小，也不接受一个新物理点。

## 7. 剩余实际门与本轮净增量

当前完整中心链的端点明确为

    M_phys → M_ic → M_src。

第一段[B5]已验，本轮验第二段。M_src 的内行／幅度及外源基点均在保存中心，
但外根仍为原真实 h_*。而[B6]的比较根是同一保存源下 Bg 的投影根 h_g。

仍必须证明／数值接受：

    M_src外部(h_*,lambda_g) → Bg比较根外部(h_g,lambda_g)。

这一段现在是**固定同源的外根／相位几何转移**，源基点部分已从未完成清单中删除。
本稿没有把它的误差设成0，也没有因为||h_g-h_*||<=2e-12就自动判它对病态行组合无影响。
随后还有[B6]准确记录表到机器数组、内连续系数／幅度求积、舍入常数与函数算术的实际误差。

完整物理 Schur 与右端始终是

    r=C-DX, s=B-YD,
    S=S_stat(M_phys)-sD^-1 r,
    r_f=f_H-Dx_f, f_eff=q_stat-sD^-1 r_f。                    (7.1)

本稿没有给新中间算子的任意高输入几何逆；原22.318只用于它本来的物理高块。
不得拿有限试探的259行源差去替代(7.1)的完整连续残差或无限输入算子差。

下一实际接受对象可使用源已经对齐的新端点，处理仍缺的真根到Bg根的作用与全反馈，
不再重新求1024节点、拟合192项背景或重复支付源参数通道。
即便线性门以后通过，仍有合法移动域非线性闭合和辅助源消失的原平面波端点。
所有 c_fin、V_M-Ee_M-(DE)[h]r_M、g'Dmu、(Dw)g、源—几何混合及DB/DQ保留。

## 8. 真实计算与交付

两个接受程序只用标准库整数/Fraction和继承的512位向外实区间原语。旧模块仅导入原语，未执行其main。
第一个程序生成完整连续源差主矩阵；第二个保留14个圈、各256个模式、全背景／几何／源特解余项和259行预算。
第三个程序作1817项有限准确有理回归。一般解析证明来自正文，不由回归次数替代。

最终重放的退出码、原始输出、文件大小和哈希见REPLAY.json；它们是同作者复算，不是独立审查。
没有重算旧分岔根、求旧密度、生成新背景场、重求旧节点／矩阵逆、执行归档恢复、GitHub写入或本地RH。

增量遵守WEB_GIT_PAYLOAD_V1。只有本轮文件、真正直接前件的原字节及六个允许的WEB根入口。
旧已发布数据按固定提交、路径与哈希引用；前轮尚未读取发布收据的直接输入原件随包附带。
不递归包含旧ZIP，不创建发布器。EXPORT_READY/PUBLISH_PENDING不等于远端已发布。

```text
FIXED_TRUE_ROOT_EXTERIOR_SOURCE_TRANSFER=LT_0_007307
COMBINED_KNOWN_CENTRE_CHANNELS=LT_0_238773
NEW_STATIONARY_RHS_SOURCE_CHANNEL=LT_7_543E_MINUS_13
TRUE_ROOT_TO_BACKGROUND_ROOT_TRANSFER=NOT_CERTIFIED
CONTINUOUS_MACHINE_ARRAY_TRANSFER=NOT_CERTIFIED
FULL_CONTINUOUS_FEEDBACK=NOT_CERTIFIED
PHYSICAL_SCHUR_AND_FULL_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=7/20
WEB_SESSION_STATE=CONTINUE
```

[EXT1] NIST DLMF §10.49：球Hankel准确有限式与实分母正平方和。
[EXT2] NIST DLMF §14.7(iv)：Legendre生成式。
这些外部条目只提供标准规范；新协变身份、完整误差分解及实际接受量在本稿和所列程序中给出。
