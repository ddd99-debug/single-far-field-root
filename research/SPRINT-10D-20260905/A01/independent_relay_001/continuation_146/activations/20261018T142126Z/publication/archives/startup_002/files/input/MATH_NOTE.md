# C146 数学接口：实际法向迹、双复切向填充与完整到达修正

本文是总控新增的**待执行研究设计**及短校准推导，不是 `RETHLAS_VERIFIED`。没有证明本轮所需 Hartogs 入口存在，没有证明中部可穿过，没有给出到达修正的小量，也没有新排除原障碍物对。标准工具不能代替这些前件。

## 1. C145 留下了什么实际输入

固定 $P,K,Q,\kappa,\delta,D$ 如 TASK。反设 $D\Subset K$ 为合法 CB 且原完整复远场相同。使用原实际两相 $U_\sigma,p_\sigma,q_D^\sigma,q_K^\sigma,e_\sigma$。双线性点积记为 $z\cdot z$，不改成 Hermitian 平方。

C145 的冻结 review002 对象 给实际支撑点 $A=(r,\alpha,\beta)$、端点方向 $t=(t_2,t_3)$ 和 $B_*>0$：

$$
Y_*=(r+B_*,\alpha+iB_*t_2,\beta+iB_*t_3),\quad P(Y_*)=0.
$$

在此有两个匹配的完整 Helmholtz 胚，且在局部 Q 上同时为零。C145 的冻结 review003 对象 还给实际管外小邻域及 OFF-Q 单值物理粘合。旧已付域必须从准确证明重建，不能自由宣布其更大。

017 固定实际 t，取 $\zeta=0$ 的四次代数继续；原实源 incidence 在这个一复参数平面的有界中部，但源的并集不是有限离散点。019–020 给参考分支的联合弱电流，不给原场穿越这个并集。它们当前均未继承前三个核验。

## 2. 一个明确的 Q 二变量 chart

定义线性坐标

$$
B=-i[t_2(y_2-\alpha)+t_3(y_3-\beta)],\qquad
\zeta=t_3(y_2-\alpha)-t_2(y_3-\beta),\qquad \rho=P(y).
$$

于是

$$
y_2=\alpha+iBt_2+\zeta t_3,\quad y_3=\beta+iBt_3-\zeta t_2,
$$

$$
x^4+x^2=1+\rho-(y_2^4+y_2^2)-(y_3^4+y_3^2).
$$

在 $P_x=4x^3+2x\ne0$ 的已选局部分支上，这给环境双全纯坐标 $(\rho,B,\zeta)$。Q 是 $\rho=0$，$\zeta=0$ 接017，$\rho$ 不改变原多项式。只在已经合法匹配的图间换坐标；不预设一个全中部单值四次根。

记

$$
N=\nabla P,\quad \chi=N\cdot N,\quad
\beta_B=-i(N_2t_2+N_3t_3),\quad
\beta_\zeta=N_2t_3-N_3t_2.
$$

链式法则给完整算子

$$
\boxed{\Delta_y+\kappa^2=
\chi\partial_\rho^2+2\beta_B\partial_\rho\partial_B
+2\beta_\zeta\partial_\rho\partial_\zeta
-\partial_B^2+\partial_\zeta^2+(\Delta P)\partial_\rho+\kappa^2.}
\tag{2.1}
$$

系数在该环境 chart 求值，$\Delta P=12\sum y_j^2+6$。这是复坐标中的双线性算子，不是正定实椭圆估计；不可由此删除混合项。

对完整零 Q 胚，解析整除给

$$
U_\sigma=\rho g_\sigma(B,\zeta)+\rho^2 a_{\sigma,2}(B,\zeta)+\cdots.
$$

$g_\sigma=(U_\sigma/P)|_Q$ 是原实际法向数据；也等于 $\partial_\rho U_\sigma|_Q$。因 $U_\sigma|_Q=0$，任意向量场 V 满足 VP=1 时，在 Q 上 $VU_\sigma=g_\sigma$。不同合规 chart 的这个数据可按实际重叠识别。

将(2.1)在 $\rho=0$ 取值：

$$
2\chi a_{\sigma,2}=-(\Delta P)g_\sigma
-2\beta_B\partial_B g_\sigma-2\beta_\zeta\partial_\zeta g_\sigma.
\tag{2.2}
$$

