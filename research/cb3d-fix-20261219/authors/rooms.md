# 三腔中心的有限孔宽与实际失谐形变

**作者核查材料。** 本文给正孔宽下真实三腔响应的估计，尤其核对实壁形变与主模、补空间的相互作用。它不单独报告任何独审结论，不断言所有剩余实迹可控。记号中 $K$ 是开孔前的内缩实体，$\Gamma=\partial K$。若须另有严格外包的中间壁，可用法距 $\delta/2$ 的内缩体代替它作外传递，开孔和调谐仍以 $\Gamma$ 为准。

## 1. 参考材料给出的迹

按本轮选形令 $k=1,d=e_3$，$\Sigma$ 是 $r=8+\eta\omega_1\omega_2\omega_3$。本节假设取了正小 $\eta$，物理压力 $q_0$ 无零点，且真实场 $U_*=U_{B_0}$ 已延拓通过 $\Sigma$ 至统一领圈。这两项由参考体一侧检验。三个球心分别为 $(4\cos(2\pi j/3),4\sin(2\pi j/3),0)$。两两距离 $4\sqrt3>2\pi$，最大径向距离 $4+\pi<8$，故 $\eta$ 和内缩距离 $\delta$ 足够小时仍有余量。取 $K$ 为 $\Sigma$ 内缩 $\delta$ 的有界内侧。取实测管 $\mathcal T=\{y+t\nu_0(y):|t|\le a\}$，其中 $0<a<\delta/2$。必要时先固定更宽但仍在 $G_K$ 中的管，以便控制导数。

$\Re q_0,\Im q_0$ 作为实函数线性无关。否则某个实投影的零 Cauchy 数据给出该投影在整个外域为零，与轴上单位平面加衰减项矛盾。选两点使相应二阶实行列式非零。$\tau_*=U_*|_\Gamma$ 在内缩的这两点是 $-\delta q_0+O(\delta^2)$，故两实分量仍独立。又

$$
 U_*=U_K+P_K^+\tau_*,\qquad
 0=\Im\int_\Gamma\overline{\tau_*}\,q_K\,dS+
 b\|\mathcal B\tau_*\|^2,\qquad b=1/(16\pi^2).
$$

这里 $U_K$ 是同一个纯平面实验，$P_K^+$ 是外域出射 Dirichlet 解，$\mathcal B$ 为其 FF4 远场。第一式用外域唯一性。第二式由 $\Gamma,\Sigma$ 间的虚通量和 $\Sigma$ 零迹得到，法导取 $K$ 的外法向。写 $\Lambda^+=R+iI$，出射通量给 $I=b\mathcal B^*\mathcal B$。伴随和复共轭都把外法向出射映射变成入射映射，故 $R,I$ 为实对称。点质量也可送入 Poisson 解，在任意离 $\Gamma$ 正远的紧集上用光滑核定义，远场核为 $q_K(y,-\omega)$。分布 Dirichlet 迹与外域唯一性、Rellich 引理给出 $\mathcal B$ 对有限测度的单射性。

## 2. 实体几何和零阶调谐

原文编号为冻结提交的 R1029、R1030、R1040。R1030、R1040 的单稿分别是完整审稿 D0524、D1099 的前缀。后两份合稿的 SHA-256 分别与运行 20261203T100629Z_37e5a30b4758 及 20261203T103457Z_f502131b258b 的 binding.json 中 proof_sha256 相同，verification.json 的哈希也分别一致。R1034 是第一份的文件回执，R1046 是第二份的绑定。近场见原记录 71-WS1，有限参数联合度见 72-FQC3。下面保留用到的构造和逻辑前件。

取三次单位根 $\omega_i$，取光滑实 $h>1+\|\tau_*\|_\infty$ 不在 $\Re\tau_*,\Im\tau_*$ 的张成中。令 $w_i=h+(2/3)\Re(\bar\omega_i\tau_*)$，$c_i=\int_\Gamma w_i$，$z_i=c_i\omega_i$，$\rho_i=w_i\,dS/c_i$。则 $\sum z_i\rho_i=\tau_*dS$，$\rho_i$ 实线性无关且为正概率。记 $g_{\rho,i}=\int q_K\,d\rho_i$，$G_{\rho,ij}=b\langle\mathcal B\rho_i,\mathcal B\rho_j\rangle$，内积第二槽线性。$G_\rho>0$，虚通量给 $\Im[z^*(g_\rho+iG_\rho z)]=0$。故存在实对称 $T_0$ 使 $T_0 z=g_\rho+iG_\rho z$，因为在 $\Re z,\Im z$ 上指定的两个像恰满足对称性，可以补齐正交方向。$n_i=1/c_i$，$T=T_0-Lnn^t$ 对 $z$ 作用不变。

