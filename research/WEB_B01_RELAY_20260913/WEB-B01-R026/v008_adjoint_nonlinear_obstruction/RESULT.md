# WEB-B01-R026 / v008_adjoint_nonlinear_obstruction
# 谱切向辐射的实际双壁伴随，与精确保谱的非线性弱辐射序列

日期：2026-09-15。执行 WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE；INDEPENDENT_AUDIT=NOT_RUN。
LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
原固定 k>0、d、系数一平面波终端：UNRESOLVED。

## 0. 输入、并发差分和本版边界

BATCH_INPUT_HEAD=14a36bc304f837a05216a0d2aff3ae30d59cfd4c。
该实际HEAD比上一已读09b6cb...新增v007_resonant_radiation_gluing；它不是附件v007_fixed_inner_radiation。两稿保留，不覆盖、不拼接代码/raw。远端PR正文尚停在v006，不能用正文替代当前LATEST。沿用author/web-b01-relay-20260913与Draft PR94。

远端新稿已经给实迹上的共振粘合逆、源的外场对偶，以及给定解析几何弧上的自动源恢复。本版不重复这些结论。附件固定内壁稿的直线排除仍按原范围保留，不把它扩张成弯曲源孤立。

本版形成两个相连的新结果。

(A) 在v004谱二重参考点，完整写出谱保持形状算子之连续实余核的双壁incoming伴随问题。有限谱乘子可准确移除，唯一剩余规范是原通量方向。非零约化伴随类必有非零完整辐射；不能是遗漏的纯壳层特征方向。原源配对被写成这个同一伴随场的反向远场值及完整l=3矩。

(B) 对这个同一实际参考点，构造非刚性的真实解析壁序列：壳层严格保持S=0，甚至可使v005的四项完整辐射测试同时为零，但整个F严格非零，且其固定实Sobolev范数相对几何扰动范数趋零。较简单版本连原源q0都完全冻结。对应线性化在任何固定有限实Sobolev阶上不能经有限列/有限规范变为上半Fredholm。此处不是只给任意紧算子模型，而是将小响应方向非线性落到真实谱流形上。

它否定的是“实迹粘合逆加有限谱/源校正就给同实范数形状估计”这条可能捷径。远端v007明确没有作此推论，所以没有判其为错误；R025的临界解析匹配同构也未被否证。没有构造新的全零记录，没有求出K_src秩，亦没有完成非刚性全零继续。

承重旧输入为[S1]v004的完整Green/谱横截与[S2]v005的实际四列独立；[S3]R025仅用于可选的解析域保留。[S4]远端v007是当前接力背景，其完整不可变路径和使用范围记入INPUT/SOURCES。本版以下逐项证明新增的伴随及非线性序列，不用远端摘要替代证明。

## 1. 同一个物理记录、算子和拓扑

保持原源

    q_lambda=a_inc+(u+i/10)b_inc+z p_d,
    a_inc=A0 j0(k|X|), b_inc=A3 j3(k|X|)P3(mu),
    p_d=exp(ik d·X), lambda=(u,Re z,Im z), A0 A3!=0.        (1)

A0,A3及源中心均冻结。参考是一个已经存在的轴对称解析径向双零壁(R_-0,R_+0,lambda0)，z0!=0，真实壳层及内外障碍物外域连通，轴对称k² Dirichlet特征空间恰为实二维。不会把轴对称重数当作完整三维重数。全部扰动和伴随均保持同一轴；用完整谱重数二时可改成非轴对称版本，但此处不展开。

令U0是内障碍物的真实总场，gamma_j=partial_(nu_j)U0，b_j=partial_r U0|Gamma_j，a_j=omega·nu_j>0，故b_j=a_j gamma_j。nu_j均指向对应障碍物外，内壁nu_-与壳层内边界法向相反。

E将整个内Dirichlet载荷送到外壁，来自真实outgoing内障碍物问题。它在实壁之间平滑任意有限阶，因为两壁严格分离。完整径向几何导数为

    L(h_-,h_+)=-E(b_- h_-)+b_+ h_+.                       (2)

