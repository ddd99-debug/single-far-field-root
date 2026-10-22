**U2：完整实际原平面源的补弧非消失条件转移**

2026-10-22，sub5；执行 `tasks/helper_actual_full_complement_transfer_20261022.md`。
同一已释放 U2 份额的有界交付。本文为 **ADVICE / UNVERIFIED**，不是 native fact。

**结论：在指定的两条规范 Fock 下界和完整 AUTHOR e925 单元成立的条件下，物理转移可以闭合。**
对固定的非对称解析凸体，整个补弧的精确作用量加权实际电流有一致的
\(cK^{-1/3}\) 下界；与原稿的完整矩形边界、局部度一起，得到端点完整壁绕数跳跃
\(+1\)。本报告给出一个完整条件命题及其证明，不把规范下界或作者稿当作已经接受。
没有新增物理假设、入射、密度选择、非共振条件或实际小误差的参数导数。

本轮补足的关键细节是：增长阴影窗口中**整个**高阶总场的相对估计；精确入射的壁法向
Taylor 余项；照明接缝从体残差到壁逐点复差的升级；以及两个方向、所有分区和终端支路
在同一作用量权下的组合。仅给两侧非零模长确实不足以支付接缝。

**1. 证据边界与一个完整条件输入。**

使用已接受 `f5e1683a4b201c5b` 的整个原系数一平面构造 C1–C11、G1–G4，及
`209e370a8eed8fc1` 的完整周期双端逆，特别是其证明内部 (25)。不重开这两个事实。
其保存的 proof 开头仍含历史 AUTHOR 字样；当前身份以本次原生 `fact_get` 返回为准。

另将 GM `e92562aa3feda679` 对应的**整个 555 行作者稿**作为条件性作者输入，记为 (A)。
它包括其内部全壁逐点桥、实际参数连续性和全部局部度结论，不只截取一个两指数相消式。
本次原生读取仍为 `status=unverified, fact_id=null`。完整 GM evidence 与本地 payload
逐值一致，proof 与作者稿精确相等；194 行审读的 no-identified-carrying-gap 不等于 native 接受。

为明确本消费者实际使用什么，(A) 的数学接口如下。固定同一个完整有限近似 \(w_M\)，
取 \(A_0=1\)、\(M=\Gamma_*+2\)，在整个壁、所有充分大的实 \(K\) 上有
\[
 \mathcal E(K):=\|e^{K^{1/3}\Gamma}(w_K-w_M)\|_\infty
 \le C_M K^{-5/3}(\log K)^{-3/2}=o(K^{-1}).                 \tag{A1}
\]
实际映射 \(w(s,K):=w_K(s)\) 连续。对下面的固定 \(J=[s_-,s_+]\)，存在作者稿按
**此同一个完整有限系数比**选择的互不交叠区间 \([K_m^-,K_m^+]\)，趋向无穷，满足
\[
 \inf_{\partial(J\times[K_m^-,K_m^+])}
       e^{K^{1/3}\Gamma(s)}|w_K(s)|\ge c_J K_m^{-1},\qquad
 \deg(w,(s_-,s_+)\times(K_m^-,K_m^+),0)=-1.                \tag{A2}
\]
这里 \(K_m\) 是作者稿的中间尺度，区间长度有固定正极限，故区间内 \(K\asymp K_m\)。
域的方向是 \(ds\wedge dK\)，复目标方向是 \(d\Re w\wedge d\Im w\)。
(A2) 的实际下界是作者稿有限近似的 \(K_m^{-1}\) 下界经 (A1) 得到的同一边界同伦结论。

(A1) 不是 f5 或 209 陈述中已有的 \(C^0\) 结论。作者稿的内部链保留
\(b_K=c_b\log K/K^{1/3}\)、正能量余量、平滑作用量权、
\(b_K^{-1/2}\) 的迹损失、完整实际和有限近似的粗 \(H^1\) 界及临界 Fourier 对数。
其最终一般误差是
\(C_MK^{A_0\Gamma_*+1/3-M}(\log K)^{-3/2}\)。本报告条件性采用该**完整单元**，
没有声称独立 native 接受，也没有重复其阴影矩形证明。

**2. 固定对象、规范函数和条件命题。**

固定原题的 \(k>0,d\in\mathbb S^1\)，令 \(e\) 为 \(d\) 的逆时针直角旋转。固定一个
充分小的 \(\eta>0\)，先于一切大 \(K\) 选择，设
\[
 n(\phi)=\cos\phi\,d+\sin\phi\,e,\quad
 t(\phi)=-\sin\phi\,d+\cos\phi\,e,
\]
\[
 h_\eta=1+\eta\sin3\phi,\quad \rho_\eta=h_\eta+h_\eta''=1-8\eta\sin3\phi,
 \quad X_\eta=h_\eta n+h_\eta't.
\]
\(B_\eta\) 是该解析严格凸 Jordan 壁的内部；\(\kappa=1/\rho_\eta>0\)。
完整壁长度为 \(2\pi\)，阴影弧 \(-\pi/2<\phi<\pi/2\) 长度为 \(\pi\)。
令 \(s\) 为从 \(g_1=X_\eta(-\pi/2)\) 出发的全壁逆时针弧长，模 \(2\pi\)；
阴影中 \(0<s<\pi\)，\(g_2=X_\eta(\pi/2)\)。
两个实际 launch 为 \(g_1=-(1+\eta)e,g_2=(1-\eta)e\)，保留各自的 \(d\cdot g_g\)，
在此几何中它们恰等于零。

设 \(U_K\) 是固定参考体上频率 \(K\)、入射恰为 \(e^{iKd\cdot X}\) 的实际总场，
\(w_K=K^{-1}\partial_\nu U_K\)，\(\nu\) 从材料指向流体。原物理对象是
\[
 D_K=(K/k)B_\eta,\qquad
 q_{D_K}((K/k)X)=k\,w_K(X).                                \tag{1}
\]
因此原物理 \(k,d\)、系数一入射和完整出射问题始终不变。参考频率变化没有扩大 native
紧相似族：使用的是固定单体、参考比例区间 \([1,1]\)。

