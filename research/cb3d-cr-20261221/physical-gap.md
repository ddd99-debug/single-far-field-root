# 从完整压力到精确反例还差什么

**INCOMPLETE — OPEN**

[真实三维驻点证明](review-robin/manuscript.md)和[有限路径与不取到性](review-unattained/manuscript.md)已经把两件事分开。固定正交单室外包络后，正误差总能下降。甚至可以在一件外包络上对每个有限长度找到四项同时精确减半的真路径，但同一外包络的所有合法补全均不能达到零。下面给出一条仍待完成的充分路线，以及它在哪里被已有实体反驳。

## 1　唯一入射和全域拼合

模型量纲取 $k=1,d=e_z$，入射恰为 $p=e^{iz}$。令 $M(x,y,z)=(-x,y,z)$，$B=MA$，$O=\mathrm{int}\,\overline{A\cup B}$，$E=\mathbb R^3\setminus\overline O$，$Q=B\setminus\bar A$。这里只在 [O1 的几何条件](author/cr-flow-20261221/flow-mt-order.md) 下使用
$$
 G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q,\quad
 \partial A=I\cup M\Sigma\cup\Gamma,\quad
 \partial O=\Sigma\cup M\Sigma\cup\Gamma .
$$
单条紧致连通横截缝把每张完整壁的两种符号分开。每个符号分量都到达相应连通领圈。每个空间符号域的边界由相应两面和缝构成，在边界点只有一个局部连通内侧，故没有额外分量。圆缝处局部 $u=(\rho-b+x)/\sqrt2,\ a=(\rho-b-x)/\sqrt2$，裸露负侧切线 $u=0,a>0$，埋壁切线 $a=0,u<0$。差室在 $x<0$，有正体积，反射构成另一侧。一般 X 中若有隐藏共同流体，此分解不能直接使用。

$Z$ 是同一入射作用于整个有棱外包络得到的真实总场。外域唯一性给出 $Z\circ M=Z$。法向 $\nu$ 从 $Q$ 经 $\Sigma$ 指向 $E$。取 $q=\partial_\nu Z$，$g=(\Re q,\Im q)^{\mathsf T}$。曲边估计给 $g=sG(\theta)+O_*(s^{2-1/16})$，因此为整面 $L^2$ 数据。若一实组合为零，开面上的零 Cauchy 数据令该实相在整个 $E$ 消失。固定 $z=0,\pi/2$ 分别沿横向趋于无穷，散射部衰减，两个实系数只能全零。这个线性无关性不自动给首项 $G$ 的两弧余量。

阻抗 $C=R+iH$，两实算子对称且 $H\ge c\,\mathrm{Id}$。在 $Q$ 上求
$$
 (\Delta+1)v_j=0,\quad v_j|_I=0,\quad
 \partial_\nu v_j+C\gamma v_j=g_j .
$$
以 $I$ 零迹能量空间上的双线性形式求解。加质量得到可逆主部，体积与边界的紧嵌入给 Fredholm 性。齐次解由虚部得切面零迹，再得零法导，延拓唯一。任意重共振都不妨碍此逆。对称和共轭测试分别给
$$
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad V^{\mathsf T}=V,\qquad
 \Phi=-\Im\mathrm{tr}\,V=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
$$

若 $\Phi=0$，两个室解有零迹和实法导，故均为实。$v_1+i v_2$ 与 $Z$ 在 $\Sigma$ 的值和同向法导完全一致。能量解拼合时两外法向相反，界面项抵消，缝是光滑曲线，可用横向对数截断去掉。完整物理壁 $I\cup M\Sigma$ 零迹，外域连通，散射部出射。反射该解即得 $B$ 的真解，整个 $E$ 同场。反向从全远场相同、Rellich 和 $E$ 的连通性得两个物理总场在 $E$ 相等，在两开面均零，故都等于 $Z$。将 $U_A$ 的两相限制到 $Q$，由室解唯一性即得 $\Phi=0$。没有额外源或留在真壁上的阻抗。

若将来取得合法非对称零点，选正交旋转 $P e_z=d$，物理材料为 $k^{-1}P D$，物理场为 $U_D(kP^{\mathsf T}X)$。此时入射为 $e^{ikd\cdot X}$，FF4 振幅为 $k^{-1}F_D(P^{\mathsf T}\omega)$。$J(x,y,z)=(x,-y,z)$ 也固定材料时才由 $MJ$ 得绕 $z$ 轴的半转对。这里没有得到这样的零点。

## 2　五阶起图和真实交缝

[原始展开及余项](review-edge/manuscript.md)用 $\sqrt\rho$ 共轭和完整角向算子。线性尺度变换须同时改变系数和对数的基准半径。对递推种子和径向试验起图的复算为
$$
 h_0(u)=\frac{u^3}{4b^2}-\frac{\sqrt2\,u^4}{192b^3}+
              \frac{u^5}{120b^2}+O(u^6),
