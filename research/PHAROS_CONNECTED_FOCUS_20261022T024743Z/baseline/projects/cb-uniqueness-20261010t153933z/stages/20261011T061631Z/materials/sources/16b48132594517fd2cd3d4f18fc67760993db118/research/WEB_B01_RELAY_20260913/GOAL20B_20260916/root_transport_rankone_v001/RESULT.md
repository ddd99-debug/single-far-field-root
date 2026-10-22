# GOAL20B / root_transport_rankone_v001
# 第8轮：同源根转移的无根差导数积分、原源秩一项与全部259行余项

成稿日期：2026-09-17。Campaign 的原始日期和编号保持不变。

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=8/20
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/source_covariance_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 0. 本轮没有完成总根转移的小扰动验收；确实完成的结构与计算

第7轮已对齐外部源参数，但它的外行仍在原真根 h_* 上；第6轮连续节点评价的起点则是同源 Bg 的比较根 h_g。
本轮处理这两个明确对象之间的整个外行差，不重算原节点、旧根、背景拟合或已闭合表示桥。

新结果为：

1. 将完整移动相位系数变回固定 w 轮廓。相位 Jacobian 与 chi 的分母准确消项，随后分部积分消去根差的角导数。
   最终的同源根变分核只乘 h_g-h_*，而不乘其导数；背景和试探的全部偏导仍保留。
2. 从该核中抽出一个准确的、只作用于原 dotu 列的秩一项。这不是新增许可入射或删去源方程。
3. 对原259行、259个试探和原有限权，余下完整根转移的范数实际认证为

       eta_root_remainder <= .10839093694336197994... < .108391 < .12。

4. 将它与第7轮已知通道、第6轮外部连续评价通道连接后，**保留明确的秩一项**的已知余项小于

       .35418389146917857697... < .354184 < .36。

不能把第4项改写成 eta_center<.36。被保留的秩一列尚未数值评价；内相位/幅度到数组、机器算术及完整高反馈也未验。
对未分解的根转移，本稿实际主控表达式约8033.075，没有满足试设的 .5 分配。
这是上界表达式未达到预算，不是实际误差大于8033、不是导数奇异，也不是物理分支被排除。

本稿还给同一根转移的驻定右端上界 <1.116e-5；它很保守，不能接受一个Newton步。
当前物理点没有更新；完整内迹为零、整个外复迹严格非零，原纯平面波终端未解。

## 1. 原对象、比较路径、全部原源

使用原无量纲 r=k|X|、mu=d·X/|X|，固定原 k,d、源中心、a、b=a+2pi、alpha=-1/(ab)、beta=phi3'(b)。
保存源 lambda_g=(u_g,z_g) 是 generator_input 的原准确小数，v=1/10，c_g=u_g+i v。
本轮不把它或任何区间中点升级为原端点的实际参数。

Bg 是第5--7轮已经识别的完整函数：

    Bg=phi0+c_g phi3 P3+H_A+c_g H_B+z_g P0,
    P0=exp(i r mu)+H_P,
    H_j=sum_(n=0)^191 s_(n,j) psi_n,
    psi_n=A^-n sqrt(n+1/2) H_n(r)/H_n(a) P_n(mu), A=1.0003。

H_n 是第一类球 Hankel，原192x3系数文件不改。phi_l 是完整径向函数；平面指数不作许可源截断。
原物理总场依然为 U=B_lambda*-(W-Delta)，其中 B_lambda 是同一192项源仿射族。
Bg=B_lambda_g 只是比较背景；lambda_* 至 lambda_g 的完整行差已由第7轮支付。本轮不改变物理配置。

以下只定义比较路径

    R_t=b+h_*+t s, s=h_g-h_*, 0<=t<=1。

继承的严格全函数界为

    ||h_*||A_9.92 <= h0,
    ||s||A_9.92 <= 2e-12,
    h0=2.37044439923976007295...e-10。

h_g 是第5轮完整收缩构造、第6轮已识别的同一比较根；它满足 P Bg(b+h_g)=0。
h_* 是原真实 U 的投影根，通常不满足 P Bg(b+h_*)=0。
比较路径 R_t 不被称为物理零路径；尤其在中间 t 不假设 P Bg=0。

