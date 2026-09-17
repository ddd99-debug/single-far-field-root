# GOAL20B / representation_bridge_v001
# 第4轮：当前512项表示到原192项表示的准确出射桥接与完整驻定中心误差

日期：2026-09-16。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=4/20
TOTAL_RESEARCH_REPLIES=20
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
DIRECT_PREDECESSOR=GOAL20B_20260916/zero_trace_moments_v001
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 本轮关闭的具体义务

第3轮已将完整物理背景数据到同一512项有限背景的驻定中心误差控制到0.228282以内，
但该有限背景与第一批第12/18轮生成数组时使用的192项背景尚未识别。
本轮对这两份**实际保存的原系数**作同规范的准确相减，不重新拟合任何场、密度、壁或源。

实际完成的是：

- 明确构造两份有限表示之差的全部512个出射系数，先准确消去共同入射，再代入原u、z区间。
- 对同一个真实端点，证明两种表示在完整内Dirichlet恢复后给出完全相同的总场；
  新校正准确为W-Delta。这是非线性正问题的表示恒等式，不是新的两墙零构造。
- 将未经内校正的两份背景在内实性、物理幅度、外径向、零阶源及移动输出中的差，
  对原全部259行和试探列实际包围为小于6.368e-6。
- 与前三轮**按同一行**合并后，物理背景到“原192系数在真实端点评价”的驻定中心误差小于0.228288。

**未完成：** 后一个192系数中间算子仍不等于旧771维数组。
真实几何、真实外根、源区间、相位识别到旧生成中心，以及连续系数/幅度求积到数组的误差仍待验。
完整正/伴随反馈、右端反馈、物理Schur、非线性零及原系数一平面波终点仍未完成。
本轮没有更新当前端点；其完整内迹零、完整外迹严格非零状态不变。

## 1. 同一物理点、两种准确有限表示与归一化

采用原无量纲r=k|X|、mu=d·X/|X|。原固定k,d、源中心与

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu), v=1/10,
    c=u+i v, A=1.0003, alpha=-1/(ab)

保持不变。a,b、u,z取原512位包围所包含的实际值；b-a=2pi是原准确关系。
当前P_*仍是第一批第9轮的原无限算子定义端点，物理Legendre36幅度10^-6。
没有把有限生成中心或区间中点重新称为P_*。

令H_n为第一类球Hankel函数，标准模式

    e_n(r,mu)=[H_n(r)/H_n(a)] P_n(mu)。                     (1.1)

[S24]的原代码和实际输入给当前有限背景

    U512=phi0+c phi3 P3+z exp(i r mu)+sum_(n=0)^511 t_n e_n,
    t_n=A_n+c B_n+z P_n^src+V_n+Q_n。                     (1.2)

A_n、B_n、P_n^src为三条384项源修正，V_n、Q_n为两条512项联合修正；
短序列超过原长度时准确补零。P_n^src不与Legendre多项式P_n混同。
这些都是保存的准确十进制数，不是本轮重新生成的近似。
(1.2)的完整内校正给原真实总场U=U512-W，W=E_Gamma(Tr_Gamma U512)。

旧 `head128_source_outgoing.txt` 为192x3复系数数组s_nj。
其生成代码使用的模式是

    psi_n=A^(-n) sqrt(n+1/2) e_n。

因此在**同一实际参数和同一实际物理坐标**上定义

    U192=phi0+c phi3 P3+z exp(i r mu)
             +sum_(n=0)^191 tau_n(s_n0+c s_n1+z s_n2)e_n,
    tau_n=A^(-n)sqrt(n+1/2)>0。                             (1.3)

(1.3)采用旧原系数，但不是旧生成器的舍入几何、参数或节点。归一化tau_n不能省略。
两种表示共同的整个入射准确相消：

    Delta=U512-U192=sum_(n=0)^511 delta_n e_n,              (1.4)
    delta_n=deltaA_n+c deltaB_n+z deltaP_n,
    deltaA_n=A_n+V_n+Q_n-tau_n s_n0,
    deltaB_n=B_n-tau_n s_n1,
    deltaP_n=P_n^src-tau_n s_n2。

s_nj在n>=192时准确为零。程序先按上述仿射系数相减，再乘同一个原u、z区间，
不把两个共享源参数当独立数反复作过宽减法。tau_n用正平方根向外包围；原源未被修改。

