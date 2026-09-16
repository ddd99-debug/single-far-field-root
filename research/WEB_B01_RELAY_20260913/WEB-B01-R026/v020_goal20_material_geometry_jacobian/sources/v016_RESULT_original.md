# WEB-B01-R026 / v016_goal20_full_dirichlet_correction
# GOAL20 第3轮：保存的非零预测器之整壁出射校正、全角证书与真实外迹包围

日期：2026-09-15。CAMPAIGN_ID=WEB-B01-GOAL20-20260915。
CAMPAIGN_ROUND=3/20。MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT。
INDEPENDENT_AUDIT=NOT_RUN；LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED。
INPUT_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47。

## 0. 本轮确实增加了什么

不重新寻找相容根，不重新求解第2轮预测器，也不再次证明一般局部零图。
本轮固定 v015 的 candidate_M256.json 原字节，处理其此前尚未控制的整个内壁缺陷。

取得：

1. 在所有实角上，候选内迹满足 ||r_-||_infinity < 9.083e-29；不是单点或过采样上界。
2. 对这张实际非球内壁，显式层势边界算子 B=I/2+K 满足 ||2K||<0.822，
   从而以完整积分算子的收敛 Neumann 级数构造唯一出射校正 W。
3. U=Utilde-W 是原固定源的真实内 Dirichlet 总场：PDE、散射出射性及整个内迹零均严格成立。
   在共同外壁实管上 ||W||<1.503e-28，||grad W||<1.911e-28，包含所有遗漏的场模式。
4. 候选外壁的完整外迹也已全角包围，而非只看选定行：||Ftilde||<6.044e-39。
   对校正后的真实场重新定义一个合法的外壁实标量根，整个复外迹有上界 1.503e-28。

**第4项不等于外迹为零。** 本轮没有取得新的完整 F=0 点、全部 c_fin=0、经过认证的新源区间，
也没有证明这个指定非零幅度已经落在第1轮分支的定性半径内。构造性闭合的是实际内问题，
不是双零壁终端。实管 C0/C1 证书也没有被改名为匹配复域中的形状 Newton 证书。

相对于 v015 §6 中仅给出的物理恢复等式，本版对已保存对象实例化了整个逆、收敛率及完整误差。
相对于旧的“同一内壁正问题存在”，本版提供的是可执行原始证书和明确的全角常数。

## 1. 同一候选、真实源与解释边界

使用 y=kX、r=|y|、mu=d·y/|y|。a,b、alpha、beta 采用 inputs/ 中第1轮证书的严格区间，
对应原准确常数；b-a=2pi、alpha=-1/(ab)。不重求根。H_n=j_n+i y_n，v=1/10，c=u+i v。
原入射仍为

    q_(u,z)=-iH_0(a)j_0(r)+c[-iH_3(a)j_3(r)P3(mu)]+z exp(i r mu).       (1.1)

candidate_M256.json 给 N=64 个实内壁系数、M=256 个复出射修正系数；M_v=M+24=280。
其 unknowns 与 outgoing_corrections 使用同一个已保存状态，不混用 next_unknowns。
全部十进制字符串被解释为准确有理数。几何与候选场为

    kappa(mu)=sum_(n<N) kappa_n P_n(mu), R(mu)=a+kappa(mu),
    Gamma={R(d·omega)omega: omega in S²},
    Utilde=phi0(r)+c phi3(r)P3(mu)+z exp(i r mu)
       +sum_(n<M_v) w_n H_n(r)/H_n(a) P_n(mu),
    w_n=a_n 1_(n<M)-z(2n+1)i^n j_n(a),
    phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).                             (1.2)

平面项 exp(i r mu) 完整保留。w_n 是这一个有限候选场的系数，不声称真实非球内问题在 n>=M_v 的
出射系数为零。被遗漏的整个真实校正由第4节积分级数恢复。