\quad P_5(v)=v+v^2+\frac{11v^3}6+\frac{95v^4}{24}
                          +\left(\frac{b^2}{15}+\frac{1189}{120}\right)v^5 .
$$
(4) 的半径正，六阶有真实角变化。反射奇部在 $v>0$ 严格正，径向球的顺序给完整双壁和唯一单室。$4.20097990<b<4.20097993$，两极差在 $(7.04028048,7.04028052)$ 内。$W_{\max}>\pi$，逆缺口 $1<(1-\pi^2/W_{\max}^2)^{-1}<1.24888006$，HT 近临界估计没有给出可在这里调用的阈值。见[有理数输出](replay/edge-poles.txt)。没有从圆柱取用谱位。

同一归一化下 $T_2=T_6=0$，首个可能的障碍为
$$
 T_{10}=T_{10}^{(0)}-\frac4{105b^2}c_6 ,
$$
这里 $T_{10}^{(0)}$ 依赖实际低阶数据。对应加权场项为 $(4/\pi)T_{10}r^{10}\cos(10\varphi)\log r$，压力项为 $(40/\pi)T_{10}s^9\log s$。没有算出试验起图 (4) 的实际 $c_6$ 或证明其 $T_{10}$ 非零。[O6–O9](review-outer/manuscript.md)另在有限的非旋转实体上控制实际外场响应，保留完整二重谱、两弧独立性及可逆压力配对，并检出非零十阶项。固定这种外包络后，任何合法埋面都不能使两张光滑壁的外解带有这个不可去对数。统一正下界另需 [L 的先验](review-edge/manuscript.md)。后来的 U、FA 重新选择外包络并求解真实 $Z$，逐阶消除全部对数。

## 3　真实曲边上的四幂下降

取题令 (5) 的四个幂、相位、压力配对以及固定截断，令
$$
 0<\epsilon\le\left[4\left(1+\sum_{p=3,4}\|a_p\|_2\|g_{i(p)}\|_2\right)\right]^{-1}.
$$
秩二项范数不超过两个因子范数之积的两倍，故 $H\ge\mathrm{Id}/2$。固定外包络，只动埋面。$h$ 按差室外法向记，支撑每次离缝有正距。令 $b_j=\partial_{\nu_Q}v_j|_I$。拉回恒等于切面附近的恒等映射，双线性转置消去两个解的变化后只余
$$
 DV_{ij}[h]=\int_I h b_i b_j,\qquad
 D\Phi[h]=-\int_I h\,\Im(b^{\mathsf T} b).
$$
不对第二因子取共轭。移动外露面时这条式子不足。

令 $\lambda_p=1+\alpha_p$，$W_p=\epsilon\zeta_p V_{i(p),:}^{\mathsf T}$。平楔两法向为 $-r^{-1}\partial_\varphi,+r^{-1}\partial_\varphi$。取
$$
 P_p=-\frac{r^{\lambda_p}\sin[\lambda_p(\pi/2-\varphi)]}
                    {\lambda_p\cos(\lambda_p\pi/2)},\qquad
 c_p=\sec(\lambda_p\pi/2)<0.
$$
这给出下侧通量 $-s^{\alpha_p}$ 和上侧通量 $c_p y^{\alpha_p}$。实际曲边中先证明切向和缩放导数可控的条带展开，再用壁面度量的 Taylor 项迭代。[R3–R7](review-robin/manuscript.md) 得
$$
 b=b_0+\sum c_pW_p y^{\alpha_p}+y b_1+
         \sum d_p W_p y^{1+\alpha_p}+O_*(y^{2-\delta}),\qquad
 b_0=-B,\quad b_1=D+d_0 B .
$$
$D=G-\epsilon\sum\zeta_pG_{i(p)}\int_\Sigma a_p\gamma v$。$d_p,d_0$ 含曲率及 Robin 反馈，并保留了角项。十个和次乘 128 为 $68,69,70,72,73,76,78,79,82,88$。无一与低阶冲突。四种带相位行的交叉积恢复 $V V^{\mathsf T}$ 的两个实分量。正驻点会给 $V^2=0$，故迹为零，与正值矛盾。没有使用复对称幂零矩阵必为零的错误命题。代数只需相应正则实数据，指定纯波的作用在于外包络压力、独立性、拼合和物理实例。

R965、R966 讨论分离的闭壁。本轮要处理与压力载荷相邻的混合边界、真实弯曲棱边的非整数幂、交叉系数的定量分离和同一原入射的反向拼合。一次实法速已足以排除正驻点。