全部delta_n的复区间、三个仿射分量及tau_n区间都写入raw。
特别有一个严格非零见证：

    5.90218e-21 < Re(delta_192) < 5.90219e-21。              (1.5)

故两份未校正有限背景并不是完全相同的场，不能直接略去表示差。
所有n>=512的差系数准确为零，**仅因为两份被相减的表示本身有限**；
这绝不表示物理校正W的无限出射尾为零。

## 2. 完整非线性正问题的表示不变性

### 定理2.1

对上述Delta，以及任意共同外域包含在r>0中、内障碍物包含原点的合法邻近径向内壁Gamma，
使用同一出射Dirichlet传播E_Gamma，有

    E_Gamma Tr_Gamma Delta=Delta,
    U512-E_Gamma Tr_Gamma U512
        =U192-E_Gamma Tr_Gamma U192。                       (2.1)

在原端点，令r512=Tr U512、r192=Tr U192，则

    r192=r512-Tr Delta,
    W192:=E_Gamma r192=W-Delta,
    U=U192-W192。                                         (2.2)

证明。每个e_n在r>0满足Helmholtz并真实出射，其唯一可能的空间奇点位于原点。
因此有限和Delta在当前完整外域中是一个合法出射场，并具有整个边界迹Tr Delta。
原外部Dirichlet解唯一性使它等于E_Gamma Tr Delta。
线性性立即给(2.1)--(2.2)。两种表示的辅助径向部分和整个平面指数相同，
所以入射、系数一要求的原目标及所有外散射条件未改变。证毕。

此结论不仅是一个基点数值恒等式。把(1.2)--(1.3)作为原源参数的仿射有限表示，
Delta(lambda)及其源导数仍纯出射，故(2.1)在相应合法几何/源邻域内逐点成立。
在共同外部观察点取Euler导数，对源固定的径向速度h，有

    (D E_Gamma)[h] Tr Delta
       +E_Gamma[(partial_r Delta)|Gamma h]=0。              (2.3)

对源方向有E_Gamma Tr(partial_lambda Delta)=partial_lambda Delta。
(2.3)来自微分准确的E_Gamma Tr_Gamma Delta=Delta；径向拉回的边界移动项已经写出。
这说明改用192项表示时，不能只删减有限场而漏掉校正及(DE)项。

在任意合法外壁对(2.1)取整个迹，两份**恢复后的完整非线性残差**完全相同，
移动输出坐标之后亦如此。这里没有从一个近似残差推出零，也没有取得新的几何逆或局部零图。
若实际计算省略W192，其所得场不再是(2.1)的真实U；后文为这种背景近似显式付出误差。

## 3. Delta的全模式解析与径向界

### 3.1 使用完整Hankel有限式，不忽略出射相位

记

    v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!,
    v_n(r)=exp(i r) sum_(j=0)^n c_nj(-i r)^j,
    c_nj=2^j n!(2n-j)!/[(n-j)!(2n)!j!] <=1/j!。             (3.1)

(-1)!!=1。式(3.1)是球Hankel的准确有限式，[EXT1]给其规范。
实a处的准确正平方和给|v_n(a)|>=1；有限式逐项求导给

    |v_n^(k)(r)/v_n(a)| <= 2^k exp(a+2d), |r-a|<=d。

这是所有n、k的界，不将n>=128的高阶估计用于低阶。
完整Legendre Laurent系数为a_j a_(n-j)，a_j=binom(2j,j)/4^j，非负且总和为1，[EXT2]。
故在填充E_s中|P_n|<=s^n；又由准确导数和式得到|P_n'|<=n(n+1)s^n/2（s>=1）。

令d0为原完整内径向偏差、Rlo=a_lo-d0、si=1.0006。
程序对(1.4)的所有512项求和，采用

    |delta_n e_n| <= |delta_n| exp(a_hi+2d0)
                           [a_hi/Rlo]^(n+1) si^n,
    |partial_r(delta_n e_n)| <=前式 *[2+(n+1)/Rlo]。         (3.2)

由原d0域和所有分母正性，整个实际内壁复域上得到

    ||Delta|Gamma_-||E_si <4.452e-20,
    ||Delta_r|Gamma_-||E_si <1.233e-17。                    (3.3)

没有密度拟合、点采样或遗漏模式补零进入(3.2)。

### 3.2 同一真实外根及全部连续积分圈