本节参考F=0，所以纯输出拉回导数项在这一点消失；离零时不作此删除。

使用两个明确且不同的拓扑：
- 第2--4节：X=H^(1/2)(Gamma_-;R)⊕H^(1/2)(Gamma_+;R)，Y=H^(1/2)(Gamma_+;C)视为实空间。
- 第5--6节：固定整数s>=10，几何径向函数在H^s(S²)_ax,R，完整实外迹在Y_s=H^s(S²)_ax,C。它们是实边界范数，不是R025的临界解析权。

[S1]给实谱架e_1,e_2、U0=sum m_a e_a，C_m=[Re m,Im m]可逆；可用该稿的正Gram架。记beta_(a,j)=partial_(nu_j)e_a，Bf=(integral_Gamma+ f beta_(a,+))，Y0=ker B。令A=DS，S=k²I-H_R，X0=ker A，Lrad=L|X0。准确已有式是

    B Lh=(Ah)m,  B P(dotlambda)=0,  A:X->Sym2(R) onto.     (3)

P是原三个实源方向的完整响应。A的有限方向由[S1]实际外壁Hadamard矩阵取得，不新假设形状逆。Lrad的连续余核在本稿指ann_R(Ran Lrad)，不预设值域闭；只有值域闭时它才充分检验成员关系。

## 2. incoming面源给出整个E的真正伴随

对psi∈H^(-1/2)(Gamma_+;C)，定义v_psi为以下唯一场：

    (-Delta-k²)v_psi=psi delta_Gamma+ in G_-,
    v_psi|Gamma_-=0, v_psi incoming at infinity.           (4)

具体构造是incoming单层势S_+^-[psi]，加一个在Gamma_-抵消其迹的真实incoming Dirichlet解。G_k^-(X,Y)=exp(-ik|X-Y|)/(4pi|X-Y|)。incoming问题是outgoing问题的系数共轭，唯一可解。两壁正距离使内壁数据光滑；标准单层H^(-1/2)→H¹_loc界给v局部H¹。Dirichlet迹跨Gamma_+连续，且

    partial_n v|Omega - partial_n v|G_+ = psi.             (5)

法向n=nu_+。此处面源只用于伴随构造，不进入许可入射。

### 引理2.1

对全部内载荷f∈H^(1/2)，有

    integral_Gamma+ (E f) conjugate(psi)
      = integral_Gamma- f conjugate(partial_(nu_-)v_psi). (6)

所以E^dagger psi=partial_(nu_-)v_psi。右端是内壁上的光滑函数，对psi的适当Sobolev范数有界。

证明：令w为内载荷f的outgoing解，对w与conjugate(v)在截断内障碍物外域应用第二Green公式，并把(4)作分布方程使用。共轭v是outgoing，故两出射场在无穷球的双线性Wronskian趋零；内壁v=0，域外法向为-nu_-，余下项正是(6)。这是正号，不是把incoming v当outgoing。先对光滑密度成立，再用迹/势连续性推广。等价地可逐侧积分，用(5)合并Gamma_+项。证毕。

因此完整实伴随零条件不是抽象符号，而是两个实际边界条件：

    Re(b_+ conjugate(psi))=0 on Gamma_+,
    Re(b_- conjugate(partial_(nu_-)v_psi))=0 on Gamma_-.   (7)

它们按分布配对理解。即使gamma有临界零也合法，不除以gamma，也不假定psi处处为某个普通函数。

## 3. 谱切向余核的准确代表，及纯谱假障碍的排除

令N_ad为满足(4),(7)的psi。令

    ell_psi(f)=Re integral_Gamma+ f conjugate(psi).

### 定理3.1（实际约化余核）

限制到Y0给自然双射

    N_ad / R(i gamma_+)  ≅  ann_R(Ran Lrad) in Y0*.       (8)

