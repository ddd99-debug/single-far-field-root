# 旧球两深度构造的强压力与弱拼接

本次为独立交叉复算，未调用原生审稿服务。冻结提交为 `f63a293f472ad1c4963507a25e6a9eba965708c6`，以下文名均在其中的 `research/cb3d-ht-20261220/author/`。已核对 coverage.md §§1–3、6 的 (164)、(166)–(168)、(170)，乘子取 radial-gap.md §3，应用按 roots-loaded.md (G3)–(G5)、(G33) 及 §§7–8，与 roots-side.md §§4–5、roots-evidence.md §§2–3 对读。上轮 review-tilt 的回执范围不含这条链。此处未重审两深度构造的整个制备、调谱与平口计算。

## 1. 强范数下界

用 $S$ 表示 coverage 的大半径，用 $L$ 表示导管长度。$R$ 为半转。$k=1$，唯一入射 $p=e^{iz}$。两体为共心光滑正径向图 $A,B=RA$，半径 $a,b$ 在 $S\pm o(S)$ 内，交线横截。$O=A\cup B$，$Q=B\setminus\overline A$，$\Sigma=\partial B\cap G_A$，$Z=U_O$。无界共同流体是整个共同外域。令 $w\in H^1_0(Q)$ 满足 $(\Delta+1)w=0$，允许任意复系数和零态。以零延拓定义 $\mu_u=(\Delta+1)\widetilde u$，$\beta=\mu_Z$。取 $n$ 从 $Q$ 指向共同外域。在 $\Sigma$ 上有 $\beta=\partial_n Z\,dS$、$\mu_w=-\partial_n w\,dS$。令

$$
 r=-\mu_w|_\Sigma-R_*(\mu_w|_\Sigma),\qquad e=\|\beta-r\|_{\rm TV}.
$$


**荷与边。** 对实分量 $u_0$ 以及其相反数，正部的光滑凸近似 $h_\epsilon$ 可取 $h_\epsilon(0)=h'_\epsilon(0)=0$、$h_\epsilon(t)-t h'_\epsilon(t)\ge-\epsilon$。用 $h'_\epsilon(u_0)\psi$ 测试，$\psi\ge0$ 紧支，过极限得 $(\Delta+1)(\widetilde u_0)_+\ge0$。所得正测度局部属于 $H^{-1}$。单位球上用二倍球内的光滑截断测试，再作相减及两相合并，得 (166)

$$
 |\mu_u|(B(x,1))\le C\int_{B(x,2)}|\widetilde u|.
$$

固定几何下，交线管半径 $\epsilon^2$ 到 $\epsilon$ 间的对数截断有梯度平方积分 $O(|\log\epsilon|^{-1})$，可光顺且保留内平台，故正测度在交线上无质量。开面符号由内域分部积分给出。$\beta$ 在半转下不变，$\Sigma$ 与 $R\Sigma$ 分割去边的整个包络壁。因此

$$
 e=2\|\partial_n Z-\partial_n w\|_{L^1(\Sigma)} .
$$


**(167) 的代价。** 对光滑星体 $D$ 在 $G=G_D$ 内的出射零迹解 $(\Delta+1)v=f$，$\operatorname{supp} f\subset B_T$，取包住星体的半径 $T\asymp S$ 和 $\mathcal M=x\cdot\nabla+1-i\max(|x|,T)$。对
$2\Re(\overline{\mathcal Mv}\nabla v)+x(|v|^2-|\nabla v|^2)$ 求散度，扣除 $2\Re(\overline{\mathcal Mv}f)$ 后内球为 $|\nabla v|^2+|v|^2$，外部为 $|\nabla v-i\hat x v|^2$。球面两侧向量连续，无穷远通量趋零，内壁的外域通量为 $-(x\cdot\nu)|\partial_\nu v|^2$，$\nu$ 从材料向外。由 $x\cdot\nu\ge0$ 得

$$
 \|v\|_{H^1(G\cap B_T)}^2+\int_{\partial D}(x\cdot\nu)|\partial_\nu v|^2
 \le C T\|v\|_{H^1(G\cap B_T)}\|f\|_2 .
$$

取 $v=U_D-p+\chi(x/S)p$，$\chi$ 在半径 3 内为一，半径 4 外为零，取 $T=5S$。负载范数为 $O(S^{1/2})$。这给 $U_A,Z$ 在 $B_{3S}$ 中的 $O(S^{3/2})$ 能量范数。对包络先光顺最大半径，固定 $S$ 后取极限，零延拓弱紧性给零迹，球外自由环带的内部正则性和出射表示保留辐射，外域唯一性识别极限。由 (166) 和有界重叠覆盖，$\|\beta\|_{\rm TV}\le CS^3$。