沿用[B2]已经证明的同一相位分支1/5<=|zeta|<=1，

    w=B zeta(1+h(x(w))/b), R_+=b+h, ||h||A_H<=h0, H=9.92。

所有原相位圈、负Laurent频率、原K和实际外根都保持。
0<=n<256的v_n(b)/v_n(a)实虚包围直接读取[B2]；没有重算这些已闭合商。
256<=n<512使用原完整偶奇主控

    |v_n(b)/v_n(a)| <=1+49/[2*511*(1-49/512)]+2^(-192)。

其中正的出射奇部仍保留。n>=1准确有

    v_n'(r)=r v_(n-1)(r)/(2n-1)。                           (3.4)

它可由(3.1)逐项比较系数得到；n=0另用v_0'=i v_0。
故原实b处的导数商可由前一阶模界乘b_hi exp(a_hi)/(2n-1)控制。
对|r-b|<=h0，完整径向余项另加

    |delta(v_n/v_n(a))| <=2 exp(b_hi+2h0)h0,
    |delta(v_n'/v_n(a))| <=4 exp(b_hi+2h0)h0。               (3.5)

设这些最终模上界为J_n、J_n'。每个所用圈的s=max|w|给

    D0(s)=sum |delta_n| [a_hi/(b_lo-h0)]^(n+1) s^n J_n,
    Dr(s)=sum |delta_n| [a_hi/(b_lo-h0)]^(n+1) s^n
                                      [J_n'+(n+1)J_n/(b_lo-h0)],
    Dmu(s)=sum |delta_n| [a_hi/(b_lo-h0)]^(n+1) s^n
                                      J_n*n(n+1)/2。        (3.6)

所有和均是完整512项表示差，不是任意高输入的试探替代。
在真实外图上，角全导数还须加Dr(s)|R_+'|。

取s=H时，(3.6)同时是Chebyshev乘法代数A_H中的值/径向界：
Pn的正Chebyshev系数和给||Pn||A_H<=H^n，(b+h)^(-n-1)的整个二项级数以b_lo-h0控制，
v_n(b+h)按(3.5)的全Taylor级数在同一代数中控制。因此这不是把一个点值界无证搬成A_H界。
本次得到

    ||Delta(R_+,.)||A_H <2.321e-21,
    ||Delta_r(R_+,.)||A_H <6.437e-20。                      (3.7)

原d=P_u b_+在A_H中接近1；结合原W_r的全A_H界和(3.7)，
以b192=partial_r U192定义的新分母在整个所用填充域中无零：

    min|P_u b192,-| >9.62450987016,
    min|P_u b192,+| >0.9999599874885。                      (3.8)

内下界由[B1]的512项影分母减C_P*(3.3)取得，C_P=(1+|u|/v)/|alpha|。
外下界由0.99996-C_P(||W_r||A_H+Dr(H))取得。
因而随后所有同一连续系数的轮廓变形合法；没有仅在11个半径检查分母便假定中间无零。

## 4. 同一真实端点上的192项背景算子

对任一有限背景B，在**原真实外根**上置

    b_B,j=partial_r B|Gamma_j,
    m_B=I B|Gamma_+, g_B=Hc m_B, I=Im_#/v,
    d_B=P_u b_B,+,
    K_B=(Hc I(b_B,+)+chi g_B')/d_B。

对应外行的代数定义为

    G_B(V)=Hc I V_+-K_B P_u V_+
                           +(K_B/alpha-beta vP3)m_B dotu。 (4.1)

内行是Im_#(b_B,-# V_-)/v，幅度行是物理Legendre36系数的-P_u V_-/P_u b_B,-。
Euler试探V、原源phi3 P3特解、两条实出射序列、物理幅度及原有限权不变。

第3轮M_sharp就是B=U512的这个中间算子；本轮定义M192*=B=U192。
(3.8)证明所需商函数有定义。一般P_u B|Gamma_+不为零，
所以两个M_B均只是可靠的误差分解对象，**不是未经恢复的新物理导数或旧771维数组**。
真实几何、根、u,z、相位圈、Hc、chi均没有变。

### 4.1 外径向与零阶差共同保留

先只把U512的外径向b换成b192，保留m512,g512'，记所得系数K_mid。
再将m512,g512'换成m192,g192'。准确有

    G512-G192=-(K512-K_mid)(P_u V-m512 dotu/alpha)
       -(K_mid-K192)(P_u V-m512 dotu/alpha)
       +(K192/alpha-beta vP3)(m512-m192)dotu。              (4.2)

m512-m192=I Delta；其角导数包含Delta_r R_+'。
设每圈完整界D0、Dr、Dmu取自(3.6)，则

    delta_m<=D0/v,
    delta_g'<=|Hc'|D0/v+|Hc|(Dmu+Dr|R_+'|)/v,
    delta_Krad <=(|Hc|/v+|K512|C_P)Dr/d192_min,
    delta_Kzero <=|chi| delta_g'/d192_min。                (4.3)

商差用同一分母的准确代数，移动输出chi*g'仍在K512和delta_Kzero中。
采用保守但足够的|K192/alpha-beta vP3|<=|K192|/|alpha|+beta v|P3|；
本轮没有靠删除源项得到接受。

原[B2]试探分子界针对m_true。这里必须另加

    sum_j w_j |P_u V_j-m512 dotu_j/alpha|
       <= Tsum_true +10^6 |m512-m_true|/|alpha|,            (4.4)

且|m512-m_true|来自[B3]完整W的界。唯一dotu低列权仍为10^6，只是坐标单位，不是物理源步。

### 4.2 内幅度差与259条连续行

原Rhat、X、Y及Wfin=diag(8I128,I128,10^6,100,10)保持。
预条件内测试的完整L2范数P_i、幅度系数a_i和全部试探迹和Tsum/Psum读取[B1]原raw，
外测试的全部258个有理系数p_i,m读取[B2]。

内实性与幅度在第i行的贡献不超过

    I_i=Dr,- P_i Tsum/v
             +a_i*73 C_P² Dr,- Psum/(d512,-min d192,-min)。 (4.5)

73来自准确物理Legendre36泛函的实壁sup界；高场支持不因36<128而被删除。

用(4.2)--(4.4)形成每圈全部加权试探列的外差E(rho)。
前18个系数按各个合法圈的rho^(-m)E(rho)取最小；其余19..258阶用原单位圈连续L2范数：

    O_i=sum_(m=1)^18 |p_i,m| min_rho rho^(-m)E(rho)
                      +sqrt(sum_(m=19)^258 |p_i,m|²)E(1)。 (4.6)

同一目标系数的连续Laurent积分允许这些圈选择；全部负频与实际外根保持。
这里的分圈仅处理定义为有限支持的原试探，不把固定节点规则延伸到无限模式。

### 定理4.1：完整实际表示通道

对原259行、259列和同一个真实端点，向外整数/有理验算得到

    ||Wfin^-1 Rhat [S_stat(M_sharp)-S_stat(M192*)] Wfin||inf
       <=max_i(I_i+O_i)
       <=0.000006367383835091840360284149373036...
       <6.368e-6。                                        (4.7)

其中S_stat(M)=[I,-Y]M[I;-X]。
最大行163(0起算)的三个贡献为

    inner radial and physical amplitude <6.363324e-6,
    exterior low continuous coefficients <3.994526e-9,
    exterior remaining test             <6.629046e-11。

对每行加上[B3]原背景数据预算后再取最大，得到

    ||Wfin^-1 Rhat [S_stat(M_phys)-S_stat(M192*)] Wfin||inf
       <0.228288，                                       (4.8)

原始更细上界为0.228287773594560180821835945142...。
此数**已经包含**前三轮的0.228282，不再次重复相加。
(4.7)不是物理残差下降；(4.8)仍不是整个eta_center。

## 5. 右端与整个高块的同空间转移

取原x_f并按原128..255支持零延拓，未重新求解它。
f_B=(0,-pi_>=1 g_B,0)、E=[I,-Y]，置

    q_B=E f_B-E M_B[0;x_f]。

于是

    q512-q192=E(f512-f192)-E(M512-M192)[0;x_f]。              (5.1)

第一个外项为Hc I Delta，第二个外项为(K512-K192)P_u V_xf；
x_f没有源增量。内实性及幅度用(4.5)但以这个完整试探的Txf、Pxf替代整组试探和。
程序读取全部x_f原字节、核对原有限证书的哈希，得到

    ||Wfin^-1 Rhat(q512-q192)||inf
       <1.130e-17。                                      (5.2)

这使新表示替换的右端开销明确可控；它不改善或撤销[B3]原1.236e-8背景右端上界。
原试设1e-9分配仍未通过，完整右端反馈也未验收。不能用(5.2)重新宣布该门通过。

对任意n>=128高输入，另使用[B1]全模式迹界与[B3]完整高投影迹界，得到

    ||D192*-D_sharp||8 <7.566e-15。

此处没有用256项试探支持代替任意高输入。原p=0、权8范数和高输出阶差保持。
结合原||D_sharp^-1||给

    ||D_sharp^-1|| ||D192*-D_sharp||8 <1.689e-13,
    ||(D192*)^-1||8 <22.319。                             (5.3)

完整Neumann级数尾由该严格乘积界给出；(5.3)不等于完整Schur或当前全DF可逆。

## 6. 现在剩下哪一项

本轮明确删除了原清单中的“当前512项背景到旧192项背景的表示差未识别”这一项：
其场系数、完整校正关系及对全部预条件行的有效误差均已给出。
但并未把“原192系数在真实P_*上的评价”变成原有限生成中心的评价。

当前准确的中心分解可写为

    eta_center <=0.228288
       +||Wfin^-1 Rhat[S_stat(M192*)-hatS]Wfin||inf。

后项仍包含：真实几何和源到保存中心的差、真实外根/相位坐标到旧节点、
连续系数及物理幅度积分到数组的误差。尤其M192*仍使用I U192和Hc I U192的角导数；
旧生成器使用的投影组合及有限根只有在其自己的条件成立时才能与之识别，不能隐含相等。

完整反馈仍为

    r=C-DX, s=B-YD,
    S=S_stat(M_phys)-sD^-1r,
    r_f=f_H-Dx_f, f_eff=q_stat-sD^-1r_f。

这些连续全函数量及驻定中心尚未共同通过总门。后续应在已经准确锁定的192原系数上处理
几何/真实外根/连续评价，不再重新拟合背景或再次估计已闭合的表示桥。
即使线性门以后通过，仍需合法移动域的联合非线性闭合和纯平面波出口。
所有c_fin、g'Dmu、(DE)r、(Dw)g、源—几何混合及DB/DQ继续保留。

## 7. 实际执行、输入与导出

本程序检查19项直接输入，原四组系数/标量helper与[S24]绑定，原192系数与[S31]原输入清单绑定，
x_f与原有限证书绑定。所有源区间以及前轮raw的父哈希也实际核对。
只为新归一化/表示差计算了512个复区间及完整模式主控，不重新运行旧求根、旧拟合、密度解算或旧main。
使用两个继承模块的标量/数组原语，不执行它们的旧研究流程。

主程序23项列明的严格比較通过；另有610项有限有理回归检验仿射表示相消、完整Hankel导数递推、
正负Legendre系数、外源/输运代数和物理幅度分母差。一般场/算子证明在正文，回归不替代PDE证明。
两目录重放及文件身份以REPLAY.json为准，均为同作者检查，非独立审查。
开发阶段曾出现输入清单嵌套键读取错误；该次在数值接受之前退出，最终代码按原实际清单结构读取，
没有改输入字节或放宽数学门。该修复和初步诊断范围在development/记录。

本轮未读GitHub权限、未执行写入、未恢复归档或本地RH。旧文件继续引用固定提交。
尚未读到前轮发布收据的七个直接依赖原件在增量中按原字节附带；不嵌套旧ZIP，不创建发布器。
导出不等于发布；唯一发布者仍为用户授权的本地Git环境。

```text
EXACT_FULL_FIELD_REPRESENTATION_INDEPENDENCE=PROVED
ACTUAL_512_TO_ORIGINAL_192_COMMON_BASIS=COMPUTED_AND_BOUNDED
NEW_REPRESENTATION_CENTER_CHANNEL=LT_6_368E_MINUS_6
COMBINED_BACKGROUND_AND_REPRESENTATION_CHANNEL=LT_0_228288
NEW_RHS_REPRESENTATION_CHANNEL=LT_1_130E_MINUS_17
PREVIOUS_RHS_TRIAL_1E_MINUS_9=STILL_NOT_MET
TRUE_GEOMETRY_ROOT_AND_CONTINUOUS_ARRAY_TRANSFER=NOT_CERTIFIED
FULL_PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=4/20
WEB_SESSION_STATE=CONTINUE
```
