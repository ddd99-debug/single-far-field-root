# GOAL20B / rankone_resolvent_v001
# 第9轮：真实根转移秩一列的完整包含、非球边界比较与有界秩一逆

成稿日期：2026-09-17。Campaign 原始日期及计数不变。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=9/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/root_transport_rankone_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_TERMINAL=UNRESOLVED
```

## 0. 此次关闭的门及没有完成的门

第8轮的准确根转移是 Delta A_root=nu e_256^T+E_root，原 dotu 单列保留；
其余项已有界，但当时 nu_256 只被对称包围在约[-1477.826,1477.826]，不能使用秩一逆。
本轮不更改这条列的定义，不重算原根或密度，不将 dotu=0 作为新的许可约束。

对同一个实际 nu，本轮以整个出射校正场的连续矩、真实非球边界算子差与全部模式尾取得

    ||nu||infinity < .818634,
    |nu_256| < .096042,
    1-nu_256 > .903958。                                      (0.1)

因此原259维因子 Pnu=I-nu e_256^T 具有准确双侧逆

    Pnu^-1=I+nu e_256^T/(1-nu_256),
    ||Pnu^-1||infinity <1.905610。                              (0.2)

把第8轮已有的带秩一修正的已知中心误差逐行传过这个逆，得到完整已知部分

    ||Pnu^-1 E_known||infinity <.457593<.46。                  (0.3)

nu 的有符号中心值没有被数值求出，也没有数值求解未知密度。
(0.1)是对原实际列的严格包含，已足以决定分母为正；不是把某个中点当成实际列。
(0.2)是这个准确秩一因子的逆，不是原完整Schur或当前全部DF的逆。

未完成项保持：内连续相位/物理幅度到数组、准确记录表到机器数组、完整正/伴随及右端反馈，
合法移动域中的非线性闭合，以及原系数一纯平面波终端。原实际点P_*未更新，外迹仍严格非零。
全部旧PDE证据保持作者候选状态；本稿的“认证”只指其明确前件下的新证明及本轮向外计算。

## 1. 同一个物理对象与原有限坐标

沿用y=kX、r=|y|、mu=d·y/r。原固定k,d、源中心、a、b=a+2pi、alpha=-1/(ab)、beta及v=1/10不变。
源仍为 a_inc+(u+i/10)b_inc+z p_d。源区间和几何均不是本轮新选参数。

原完整场及内校正为

    U=U512-W,
    W=(D_Gamma+lambda S_Gamma)phi,
    lambda=1/(2a), B_Gamma phi=r_-,
    r_-=Tr_Gamma U512, U|Gamma=0。                            (1.1)

Gamma 是当前真实非球内壁R(q)q，q∈S²。把phi和r_-按q拉回，采用

    H=L²(S²,dOmega/(4pi))。

继承完整C0/旋转证据立即给

    ||r_-||H <= Mr <=3.032434444671e-18,
    ||phi||H <= Mphi <=3.685765565878e-17。                    (1.2)

(1.2)没有假设新的密度解析性，也不需要重求phi。
本轮辅助H范数只用于估计连续矩；原259维有限权和原高块范数没有改变。

第8轮固定比较根记为R_0=b+h_*、R_1=b+h_g，s=h_g-h_*。
h_*属于真实U；h_g属于保存源lambda_g下旧192项背景Bg的实投影根。
两者不被混称物理零壁。比较路径R_t=R_0+t s不被称为物理零路径。

令A=1.0003、K=A/a、B=Kb，B0为父稿固定的准确正有理数，|B-B0|<1e-23。
原外测试p_i,k、1<=k<=258来自Wfin^-1 Rhat[I,-Y]，

    Wfin=diag(8I128,I128,10^6,100,10)。

这些行的符号、原X/Y/源坐标与物理幅度行均保留。d=256是原dotu列，索引从0计数。
第8轮的同一个列准确为

    nu_i=-C sum_(k=1)^258 p_i,k K^k [w^k]
          {P3(x(w))² int_0^1 R_t(x(w))^k s(x(w))dt},
    C=10^6 beta²v, x(w)=(w+w^-1)/2。                         (1.3)

本稿使用(1.3)，不重复其已完成的移动输出/分部积分证明。
那个证明保留了g'Dmu及全部源项；抽出的(1.3)不是新增的自由入射控制。

## 2. 先在合法小圈定义连续矩，不能无证延拓球面辅助场

写P0(zeta)=P3(x(B0 zeta))，其准确Laurent多项式及平方均保留正负幂。
令

    q_i,k=sum_j p_i,k+j [zeta^j]P0², -5<=k<=264,
    L_i(V)=sum_(k=-5)^264 q_i,k B0^k [w^k]V(b,x(w))。        (2.1)

V的系数先在|w|=2上提取。所有本轮使用的出射层势及球面辅助场在这里由完整模式级数定义，
因为2 max(a,max R)/b<1。对于原实际W，已有A_9.92解析延拓，故(2.1)准确等于原B0圈上的连续测试。

球面辅助场不被赋予A_9.92的完整迹。它可能没有该宽度；这里只把已经在小圈提取的有限个Laurent系数
乘B0^k并线性组合。这种有限泛函在下面的H空间中有界。不能把它改写成在B0圈对任意L²载荷求点值。

标准Legendre生成式给

    P_n(x(w))=sum_(j=0)^n a_j a_(n-j) w^(n-2j),
    a_j=binom(2j,j)/4^j。

因此L_i(P_n)=ell_i,n，其中

    ell_i,n=sum_(k=-5)^264 q_i,k B0^k
            a_((n-k)/2) a_((n+k)/2),                        (2.2)

只对n>=|k|且n-k为偶数的项求和。所有q的卷积先准确有理计算，随后先做带符号点积，再取模。
本轮实际存储的是配对系数

    ellbar_i,n=B0^(-n)ell_i,n。

这样不会先把指数小的物理系数向上舍到固定绝对网格，再用巨大的B0^n放大网格误差。
这个规范只改变计算次序，(2.2)的准确函数和实际有限范数均未改变。

## 3. 完整非球内问题与球面参考的准确关系

用mathscr B_R表示(1.1)的边界密度算子拉回H后的实现；它不是原谱通量算子B_R。
用mathscr J_R表示相应完整层势到外半径b的场，用mathscr B_a、mathscr J_a表示参考球半径a的同号层势。
mathscr E_a是参考球的出射Dirichlet传播：第n个Legendre系数乘H_n(b)/H_n(a)。

参考球a只用于这项算子比较，不要求a球包含在真实内障碍物内部。
所有比较先在r>max(a,max R)的共同外域成立，然后只对第2节的合法连续矩使用。

同号跳跃公式与球外唯一性给

    mathscr J_a=mathscr E_a mathscr B_a。

由mathscr B_R phi=r_-可得准确身份

    W=mathscr E_a r_-
        +(mathscr J_R-mathscr J_a)phi
        -mathscr E_a(mathscr B_R-mathscr B_a)phi。            (3.1)

不需要数值构造或估计mathscr B_a^-1；也没有把真实非球Dirichlet问题换成球问题。
右边两个差项全部保留。对L_i作用即可在已定义的有界泛函意义下使用(3.1)。

### 3.1 整个边界核的L²差：近区和远区共同控制

继承真实几何的界d0,d1,d2分别控制|R-a|、|grad_S R|和球面大圆二阶导数。
它们采用父证书已作张量安全放大的准确端点。记

    Rb=a+d0, Rlo=a-d0, D(q)=sqrt(R(q)²+|grad R(q)|²),
    Amax=Rb sqrt(Rb²+d1²),
    dA=max{Amax-a²,a²-Rlo²},
    dD=max{sqrt(Rb²+d1²)-a,a-Rlo},
    dS=max{sqrt(Rb²+(pi d1/2)²)-a,a-Rlo}。

代码对a的区间分别向外取端点。给q,p∈S²，记t=|q-p|、z=R(p)p-R(q)q、s_R=|z|。
真实半径和法向都是实的。由

    s_R²=R(p)R(q)t²+(R(q)-R(p))²,
    |R(q)-R(p)|<=d1*theta, theta<=pi*t/2

得s_R>=Rlo t、|s_R-at|<=dS t。

令tau_R=z·nu_p/s_R²。若R(p)=r、R(q)=r+e、h=(q-p)·grad R(p)，
则其未除D(p)的正常弦分子N满足准确恒等式

    N-s_R²/2=(r+e/2)(h-e)+e h/2。                          (3.2)

近区用|h-e|<=(d1+d2)theta²/2、|eh|/2<=pi d1²t²/4。
远区用|h-e|<=d1 t+2d0、|eh|/2<=d0 d1 t。因而

    |tau_R-lambda| <= cc + min{cn,ca/t+cb/t²},
    cn=[Rb pi²(d1+d2)/8+pi d1²/4]/Rlo³,
    ca=(Rb+d0)d1/Rlo³, cb=2Rb d0/Rlo³,
    cc=dD/(2a Rlo)。                                        (3.3)

这不是由几个正常方向采样推断的界。近区二阶估计和远区一阶/高度估计分别对全部q,p成立。

正号G=exp(is)/(4pi s)的完整单双层组合核，拉回后的非跳跃部分为

    (1/(4pi)) R(p)D(p) exp(i s_R)
               [i tau_R+(lambda-tau_R)/s_R]。

球面核为(1/(4pi))a² exp(iat)i lambda，两个准确的1/2跳跃相消。
因此核差绝对值不超过

    (1/(4pi)){lambda dA+Amax lambda dS t
            +Amax (1+1/(Rlo t))[cc+min(cn,ca/t+cb/t²)]}。   (3.4)

取固定切点delta=1/32，近区用cn、远区用ca/t+cb/t²。
对任意q，有int_(S²)f(|q-p|)dOmega_p=2pi int_0^2 t f(t)dt。
同一主控对交换q,p后仍有效，故行、列绝对核积分均被下式包围；Schur不等式给

    ||mathscr B_R-mathscr B_a||_(H->H) <= epsilon_B,
    epsilon_B=lambda dA+(4/3)Amax lambda dS+(Amax/2)(Jn+Jf+Jc),
    Jn=cn(delta²/2+delta/Rlo),
    Jf=ca[2-delta+log(2/delta)/Rlo]
          +cb[log(2/delta)+(1/delta-1/2)/Rlo],
    Jc=cc(2+2/Rlo)。                                        (3.5)

本轮实际向外验算

    epsilon_B <= .006583485868177089279330580865... <.006584。(3.6)

(3.6)只在本段明确的真实拉回H空间中使用。没有宣称它是两墙形状逆界。

## 4. 不经过未知密度逆的连续矩估计

### 4.1 球面Dirichlet项的准确Hilbert泛函范数

以dOmega/(4pi)归一化，||P_n||H²=1/(2n+1)。因此(2.2)给

    ||L_i mathscr E_a||²_(H->C)
      =N_i²:=sum_(n>=0)(2n+1)|ell_i,n H_n(b)/H_n(a)|²。     (4.1)

这只是标准正交展开中的一个有界泛函范数，不是某个完整大圈迹算子的范数。
球Hankel规范、加法式和Legendre正交参考[SOURCES]；当前配对和余尾在此明确推导。

### 4.2 真实源面积分差，不把源面改成球面

实际轴对称层势的标准Legendre系数为

    c_n^R(b)=i(2n+1)H_n(b)
       < [(R² j_n'(R)+lambda R D j_n(R))P_n
                         -j_n(R)grad R·grad P_n]phi >_sphere。 (4.2)

这是完整Green加法式对真实源面的投影；径向面面积R D和法向一起拉回后准确有
J nu·q=R²、J nu_tan/R=-grad R，故得(4.2)。没有删除切向源项。
球面对应核为a²[j_n'(a)+lambda j_n(a)]P_n。

记

    J_n^abs=Rb^n/(2n+1)!! * exp[Rb²/(2(2n+3))],
    J_n^prime=J_n^abs[n/Rlo+Rb/(2n+3)]。

完整j_n幂级数给|j_n|<=J_n^abs、|j_n'|<=J_n^prime。
其径向ODE准确给(r²j_n')'=[n(n+1)-r²]j_n，所以

    |R²j_n'(R)-a²j_n'(a)| <=d0[n(n+1)+Rb²]J_n^abs。

又||grad P_n||H²=n(n+1)/(2n+1)。因此(4.2)与球面核之差的H范数至多J_n^abs D_n，其中

    D_n={d0[n(n+1)+Rb²]+lambda dA
                 +lambda a²d0[n/Rlo+Rb/(2n+3)]}/sqrt(2n+1)
                +d1 sqrt[n(n+1)/(2n+1)]。                    (4.3)

把(4.3)乘(2n+1)|H_n(b)|时，两个相反阶乘准确消去。
令t=Rb/b、v_n(b)=i b^(n+1)H_n(b)/(2n-1)!!，得

    ||L_i(mathscr J_R-mathscr J_a)||
        <=D_i:=sum_(n>=0)|ell_i,n| t^n/b * |v_n(b)|
                     exp[Rb²/(2(2n+3))] D_n。               (4.4)

三角和(4.4)是对整个源核的有效界，不删除任何n，亦未把phi换成常数。

### 4.3 真实W的矩与正确的实线性投影常数

(3.1)、(1.2)、(4.1)、(4.4)共同给

    |L_i(W)| <= N_i(Mr+epsilon_B Mphi)+D_i Mphi。            (4.5)

原p_i、B0、Legendre系数均为实数，所以系数Schwarz与L_i可交换。
对于实际P_*=(Re_#-(u_*/v)Im_#)/alpha，

    |L_i(P_*W)| <= C_Hilbert |L_i(W)|,
    C_Hilbert=sqrt(1+(|u_*|/v)²)/|alpha|。                    (4.6)

(4.6)使用实线性泛函的欧氏长度；并非把Re/Im当作彼此独立绝对误差后再相加。
此处没有改动原有限Wfin范数。

### 4.4 所有模式与明确完整余尾

实际直接配对n=0,...,319。对n<256，使用第2轮已保存的完整v_n(b)/v_n(a)实虚区间。
实a处|v_n(a)|>=1且|v_n(a)|<=exp(a)。对n>=256，继承完整偶/奇级数给

    |v_n(b)|<=V_n:=1+49/[2(2n-1)(1-49/(2n))]+2^(-(n-64)),
    |v_n(b)/v_n(a)|<=V_n。                                  (4.7)

正的奇部上界始终保留。V_n随n递减；N=320时令Vtail=V_N。
由a_j<=1，给n>=N定义

    Q_i,N=sum_(k=-5)^264 |q_i,k| B0^(k-N),
    |ellbar_i,n| <= Q_i,N B0^(N-n)。                         (4.8)

于是(4.1)的全部剩余平方和小于

    [Q_i,N q(qB0)^N Vtail]²
       { (2N+1)/(1-q²)+2q²/(1-q²)² }, q=a/b。               (4.9)

对于(4.4)，以1/sqrt(2n+1)<=1和sqrt[n(n+1)/(2n+1)]<=n+1控制D_n，得

    D_n<=a2 n²+a1 n+a0,
    a2=d0,
    a1=d0+lambda a²d0/Rlo+d1,
    a0=d0 Rb²+lambda dA+lambda a²d0 Rb/3+d1。

所以完整尾至多

    Q_i,N (tB0)^N Vtail exp[Rb²/(2(2N+3))]/b
       *{ (a2 N²+a1 N+a0)/(1-t)
            +(2a2 N+a1)t/(1-t)²+a2 t(1+t)/(1-t)³ }。        (4.10)

所有320以后模式均由(4.9)--(4.10)支付；N不是新的物理高块截点，原高块仍从128开始。
配对幂的次序避免固定绝对舍入被指数放大。全部有限配对的上下整数端点另存完整JSON。

把(4.5)--(4.10)作用于原259行后，乘C=10^6 beta²v，实际得到

    max_i C |L_i(P_*W(b,.))| <= .81615468634695199327...,
    C |L_256(P_*W(b,.))| <= .09580152511217021944...。        (4.11)

这里是整个真实W的矩的模上界，不是未知phi矩的带符号数值。
不同模式、真实源面与完整边界密度算子的影响均在其中。

## 5. 从W的连续矩回到原nu：根方程、源差、有限表示与径向余项全保留

需要比较的不是任意根差，而是同一Bg、同一原真根R_0及Bg根R_1。
令f_g=P_g Bg、d_g=partial_r f_g。在每个第8轮已经合法的固定圈|w|=B0 rho上，

    0=f_g(R_1)=f_g(R_0)+d_av s,
    d_av=int_0^1 d_g(R_0+t s)dt。

原真实U与192项背景的准确关系给

    f_g(R_0)=P_*W(R_0)-P_*Delta(R_0)+e_source,
    e_source=[P_g Bg-P_*B_lambda*](R_0)。

所以准确有

    s+P_*W(b)=(1-d_av)s+P_*Delta(R_0)-e_source
                                  -P_*[W(R_0)-W(b)]。       (5.1)

(5.1)保留完整校正W，已识别的512--192表示差Delta，以及原实际源到保存源的投影变化。
它没有在原真根上使用通常不成立的P_g Bg=0。

### 5.1 根方程导数用保存的连续系数，不粗用统一0.00033

第6轮raw保存了Bg在b处的全部0..255个、以S=10.7加权的
P_g Bg_r-1的Legendre系数区间a_n，以及整个平面波n>=256尾T_P。
这些仅是显式背景的系数；不把h_*延拓到E_10.7。
对sw=B0 rho<9.92，在第8轮完整径向管上有

    q_rho= sum_(n=0)^255 |a_n|(sw/S)^n
           +T_P(sw/S)^256+hbar M_rr(rho),
    |d_g-1|<=q_rho。                                         (5.2)

hbar=h0+2e-12，M_rr(rho)直接取第8轮对该乘积域给出的Bg投影二阶导数界。
整条径向线段均在同一域内。(5.2)对所有使用的圈严格小于0.001。

令s_rho为原第8轮完整根差上界，omega_rho为第2轮完整W_r界，Delta_rho为第4轮完整表示值界。
原source_rho也直接取第8轮已支付的完整源差。由(5.1)，

    e_rho=q_rho s_rho+C_P(h0 omega_rho+Delta_rho)+source_rho,
    C_P=(1+max|u_*|/v)/|alpha|,
    |s+P_*W(b)|<=e_rho。                                     (5.3)

所有借用的w域覆盖固定B0 rho在本轮逐圈核对；径向线段包含在原全圆盘界内。

### 5.2 R_t^k和B/B0也不能偷偷取为常数

记gamma>=|B/B0-1|、hbar>=|R_t-b|。在(1.3)中把
(B/B0)^k int(R_t/b)^k s dt替换成s时，整个误差至多

    [(1+gamma)^k(1+hbar/b)^k-1]s_rho。

所以对每个k=1,...,258，原nu与C L_i(P_*W(b))之差的系数主控为

    e_k=min_rho C rho^(-k) Pabs(B0 rho)²
       {e_rho+[(1+gamma)^k(1+hbar/b)^k-1]s_rho},
    Pabs(sw)=(5/16)(sw³+sw^-3)+(3/16)(sw+sw^-1)。             (5.4)

min只选择11个分别已经合法的连续圈上界；没有抽查少数方程或删除负Laurent项。
完整列的每个分量因此满足

    |nu_i|<=n_i:=C C_Hilbert[N_i(Mr+epsilon_B Mphi)+D_i Mphi]
                                      +sum_k |p_i,k|e_k。     (5.5)

程序按(5.5)计算所有259行，给

    max_i n_i=.818633107952296760973228028909...,
    n_256=.096041875015178781413848912602...。                  (5.6)

(5.5)的根比较余项最大约.002478421606，其余是(4.11)的完整W矩。
对相应全部成分的有理分数、逐圈值和逐行分解均已写入raw。

## 6. 原秩一分母现在通过；其余误差不能隐含消失

### 定理6.1：原源列的完整秩一因子

在本稿列明的继承PDE前件下，第8轮实际nu满足(5.6)。因此

    .903958124984821218586151087397... <=1-nu_256
                         <=1.096041875015178781413848912602...。

由直接乘法，Pnu=I-nu e_256^T的双侧逆准确为

    Pnu^-1=I+nu e_256^T/(1-nu_256)。                         (6.1)

其第256行只有对角因子1/(1-nu_256)，其余第i行的绝对行和至多
1+n_i/(1-n_256)。故

    ||Pnu^-1||infinity
       <=1.905609546864842672144115346760... <1.905610。       (6.2)

同样det(Pnu)=1-nu_256>0，但这只证明该秩一因子的符号，不搬运整个物理导数的全局取向。
原dotu列完整保留，全部源方程未减少。父稿较宽对称区间仍为旧上界，并未因本轮改进而变成伪造的历史通过记录。

### 定理6.2：已连接中心通道经过新准确逆后的预算

第8轮已证的准确带符号关系是

    A_phys-A_tab+nu e_256^T=E_known,
    sum_j |(E_known)_ij|<=e_i。

这里A都是原有限预条件/有限权下的驻定中心；A_tab内含准确试探和准确节点规则，仍不是旧机器数组。
本轮不改e_i定义或重新支付其旧通道。由(6.1)逐行得

    sum_j |(Pnu^-1 E_known)_ij|
        <=e_i+n_i e_256/(1-n_256)。                         (6.3)

实际对全部259行计算，最大值为

    .457592696848199306315262762826... <.457593<.46。         (6.4)

这是在保留原nu之后，对原已知误差的一项真正有界重新预条件。
不是把nu当自由可调数，更不是先令它为零而使用第8轮的.354184。

若将最终原预条件Schur写成Pnu+E_known+E_missing（具体误差符号可吸收到E中），
总门必须仍控制Pnu^-1 E_missing。仅当完整同空间总误差小于1时，才可宣布完整Schur可逆。
E_missing仍包括连续内相位/物理幅度到数组、准确记录表到机器数组，以及完整高反馈。
本稿没有认证这些量。不能用(6.4)<1越过尚未计算的项。

## 7. 原问题状态和下一准确义务

本轮将一个实际未通过的有限源单位门变成了通过：
同一个nu、同一个原dotu坐标、同一个有限权下，分母1-nu_256严格为正，准确秩一逆有界。
这不是新根、小残差或另一个抽象相容判据；它已经作用于当前259条实际预条件行。

完整物理关系继续为

    r=C-DX, s_dual=B-YD,
    S_phys=S_stat-s_dual D^-1r,
    r_f=f_H-Dx_f,
    f_eff=q_stat-s_dual D^-1r_f。

本稿的Pnu^-1不替代D^-1或S_phys^-1。原128高块、22.318常数及其归一化不改变。
原右端试设1e-9分配的未通过事实保持；本轮没有用新的列包含宣称Newton步大小已验。

下一项可以使用(6.1)--(6.4)保留下来的完整预算处理剩余连续评价和原全反馈，
不必再把第8轮的约1477分母包围当作无法使用秩一逆的障碍。
仍需全连续r、s_dual、r_f和驻定中心共同验收，随后还有合法移动域的非线性收敛。
原当前点不是F=0；辅助源未消失；没有原纯平面波双零壁或全类别唯一性候选。
(DE)r、g'Dmu、(Dw)g、DB/DQ、物理幅度高反馈和全部c_fin=0条件均不因本轮估计被删除。

## 8. 实际执行和复核范围

新接受程序只读取固定原字节，使用标准库整数/Fraction和原512位向外标量原语；不调用任何父程序main。
实际形成259x320组有符号连续测试/Legendre配对区间，并加上所有n>=320尾。
注意：这些是测试权与标准模式的带符号系数，不是未知密度或nu本身的带符号数值。
未知phi未求解；原根、原节点、原拟合、旧矩阵逆和RH均未运行。

34项必需严格比较通过。另一个程序执行6076项有限准确有理回归，检查正常弦分子、源面积分拉回、
Hilbert投影、完整Laurent配对、Bessel ODE系数、无穷几何和、有限根差原函数及秩一双侧逆。
回归只检查实现与有限代数，一般PDE/全模态证明由正文及明确前件承担，不是独立审查。

两个程序各在两个输出目录完整执行；实际退出码、原始输出、最终代码哈希和逐文件比较见REPLAY.json。
为避免重复大文件，导出一套完整数值JSON以及两次日志；第二套相同JSON的原哈希保留。
不是只有哈希而没有数值内容，每个数值对象都在run1中有完整原件。

网页仅导出符合WEB_GIT_PAYLOAD_V1的增量，不读权限、不写GitHub、不创建发布器、不进行旧归档恢复。
必要未回读前件按原字节随包携带；旧已发布前件按固定SHA/路径/哈希引用。导出后PUBLISH_PENDING。

```text
ORIGINAL_ROOT_RANKONE_COLUMN_FULL_INCLUSION=LT_0_818634
ORIGINAL_SOURCE_DIAGONAL_MODULUS=LT_0_096042
ONE_MINUS_NU256=STRICTLY_POSITIVE_GT_0_903958
EXACT_RANKONE_FACTOR_INVERSE=LT_1_905610
KNOWN_CONNECTED_ERROR_AFTER_RANKONE_INVERSE=LT_0_457593
UNKNOWN_DENSITY_SIGNED_MOMENTS_COMPUTED=false
FULL_CONTINUOUS_FEEDBACK=NOT_CERTIFIED
FULL_PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=9/20
WEB_SESSION_STATE=CONTINUE
```

准确父文件、公开标准恒等式来源和输入身份见SOURCES.md及INPUT_FILES.json。