这不是旧+2指标传递，也不要求Lrad Fredholm。

证明：任一Y0上的连续实泛函可延到Y，写成ell_psi；不同代表相差M=span_C{beta_(1,+),beta_(2,+)}。若它消去Lrad，则L*psi在X上消去ker A。由于A满射且有实际有限右逆，存在唯一T∈Sym2(R)，使

    ell_psi(Lh)=tr(T Ah) for all real h.                   (9)

可找c∈C²使Re(c* Q m)=tr(T Q)对所有实对称Q成立。显式地，写c=u+i v，令

    [u,v]=T C_m^(-T).                                    (10)

因为Re(c*Qm)=tr(Q C_m[u,v]^T)=tr(QT)。取chi=sum c_a beta_(a,+)，由(3)知ell_chi L等于(9)。故psi0=psi-chi满足L*psi0=0，亦即(7)，且限制到Y0的泛函不变。

两个这样的完整代表之差chi∈M，满足Re(c*Qm)=0对所有对称Q成立。C_m可逆时，其解空间恰为c=i t m，t∈R：矩阵C_m[u,v]^T必须反对称，二维反对称空间只有一维，且c=i m生成它。于是chi=i t gamma_+。该方向在Y0上为零，正是原通量泛函。反向由(7)与(6)立刻成立。证毕。

### 定理3.2（非零约化类必须真的辐射）

若psi∈N_ad，而v_psi在无穷远的整个incoming远场为零，则psi=i t gamma_+。因此(8)中的每个非零类都具有非零完整远场。

证明：incoming Rellich给v在G_+全零。其连续外Dirichlet迹为零，内部又有零内迹，故v|Omega∈E；写v=sum c_a e_a。跳跃(5)给psi=sum c_a beta_(a,+)∈M。定理3.1的核计算给psi=i t gamma_+。反向这个psi对应壳层内v=i t U0、外部v=0，确实满足全部条件。证毕。

这严格排除了把遗漏的有限谱向量当成非零辐射余核。它没有证明N_ad只含通量：真正radiating的伴随类仍可能存在。

## 4. 同一伴随场对原源的全部配对

令a_psi^out(theta)为conjugate(v_psi)在Gamma_+外的outgoing远场，规范为exp(ikr)a^out/r。由(4)和内壁Dirichlet零，其完整外表示给

    4pi a_psi^out(theta)
      = integral_Gamma+ exp(-ik theta·Y)conjugate(psi)dS
        -integral_Gamma- exp(-ik theta·Y)
                    conjugate(partial_(nu_-)v_psi)dS.     (11)

源点面及内壁的相反号来自真实Green表示；不是额外入射。代入(6)，对任意平面入射p_omega有

    integral R_Gamma(p_omega) conjugate(psi)dS
                  =4pi a_psi^out(-omega).                 (12)

设c3=A3/(4pi i³)，Z_psi=a_psi^out(-d)，

    H3_psi=c3 integral_S² P3(d·omega)a_psi^out(-omega)domega.

则原源微分的完整实配对为

    ell_psi(P(dotlambda))
       =4pi{dotu Re H3_psi+Re[(dotx+i doty)Z_psi]}.         (13)

Herglotz规范沿用准确原源，亦可由DLMF10.54.2核对。所有角模均保留。因此原三个源被该伴随类同时消去当且仅当

    Z_psi=0, Re H3_psi=0.                                (14)

新增的是(4),(7),(8)把这个测试场与**全部两壁谱切向形状**联系起来；远端v007已经有源的远场对偶，单独(13)不再计作新成果。定理3.2还说明非零约化测试不能靠纯谱/零远场实现。

但非零解析远场可以在一个方向和一个矩上为零，不能由(14)独自推psi=0。未证明完整源商映射满射。对所有这些psi的相容条件通常只能给闭包成员关系；下一节说明为什么这里不能默认有Fredholm估计。它也不代表每个临界解析余核泛函都连续于H^(1/2)。

