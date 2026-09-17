# WEB-B01-R026 / v010_entire_type_radiation
# 原源非线性相容性的无限角尾预算：整函数指数型的精确传播与零型喷射排除

日期：2026-09-15。WEB_CHAT_RESEARCH。
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE；INDEPENDENT_AUDIT=NOT_RUN。
LOCAL_RH_ACTION=NONE；CANONICAL_PROMOTION=NOT_PERFORMED。
原固定 k>0、d、系数一平面波终端：UNRESOLVED。
BATCH_INPUT_HEAD=fb2e92b5d35c77073ee0206e4d95d503d78a8562。

## 0. 接续、来源与准确增量

当前远端已指向 v009_polynomial_jet_radiation。远端正文 blob c842b5ac9e7efc980d411a7b526bd66d96647b2a 与附件正文 blob dddd208c0e9d7fba547d60bef29b53078162321d 不同；二者分别读取、保留，不覆盖同名历史文件。它们共有的辅助 v008 原文 blob 6967d39f7f2bbf62a401e497d3e46086bbfd2df7 是本稿实际承重来源。两份 v009 不交叉重放；附件完整 ZIP 原字节随增量保全。

v009 排除了有限球谐喷射内壁族；它没有控制真正无限角尾的大小。本稿新增：

(A) 对原球的全部整角载荷，精确证明出射传播把角指数型乘以 a/r，内缩和外传的类型预算严格相消。
(B) 对实际全零路径的首次非零平面源阶 M，完整内/外边界链式方程强制一个可计算的喷射类型预算至少为 b²/a。M=1 时，不论实际扰动是否轴对称，内壁首阶的轴对称平均必须满足明确的全 Legendre 尾下界。
(C) 有真正无限球谐的零指数型喷射族仍不能承载辅助点附近的 z!=0 完整零记录。通过实际有限参数全零集，把全阶障碍落实为任意邻近记录的非线性排除，不预设用户的路径解析。

(A) 是场传播，不冒充形状逆；(B) 是整个 F 的必要条件，不以一阶可解宣布路径；(C) 是新增的真实无限角谱内壁范围，但仍以原辅助双球为中心。没有取得新零点、源区间或远处非近球物理记录，不替代原题终端。

## 1. 实际源、归一化和类型

使用 y=kX、r=|y|、mu=d·y/|y|。冻结原 0<a<b 和非零 A0,A3，不重算根：

    q_(u,z)=A0 j0(r)+(u+i/10)A3 j3(r)P3(mu)+z exp(i r mu).

[S1,S2] 给出原内球的精确辅助总场

    U_(0,u,0)=phi0(r)+(u+i/10)phi3(r)P3(mu),
    phi0(a)=phi3(a)=phi0(b)=phi3(b)=0,
    gamma_u(mu)=alpha+(u+i/10)beta P3(mu), alpha*beta!=0.

alpha,beta 为实数；在任意固定紧 u 区间 I 上，gamma_u 在整个实球面统一无零。记原内球对系数一平面波的完整响应 V_a，V(mu)=V_a(b,mu)。准确复用 [S1] 的全模式结论：

    V=exp(i b mu)+s(mu),
    |s(mu)|+|s#(mu)| <= C(1+|mu|) exp(rho |mu|),
    rho=a²/b<b.                                                    (1)

这里 # 是系数反射。只有散射部分出射，平面波从未被截断。

对整函数 f 定义非负指数型

    t(f)=limsup_(R->infinity) log^+ max_(|mu|<=R)|f(mu)| / R,
    t(0)=0.                                                        (2)

允许 +infinity。零型类 E0={f entire:t(f)=0}：对每个 eps>0 存在 C_eps，使 |f(mu)|<=C_eps exp(eps|mu|)。多项式只是其中很小的一部分。有限和、乘积及 # 保持 E0；一般有 t(fg)<=t(f)+t(g)。非零多项式乘法不改变指数型。

对实段上的平滑轴对称函数，使用完整 Legendre 系数

    f_l=(2l+1)/2 * integral_-1^1 f(mu)P_l(mu)dmu,
    T(f)=(2/e) limsup_(l->infinity) l |f_l|^(1/l).                   (3)