## 4　一步的费用与可重复性

令 $\mathfrak s_m$ 为 $C^m$ 单位实法速能取得的下降斜率上确界。用 $h=\pm c_m r^m\psi_e(y/r)l(\theta)/J_I$，以 $J_I$ 精确除掉面积元，在 $[r,2r]$ 上消去其余低次。R9 的主系数前有 $r^{m+1+e}$。$\|V^2\|_2\ge|\mathrm{tr}V|^2/4\ge\Phi^2/4$。取 $D_0=2-\delta,E_0=88/128$，小误差下 $r=c'\Phi^{2/(D_0-E_0)}$，R10 给出 $\mathfrak s_m\gtrsim\Phi^2r^{m+1+E_0}$。在紧光滑族上继续提阶，R13 对任意固定 $\eta>0$ 得
$$
 \mathfrak s_m\gtrsim_{m,\eta}\Phi^{2+\eta},\qquad
 \mathfrak s_m\gtrsim_{m,\eta}\|V\|_2^{1+\eta}
                 \quad\text{在首项有统一双弧张成余量时}.
$$
[RX、RZ](review-price-02/manuscript.md) 的实际序列能让 $\|V\|/\sqrt\Phi\to0$，不可改写第二个下界的右侧为相应的迹范数幂。

在 [R13 之后的参考图估计](review-robin/manuscript.md) 中，取 $N=\|a(0)^{-1}\|$，$D_i$ 控制拉回形式对 $C^1$ 图的前两次导数，$L$ 控制图的延拓，$S=\sum\|\ell_j\|_{X^*}^2$。在拓扑安全范围内另取 $R_*<\min(1/(4L),1/(2ND_1))$。可用
$$
 L_1=1+S(2N)^2D_1,\qquad
 L_2=1+S[2(2N)^3D_1^2+(2N)^2D_2].
$$
若 $\|h\|_{C^1}\le1$，$u=-D\Phi(w)[h]>0$，则
$$
 t=\tfrac12\min\{R_*-\|w\|_{C^1},u/L_2,\Phi(w)/(2L_1)\},\quad
 0<\Phi(w)-L_1t\le\Phi(w+th)\le\Phi(w)-3ut/4 .
$$
例如从 (4) 的合法材料出发，若其失配为正即可用此式。要无条件得到正起点可用 O9 的非零对数实体。第二步在更新后的室上重新解 $v$ 并计算 $b,V,u,t$。由此可以做任意多个有限严格下降，不能保证每次减半或 (9) 的费用。下一节的精确减半有独立的实体构造。

## 5　同一外包络上的物理构造和反证

[U2–U12、FA2–FA7、FBX](review-unattained/manuscript.md) 的实体从小圆缝 $b>0$、相距充分远的半径 12 参考端球出发。半径是参考构造参数，最终外面不含原封不动的旋转开片。先用局部比较室和实际外域同时校准正臂，保持五阶起算条件，消去所有阶外角对数。用固定实矩阵归一后首系数接近 $(1,\cos\theta)$，有两个独立方向，矩阵不作用于物理入射。FBX 选 V 项，不向正臂插入 Y 项。其开面解析而通过缝的联合解析性失败。

再从第一 Dirichlet 层级高于 3 的薄比较层、负端球中独立调谱的内部储室、有限传递孔道与埋面局部控制构成实际差室。实际材料有完整光滑连通壁，两自身外域连通，交圈外严格有序，无隐藏分量，对称差体积有统一正下界。窗口、屏和通路由有限成员实现，按三个对称矩阵元重新调谱，得到
$$
 \lambda_1<1=\lambda_2=\lambda_3<\lambda_4
$$
及统一邻隙。两模均为 $J$ 偶，未借用 MT 的三重谱。$N$ 是整组两模的外法导行对，取
$$
 X_1=\Phi,\quad X_2=\min_{D\in\mathbb R^{2\times2}}\|ND-g\|_2^2,\quad
 X_3=\|U_A|_\Sigma\|_2^2,\quad X_4=\|F_A-F_{MA}\|_{L^2(S^2)}^2 .
$$
同一 $O,Z,g,C$ 在选择步数和精度之前固定。对每个有限 $n$ 有合法路径，满足 $X_l=p_l s^2$，$p_l>0$，$s_*2^{-n/2}\le s\le s_*$。从 $s$ 到 $s/\sqrt2$ 时四项精确减半。FA 可固定 $s_*$ 和速率，有限观察列表的选取顺序见 FA1。对每个预定有限阶，局部图的速度和相对锚点位移可要求任意小，剩余图长至多为速度容限乘 $\sqrt{\Phi/p_1}$。每个参数有完整模态对与真实压力整圈全阶相等。