## 5. 真实内壁切片上的紧、单射响应与非Fredholm估计

回到第1节的固定s>=10实径向范数。记

    K h=-E(b_-h), h∈H^s(S²)_ax,R.                        (15)

### 引理5.1

K:H^s→Y_s紧且实单射，甚至对任意固定有限目标阶都紧。

证明：真实内Dirichlet解在与内壁分离的外壁管上平滑任意阶，局部估计给H^(1/2)内迹到H^(s+1)外迹有界。乘b_-有界，H^(s+1)→H^s紧，故K紧。若Kh=0，该outgoing场在整个外壁为零，外Dirichlet唯一性及穿过外壁到内壁的唯一延拓使其内迹b_-h=0。b_-在任何实开片都不能恒零，否则U0零Cauchy数据迫使U0全零。因此其非零集合稠密，连续h只能全零。证毕。

令A_-h=A(h,0)。令ell:Y_s→R4为[S2]从真实平移/三源四列V构造的有界左逆，ell V=I4。可加内体轴向质心的微分D M_-作为位置规范。定义有限函数对

    C h=(A_-h, ell K h, D M_-h).                          (16)

它最多有八个实分量；即使实际秩较小也不影响下述构造。存在实解析多项式h_n满足

    ||h_n||_H^s=1, h_n ⇀0, C h_n=0,
    0<epsilon_n:=||K h_n||_Y_s→0.                        (17)

完整构造：用归一化zonal球谐的H^s正交序列p_n。实多项式在H^s_ax稠密，所以C在有限维值域上有一个取值为固定多项式的右逆J_C。令q_n=p_n-J_C C p_n；C p_n→0，故||q_n||→1，q_n⇀0。归一化给h_n。K单射保证epsilon_n>0，紧性保证趋零。没有用有限矩阵特征值猜测无穷序列。

(h_n,0)在谱切空间X0，且满足位置和四项源测试的线性约束。对任何额外有限秩有界算子T，T(h_n,0)→0。因此不可能有

    ||h||_H^s <= C*(||Lrad h||_Y_s+||T h||), h∈X0.       (18)

同样结论适用于添加任何有限个原源列、有限规范及有限谱块的增广。故这些固定实Sobolev空间中的全形状算子不是上半Fredholm：若值域闭且核有限，可用有限核投影得到(18)，与(17)矛盾。本文**不据此断言**完整Lrad究竟是非闭值域还是无限维核；K在所给无限维约束内的值域则由紧单射直接非闭。

这是对实际两壁导数的结论；它不否定R025/R026在不同内外指数权中给出的匹配Fredholm结论。实迹粘合逆乘上去也不能消除(17)，因为它是固定实迹/法向商间的有界同构，不会创建高频信息。

## 6. 将小响应方向非线性落实到真实谱流形

本节不以“导数小”代替非线性现象，而构造整个实际方程的序列。

### 6.1 所用强范数中的共同二阶控制

在参考几何附近，p∈H^s_ax作内径向形变，外壁只用下述三个固定解析方向；另允许共同轴平移t及原lambda三个实参数。对这个Banach参数，S和固定物理标签下的完整F为C²，且在一个共同小球中二阶导数有界。

可直接验证所需范围。将内壁扰动沿法向/径向用固定截断延拓成支撑在内壁薄管的微分同胚，支撑与外壁观察管分离。s>=10控制C^(6,alpha)和Jacobian，拉回到固定截断外域的Helmholtz系数及入射迹对p局部解析。在一个固定大球用准确outgoing DtN，不作辐射截断。参考变分算子的Garding界来自体梯度项及外球DtN的高角阶主项-(l+1)/R；余下低阶边界项和体L²项相对于H¹紧，因此它是指数零Fredholm。核为零由真实outgoing Dirichlet唯一性给出，故参考逆从零内迹H¹变分空间的连续反对偶到该空间有界。几何拉回在外球为恒等，DtN不变；小系数扰动的Neumann级数给H¹解的局部解析性。总场的透明边界右端始终是partial_n q-Lambda_out q，不把非出射总场强制为出射。映射在外壁管为恒等，那里方程常系数，局部椭圆估计将H¹界及各参数导数升级到任意固定阶C^M界。外壁只依赖有限个光滑方向，在该管评价故有Y_s值的共同C²界。共同平移用原场协变，把t放入整入射q(.+td)，不对粗糙p作无控制的空间组合求导。