各 $\rho_i$ 用有限个互异点的正概率逼近，三组互不相交。再为三对腔各选独立的近邻小区，每对在区内分设两个质量同为 $\beta$ 的点，原份额乘 $1-2\beta$。在这些小区内只改变三对距离。$R$ 的非对角核在近距离有正的三次逆幂主项，这是外法向符号 $-|\xi|_g$ 的核，低阶项为二次逆幂量级。各实交互 $-\int R\,d\nu_i d\nu_j$ 中仅该对的新点贡献可趋于 $-\infty$，其余项对三距离一致有界。先选 $L$ 足够大，再选正小距离下限，使各自两相对面上的差异号。盒上连续度给出一组正距离，故最终有限点概率 $\nu_i$ 满足

$$
 -\int R\,d\nu_i d\nu_j=T_{ij}\quad(i\ne j).
$$

下文固定此阵列，特别固定最小点距 $d_{\rm arr}>0$。点阵估计可以依赖此距离。记 $\gamma=\lambda_{\min}(G_\nu)>0$，细化阵列时 $\gamma$ 可保持在 $\lambda_{\min}(G_\rho)/2$ 以上。令 $Z_\nu=(T-iG_\nu)^{-1}g_\nu$。由实对称性，

$$
 |Z_\nu-z|\le\gamma^{-1}(|g_\nu-g_\rho|+\|G_\nu-G_\rho\|\,|z|).
$$

该尺度不含 $L$ 的放大。对每个预定 $\ell$，$U_K+\sum_i Z_{\nu,i}P_K^+\nu_i$ 在 $\mathcal T$ 的 $C^\ell$ 范数中可逼近 $U_*$。这是离壁正远时紧族光滑核的估计，不从远场误差反推。

在 $K$ 内将每个半径 $\pi$ 的球用若干条互不交叉的细通道接到本组点，球壁预留一个不接通道的开片。三维中可在去球走廊内取有限条两端法向、互不相交的嵌入弧。三球与弧的有限集合先固定，再取孔宽。各腔相对宽度 $u_{ij}$ 在闭单纯形，孔宽 $\varepsilon u_{ij}$，零宽者省去。管端作圆滑外翻，开孔包含真空隙，唇缘与 $\Gamma$ 无穷阶切合。球端作包含开球的平滑并。各球允许独立小半径偏置，用内部流连同管根移动。有限正宽时，剩余开材料可沿管外侧连通套领绕行。每个球壁至少一管与外壁接合，穿孔曲面与管侧环面片组成单一完整嵌入单侧光滑壁。所有内腔也均与外流体连通。三腔在 $K$ 内互不连通。这里不施加最终整体内移。

令 $V_i\subset H^1(K)$ 为在第 $i$ 腔及其管道以外几乎处处为零的函数空间，$\gamma_0$ 表示壁迹。取实型 $a_i=\int|\nabla v|^2-\langle\gamma_0 v,R\gamma_0 v\rangle$。负的调和外 DtN 非负，零阶差加迹紧性给固定的 Gårding 界。孔宽缩小时，任意有界能量序列的弱极限支于极限球，外迹强趋零，弱下半连续和极限球内紧支测试给前两级谱收敛。该论证对偏置与宽度份额的紧集一致。即便在固定小 $\varepsilon$ 的单纯形面，消失管道仅留下零体积弧，存活管道可按趋于恒等的微分同胚搬动，新增挖空只扩大允许空间，故前两级及简单基态绝对迹份额连续。

记第一实归一模为 $\phi_i$，第一值 $\lambda_i$，$m_i=\|\gamma_0\phi_i\|_1$。任意仍开一孔的构形都有 $m_i>0$，否则该开孔零 Cauchy 数据迫使基态为零。球的第二值有固定正隙，故小孔下 $\lambda_{2i}>1+c$。对准每一预定的正份额与失谐 $T_{ii}$，以绝对迹份额差及 $\lambda_i-1-T_{ii}m_i^2$ 联立。份额在缺口面取零，球半径两端失谐异号，因为 $m_i\to0$ 一致。与居中单纯形坐标和反向半径坐标直线同伦无边界零，得正孔宽实解。第一模因此满足