(1.2) 精确满足 (Delta_y+1)Utilde=0 于 r>0，Utilde-q 散射出射，原点包含于内障碍物。
它在整个 Gamma 上的缺陷记为 r_-=Utilde|Gamma。v015 已严格证明其在 mu=1 不为零。
本版不撤销该结论；新全角多项式区间在 mu=1 还包含旧实、虚部点区间。

保存源参数约为 u=1.545395612540543634866959，
z=(3.0016113078168651+3.5484601989703430i)e-23。
这些数只标识本次固定输入；除以 z 不会删除原辅助入射，不能算纯平面波。

## 2. 当前真实非球几何的全角控制

令

    d0=sum_(n<N)|kappa_n|,
    d1=sum_(n<N)n|kappa_n|,
    d2=sum_(n<N)n²|kappa_n|,
    Rmin=a-d0, Rmax=a+d0,
    Dmax=sqrt(Rmax²+d1²), Astar=Rmax Dmax.                         (2.1)

它们是有限准确系数和的向外区间上界，不是离散取极值。
在每条单位速大圆上，P_n(d·omega) 的一、二阶导数分别不超过 n,n²。
一个直接证明：取 d 的垂直单位圆上的 e(phi)，

    P_n(d·omega)=(1/(2pi)) integral (d·omega+i e(phi)·omega)^n dphi。

线性复函数 L=d·omega+i e·omega 在单位速大圆上有 |L|,|L'|<=1、L''=-L，
故 |(L^n)'|<=n、|(L^n)''|<=n²。积分给结论。
因此 ||grad_S R||<=d1、||Hess_S R||<=d2，且 area(Gamma)<=4pi Astar。

实际区间证书给出以下为显示而放宽的界：

    d0<0.000014424, d1<0.000516864, d2<0.019012,
    Rmin>0.7047902, Rmax<0.7048192,
    Astar<0.496771。                                               (2.2)

Γ是原点星形的解析嵌入球面，内体非空有界，外域连通。所有外壁实管 r∈[b-1e-6,b+1e-6]
与Γ有严格正距离。后面产生的外壁仍在该管内，所以两壁严格嵌套；不要求凸性。

### 引理2.1：带真实法向的弦比误差

令 x=R_x omega、y=R_y eta，x,y∈Γ，omega!=eta，nu_y为内障碍物外单位法向。
置 h=|omega-eta|、l=|x-y|、D_y=sqrt(R_y²+|grad_S R(eta)|²)，并定义

    t(x,y)=((y-x)·nu_y)/l², lambda=1/(2a)。                      (2.3)

这里 t 是核中的弦比，不是研究路径参数。对所有 x!=y 有

    |t-lambda|<=estar,
    estar=[pi d1²/4+Rmax*pi²*(d2+d1)/8]/Rmin³
               +[d0+d1²/(2Rmin)]/(2a Rmin)。                    (2.4)

证明。令 V=grad_S R(eta)、Delta=R_x-R_y。
nu_y=(R_y eta-V)/D_y；准确代数给

    (y-x)·nu_y-l²/(2D_y)
      =[Delta(omega·V)-(R_x+R_y)(Delta-omega·V)]/(2D_y)。       (2.5)

且 l²=Delta²+R_x R_y h²>=Rmin² h²。
令theta∈[0,pi]为两角点的大圆距离，theta<=pi h/2。
沿一条连接它们的大圆展开R，使用theta-sin(theta)<=theta²/2，得到

    |Delta|<=d1 theta, |omega·V|<=d1 h,
    |Delta-omega·V|<= (d2+d1)theta²/2
                         <=pi²(d2+d1)h²/8。

代入(2.5)，除以l²，并用D_y>=Rmin，给(2.4)的第一项。
另一方面，|D_y-a|<=d0+d1²/(2Rmin)，给第二项。
反对跖点处任取一条连接大圆；以上上界与选择无关。近对角时 h² 精确抵消，没有丢掉弱奇项。
证毕。

另有完整面积积分界

    sup_x integral_Gamma [1/(4pi|x-y|)] dS_y <= Astar/Rmin。        (2.6)