壳层S的Riesz簇采用[S1]固定H²∩H0¹公共域构造，系数C¹小性和固定谱间隙由H^s小球控制。只保留整个二维矩阵，不在k²处求不存在的壳层逆。上述均在真实高实范数进行，不冒称临界解析尺度估计。相关势算子远离边界的形状可微性可参照[E1]，但本段给出本题需要的固定域构造。

### 定理6.1（原源完全固定时也存在精确保谱弱辐射序列）

存在真实解析双壁R^(n)→R0、其原源恰为q0，使

    S(R^(n))=0,
    F_n:=F(R^(n),lambda0) !=0,
    ||F_n||_Y_s / d_s(R^(n),R0) →0.                       (19)

d_s是本节指定物理径向/材质几何图的H^s大小，不是Hausdorff距离。可以使所有壁留在任何给定的、允许足够小解析扰动的R025邻域，但不声称该比值在临界解析范数中也趋零。

证明：由[S1]选三个固定实解析（可取多项式）外径向方向u_b，使DS(0,u_b)组成I3。写Gamma(p,b)为内壁R_-0+p、外壁R_+0+sum b_j u_j。有限维未知b的IFT给b=b(p)、S=0；对A_-h=0有Db(0)h=0。所以共同C²界给

    |b(rho h_n)|<=C rho²,
    F(Gamma(rho h_n,b(rho h_n)),lambda0)
                        =rho K h_n+R_n, ||R_n||<=C rho². (20)

取rho_n>0趋零，rho_n<=epsilon_n/(4C)。则

    (3/4)rho_n epsilon_n <= ||F_n||
                         <=(5/4)rho_n epsilon_n.          (21)

因此严格非零，不是全零候选。内壁径向差恰为rho_n h_n，外差O(rho_n²)，故d_s∼rho_n，给(19)。每个h_n是多项式，修正方向解析，所以壁解析、正径向、严格分离且外域连通。要留在一个已给解析父域小球，可进一步把rho_n减小到rho_n||h_n||_parent→0；(21)不受影响。这里选更小幅度的唯一目的，是证明错误的统一形状估计不可能，而不是用更小残差声称研究零点前进。证毕。

### 定理6.2（已解的四项源/位置测试也可同时精确通过）

还能选择实际记录(R^(n),lambda_n)，z_n!=0，满足

    S(R^(n))=0, ell F_n=0, F_n !=0,
    |lambda_n-lambda0|+|t_n|=O(rho_n²),
    ||F_n||_Y_s/d_s(R^(n),R0)→0.                          (22)

所有原源约束精确保留；ell是完整实边界积分测试，而非有限采样。

证明：令b∈R3为上述外校正、a=(t,dotlambda)∈R4为共同轴移及原三源坐标。采用材质拉回的完整残差

    G(p,b,a)=R_(Gamma(p,b))[q_(lambda0+dotlambda)(.+td)]. (23)

这是实际几何Gamma(p,b)+td、实际入射q_(lambda0+dotlambda)的全外迹。定义七项方程H=(S,ell G)。参考关于(b,a)的导数恰为

    D_(b,a)H = [[I3,0],[ell L(0,u_b),I4]].                (24)

底部I4来自已证明的实际V，不是新秩门。有限IFT给(b(p),a(p))；由于(16)中前七项对h_n为零，其方向一阶校正也为零，所有校正O(rho²)。完整G的共同二阶界再给(20)--(21)，故整迹严格非零而七项方程全为零。位置规范DM_-h_n=0使一阶变化为真正中心化内形状，不是纯轴平移；实际质心改变量和t均为O(rho²)。