令 \(a_1>0\) 为 \(\operatorname{Ai}(-a_1)=0\) 的最小根模，并记
\[
 N=K^{1/3},\quad \epsilon=N^{-1},\quad \omega=e^{i\pi/3},\quad
 \gamma=e^{-i\pi/6}=-i\omega,\quad z=\gamma/2,
 \quad \lambda=\frac{\sqrt3a_1}{2^{4/3}},\quad D_A=\operatorname{Ai}'(-a_1).
\]
在阴影中，\(u_1=s,u_2=\pi-s\) 为各自向阴影的弧长，\(\kappa_g(v)=\kappa(X_g(v))\)，
\[
 S_g(s)=\int_0^{u_g(s)}\kappa_g(v)^{2/3}\,dv,\quad
 \Gamma_g=\lambda S_g,\quad \Gamma=\min(\Gamma_1,\Gamma_2).
\]
照明上定义 \(\Gamma=0\)；\(A_{\rm sh}=\Gamma_1+\Gamma_2\) 是固定正数，
\(\Gamma_*=(\lambda/2)\int_{\partial B_\eta}\kappa^{2/3}ds\)。
唯一作用量相等点记为 \(s_t\)。固定作者稿的 \(J=[s_-,s_+]\Subset(0,\pi)\)，使
\(s_-<s_t<s_+\)、两支 terminal cutoff 在 \(J\) 都等于一，并满足作者稿的
\((S_1-S_2)'(2s-\pi)-\tfrac23(S_1-S_2)>c_J'>0\)。
该选择由固定正 \(\eta\) 时 \(2s_t-\pi=32\eta/9+O(\eta^2)>0\) 保证。

规范对象严格定义为 f5 C1 的系数一 Dirichlet 场
\[
 G_0(x,y)=e^{-ix^3/3+i\omega xy}
 -\int_{\mathbb R}e^{iqx}\operatorname{Ai}(q)
       \frac{\operatorname{Ai}(y+\omega^2q)}{\operatorname{Ai}(\omega^2q)}\,dq,
 \qquad \mathcal F(x)=\omega^{-1}\partial_yG_0(x,0).        \tag{2}
\]
积分采用 native 的 outgoing Fourier 壁迹，逆变换约定为
\(f(x)=\int e^{iqx}\widehat f(q)\,dq\)。没有再乘未定常数或换成另一种 caret 函数。
以下两条是明确的**假设**，本报告不证明它们：存在固定 \(c_-,c_+>0\)，
\[
 |\mathcal F(x)|\ge c_-(1+|x|)\quad(x\le0),\qquad
 \Re\{\omega e^{\gamma a_1x}\mathcal F(x)\}\ge c_+\quad(x\ge0). \tag{F}
\]
它们的证明或反例由 max4/U3 独占；461 行建议稿中的阴影论证不充当已接受前驱。

<!-- 证据：native f5e1683a4b201c5b、209e370a8eed8fc1；条件采用完整 AUTHOR e92562aa3feda679；(F) 明确未证。 -->
**条件转移命题。** 对上述固定 \(k,d,\eta,B_\eta,J\) 和实际原平面源，假设完整源输入
(A1)–(A2) 及其实际连续性成立，且规范函数 (2) 满足 (F)。则存在 \(c>0,K_0>0\)，使对
每个实 \(K\ge K_0\)，
\[
 \inf_{s\in\partial B_\eta\setminus\operatorname{int}J}
          e^{N\Gamma(s)}|w_K(s)|\ge cK^{-1/3}.              \tag{3}
\]
对所有充分大的 \(m\)，\(q_{D_{K_m^-}}\)、\(q_{D_{K_m^+}}\) 在各自完整壁上处处非零，且
\[
 \operatorname{wind}_{\rm CCW}q_{D_{K_m^+}}
 -\operatorname{wind}_{\rm CCW}q_{D_{K_m^-}}=+1.            \tag{4}
\]
常数允许依赖先固定的 \(\eta\)、规范下界及有限构造；不要求 \(\eta\downarrow0\) 一致。
物理补弧下界为 (3) 乘固定正数 \(k\)。

**3. 一个完整近似及其真实 glancing 壁值。**

以下 \(Q\) 是 f5 的有限 Poisson／transport 阶，避免与弧 \(J\) 重名；\(L\) 为反射阶。
全部 \(S_{g,j},p_j,W_{g,j},R_{g,j},a_{g,j},A_j^r\) 使用 native C1–C7 的原递推。
所有 \(0\le j\le Q\)、\(0\le j\le L\) 都保留；高阶 launch 由完整 Poisson 选择决定。

本文始终使用复法向 \(X(s)+\omega t\nu(s)\)、实坐标测度 \(ds\,dt\)，以及
\[
 A(s,t)=1+\omega\kappa(s)t,\qquad
 P_K=-\omega^{-2}A^{-1}\partial_t(A\partial_t)
             -A^{-1}\partial_s(A^{-1}\partial_s)-K^2.
\]
圆柱是 \((\mathbb R/(2\pi\mathbb Z))\times(0,b_K)\)，
\(b_K=c_b\log K/N\)；算子域是其周期 \(H^2\) 中在 \(t=0,b_K\) 都有零 Dirichlet 迹者。
\(p_c(s,t)=e^{iKd\cdot[X(s)+\omega t\nu(s)]}\) 是精确入射延拓。