$$
  \lambda_i-1=T_{ii}m_i^2 .
$$

取定向 $\langle|\phi_i|,\phi_i\rangle\ge0$，令 $\sigma_i=\gamma_0\phi_i\,dS/m_i$。孔总面积记 $A_{\rm op}$，最大孔直径记 $D_{\rm op}$。绝对值取代实模的能量增加至多 $C m_i^2$，因为正负部的交叉核下界为 $-C$，先截断分离的正负部再取 $H^{1/2}$ 极限。谱隙与 Gårding 界使 $|\phi_i|$ 的正交余项 $H^1$ 范数为 $O(m_i)$。限制在负迹处可得负质量至多 $C\sqrt{A_{\rm op}}m_i$。因此对任一光滑 $f$，

$$
 \left|\int f\,d(\sigma_i-\nu_i)\right|
 \le C\|f\|_{C^1(\Gamma)}(\sqrt{A_{\rm op}}+D_{\rm op}),
 \qquad \|\sigma_i\|_{\rm TV}=1,\qquad m_i\le C\sqrt{A_{\rm op}} .
 \tag{A}
$$

这里 $\nu_i$ 份额用绝对质量调谐，口心按各固定点取。后文 $\alpha=\sqrt{A_{\rm op}}+D_{\rm op}$。所有充分小的 $\varepsilon>0$ 均有上述选取，毋需随观测阶数缩孔。

## 3. 正孔宽上的三个真实形变及全部补空间

以下在上一节已调好的正孔宽上工作。$s=(s_1,s_2,s_3)$ 是新的无量纲调节坐标。设 $V=\bigoplus_i V_i$ 取复化，$W\subset V$ 是逐腔 $L^2$ 正交于各自 $\phi_i$ 的补空间，用 $H^1(K)$ 范数。固定坐标分解为

$$
 w=\sum_i \xi_i \phi_i/m_i+v,\qquad v\in W .
$$

真实内腔场在材料中零延拓。其变分式以 $u$ 为检验，左边为

$$
 \mathfrak a_0(u,w)=
 \int_K(\nabla\bar u\cdot\nabla w-\bar u w)
 -\langle\gamma_0u,(R+iI)\gamma_0w\rangle ,
$$

右边为 $\langle\gamma_0u,q_K\rangle$。这是横跨 $\Gamma$ 用同一法向配平法导，壁上其余区域检验迹为零。内外粘接在开孔处给弱 Helmholtz 方程，管缘居于材料壁，无附加源。外域为 $U_K+P_K^+\gamma_0w$。实际出射解满足此式，故只需对所得块方程给逆界。

### 3.1 内部实速度及幅度

选取实光滑向量场 $X_i$，支于 $K$ 内第 $i$ 个球远离管根的预留开片附近，三支撑互不相交。取其在极限球边界的球外法向分量非负，不恒为零。记

$$
 D_i=\int_K\!\left\{
 (\operatorname{div}X_i)(|\nabla\phi_i|^2-\phi_i^2)
 -2\nabla\phi_i\cdot(DX_i)\nabla\phi_i
 \right\}.
$$

$\phi_i$ 在 $H^1(K)$ 中强趋于球的零延拓第一模 $\Phi_i$。确实，弱极限由上面的谱收敛及归一化确定，能量中负调和外 DtN 项非负，零阶差趋零，故梯度范数的上极限不超过极限球的第一能量，遂强收敛。偏置趋零是由 $\lambda_i-1=T_{ii}m_i^2\to0$ 和球半径的严格谱单调性给出的。将极限体积分写成

$$
 \int_{Q_i}\operatorname{div}\big[
 X_i(|\nabla\Phi_i|^2-\Phi_i^2)
 -2(X_i\cdot\nabla\Phi_i)\nabla\Phi_i\big]
 =-\int_{\partial Q_i} (X_i\cdot n_i^{\rm room})|\partial_{n_i^{\rm room}}\Phi_i|^2<0 ,
$$

其中 $Q_i$ 是极限球，$n_i^{\rm room}$ 从流体球指向材料。故固定阵列后，所有充分小正孔宽均有 $|D_i|$ 一致离零。用**当前真模的体积分**归一化

$$
 \Psi_s(x)=x+\sum_i (m_i^2/D_i)s_i X_i(x).
$$

