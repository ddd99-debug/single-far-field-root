# C142 新数学草图：双角算子、径向Green解析与焦盘可达壁

NEW_CANDIDATE_NOT_REVIEWED。本札记提供一条具体可执行的推导链，并非新接受事实。坐标恒等式和关键算子关系给出了核验办法；完整谱估计、全场与最终定理仍须本轮真正证明。旧C141的m扇区不可直接用于三轴场。

## 1. 用共同复径向切口参数化一般椭球

在原椭球主轴实正交坐标中令y=x-c，半轴a1>=a2>=a3>0，先排除已知球情形a1=a3。设

    f=sqrt(a1²-a3²)>0,
    alpha=(a1²-a2²)/f² ∈[0,1], q=kf, z0=a1/f>1,
    Omega=C\[-1,1], Q={omega∈C³:omega·omega=1},
    D_alpha(z)=diag(z,sqrt(z²-alpha),sqrt(z²-1)),
    X(z,omega)=c+f D_alpha(z)omega。

每个平方根取与z在无穷处同号的单值分支，alpha=0的中间因子直接取z。三个坐标上的点积是复双线性，||omega||是Hermitian范数。

alpha=1是已接受长旋转椭球的重排；alpha=0是扁旋转椭球；0<alpha<1为严格三轴。本轮新增主要是后两者，不能只用端点连续性声称它们已覆盖。

实z>1、omega∈S²的X为焦盘补集的实解析坐标：

    Sigma={y3=0, y1²/f²+y2²/[f²(1-alpha)]<=1}，alpha<1。

alpha=1退化为[-f,f]e1。验证方法：对不在盘上的y，方程

    y1²/(f²z²)+y2²/[f²(z²-alpha)]+y3²/[f²(z²-1)]=1

有唯一z>1，左边严格递减；随后omega_i=y_i/(fD_ii)。隐函数给解析性。z延续到盘时取1，得到连续函数。参考E={z<z0}包括其焦盘，partial E与Sigma距离为正。

由Joukowski变换，对0<a<=1，sqrt(z²-a)-z=-a/(z+sqrt(z²-a))，在Omega上其模<sqrt(a)<=1。故

    ||D_alpha(z)-zI||<=1。                              (1)

原入射是exp(ikd·c)exp(iPhi)，Phi=q d·D_alpha(z)omega。不得改变d与三主轴的夹角。

## 2. 完整三轴坐标算子铅笔：可以直接核实的公式

令u=z²，a=(0,-alpha,-1)，

    D(u)=u(u-alpha)(u-1),
    h(u,omega)=sum_i omega_i²/(u+a_i),
    L_ij=omega_i partial_omega_j-omega_j partial_omega_i,
    Delta_Q=sum_{i<j} L_ij²。

在实域物理映射X=f diag(sqrt(u+a_i))omega下，候选精确恒等式是

    f² D(u)h(u,omega)(Delta_x+k²)W
       =4D W_uu+2D' W_u +[q²u²-u A+B]W，               (2)

其中两个球面算子为

    A=-Delta_S²+q²(1+alpha-alpha omega2²-omega3²),
    B=-L_12²-alpha L_13²+q²alpha omega1²。              (3)

这里A/B是角算子，不能和几何半轴同名混用。式(2)在实域建立，再将解析系数身份用于复域；物理复坐标Jacobian的零集不可以直接除掉。

一个短核验路径：u径向与omega切向正交，g_uu=f²h/4，体积为f³sqrt(D)h du dOmega/2。径向项相乘后为4D partial_uu+2D' partial_u。完整角项是

    sum_{i<j}(u+a_k)L_ij²，{i,j,k}={1,2,3}，

而D h=sum_i omega_i²(u+a_j)(u+a_k)。展开角项和势项即得(2)(3)。也可核对坐标梯度的主符号及其在omega_i上的漂移项，避免遗漏角向一阶项。

### 2.1 两角算子确实有可检验的交换结构

要在C∞(S²)上证明

    [A,B]=0,
    0<=B<=A。                                         (4)

设V=sum_i a_i omega_i²、s1=sum_i a_i、T=sum_i a_j a_k omega_i²。则
A=-Delta+q²(V-s1)，B=sum a_k L_ij²+q²T。
对每对i,j都有L_ij T=-a_k L_ij V，因此
[Delta,T]+sum a_k[L_ij²,V]=0。旋转平方与Delta交换，其余乘法交换，给(4)第一式的直接代数证明。

