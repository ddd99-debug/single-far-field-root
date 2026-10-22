# GOAL20B / outer_table_machine_v001
# 第12轮：外记录表到原机器块的验收，以及完整259维驻定中心的可逆性

成稿日期：2026-09-17。Campaign 原日期和计数保持。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=12/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/inner_phase_continuous_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_TERMINAL=UNRESOLVED
```

## 0. 本轮新增及准确限制

第11轮已关闭固定试探的内连续相位到机器块，第10轮已关闭物理幅度。尚未关闭的固定试探中心接口是：
第6轮精确定义的外记录表实现 A_tab 到原771维机器数组的差。

本轮完成该接口，并补上已有有限数组证书的缩放与算术转移，得

    新外机器通道（经过原准确Pnu逆） <1.109e-13；
    ||I-Pnu^-1 Wfin^-1 Rhat S_stat(M_phys) Wfin||inf
         <= 0.457592696856038889208767082738260564887067450716 <0.458<1。                              (0.1)

这里 S_stat(M_phys)=[I,-Y] M_phys [I;-X] 是在原实际端点、完整物理响应上定义的259维驻定中心，
不是保存数组，也不是完整 Schur。由(0.1)及原Rhat可逆性，该**实际驻定中心**可逆；令

    A_stat=Wfin^-1 Rhat S_stat(M_phys) Wfin，

则

    ||A_stat^-1||inf <= 3.51324463335824973625866517281254569679401286117 <3.514。                   (0.2)

(0.2)不是未经缩放的 ||S_stat^-1||，更不是 ||S_phys^-1|| 或完整DF逆。
所有新结论均以准确列出的继承作者PDE/通道前件为条件；没有独立重新审查父证据。

**未完成：** 完整连续高反馈 s_dual D^-1 r、右端反馈及非线性闭合仍未验收。
当前P_*没有更新，内迹为零、外复迹严格非零；没有新混合源零点或原系数一平面波终端。

## 1. 同一个原物理对象与这次比较的有限实现

原k,d、源中心及 q=a_inc+(u+i/10)b_inc+z p_d 不变。第一批第9轮的原无限算子定义端点P_*保持。
背景到比较中心、比较根的差继续按GOAL20B第1--9轮的准确链保留，不以有限生成中心替换P_*。
原高块D的截点128和逆界22.318仍在原p=0、权8空间使用。

原准确常数 a,b=a+2pi、alpha=-1/(ab)、beta=phi3'(b)、A=1.0003 和 v=1/10不变。
本轮的ug取generator_input.txt的准确十进制保存值；c_g=ug+iv。ug不是本轮重新选的物理源。

原固定试探

    V=Vscr[x+c_g y]+phi3(r)P3(mu) dotu
                          +10^-17 exp(i r mu)(dotxi+i doteta)

保持。phi3P3与原b_inc的低出射剪切已由父稿识别，不是新增许可入射。
J=[I;-X]的高场支持128..255和低场支持0..127均原字节保留，x_f同样保留。
有限权仍为

    Wfin=diag(8I128,I128,10^6,100,10)。

这些有限支持是试探本身的定义，不截断物理背景校正或完整高逆。

### 1.1 第6轮的准确记录表对象

每个旧标签l=0,...,1023记录

    (rhat_l,what_l,mhat_l,dhat_l,Hhat_l,mrhat_l,that_l,ghat_l)。

本轮把每个保存十进制数当作准确有理数。mrhat代表旧Q B_r数据，而非I B_r。
以同一复杂坐标 muhat=x(what)=(what+what^-1)/2 及原准确alpha,beta定义

    Khat=Hhat*beta*P3(muhat)+(Hhat*mrhat+that)/dhat，
    Chat=(Khat/alpha-beta*v*P3(muhat))*mhat，
    Gtab(V)=Hhat*I V(rhat,muhat)-Khat*P_ug V(rhat,muhat)+Chat*dotu。 (1.1)

I=Im_#/v，P_ug=(Re_#-(ug/v)Im_#)/alpha。#一律是系数Schwarz，先对函数作分解，再在复杂坐标评价。
(1.1)保持原源投影、外根速度以及由that表示的非零残差移动输出。它与旧生成器未重组公式的准确代数等价：

    hplus=-P_ug V/dhat+mhat*dotu/(alpha*dhat)，
    Gtab=Hhat*(I V-beta*P3*P_ug V)
         +(Hhat*mrhat+that)*hplus
         +beta*P3*mhat*(Hhat/alpha-v)*dotu。                   (1.2)

本轮没有重新评价Bg背景、密度或根。Gtab不是在整条相位圈上重新定义的物理映射；它是第6轮已有的明确有限节点实现。
第6轮的连续到表误差已经支付，本轮不重复支付，也不把表值称为真场数据。

### 1.2 原机器数组身份

原mixed_matrix.txt为771x771，模式数384。外正相位频率k=1,...,258对应原机器行384+k-1。
本轮使用全部515个基方向：

    y0..255 -> 原列0..255；
    x0..255 -> 原列384..639；
    dotu,dotxi,doteta -> 原列768,769,770。

低外行1..130与feedback256的L/B第128..257行对应；高外行131..258与C/A_high第128..255行对应。
**132870个原机器/分块条目逐个准确有理数相等。** 原mixed_rhs的低/高选取还与原fL/fH的515项逐项相等。
X,Y,x_f,Rhat以及这些分块均与原有限证书的SHA绑定；没有重新求逆或换用另一版本。

## 2. 每个保存外表标签上的完整试探求值

本轮直接评价全部1024个标签，不用反射代替后一半。表中背景标量可能不逐字满足反射；这项事实不被忽略。

### 2.1 径向/角向增长在同一表达式中配对

令

    v_n(r)=i r^(n+1)H_n(r)/(2n-1)!!=exp(i r)w_n(r)，
    w_0=1，w_1=1-ir，
    w_(n+1)=w_n-r^2*w_(n-1)/[(2n-1)(2n+1)]。               (2.1)

H_n是第一类球Hankel；完整有限式见SOURCES中的DLMF原规范。(2.1)可直接按有限式逐项核对。
实a处完整正平方和保证v_n(a)不为零；本次所有分母区间也实际排除零。

以L_n(w)=P_n(x(w))/w^n和d=r-b，原模式准确为

    psi_n=(a/r)[a*w/(A*r)]^n sqrt(n+1/2)
                     exp(i*d) w_n(r)/w_n(a) L_n(w)。        (2.2)

exp(i(b-a))=1来自原准确b-a=2pi，不通过相减两个舍入常数取得。
(2.2)先配对径向衰减与角增长，避免把指数小数舍为零后再放大。
L_n采用完整Legendre递推，包含原所有正负Laurent频率。

同点Schwarz伙伴使用exp(-i*d)、反号多项式w_n^-(r)和w_n^-(a)，不是对复杂点处psi_n的值直接取共轭。
置psi_R=(psi+psi#)/2、psi_I=(psi-psi#)/(2i)，有

    P Vscr[x+c_g y]
      =[(psi_R-ug*psi_I/v)x-(ug^2+v^2)*psi_I*y/v]/alpha，
    I Vscr[x+c_g y]=psi_I*x/v+(psi_R+ug*psi_I/v)y。          (2.3)

所有真正出射虚部保留在(2.1)--(2.3)和区间中。

### 2.2 原三个源特解及全部余项

phi3为完整径向Helmholtz函数，phi3(b)=0、phi3'(b)=beta。
以f=phi3/beta在b展开，f0=0,f1=1。径向ODE的准确系数递推为

    b^2(n+2)(n+1)f_(n+2)
      =-2b(n+1)^2 f_(n+1)-[n(n+1)+b^2-12]f_n
                          -2b f_(n-1)-f_(n-2)。            (2.4)

负下标系数为零。代码取到25阶，但另加全部值尾。
取delta=.01、rl=b_lo-delta，完整径向积分界给

    Mphi=|beta|*delta/[1-2delta/rl-delta^2*(1+12/rl^2)]。

每个保存点检查|r-b|<3e-10；t=|r-b|/delta<1时，所有26阶及以后项之和不超过

    Mphi*t^26/(1-t)。                                      (2.5)

源dotu的phi3P3具有实系数，所以Im_#恒等于零，即使目标坐标复杂；其P投影仍完整保留。
两个平面方向分别评价exp(i r mu)、exp(-i r mu)以及相应的正负i系数。
整个指数通过缩放到|z|<=1/2后的160阶级数和准确剩余上界

    |z|^161/[161!*(1-|z|/162)]                              (2.6)

包围，再逐次平方。没有将原入射换成有限许可源。

### 2.3 实际运算与记录

场评价使用512位有向整数端点；原a,b,alpha,beta的输入区间原样包含，不因工作精度而收窄。
每个标签输出515个Gtab基值，并输出记录的-ghat作为独立右端列。
全部1024个dhat的模下界均大于.9；(2.5)、(2.6)、径向分母和正规范平方根均经区间运算。

输出复值向外转为192位矩形用于FFT，每个值保存四个整数端点。
完整节点数据按实际有限计算块保存；没有丢弃中途频率或用显示小数代替整数。
此处n>=256为零只属于原固定试探，不属于完整物理问题。

## 3. 准确表公式到原机器数组：完整FFT直接比较

定义第6轮A_tab所用的准确节点规则

    D_(Q,k)Gtab=Q^-1 sum_(l=0)^(Q-1) Gtab_l exp(-2pi i k l/Q)，Q=1024。

本轮对全部515个基方向以及记录右端执行完整有向整数FFT，所有1024频率参与运算；只导出目标1..258系数。
准确单位根由exp[-i(b-a)/1024]的完整区间取得。所有蝶形加减、复乘和最后除Q均向外舍入。
不假定原libquadmath或旧FFT正确舍入；而是直接比较本轮完整包含与原保存有理条目。

对基方向n、目标频率k，记

    d_(k,n) >= |Re(D_(Q,k)Gtab_n)-Mmachine_(384+k-1,col(n))|。 (3.1)

复Fourier矩形完整保存，取实部只是原实有限方程的定义，不以它掩盖函数差。
本轮所有132870个操作条目中最大差上界为

    8.18253818999126612715198900588327667114568406652E-29 <8.183e-29。

记录-ghat的全部258系数到原机器右端的最大差上界为

    1.76663844325388040237993040045783918624992127016E-44 <1.767e-44。

这两个数字都只是保留条目的上界，不是物理残差或独立Schur证书。
旧舍入常数、试探函数求值、旧反射计算和FFT有限算术的影响，在(3.1)的直接比较中一并吸收。

### 3.1 完整固定试探与预条件行

设q_n=sum_j w_j |J_(n,j)|，q_n^f=|[0;x_f]_n|。这些原系数的上界已由第11轮保存；
本轮重新用原X/x_f的准确有理数核对它们覆盖全部515个基方向。
令

    T_k=sum_n q_n d_(k,n)，
    T_k^f=sum_n q_n^f d_(k,n)。                              (3.2)

原连续外测试p_(i,k)来自Wfin^-1 Rhat[I,-Y]，U_i=sum_k|p_(i,k)|由第6轮准确整数点积绑定同一个Rhat/Y。
所以在同一有限加权范数中，外机器通道的每行可取

    e_i^tab=U_i max_(1<=k<=258) T_k。                       (3.3)

(3.2)保留全部-X和三个源特解。把每个条目先作差，再求(3.2)；不是先比较大矩阵范数后忽略其规模。
(3.3)只用于已固定试探族，不把单位圈点求值延伸成任意无限高输入上的有界算子。
第19轮揭示的无限伴随采样障碍完全保持。

### 3.2 原准确秩一逆

第9轮的原实际列nu满足|nu_i|<=n_i、1-nu_256>=1-n_256>0，且

    Pnu^-1=I+nu e_256^T/(1-nu_256)。

不选nu中点、不重新计算旧包含。本轮逐行使用

    e_i^new=e_i^tab+n_i e_256^tab/(1-n_256)，                (3.4)

实际得到

    max_i e_i^new = 1.10895314333571123782364712141819386416504301461E-13 <1.109e-13。                     (3.5)

将它与第11轮已经包含内相位/幅度的逐行预算相加，得

    eta_connected = 0.457592696850809418411357023624816707366866869999。

累计数不能再次加上第11轮旧累计值。

## 4. 驻定右端同样比较，但不宣布Newton步

表右端取记录的-ghat；原机器右端与其低/高fL/fH的准确身份已核对。
设e_k^g为该右端FFT到原机器右端的误差，则

    e_i^rhs <= U_i max_k(e_k^g+T_k^f)，
    e_i^rhs,new <= e_i^rhs+n_i e_256^rhs/(1-n_256)。          (4.1)

(4.1)同时保留E f和-E M[0;x_f]，不是只比较g而删去算子作用。
实际新增外记录表到机器驻定右端通道为

    2.42838091359615061249563250969333981609657388928E-35 <2.429e-35。                                 (4.2)

它不降低或撤销此前完整背景/根转移的右端上界，不修复旧1e-9试设分配；完整s_dual D^-1 r_f仍未验收。
当前未应用任何参数或几何更新。

## 5. 不再只是子通道：完整物理驻定中心的有限可逆性

定义原完整物理混合算子

    M_phys=[[L,B],[C,D]]，
    r=C-DX，s_dual=B-YD，
    S_stat=L-BX-Y(C-DX)=[I,-Y]M_phys[I;-X]。                (5.1)

这里D是无限高块；S_stat虽然只涉及有限支撑行/列，但背景场、真实根及其校正都是完整物理对象。
不能将(5.1)中M_phys换为原机器数组；正是前11轮与本轮的桥接控制这两者之差。

### 5.1 有限数组算术必须另付费

记S_stat^arr为原准确保存L/B/C/A_high数组按同一X/Y形成的驻定中心，hatS为保存Schur候选。
原finite_feedback_certificate已用整数算术证明

    ||I-Rhat hatS||inf <= q_arr，
    ||S_stat^arr-hatS||inf <= epsilon_stat。                  (5.2)

本轮使用(5.2)的原准确分数，不重求旧矩阵逆。
实际读取原Rhat并计算||Rhat||inf，原Wfin条件数为10^6，于是

    ||Wfin^-1 Rhat S_stat^arr Wfin-I||inf
         <=10^6(q_arr+||Rhat||inf epsilon_stat)=epsilon_arr。 (5.3)

经过原Pnu^-1后还需支付

    epsilon_arr,new=||Pnu^-1||inf epsilon_arr。

其本轮原始上界为 5.22947079741005911344385752020058071689009203093E-12。这是完整阵列缩放的费用，不得把旧未缩放q直接搬到新有限范数。
(5.2)不包含真实无限高反馈；代码不使用旧有限高逆1.874替代物理D^-1。

### 5.2 望远镜身份与总驻定中心门

前轮的准确符号为 A_phys-A_tab+nu e_256^T=E_known。
补上本轮外表到机器接口、已经验收的内相位/幅度接口后，对

    A_stat=Wfin^-1 Rhat S_stat(M_phys) Wfin，
    Pnu=I-nu e_256^T，

准确有

    A_stat=Pnu+E_connected+E_arr。

其中每个已知通道都只算一次，nu单列保留，而E_arr是(5.3)的同空间阵列算术差。
结合(3.4)、父稿逐行预算及(5.3)，本轮得到

    ||I-Pnu^-1 A_stat||inf <= eta_stat
        =0.457592696856038889208767082738260564887067450716 <.458<1。                               (5.4)

### 定理5.1（实际完整驻定中心可逆，不是完整Schur可逆）

在所列继承作者前件和本轮新计算下，原实际P_*的有限矩阵S_stat(M_phys)可逆。
此外

    ||(Pnu^-1 A_stat)^-1||inf <=1/(1-eta_stat)，
    ||A_stat^-1||inf <=||Pnu^-1||inf/(1-eta_stat)
                     =3.51324463335824973625866517281254569679401286117 <3.514。                 (5.5)

证明。原(5.2)的缺陷小于1，使有限方阵Rhat可逆。Wfin、Pnu亦可逆。
令Z=I-Pnu^-1 A_stat，则||Z||<1，级数sum_(j>=0)Z^j在完整有限算子范数中收敛，
为Pnu^-1 A_stat的双侧逆；右乘Pnu^-1得到A_stat^-1。逐步共轭回原坐标即得S_stat可逆。
全部级数尾由||Z||^(J+1)/(1-||Z||)控制。证毕。

(5.5)不表示已经数值求出S_stat或nu的带符号条目；它是利用完整包含和已定义物理矩阵取得的可逆性证明。
也不为非线性问题提供未证明的同宽几何Banach球。

## 6. 准确剩余义务：完整反馈，而非旧中心再求逆

真实Schur仍为

    S_phys=S_stat-s_dual D^-1 r，
    r_f=f_H-Dx_f，
    f_eff=q_stat-s_dual D^-1 r_f。                           (6.1)

本轮没有认证(6.1)的完整连续r、s_dual、r_f；不能因S_stat可逆就令这些反馈为零。
例如充分的下一接受门是

    ||Pnu^-1 Wfin^-1 Rhat s_dual D^-1 r Wfin||inf
                         <1-eta_stat
                         =0.542407303143961110791232917261739435112932549284。                     (6.2)

右侧是**剩余预算，不是已经证明的反馈上界**。
沿用物理高块||D^-1||_8<22.318，可改为证明正确对偶/乘积范数中的

    ||Pnu^-1 Wfin^-1 Rhat s_dual||_(X_H->linf)
      *||r Wfin||_(linf->Y_H) < 0.0243035802107698320096439159988233459589986804052。                 (6.3)

(6.3)目前未计算通过。它明确区分p=0权8的无限高空间和259维有限权，不混用两个逆常数。

下一步应直接用剩余裕量和现有X/Y/x_f处理真实连续反馈及右端，不重算本轮1024外表标签、内相位或幅度。
即使随后完整线性Schur通过，仍须合法移动域的非线性闭合、全部c_fin=0和纯平面波出口。
原(DE)r、g'Dmu、(Dw)g、DB/DQ、原源约束以及任意高模式的物理幅度反馈始终保留。

## 7. 实际执行、复算与保存

全部1024外表标签直接评价一次，没有重求根或重算Bg背景。
完整515个试探基及独立记录右端列全部进行1024点有向FFT，导出258个目标频率。
原132870个外机器/有限块条目和515个右端选取实际核对。

九份FFT最终JSON、最终接受JSON及精确回归在独立输出目录重算；第二次FFT复用第一次节点数据，
不冒称全部1024标签两遍。另有选定八个标签作第二次直接场评价并逐字段比较。
实际执行范围、退出状态和所有字节比较以REPLAY.json为准，不伪造未记录的历史退出码。

2262项精确有限回归检查完整Hankel多项式递推、源投影/外行重组、整数区间算术、FFT符号/负频和秩一身份。
回归不替代父PDE证明；本次所有检查都是同作者检查，不是独立审查。

前台只执行本轮有限算术。没有旧求根、背景/密度拟合、旧研究main、原矩阵重新求逆、GitHub写入或本地RH。
依赖只按本轮需要读取实际原件；没有历史归档恢复。
导出遵守WEB_GIT_PAYLOAD_V1。PUBLISH_PENDING只表示尚无本地发布回读，不阻塞后续数学。

```text
OUTER_EXACT_TABLE_TO_ORIGINAL_MACHINE_FIXED_TRIALS=ENCLOSED
ALL_STATIONARY_CENTRE_EVALUATION_CHANNELS=CONNECTED
PHYSICAL_STATIONARY_259_CENTRE=INVERTIBLE_UNDER_DECLARED_AUTHOR_PREMISES
NORMALIZED_STATIONARY_CENTRE_DEFECT=LT_0_458
SCALED_STATIONARY_CENTRE_INVERSE=LT_3_514
COMPLETE_HIGH_FEEDBACK=NOT_CERTIFIED
FULL_PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=12/20
WEB_SESSION_STATE=CONTINUE
```