在 $G_A$ 中 $V=U_A-\widetilde Z-\widetilde w$ 为零迹出射解，$(\Delta+1)V=(r-\beta)|_{G_A}$。取任意 $f\in C_c^\infty(G_A\cap B_{2S})$，$h$ 为其零迹出射响应。上式给 $\|h\|_{H^1(G_A\cap B_{4S})}\le CS\|f\|_2$。用凸近似得 $-\Delta|\widetilde h|\le|\widetilde h|+|\widetilde f|$。在每个单位球减去右侧限制于二倍球的牛顿势后为次调和函数。由均值不等式和 $|x|^{-1}\in L^2_{\rm loc}(\mathbb R^3)$ 得 $\sup_{G_A\cap B_{2S}}|h|\le CS\|f\|_2$。双线性 Green 配对

$$
 \int_{G_A}V f=\int_{G_A}h\,d(r-\beta)
$$

中无穷远两支出射项抵消。靠近光滑自壁切去一层时 $h$ 以零迹光滑消失，截断在能量及一致范数下收敛，故右侧测度配对合法。取对偶再限制到 $Q$ 得 (167)

$$
 \|w\|_2\le C(S^{3/2}+Se).
$$


**(168) 的真实入射检验。** 在固定开帽 $P\subset\{\omega_3<0\}$ 中取小帽 $P_0\Subset P$。在单位球尺度上沿 $e_3$ 自帽内一点稍向上移，取光滑积分一的 $b_0$ 支于其附近，支集在球内且向下射线都从 $P_0$ 紧子集离球。放大 $S$ 后支集在 $O$ 中。令 $\Phi=e^{i|x|}/(4\pi|x|)$。由出射唯一性 $\widetilde Z=p-\Phi*\beta$，乘 $S^{-3}e^{-iz}b_0(x/S)$ 积分得 $1=\int K_S\,d\beta$。此处

$$
 K_S(y)=S^{-3}\int\Phi(x-y)e^{-iz}b_0(x/S)\,dx.
$$

在 $\partial O$ 上写 $x=y+s\theta$，$s\asymp S$。对 $t=\theta_3$ 分部积分一次，方位角平均振幅的导数以 $C(1-t^2)^{-1/2}$ 控制，端点和积分项共 $O(1/s)$。径向权重为 $s\,ds$，故 $K_S=O(S^{-2})$。帽外缩放相位 $|X-y/S|-X_3$ 在支集无驻点且梯度一致离零，故 $K_S=O_N(S^{-N})$。这与多项式总变差界给出 $|\beta|(\hat x\in P_0)\ge c_PS^2$。这里的等式左端 1 使用了指定单位平面波。

**(164) 的两片比较。** 设 $P^*=P\cup RP$，$Q$ 在此角域的 Dirichlet 截室第一本征值 $\ge1+\gamma_S$，$0<\gamma_S\le1$，$S\sqrt{\gamma_S}/\log S\to\infty$。若 $e>S^2$ 则无需估计。否则 $\|w\|_2\le CS^3$。取 $t$ 为到大开锥补集的距离，$\tau=\gamma_S^{-1/2}$，$f=\chi_1(t/\tau)e^{\alpha t/\tau}$，其中 $\chi_1$ 在 1 以前为零，在 2 以后为一。$fw$ 在截室有零迹。原室方程用 $f^2\bar w$ 测试得到

$$
 \gamma_S\|fw\|^2\le\|\nabla(fw)\|^2-\|fw\|^2
 =\|w\nabla f\|^2
 \le2\alpha^2\gamma_S\|fw\|^2+C\gamma_S\|w\|^2 .
$$

取小的固定 $\alpha$。在 $P_0\cup RP_0$ 稍大而紧含于 $P^*$ 的角域，$t\ge cS$（限大壳），故质量范数为 $O(S^3e^{-cS\sqrt{\gamma_S}})$。由 (166) 覆盖两片，$|r|(\hat x\in P_0)$ 比任意逆幂更小。与 (168) 比较得 $\inf_w e\ge c_PS^2$。不能只估 $P_0$ 而丢掉 $RP_0$ 的贡献。

## 2. 两深度与共侧修正

