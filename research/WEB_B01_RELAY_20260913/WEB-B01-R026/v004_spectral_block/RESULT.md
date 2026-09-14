# WEB-B01-R026 / v004_spectral_block
# 原源完整残差的谱—辐射分裂：自动可解的三项实谱块及准确指标记账

日期：2026-09-15。执行 WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE；INDEPENDENT_AUDIT=NOT_RUN。
LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
原固定 k,d、系数一平面波的全类别唯一性或精确反例终端：UNRESOLVED。

## 0. 本版选择及严格范围

BATCH_INPUT_HEAD=a09c7b72d222a67c3e39de53f13efb3556112cbf。
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead。
同一 R026 承重段、author/web-b01-relay-20260913、Draft PR94；仅写授权 WEB 根。
R015 既定活跃版及 R026/v001--v003 均保留原字节。

v003给出真实符号恒等退化的除子条件，但没有未知记录的实际除子输入。本版不再增加另一项未实例化喷射测试，而把完整原源残差与有界壳层谱连接。谱只用于分裂残差，绝不代替实际内障碍物的出射问题。

新增结论适用于一个已有原源精确零记录 P0，其中 z0!=0，且壳层的轴对称 Dirichlet 特征空间在 k^2 恰为二维。这个谱二重条件必须另外成立；不对所有未知零记录断言它成立。本版不重证 R002 的同墙源刚性，也不假造同墙源线。

在这个类中，不需要任何真实符号好圈，就可：(i)在非零残差位置精确提取三项实谱偏差；(ii)用三个真实外壁径向方向使这三项非线性谱方程横截可解；(iii)将全部原源零集准确写成该谱子流形上的完整辐射余项为零；(iv)分离实导数中一个正向的三维可逆块，保留剩余非Fredholm/有限失配问题。

这不是新的全零继续定理。剩余辐射余项仍是完整无限维函数，不被二阶谱矩阵替代。本稿没有求出更远物理零点，也没有从谱子流形存在推出原源零路径。

准确复用 [S1] R025全载荷响应；[S2] R026/v002完整径向导数；[S3] v003的原非零平面波项排除常相位；[S4] v001仅作已合格有限图接口。四份全文在sources，内容身份见INPUT。谱矩阵/域扰动属于经典工具，不单独宣称新发现；本版的实际对象、完整离零恒等式、三块分裂和剩余义务在下文展开。

## 1. 真正物理对象与局部函数空间

保持原源及三个实源坐标

    q_lambda=a_inc+(u+i/10)b_inc+(x+i y)p_d,
    lambda=(u,x,y), p_d(X)=exp(ik X dot d).                     (1)

真实径向壁R_-<R_+满足R025的合法相位Jordan条件；辅助球半径c及正tau已配平。令

    E=T_+T_-^{-1}, U=q_lambda+W_c[-T_-^{-1}q_-^tr],
    F(R,lambda)=U|Gamma_+=q_+^tr-Eq_-^tr.                       (2)

整个内壁迹始终精确为零；只有散射部分W_c出射。谱域是实有界壳层

    Omega_R={r omega:R_-(d dot omega)<r<R_+(d dot omega)}.

Laplacian的谱始终限制到轴对称L2闭子空间；其他方位模式即使同频，也不计入本版的二维假设。壳层本身连通，内外边界各为一张完整径向球面型曲面。

参考P0已满足F=0、z0!=0；假设dim_R ker(-Delta_D,ax-k^2)=2。由[S3]的非常相位结论，Re U0、Im U0线性独立，故它们张成这个实特征空间。设V=(Re U0,Im U0)，G_U=(integral_Omega V_i V_j)>0，取参考实正交架

    (e_1,e_2)=V G_U^{-1/2}.

于是 U0=sum m_a e_a，且 C0=[Re m,Im m]=G_U^{1/2} 为实对称正定矩阵。这是源决定的局部取向，不是任意给特征向量挑符号。

非线性分析使用一个固定的强解析几何Banach邻域，中心是P0而非球。可先一次性退到严格内部的相位层，保留正tau，再取其外一点的固定域作几何父域；Cauchy界控制实C4小性。R025保证这个邻域中(2)的真实响应及固定目标识别解析。本版不在低H^(1/4)几何范数中直接套用一般隐函数定理；低空间只用于第6节的有界线性块。