对于任意先定的有限 $S$，$|s_i|\le S$ 上取孔宽充分小，$\|D\Psi_s-\mathrm{Id}\|_\infty<1/2$。故有真光滑环境微分同胚，孔口及外壁 $K$ 完全不动，球端局部壁实位移为 $O(m_i^2 S)$，不必用一条穿越窄管的统一法向图。形导数的材料法向取实际 $\nu_{A_s}$，即壁法移速度为 $\partial_{s_i}\Psi_s\cdot(\nu_{A_s}\circ\Psi_s)$。该法向在球端与球流体法向相反。

### 3.2 拉回后的块估计

把变动腔拉回原始 $V$，保留原固定 $\phi_i/m_i,W$。体积分的梯度系数变为 $\det D\Psi_s(D\Psi_s)^{-1}(D\Psi_s)^{-t}$，质量系数为 $\det D\Psi_s$，外部项和入射右端都不变。无需对球调谐根、绝对值迹或 $m_i$ 关于参数求导。以主模检验、补空间检验分别记系统

$$
 M(s)\xi+B(s)v=f,\qquad C(s)\xi+H(s)v=l.
$$

$M$ 为 $3\times3$ 复矩阵，$B:W\to\mathbb C^3$，$C:\mathbb C^3\to W^*$，$H:W\to W^*$，$W^*$ 用检验反线性泛函。$B,C$ 两向各自估计，不用 Hermitian 自伴。设 $G_\sigma$ 用 $\sigma_i$ 如上定义，$\|\,\cdot\,\|_{[2]}$ 表示在盒上所有 $s$ 偏导至二阶的最大算子范数，则

$$
\begin{aligned}
 M(0)_{ii}&=T_{ii}-i(G_\sigma)_{ii},\\
 M(0)_{ij}&=-\int R\,d\sigma_i d\sigma_j-i(G_\sigma)_{ij}\quad(i\ne j),\\
 f_i&=\int q_K\,d\sigma_i,\qquad
 \|l\|\le C\sqrt{A_{\rm op}},\\
 \|M(0)-(T-iG_\nu)\|+|f-g_\nu|&\le C_{\rm arr}\alpha,\\
 \|B(0)\|+\|C(0)\|&\le C_{\rm arr}\sqrt{A_{\rm op}}.
\end{aligned}
\tag{B}
$$

这是 (A) 在固定相隔的支撑邻域上作用于 $R$，以及在整壁作用于光滑 $I$ 核和载荷。$W$ 上的每一个迹均有 $L^1$ 界 $C\sqrt{A_{\rm op}}\|v\|_{H^1}$。同腔实型的主补项由正交性恰为零。不同腔实交互与全部辐射交互在 $W$ 上至多 $C_{\rm arr}A_{\rm op}$。去掉这些交互的对角实型由第二级谱隙和固定 Gårding 不等式在 $W$ 上至少为 $c_W\|v\|_{H^1}^2$，其中 $c_W>0$。

拉回体积分在第 $i$ 个支撑上对 $s_i$ 一阶导数的 $H^1$ 型范数为 $O_S(m_i^2)$，二阶导数为 $O_S(m_i^4)$，不同参数的混合导数为零。这来自矩阵逆在 $\|D\Psi_s-\mathrm{Id}\|<1/2$ 区域的有界二阶导数和行列式公式。置 $m_{\max}=\max m_i$，由两侧显式基缩放，得

$$
\begin{aligned}
  \|M(s)-M(0)-\operatorname{diag}s\|_{[2]} &\le C_{{\rm arr},S}m_{\max}^2,\\
  \|B(s)-B(0)\|_{[2]}+\|C(s)-C(0)\|_{[2]}&\le C_{{\rm arr},S}m_{\max},\\
  \|H(s)-H(0)\|_{[2]}&\le C_{{\rm arr},S}m_{\max}^2 .
\end{aligned}
\tag{C}
$$

第一式中实际中心导数 $M'_{ii}(0)=1$，因为逐腔形式变化为 $(m_i^2/D_i)D_i$，再除以 $m_i^2$。其余三式中的分母只出现在形变所属的同一腔，因此不含 $m_i/m_j$，允许不同腔传输率相差任意倍。取 $C_{{\rm arr},S}(A_{\rm op}+m_{\max}^2)<c_W/2$（常数并入 (B) 中的交互），则 $\|H(s)^{-1}\|\le2/c_W$。由逆的导数公式，$H(s)^{-1}$ 的一阶和二阶导数均为 $O_{{\rm arr},S}(m_{\max}^2)$。