因为面积因子 R_y D_y<=Astar、|x-y|>=Rmin|omega-eta|，而
integral_(S²)|omega-eta|^-1 deta=4pi。
程序用355/113作为pi的严格上界，仅使(2.4)更保守。

## 3. 针对实际Γ的平衡层势：保留奇核而获得压缩

使用正号出射核

    G(x,y)=exp(i|x-y|)/(4pi|x-y|),
    V_Gamma varphi(x)=integral_Gamma
            [partial_(nu_y)G(x,y)+lambda G(x,y)]varphi(y)dS_y。  (3.1)

lambda实且正。它不是原入射的新自由系数，只是用于表示校正场的固定积分核权。
[EXT1] §2 的核S等于-G；其外侧双层跃迁为 -I/2+W_S，因而本稿的外侧迹是

    B_Gamma=I/2+K_Gamma。

单双层的标准外域PDE和出射性亦按这个符号换算使用。本稿不引用[EXT1]的另一组合势逆界；
以下直接证明(3.1)在本次Γ可逆，不以一般实Robin系数总可逆为假设。

对x,y∈Γ，l=|x-y|，完整边界核准确为

    partial_(nu_y)G+lambda G
         =exp(i l)/(4pi) [ i t(x,y)+(lambda-t(x,y))/l ]。        (3.2)

在参考球 t=lambda，所以1/l项恰消失；在当前非球上它没有被删去。
由(2.4)--(2.6)对全部复密度的sup范数得到

    ||K_Gamma|| <= Astar(lambda+estar)+(Astar/Rmin)estar,
    eta := 2[Astar(lambda+estar)+(Astar/Rmin)estar]。              (3.3)

本轮向外区间实际通过

    estar<0.048518,
    ||K_Gamma||<0.410717,
    eta<0.821434<1,
    ||B_Gamma^-1||_(C0->C0)<=2/(1-eta)<11.201。                  (3.4)

这是当前64系数非球内壁上的完整积分算子估计，没有有限角矩阵、场模式截点或待验余核。
它作用于整个C0(Γ;C)，不只是三个特定场。没有借此声称两墙形状导数可逆。

关于正则性：Γ解析。其双层边界核因法向二阶抵消为弱奇1/l型，远离对角的一阶导数为O(l^-2)。
用近区/远区分割积分，K把C0送入C^(0,alpha)，每个alpha<1均可用；模量为O(h log(1/h))。
对Hölder密度，局部角图中对密度减去其中心值再微分，余项为O(l^(alpha-2))，可积；
继续减去Taylor多项式得到通常的逐阶正则提升。核对常数密度的局部积分项由光滑曲面图给出光滑函数。
故方程varphi=2r_- -2K varphi在光滑r_-下给光滑密度。
也可以先在Hölder类使用标准层势跃迁，然后由相同C0收缩唯一性识别所得密度。
这些正则性事实只用于边界/PDE识别，数值常数(3.4)仅使用已展开的全角积分界。

## 4. 整个内迹缺陷的可复算包围

### 4.1 Chebyshev全系数球，而不是角点网格

令T_j为Chebyshev多项式。程序保存实函数的球

    f=sum_j (m_j/2^512)T_j + e_f,
    ||e_f||_(Cheb l1)<=E/2^512，                           (4.1)

m_j和E为整数。对复杂函数分别保存实、虚部；两项l1上界之和控制整个实段的复模。
使用准确乘法

    T_j T_l=(T_(j+l)+T_|j-l|)/2                           (4.2)

以及l1代数范数。所有系数乘积先作整数和再向外舍入，截去的系数绝对值全加进E。
Legendre到Chebyshev的系数来自

    (1-2mu t+t²)^(-1/2)
       =(1-t exp(i theta))^(-1/2)(1-t exp(-i theta))^(-1/2)
       at mu=cos(theta),

因此均为准确非负二进制有理数、每列和为1。全过程不数值积分。

### 4.2 完整径向Taylor与尾

每个球波u(r)满足 r²u''+2ru'+(r²-n(n+1))u=0。
若u(a+s)=sum y_j s^j，则准确递推为

    a²(j+2)(j+1)y_(j+2)
     =-2a(j+1)²y_(j+1)
      -[j(j+1)+a²-n(n+1)]y_j-2a y_(j-1)-y_(j-2)，          (4.3)