FBX 没有预置额外非零传感器。真实外域解可跨过开面到达负臂附近，第一实相在窄角内的正则零图唯一。若第二相在该图的某开片同时为零，解析延拓和 N 章的单值性论证会强迫正臂穿缝解析。LS 和 FT 对实际选取的正臂给出矛盾。故即使放开谱位和埋面，该外包络也无合法单室匹配。在 WC 的共同局部图条件下，三个误差各自满足 $e\ge c_\gamma(2+\|w\|_{L^2(V\cap Q)})^{-\gamma}$，对每个 $\gamma>0$ 成立。对应的场依次是 $v_1+i v_2$、全模态最佳拟合与 $U_A$。故误差趋于零时局部质量超过倒误差的每个固定幂。第四项单独不在 WC 中。

[JA 和 KA](review-actual-string/manuscript.md) 是另一组获审量词。真单体场 $j^\infty_\Gamma U_A=j^\infty_\Gamma Z$ 与同一实体的完整二重模态压力对整圈全阶一致，可再加任意固定有限个开面点的模态压力有限阶读数，四损失在 $2^{-n/2}\le s\le1$ 满足同型精确等式。这里 $p_l$ 可随路径变。KA 并未证明整面一致。JA 的 $U_A$ 也区别于 RA 中交集障碍物的真外场 $Y$。把 FBX 的额外选择与 KA 并用的论证只列在作者稿 DB8。

## 6　第一条尚未获得的路径公式

固定一件**尚未被排除的**真实外包络、固定 $C$、固定 HR1 安全图册和充分小的正起点。整个参考壁的实法图 $h$ 在 $M\Sigma$ 上为零，保留正的 $C^1$ 安全裕量及 $C^2$ 界。在实 Hilbert 空间中令
$$
 T(h)=(H^{1/2}\gamma v_1,H^{1/2}\gamma v_2),\qquad
 \tau=\|T(h)\|_2=\sqrt{\Phi(h)} .
$$
在每次更新的实际室上选 [HF1](review-motion-02/manuscript.md) 的实控制阵列 $\mathcal X$。支撑在互不相交的小盘内，半径 $r_i\ge\Lambda^{-1}$，内部固定比例盘上有振幅余量，$m$ 阶导数按 $r_i^{-m}$ 控制。通常 $B=\Lambda$，距缝不超过 $R$ 时可按 (HF.3) 取 $\min(\Lambda,\log(2+\Lambda)+R\Lambda\log(2+R\Lambda))$。要求
$$
 0\le\beta<1,\quad 0<\eta<\min(1/2,1-\beta),\quad
 C_1B\le\eta|\log\tau|,\quad
 \Lambda\le\Lambda_{\max}(\tau),\quad\log\Lambda_{\max}=o(|\log\tau|).
$$
令 $D=DT(h)|_{\mathcal X}$，$P$ 是到其像的实正交投影。**缺失的是**存在这样的同一起点和固定常数，使每个更新后的正值状态都有合规阵列满足
$$
 \boxed{\quad \rho=\frac{\|P T(h)\|_2}{\tau}\ge c_*\,\tau^\beta,\qquad c_*>0 .\quad} \tag{HF.21}
$$
一个方向上的最小响应、有限控制的满秩、任意步数的不同路径均不给此投影。已证的是 $D$ 在上述阵列上有下界 $c\tau^\eta$，可取 $D\xi=-P T(h)$。实际回算余项不超过 $C\Lambda^2\rho^2\tau^{2-2\eta}$，故
$$
 \Phi(h+\xi)\le (1-\rho^2/2)\Phi(h),\qquad
 \|\xi\|_{C^m}\le C_m\Lambda^m \rho\tau^{1-\eta}.
$$
在 $a/2<\tau\le a$ 的一层有 $\sum\rho^2\le8$。若补上框中公式，每层有限，$\sum\rho\lesssim a^{-\beta}$，该层各阶开销至多 $C_m a^{1-\eta-\beta}\sup_{a/2<t\le a}\Lambda_{\max}(t)^m$。逐层可和，小起点使低阶总开销低于安全裕量。HR7 给出全阶拼接、嵌入、体积、连通和真实误差极限。由第 1 节回到精确反例。FBX 上这种无限路径必然失败，不能拿被排除实体充当这个起点。

若允许改变外包络，$Z,q,dS$、距离幂和 $C$ 都必须重算。见 [MV、IJ](review-inserted/manuscript.md)、[固定剖面](review-odd/manuscript.md)、[对角反查](review-gaussian/manuscript.md)和[定义补页](author/cr-20261221/scope-repair.md)。没有把跨外包络的损失直接累加。任何这类路线仍须在一个最终实体上通过第 1 节的整面检验。原来的 (M) 也只是一条充分标准。