记Y_R为当前合法外Hardy--Sobolev目标X_+^(1/4)，视作实空间；其中f在整个实段的C^m值由严格内含的Cauchy公式控制。所有有界壳层谱对象只需真实边界的正则性，不要求其Neumann迹延拓到整个外复圈。

## 2. 完整二维谱簇，而非两个猜测的特征值分支

### 引理2.1：谱矩阵的实际构造

在上述强邻域中存在实解析的实对称矩阵H(R)和实L2正交架e_a(R)，使

    -Delta e_a=sum_b H_ba e_b in Omega_R,
    e_a=0 on both complete walls,
    integral_Omega e_a e_b=delta_ab.                          (3)

H的两个特征值恰为从k^2分裂出的整个轴对称二重簇。其他轴对称特征值留在一个固定谱间隙之外。记

    S(R)=k^2 I-H(R) in Sym_2(R).                              (4)

S=0恰表示整个簇仍为固定k^2，不是仅迹或行列式条件。

**构造与依赖。** 用沿射线的线性壳层插值将Omega0微分同胚到Omega_R：若r=R_-0+s(R_+0-R_-0)，将它送到R_-+s(R_+-R_-)。实小性与正间隙保证Jacobians非零，映射轴对称且解析依赖几何。乘Jacobian平方根作L2酉拉回。拉回Dirichlet Laplacian在固定D=H^2 cap H_0^1的轴对称子空间到L2之间范数实解析；系数及至多两阶导数是几何、逆Jacobian、平方根的有限代数组合，C4足够。

选择围住k^2、避开其余受限谱的固定小圆。参考预解式L2->D有界，小扰动由(A_R-A_0)(xi-A_0)^-1的Neumann级数给整圆预解式及D值解析性。Riesz积分给秩二投影P_R；秩由投影范数小扰动保持，而不要求两个特征值不分裂。实几何时投影正交且保持共轭。将固定参考架投影后，以实正Gram矩阵的解析逆平方根正交化，再拉回物理域，得到(3)。H由完整能量积分取得。分裂时不分别选择可能不可解析的有序特征值；矩阵H本身解析。更高实边界迹连续性由同一拉回椭圆方程在固定光滑域的正则性取得。

这只用谱间隙处的有界壳层预解式；绝没有用(-Delta_D-k^2)^-1，后者在参考点不存在。外域出射解仍由(2)独立给出。经典域扰动与有限对称矩阵的对应可参见[E1]；这里给出所需构造，不把其一参数有序分支定理误用为多参数解析分支。

## 3. 离零也精确的Green恒等式及完整残差分裂

令beta_a=partial_(nu_+)e_a在实外壁评价，nu_+朝壳层外。定义

    B_R f=(integral_Gamma+ f beta_a dS)_(a=1,2) in C^2,
    m(R,lambda)=(integral_Omega U e_a)_(a=1,2) in C^2.         (5)

B是复线性函数对，m是整个实际总场的谱投影系数，U一般不属于这个簇，也一般不在H_0^1壳层中。正则性和内点Cauchy估计使B:Y_R->C^2有界。

### 定理3.1：准确非线性恒等式

在整个局部邻域，允许F!=0，均有

    B_R F = S(R) m(R,lambda).                              (6)

**证明。** 逐一对U和e_a用第二Green公式。e_a在两壁为零，U仅在内壁为零，所以边界积分只剩integral_Gamma+ F beta_a。体积分为integral(U Delta e_a-e_a Delta U)=[(k^2I-H)m]_a。没有截断U、没有漏掉内壁项的符号；它消失的原因是整个U内迹为零。证毕。

令C_m=[Re m,Im m]。在P0，C_m=C0>0；一次缩小邻域后det C_m>0。这一正性来自原非零平面波实际场，而不是猜测某个源响应矩阵可逆。式(6)立即给

    S=[Re(BF),Im(BF)] C_m^{-1}.                           (7)

右端对实际F自动对称。一般任意目标f不能不加约束就代入(7)声称所得矩阵对称。

### 3.2 正确的移动目标与全部余项