负下标为0。起始值采用完整Hankel有限式及其导数递推；辅助y0=0、y1=s0；外中心b处使用
相应alpha、beta。平面项仍为完整指数，有限Taylor评价附带完整余项，不把平面波截断成模态源。

在复径向圆 |r-a|=rho_c=0.01 上，程序对整个固定候选得到全实角上界M_c，
代入完整kappa以后，n=14阶的未展开部分由

    M_c (||kappa||/rho_c)^15/(1-||kappa||/rho_c)            (4.4)

控制。具体M_c由(1.2)逐项估计：
|H_n(r)/H_n(a)|<=exp(rmax+rho_c)(a/rmin)^(n+1)，
|phi0|<=rho_c exp(rho_c)/(a rmin)，
phi3使用准确y3的sin/cos有理式与j3全幂级数。
这些全部有限候选项加上完整平面项就是(1.2)，不存在遗漏的候选模态。
真正非球内问题的无穷模态另由第5节恢复。

实际证书给

    M_c<1.071514,
    径向完整余项<2.030e-56,
    ||r_-||_C0(Γ)<9.083e-29。                              (4.5)

附带的Chebyshev球保存整个多项式的所有整数中点与全局误差，足以重放和再评价。
在mu=1，(4.1)加(4.4)包含v015旧证书的两个真实分量区间；旧点验算器未重跑。
本版证明的是全角**上界**，旧正实值见证点仍说明未经校正的候选场不是零内迹。

## 5. 精确恢复当前非球内Dirichlet场：实际构造与无穷尾

令

    varphi=2 sum_(j=0)^infinity (-2K_Gamma)^j r_-,
    W=V_Gamma varphi,
    U_actual=Utilde-W。                                     (5.1)

由(3.4)该级数在C0(Γ)绝对收敛，并解B_Gamma varphi=r_-。
截取前J项（j=0,...,J-1）后的密度误差满足

    ||varphi-varphi^[J]|| <= 2 eta^J ||r_-||/(1-eta)。       (5.2)

因此整个外侧迹W|Γ=r_-，整个U_actual|Γ=0。
W由紧支撑层势给出，在整个真实内障碍物外解Helmholtz并满足Sommerfeld。
Utilde-q本来出射，所以U_actual-q仍为原源的出射散射场；真实外Dirichlet唯一性确定其身份。
还原到X变量使用U_actual(kX)；没有改变k、d、源中心或任何许可系数。

**本次没有数值求出密度的有限傅里叶系数。** (5.1)是已经证明收敛、具有明确尾误差的
完整构造定义。程序计算了其收敛因子和(5.2)界，不虚报J次积分迭代已实际运行。
例如J=256、512对应密度尾上界分别小于1.375e-49、1.857e-71。

### 5.1 外实管和远场的整个校正量

在r∈[b-delta_b,b+delta_b]，delta_b=1e-6，置d=b-delta_b-Rmax>0。
按(3.1)的全部核及其空间导数有

    E0=Astar[(1+lambda)/d+1/d²],
    E1=Astar[(1+lambda)/d+(3+lambda)/d²+3/d³],
    ||W||_tube<=E0 ||varphi||,
    ||grad_y W||_tube<=E1 ||varphi||。                       (5.3)

梯度式来自完整径向Hessian和单层导数，未删法向的一阶代价。
W的无量纲远场为

    W_infty(theta)=(1/(4pi)) integral_Gamma
             [lambda-i theta·nu_y] exp(-i theta·y)varphi(y)dS_y,
    ||W_infty||<=Astar(1+lambda)||varphi||。                 (5.4)

所有方向上一致。物理X坐标的远场修正为W_infty/k。
实际向外包围给

    ||varphi||<1.018e-27,
    ||W||_tube<1.503e-28,
    ||grad_y W||_tube<1.911e-28,
    ||W_infty||<8.639e-28。                                  (5.5)

