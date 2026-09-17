# GOAL20B / outer_continuous_nodes_v001
# 第6轮：旧外节点的完整连续验收、有限背景根的解析延拓与259行外部评价通道

日期：2026-09-16。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=6/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/inner_geometry_transport_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 准确完成层级

本轮不重拟合场、不重求辅助分岔根、不更新第一批第9轮的实际端点 P_*。
该端点完整内迹零、完整外迹严格非零，原固定 k,d、混合源和物理 Legendre36 幅度均保持。

本轮直接使用第5轮的比较对象：原192项背景 B_g、保存的准确十进制源 lambda_g、原准确 a,b,alpha,beta，
以及完整投影根 h_g。新增完成的是：

1. 对保存的1024个旧外节点，包围它们与这个**同一连续投影根**的误差；
   513个标签直接作完整区间求值，另511个由准确 Schwarz 对称及保存数据的反射缺陷补齐。
2. 包围旧表中的 m、d、Hc、Q_r、transport、g 与连续背景根数据的差。背景数据误差和节点位置误差分开，
   两者都是上界，不能把较宽的数据包围解释为已证的非零偏差。
3. 对 B_g 单独构造 A_10.7 中的同一个 h_g，并用合法的相位环带控制原1024点规则的正、负两侧混叠。
   此扩域**不属于未知的真实几何 h_***，不把临界无限输入点求值变成有界。
4. 对原固定有限支撑试探 J=[I;-X] 和原259条预条件外行，完整连续评价到下文精确定义的记录表实现之间，

       eta_outer_evaluation < 0.007025 < 0.01。                    (0.1)

   同一外驻定右端通道小于1.321e-12。

**没有完成：** 原真外根/源到比较根/保存源的整个外 Schur 转移，内相位与物理幅度的连续求积，
旧舍入常数和旧有限算术相对于准确试探的误差，全部连续正/伴随高反馈，完整物理 Schur 或非线性闭合。
所以(0.1)不使第5轮的0.232成为总中心界，也不能直接给旧771维数组盖物理验收章。
本轮没有新的 F=0、全部 c_fin=0 或纯平面波终端。

## 1. 不改变的对象与这次真正计算的对象

令 r=k|X|，mu=d·X/|X|，v=1/10，A=1.0003，K=A/a。沿用原准确关系 b=a+2pi、alpha=-1/(ab)，
以及 beta=phi3'(b)。文件头中的舍入 a_g,b_g,alpha_g,beta_g 不被认作这些准确常数。

保存源 u_g,z_g 是 generator_input.txt 的准确十进制数。它们不替代实际 P_* 的源区间。

    c_g=u_g+i v,
    B_g(r,mu)=phi0(r)+c_g phi3(r)P3(mu)+z_g exp(i r mu)
         +sum_(n=0)^191 (s_n0+c_g s_n1+z_g s_n2) psi_n(r,mu),
    psi_n=A^-n sqrt(n+1/2) H_n(r)/H_n(a) P_n(mu)。                (1.1)