它解出下一个法向 jet，**没有给出 g 的闭合切向方程**。两相商、Wronskian 或零理想改写不能自动消掉这项自由数据。局部 CK 重建要求 $\chi\ne0$，与仅 $P_x\ne0$ 不同；一项是 chart 条件，一项是 PDE 非特征条件。

## 3. Hartogs 填充实际 g 的条件接口

在一个明确的 Q chart 内，用平移和缩放得到标准参数 $(z,w)$。取

$$
H=(\Delta_a\times\Delta)\cup(\Delta\times A_{b,1}),
\qquad A_{b,1}=\{b<|w|<1\},\quad 0<a,b<1.
$$

必须已经证明 $g_\sigma\in\mathcal O(H)$，来自相互匹配的原实际完整胚，且每个入口片都带同一 Q 零标签。仅有环境胚可达而没有该片的实际零迹，不能除以 P；把该处导数与人为零初值送入 CK 会重建另一场。对 $b<c<1$ 和 $|w|<c$，定义

$$
\widetilde g_\sigma(z,w)=\frac1{2\pi i}
\int_{|\eta|=c}\frac{g_\sigma(z,\eta)}{\eta-w}\,d\eta.
\tag{3.1}
$$

在 $|z|<a$ 的完整底盘，这等于原 g。全侧环的 Laurent 负系数是 z 的全纯函数，因其在 $|z|<a$ 为零而在全 z 圆盘为零。因此(3.1)与整个有关侧环匹配，得到双圆盘填充；只有环而没有完整底盘时，该结论不成立。

在紧子圆盘，实际环上上界 M 给

$$
|\widetilde g_\sigma|\le\frac{c}{c-|w|}M,
$$

并以进一步缩小的圆盘得到全切向 Cauchy 导数界。该 M 必须从实际 g 的已付紧入口得到，不能定义为未知填充解的范数。

若系数解析且 $\chi$ 在所用紧域有正的模下界，非特征解析 Cauchy 问题

$$
L\widetilde U_\sigma=0,\quad
\widetilde U_\sigma(0,B,\zeta)=0,\quad
\partial_\rho\widetilde U_\sigma(0,B,\zeta)=\widetilde g_\sigma
\tag{3.2}
$$

局部重建完整场。实际使用必须给出收敛/半径控制或准确的解析 Cauchy 定理版本，且核对其全部前件；不能只写形式递推。入口处两个 Cauchy 数据均相同，解析唯一性识别全环境胚。

标准背景：Jiří Lebl 的 *Tasty Bits of Several Complex Variables* v4.4，Theorem 2.1.4 给此类图形的 Cauchy 填充；Christian Schnell 的 D-modules 讲义 Lecture 15 给非特征解析 Cauchy 问题。见 SOURCES 的原作者来源。本节是该标准工具的短接口，**不提供本项目所需 H，也不证明其填充到达任何新中部点**。

## 4. 第一个几何计算：哪些侧环真正有原数据

对固定真实源 $v\in\Gamma_D$，设 $d_2=\alpha-v_2,d_3=\beta-v_3$，则

$$
\begin{aligned}
q_v(B,\zeta)&=(Y-v)\cdot(Y-v)\\
&=(x-v_1)^2+d_2^2+d_3^2-B^2+\zeta^2\\
&\quad+2iB(t_2d_2+t_3d_3)+2\zeta(t_3d_2-t_2d_3).
\end{aligned}
\tag{4.1}
$$

这里 x 是同一个实际选定的 Q 分支，不能当独立常数。对支撑源 A，

