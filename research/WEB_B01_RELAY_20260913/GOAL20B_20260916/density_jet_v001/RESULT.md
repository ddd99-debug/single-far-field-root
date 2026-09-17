# GOAL20B / density_jet_v001
# 第1轮：完整内壁径向校正的密度一阶插值界及259行驻定 Schur 中心的实际误差通道

日期：2026-09-16。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=1/20
INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
ACTIVE_PARENT=WEB-B01-R026/v033_goal20_final_continuous_checkpoint
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 已完成的物理误差通道与没有完成的门

本稿从原第20轮未验收的背景真场/节点评价误差接续，不重新核验20包、不重做归档、旧相容根或场拟合。
新恢复收据已经被实际读取：原版本1140项和全部非ZIP成员1291项齐备，数据提交为
`eda206f4b266806c2687d5b7bf6786d12ba5ea28`。这只固定输入字节，不升级任何数学审查状态。

当前具体配置仍是第一批第9轮由原无限算子定义的下降端点 P_*。其完整内迹零、完整外复迹严格非零。
没有把第12轮有限生成中心或参数区间中点改称这个端点，没有施加新源/几何更新。

本次真正完成：

1. 对同一个完整内 Dirichlet 校正场 W，不重算密度，而用一个匹配密度值与切向一阶导数的整 Helmholtz 场，
   在超奇核内准确减去一阶喷射。保留被减去场的完整 Green 恢复项、单层半跳跃和径向输运。
2. 在原 E_1.0006 复角域内，得到实际全模态径向校正界

       ||W_r|Gamma_-|| < 3.524e-13。                           (0.1)

   原全局二阶弱奇估计给1.055746409e-10。本稿改进的是同一量的上界，不是另拟合一个残差更小的场。
3. 将(0.1)与保存的全部259条预条件行、全部259个有限支撑高回代试探准确组合，保留物理幅度行的分母变化，
   对下文精确定义的“仅替换内背景径向数据”的驻定中心通道，得到

       eta_inner_background < .181899 < 1/4。                 (0.2)

   用旧径向界代入同一个相位通道主控表达式得到约53.957，不能以该旧表达式验收小于1的充分门。
   这不是原算子误差的下界，更不是原物理导数不可逆的结论。

**没有完成：** 本稿的 .181899 不是总 eta_center。其余背景场/外根、连续系数评价、生成中心到 P_*、
完整正/伴随反馈、实际 Schur 逆和后续非线性门尚未共同验收。没有新 F=0、全部 c_fin=0 或原平面波端点。
这项新数值门直接支付原 Schur 的一项物理评价误差，不以更小滤波尾或单独模式计数作为进展。

## 1. 原对象、直接证据与符号

使用 y=kX、r=|y|、mu=d·y/r。原 k,d、源中心和规范保持：

    q_(u,z)=a_inc+(u+i v)b_inc+z exp(i r mu), v=1/10,
    c=u+i v, s0=-a^-2, alpha=-1/(ab), A=1.0003。

a、b、u、z 均从锁定原512位区间读取，显示小数不是输入。当前两墙是 R_-=R^c+k_step、R_+=b+h，
物理 Legendre36 幅度10^-6。k_step不与波数k混同。

[S24] 表示原 `v024_goal20_same_phase_fredholm/RESULT.md`，其§2完整证明和 raw 给同一场表示

    U=U_tilde-W, W=(D_Gamma+lambda S_Gamma)varphi,
    lambda=1/(2a), varphi=B_Gamma^-1 r_-,
    r_-=U_tilde|Gamma_-, U|Gamma_-=0。                         (1.1)

U_tilde 是该原稿的有限出射表示加原完整入射，评价在**同一个实际 P_***，不是重建新几何。
W 保留整个真实出射校正，包括所有未显式模式。

直接 JSON `same_phase_parent.json` 与 [S24] 同字节绑定。其原完整旋转算子逆给密度在 s_d=1.003 中的界：

    M_phi=||varphi|| <= 3.685765565878e-17,
    M_r=||r_-|| <= 3.032434444671e-18。

取 s_i=1.0006、epsilon=.002，有 s_i exp(epsilon)<s_d；原大圆复旋转论证允许在目标域各点再作
半径epsilon的方向 Cauchy 估计。沿任意单位大圆，密度一阶导数≤M_phi/epsilon，二阶≤2M_phi/epsilon²。
这来自原真实密度的完整解析性，不把假定密度解析作为新前提。