### 3.3 整个正孔盒上的真实传递

写 $D(s)=T+\operatorname{diag}s-iG_\nu$，$D_{\rm eff}(s)=M(s)-B(s)H(s)^{-1}C(s)$，$f_{\rm eff}(s)=f-B(s)H(s)^{-1}l$。上式及 $m_{\max}\le C\sqrt{A_{\rm op}}$ 给出

$$
 \|D_{\rm eff}-D\|_{[2]}+\|f_{\rm eff}-g_\nu\|_{[2]}
 \le C_{{\rm arr},S}\alpha .
\tag{D}
$$

在 (D) 中，补空间消元的两项连同一、二阶导数均为 $O_{{\rm arr},S}(A_{\rm op})$。实 $s$ 下 $|\Im a^*D(s)a|\ge\gamma|a|^2$。将 (D) 的界选到小于 $\gamma/2$，则真三阶矩阵逆至多 $2/\gamma$。记 $Z(s)=D(s)^{-1}g_\nu$。对 $D_{\rm eff}(\xi-Z)=(f_{\rm eff}-g_\nu)-(D_{\rm eff}-D)Z$ 逐次求导得

$$
 \|\xi-Z\|_{[2]}\le C_{{\rm arr},S,\gamma}\alpha,\qquad
 \|v\|_{[2];H^1(K)}\le C_{{\rm arr},S,\gamma}\sqrt{A_{\rm op}} .
$$

特别有 $\partial_{s_i} Z=-D(s)^{-1}e_i Z_i$。若只需一阶误差，三个贡献可以分开为

$$
 \|\partial_i\xi-\partial_iZ\|\le
 (2/\gamma)\big(
 \|\partial_i f_{\rm eff}\|+
 \|\partial_iD_{\rm eff}-E_{ii}\|\,|\xi|+
 |\xi-Z|+\|D_{\rm eff}-D\|\,\|\partial_i Z\|\big),
$$

其中 $E_{ii}=e_i e_i^t$。这直接由微分系统相减得到，前两项的系数均为 $O_{{\rm arr},S}(A_{\rm op})$，后两项含原始阵列的近似误差。逐次对固定管上的 Poisson 核用 (A)，得

$$
 \left\|\, U_{A_s}-U_K-\sum_i Z_i(s)P_K^+\nu_i\,\right\|_{[2];C^\ell(\mathcal T)}
 \le C_{{\rm arr},S,\gamma,\mathcal T,\ell}\alpha .
\tag{E}
$$

这里 $A_s=\Psi_s(A_0)$ 始终是同一有效入射下的真实材料。$P_K^+\nu_i$ 是传递估计中的核函数，成品场不加入点源。$\partial_i U_{A_s}$ 在管上为实际出射形导数，因为边界拉回在材料壁恒为零，固定空间点的迹导数是负的材料法导乘实法移。$\Psi_s$ 在整个测量管附近恒等。外域出射性可在更大的固定外球写精确出射条件后求导。由此与直接的物理形导算子一致。

## 4. 固定选取顺序和可测代价

先选 $K,\Sigma,\mathcal T$，再定管内对 $U_*$ 的 $C^\ell$ 容许误差 $\kappa$，可取 $\ell\ge4$。先使固定阵列的零参数虚拟场与 $U_*$ 之差小于 $\kappa/3$。以 $P_\nu c=\sum_i c_iP_K^+\nu_i$ 记从 $\mathbb C^3$ 到管内 $C^\ell$ 的实空间算子，取 $S>0$ 使

$$
 \|P_\nu\|\, |g_\nu|\,\gamma^{-2} S < \kappa/3.
$$

因为 $Z(s)-Z(0)=-D(s)^{-1}\operatorname{diag}(s)Z(0)$，该条件对整个盒有效。再取一次正 $\varepsilon$ 使 (B)–(E) 的小量条件和 (E) 右侧小于 $\kappa/3$ 全部满足。所有常数先在固定阵列、$S$、$K$ 和管上确定。存在性来自 $\alpha\to0$，没有给实际小孔宽度的数值认证。最后冻结所有正管径、球壁、孔口和 $m_i,D_i$，以后不得随观测加密更改。