$$
q_A=(x-r)^2-B^2+\zeta^2,\quad
\partial_Bq_A(B_*,0)=2B_*[x'(B_*)-1]\ne0.
\tag{4.2}
$$

最后一个非零性须按017的 N2 计算核实；它并未被 review003 自动接受。若使用，则局部源零集为 $B=b_A(\zeta)$。任何包含该图像的侧环参数域都仍有原核入射；缩小图形不自动得到 source-free 环。冻结 review002/review003 已经证明这种原核入射可以存在于完整场胚内，所以应检验**全场域**，不能把核入射直接宣布成场奇性。

旧支撑管在本 chart 的条件是

$$
T_A:\quad \Re(x-r)>\sqrt{(\Re B)^2+(\Im\zeta)^2}.
$$

固定 B，假定 x 在整个填盘内为全纯分支，则

$$
\varphi_B(\zeta)=\sqrt{(\Re B)^2+(\Im\zeta)^2}-\Re x(B,\zeta)+r
\tag{4.3}
$$

是次调和函数：第一项为实线性坐标的凸函数，第二项调和。即使 $\Re B=0$，也可用分布意义或光滑凸逼近得到同一结论。若一个紧侧圈上 $\varphi_B<0$，最大值原理给填盘内仍 $\varphi_B<0$。因此仅靠旧管支付整个环，不会填出管外新点。

可执行的新测试应真正利用已接受的管外球/叶片中**已证明带零 Q 标签的部分**与其完整 g，计算一幅侧环有部分位于这些新区域、其填盘又严格超出**全部**旧已付零 Q 域的图形，或找到另一项真实源构造支付侧环。旧叶片其他 Q 根没有自动零标签。图形在旧球内的任意小放缩不算非局部进展。

还有一个直接的推进限制：若某个固定 B 切片没有已付管外零 Q 胚，所有已有入口在该切片都属于旧管，则反复只填 $\zeta$ 圆盘仍受(4.3)阻止。允许核实后倾斜或混合两个复切向坐标、采用其他实际解析圆盘族；必须重新证明全入口和四次分支合法性。单纯重复同向填盘，不会把管外进展带到旧球 B 投影之外。

若尝试用解析圆盘连续性原理，完整圆盘族、整个边界的紧包含、全胚匹配和实际极限点必须给出；“圆盘边界可以绕源”不够。若遇到拟凸屏障，应证明屏障适用于哪个实际域；表示式的 incidence cloud 不是已经确定的全场解析奇性集合。

## 5. 一个防止过宽传播引理的精确反例

取平面 $Q_0=\{z_1=0\}$，$\kappa>0$，并设完整两相

$$
V_\sigma(z)=\frac{2z_1e^{\sigma i\kappa z_3}}{z_1^2+z_2^2},\qquad \sigma\in\{+1,-1\}.
\tag{5.1}
$$

直接求导给 $(\Delta+\kappa^2)V_\sigma=0$，且 $V_-(z)=\overline{V_+(\bar z)}$。在 $Q_0$ 上 $z_2\ne0$ 处，两相均有完整环境全纯场胚，其在该邻域内的 $Q_0$ 片上的迹为零，但

$$
\partial_{z_1}V_\sigma|_{Q_0}=\frac{2e^{\sigma i\kappa z_3}}{z_2^2}
$$

在 $z_2=0$ 有极点，故此处没有全环境延拓。两个特征协向量 $(1,i,0)$、$(-1,i,0)$ 都是 null，且与法向 $N=e_1$ 的点积分别为 $1,-1$，均非 glancing；它们恰由 Dirichlet 反射交换。在每个远离除子的初始小球，也可写出完整局部 Green 表示，因此“存在一个完整局部源系统”本身不排除此例。

这只反驳“非 glancing + 非特征零壁 + 邻近完整胚 ⇒ 一律消除奇性”这样的泛引理。它不满足本项目原散射/两原壁前件，绝不是 CB 非唯一性证据。新机制必须消费原实际数据；不能借两相或反射形式直接排除这样的法向奇性。对(5.1)套 Hartogs 若推出跨极点，则其完整入口或合法图形必有未付条件，应找出该条件。

## 6. 全胚到达与物理分支仍须区别

沿实际 H 填充和 Cauchy 重建，可以产生与入口一致的带路径全胚。把多个图的投影并起来，可能遗失其继续标签。每个接缝至少需要两个 Cauchy 数据的匹配，并通过非特征解析唯一性提升为全环境匹配；涉及已有物理域的每个重叠分量都须说明身份如何传播。

若尚不能证明单值粘合，则把实际路径 $\gamma$ 和到达全胚 $U_{\gamma,\sigma}$ 保留。在一个同时有独立原物理源 germ 的远目标邻域，定义真实差

$$
R_\sigma=U_{\gamma,\sigma}-[p_\sigma-S_\sigma q_D^\sigma].
\tag{6.1}
$$

这一定义需要两边已经是完整环境场；不能只在 Q 上设值。C145 局部接触的 $-C_Eq_D\ne0$ 说明根 allocation 所漏补偿可以承重。它不能从二维投影、同壳恒等式或正负相的自动关系中消失。

019–020 中参考层的 $\bar\partial$ 缺陷和两壁差值不固定共同的 holomorphic Helmholtz 项。已给入口全胚能确定**已存在的**继续身份，却不支付未到达区域的存在性。若借参考 current 推进，应明示哪条新实际源条件约束了共同项；不把目标零值或待证辐射条件当边界输入。

## 7. 一个有限、两根平衡的消费目标

017 的实际代数曲线的无穷远点有局部展开

$$
Y(B,0)=\omega B+y_0+O(B^{-1}),\quad
\omega=(c,it_2,it_3),\quad c^4=-(t_2^4+t_3^4).
$$

因此 $\omega\cdot\omega=c^2-1\ne0$。在一个明确所选无穷远局部分支取 $\gamma^2=\omega\cdot\omega$，并取

$$
r_0(B)=\sqrt{Y(B,0)\cdot Y(B,0)}=\gamma B+O(1).
$$

在无穷远局部逆函数中，对足够大的有限实数 $L>0$ 可以取

$$
B_L=L/\gamma+O(1),\quad r_0(B_L)=L,\quad Y_L=Y(B_L,0)\in Q.
\tag{7.1}
$$

它仅是几何目标。必须从原入口沿实际同 Q 路径到达这个目标和分支；从正实 B 尾几何旋转不支付全场继续。

该目标的独立物理参考域可以直接支付：$Y_L\cdot Y_L=L^2$、$Y_L=O(L)$ 给

$$
q_v(Y_L)=L^2-2Y_L\cdot v+v\cdot v=L^2+O(L),
$$

对 $v\in\overline K$ 一致，故充分大 L 时 $\Re q_v>L^2/2$。写 $Y_L=X+iI$，则 $|X|^2-|I|^2=L^2$，所以 $|X|\ge L$，实中心在两原障碍外。虚部收缩 $X+i\lambda I$、$0\le\lambda\le1$ 中 $\Re q_v$ 只增不减；完整原源表示沿该收缩保持实正根规范，给出目标及一个完整邻域的原物理 principal germ。这识别(6.1)右侧的参考场，仍不识别尚未支付的新到达场。

对原固定紧实源，选远端参考根满足 $r_v/r_0\to1$，则一致有

$$
r_v(Y_L)=L-(\omega/\gamma)\cdot v+O(L^{-1}).
$$

两个根符号的 $e^{\sigma i\kappa r_v}/(4\pi r_v)$ 都为 $O(L^{-1})$；源求导的双层同样保留这一阶，因为 $\partial_v r_v=-(Y_L-v)/r_v=O(1)$。常数保留 $\kappa$、紧源位置及实际全迹。原 $p_\sigma=e^{\sigma i\kappa\delta\cdot Y_L}$ 不各自宣称有界，其精确乘积始终是1。

原固定 D 层因此有某些实际有限 $C_\sigma$ 满足

$$
|S_\sigma q_D^\sigma(Y_L)|\le C_\sigma/L.
$$

若(6.1)的两相到达场都在同一局部 Q 上为零，则

$$
1=p_+p_-=(S_+q_D^+-R_+)(S_-q_D^--R_-).
\tag{7.2}
$$

从完整实际传输独立证明 $|R_\sigma(Y_L)|\le\varepsilon_\sigma$ 及

$$
\boxed{(C_+/L+\varepsilon_+)(C_-/L+\varepsilon_-)<1}
\tag{7.3}
$$

便得到原对矛盾。无需整个类统一的常数，也无需无穷尾上的统一继续。但到达、全修正及(7.3)绝不是本札记已经建立的事实。

允许另外选择017正实 B 的加权预算；应同时按同一个 $r_0$ 规范化正负相，保留所有混根指数。若采用018的固定紧链强条件，必须证明最终紧支撑、源场和系数确实固定，以及完整根提升、双层、侧面、plane 和局部无穷远参数域；每个有限目标处各有一个移动小球不满足它。

## 8. 本轮可审的新增量是什么

需要真正产生下列链中的承重内容：实际 g 的新入口 → 超出旧域的完整 Q 胚连接 → 通过中部的同标签到达 → 全共同修正的新约束 → 原单位平面波矛盾。

第一幅新图形成功后应继续推进，不以重新证明(3.1)或(7.2)作为终场突破。若某段不可支付，保留完整失败计算、准确假设和唯一第一未证箭头。原源核入射不等于实际场奇性，方法失败不等于原猜想反例，正确局部定理不等于 T_QN。