本稿使用 [S24] 已作张量安全放大的几何界：

    d0≈1.6061584985420714e-5,
    d1≈.0011544451276365537,
    d2≈.0425856545700086。

它们控制每个所用旋转族的 R-a、球面一阶及二阶导数；程序读取准确整数端点。
完整双层/伴随双层绝对核积分界 K_D≤.983062311298 也直接继承。

[S30] 是 `v030_goal20_abel_normalized_high_block/RESULT.md`，提供完整角变换与实际相位几何因子；
[S31] 是 `v031_goal20_schur_feedback/RESULT.md`，提供原259维有限头、物理幅度等价行与驻定身份。
X、Y、Rhat 全部读取该版 feedback256 的准确十进制数组；Y文件存储行泛函的转置。
本稿不重新求这些数组的逆，也不称它们为真实 PDE 矩阵。

父证明均保持作者候选状态；使用它们不等于完成了全链独立审计。路径、固定提交、字节数及SHA256见INPUT_FILES.json。

## 2. 密度一阶插值：同一 Helmholtz 方程内的准确减加

以下先在真实光滑闭曲面上证明，再在原完整复旋转族中延拓。用实 q∈S² 参数化

    Y(q)=R(q)q。

复旋转估计中可将共同环境旋转消去，保持q实而R取复值。微分、法向和距离平方采用原解析双线性定义；
仅在取绝对上界时使用Hermitian欧氏范数。不得把复角点的普通共轭代替系数 Schwarz。

固定目标点x=Y(q)。令v_x为唯一切向量满足

    v_x·DY(q)t = d(varphi∘Y)(q)t, 所有球面切向量t。

可写 v_x=DY g^-1 grad_S varphi，g=(DY)^T DY。定义对任意z∈C³的整函数

    H0(z)= (1/(4pi)) int_(S²) exp(i d·z) dS_d,
    Hv(z)= (3/i)(1/(4pi)) int_(S²) (v_x·d) exp(i d·z) dS_d。

它们逐项满足 (Delta+1)H=0，并且

    H0(0)=1, grad H0(0)=0,
    Hv(0)=0, grad Hv(0)=v_x。

于是

    Phi_x(y)=varphi(x)H0(y-x)+Hv(y-x),
    psi_x(y)=varphi(y)-Phi_x(y)|Gamma                         (2.1)

在x的值与一阶切向导数均为0。Phi_x只是用来相减并完整加回的数学插值场，不改变原许可入射。
对参数x取定后，在观察变量z上微分势；不能把Phi_x随x的参数变化误加入这一固定密度算子身份。

取 G(x,y)=exp(i|x-y|)/(4pi|x-y|)，D、S分别为正号双/单层势，法向指向障碍物外。
由于Phi_x在整个内域满足Helmholtz，Green身份在外域给

    D(Phi_x|Gamma)-S(partial_n Phi_x)=0。