第二式从B的非负二次型及

    A-B=-(1-alpha)L_13²-L_23²
          +q²[1-(1-alpha)omega3²] >=0                 (5)

得到，使用的是实S²上sum omega_i²=1。0<=alpha<=1时成立。

A-q²alpha=-Delta+q²[omega1²+(1-alpha)omega2²]，是标准球拉普拉斯加0到q²之间的二次势。它紧预解、完备谱的构造可复用C048/C141的方法，不假设B有独立紧预解。A每个有限维光滑本征空间因交换性被B保持；B在其中实对称，可以对角化。得到整个L²(S²)的实正交联合基Y_j，

    A Y_j=lambda_j Y_j, B Y_j=beta_j Y_j,
    0<=beta_j<=lambda_j。                              (6)

所有跨谱簇与内部重数都保留。用球谐全局序号按n及1<=rho<=2n+1标号，则min-max给

    n(n+1)+q²alpha <=lambda_(n,rho)
                  <=n(n+1)+q²(1+alpha)。               (7)

低簇可能相交，不预设全球简单谱；同时选择反演omega->-omega的奇偶性即可。需把形式交换提升到上述有限空间不变性，使用光滑特征函数和真实分部积分。

## 3. 联合谱如何替代已失去的m守恒

势是二次多项式，因此按球谐总次数只耦合l,l±2，但一个次数块内允许混合所有m。不要把三轴问题人为分成独立m。

令Pi_l为完整次数l投影。在(7)高n谱隙上，按C141的压缩逆法，争取与m无关的整块低泄漏和高泄漏：

    ||Pi_{<=n-2r}Y_j|| <= (Cq²/n)^r/r!,
    ||Pi_{>=p+2r}Y_j|| <= C0^r/(r!)²。                 (8)

常数和阈值必须明确，低有限头保留。球谐加法公式给整个次数块在Q上的Hermitian平方和估计，而非一个固定m的估计。由此完整证明

    |Y_(n,rho)(omega)|<=C(n+1)^s M^n exp(CM),
    M=2(1+||omega||)。                                 (9)

原壁数据只有同一个原p：

    a_j=integral_S² exp(iq d·D_alpha(z0)omega)Y_j(omega)dOmega。

原壁向量D_alpha(z0)d是固定实向量。用平面Taylor余项、(8)及完整次数块可争取

    |a_(n,rho)|<=C B0^n/n!。                           (10)

不除以任何a_j。解析边界数据本身并不普遍给(10)，必须用(8)这项实际二次势结构。式(8)–(10)尚须本轮写出完整证明与所有低阶边界。

## 4. 径向ODE、真实单模及一种新的无穷解析证明