取 $\kappa$ 足够小，真实管测场满足题设 (1)–(2)。记 $\mathcal R(U)$ 为随动图去常数实迹，$L_{U}$ 为其导数。$U_*$ 在 $\Sigma$ 零迹且压力非零，图隐函数公式及链式法则在上述小管球给 $\mathcal R$ 的一阶导数界、二阶导数界，常数仅用 $\kappa$、$C^\ell$ 界、图正交横截下界和固定相位的光滑界。记 $V_s=U_K+P_\nu Z(s)$，$Y$ 用题设实空间。则任意 $\|\lambda\|_Y=1$ 均有

$$
 \left|\sum_i S|\langle\lambda,\partial_i\mathcal R(U_{A_s})\rangle|
       - S\sum_i|\langle\lambda,L_{V_s}P_\nu(-D(s)^{-1}e_i Z_i(s))\rangle|\right|
 \le C S\alpha .
\tag{F}
$$

由 (E) 与一阶导数的局部 Lipschitz 界逐列相减即得。仅考虑这三个形变时，题设 (7) 的误差项与 $\mathcal R(V_s)-D_s(\mathcal R(V_s))s$ 的 $Y$ 范数差至多 $C(1+S)\alpha$，因为零阶和三个一阶差都已控制。正交截断不增加这些常数。由 (E) 二阶界也得 $\|\mathcal R(U_{A_s})-\mathcal R(U_{A_0})-D_s(\mathcal R(U_{A_s}))s\|\le C'|s|^2$。这些误差在已冻结正几何上不随截断阶数消失。若 $\lambda$ 同时消去三条模型列，则 (F) 只给真实三项支持函数的上界 $CS\alpha$，不提供正下界。更不保证这种 $\lambda$ 是实际极小残差。

## 5. 固定正宽上对孔口份额的附加检查

这项检查不改变第 3 节中冻结的基，也不对某个拓扑度根假设可微反选。固定开孔中心、连接路径和 $\varepsilon$ 的公共尺度，在单纯形参数及球偏置上考虑第 2 节实模。令 $\widetilde m_i=\int\gamma_0\phi_i$，以 $P_{ij}=\int_{D_{ij}}\gamma_0\phi_i/\widetilde m_i$ 为有符号份额，$D_{ij}$ 是互不交叠的固定孔邻域。由负质量估计 $\widetilde m_i/m_i=1+O(\sqrt{A_{\rm op}})>0$，对整个单纯形及球偏置紧区一致。变号定向不影响 $P_{ij}$。调谐方程用

$$
 P_i=p_i,\qquad
 (\lambda_i-1)/\widetilde m_i^2=t_i.
$$

任取份额目标在开单纯形的一个预定紧小盒、$t_i$ 在 $T_{ii}$ 附近预定紧区，$\varepsilon$ 一次充分小即可对全部这些目标用同一个度论证。$P_i$ 可暂有负分量，但分量和仍为 1，缺失口的份额恰为 0，故同伦在边界没有零。失谐行除以严格正的量不改变半径两端的符号。由紧性和边界分离，所有目标的所有解构成紧内集，故同一个正尺度上可保证各孔口宽度共同正下界。$\widetilde m_i$ 作基缩放也可用 (A)–(E)，只须将 (A) 的总变差 1 换成 $1+O(\sqrt{A_{\rm op}})$、将目标份额用于有符号迹，并将 $T$ 的非对角项改用相应 $p_i$ 阵列的真交互。对只在紧小盒变化的目标，最小点距固定，$\gamma$ 仍可取正的共同下界。

在正宽参数开集内，简单实模可局部光滑选取。将变宽的开孔邻域用保 $K$ 的环境微分同胚搬回，光滑拉回的外部 DtN 可由固定外球出射变分算子求逆得到，内腔梯度及质量块是光滑的有界型。固定参数的孤立简单特征对在单位质量归一化下的线性化可逆，因为正交补有谱隙，模分量由归一化和特征值未知量补齐。故隐函数定理给光滑参数依赖。积分取固定光滑截断，在所测孔口恒 1、其他孔口恒 0，即得光滑有符号份额。Sard 定理由此只给几乎处处目标的局部可微反选。它不保证指定目标、原来选定的 $A_0$ 或全部高阶示踪行具有可控逆。若需对整组目标同时选解，可在份额与失谐的紧内逆像上直接用非零度，不要求一个选支穿过各目标。

上述选择只为核对有限控制的实际取值。提高孔数、减小尺度、改换目标再取不同中心并不推出同一个紧族上的任意精度。当前尚无对消去主要三列和有限份额变化以后全部剩余行的统一比较，特别没有一个独立估计给出题设 (8) 或 (11)。