参考beta_1,beta_2在实外壁线性独立：若某实组合恒零，相应壳层特征函数有整个外壁零Cauchy数据，由唯一延拓在壳层恒零，违背正交。由实多项式在C[-1,1]稠密，可选两个固定实多项式p_1,p_2，使W_ab=B_a(p_b)在参考点可逆；近邻仍可逆。设

    J_R v=sum_b p_b (W(R)^-1 v)_b,
    Q_R=I-J_R B_R,   Y0_R=ker B_R.                        (8)

于是B J=I、Q^2=Q、Ran Q=Y0，且Y0在Y中复余维2、实余维4。多项式在所有合法移动域全纯，故没有给任意谱特征函数无证添加外复域。

设alpha=Re m、beta=Im m，并定义

    ell_P(f)=Im(conj(m)^T B_R f),
    Yflat_P=ker ell_P,
    E_m={v in C^2:Im(conj(m)^T v)=0}.                      (9)

ell非零，Yflat实余维1，且实际F属于它，因为m* S m为实数。实线性映射

    M_m:Sym_2(R)->E_m, A->A m                             (10)

为同构：其逆是[Re v,Im v]C_m^-1；该矩阵对称当且仅当v in E_m。这也可由ell(v)=det C_m (A_12-A_21)直接核对。

因此每个P上的真正有界目标同构为

    T_P:Yflat_P -> Sym_2(R) direct_sum Y0_R,
    T_P f=(M_m^-1 B_R f, Q_R f),
    T_P^-1(A,r)=r+J_R A m.                               (11)

对完整物理残差，精确式为

    T_P F=(S(R), r(R,lambda)),   r=Q_R F,
    F=r+J_R S m,
    F=0 <=> S=0 and r=0.                                 (12)

这在非零残差位置成立，不只是零集相同。r是整个解析函数，并非有限谱尾或有限采样。局部有完整范数等价

    const^-1 (||S||_F+||r||_Y) <= ||F||_Y
                     <=const (||S||_F+||r||_Y).          (13)

常数来自B、J、m、C_m^-1的实际局部界；(7)、Q有界及(12)证明之。尚未数值化。

所有移动项明确保留：

    (D B)F+B DF=(D S)m+S Dm,
    D r=Q DF+(D Q)F,
    D(C_R F)=C_R DF+(D C_R)F.                            (14)

非零残差的正常/径向切向输运仍由[S2]的完整径向DF处理。这里(6)的ell在离零时用投影系数m定义；不把它偷偷等同于整个U的法向通量。仅在F=0、S=0时两者相同。

## 4. 三项实谱方程自动横截：真实外壁方向足够