取外法向极限，记 N=partial_n^+D，得

    N(Phi_x|Gamma)=(-I/2+K')partial_n Phi_x。                  (2.2)

因此

    N varphi(x)=int_Gamma partial_(n_x)partial_(n_y)G(x,y)
                                      psi_x(y)dS_y
                    +[(-I/2+K')partial_n Phi_x](x)。         (2.3)

第一积分现在绝对可积，因为psi_x=O(dist_Gamma(x,y)²)，核至多O(|x-y|^-3)。有限部分定义中可能的
局部值/一阶贡献均因这两个喷射为零而消失；不是把原N直接当成未经正则化的普通积分。
第二项完整保留。特别地，即使某一目标点的插值法向导数为零，也不删除它在其他源点的贡献。

利用这样的平面波密度插值及Green身份正则化层势是已有方法，[EXT1]给出相应背景。
本稿不把这一方法本身宣称为首次提出。这里的贡献是对当前复旋转几何给出下述可计算全界，并把它接入原Schur误差。
所需(2.1)--(2.3)在此已完整推导，不引用一个未核对的定量黑箱。

## 3. 原复域中的可积核与近远分割界

所有常数依赖准确原a及d0,d1,d2。为简洁先把a视为准确值；代码按原区间端点分别向外代入。

### 3.1 距离、法向及插值数据

令

    Rb=a+d0, Rlo=a-d0,
    zL=2d0/a+(d0/a)²+(pi*d1/(2a))²,
    zD=2d0/a+(d0/a)²+(d1/a)²,
    Dmin=a sqrt(1-zD), Dmax=a sqrt(1+zD),
    cL=a sqrt(1-zL), cU=a sqrt(1+zL),
    Area=Rb Dmax, Y1=Rb+d1, Y2=Rb+2d1+d2,
    Nb=Y1/Dmin, gI=(1+d1²/Dmin²)/Rlo²。

zL,zD均小于.01。对于t=|q-p|∈[0,2]，解析距离s=|Y(q)-Y(p)|的支满足

    cL t≤|s|≤cU t,
    |exp(i s)|≤EG=exp(2a eL), eL=zL/(1+sqrt(1-zL))。

这是由 s²=R(q)R(p)t²+(R(q)-R(p))²，以及theta≤pi*t/2得到。
面积Jacobian模≤Area；法向模≤Nb。另有通常欧氏弦长界

    |Y(q)-Y(p)|≤L_chord t, L_chord=Rb+pi*d1/2。

逆度量由 g^-1=R^-2[I-(grad R)(grad R)^T/(R²+grad R·grad R)]给出gI。
故插值向量满足

    |v_x|≤V=sqrt(2)Y1 gI M_phi/epsilon。                      (3.1)

在同一复径向表示中，两个点差的虚部长度≤2d0。令EH=exp(2d0)。对整插值场的球面积分用
int d_i d_j/(4pi)=delta_ij/3和Cauchy--Schwarz，得

    |H0|≤EH, |grad H0|≤EH, ||Hess H0||≤EH/3,
    |grad Hv|≤EH V, ||Hess Hv||≤3EH V。

例如grad Hv的范数≤EH V来自两个线性球矩的Cauchy--Schwarz，不能把3倍前因子直接漏掉；
两个球矩各贡献1/sqrt(3)，恰好消去3。沿线段积分又给 |Hv(y-x)|≤EH V |y-x|。

沿任意球面单位大圆，psi_x的二阶导数不超过

    C2=2M_phi/epsilon²
        +EH{M_phi(Y1²/3+Y2)+V(3Y1²+Y2)}。

值与一阶为零以及theta≤pi*t/2给

    |psi_x|≤Qnear t², Qnear=pi² C2/8。

同时在整个曲面上有独立远场界

    |psi_x|≤A0+A1 t,
    A0=(1+EH)M_phi, A1=EH V L_chord。                        (3.2)

### 3.2 双法向核的完整主控

为控制每个正常弦比，置

    dD=a zD/(1+sqrt(1-zD)),
    es={pi*d1²/4+Rb*pi²(d2+d1)/8}/[Dmin*a²(1-zL)]
                         +dD/(2a Dmin),
    ms=1/(2a)+es。

则两端均有 |nu_x·(x-y)|/|s|²≤ms。
可直接核对：若R_p=R、R_q=R+d、h=(q-p)·grad R_p，则正常弦分子减去s²/2后准确为

    (R+d/2)(h-d)+d h/2。

沿大圆Taylor给 |h-d|≤(d1+d2)theta²/2，|d h|/2≤pi*d1²*t²/4，
再除以Dmin及s²下界，并补1/(2D_p)到1/(2a)之差，即得es。
这不是从有限点的法向值推导整圈弦比。

在x≠y处，直接微分G=e^(is)/(4pi s)得到双法向核：

    K_N=-(nu_x·nu_y)G'(s)/s
          -(nu_x·z)(nu_y·z)[G''(s)/s²-G'(s)/s³]。

因此

    |K_N|≤EG/(4pi)[k3/t³+k2/t²+k1/t+k0+kp*t],              (3.3)

    k3=Nb²/cL³, k2=Nb²/cL²,
    k1=3ms²/cL, k0=3ms², kp=ms² cU。

(3.3)保留了Helmholtz的全部径向核项，不以Laplace核代替。固定目标之后
int_(S²)f(|q-p|)dS_p=2pi int_0^2 t f(t)dt。

### 3.3 不把全局二阶密度界乘整个核积分

取delta=1/384。在t≤delta使用Qnear t²，t≥delta使用A0+A1 t，定义

    Jnear=k3 delta+k2 delta²/2+k1 delta³/3+k0 delta⁴/4+kp delta⁵/5,

    J0=k3(1/delta-1/2)+k2 log(2/delta)+k1(2-delta)
                            +k0(4-delta²)/2+kp(8-delta³)/3,

    J1=k3 log(2/delta)+k2(2-delta)+k1(4-delta²)/2
                            +k0(8-delta³)/3+kp(16-delta⁴)/4。

于是(2.3)第一项不超过

    Erem=Area*EG/2 [Qnear Jnear+A0 J0+A1 J1]。                (3.4)

第二项由继承的K_D和上述插值梯度界控制：

    Ejet=(1/2+K_D) Nb EH(M_phi+V)。                          (3.5)

由W=(D+lambda S)varphi以及外法向单层半跳跃，完整法向校正满足

    ||W_nu||≤Erem+Ejet+lambda(1/2+K_D)M_phi。                 (3.6)

最后不能删掉边界标签的切向项。由W|Gamma=r_-准确有

    W_r=(R/D_R)W_nu+(grad_S R·grad_S r_-)/D_R²,
    D_R²=R²+grad_S R·grad_S R。

所以

    ||W_r||≤(Rb/Dmin)||W_nu||+2d1 M_r/(epsilon Dmin²)。        (3.7)

这些身份先在实旋转成立。插值场、正常支及密度都在原复旋转域全纯，减去一阶喷射后有上述共同可积核，
故可以解析延拓并在同一个域中估计。目标复单位向量仍由原合法旋转覆盖；不无证增加密度宽度。
同一轴对称场因而在原填充E_1.0006上满足(3.7)。

### 定理3.1（同一个实际校正）

在所继承作者PDE前件下，原P_*的整个出射校正W满足

    ||W_r|Gamma_-||_(E_1.0006)
       ≤3.5226193348110557e-13 <3.524e-13。                    (3.8)

显示小数的方向以raw精确端点为准。数字由完整式(3.1)--(3.7)及原准确端点产生，
不是一次密度节点积分、有限散射截断或PDE重新求解。原bound/newbound之比大于299。
原旧上界仍是有效的，只是这里有更锐的已推导上界。

## 4. 原259条行的完整组合：不是用大逆范数粗乘误差

### 4.1 只隔离一个明确的物理评价通道

[S31]的同一完整混合实现写为

    M=[L B;C D], S_stat(M)=[I,-Yrow] M [I;-X]。

仍采用该稿的h_P幅度行，全部内实性高反馈保留。定义中间算子M_tilde如下：
在同一个实际几何和源上，仅在内实性和h_P幅度两处，把

    b_-=U_r|Gamma_-  换为  b_tilde=U_tilde_r|Gamma_-。

外场、外根、原相位和移动输出量全部仍为真实值，未作替换。
M_tilde只是分项误差的代数中间算子；不声称它本身是某个完整物理解的导数，也不声称它等于旧771维数组。
准确有 b_--b_tilde=-W_r。

对X、Yrow固定，有整个中心差恒等式

    S_stat(M)-S_stat(M_tilde)
        =[I,-Yrow](M-M_tilde)[I;-X]。                        (4.1)

因此本通道不需要先计算旧节点积分或为所有场模式作单独重新拟合。

### 4.2 先作准确行组合，再取连续L2范数

原有限坐标顺序为(y_0..127,x_0..127,dotu,10^17 dotx,10^17 doty)，权仍为

    Wfin=diag(8I128,I128,10^6,100,10)。

Rhat为原feedback256保存的259x259准确有理候选逆，Y文件为256x259，存储Yrow转置。
对第i个预条件输出，内相位测试多项式p_i的系数为

    0≤m<128: Rhat_(i,m)/w_i,
    128≤m<256: -(Rhat Yrow)_(i,m-128)/w_i。                  (4.2)

物理幅度系数a_i=|Rhat_(i,258)|/w_i单独保留。
(4.2)的所有点积先用整数准确相加，才取平方和；没有把Rhat、Y各自的绝对值先粗乘。
令P_i=||p_i||_L2，实际完整259行均计算，最大P_i<812411.928。
这是连续Fourier系数行的范数，不是单位相位圈的节点采样延伸。

### 4.3 全部试探低模式与高模式共同的迹界

[I;-X]的第j列给一个有限支撑出射场系数z_j（支持0..255），连同第j个原源特解。
低场输入是c或1；高输入是-X_x-c X_y。实际u仍是原完整区间，使用中点仅为了区间能量分解：

    ||z_j(u)||2
      ≤[sum_n ((x_n+u_mid y_n)²+v²y_n²)]^(1/2)
                       +u_radius[sum_n y_n²]^(1/2)。         (4.3)

这是对所有允许真实u同时成立的上界，没有把其值替换成中点。

不能把只适用于n≥128的迹误差界用于这些低模式。这里另给全n的完整界。
归一Hankel准确有限式可写为

    v_n(z)=e^(iz) sum_(j=0)^n c_(n,j)(-iz)^j,
    c_(n,j)=2^j n!(2n-j)!/[(n-j)!(2n)!j!] ≤1/j!。

所以对实a>0，所有n,k≥0均有

    |v_n(a)|≥1, |v_n^(k)(a)/v_n(a)|≤2^k e^a。

第一式是完整正平方和，第二式由有限多项式求导并用binomial求和得到，未删出射相位。
实际 |R-a|≤d0 下，完整Taylor级数的算子范数径向差不超过

    Delta_v=e^a(e^(2d0)-1)。

每一项的(R-a)^k在输出侧作乘法，v_n^(k)(a)/v_n(a)为输入对角；它们不被非法交换。
[S30]对所有n的完整角变换给||H_epsilon||≤sqrt(2)+V_-，
实际因子误差nu_-亦不依赖截点。于是完整内迹算子满足

    ||tau_- Vscr||_(l2->L2)
       ≤(1+nu_-)(sqrt(2)+V_-)(1+Delta_v)
                           /sqrt[pi(1-A^-2)]
       =T_trace <36.683842。                                (4.4)

所有正负频率都保留，最后投影不增大范数。
在真实内壁实段上，另由|P_n|≤1和完整几何级数给

    tau=a/[A(a-d0)]<1,
    T_point=(a/(a-d0))(1+Delta_v)
               sqrt[(1+tau²)/(2(1-tau²)²)]。                 (4.5)

实际源dotu的特解仍为[S31]已经识别的phi3 P3，差于原b_inc仅是准确第3模出射剪切；原源坐标未改变。
phi3(a)=0、phi3'(a)=s0，径向方程phi3''=-2phi3'/r-(1-12/r²)phi3在整个|r-a|≤d0给

    Phi3=d0 |s0|/[1-2d0/(a-d0)-d0²(1+12/(a-d0)²)]。

证明：将方程沿径向线段积分，sup|phi3|≤d0 sup|phi3'|，移到左侧即得；分母经严格验证为正。
内相位填充椭圆上的P3模取准确正Laurent和，平面项取exp[(a+d0)(s_i+s_i^-1)/2]，
实壁平面项模为1。源x,y特解包含原缩放10^-17。

于是可按每个原有限权求出

    Tsum=sum_j w_j ||V_j|Gamma_-||_L2,
    Psum=sum_j w_j ||V_j|Gamma_-||_C0(real wall)。              (4.6)

程序保存全部259列的系数能量界及(4.6)，不是通过角节点最大值估计它们。
其中sum_j w_j||z_j||2<1714.010318。

### 4.4 幅度分母变化与完整中心通道

设Cp=(1+|u|/v)/|alpha|，实际d_-=P_u b_-满足dmin>9.62。
由(3.8)，shadow denominator满足

    |P_u b_tilde|≥dmin-Cp delta_b>9，delta_b为(3.7)的准确上端点。

内实性行之差为Im_#[(b_--b_tilde)^# V_-]/v。
连续L2 Cauchy--Schwarz与(4.2)给第i行相位通道≤P_i Tsum delta_b/v。
物理幅度仍为Legendre36，不是Fourier36；|f_36|≤73||f||C0给

    |amplitude_true(V)-amplitude_shadow(V)|
     ≤73 Cp² delta_b ||V_-||C0/[dmin(dmin-Cp delta_b)]。

因此全部有限权下的完整中心通道满足

    ||Wfin^-1 Rhat [S_stat(M)-S_stat(M_tilde)] Wfin||infinity
      ≤max_i delta_b {P_i Tsum/v
              +a_i 73 Cp² Psum/[dmin(dmin-Cp delta_b)]}。
                                                                  (4.7)

### 定理4.1（实际259行预算）

对原feedback256的全部X、Y、Rhat和固定Wfin，向外有理验算得到

    (4.7) ≤ .18189811864393484 < .181899 <1/4。                (4.8)

相位通道最大上界<.180033584，幅度通道最大上界<.002000787。
总最大行是163（0起算）；它按同一行两部分相加后取最大，未假定两个最大出现在同一行。
所有259行的准确分数、所有试探列以及每项贡献均在run1/density_jet_certificate.json。

作为同尺度对照，使用旧delta_b代入**相同相位主控表达式**，其数值约53.956954。
这是原充分上界表达式的数值，不是实际误差的下界；本稿不据此宣称旧Schur或真实DF奇异。

## 5. 接回总门：新完成一项，未完成项不藏进它

本稿可在原足够条件中支付一个小于1/4的中心子项：

    eta_total ≤ eta_array + eta_inner_background
                    + eta_center_remaining + eta_feedback。

其中eta_inner_background是(4.7)。
eta_center_remaining必须另外比较S_stat(M_tilde)与保存hatS，它仍含外部真实数据、
连续有限段/物理幅度评价、原生成中心到P_*等；不能把M_tilde命名为保存数组从而令这项为零。

原完整反馈仍为

    S=S_stat(M)-(B-YD)D^-1(C-DX),
    f_eff=f_L-Bx_f-Y(f_H-Dx_f)-(B-YD)D^-1(f_H-Dx_f)。

22.318是继承的完整高逆界，不使未计算的正/伴随残差或高右端消失。
本稿没有完成这些全函数量，也没有完成epsilon_node、原259维物理Schur逆或当前全DF逆。
没有新有限点求积、百万模式矩阵或零点验收。

研究选择上的净变化是：不再把旧全局二阶内法向粗界送入病态行组合；对当前实际密度用一阶喷射抵消，
把一个明确的背景误差通道置于可分配的总门预算内。下一工作应利用这项余额处理尚未覆盖的中心/反馈，
而不是继续单独改善已经足够小的滤波尾。

线性门以后仍须真正合法的移动域非线性闭合。V_M-Ee_M-(DE)[h]r_M、外输出g'Dmu、
通量(Dw)g、原源—几何混合项和谱表示DB/DQ全部保留。本稿没有使用临界L2整球的无证同宽IFT。
原纯平面波端点仍要求辅助源消失且两张不同合法壁和完整出射场通过极限；当前混合源不满足该终端。

## 6. 实际执行、继承范围和交付

读取最新HEAD与恢复收据后，固定全部输入到bdc5b66b35475e3b9ff58c4ebe64ab176985a286。
本轮直接输入13项，以路径、SHA256和大小核验；这不是重审1140文件或20个旧包。
远端另一第20轮实子午矩稿作方法比较被读取，但其定量常数没有用于(3.8)或(4.8)，没有与原版拼接。

certify_density_jet.py只用标准库整数、Fraction及向外512位开方/初等界；矩阵Rhat*Y以整数准确求和。
所有最终显示值均来自原始分数；测试代码只是有限代数回归，不替代一般分析证明。
重放事实见REPLAY.json。第一次新程序执行的JSON分数字符串转换错误已修复，失败stdout/说明保留在development；
没有从失败执行接受证书，也没有伪称临时代码与最终字节相同。

本轮没有调用旧根、旧场拟合、旧预测器、旧二阶主程序、RH、独立代理或GitHub写操作。
新版只导出符合WEB_GIT_PAYLOAD_V1的增量；所有旧不可变输入按固定提交/路径引用，不递归装入旧ZIP。
恢复收据的原数据发布与本版待发布是两个不同事实；新RESULT被导出不等于已经在远端。

```text
INNER_COMPLETE_RADIAL_CORRECTION_BOUND=LT_3_524E_MINUS_13
STATIONARY_CENTER_INNER_BACKGROUND_CHANNEL=LT_0_181899
FULL_ETA_CENTER=NOT_CERTIFIED
FULL_ETA_FEEDBACK=NOT_CERTIFIED
PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=1/20
WEB_SESSION_STATE=CONTINUE
```

完整来源、读取范围和可执行命令另见SOURCES.md、INPUT_FILES.json、README_REPLAY.md。