T 可为无穷；它不需要预先假设 f 有整个复角延拓。

## 2. 全角系数与整函数指数型的准确对应

### 引理2.1

若 f entire，则 T(f)=t(f)。反过来，若实段平滑 f 的 T(f)<infinity，则其完整 Legendre 级数给出唯一的 entire 延拓，指数型恰为 T(f)。

证明。先设 t(f)<infinity，任取 s>t(f)，有 |f(mu)|<=C_s exp(s|mu|)。在参数 R>=2 的 Bernstein 椭圆上，最大模不超过 C_s exp(s(R+R^-1)/2)。Chebyshev 系数的 Laurent-Cauchy 公式给 n 阶系数绝对值不超过 2 M_R R^-n。因此以 n<l 的部分和作多项式逼近，误差不超过 2 M_R R^-l/(1-R^-1)。Legendre 正交性及 |P_l|<=1 给

    |f_l| <= 2(2l+1) C_s exp(s(R+R^-1)/2) R^-l/(1-R^-1).

取 R=2l/s（充分大 l），取 l 次方根得 limsup l|f_l|^(1/l)<=e s/2；再令 s 下降到 t(f)。此处常数不随所选大 R 爆炸。

反之，若 L=limsup l|f_l|^(1/l)<infinity，Stirling 的 (l!)^(1/l)/l->1/e 给：对任意 s>2L/e，存在 C_s，使 |f_l|<=C_s (s/2)^l/l! 对所有 l 成立。Laplace 的整数 Legendre 积分给

    |P_l(mu)| <= (r+sqrt(r²+1))^l, r=|mu|.

故完整级数局部正规收敛，且其和的模不超过 C_s exp(s(r+sqrt(r²+1))/2)<=C_s exp(s/2)exp(sr)。在实段上，它与原 f 的全部 Legendre 系数相同，L² 完备性和连续性使二者相等。因此 t(f)<=2L/e。两方向合并给等式。若 t(f)=infinity 而 L 有限，反向构造会矛盾，故无穷情形也成立。证毕。

这里只为整数 Legendre 积分、Stirling 使用 [E1,E2]；上述系数—类型对应在本稿完整证明，不把有限数值阶当作 limsup 的认证。

## 3. 同一真实出射问题的精确类型传播

H_l=j_l+i y_l。由 [S1] 已证明的完整正项模平方与有限 Hankel 式，对所有 l>=0、实 x>0，

    (2l-1)!! x^(-l-1) <= |H_l(x)|
                        <= exp(x)(2l-1)!! x^(-l-1).

于是对任意实 r>0，

    exp(-a)(a/r)^(l+1) <= |H_l(r)/H_l(a)|
                         <= exp(r)(a/r)^(l+1).                 (4)

### 定理3.1：全载荷类型同构

令 f 是有限指数型的 entire 角函数，E_(a,r)f 是原 a 球出射解的 r 球迹。则

    E_(a,r)f=sum_(l>=0) f_l H_l(r)/H_l(a) P_l(mu),
    t(E_(a,r)f)=(a/r)t(f).                                  (5)

对任意固定 j>=0 和正径向紧区间 J，

    |partial_r^j(H_l(r)/H_l(a))|
        <= C_(J,j)(l+1)^j(a/r)^(l+1), r in J,                (6)

故 t(partial_r^j E_(a,r)f)<=(a/r)t(f)。

证明。(4) 与引理2.1直接给 (5)，上下界均保留，不能只由一个粗上界声称等式。(6) 可在完整有限 Hankel 式中逐项微分：对 exp(ir)r^(-m-1) 的 j 次导数，是 v=0,...,j 的和，系数含 binom(j,v)i^(j-v)(-1)^v(m+1)_v r^(-v)。m<=l，有限 j 时该附加因子由 C_(J,j)(l+1)^j 控制。原最高倒幂归一系数的全和仍由 exp(r) 控制，得到 (6)。多项式 l 因子不改变 (3) 的 limsup。