这关闭了v015式(13)中 E_current r_- 的一个完整实管范数义务。
这里E_current确实来自当前Γ，不是冻结球面响应；(5.1)也包含全部出射无穷尾。

## 6. 完整候选外迹与校正后真实外壁

### 6.1 对原保存外根的全函数验算

沿用v015定义 P_u U=(Re U-(u/v)Im U)/alpha。
记h0为P_u Utilde(b+h0,mu)=0的唯一近根。
本次不只在角点解此式：在Chebyshev-l1实球 ||h||<=1e-11 中，
映射 h -> h-P_u Utilde(b+h,mu) 具有完整Lipschitz上界3.060e-12，且把该球映入自身。

实现采用b处完整径向Taylor到4阶；复径向圆半径仍0.01。
此处需要**Banach代数**值的Cauchy上界，不能沿用仅全实角的上界：
平面项的Chebyshev-l1范数用exp(b+0.01)控制，其他候选项的Legendre范数为1。
完整Cauchy余项及其一、二阶径向导数尾均包含在验算中。
五次多项式迭代后截到900个Chebyshev系数；被截掉部分的绝对和完整加入误差。
它不是对PDE重新配点或增加候选出射分辨率。

得到一个显式多项式近似hhat和整个误差

    ||h0-hhat||_(Cheb l1)<4.228e-40,
    ||Utilde(b+h0(mu),mu)||_C0<6.044e-39。                    (6.1)

第2个界评价了原保存候选的整个复外迹，包括此前未解/未采样的全部低高角行。
因此有限行的小数并没有被直接当作它的来源。

### 6.2 重新取校正后的真实外壁，而非沿用候选实根

设r0=b+h0，gammatilde(mu)=partial_r Utilde(r0,mu)。其完整下界由

    |gamma_u| >= |alpha|v/sqrt(u²+v²),
    |gammatilde-gamma_u|
      <= ||partial_r Utilde(b)-gamma_u||+T2||h0||             (6.2)

取得，T2控制整个外实管中|partial_r²Utilde|。
程序给m_gamma>0.0131108、T2<4.089。没有在角点检查后假定其他角也不退化。

记e0为(6.1)与||W||上界之和，e1为||grad W||上界，取

    delta=2e0/m_gamma,
    eps_der=(e1+T2 delta)/m_gamma。

对于每个mu，定义实际相位对齐的标量函数

    p(s,mu)=Re[ U_actual(r0+s,mu) conjugate(gammatilde(mu)) ]
                                                  /|gammatilde(mu)|²。 (6.3)

|p(0,mu)|<=e0/m_gamma，且在|s|<=delta中

    |partial_s p-1|<=eps_der<0.01。

两端严格异号，故存在唯一s(mu)∈[-delta,delta]使(6.3)为零。
完整角连续/解析依赖和唯一性使这些根组成合法全外壁，不是互不相接的局部零帽。
全部|h0|+delta仍远小于1e-6，所以几何条件由第2节保持。

在此根，令f0(mu)=U_actual(r0,mu)。准确展开

    U_actual(r0+s)=f0+gammatilde s+r,
    |r|<=e1|s|+T2 s²/2。

由于gammatilde s/gammatilde为实，且(6.3)精确消掉实部，剩余复模被|f0|+|r|控制。
于是这张真实外壁Gamma_+^new满足

    ||U_actual|Gamma_+^new||_C0
        <= e0+e1 delta+T2 delta²/2 <1.503e-28,
    ||s||_C0<2.293e-26。                                    (6.4)

这里的相位只用于选取实壁，没有旋转/更改入射或总场。
本次代码也保存了沿旧常数P_u选择真实外根的较粗界；正式结论使用(6.3)--(6.4)。

**(6.4)是上界，不是非零下界，也不是零证书。** 没有证明这张新外壁的整个虚部为零。
它是一对合法壁和一个原源真实内Dirichlet场，外迹仍是明确待解的完整函数。

## 7. 重新接入全部失配：目前可用与仍不能使用的箭头