**(170) 面积步。** 固定两口的物理宽度，取 $L=2ja_0+1$（$a_0$ 是固定口宽），再取 $S\ge L^2$ 足够大，随后选光顺尺度 $\delta>0$，最后作足够精细的解析多项式逼近。在每一级保留紧参数球上的裕量，最后选精确谱参数。固定受照帽及其半转像均可避开两极限口方向和 $x=0$ 缝。帽内径向间隔可保持 $<1$，因而乘径向变量后的一维 Dirichlet 不等式给截室第一本征值至少 $\pi^2$。壳偏离 $O(1+L)=o(S)$。

径向图面积 $\le CS^2+CS\int|\nabla_\omega b|\,d\omega$。全局有符号偏移的角导 $O(S)$。在物理口坐标中，(G33) 的乘积截断具有一致有界总变差，端部扰动取一致有界 $C^1$ 范数，故深度总变差 $O(1+L)$。roots-side.md §4.1 的共侧修改也满足同一界。逆过渡函数虽在两端可能有大导数，单调性给变差 $\le c_0$，加上矩形内有界端改动及长宽有界的跳跃边上 $O(1+L)$ 跳幅即可。卷积不增加总变差。两口的角面积缩放 $O(S^{-2})$，逆坐标导数 $O(S)$，故对角导积分的贡献各为 $O((1+L)/S)$。保留平面片的角半径 $\sqrt{\delta/S}$，改变量 $O(\delta)$，含过渡的角导 $O(\sqrt{S\delta})$。最终逼近还可要求角导改变量 $<1$。从而 $|\Sigma|\le CS^2$，(164) 及两面等量给

$$
 \inf_w\|\partial_n Z-\partial_n w\|_{L^2(\Sigma)}
 \ge c S
$$

（允许扩展值 $+\infty$）。此式不靠某个调好的重数，也不从远场误差推得。

**(G5) 及一个局部核对。** 对实际投影 $w_j$，界面零迹拼合后减去 $U_A$，(G5) 至多为 (G3) 的室内 $H^1$ 误差和 (G4) 的共同外域 $H^1$ 误差的平方和开方。故在 roots-side.md 的上界下可同时有 (G5) $\le P(L)e^{-3\sigma L/2}$ 和 (170)。

还可以在受照帽本身看清这一点。选 $P$ 紧含于 $\omega_x>0$ 一侧并远离口与缝，$P_0$ 如上。可使稍大帽上 $0<b-a\le C\delta$，$\|\nabla_\omega b\|_\infty\le CS$。对支于该帽的固定光滑角截断 $\zeta$，沿射线从 $a$ 处零值积分，利用面积密度 $\le CS^2$ 和 $r\asymp S$，得

$$
 \|\zeta\varphi|_\Sigma\|_2\le C\sqrt\delta\,\|\varphi\|_{H^1}
$$

对 (G5) 所有测试成立。该帽上 $x\cdot\nu_B\ge cS$，故 $\|\partial_n Z\|_{L^2(\Sigma\cap\operatorname{supp}\zeta)}\le CS$。具体可在每个固定几何把最大半径光顺为在该帽邻域保持原图的光滑上逼近，例如以偶光滑核卷积绝对值函数，卷积尺度小于该邻域的最小半径差。先用 (153)，再经零延拓弱收敛和固定帽 Green 测试识别弱极限。室内 $w_j$ 的质量有界，在稍大帽上由截室谱隙有指数小质量，再用角截断能量恒等式得局部 $H^1$ 范数 $O(e^{-cS})$。以 $\zeta\varphi$ 测试其室内方程的弱边界泛函，所得量也为 $O(e^{-cS})$，因 $\varphi$ 在自壁零迹。于是单位测试的局部拼接余量至多

$$
 C(S\sqrt\delta+e^{-cS}).
$$

角截断可另乘在壳上等于一的径向截断。取 $\zeta=1$ 于 $P_0$，则同片按 (168) 及 (166) 有至少 $cS^2$ 的压力差总变差，但可在固定 $S,L$ 后使 $\delta S^2$ 任意小。大强误差与小弱误差完全相容。

**审查界限。** 共侧族的 $0<\|F_A-F_{RA}\|_2\le P(L)e^{-5\sigma L/2}$ 中，严格正号在固定光顺后来自承载平面 $\{x=S+2\delta\}\subset G_A$ 的外露小片。若相等，$U_A$ 在该面片为零，解析延拓到整平面，与无穷远单位入射冲突。再由紧参数球的正裕量保留到足够精细的解析逼近。此证法不识别修正后平直导管的下一非零项。上述强范数结论没有给一般有限材料远场差的下界。两共心正径向图的共同流体沿每条射线向外畅通，不能包含新的有界共同流体分支。