令A=D_R S(P0)。参考实特征函数的径向导数记d_(a,j)=partial_r e_a|Gamma_j，Jgeom_j=R_j^2+(1-mu^2)(R_j')^2。在实区间Jgeom>0。

### 定理4.1：整个Hadamard矩阵及满射

对物理径向速度h_j，有

    A(h)_ab= integral_Gamma+ (omega dot nu_+) h_+ beta_(a,+) beta_(b,+) dS
             -integral_Gamma- (omega dot nu_-) h_- beta_(a,-) beta_(b,-) dS
           =2pi integral_-1^1 [Jgeom_+ d_(a,+)d_(b,+)h_+
                          -Jgeom_- d_(a,-)d_(b,-)h_-] dmu.     (15)

beta_(a,-)的法向指向内体外，即与壳层内边界外法向相反。于是A到Sym_2(R)满射，且只用外壁径向速度即可满射。

**公式证明。** 沿实际形变微分(3)，取Euler导数e_b'。在参考点H=k^2I，内部有(-Delta-k^2)e_b'=sum_a H'_ab e_a，边界e_b'=-V_n partial_n e_b。对e_a积分并用Green公式，得到H'_ab=-integral_boundaryOmega V_n partial_n e_a partial_n e_b。两壁法向方向给(15)第一行。真实径向面有dS=R sqrt(Jgeom)domega、omega dot nu=R/sqrt(Jgeom)、beta=sqrt(Jgeom)d/R，精确相乘得到第二行。整个角模及两轴均保留。

**满射的实证明。** 置

    f_1=Jgeom_+ d_1^2, f_2=Jgeom_+ d_1 d_2,
    f_3=Jgeom_+ d_2^2.                                   (16)

这些是实解析函数；即使复Jgeom有零，(16)也不做除法。由于e_1,e_2为Re U0、Im U0的固定实组合，其径向导数在实际R025域内全纯。一次取严格内部父域后，(16)是合法强解析形变方向。

f_1,f_2,f_3实线性独立。否则一个常系数实二次多项式在比值d_2/d_1的所有值上为零。在d_1!=0的一个开区间，该比值若为常数，e_2-Ce_1在外壁开片有零Cauchy数据，唯一延拓违反独立性；故比值非常数，其像含无穷值，二次多项式必须恒零。d_1不恒零也由同一Cauchy唯一性保证。这不依赖点态d_a无零，零纬圈允许存在。

令h^(b)=(0,f_b)。按Sym_2坐标(A_11,A_12,A_22)，其完整Jacobian为

    G_ab=2pi integral_-1^1 f_a f_b dmu.                   (17)

G严格正定，det G>0。故R_s:Sym_2->X由这三个方向乘G^-1给有界右逆A R_s=I。需要预先指定整个父域时，也可用固定实多项式逼近f_b，使三阶行列式仍为正；不是有限模式PDE求逆。定理证毕。

这个经典双特征值横截机制本身不计作独立新终端。本题的新用途是与(6)--(12)合并：这三项恰是完整物理残差中的一个可准确抽取的实块，而非任意额外三项几何约束。

## 5. 原源零集的精确谱子流形表示；不等于已解辐射部分

令强几何空间分解为ker A direct_sum Ran R_s，写R=R0+h+R_s s。有限未知s in Sym_2。第4节实际满秩Jacobian使有限隐函数定理构造唯一实解析s=s(h)，满足

    S(R0+h+R_s s(h))=0.                                  (18)

记这个实际几何为Rspec(h)。它保持严格嵌套、R025域和正配对宽度，并给谱二重保持的局部实余维3子流形。其定义与源lambda无关；不要求真实D_r有好圈。这里只对三个有限实未知用已计算的逆，未给剩余无限维形状逆命名。

所有邻近原源双零壁现在准确等价于

    R=Rspec(h),
    r(Rspec(h),lambda)=0.                                (19)

这是覆盖全部邻近原源零记录的关系，但h仍无限维，r仍完整无限维。没有由(18)推出(19)存在非平凡路径，也没有将其叫成另一个有限失配图。

如果R026既有有限增广F=Z c_fin正在使用，那么(6)给

    B_R Z c_fin=S(R)m.

只有c_fin=0才是原源零；不准因(18)已解便删除余下失配。三个谱方程是可解的几何方向，不等于可以随手删掉三个旧c_fin坐标。原u、x、y保持(1)的全部约束；特别不会产生R002禁止的同墙源线。

## 6. 真实实两墙导数的精确块、源方向与局部取向

取低空间X=X_-^(1/4),real direct_sum X_+^(1/4),real，Y=Y_P0，L=D_R F(P0)。A由(15)延成X上的有界满射；实段评价处于域内部，所以积分不会引入低空间无界泛函。设X0=ker A、Y0=ker B。

在P0，F=S=0、U=sum m_a e_a，微分(6)得到

    B Lh=A(h)m,    B partial_lambda F=0.                 (20)

故所有原源方向都只进入剩余辐射块，不能一阶补偿真实几何的谱分裂。定义ell0(f)=Im(conj(m)^T Bf)=Im integral_Gamma+ f conjugate(partial_nu U0)dS。其核Yflat实余维1且包含Ran L。定义

    Lrad=L|X0:X0->Y0,
    K=Q L R_s:Sym_2->Y0.

利用h=h0+R_s s及输出(11)，将输出次序写成(Y0,Sym_2)，完整低导数矩阵是

    L:X->Yflat  ~  [[Lrad,K],[0,I_3]].                  (21)

再作真实有界三角变换(r,s)->(r-Ks,s)，便精确得到Lrad direct_sum I_3。source列在该表示中为(partial_lambda F,0)。不是主符号近似，也没有删除全部低模式。

于是即使尚未知Fredholm性，二者的闭值域及有限核余核障碍已严格对应。若其中之一Fredholm，则

    ind(L:X->Yflat)=ind Lrad,
    ind(L:X->Y)=ind Lrad-1.                             (22)

计入原三个实source列，两边指数同加3。此处加一来自唯一完整通量方向；不把四个实B矩当成四个独立的谱方程。特别是，有限谱块不能修复剩余Lrad的非Fredholm性；若当前合法空间上的D_r有真符号退化，问题仍在Lrad，不会被(18)隐藏。

### 6.1 有限块的符号由实际源固定

令C_m=[alpha,beta]且det C_m>0。把C^2看作R^4，坐标顺序(Rez1,Rez2,Imz1,Imz2)，令n=(-beta,alpha)/|m|^2。它满足ell_m(n)=1，以先n后E_m的次序给E_m定向。Sym_2使用(E11,E12+E21,E22)定向。精确四阶行列式为

    det[n,M_m(E11),M_m(E12+E21),M_m(E22)]
                            =det[alpha,beta]>0.         (23)

再加(17)的正Gram行列式，删除的三维块在这组实际约定中保持取向。三角变换对角为恒等。这给同一局部域的行列式线识别；没有证明任意全局回路可定向，也没有把旧R009的+2搬入这里。已有符号/宽度/全局取向仍各自须真实识别。

## 7. 有限物理极限的净用途与方法选择

若已有原源精确零序列在相容R025域和强实几何拓扑中收敛，source趋于有限lambda_*、z_*!=0，且极限壳层轴对称重数仍为2，那么由真实响应连续性极限F*=0。第2节的隔离谱簇、第3节det C_m及第4节三方向Gram都在极限严格成立。

因此这些谱块不能单独失去横截可解性；尾序列被极限处同一个谱余维3子流形接纳。这个事实不要求D_r,*有好圈，允许当前符号测试尚未通过。它仍不证明剩余r=0在极限两侧有路径；若有高频障碍，它准确位于剩余辐射块。

重数升至3或更大、已证几何域丢失、正tau消失、源有限极限不成立，是本版未处理的独立出口。z趋0时不由本版自动保证C_m正下界；若实际Re/Im独立另有证据可继续，但不能仅凭极小非零z推统一界。

这提供比继续增加未认证除子测试更直接的分工：先按完整Green式把真实谱分裂抽出；三项只需实际外壁有限校正便可消除，余下工作集中在(19)的全辐射约束或Lrad，而不是再假定新的全形状逆。谱子流形的理论存在没有被统计为新的原源双零壁。

## 8. 检查、失效反检验与终端边界

本版代码检查(7)、(10)--(12)、(20)--(23)的精确有理线性代数；另用f=(1,t,t^2)的完整积分Gram检验交叉项及正号。这是代数模型，不是当前壳层的谱数值。有限模型还显示S=0时非零r不能删除；m只有一条实相位时，非零对称S可有Sm=0，说明C_m满秩前件不能略去。没有求任何新特征值、旧根、二阶响应或PDE残差。

需要独立复核的承重点：受限轴对称Riesz簇/公共域、完整Green符号、一般真实双特征函数外迹二次独立、低目标的四实矩与三实谱块区别，以及整个移动残差同构。新结果保持作者候选；经典域扰动文献不是本版全物理证明的独立验收。

原终端仍为同一固定k,d、系数一平面波的全类别唯一性或精确两个合法不同障碍物同完整复远场。轴对称谱二重仅是本版中间范围，不收紧终端量词。无新物理零点、无|z|无界或|u|/|z|趋零结论；传播可逆、S=0和F=0始终分开。

    EXACT_OFF_ZERO_IDENTITY = B_R F = (k^2 I-H_R) m
    THREE_REAL_SPECTRAL_EQUATIONS_TRANSVERSE_BY_OUTER_SHAPE = PROVED_AT_DOUBLE_REFERENCE
    ORIGINAL_ZERO_RELATION = S=0_AND_FULL_RADIATION_REMAINDER=0
    SYMBOL_GOOD_CIRCLE_NEEDED_FOR_THIS_SPLITTING = false
    REMAINING_RADIATION_MISMATCH_IS_FINITE_DIMENSIONAL = false
    SAME_DOMAIN_INDEX = ind(L_full_target)=ind(Lrad)-1_WHEN_FREDHOLM
    REMOVED_REAL_THREE_BLOCK_ORIENTATION = POSITIVE_IN_STATED_SOURCE_FRAME
    NEW_PHYSICAL_ZERO_OR_NUMERICAL_SPECTRUM = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