entire 有限类型使 f_l 至少具有阶乘衰减，所以 (5)及所有固定阶导数在每个 r>0 的实径向紧管、每个复角紧集上正规收敛。对于 r>a，它等于真实出射 Dirichlet 解的全分离级数；实际解唯一性确定这个识别。r<a 时仅称为该特定解的解析延拓，不将未知变形域的总场无证向内延拓。证毕。

若选 0<c<a，先内缩再外传，则

    H_l(c)/H_l(a) * H_l(b)/H_l(c)=H_l(b)/H_l(a),
    (c/b)*[(a/c)t(f)]=(a/b)t(f).                            (7)

这是完整高频预算，DtN 仍有 (l+1) 的一阶阶数；它不因类型不变而被删除。此类型是整个复角函数的增长量，不是 R025/C038 的固定椭圆宽度；本稿未取消那些空间的正宽度要求。

## 4. 首次非零平面阶的全非线性类型预算

考虑从原辅助双球出发的真实轴对称径向参数族：

    r_-(t,mu)=a+sum_(j=1)^M kappa_j(mu)t^j+o(t^M),
    r_+(t,mu)=b+sum_(j=1)^M h_j(mu)t^j+o(t^M),
    u(t)=u_*+sum u_j t^j+o(t^M),
    z(t)=z_M t^M+o(t^M), z_M!=0.                           (8)

所用路径在充分强空间中 C^M，足以对实际边界方程取这些阶的材料导数；例如在全部固定光滑半范数中 C^M 即可。系数已含阶乘。外壁 h_j 不预先假定 entire，也不限制角带宽。

设 sigma_j=T(kappa_j) 并定义有限阶最大分拆预算

    B_0=0,
    B_n=max_(1<=j<=n){sigma_j+B_(n-j)}.                    (9)

等价于对 n 的全部有序整数分拆取 sigma 之和的最大值。B_(i+j)>=B_i+B_j，且 B_n>=sigma_n。

### 定理4.1

若完整原源外迹 F 的 0 至 M 阶系数全部为零，则

    B_M >= b²/a.                                          (10)

若任一 sigma_j=infinity，此式自动成立。否则全部 kappa_j 的 entire 延拓由引理2.1自动得到，不另加复域假设。

证明。令 Q=a/b。先假设全部 sigma_j 有限。复用完整移动内边界链式法则，Euler 系数的真实球面载荷为

    U_n(a)=-sum_(m<n) sum_(j=1)^(n-m)
       [t^(n-m)]kappa(t)^j/j! * partial_r^j U_m(a).        (11)

这里尚未出现未知 U_n 的径向导数。U0 是原有限辅助场。由类型加法、(9)和定理3.1归纳，在 n<M 时 U_n(r)及固定阶径向导数为 entire 角函数，类型不超过 (a/r)B_n。n=M 时

    U_M(r)=z_M V_a(r)+W_M(r),
    t(W_M(r)), t(partial_r^j W_M(r)) <= (a/r)B_M.          (12)

详细地，(11)每一项的总参数阶为 n。以前 U_m(a)的类型由 m 的某个分拆控制；再加 j 个内壁喷射的阶和 n-m，得到 n 的一个分拆，故类型至多 B_n。该数据通过真实球响应的类型乘子 a/r；u_n 辅助响应为多项式角函数，类型为0。z_M V_a 在内球整迹为零，必须完整留下。

这些 Euler 系数的识别不采用 Rayleigh 外推。有限 n 时，已由 (5) 构造的每个系数在 r>=a/2 的固定实带上光滑。把有限部分和放到实际 r=a+kappa(t) 评价，(11)使其内迹余项为 o(t^n)；真实组合层逆在小 C² 几何邻域的统一界，将此小数据余项传到外观察管。因此部分和与真实总场有相同的有限阶系数。若路径解析可改写为 O(t^(n+1))；不需要也不声称 n 无关的无穷阶估计。

现在令 gamma=gamma_(u_*)。在 n<M 的完整外迹方程中，

    gamma h_n+U_n(b)+全部较低阶径向评价项=0.               (13)

归纳可知 h_n=N_n/gamma^(q_n)，其中 N_n entire，t(N_n)<=Q B_n。因为加乘这些商只增加有限个 gamma 分母，所有乘积的参数阶预算由 B 的超可加性控制。gamma 的多项式乘法不改变类型。