固定材质拉回后，现在确实有

    F_actual=Ftilde-V_Gamma^outer B_Gamma^-1 r_-。            (7.1)

前稿的恢复式在这里不只形式存在；B的实际全函数逆、场校正和全实管误差均已认证。
但(7.1)尚未在匹配复杂角范数中取得足够小的界，也未求解它的所有高行、低行和幅度条件。
不能因C0误差小而把具有q^-n放大的匹配归一残差也宣称小。

若随后改变几何，准确微分须为

    Dvarphi=B^-1[Dr_- -(DB)varphi],
    DW=(D V_Gamma)varphi+V_Gamma Dvarphi,
    DF_actual=D Ftilde-D(W|Gamma_+)。                        (7.2)

最后一项含外点评价移动。换输出标签仍保留(DC)F；在已有谱表示中仍保留(DB_R)F、(DQ_R)F。
这里的层势B与谱通量B_R不是同一个算子，不能混用。

由于现在整个内迹恰为零，对U_actual的壳层Green恒等式才准确化为

    Im integral_Gamma+^new F_actual conjugate(partial_nu U_actual)dS=0。 (7.3)

这只是一项完整约束，不能把其余整个外迹或c_fin任意删除。
第1轮完整图中的有限通量消元仍按原前件有效；本版没有重证或修改它。
当前尚未认证一个新的完整F=0点或与v014真实分支的指定幅度连接。

下一直接义务是用(5.1)定义的当前真实场构建整个形状导数和匹配复域包围，
再联合验证无限形状尾与所有低行。不得只继续减少有限配点残差，
也不能以本次内问题收敛替代两个实几何方程的收敛。
原平面波端点仍需保持合法不同几何且辅助源相对消失；本次固定源远未满足该条件。

## 8. 验算、反检查与交付范围

certify_full_trace.py只依赖Python标准库。inputs/v014_interval_helpers_original.py的整数区间、
Hankel多项式和j_n幂级数辅助函数被导入；旧run/main、根求解、相容矩阵和旧预测器均未执行。
全部冻结输入先核验bytes与SHA256，候选路径被锁定到M256文件；更换候选必须另建版本。

本次标准接受门包括：完整Chebyshev代数误差、径向Cauchy全尾、Gamma全角导数与面积界、
Neumann严格小于1、全角外根收缩、真实相位根单调性，以及旧mu=1两分量区间的包含反检查。
所有报告的安全十进制界均由整数端点严格比较后才输出。

以下不能混淆：
- (1.2)的有限候选场已被完整计算；它不是非球内问题的真场。
- (5.1)的无限积分级数已经证明收敛并定义真场；未声称逐项积分数值已运行。
- (6.4)完整真外迹有界；仍没有F=0证书或独立审查。
- 候选几何固定；本轮没有重新拟合M、N、u、z或提高旧根位数。
- 第1轮定性混合源存在性保留，未被本轮有限候选缺陷推翻。

数学发布和计算重放分开记录。没有暴露合法写入接口时保存完整增量，
不提取凭据、不安装CLI、不换接口规避、不声称远端已更新。

    WHOLE_SAVED_INNER_DEFECT_CERTIFIED = true
    CURRENT_NONSPHERICAL_FULL_DIRICHLET_INVERSE_CERTIFIED = true
    CORRECTED_ORIGINAL_SOURCE_INNER_TRACE = EXACT_ZERO
    OUTGOING_CORRECTION = CONVERGENT_FULL_LAYER_SERIES
    INTEGRAL_SERIES_TERMS_NUMERICALLY_EVALUATED = false
    COMPLETE_TRUE_OUTER_TRACE = ENCLOSED_NOT_CERTIFIED_ZERO
    ALL_c_fin_ZERO = NOT_CERTIFIED
    NEW_DOUBLE_ZERO_RECORD = NOT_CONSTRUCTED
    PURE_PLANE_WAVE_TERMINAL = UNRESOLVED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE

CAMPAIGN_ROUND = 3/20
WEB_SESSION_STATE=CONTINUE