记

    I=Im_#/v,
    P=(Re_#-(u_g/v)Im_#)/alpha,
    H(mu)=alpha v+beta v(u_c-u_g)P3(mu), u_c=1.545345,
    m(r,mu)=I Bg(r,mu), g(r,mu)=H(mu)m(r,mu),
    f(r,mu)=P Bg(r,mu), d=f_r。

# 始终为物理函数的系数 Schwarz；随后作解析延拓，不用复杂点的普通实部或共轭。
在任意 R_t 上，m_R=m(R_t,mu)，g_R=g(R_t,mu)。当 t=1 时才可以使用 Q Bg=I Bg。

原试探

    V=phi3 P3 dotu +10^-17 exp(i r mu)(dotxi+i doteta)+Vscr[x+c_g y]

保持全部原源。phi3 P3 仅为原 b_inc 的已识别出射坐标剪切。
J=[I;-X] 的259列的场系数支撑0..255，x_f支撑128..255；这是试探本身的定义，不截断物理场或完整高逆。
有限权 Wfin=diag(8I128,I128,10^6,100,10) 不变，dotu 是第256个坐标（从0计数）。

所有继承PDE证据保持作者候选状态。准确输入路径、大小及SHA256见 INPUT_FILES.json。

## 2. 完整相位系数：先消 Jacobian，再比较根

置

    x(w)=(w+w^-1)/2, S(w)=(w-w^-1)/2=w x'(w), K=A/a,
    zeta=w/[K R(mu)], mu=x(w),
    chi=S/(R-S R')。

R' 表示物理 mu 导数。对固定试探，定义下列二变量函数（尚未代入r=R）：

    ell=I V, p=P V,
    Hdot=-beta v P3 dotu,
    a0=H ell+Hdot m,
    J0=p-m dotu/alpha,
    c0=g_r/d=H m_r/d,
    e0=g_mu/d=(H' m+H m_mu)/d。                              (2.1)

此处 g_mu、m_mu 是保持 r 固定的偏导；代入图后的全导数另有 g_r R'。
原完整外行正是

    G_R=a0-c0 J0-chi(e0+c0 R')J0。                           (2.2)

(2.2)来自 h_+=-J0/d、场输出变化以及 chi*g_R'*h_+，所以包括外根速度、原源投影变化、
Hdot 和非零残差的移动输出。没有任何零点前提被添加。

相位关系准确给

    dzeta/zeta=(1-S R'/R)dw/w。

于是有点态恒等式

    G_R(1-S R'/R)
        =a0-c0 J0-(S/R)(a0 R'+e0 J0)。                     (2.3)

关键是 chi 的分母与 Jacobian 相消，两个 c0 J0 R' 项也准确相消；并非因其很小而忽略。

对任意正相位次数 k>=1，连续系数可写

    C_k(R,V)=K^k/(2pi i) int w^(-k-1)
       { R^k(a0-c0 J0)-S R^(k-1)(a0 R'+e0 J0) }dw。       (2.4)

原完整负 Laurent 幂仍存在。(2.4)是连续积分，不是边界点求积或有限矩阵规则。

### 2.1 本次固定轮廓与整个比较路径的合法性

取第3轮已固定的准确有理比较半径 B0，|B0-Ab/a|<1e-23。所用固定圈为

    |w|=B0 rho,
    rho in {1/5,1/4,3/10,7/20,2/5,9/20,1/2,11/20,3/5,13/20,1}。

所有圈在1<|w|<9.92内。沿整个比较路径，|R_t-b|<=h0+2e-12<3e-10。
第6轮 Bg 的整个点态径向盘证据给

    |1-P Bg_r| < .000327606 < .00033

在 |r-b|<=3e-10、mu∈E_9.92 成立。因此 d在整个所需乘积域是单位，|d|>.99967。
它不是几个原节点上才成立的下界。

比较路径的原相位根使用同一K，在 w=(Ab/a)zeta(1+epsilon)、|epsilon|<=1e-10中收缩。
以原w-Cauchy半径.001和上述完整高度界验证全部自映、Lipschitz及正常输出分母。
这些检查控制整个环带与所有0<=t<=1，不是对11个圈采样后推断中间无零。

(2.4)的核在原相位圈与上述固定圈之间全纯；r=R(w)无零，d无零，背景、试探和h_t有已给解析域。
消项后的核无需另外假设 chi 分母在任意中间变形轮廓都无零。由Cauchy积分的轮廓变形可用固定圈。
当固定圈与原相位圈局部交错时，在同一无奇环域中使用同伦，仍是同一绕数一的系数积分。
本轮不给未知 h_* 扩到A_10.7，也不将较小圈改成物理目标空间。

## 3. 根变分核不含 R' 或 s'：完整证明

### 定理3.1

在第2节合法域内，保持背景、源基点、K和试探V不变，沿R_t=R_0+t s，有

    d_t C_k(R_t,V)
      =K^k/(2pi i) int w^(-k-1) R_t^k s E_k(R_t,x(w);V)dw, (3.1)

其中

    E_k = (a0)_r - partial_r(c0 J0) -(k/r)c0 J0
        +(S/r){(a0)_mu-partial_r(e0 J0)}
        -((k-1)S/r^2)e0 J0。                              (3.2)

(3.2)不含R'或s'，但包含全部背景偏导、投影分母及源乘积。

证明。对(2.4)逐项微分。只有含 a0 R' 的项产生s'。由于S=w x'(w)，该项为

    -int w^(-k) R_t^(k-1) a0 d_w s dw。

在闭轮廓上分部积分，将d_w转移到w^(-k)R_t^(k-1)a0。其径向链式项与原积分中所有R_t'项准确相消。
剩余的 w^(-k) 导数产生 -k a0/r；与第一项的 k(a0-c0J0)/r 合并，只留下 -k c0J0/r。
偏mu导数产生 S(a0)_mu/r，其余两项按普通乘积微分，得到(3.2)。
全纯性及紧的共同轮廓保证微分、积分与t积分可以交换。上述步骤没有假设s=0或背景投影为零。证毕。

因此完整有限根差为将(3.1)对t从0积到1；不止是忽略余项的一阶近似。
本定理仅用于已知解析根差和原有限试探的系数比较，不宣称临界L2整球上的同宽非线性形状定理。

### 3.1 驻定右端的相应身份

对背景相位g_R本身，同样的分部积分给

    d_t [J_{R_t}g(R_t,.)]_k
      =K^k/(2pi i) int w^(-k-1) R_t^k s
                              [g_r+(S/r)g_mu]dw。          (3.3)

移动输出仍在S g_mu/r中，不能只取g_r s。
(3.3)与(3.1)共同控制 -g-G(V_xf)，其中x_f的dotu为0。

## 4. 原 dotu 的准确秩一项：保留它，而不是把它加入小余项

写f3=phi3/beta，故 f3(b)=0、f3'(b)=1。对于固定源Bg，准确有

    m(r,mu)=beta f3(r)P3(mu)+m_rem(r,mu)。

纯dotu特解的p为phi3 P3/alpha，因而J0及其径向导数中的整个辅助项准确相消：

    J0_source=-m_rem dotu/alpha,
    (J0)_r,source=-(m_rem)_r dotu/alpha。                   (4.1)

试探中的高回代场仍照常保留；(4.1)只处理显式辅助源探针。

(3.2)中 (a0)_r=H I V_r+Hdot m_r。由Hdot=-beta vP3 dotu，准确抽出

    Hdot m_r = -beta^2 v P3^2 dotu
                -beta vP3 (m_r-beta P3)dotu。              (4.2)

后一项完整保留，f3'-1与所有有限出射/整平面剩余都进入其界。其他项也全部留在E_k的余项中。

令 t_k 为第一项对整个比较路径的准确贡献。因为

    int_0^1 R_t^k s dt=(R_g^(k+1)-R_*^(k+1))/(k+1)，

有

    t_k=-beta^2 v K^k/(k+1)
       [w^k]{ P3(x(w))^2 (R_g(x(w))^(k+1)-R_*(x(w))^(k+1)) }。 (4.3)

这里R_g指本稿的外比较根b+h_g，而非第5轮内比较壁的同名字母；本稿所有带*、g的R在§2--7均指外壁。
为避免混淆，程序只用明确的h_star/h_g与root_gap字段，不重新指派内壁。
[w^k]是完整Laurent系数，(4.3)不假设w=0全纯，也不除以s。

令p_i,k为原 Wfin^-1 Rhat[I,-Y] 的外测试系数，1<=k<=258，定义

    nu_i=10^6 sum_(k=1)^258 p_i,k t_k。                    (4.4)

10^6仅是原dotu低输入的权。因(4.2)只出现于这个原输入列，对原全部259行和259列准确有

    Delta A_root = nu e_256^T + E_root，                   (4.5)

其中 Delta A_root=Wfin^-1 Rhat[S_stat(M_g)-S_stat(M_src)]Wfin。
M_src为第7轮的固定真根、保存源中间算子；M_g将其外根改为h_g。内实性及物理幅度两段相同，故本次不重复变动。

nu不是新的自由参数，t_k不是可以任意选择的控制。它们由同一个h_*、h_g及原系数唯一决定。
未数值评价这些系数时，必须保持它们是完整线性系统中的一列，不能设为零。

## 5. 全部259行余项的可复算主控

以下给出接受程序实际计算的完整公式，所有上、下界使用512位向外有理运算。

### 5.1 固定圈上的有效根差，而非统一使用2e-12

记hbar=h0+2e-12、rlo=b_lo-hbar、d0=.99967、C_P=(1+max|u|/v)/|alpha|_lo。
第3轮的完整层势值界W0(rho)在所用w模区间有效。新程序逐圈检查固定B0 rho确在该区间中。
第4轮完整Delta=U512-U192的A_9.92值界也直接复用。

由P_*U(R_*)=0及共同辅助项的源相消，固定mu处

    |P_g Bg(R_*)| <= C_P(W0+Delta0)+E_source。

若H_A,H_B,P0为§1的源响应，则

    E_source <= |delta u|/(|alpha|v)
       (|Im_#H_A|+|u_*+u_g||Im_#H_B|+|z_*||P0|)
                           +C_P |delta z|_1 |P0|。         (5.1)

这同时包括投影与源本身的变化，不把phi3的大辅助项重复估计。
因为P_g Bg(R_g)=0且完整径向线段上|1-d|<.00033，得到

    |s(x(w))| <= min{2e-12, [C_P(W0+Delta0)+E_source]/d0}
                      =s_rho。                            (5.2)

这是同一个根差的圈上界，不重新求节点或接受新的物理根。

### 5.2 全n试探与背景偏导

使用已保存的0..255全部v_n(b)/v_n(a)实、虚区间，不重算这些已闭合商。
从球Hankel准确有限式和实a处|v_n(a)|>=1，[EXT1]给标准规范，可直接推出

    |v_n(b+h)/v_n(a)-v_n(b)/v_n(a)| <=2 exp(b_hi+2hbar)hbar，
    |v_n'(b+h)/v_n(a)-v_n'(b)/v_n(a)| <=4 exp(b_hi+2hbar)hbar。

n>=1采用v_n'=r v_(n-1)/(2n-1)，n=0单独处理。所有出射虚部保留正的向外界。
在固定|w|=s上，正的Legendre Laurent系数给|P_n|<=s^n、|P_n'|<=n(n+1)s^n/2。
径向与角增长在

    pref_n=sqrt(n+1/2)(a/rlo)[a s/(A rlo)]^n

中先配对。分别得到psi_R、psi_I及r、mu偏导。二阶径向界来自其完整径向ODE：

    |psi_(R/I),rr| <=2|psi_(R/I),r|/rlo
                       +[1+n(n+1)/rlo^2]|psi_(R/I)|。       (5.3)

包括所有低模式，不将仅适用于高尾的界用于低源。
完整平面指数使用exp[(b_hi+hbar)(s-s^-1)/2+hbar(s+s^-1)/2]及其完整导数；没有许可源截断。
全部192个背景系数在同一个准确u_g,z_g下先仿射组合，再取模。

记M、M_r、M_mu、M_rmu为m的相应界，R_I、R_Ir、R_Irr为未除v的剩余背景虚部界。
完整辅助ODE给Jaux=[1-2hbar/rlo-hbar^2(1+12/rlo^2)]^-1，以及

    |f3|<=hbar Jaux, |f3'|<=Jaux,
    |f3''|<=[2/rlo+hbar(1+12/rlo^2)]Jaux=:Jrr,
    |f3'-1|<=hbar Jrr。

投影导数d_r先消去共同辅助项，只用f0''及投影后的完整剩余背景。
另以w=f3-f0的完整ODE控制

    |w'| <=6 Jaux hbar^2/[rlo^2(1-2hbar/rlo-hbar^2)],
    |w''| <=(2/rlo+hbar)|w'|+12 hbar Jaux/rlo^2。

令q_b=m_r-beta P3 d，则q_b及其r偏导的辅助部分分别为beta P3 w'、beta P3 w''。
所以对c0的r导数使用

    c0=H beta P3+H q_b/d,
    |(c0)_r|<=|H|(|q_b,r|/d0+|q_b||d_r|/d0^2)。             (5.4)

这保留准确的径向辅助相消，但没有把q_b设为零。
e0及e0,r则按(H'm+Hm_mu)/d及完整商导数控制。

### 5.3 权试探和，完整余项核

原每列J的高项-X、全部低x/y项、三个原源都保留。定义对应的加权和L,L_r,L_mu、J,J_r。
对场部分准确使用

    I Vscr[x+c_g y] = psi_I x/v + (psi_R+u_g psi_I/v)y，
    P Vscr[x+c_g y] = [ (psi_R-u_g psi_I/v)x
                                  -(u_g^2+v^2)psi_I y/v]/alpha。

源dotu的J及J_r按照(4.1)加入剩余背景，两个平面方向按原10^-17缩放加入。

用C,C_r,E,E_r分别记c0、c0,r、e0、e0,r的模界，Smax=(s+s^-1)/2，w_u=10^6。
除去(4.2)首项后，可以取

    A_r,rem=|H| L_r+w_u beta v|P3|
                         [beta |P3| hbar Jrr+R_Ir/v],
    A_mu=|H'|L+|H|L_mu
                     +w_u beta v(|P3'|M+|P3|M_mu),
    K0=A_r,rem+C_r J+C J_r
                         +(Smax/rlo)(A_mu+E_r J+E J_r),
    K1=C J/rlo+Smax E J/rlo^2。                            (5.5)

由于k>=1，|k-1|<=k，完整(3.2)余项的加权试探和不超过K0+kK1。
固定圈上的第k个连续系数误差因此满足

    e_k(rho)=s_rho [K_hi(b_hi+hbar)/(B0 rho)]^k(K0+kK1)。   (5.6)

负频一直留在积分内。对每个1<=k<=258从分别有效的11个圈中取最小界；然后对原259条完整测试求和：

    eta_i=sum_(k=1)^258 |p_i,k| min_rho e_k(rho)。           (5.7)

所有模态、试探及源参数先进入(5.5)，不是只验前18行或把固定节点延伸到无限高输入。
本轮没有重新求逆；所有原Rhat/Y行通过父输入绑定后直接使用。

### 定理5.1（本次接受的实际余项）

在明确继承的作者PDE前件下，(4.5)中的整个259x259余项满足

    ||E_root||infinity
       <=.10839093694336197994003214508258722053...
       <.108391。

最大行163（0起算）。原dotu单列的准确项(4.4)不包含在这个小数里；它没有被删除。
因此在dotu=0的原258维输入子空间上，完整根转移本身由上述界控制。
在全空间上，必须使用含nu的准确(4.5)。这是一项对实际原试探/原行的接受，不是新任意高输入逆。

## 6. 接回当前中心链；哪里已经连通，哪里仍未验收

第7轮已知 E_old=A_phys-A_src 的逐行界。本轮 A_g-A_src=nu e_256^T+E_root。
第6轮另给 A_g-A_tab 的完整外评价界，其中A_tab仍使用准确试探/准确单位根，只替换旧表标量。
因此对这些**已连接的中心通道**有准确带符号关系

    A_phys-A_tab+nu e_256^T
       =E_old-E_root+(A_g-A_tab)。                         (6.1)

第5轮内行/幅度的保存中心定义保持，未在本轮再次变动。
按同一行合并、并支付第6轮全部外评价通道，实际得到

    ||(6.1)的右侧||infinity
       <=.35418389146917857697044050697978878007...
       <.354184。

不能据此说 ||A_phys-A_tab||<.36；左侧有未评价的明确秩一项。
A_tab也不是旧771维机器数组。剩余内连续评价、物理幅度积分、舍入常数/函数/FFT误差仍须付费。

### 6.1 实际反检验和不能越过的有限门

未抽取(4.2)时，相同合法数据给完整粗主控约8033.075026，未满足试设 .5 分配。
该数字只是一个大上界：它不证明真正矩阵差大，不排除换表示/预条件，更不证明物理不可能性。

(4.4)每条连续矩本轮有模上界，但没有有符号的数值评价。特别所得对称包围为

    nu_256 ∈[-1477.825662,1477.825662]

（这里是向外安全显示，准确分数见raw）。该区间不能认证1-nu_256无零。
在将其余误差暂忽略的有限参考因子I-nu e_256^T中，只有先证明1-nu_256!=0，才能使用

    (I-nu e_256^T)^-1=I+nu e_256^T/(1-nu_256)。

本轮没有使用这个未通过条件的逆，没有把该列升级为已完成的有限相容性。
即使以后该标量无零，仍须把其他中心误差及完整高反馈一起放入接受门，不能只做上述秩一计算。

### 6.2 驻定右端同步保留

x_f没有dotu，故(4.2)首项在其算子作用中准确为零。对

    q_g-q_src=E_out[-(g_g-g_src)-(G_g(V_xf)-G_src(V_xf))]

使用(3.3)和(3.1)的dotu=0版本，得到

    ||Wfin^-1 Rhat(q_g-q_src)||infinity
       <=1.1150531297592291314e-5 <1.116e-5。

这是保守但完整的新增根通道上界，不是Newton修正，也没有修复之前的1e-9右端试设分配。
其主要不确定性仍在真实根差的带符号连续矩，不能把这个上界视为实际误差下界。

原真实方程始终为

    r=C-DX, s_dual=B-YD,
    S_phys=S_stat(M_phys)-s_dual D^-1 r,
    r_f=f_H-Dx_f,
    f_eff=q_stat-s_dual D^-1 r_f。

本轮s为根差时，不与此s_dual混同。完整连续反馈、右端反馈、实际Schur和DF逆仍未验收。
线性门后还有合法移动域的非线性收敛、全部c_fin=0与辅助源消失的纯平面波终端。
V_M-Ee_M-(DE)[h]r_M、g'Dmu、(Dw)g及DB/DQ不因代数比较而消失。

## 7. 实际计算、作者检查、导出

主程序核对18个直接文件以及来源/试探/连续行绑定，只导入两个旧模块的标量或数组原语，不执行旧main。
接受运算为标准库整数、Fraction和512位向外初等界。它保存11个固定圈、各256个完整模式主控、
全部258个系数误差及圈选择、259条行的余项/秩一模界/未分解预算/右端，以及所有严格比较。
没有重新计算旧节点、辅助根、密度、场拟合、完整矩阵逆或任何RH。

verify_root_identities.py检查Jacobian的准确消项、完整Euler变分、源项抽取、负Laurent积分、
有限根差的准确原函数和望远镜符号。有限回归不能代替一般解析证明，作者复算也不是独立审查。
数值接受只对列明的余项门成立；未分解 .5 分配与秩一单位门的false状态独立保留。

原比较点没有新物理步。数据提交与回读未在本轮取得，状态继续PUBLISH_PENDING。
增量只含本轮真实文件、必要前件原字节和六个许可WEB入口，不嵌套旧ZIP、不创建发布器、不写GitHub。

```text
SAME_SOURCE_ROOT_TRANSFER=EXACT_RANK_ONE_PLUS_BOUNDED_REMAINDER
ROOT_TRANSFER_REMAINDER=LT_0_108391
RANK_ONE_ADJUSTED_CONNECTED_KNOWN_CENTER=LT_0_354184
ORIGINAL_DOTU_COLUMN_RETAINED=true
RANK_ONE_COLUMN_SIGNED_EVALUATION=NOT_PERFORMED
RANK_ONE_UNIT_DENOMINATOR=NOT_CERTIFIED
FULL_ROOT_SMALL_PERTURBATION_GATE=NOT_CERTIFIED
CONTINUOUS_MACHINE_ARRAY_TRANSFER=NOT_CERTIFIED
FULL_PHYSICAL_SCHUR_AND_DF_INVERSE=NOT_CERTIFIED
NONLINEAR_PHYSICAL_CLOSURE=NOT_CERTIFIED
NEW_F_ZERO_OR_ALL_c_fin_ZERO=NOT_CONSTRUCTED
ORIGINAL_TERMINAL=UNRESOLVED
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=8/20
WEB_SESSION_STATE=CONTINUE
```

[EXT1] NIST DLMF §10.49，球Hankel准确有限式及实分母正平方和。
[EXT2] NIST DLMF §14.7(iv)，Legendre生成式。
外部资料仅提供标准规范；新的根变分核、秩一结构和接受量由本文及原始程序给出。