M 阶仍准确为

    gamma h_M+z_M V+R_M=0,
    R_M=N/gamma^q, N entire, t(N)<=Q B_M.                 (14)

h_M 为实，故乘 gamma#、减共轭对应式，再乘 (gamma gamma#)^q，得到整个函数恒等式

    P V+Qpol V#+T=0,
    P=z_M gamma#(gamma gamma#)^q,
    Qpol=-conj(z_M)gamma(gamma gamma#)^q,
    T=gamma#^(q+1)N-gamma^(q+1)N#,
    t(T)<=Q B_M.                                         (15)

P,Qpol 是非零多项式。若 Q B_M<b，则沿 mu=i y，Qpol V# 的 exp(b y) 主项严格快于 PV 的散射项 exp(rho y)、其衰减平面项以及 T；用 t(T)<b 取严格中间指数即可，矛盾。全过程只在实壁除以已无零的 gamma，随后乘法清除全部复零因子。(10)得证。

### 推论4.2：实际首阶角尾下界，不要求内壁预先 entire

若 z'(0)!=0，则

    limsup_(l->infinity) l |kappa_(1,l)|^(1/l)
                           >= e b²/(2a).                 (16)

因此对任意 0<C<e b²/(2a)，有无限多个 l 满足 |kappa_(1,l)|>(C/l)^l。不是每一个模式都必须非零，也不是有限截断可认证的数值下界。

这项首阶结论也适用于非轴对称的真实两壁变化：将完整线性外迹方程绕固定 d 轴平均。球面传播、原 gamma_± 与平均交换，原平面项不变，故 (16)作用于内壁首阶的轴对称平均的 Legendre 系数。非轴对称分量不能替代这个必需的平均尾。高于一阶时不同方位模式可相乘，本文的 (9)--(10)仍只在明确轴对称范围使用。

若 sigma_j<=j A 对 j<=M 成立，则 B_M<=M A，因而 MA>=b²/a。这是源首次非零阶与角增长的共同约束，不强制参数单调。达到门槛仅消除本项矛盾，不证明完整线性方程可解，更不证明非线性路径存在。

## 5. 真正无限角谱的有限参数族：完整非线性排除

设内壁由有限参数 p∈R^d 给出 r_-(p,mu)=a+kappa(p,mu)，在 (0,[-1,1]) 附近联合实解析、kappa(0,mu)=0、实切片为实值。假设每个参数 Taylor 系数的 entire 延拓都属于 E0。小 p 保持正径向、合法且 C² 近原球。不要求 kappa(p,·)本身的整个复域统一，也不要求各阶共享一个 C_eps。

### 定理5.1

对任意固定紧 I，存在 epsilon>0，使对于全部小 p、u∈I、小 z 和任意近的光滑外径向图 h，

    F(p,h,u,z)=0  ==>  z=0.                              (17)

h 不必轴对称，不必解析，不受有限模限制；没有预设谱保持或好圈。

证明。准确复用 [S3] 已展开的有限参数实际场与外壁消元步骤，其分析仅需要联合实解析几何，不用有限角喷射：归一化实部 Re(U/gamma_(u_*))的径向导数在参考等于1，在全实球面小邻域保持>=1/2，故所有近参数都有唯一实标量外壁 h=H(p,u,z)。整个虚部 m(p,u,z,omega)必须另外为零。

    J(p,u,x,y)=integral_S² m(p,u,x+i y,omega)^2 domega

是有限参数实解析函数，J=0当且仅当整个实际外迹为零。轴对称内壁和源使 U、H 都轴对称；任意近外零图也因实标量根唯一而等于 H。没有把外壁的所有自由度先验截断。

若存在 z!=0 的全零记录趋于辅助点，紧 I 取子列后，实际半解析集合 {J=0,x²+y²>0}在该点积聚。[S3] §5已核对的有限维解析弧选择（[E3] Theorem 0.2）给在端点也解析的参数弧，沿其 z不恒零；h=H沿弧解析。每个内壁 t 喷射是有限个 p 喷射的有限线性组合，所以属于 E0。若 M为 z 首个非零阶，全部 sigma_j=0，B_M=0，与 (10)矛盾。因此每个 u_*有排除邻域，有限覆盖 I 得 (17)。

该论证针对全部邻近记录，而非只给定解析曲线。反证弧由实际有限参数零集取得，没有把一般无限维形状序列装入一个解析弧。没有把三项测试、谱 Gram 或 J 的小值当成整个 F=0。证毕。

### 实际超出多项式喷射的例子

令

    f(mu)=sum_(n>=0) mu^n/(n!)²,
    r_-(p,mu)=a+p f(mu).                                 (18)

f entire、非多项式，有真正无限 Legendre 角尾，且

    |f(mu)|<=exp(2 sqrt(|mu|))
             <=exp(1/eps)exp(eps|mu|), eps>0.

第一式由 binom(2n,n)<=4^n 逐项比较 cosh(2 sqrt(|mu|))得到；第二式是平方非负。因此 t(f)=0，(18)满足本定理，却不满足 v009 的多项式首喷射条件。小实 p 确实给原内球的合法非刚性解析扰动，源仍为原 q_(u,z)。定理排除它与任何近外壁在小 z!=0 下全零，不是先假设它有物理解。有限个此类 f(eta_j mu) 的实线性形状族也适用。

这个例子服务于实际源相容排除，不是新增一个与零集无关的响应几何。它说明加入任意“无限角尾”仍不够；尾的类型必须满足 (10)。对满足 (16)或具有有限复奇点的更一般尾，本稿不作排除。

## 6. 谱—辐射与终端边界

本稿的 (10)、(16)、(17)直接从真实完整 F 推导，不要求 S=0。若记录同时处在 v004 的谱保持片，离零仍 r=F，故这些约束正作用于整个剩余辐射。任何原增广 F=Z c_fin 仍要全部 c_fin=0。

全部内、外径向链式项均在 (11)--(15)中，未把低阶全零时的消项搬到离零位置。换标签仍须 D(CF)=C DF+(DC)F；在谱片中仍须 (DB)F+B DF=0、Dr=Q DF+(DQ)F。类型传播不删除 DtN 阶数，不证明源在实际几何余核中满射，也不移植旧 Q、匹配宽度、+2或全局取向。

范围限制：主新预算围绕原辅助双球，(9)--(10)为轴对称高阶喷射；只有首阶平均结论额外允许一般三维形变。有限参数零型族排除不是全部 analytic/C∞ 几何排除。有限复奇点可使 T=infinity，预算因此不提供任何大小控制。结论没有给未知整个分量先验紧性，不产生新非零步长或实际零点。

纯平面波终端删除原辅助场及 gamma 后，(13)--(15)的归一化机制不适用。不能将辅助项很小与已经不存在混同。原 k,d、系数一终端未解决。

下一承重对象已更加具体：研究达到 (10)的真实无限尾（或其有限复奇点）在完整内壁相容方程中的值域及非线性实现。不能再把零型整函数角尾作为一个可能足够的精确闭合模型；也不能把门槛通过当作存在性证书。

## 7. 检查与审查

新代码只核对 Legendre 系数的阶乘规范、全参数阶分拆的预算记账、以及 (18)的全系列正项比较所需系数不等式。它不靠有限模态估计 limsup，不重算原球根或二阶场，不计算实际几何零点、源余核或逆常数。一般证明由第2--5节承担。同作者重放不是独立审查。

    ACTUAL_ENTIRE_LOAD_TYPE_TRANSFER = a/r
    NECESSARY_FIRST_PLANE_JET_BUDGET = B_M>=b²/a
    FIRST_JET_ZONAL_LEGENDRE_LIMSUP >= e*b²/(2*a)
    INFINITE_ZERO_TYPE_JET_INNER_FAMILIES_NONZERO_z_ZEROS = EXCLUDED_LOCALLY
    NEW_ORIGINAL_SOURCE_ZERO_OR_FULL_CONTINUATION = NOT_CONSTRUCTED
    INDEPENDENT_AUDIT = NOT_RUN
    LOCAL_RH_ACTION = NONE
    ORIGINAL_TERMINAL_A_B = UNRESOLVED

WEB_SESSION_STATE=CONTINUE