每个切点取向阴影的局部弧长 \(u\)，\(X_g'(0)=d\)。在 \(g_1\)，\(du/ds=+1\)；
在 \(g_2\)，\(du/ds=-1\)。两个方向均有
\(d\cdot\nu_g(u)=\kappa_g u+O(u^2)\)，其中 \(\kappa_g=\kappa_g(0)\)。定义
\[
 \sigma=u/\epsilon,\quad y_o=t/\epsilon^2,\quad
 c_g=(2\kappa_g)^{1/3},\quad x=c_g^2\sigma/2,\quad y=c_gy_o,
 \quad E_g=e^{iK(d\cdot g+u)}.
\]
\(c_1=(2/(1-8\eta))^{1/3},c_2=(2/(1+8\eta))^{1/3}\)。原首入射为
\(p_0=\exp(-i\kappa_g^2\sigma^3/6+i\omega\kappa_g\sigma y_o)\)，恰等于
(2) 的规范首入射，因为 \(c_g^6/24=\kappa_g^2/6\)、\(c_g^3/2=\kappa_g\)。
物理归一化导数是 \(\omega^{-1}K^{-1}\partial_t=\epsilon\omega^{-1}\partial_{y_o}\)，所以
\[
 \boxed{\quad w_{g,0}(u,K)=\epsilon c_g E_g\mathcal F(c_g^2\sigma/2).\quad} \tag{5}
\]
第二切点仅切向方向相反，材料到流体法向没有反转；(5) 不加负号，不改 launch 相位。

取 native 的 \(\rho_K=\epsilon^{1-\delta}\)、\(Y_K=H(\log K)^{2/3}\)。
glancing patch 为 \(-5\rho_K<u<3D\epsilon\log K\)。其完整总场 \(\mathcal G_g\) 是精确
\(p_c\) 加有限散射场及精确 bottom lift；lift 和法向 cutoff 的壁法向导数均为零。
因此其真实有限壁值 \(j_g=\omega^{-1}K^{-1}\partial_t\mathcal G_g|_0\) 恰为
\[
 j_g=\epsilon\omega^{-1}E_g
       \left(\sum_{j=0}^Q\epsilon^j\partial_{y_o}G_{g,j}(\sigma,0)
                       +r^p_{g,Q}(\epsilon,\sigma)\right),\quad G_{g,j}=p_j+S_{g,j}, \tag{6}
\]
\[
 r^p_{g,Q}=\partial_{y_o}p_\epsilon(\sigma,0)
                  -\sum_{j=0}^Q\epsilon^j\partial_{y_o}p_j(\sigma,0),
\quad
 \partial_{y_o}p_\epsilon(\sigma,0)
 =i\omega\epsilon^{-1}(d\cdot\nu_g(\epsilon\sigma))
       e^{i\epsilon^{-3}[d\cdot X_g(\epsilon\sigma)-d\cdot g-\epsilon\sigma]}. \tag{7}
\]
特别地不能删掉 (7)：精确入射只在原定义中保留，未等于有限 Taylor 多项式。

对固定 \(Q\) 和本文所需有限导数表，存在有限 \(P,C\)，
\[
 |r^p_{g,Q}|\le C\epsilon^{Q+1}(1+|\sigma|)^P.             \tag{8}
\]
这是可直接核查的实参数 Taylor 界：\(\epsilon^{-1}d\cdot\nu_g(\epsilon\sigma)\)
以及三阶消失后的相位有可去奇性；其第 \(r\) 个 \(\epsilon\) 导数分别有
\(C_r(1+|\sigma|)^{r+1}\)、\(C_r(1+|\sigma|)^{r+3}\) 界。实壁上的指数模为一。
链式法则只产生有限多项式，Taylor 积分余项给 (8)，没有 \(e^{C|\sigma|}\) 的未知成本。

全壁近似必须始终是
\[
 w_M=h_Ij_{\rm GO}+\sum_{g=1,2}h_gj_g+h_S\sum_{g=1,2}\beta_g Z_g,       \tag{9}
\]
\[
 j_{\rm GO}=\omega^{-1}K^{-1}\partial_t(p_c+S_{\rm GO})|_0,
\quad Z_g=\epsilon B_g(u,\epsilon)E_g
              e^{-zN\int_0^u\mathscr E(v)dv},\quad
 B_g=\sum_{j=0}^Q\epsilon^j\omega^{-1}\partial_{y_o}a_{g,j}(u,0),
\quad c(u)=(2\kappa(u))^{1/3},\quad\mathscr E(u)=a_1c(u)^2. \tag{10}
\]
\(h_g\) 的照明过渡在 \([-2\rho_K,-\rho_K]\)，阴影过渡在
\([D\epsilon\log K,2D\epsilon\log K]\)；\(h_I+h_1+h_2+h_S=1\)。
\(\beta_g=\beta(\Gamma_g/A_{\rm sh})\)，\(\beta=1\) 于 \(( -\infty,3/4]\)，
\(\beta=0\) 于 \([7/8,\infty)\)。所有 cutoff 可取标准实非负者；证明实际只需其一致有界及
上述恒等式。下文没有用分区把不同相位的非零数盲目相加。

**4. 两个完整 glancing patch：增长窗口的相对余项。**

在照明半 patch，\(-2\rho_K\le u\le0\)，有 \(\Gamma=0\)、
\(|\sigma|\le2\epsilon^{-\delta}\)。f5 的 LP2 在整个实 \(\sigma\) 轴上控制所有固定
\(\partial_{y_o}S_{g,j}(\sigma,0)\)；\(p_j\) 的壁法向导数也只有多项式增长。
扩大同一个有限 \(P\)，并在固定构造时取 \(\delta P<1/2\)，则
\[
 \left|\sum_{j=1}^Q\epsilon^j\partial_{y_o}G_{g,j}+r^p_{g,Q}\right|
 \le C\epsilon(1+|\sigma|)^P+C\epsilon^{Q+1}(1+|\sigma|)^P
 =O(\epsilon^{1-\delta P})=o(1).                           \tag{11}
\]
由 (F) 的照明下界及 (5)，统一有
\[
 |j_g|\ge c\epsilon(1+|\sigma|)\asymp\epsilon+|u|.        \tag{12}
\]
这覆盖整个照明 Fock 核及向外增长的照明尾，不只固定 \(\sigma\) 紧集。

阴影半 patch 必须改用总场的谱隙结构，不能在一个指数小首项旁使用 (11) 的绝对粗界。
记
\[
 d_{n,g}=\frac{\sqrt3}{4}c_g^2a_n,\qquad
 d_{1,g}=\lambda\kappa_g^{2/3},\qquad \Delta_d=\min_g(d_{2,g}-d_{1,g})>0.
\]
f5 LP3／证明 (14) 对 \(\sigma\ge2\) 给完整分解
\[
 G_{g,j}=e^{-z a_1c_g^2\sigma}W_{g,j}(\sigma,y_o)+R_{g,j},\quad
 \|\partial_{y_o}R_{g,j}\|_2+\|\partial_{y_o}^2R_{g,j}\|_2
       \le C(1+\sigma)^P e^{-d_{2,g}\sigma}.              \tag{13}
\]
半直线的一维迹不等式
\(|v(0)|\le C(\|v\|_2+\|v'\|_2)\) 用于 \(v=\partial_{y_o}R_{g,j}\)，
故 (13) 同样控制其壁导数；这一步使用完整法向余项，不只有限模态。
每个 \(W_{g,j}\) 是有限多项式且其法向系数光滑，因而
\[
 e^{d_{1,g}\sigma}|\partial_{y_o}G_{g,j}(\sigma,0)|
       \le C(1+\sigma)^P\quad(\sigma\ge2).                \tag{14}
\]
\(0\le\sigma\le2\) 由固定紧集光滑界补齐。

在 \(0\le\sigma\le2D\log K\)，(F) 的阴影实部界给
\[
 |c_g\mathcal F(c_g^2\sigma/2)|\ge c_gc_+e^{-d_{1,g}\sigma}.
\]
相对该指数包络，(6) 中所有高阶项及精确入射余项的界为
\[
 C\epsilon(1+\log K)^P
 +C\epsilon^{Q+1}K^{C_D}(1+\log K)^P=o(1),\quad
 C_D=3\lambda\max\kappa^{2/3}D+1.                         \tag{15}
\]
原固定阶要求 \((Q+1)/3>T+C_D+12\)，足以吸收第二项；没有令 \(Q\) 随 \(K\) 变化。
在此窗口由该切点出发的支路为短支，且精确作用量满足
\[
 N\Gamma(u)=\lambda\epsilon^{-1}\int_0^{\epsilon\sigma}\kappa_g(v)^{2/3}dv
           =d_{1,g}\sigma+O(\epsilon\sigma^2).             \tag{16}
\]
所以 \(e^{N\Gamma-d_{1,g}\sigma}=e^{O(\epsilon(\log K)^2)}=1+o(1)\)，得到
\[
 \inf_{0\le u\le2D\epsilon\log K} e^{N\Gamma(u)}|j_g(u,K)|\ge c\epsilon. \tag{17}
\]
这正是相对潜在指数小 \(\mathcal F\) 的估计；仅“固定 \(\sigma\) 上高阶项有界”不能推出它。

**5. 整个照明区及其复相位接缝。**

令 \(\mu(s)=d\cdot\nu(s)<0\)、\(a=-\mu>0\)。f5 的 C7 反射相位和全部有限振幅满足
\(\psi|_{t=0}=d\cdot X\)、\(\partial_\nu\psi=a\)、\(A_0^r|_0=-1\)、
\(A_j^r|_0=0\ (j\ge1)\)。所以**整个**反射壁电流是
\[
 j_{\rm GO}=e^{iKd\cdot X}
       \left(2i\mu+\sum_{j=0}^L K^{-j-1}\partial_\nu A_j^r|_0\right). \tag{18}
\]
f5 证明 (26)、(31) 的相对解析圆盘及 Cauchy 界给
\(|\partial_\nu A_j^r|_0|\le C_j a^{-3j-2}\)。除以 \(a\) 后，第 \(j\) 项至多
\(C_j(Ka^3)^{-j-1}\)。在整个 GO 支持上 \(a\ge c\rho_K\)，故
\[
 j_{\rm GO}=T(s,K)(1+O(K^{-\delta})),\qquad
 T(s,K)=2i\mu(s)e^{iKd\cdot X(s)},\qquad |j_{\rm GO}|\ge a. \tag{19}
\]
在固定照明核心 \(a\ge a_0>0\)，余量为固定的正数；在 GO 尾至过渡区为 \(c\rho_K\)。
这里的相位是精确原平面相位，没有把 \(E_g\) 直接等同于它。

现在支付 \(-2\rho_K\le u\le-\rho_K\) 上 \(j_g\) 与 (18) 的**逐点复差**。
native f5 证明 §5.2 已给构造场
\(E=\mathcal S_g-S_{\rm GO}\)、\(v=\chi_o E\)，其中 \(\chi_o=1\) 于过渡区的邻域，
支持在 \(-4\rho_K<u<-\rho_K/2\)。\(v\) 在完整周期双端零 Dirichlet 域内。
同处的两散射场都是精确壁值 \(-p_c\)，在法向顶端前消失，且所有固定范数只多项式增长。
存在实 \(\varphi\le0\)，在目标邻域为零，满足
\[
 |\varphi'|\le\gamma_0N,\quad |\varphi''|\le C_0N^2,\quad
 e^\varphi\le e^{-cN\rho_K}\ \hbox{于 }\operatorname{supp}d\chi_o,
 \quad 0<\gamma_0<\tfrac12\lambda\min\kappa^{2/3}.         \tag{20}
\]
这里 \(\gamma_0\) 是实小常数，与规范复数 \(\gamma\) 不同。
完整差方程为
\[
 P_Kv=\chi_o(P_K\mathcal S_g-P_KS_{\rm GO})+[P_K,\chi_o]E.
\]
前项由 f5 (22)、(37) 为 \(O(K^{-T})\)；后项在 (20) 下为
\(K^{C_{Q,L}}e^{-cK^{\delta/3}}\)。因此
\(\|e^\varphi P_Kv\|_2\le CK^{-T}\)。

不能直接把 native 的体 \(H^1\) 比较 (42) 当成壁逐点界。这里使用 native209 证明 (25)，
取其辅助能量余量 \(1/2\)，实际宽度仍为 \(b_K=c_b\log K/N\)。令 \(V=e^\varphi v\)，
则所有坡度、二阶导数、双端域假设成立，得到
\[
 \|V\|_{H^2}\le CK^{2/3-T}.                              \tag{21}
\]
固定圆柱迹经 \(t=b_K\tau\) 缩放给
\(\|V_t|_0\|_{H^{1/2}}\le Cb_K^{-1/2}\|V\|_{H^2}\)。于是
\[
 f:=\omega^{-1}K^{-1}V_t|_0=e^\varphi\chi_o(j_g-j_{\rm GO}),\qquad
 \|f\|_{H^{1/2}}\le CK^{-T-1/6}(\log K)^{-1/2}.            \tag{22}
\]
\(e^\varphi\le1\)、\(|\varphi'|\le CN\)，完整有限场的壁值及一阶切向导数只多项式增长，
所以 \(\|f\|_{H^1}\le CK^{Q_0}\)，某个先固定的有限 \(Q_0\)。\(Q_0\) 可以依赖全部
\(Q,L\)；它仅进入对数和最终阈值，不反过来决定先前的 glancing 窗口指数 \(\delta\)。
Fourier 分割给
\[
 \|f\|_\infty\le C a_f\sqrt{1+\log(1+b_f/a_f)},\qquad
 a_f=\|f\|_{H^{1/2}},\quad b_f=\|f\|_{H^1}.              \tag{23}
\]
具体是低模 \(\le Ca_f\sqrt{1+\log R}\)，高模 \(\le Cb_fR^{-1/2}\)，取
\(R\asymp2+(b_f/a_f)^2\)；\(a_f=0\) 单独处理。右端对两个范数递增，故可代入上界。
本处高范数仅多项式，(23) 只损失 \(O(\sqrt{\log K})\)。由 \(\varphi=0,\chi_o=1\)，
\[
 \sup_{-2\rho_K\le u\le-\rho_K}|j_g-j_{\rm GO}|
                    \le CK^{-T-1/6}=o(\rho_K).            \tag{24}
\]
这是完整复值的差，包含两个原 carrier、全部有限系数和精确 incident remainder。
因此过渡区 (9) 为
\(j_{\rm GO}+h_g(j_g-j_{\rm GO})=T(s,K)(1+o(1))\)，具有 \(c\rho_K\) 裕量。
结合 (11)，还可得 \(w_{g,0}/T\to1\) 在该接缝上一致成立：两者的差由 (11)、(19)、(24)
直接控制。这个相位匹配由完整构造场的方程证明，不额外假设 Fock 照明端的相位渐近。
没有使用错误的 \(H^{1/2}\hookrightarrow C^0\)，也没有微分实际小误差。

**6. 阴影对数接缝、短作用量支和所有终端分区。**

先在 \(D\log K\le\sigma\le2D\log K\) 比较 \(j_g\) 与同一个 \(Z_g\)。
f5 C2–C5／证明 §6.3 固定了**每个** launch：将 (10) 在 \(u=\epsilon\sigma\) 展开，
提出 \(e^{-za_1c_g^2\sigma}\) 后，直到阶 \(Q\) 的系数恰为 \(W_{g,j}\)。
这里 \(H_g=-\partial_{y_o}^2+2\kappa_g y_o\) 是 \(L^2(0,\infty)\) 的正自伴 Dirichlet
Airy 算子，域为 \(\{v\in H^2:v(0)=0,\ y_ov\in L^2\}\)。每阶多项式差满足
\((\partial_\sigma+z(H_g-a_1c_g^2))(V_j-W_j)=0\)；补空间谱隙依次杀掉最高至最低
多项式系数，ground 常数由 C4 的原 launch 值固定。没有在匹配处重调相位。

有限 Taylor 展开可在壁法向微分后使用：所有固定 \(u,y_o\) 导数在完整路径有界，
额外相位的指数是
\(-z\sum_{r\ge1}\mathscr E^{(r)}(0)\epsilon^r\sigma^{r+1}/(r+1)!\)，
其模只贡献 \(e^{O(\epsilon\sigma^2)}\)。因此 wall 余项在公共第一指数之后为
\(C\epsilon^{Q+1}(1+\log K)^P\)。再保留 (13) 的全部 \(R_{g,j}\) 和 (8) 的精确入射余项，
便有
\[
 \sup_{D\epsilon\log K\le u\le2D\epsilon\log K}
 e^{N\Gamma}|j_g-Z_g|
 \le C\epsilon\left[
  \epsilon^{Q+1}(1+\log K)^P
 +(1+\log K)^P K^{-\Delta_dD}
 +\epsilon^{Q+1}K^{C_D}(1+\log K)^P\right]=o(\epsilon).    \tag{25}
\]
三项分别为完整有限层级匹配、完整法向补谱和精确平面 Taylor 余项；(16) 将冻结权恢复为
精确 \(\Gamma\)。\(D\Delta_d>T+12\) 与固定 \(Q\) 的要求足够，不依赖未知实际场。
所有法向 cutoff 在壁附近恒一，bottom lift 的壁法向导数为零，故未漏另一壁项。
它们离壁的所有缺陷已在 f5 G1–G2，未把体残差删去。

(10) 的完整系数在固定 \(0\le u\le\pi\) 上满足
\[
 B_g(u,\epsilon)=B_{g,0}(u)+O(\epsilon),\qquad
 B_{g,0}(u)=\frac{\omega^{-1}c(u)^{3/2}}{D_A\sqrt{c_g}},\qquad
 0<b_0\le|B_g|\le b_1<\infty.                            \tag{26}
\]
首系数在 \(u=0\) 是 \(\omega^{-1}c_g/D_A\)，恰与 (13) 的
\(W_{g,0}=\operatorname{Ai}(c_gy_o-a_1)/D_A^2\) 壁导数相同。
载波模精确为 \(e^{-N\Gamma_g}\)，不是冻结曲率近似。

在对数接缝附近，\(\beta_g=1\)，另一支 \(\beta_{g'}=0\)，因为前者作用量份额趋零，
后者趋一。因此 (9) 为 \(Z_g+h_g(j_g-Z_g)\)。由 (25)、(26)，其精确加权模至少
\(b_0\epsilon-o(\epsilon)\)。这证明匹配到**同一复场**后才进行分区。

离开 \(J\) 的整个阴影补弧有固定作用量差
\[
 \Delta_J:=\lambda\min\{-(S_1-S_2)(s_-),(S_1-S_2)(s_+)\}>0,
 \qquad |\Gamma_1-\Gamma_2|\ge\Delta_J.                  \tag{27}
\]
在对数接缝之外、\(h_S=1\) 的部分，短作用量支的 \(\beta\) 恒等一，因为其份额不超过
\(1/2\)；长支不论处在完整、过渡或被截去区，均由
\[
 e^{N\Gamma}|Z_{\rm short}|\ge b_0\epsilon,\qquad
 e^{N\Gamma}|\beta_{\rm long}Z_{\rm long}|
       \le C\epsilon e^{-N\Delta_J}                     \tag{28}
\]
控制，故完整和的加权模至少 \(b_0\epsilon/2\)。长支仍留在 (9)，不是先假定没有干涉。
terminal cutoff 导数所在区域另有 native 的
\(\Gamma_g-\Gamma\ge A_{\rm sh}/2\)；其全部体缺陷已支付。
两个切点的上述估计分别成立且支持最终不交叠，覆盖两个方向的全部阴影端。

**7. 一次固定的选择和全补弧最小余量。**

先固定完整构造，再固定本消费者的比较常数，最后只提高一个 \(K_0\)。为明确无循环，
完整构造的内部顺序沿用 f5，而不是在窗口扩大后假装原固定阶仍足够：

1. 固定 \(k,d,\eta,J,c_\pm\)、\(A_0=1\)、公共合法 \(c_b\)、cutoff 和 mollifier；取
   \(M=\Gamma_*+2\)、固定 \(T>M+10\)。
2. 按 native 次序预定 \(D\) 使 \(\Delta_dD>T+12\)，从而固定 \(C_D\)；再取有限
   \(Q\) 使 \((Q+1)/3>T+C_D+12\)。这是同一个有限构造的一次选择，后面不扩大 \(D\)。
3. 形成全部 \(Q\) 阶系数；用一个有限 \(P\) 覆盖 native 的 glancing 残差、本文 (8)、(11)、
   (13) 的壁导数表及 glancing 电流的一阶切向导数。LP2/LP3 对每个有限表都成立。取
   \(0<\delta<\min(1/8,1/[2(P+1)])\)，再固定 \(L\) 使 \(\delta L>T+12\)，最后固定
   足够大的法向高度常数 \(H\)。GO 的粗导数指数在 \(L\) 固定后另记入 \(Q_0\)，不反馈
   至 \(P,\delta,Q\)。这只是 native 允许的更小固定 \(\delta\) 和有限导数表，没有新增
   物理输入，也不要求 \(P\) 在 \(Q\to\infty\) 一致。
4. 此时整个 \(w_M\) 已固定；(A) 采用作者稿对这个同一构造的实例。作者稿中的 \(J\)、
   完整有限系数相位定义及其端点选择规则不变，不在转移中缩短系数或更换序列。
   之后固定照明核心阈值 \(a_0\)、局部几何比较常数、(20) 的 \(\gamma_0,C_0\) 及所有
   吸收常数。它们不改变已经固定的两种匹配窗口。
5. 最后提高一个 \(K_0\)，同时保证 native 域条件、切点支持分离、
   \(\epsilon\ll D\epsilon\log K\ll\rho_K\ll1\)、所有有限对数损失吸收、(11)、(15)、
   (24)–(28) 和 (A1) 的误差比较。所有断言遂对每个实 \(K\ge K_0\) 成立。

作者稿没有指定数值化的 \(Q,D,\delta\) 或端点表；它明确允许上述 f5 有限构造次序，且
端点由保留全部 \(B_g\) 后的相位定义。因此本次兼容实例化不是改写冻结的定理或事后
重新挑选某个有利子序列；若将来固定具体参数，须把这份有限导数表同时固定在完整单元内。

逐区使用的是同一个 \(e^{N\Gamma}\)：

| 完整覆盖区域 | 精确权与有限近似下界 | 承重比较 |
| --- | --- | --- |
| 固定照明核心 | \(\Gamma=0\)，\(c a_0\) | (18)–(19)，所有反射项 |
| GO 照明尾，至 glancing 过渡 | \(\Gamma=0\)，\(c a\ge c\rho_K\) | \(Ka^3\ge cK^\delta\) |
| 两个照明接缝 \(-2\rho_K\le u\le-\rho_K\) | \(\Gamma=0\)，\(c\rho_K\) | 完整复差 (24)，不只模比较 |
| 两个照明 Fock 尾和核心 \(-\rho_K\le u\le0\) | \(\Gamma=0\)，\(c(\epsilon+|u|)\) | (F) 左半轴、(8)、(11) |
| 两个阴影 Fock 核 \(0\le u\le D\epsilon\log K\) | \(\Gamma=\Gamma_g\)，\(c\epsilon\) | (13)–(17)，完整法向谱余项 |
| 两个阴影对数接缝 | \(\Gamma=\Gamma_g\)，\(c\epsilon\) | 同一 launch、全有限匹配 (25) |
| 其余阴影补弧及 terminal 过渡 | \(\Gamma=\min\Gamma_g\)，\(c\epsilon\) | 完整双支 (26)–(28) |

这些区域连同端点穷尽 \(\partial B_\eta\setminus\operatorname{int}J\)。可在固定照明核心
内放周期坐标接缝：只有同一个 GO 场在此起作用，原 f5 构造及壁值是周期的；无需
\(e^{iK2\pi}=1\)。因此存在一个固定 \(c_0>0\)，
\[
 \inf_{\partial B_\eta\setminus\operatorname{int}J}e^{N\Gamma}|w_M|
       \ge c_0\epsilon.                                  \tag{29}
\]

**8. 全实际源、所有返回及最终方向。**

实际比较的精确身份仍为
\[
 e_K=U_c-V_M=\zeta_b(s_c-S_M),\qquad
 P_Ke_K=[P_K,\zeta_b](s_c-S_M)-\zeta_bP_KS_M,
 \quad e_K\in H^2_{\rm per},\quad e_K|_{t=0,b_K}=0.       \tag{30}
\]
完整实际层为
\[
 s_c(s,t)=-\int_{\partial B_\eta}(i/4)H_0^{(1)}(KR(s,Y,t))\,q_K(Y)\,ds_Y,
 \quad q_K=\partial_\nu U_K,
\]
其中 \(R(s,Y,t)=\sqrt{[X(s)+\omega t\nu(s)-Y]\cdot[X(s)+\omega t\nu(s)-Y]}\)，
点积为复双线性，平方根从实外法向距离连续到该轮廓，并在 \(t>0\) 取正虚部。
它仍在 (30) 中；两个原 incident cutoff 强迫只在相减后取消。全部照明、两 glancing、
法向 cutoff、两个接缝、terminal cutoff 和完整周期返回属于同一个 native 全加权残差。
f5 证明 §7.2 已把所有真实完整绕行放入这个周期误差，本文不再假设新的绕行级数分母。

(5) 与 (10) 都使用 \(\omega^{-1}K^{-1}\partial_t\)，(16) 与 (28) 都使用 (30) 的同一
\(\Gamma\)。故 (A1) 可直接从 (29) 扣除，而不是将某种无权误差与指数小首项相比较：
\[
 e^{N\Gamma}|w_K|\ge c_0\epsilon-\mathcal E(K)\ge(c_0/2)\epsilon.
\]
这证明 (3)。实际误差相对补弧最弱裕量为
\(O(K^{-4/3}(\log K)^{-3/2})\)，相对原矩形最弱 \(K^{-1}\) 裕量也趋零。
没有用补弧较强的 \(K^{-1/3}\) 裕量替代作者稿必须保留的 \(K^{-1}\) 边界量级。

固定一个充分大的 \(m\)，考虑圆柱
\(\mathcal C=(\mathbb R/(2\pi\mathbb Z))\times[K_m^-,K_m^+]\)，方向 \(ds\wedge dK\)。
(3) 排除补弧在整个尺度区间内的所有零；(A2) 排除 \(J\) 矩形边界的零，故圆柱的上下
完整圆周均无零。零集全部位于 \(\operatorname{int}J\times(K_m^-,K_m^+)\)。
由度的切除性，圆柱中的总度等于 (A2) 的 \(-1\)，即使实际零有多个或退化也一样。

方向需保留：在下边 \(K=K_m^-\)，外法向为 \(-\partial_K\)，正边界切向是
\(+\partial_s\)；在上边，外法向为 \(+\partial_K\)，正切向是 \(-\partial_s\)。
因此映射到 \(\mathbb C\setminus\{0\}\) 的边界总绕数是
\[
 \operatorname{wind}_{\rm CCW}w_{K_m^-}
       -\operatorname{wind}_{\rm CCW}w_{K_m^+}=-1.
\]
可沿一个补弧中的固定 \(s\) 切开圆柱检查：两条竖边的像完全相同而方向相反，贡献抵消。
上述结论只用实际连续性及二维度／边界绕数对应，不需要实际源的 \(K\) 导数或简单零。
(1) 的正倍数 \(k\) 和正空间膨胀均保持复像绕数及逆时针壁方向，故得到 (4)。
这完成单个条件转移命题的证明。

**9. 第一未付箭头、难度与用途。**

在 (F) 和完整作者输入 (A) 的精确条件下，本报告没有留下另一个未陈述的物理
glancing／权／相位／接缝假设。最易误用的两处已明确处理：阴影高阶项用总场谱隙而非
散射系数的粗界；照明接缝用完整残差到壁逐点复差，而非非零模长的分区拼接。

本完整蕴含本身可以按其**条件范围**审查，是否及何时进入唯一 native gate 由 main 决定；
审查一个条件定理并不要求先把 (F) 证明。要取得无条件的实际全补弧／绕数结论，首个尚未
支付的数学输入仍是 max4/U3 的**完整规范实轴**结论；完整 555 行作者单元和本消费者也
尚待合法 native 审查。这里分别记录数学条件与证据状态，不把二者混为一个缺口。
此处没有证明 (F) 中任一新部分，没有预判 U3 成功，也没有用 461 行 ADVICE 的阴影证明
冒充其 native 结论。
若 (F) 失败，必须回到实际 glancing 零的完整计数；本报告没有忽略它们或给出该计数。

按 assessing-genuine-mathematical-progress 的判据，本轮是 **modest but real progress，
且仅为条件性 ADVICE**：相对 194 行审读所列首个消费者和 461 行报告的简要接缝说明，
这里支付了增长窗口的相对小量、精确平面法向余项及一个具体的逐点复接缝桥。
这减少了一个实际源技术消费者的难度；它没有降低尚未证明的规范照明侧非消失的核心
复分析难度，也没有解除一般原题的全局源／完整核障碍。本文不是再次证明局部阴影度。

即使条件全部以后被验证，(4) 只说明该原平面单体族的端点源绕数发生变化，至少一个
端点的绕数非零。它没有构造两个等远场障碍。R016/R017 的完整孤立秩二核、两幅完整
法向像处处非零及规定的绕数差仍须一起满足；本结果没有提供那个核或第二道壁。
native a1c 的 exact-W 失败保持关闭，native64 的改动输入 \(p+h\) 未使用。
C093–C095 只提供实际全源／联合度组织的启发，不导入三维公式或把历史有限分离例
冒充本原题。R001–R017 原范围保留。

**10. 精确读取与来源账本。**

行号 P 指指定 555 行作者稿；其在完整报告中的行号为 P+126。native 行号指本次
`fact_get(with_proof=true)` 的 proof 字符串自第一行起算。没有读取 worker-private memory。

| 来源 | 本轮实际读取及用途 |
| --- | --- |
| 当前任务／方向 | 指定 TASK、根 PROBLEM、当前 GUIDANCE 全文；OPERATOR 当前生效方向／语言段。ROUTES 当前相关入口及最近 checkpoint 的相关摘要用于定位，不声称重审整个历史。 |
| 已完成独立审读 | `literature/notes/actual_source_zero_degree_whole_audit.md` 全 194 行；保持原样，不重复发起审读。 |
| 完整作者交付 | `worker_report/max3/20261022T003032Z.md` 全 681 行，包括完整 555 行稿；本次再次取得 GM e925 全 evidence、全部 payload 字段，并逐值核对 payload／proof。 |
| 规范／消费者建议 | `literature/notes/actual_glancing_source_nonvanishing_probe.md` 全 461 行。只用于精确对象、原接口和已知风险；未采用其未验证的规范非消失证明。 |
| native f5 | 完整 statement、proof 原生取得；statement C1–C11/G1–G4 全读，proof 第 1–1098 行，即 §§1–9 的全部构造及承重匹配再次读取；重点 LP2/LP3（202–248）、Taylor（335–384）、反射（386–545）、照明缓冲（547–645）、全阶 launch／shadow（647–854）、所有分区／返回／残差（856–1090）。未声称此次又审读其末尾全部历史 stress-test 附注。 |
| native209 | 完整 statement/proof 原生取得；精读 proof (1)、(16)–(27)，第 1–49、176–340 行，包括完整宽度一致 H² 推导。一般实际误差沿完整作者单元使用；新照明接缝用固定辅助余量 1/2 的同一个 (25)。 |
| DGS07 正式本地原件 | §2 的实际源／系数一入射／直接方程／参数定义（TXT 190–340）；§5 从 (5.1) 经完整 Thm5.1、Rem5.2、Cor5.3、Thm5.4 及证明（TXT 1330–1673）。用于核对作者单元的粗全壁 H¹ 来源。没有从粗导数界推出非消失。 |
| 技能 | `statement-writing/SKILL.md`、`assessing-genuine-mathematical-progress/SKILL.md` 全读；所有辅助估计归入同一个条件命题。遵从任务“不新增 actor”，未另派评估者。 |

DGS07：V. Domínguez, I. G. Graham, V. P. Smyshlyaev,
*A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering*,
Numer. Math. 106 (2007), 471–510，
[DOI](https://doi.org/10.1007/s00211-007-0071-4)。承重版本为本地完整正式 PDF/TXT。
本轮 DOI 浏览返回不可访问，故不声称新取得网上全文；未以此重复 broad literature job。
本消费者不需要从该文 (5.4) 猜出一个精确 Fock 首系数，也不继承其 shadow 的任意代数余项
为精确作用量加权相对误差。所有此类量由 native f5 的指定完整构造支付。

SHA256 绑定（本轮读取时）：

| 文件 | SHA256 |
| --- | --- |
| 本轮 TASK | `1b51370949634324eb5d601cd3afb0bf1973ba2132b018438872a1cbcbe652a9` |
| 194 行审读 | `f180a3fe3af018acfeeaab4b17acd976acca079a8e473f63a4d0b41fc99b8a64` |
| 461 行 Fock 建议 | `a1086a13fb5585fa84c6f929b20ee0f929415dcaaf1b991d7fe00f656359bd9b` |
| 681 行完整报告 | `70145e573841144fadf2d2062a3dca4dd64c6d066920acf622c7a53480a3b690` |
| 555 行作者稿 | `31afc4616943a75a7ea15e477ece70fa5a822c9c246b17aa47a19a14b3470113` |
| 作者 payload | `f3631d30b376ff3ab0991583fe4df46b2c64d3fa7adc04530367112af450d3a0` |
| DGS07 PDF | `f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599` |
| DGS07 TXT | `4edb60d64a6c234ce4086a62a022929371223716e37b95521ace1fb00b28c387` |

MCP 显式 project 参数在本 helper 中失败；省略该参数后，已绑定的本项目工具正常返回上述
精确 ID。这不是 verifier 故障，未启动服务或变更角色。搜索没有发现可替代本完整消费者
的已接受事实；不把搜索未命中当作不存在证明。

只新增本报告。作者稿、main 记录、事实图及 GM 未改动；无 fact_submit、worker／helper
调度、额外 actor、Goal／模型／账号变更、数学脚本或外部消息／发布。照任务只在同一
U2 份额内工作；不占用、不继承或另开 C2/max2 的验证门禁。主控随后记录其 gate 释放
也不授权本 helper 提交。本有界报告完成后自然结束，由 main 综合并决定后续完整单元。