s_nj 是原 head128_source_outgoing.txt 的原字节。H_n=j_n+i y_n，是真正出射球 Hankel。
共同辅助项及整个平面指数没有截成许可入射模型。

    P f=(Re_# f-(u_g/v)Im_# f)/alpha,
    I f=Im_# f/v,
    Q f=I f-beta P3 P f。                                     (1.2)

# 一律是物理函数的系数 Schwarz：先分解函数，再解析延拓到复杂 r,mu。
不能对复杂目标点使用普通点态实部。

第5轮已经在 A_H、H=9.92 中证明唯一比较根

    P B_g(b+h_g(mu),mu)=0,
    ||h_g-h_*||A_H <=2e-12,
    ||h_*||A_H <=2.3704443992397601e-10。                       (1.3)

它只有一个实投影条件，未证明复迹零或内壁迹零。本稿使用(1.3)，不重新运行其旧程序。

比较根的相位标签仍由同一个 K 定义：

    w_g=K zeta [b+h_g(x(w_g))],
    x(w)=(w+w^-1)/2, zeta_l=exp(2pi i l/1024)。                 (1.4)

对每个标签记原记录为 (rhat_l,what_l)。两个被读取的旧表中这两列逐项相同；程序检查此身份。
记录表其余列为 mhat,dhat,Hhat,mrhat,that,ghat；mrhat 表示 Q B_{g,r} 的旧近似，不是 I B_{g,r}。

所有旧路径、原字节数和SHA在 INPUT_FILES.json、ROW_INPUT_FILES.json 中。
父PDE证明仍按作者候选前件使用；本轮不是独立审查。

## 2. 513次直接完整求值及准确反射补齐

### 2.1 稳定的完整球函数评价

设

    v_n(r)=i r^(n+1) H_n(r)/(2n-1)!!=exp(i r) w_n(r),
    w_n(r)=sum_(j=0)^n [2^j n!(2n-j)!/((n-j)!(2n)!j!)](-i r)^j。

准确有

    w_0=1, w_1=1-i r,
    w_(n+1)=w_n-r² w_(n-1)/[(2n-1)(2n+1)]。                  (2.1)

n>=1 时 v_n'=r v_(n-1)/(2n-1)，n=0时 v_0'=i v_0。
在外点写 d=r-b，由 b-a=2pi，指数比准确为 exp(i d)，不数值相减两个接近2pi的相位。

实现先配对径向与角向增长：

    psi_n=(a/r)[a w/(A r)]^n sqrt(n+1/2)
                           exp(i d) w_n(r)/w_n(a) L_n(w),
    L_n=P_n(x(w))/w^n。                                       (2.2)

L_n 与 P_n'/w^n 使用准确的归一化 Legendre 递推。不得先计算极小 q^n、向外舍入到固定网格后，
再乘巨大 w^n。一个初始标量 Cauchy 界确因未先配对而过宽，被拒收；最终所有这些幂已在乘积中配对。
这不是把极小尾设置为零，也没有改变数据或门限。

对于反射场，同一复杂 r,mu 上独立使用 exp(-i d) 及多项式 w_n^-(r)；
其分母为 w_n^-(a)，系数采用 conjugate(s_n0+c_g s_n1+z_g s_n2)。由这两条解析表达形成 Re_#、Im_#。
没有把一个已算复杂值的普通共轭当成反射场。

整个 exp(±i r mu) 用缩放后的160阶指数级数和完整剩余尾包围。若缩放后 |z|<=t<=1/2，则

    |exp z-sum_(j=0)^160 z^j/j!|
       <=t^161/[161!(1-t/162)]。

加回此余项后再逐次平方。所有操作采用512位二进制整数端点；有理输入先向外包围。

### 2.2 辅助径向函数不是旧的截断 Taylor

用原 phi_l(b)=0、phi_l'(b)=alpha 或 beta，以及

    r² phi_l''+2r phi_l'+[r²-l(l+1)]phi_l=0

生成到10阶的准确系数。若 f_l=phi_l/phi_l'(b)=sum f_j d^j，f_0=0,f_1=1，则

    b²(n+2)(n+1)f_(n+2)
     =-2b(n+1)² f_(n+1)-[n(n+1)+b²-l(l+1)]f_n
                               -2b f_(n-1)-f_(n-2)。         (2.3)

负下标为零。在 |d|<=1/100 上，径向ODE的全积分主控给

    sup|f_l| <= delta/[1-2delta/(b_lo-delta)
                         -delta²(1+12/(b_lo-delta)²)] = M_phi。

令 t=|d|/delta，则所省的全部值尾和一阶导数尾分别不超过

    M_phi t^11/(1-t),
    (M_phi/delta)t^10(11-10t)/(1-t)²。                         (2.4)

程序对每次复杂 d 使用这些完整尾。Q 的辅助项是
beta(f_3-f_0)P3，其0、1、2阶系数准确为零；先进行这一系数相消，再加入两条完整余项。

### 2.3 根位置的严格恢复

由(1.3)及准确连续函数的 Cauchy 主控，程序在

    |r-b|<=3e-10, mu∈E_9.92

取得

    |1-P B_{g,r}| <=q_point<0.000327606。                    (2.5)

具体实现不是把第5轮整函数球的导数界无证搬到任意点：先在 |r-b|<=.001 的整个 A_9.92 中
以完整192项和完整平面指数包围 P B_g 为 M_P，再用

    |P B_{g,rr}|<=2M_P/(.001-3e-10)²

控制到任意标量径向线段的差；和第5轮在 h_* 上的导数界相加，得到(2.5)。

对旧节点先真正求值

    epsilon_l=|P B_g(rhat_l,x(what_l))|,
    epoint_l=epsilon_l/(1-q_point)。                          (2.6)

因为 h_g 和 rhat_l-b 均落在(2.5)的径向盘，
|h_g(x(what_l))-(rhat_l-b)|<=epoint_l。

相位固定点在 |w-(Ab/a)zeta_l|<=1e-8 的盘内全纯、自映；
取 w-Cauchy 半径.001，完整 Lipschitz 界小于3.392659e-7。所有圆盘均严格位于 E_9.92 的相应 Laurent 环域。
故若

    tau_l=|what_l-K zeta_l rhat_l|,

则

    e_w,l=(tau_l+K_hi epoint_l)/(1-L_phase),
    e_r,l=(e_w,l+tau_l)/K_lo                                  (2.7)

分别包围旧节点到准确相位根的 w、r 误差。输入的单位根由完整指数余项及有理 pi 包围取得。

在(2.7)所给的两个复杂矩形盒上重新评价完整 B_g，得到 d,m,Q_r,Hc,transport,g 等的联合区间。
其中

    h_mu=-P B_{g,mu}/d,
    m=Q B_g=I B_g（只在准确根上使用该等式）, d=P B_{g,r},
    g'=Hc' m+Hc(Q B_{g,mu}+Q B_{g,r}h_mu),
    transport=chi g', chi=S/[r-S h_mu], S=(w-w^-1)/2。         (2.8)

所有外根移动、源投影和角全导数在(2.8)中保留。

### 2.4 全1024标签和反射缺陷

直接计算标签0,...,512。投影后函数、其根 h_g、Hc及上述数据具有系数实结构，所以

    w_g(conjugate(zeta))=conjugate(w_g(zeta))

及对应数据反射准确成立。对其余标签 l，取 j=1024-l；旧记录不被假定逐字反射相等，额外支付

    |what_l-conjugate(what_j)|,
    |rhat_l-conjugate(rhat_j)|。

所有511个反射缺陷逐项以原准确小数计算。数据比较直接使用已验证真值盒的反射与对应旧行相减。
因此全部1024标签均有证书，而非只抽查半圈。

最终统一上界：

    max_l |w_g(zeta_l)-what_l| <9.465e-33,
    max_l |r_g(zeta_l)-rhat_l| <5.177e-33。                    (2.9)

全部真根盒重新求值所得的投影残差盒均包含零，这是附加一致性检查，不用它替代(2.6)--(2.7)的存在论证。

旧数据误差的安全上界为：

| 数据 | 全1024标签上界 |
|---|---:|
| m |4.598e-20|
| d |3.315e-22|
| Hc |2.753e-32|
| Q_r |1.215e-18|
| transport |9.431e-20|
| g |1.780e-21|

这些是完整区间评价的上界，可能包含区间依赖造成的过估计；未证明实际误差达到该量级。
节点很准不能代替数据误差的单独估计。

## 3. 原259条行的明确有限节点数据通道

### 3.1 行、列及两个被比较的有限实现

保持原 X,Y,Rhat 和有限权

    Wfin=diag(8I128,I128,10^6,100,10)。

J=[I;-X]的259条试探 V_j，出射支持为0,...,255，并保留原 dotu=phi3 P3 特解及两个完整平面源方向。
这是固定试探的支持，不是物理场或完整高逆的模式截断。

第i条外预条件测试的系数为

    p_i,m=Rhat_(i,128+m-1)/w_i,             1<=m<=130,
    p_i,m=-(Rhat Yrow)_(i,128+m-131)/w_i, 131<=m<=258。

先准确做整数点积，再取 U_i=sum_m|p_i,m|。所有259行与原有限证书的数组哈希重新绑定。

在比较根上用完整 Bg 数据，写

    K_g=Hc beta P3+(Hc Q_r+transport)/d,
    C_g=(K_g/alpha-beta vP3)m,
    G_g(V)=Hc I V-K_g P V+C_g dotu。                          (3.1)

(3.1)准确等价于含外根速度和 chi g' 的原行，不删除离零源项。

定义 A_g 为这259个**连续外相位行贡献**的预条件矩阵：

    (A_g)_ij=w_j sum_(m=1)^258 p_i,m [zeta^m]G_g(V_j)。       (3.2)

内实性和物理幅度不在这次外部变化中再次改变。

定义 A_tab：在旧 rhat_l,what_l 处，以原准确 a,b,alpha,beta,u_g 评价同一完整试探 V_j；
但背景标量使用原表 mhat,dhat,Hhat,mrhat,that，P3 使用 x(what_l)。按(3.1)的代数重组并用
准确单位根作1024点离散系数，再作用同一个 p_i。若需要实矩阵，最后取实部不增大所证误差。

**A_tab不是已保存771维数组。** 后者还使用舍入常数、有限函数评价和有限算术FFT；本轮没有把这些差置零。
A_tab也不是将固定节点规则延伸到所有无限高输入的算子：这里始终只作用于给定259个有限支撑试探。

### 3.2 背景标量替换及节点移动

先在准确根节点保持 V_j 不动，把背景标量换为记录表。
逐节点以(3.1)的完整分式算出 delta_H,delta_K,delta_C，所有分母下界均验证大于.9。
不从“节点距离小”推断它们自动相等。

设 T_I、T_P 为 sum_j w_j|I V_j|、sum_j w_j|P V_j| 的完整圈上界，则

    eta_data,i <=U_i(max delta_H T_I+max delta_K T_P+10^6 max delta_C)。 (3.3)

T_I,T_P保留同一 c_g 方向的准确相消。若规范模式 psi_n 的系数实/虚迹上界为 a_R,n,a_I,n，则

    |P Vscr[x+c_g y]|
       <=sum_n [(a_R,n+|u_g|a_I,n/v)|x_n|
                       +|c_g|² a_I,n|y_n|/v]/|alpha|,
    |I Vscr[x+c_g y]|
       <=sum_n [a_I,n|x_n|/v+(a_R,n+|u_g|a_I,n/v)|y_n|]。     (3.4)

0..255的全部模式均使用完整有限Hankel递推和径向全余项。两个原平面方向完整保留，dotu特解的投影
和原源权10^6亦保留。这个权是线性坐标单位，不是允许物理源改变10^6。

随后将试探从准确根节点移到记录节点。通过全乘积域中的径向和角导数，支付

    |delta V_j|<=e_r |V_{r,j}|+e_mu |V_{mu,j}|,
    e_mu<=(1+w_min^-2)e_w/2。                                (3.5)

所有模式的导数主控包括 n=0 与低源模式，不使用仅适用于 n>=128 的界。
最后还显式支付 P3(x(w_g)) 到 P3(x(what)) 的变化：

    delta_K=Hhat beta delta_P3,
    delta_C=beta(Hhat/alpha-v)mhat delta_P3。                  (3.6)

不能在试探移动后遗漏这个背景多项式坐标变化。

全259行的实际结果：

    eta_sample_data <0.007020669295,
    eta_sample_position（包括(3.6)）<2.034e-10,
    eta_sample_combined <0.007020669498。                      (3.7)

最大行163（0起算）。这是准确根上的有限节点公式到 A_tab 的界，还没有使用连续求积误差。

## 4. 有限背景根自身的更宽域，以及原1024点规则的连续误差

### 4.1 更宽域只属于 Bg 的投影根

本节并不赋给真实物理端点 h_* 一个更宽解析域。只对已经显式给出的有限背景 Bg，
在 A_S、S=10.7 中，以0为中心取

    ||h||A_S<=r_s=2e-7,
    T(h)=h-P B_g(b+h)。                                      (4.1)

在 b 上直接组合完整平面波与192项出射系数，而不是以很大的独立模界估计它们的差。
平面波的完整Legendre展开为

    exp(i b mu)=sum_(n>=0)(2n+1)i^n j_n(b)P_n(mu)。

0..255用完整球Bessel幂级数及其余项包围；n>=256的整个尾单独保留。
实现直接计算 S^n j_n(b)，不先让 j_n 下溢后再乘 S^n。
由P_n的正Chebyshev系数及 ||P_n||A_S<=S^n，得到

    ||P B_g(b)||A_S <1.396378e-7,
    ||1-P B_{g,r}(b)||A_S <0.003710411。                       (4.2)

完整大阶尾可直接复算。若

    J_n^+=(b_hi S)^n/(2n+1)!!,
    t=b_hi S/(2N+3)<1, N=256,

则 J_(N+l)^+<=J_N^+ t^l。j_n的全部级数绝对和由
exp[b_hi²/(2(2n+3))]主控，以1/(1-x)向外包围这里的指数。
(2n+1)和径向导数多项式的无穷和均使用sum t^l、sum l t^l、sum l²t^l，未把尾设零。

在 ||h||A_S<=.01 的整个球上，以完整函数证明 ||P B_g(b+h)||<=M_P。
对任意较小 h，再作标量常数径向平移的Banach值Cauchy积分，得到

    ||B_{g,rr}^P(b+h)||A_S<=2M_P/(.01-r_s)²。

这里二阶Fréchet导数是这个系数函数乘两条方向，不需要把一般Banach极化常数无证取为1。
因此

    q_s=||1-P B_{g,r}(b)||+2M_P r_s/(.01-r_s)²
                                             <0.022793796,
    eta_s+q_s r_s <1.441966e-7 <2e-7。                         (4.3)

(4.3)给完整A_10.7根。它与第5轮 h_g 相同：两根在 E_9.92 上均落在 |h|<=r_s 中，
而该整个径向盘上导数缺陷由 q_s<1 控制；对两根间的线段积分即可得逐点唯一性。
于是这里得到的是同一 h_g 的延拓，不是另选一张较方便的根，也不是新的物理双零壁。

### 4.2 合法相位环带和完整移动项

取

    1/2<=|zeta|<=107/100,
    |w-(Ab/a)zeta|<=.001,
    w-Cauchy半径=.04。

程序验证整个盘及其Cauchy圆盘均在 E_10.7 的 Laurent 环域内，且 |w|>1。
相位固定点自映，Lipschitz上界小于7.594e-6。唯一性使单位圈上的根就是第2节所认证的比较根节点。
这一步只延拓明确的Bg根分支，未把较大圈作为真实原点的传播空间。

在整个环带，完整 Cauchy 界控制 m=I Bg、I B_{g,r}、d、h_mu及g_mu'；
原 chi=S/(r-S h_mu) 的分母经严格正性验证。定义

    H=max|Hc|,
    K0 >= |(Hc I B_{g,r}+chi g')/d|,
    C0 >= |(K_g/alpha-beta vP3)m|。

按全259个试探和权求和，得到整个环带上的

    sum_j w_j |G_g(V_j)| <= M_G。

其中 V_j 始终保留其整个原特解以及定义中的0..255出射支持；chi g'和离零源项均在 M_G 中。
原实际物理场的无限校正没有因此被截断；本节讨论的是明确的中间有限背景/有限试探组合。

### 4.3 原连续系数与有限求积的全双侧差

对每个固定 V_j，f=G_g(V_j) 在上述环带全纯，负Laurent频率仍然存在。
原单位圈 Q=1024 的准确节点公式满足

    D_Q,m f-f_m=sum_(l>=1) f_(m+lQ)+sum_(l>=1) f_(m-lQ)。     (4.4)

以外圈 r_+=1.07、内圈 r_-=.5 分别取Cauchy界。1<=m<=258时，全259行的矩阵误差不超过

    max_i U_i M_G [t_+/(1-t_+)+r_-^-258 t_-/(1-t_-)],
    t_+=r_+^-Q, t_-=r_-^Q。                                  (4.5)

外圈因子 r_+^-m<=1被安全放大为1；内侧巨大 r_-^-258 与整个 t_-相乘后保留，未删负频。
准确有理验算给

    eta_continuous_quadrature <2.727e-8。                      (4.6)

(4.4)--(4.6)只用于已固定的有限试探族，不是将原单位圈节点公式延伸到任意无限高输入。
因此不违反第一批第19轮所揭示的临界伴随采样障碍。

### 定理4.1（本轮完整外部评价通道）

A_g 为(3.2)，A_tab为第3.1节精确定义的准确记录表实现，则在原全部行与有限权下

    ||A_g-A_tab||infinity
      <0.007020696766 <0.007025 <0.01。           (4.7)

该界包含完整节点误差、背景标量误差、P3坐标移动，以及原1024规则的全部正/负频混叠。
它不是针对仅抽查几条行的经验误差。

(4.7)也不是 S_stat(M_phys)-旧hatS 的总界。它不包含原真根/源到比较根/源的外部转移，
也未包括旧程序的舍入常数、有限函数算术与FFT相对于 A_tab 的误差。

## 5. 同步的驻定右端及仍未完成的完整方程

沿用原x_f，不重求高右端。比较外部贡献

    q_g^out = E_out[-g_g-G_g(V_xf)],
    q_tab^out =同一规则下的[-ghat-G_tab(V_xf)]。

节点/背景通道用第3节的准确差，但换成这个固定 V_xf；其dotu为0。
连续求积部分另用相同合法环带中 g_g 和 V_xf 的完整界，而不是只估计g后删去算子项。
实际有

    ||Wfin^-1 Rhat(q_g^out-q_tab^out)||infinity <1.321e-12。    (5.1)

这是新增的比较背景外部评价通道，不降低或撤销第3轮的原物理背景右端<1.236e-8上界。
原试设1e-9分配仍未通过；全部高反馈 sD^-1 r_f 未被(5.1)覆盖。

目前此前已闭合链止于 M_ic：内实性及幅度已转到保存中心，外部行仍在原真几何/源/根上。
本轮闭合的外部评价链起于 Bg 的精确投影根。因此不得把两段之间尚未完成的外根/源桥默认为0。
可以准确列出后续的望远镜分解，但缺项必须仍列缺：

    原物理M → M_ic                        已有<0.232的对应中心通道；
    M_ic外部 → Bg比较根/保存源外部        未验完整中心转移；
    Bg连续外部 → 准确记录表实现           本轮(4.7)；
    准确记录表 → 原机器数组               旧常数/算术/FFT差仍待验；
    内连续行及物理幅度 → 原数组           尚待相应连续求积/评价验收。

完整真实Schur始终是

    r=C-DX, s=B-YD,
    S=S_stat(M_phys)-sD^-1 r,
    r_f=f_H-Dx_f, f_eff=q_stat-sD^-1 r_f。                     (5.2)

原D的128高截点与22.318逆界仍限于原p=0、权8实现；(4.7)不使(5.2)的连续残差消失。
线性门之后仍须真实移动域中的联合非线性收敛、全部c_fin=0及原纯平面波端点。
V_M-Ee_M-(DE)[h]r_M、g'Dmu、(Dw)g、源—几何混合及DB/DQ均继续保留。
没有新的物理步、混合源零点、可达源区间或原题终端。

## 6. 实际执行和可复核边界

- 513标签直接计算、511标签准确反射；每个原标签的结果都写入all_outer_nodes.json。
- 所有15份成功直接计算块均保留。整批513节点没有被声称全部重新计算第二次：只对预定8个标签
  0,64,128,192,256,320,384,512作了第二次直接求值，逐节点全部字段相同。
- 聚合/反射、全259行数据通道、完整有限试探求积证书和2715项有限精确回归，均实际执行两次，JSON逐字节一致。
  聚合第二次复用相同直接节点记录，不冒称是第二次全节点求值。详见REPLAY.json。
- 接受运算为标准库整数/Fraction和向外512位实/复区间。没有浮点矩阵逆、密度拟合、旧求根、RH或独立代理。
- 单次长前台节点调用曾中断，未产生完整接受JSON；最终采用有限完成块，缺失标签不能靠恢复计数补齐。
  初始未配对标量幂的过宽界被拒收；扩域根初试半径1e-5不满足预设q<.1目标，改用同一函数的2e-7球后通过，
  数据和该目标不变。没有从失败/中断运行接受物理解。

导出遵守WEB_GIT_PAYLOAD_V1，只新增本版及允许的入口；前轮直接文件按原字节附带，旧已发布依赖按固定提交引用。
网页版未执行GitHub写入、权限检查、归档恢复或本地RH。EXPORT_READY不等于PUBLISHED。

```text
ALL_1024_STORED_OUTER_LABELS=ENCLOSED_AGAINST_EXACT_BACKGROUND_PROJECTED_ROOT
DIRECT_NODE_EVALUATIONS=513
SCHWARZ_COMPLETED_NODE_LABELS=511
EXPLICIT_BACKGROUND_ROOT_EXTENSION=A_10_7_RADIUS_2E_MINUS_7
TRUE_PHYSICAL_ROOT_DOMAIN_ENLARGED=false
FINITE_TRIAL_CONTINUOUS_OUTER_EVALUATION_CHANNEL=LT_0_007025
NEW_OUTER_EVALUATION_RHS_CHANNEL=LT_1_321E_MINUS_12
TRUE_ROOT_SOURCE_FULL_SCHUR_TRANSFER=NOT_CERTIFIED
OLD_FLOATING_ARRAY_PHYSICAL_IDENTITY=NOT_CERTIFIED
FULL_CONTINUOUS_FEEDBACK=NOT_CERTIFIED
PHYSICAL_SCHUR_AND_FULL_DF_INVERSE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=6/20
WEB_SESSION_STATE=CONTINUE
```