用明确的材质嵌入X_-=(R_-0+p)omega+td、X_+=(R_+0+sum b u_b)omega+td衡量d_s。其内壁领先变化rho h_n omega的参考法向分量为rho a_- h_n，a_->0是光滑可逆乘子；所有有限校正只有O(rho²)。所以这不是纯切向重新标号造成的大小，d_s上下均与rho等价。在原路线的径向表示中可用一次实际平移径向化，支付预留解析子域；不宣称任意未指定弱几何距离都有同一比值。

沿这些物理记录，谱保持给B_R F=0、r=F，(22)等价于v005所解四项测试后的完整剩余函数仍非零。若使用远端v007的粘合商K_R(q)，它也严格非零，且在其H^(-1/2)/M_R范数中至多常数倍||F_n||_H^(1/2)。有界粘合逆并未恢复丢失的形状高频。证毕。

以上是定量存在性序列，没有计算其实际epsilon_n、rho_n或某张新壁的数值系数；完整F_n非零由(21)证明。它不是与起始分量相连的新全零点，也不证明距完整零集的下界。尤其不能从(19)推出所有连续伴随条件足以求解几何，或宣布有一个新的无穷维物理零分量。

## 7. 这批真正关闭与仍未关闭的步骤

真实谱切向余核不再只有抽象商描述：其所有实迹连续测试可用(4),(7)表示，唯一谱规范是i gamma_+，非零类必辐射。要证明原源相容性，仍需分析这些radiating伴随是否能满足(14)及闭值域/匹配拓扑；这项秩尚未计算。

第6节把固定实范数缺陷落实为**精确保谱、原源合法、全有限测试通过而完整F非零**的非刚性序列，严格排除了将远端粘合逆直接升级为同实范数有限加边形状逆的做法。它不改变任何旧稿的有效作用域，不以未计算的高频残差作为物理解证书。

原非近球有限失配图仍要求其实际匹配空间和好圈；所有c_fin仍须为零。S、r、G与移动输出之间始终使用完整函数恒等式。特别D(CF)=C DF+(DC)F、(DB)F+B DF=0、Dr=Q DF+(DQ)F在离零时均保留；本稿仅在计算中心线性化时令参考F=0。

下一有针对性的工作是：在原匹配解析范数中识别(4),(7)能够表示的全部连续余核，或对其radiating解取得能决定源商秩的额外PDE约束。不能因实Sobolev场变量A可逆而跳过这一步。没有新非线性全零路径、一般唯一性或纯平面波反例；没有运行本地RH。

## 8. 证据范围

新脚本仅检查本版新增的伴随符号、谱乘子移除、七项Jacobian三角分裂和统一二阶余项幅度预算。半直线模型只核验incoming Green符号；有限矩阵只核验代数，不是实际场、谱或余核计算。不存在用有限raw证明一般PDE的声明。完整连续/非线性证明在第2--6节。

    REDUCED_REAL_TRACE_ANNIHILATOR = INCOMING_TWO_WALL_PHASE_SYSTEM_MOD_FLUX
    NONZERO_REDUCED_ADJOINT_WITH_ZERO_FULL_FARFIELD = IMPOSSIBLE
    PHYSICAL_SOURCE_COKERNEL_RANK = NOT_DETERMINED
    FIXED_REAL_SOBOLEV_FINITE_GAUGE_FREDHOLM_ESTIMATE = IMPOSSIBLE
    EXACT_SPECTRUM_AND_FINITE_TESTS_WITH_NONZERO_FULL_RESIDUAL = CONSTRUCTED_AS_EXISTENCE_SEQUENCE
    NUMERICAL_PHYSICAL_SEQUENCE_COMPUTED = false
    MATCHED_ANALYTIC_FREDHOLM_THEOREM_REFUTED = false
    NEW_FULL_ZERO_CONTINUATION = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