将(2)投影到联合基。对z变量令P_alpha(z)=(z²-alpha)(z²-1)，每个j满足

    P_alpha r''+(P_alpha'/2)r'
             +(q²z⁴-lambda_j z²+beta_j)r=0。           (11)

等价于sqrt(P_alpha)(sqrt(P_alpha)r')'+(...)r=0。其有限奇点都在[-1,1]内（alpha=0、1端点有合并，须直接处理，不靠连续性）。真实z>1没有退化。

令v=P_alpha^(1/4)r，可核实

    v''+(q²+V_j(z))v=0,
    V_j=(q²z⁴-lambda_jz²+beta_j)/P_alpha-q²
            -P_alpha''/(4P_alpha)+3(P_alpha')²/(16P_alpha²)。 (12)

对每个固定j，V_j=O_j(z^-2)在实无穷处可积。用实半轴Volterra/Jost构造真实出射R_j^+，规范R_j^+=exp(iqz)/z[1+O_j(1/z)]并证明导数；这只是逐j存在性，不冒充联合估计。守恒流

    sqrt(P_alpha) Im(conj(R_j^+)(R_j^+)')=q

使R_j^+(z0)非零。设r_j=R_j^+/R_j^+(z0)，真实单模r_jY_j解决原E外域Dirichlet数据Y_j的问题。

### 4.1 原壁初值必须从独立实际正问题支付

用固定真实E及固定外球的outgoing DtN逆，在一个固定z领圈用chi(z)Y_j作lift。该固定度量与标准乘积度量等价，且||grad_S²Y_j||²<=lambda_j。因此

    ||chi Y_j||H1<=C sigma_j, sigma_j=sqrt(1+lambda_j)。

完整Green配对中dS/h_z=f sqrt(P_alpha(z0))dOmega，与omega无关，故

    sqrt(P_alpha(z0))|r_j'(z0)|<=C sigma_j²。           (13)

必须证明度量和配对常数不依赖j，不引用未知全模继续范数。

缩放状态(r_j,sqrt(P_alpha)r_j'/sigma_j)的导数矩阵为

    [0, sigma_j/sqrt(P_alpha);
     (lambda_j z²-beta_j-q²z⁴)/(sigma_j sqrt(P_alpha)), 0]。

由beta_j<=lambda_j，在固定切口补域紧路径上其范数<=C_K sigma_j。可得r_j及固定阶导数至多poly(n)exp(C_K n)。

### 4.2 不强迫重造一套三轴Hankel系数：用真实Green表示支付共同无穷邻域

新建议：先有真实单模外域解u_j=r_jY_j，再使用它的完整层势表示，而不是先假设径向形式渐近收敛。

设t_j=partial_nu u_j为参考椭球真实法向源，nu朝外域。保留

    u_j(x)=D_Gamma Y_j(x)-S_Gamma t_j(x)，             (14)

符号由外域Green重新核对。Dirichlet与Neumann两项均在，不能只保留一层。固定外域H1估计和弱法向迹估计应给
||t_j||H^-1/2+||Y_j||H^1/2 <=C sigma_j。

选实omega_j使|Y_j(omega_j)|=max_S²|Y_j|，则由L²归一化有
|Y_j(omega_j)|>=1/sqrt(4pi)。这是数学测试方向，不是新增入射。

对x=X(z,omega_j)，z正实足够大时，u_j(x)/Y_j(omega_j)=r_j(z)。对层势中每个y∈Gamma，令w=1/z。由于omega_j实且单位，

    |X(z,omega_j)-y| = f z [1-w omega_j·(y-c)/f+O(w²)]

在一个只依赖固定几何、对全部实omega_j和y一致的复w小盘中可选择解析平方根。这里绝对值在复域表示经实正半轴确定的复双线性距离分支，不能当Hermitian范数。核的
z exp(-iqz) Phi_k(X(z,omega_j)-y)
及其源法向导数，在w=0附近全纯且在足够的y迹范数中一致有界。

把(14)与真实迹范数结合，并除以上述有统一下界的Y_j(omega_j)，争取证明

    z exp(-iqz)r_j(z)在|z|>R_*及无穷处全纯，
    sup_|z|>=R_* |z exp(-iqz)r_j(z)|<=C sigma_j。        (15)

共同R_*只依赖固定E,k；即使只能得到C(n+1)^s H^n也足够。要逐项证明复核的分支、源法向导数、积分/弱配对全纯性和单模身份，不能将一个未知全场规范再命名为C。

(15)在整个大圆上确定出射germ，因此围绕[-1,1]的生成环固定此germ。径向ODE在Omega无其他奇点，沿紧路径继续与monodromy原则给出单值r_j。这里不主张所有径向解monodromy都平凡，不移除个别端点。

这条Green方案是本次待核的新实施办法；若发现缺口，可改用严格Lamé波表示，但不能拿不收敛的形式出射级数使用最大模。

## 5. 完整两相位：已知几何机制的输入必须重新支付

定义

    S_out(z,omega)=sum_j a_j r_j(z)Y_j(omega),
    W=exp(iPhi)-S_out, A_out=exp(-iqz)S_out。

按总次数每层2n+1项，(9)(10)(13)(15)应给Omega×Q紧集的完整正常收敛、所有固定阶混合导数和物理辐射。实空间场只声称在R³\Sigma的数学延拓；对Sigma不凭坐标形式断言最小奇异性。

充分增长目标为

    max(|A_out|,|A_out^sharp|)<=C exp(B(1+||omega||))/|z|,
    |z|>=R_*，omega∈Q。                               (H)

先定义完整F^sharp(z,omega)=overline(F(bar z,bar omega))；切片后反射通常换线，不能代替它。若能对需要的两族直线得到足够增长，就不强求更强(H)。

共同零点上的准确相位是

    g=Phi-qz=qz(d·omega-1)+q d·(D_alpha(z)-zI)omega，
    exp(ig)=A_out, exp(-ig)=A_out^sharp。

(1)把最后一项控制在q||omega||以内而非删除它。(H)于是提供有界omega上的局部径向有界和

    |Im(qz(d·omega-1))|<=L(1+||omega||)。              (16)

在每个实omega0!=±d，C141的两族各向同性直线仍完全位于同一个Q，以mu=d·omega参数化。对两相位限制到同一条线，(16)和全场尾支付C140紧切口引理的假设。xi=z的所有新增径向端仍在[-1,1]内，保持非零端费用与floor envelope，不假设proper投影或有限全局分支。

只对来自实际原壁的复二维胚应用两族切片：若W_z=0可选择角向横截线产生z非恒定曲线而矛盾；若W_z!=0，两族恒z曲线消去两个角向导数。由此在每个正规可达壁片上z恒定。该链按C141精确复用，但必须换成当前三轴实坐标Jacobian及合法可达域，不再有m守恒或旋转切向前提。

## 6. 真实焦盘与CB连通边界：新的可达壁闭合

不要宣称G_D\Sigma连通。一般连通开集去一个平面盘会断开，例如圆柱中的横截盘。

令O_infty为G_D\Sigma的无穷远连通分量。同远场只先给U_D=U_tilde_E于O_infty。定义Gamma_acc⊂partial D\Sigma：在该点足够小的单侧边界图中，整个外侧流体领圈属于O_infty。

### 6.1 非空性与相对开闭性

Gamma_acc相对开。它在partial D\Sigma中也相对闭：若x_l∈Gamma_acc趋向x不在Sigma，取一个避开Sigma的边界图，外侧半邻域连通。它与O_infty相交，因此全属O_infty，x也可达。

Gamma_acc非空。Sigma在过c的主轴平面y3=0内。D非空开放有正厚度，所以在+e3或-e3至少一方向有正的支撑高度。取D闭包在该方向的最大点x*，则x*不在Sigma；沿向外射线始终在G_D且不遇Sigma，可以通向无穷远。光滑单侧壁的小外侧领圈与该射线相连，故x*∈Gamma_acc。

### 6.2 先做局部刚性，再用真正的CB假设闭合

实际q_D的非零点在整个partial D稠密，由原场零Cauchy延拓证明；在Gamma_acc内当然也稠密。避开omega=±d的两条坐标曲线仍稠密。只在这些点取U_tilde_E外侧迹，建立当前完整W的共同复超曲面，再应用第5节。

若已证明该点z=b是常数，角向实开片通过整个Q解析性恢复完整共焦零壁。第7节将b固定为z0。因此Gamma_acc的稠密正规点在partial E，连续性使

    Gamma_acc⊂partial E。                             (17)

partial E是紧集且与Sigma距离正。因此Gamma_acc的闭包不接触Sigma。结合相对闭性，它在整个partial D中是非空开闭集。此时才使用题定的边界连通性，得到Gamma_acc=partial D。完整边界包含于partial E后，用等维开闭和材料内外分量论证得到D=E。

这不在隐藏流体中预设两场相等。相等先仅于O_infty；原壁刚性排除了隐藏领圈可以接入的可能性，最后才闭合全壁。若失去边界连通性，不能原样声称所有其他分量已被排除。

## 7. 常半径的分类有旧定理，也有一个直接全谱实现

可用C136任意方向共焦排除，但必须送完整原文和确切回执。也可从当前联合角基重建：若1<a<b为两张整共焦零壁，每个系数rho_j满足(11)，故

    integral_a^b sqrt(P_alpha)|rho_j'|²
       +integral_a^b (lambda_j z²-beta_j)|rho_j|²/sqrt(P_alpha)
       =q² integral_a^b z⁴|rho_j|²/sqrt(P_alpha)。       (18)

由0<=beta_j<=lambda_j，lambda_j z²-beta_j>=lambda_j(a²-1)。所以lambda_j>q²b⁴/(a²-1)的系数精确为零。完整角谱只留下有限模态，而非预设近似。

每个剩余模式用(12)和实可积势能量界得rho_j=O(1/z)。有限和可在真实较小共焦障碍外域继续到无穷，与原p+O(1/r)矛盾。只有第二张整共焦零壁真的建立以后才能做这项消去。

这证明b=z0的候选终端；是旧C136/C048机制的当前坐标重建，不独立计为本轮主要新颖性。

## 8. 第一条真正未证箭头

目前本札记的全链仍待Rethlas独立实现；不能把它写成T_ell已证。最具体的首任务是完整核对(2)–(6)，然后真正支付(8)–(15)：联合角谱的全部模式如何产生具有足够单值复继续和增长的同一实际场。物理/拓扑闭合(16)–(18)要单独检查，不能以全场表示自动代替。

若α=0端点暂时未付清，只报告严格三轴范围；若只获得正向继续而未得到原壁刚性，只报告承重中间定理。无数值证书、无全球新颖性声明、无将一般CB视为已解决的授权。
