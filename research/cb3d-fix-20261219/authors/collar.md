# 同一已调三腔的正基模与各管宽的比较

**作者推导，未单独独审。** 供固定有限阵列、正孔宽构形的局部估计使用。沿用 rooms.md 的记号。孔数和中心、通道路径与接合模板一次固定。每管在固定长度的一段上为半径与 $r_j$ 同阶的正常管坐标，有内径和外径一致界。两端采用直径 $O(r_j)$ 的固定光滑模板经缩放和光滑坐标搬运，中心路径从极限球的固定内部点到相应孔心，沿线在完整流体内都有宽至少 $c r_j$ 的邻域。此条件可在设置 R1030 的管状图和两端法向弧时保证。用相同模板结构、固定正最小中心间距、统一几何界的紧阵列族也可用下文估计。常数允许依赖这些条件与固定正份额下界。对任意尖细、截面可独立收缩的管道没有此结论。

## 1. 单腔正形与原模式的比较

先取一个已调好的腔，含管道的内流体记为 $W$，墙外法向从 $K$ 指向外侧。$V\subset H^1(K)$ 表示在 $K\setminus W$ 零延拓的房间空间，$\gamma_0$ 为 $\Gamma=\partial K$ 处的迹。$A$ 记全部腔的总口面积，$r=\max_j r_j$，固定有限阵列下 $A\asymp r^2$。单腔口并记为 $M$，分口 $M_j$。取固定光滑外领圈 $C$，外叶施零 Dirichlet，内叶施给定 $f$。厚度小到对所有外叶零迹的 $v$ 有

$$
 \int_C(|\nabla v|^2-|v|^2)\ge c\|v\|_{H^1(C)}^2 .
$$

这是沿法坐标积分的一维 Poincaré 界与光滑雅可比的直接推论。用同一外法向记频率 1 的实领圈 DtN 为 $\Lambda_C$，则 $-\Lambda_C$ 非负。$S=\Lambda_C-R$ 有固定光滑核，其中 $R=\Re\Lambda_K^+$。确实，对实边值，取真出射 Poisson 解的实部，减去它在外叶的值所诱导的领圈解，后者在内叶取零。外叶数据核离内壁正远，光滑至任意阶，领圈的强制性、零内壁椭圆边界估计及参数求导给出内法导差的光滑核。

令 $a$ 为 rooms.md 的单腔实型，定义

$$
 \widetilde a(v,w)=a(v,w)-\langle\gamma_0v,S\gamma_0w\rangle .
$$

由固定 $H^1(K)$ 的外迹嵌入 $L^4(\Gamma)$，

$$
 \|\gamma_0 v\|_1\le C A^{3/4}\|v\|_{H^1(K)} .
$$

因此型扰动范数为 $O(A^{3/2})$。两型均用 $L^2(K)$ 质量。原第一模记 $\phi$，第一值 $\lambda=1+Tm^2$，$m=\|\gamma_0\phi\|_1$，第二级与 1 有固定正隙，$T$ 固定。原基态一致有界于 $H^1$，故 $m\le C A^{3/4}$。由极小极大原理加共同 Gårding 界，新第一、第二值保持孤立分离且第一值趋于 1。新第一模写 $\widetilde\phi$，第一值 $\widetilde\lambda$。

可以取 $\widetilde\phi$ 在完整单腔流体上严格为正。把单腔与外领圈沿所有本腔孔口接通，其他腔不开，记所得有界连通流体为 $D$。在 $H^1_0(D)$ 中用能量 $\int_D|\nabla v|^2-\int_C v^2$ 和质量 $\int_Wv^2$。匹配迹后在领圈按强制性能量极小化，恰得到 $\widetilde a$。接通的唇缘是光滑物理壁，$H^1$ 迹按固定 $\Gamma$ 粘接，单腔延拓在另一边材料中为零。取绝对值能量不增加，最小正归一模 $P$ 解

$$
 (-\Delta-\widetilde\lambda\,1_W-1_C)P=0\quad\text{于 }D,\qquad
 P=0\quad\text{于 }\partial D .
$$

这里 $\int_W P^2=1$，$P|_W=\widetilde\phi$。内点 Harnack 不等式给严格正性，包括孔内部的界面点。$\Gamma$ 两边的势虽跳跃但一致有界。

调整原模符号使它与新模的内积非负。将原模投影到新第一模的正交补，记余项 $v$。对新补空间任意检验 $u$ 有

$$
 (\widetilde a-\lambda)(v,u)=-\langle\gamma_0\phi,S\gamma_0u\rangle .
$$

新谱隙给左型在该补空间的一致 $H^1$ 强制性，右端至多 $C m A^{3/4}\|u\|_{H^1}$。由单位质量与 $\langle\phi,\widetilde\phi\rangle\ge0$，主投影系数与 1 的差为 $O(\|v\|_2^2)$。因此

$$
 \|\phi-\widetilde\phi\|_{H^1(K)}\le C A^{3/4} m,\qquad
 \|\gamma_0(\phi-\widetilde\phi)\|_1\le C A^{3/2}m.             \tag{C1}
$$

两模在 $K$ 中的 $H^1$ 范数一致有界，原球极限正向选择也与此同向。特别 $\widetilde m=\int_\Gamma\gamma_0\widetilde\phi=(1+O(A^{3/2}))m$，各孔正模份额与原来**绝对**份额均相差 $O(A^{3/2})$。故若原份额至少 $p_*>0$，则各正模份额至少 $p_*/2$。

两模互作检验还给出

$$
 (\widetilde\lambda-\lambda)\langle\phi,\widetilde\phi\rangle
   =-\langle\gamma_0\phi,S\gamma_0\widetilde\phi\rangle .
$$

令 $\sigma=\gamma_0\phi/\!m$ 为旧有符号密度。故
$(\widetilde\lambda-1)/\widetilde m^2=T-\langle\sigma,S\sigma\rangle+O(A^{3/2})$。在真出射型中必须把同腔实核 $+S$ 加回来。归一化模式上的这一项恰抵消上述主阶改变量。亦可保留原基态作精确计算，只用 (C1) 作估计。

## 2. 每一已调管的宽度都与最大宽度可比

先从带最宽管的腔得到其 $\widetilde m$ 的下界。为了对其他腔也适用，在以下论证先记 $r_i=\max_{j\in i}r_j$ 是本腔最大管宽。本腔原子份额正下界独立于共同宽度。R1030 的每腔相对宽度单纯形满足 $\sum_{j\in i} r_j=\varepsilon$，故 $r_i\ge\varepsilon/N_i\ge r/N_i$，其中 $N_i$ 是本腔管数。若只单独调每腔宽度而无共同尺度，本节只得腔内比较。

$P$ 在固定内球有一点至少为 $c>0$，由基模收敛到正球模和局部方程得到。沿该点到最大孔的路径取 $O(1/r_i)$ 个重叠内球，球半径为固定小倍数的 $r_i$。两端模板提供统一余量，孔心处一片面积至少 $c r_i^2$ 的真开口落在最后若干球内。各步 Harnack 比较常数与孔宽无关，因此

$$
 \widetilde m\ \ge c r_i^2 \exp(-C/r_i).                         \tag{C2}
$$

下面取本腔任一管 $j$。先证明在管道一固定长中段更内侧，$\widetilde\phi$ 的 $L^2$ 质量至多 $C\exp(-c/r_j)$。在正常管坐标下，每横截面零侧迹的 Poincaré 常数至多 $C r_j^2$（平方范数）。对沿管轴的中段截断 $\zeta$，检验 $\zeta^2\widetilde\phi$ 给

$$
 \int (|\nabla(\zeta\widetilde\phi)|^2
            -\widetilde\lambda|\zeta\widetilde\phi|^2)
       =\int|\nabla\zeta|^2\widetilde\phi^2 .
$$

从一段到两端各内收 $Lr_j$ 的下一段，取过渡宽度 $Lr_j$ 的截断，$\|\nabla\zeta\|_\infty\le C/(Lr_j)$。左侧至少 $c r_j^{-2}\|\zeta\widetilde\phi\|_2^2$，故下一段的平方质量至多上一段的 $C/L^2$。选 $L$ 固定足够大，重复 $\lfloor c'/r_j\rfloor$ 步，保留一固定长子段。原始质量至多 1，指数界成立。只需固定正常管坐标的度量比较，弧不必直。

选实截断 $\chi$，在该子段内从 0 过渡至 1，导数一致有界；向孔的余段和整个本孔取 1，向球的余段以及其他管一概取 0。$v=\chi\widetilde\phi$ 零延拓到 $K$，写 $f_j=\gamma_0 v$，$f=\gamma_0\widetilde\phi$。该截断只需在 $W$ 内定义，过渡离管端正远，可由局部坐标延拓。用 $\chi^2\widetilde\phi$ 检验单腔新实型，精确得到

$$
 \int_K(|\nabla v|^2-\widetilde\lambda v^2)-\langle f_j,\Lambda_C f_j\rangle
 =\int_W|\nabla\chi|^2\widetilde\phi^2
       +\langle f_j,\Lambda_C(f-f_j)\rangle .
$$

左边至少 $c\|v\|_{H^1(K)}^2$，因为 $-\Lambda_C\ge0$，$v$ 的支撑体积 $O(r_j^2)$，且 $\|v\|_2^2\le|\mathrm{supp}\,v|^{2/3}\|v\|_6^2$ 可由固定 $K$ 的 Sobolev 界吸收。右边第一项指数小。第二项仅含其他孔的反馈，固定阵列下离对角线正远的光滑核给上界 $C\|f_j\|_1\widetilde m$，而 $\|f_j\|_1\le C r_j^{3/2}\|v\|_{H^1(K)}$。解二次不等式得

$$
 (p_*/2)\widetilde m \le \|f_j\|_1\le
        C r_j^{3/2} e^{-c/r_j}+C r_j^3\widetilde m .             \tag{C3}
$$

对充分小正 $\varepsilon$ 吸收最后一项。与 (C2) 比较后，$c/r_j\le C/r_i+2|\log r_i|+C'$，所以

$$
                 c_{\rm arr}\,r\le r_j\le r
$$

对每个管都成立。并且已有 $\exp(-C_{\rm arr}/r)\le m_i,\widetilde m_i\le\exp(-c_{\rm arr}/r)$，吸收幂因子并调整常数。估计只在先固定的有限阵列上有效，没有跨阵列常数。

## 3. 补空间与真实耦合

新模和原模按 $L^2(W)$ 质量作投影。其第一模投影之差由 (C1) 在 $H^1(K)\to H^1(K)$ 范数中至多 $C A^{3/4}m$。在新模的逐腔质量正交补上，$\widetilde a-1$ 及 $\widetilde a-\widetilde\lambda$ 皆一致强制。理由为第二值下界先给质量强制性，再与固定 Gårding 界取适当正组合。加入同腔平滑差核 $+S$、跨腔离对角平滑核和完整辐射核，每一项的补至补范数至多 $C A^{3/2}$，两向归一化主至补范数至多 $C A^{3/4}$。因此真补块在新补空间仍一致可逆。主空间用 $\widetilde\phi_i/\widetilde m_i$ 后，原实型的同腔对角块为

$$
 \frac{\widetilde\lambda_i-1}{\widetilde m_i^2}
     +\langle \widetilde\sigma_i,S\widetilde\sigma_i\rangle
       =T_{ii}+O(A^{3/2}),\qquad
 \widetilde\sigma_i=\gamma_0\widetilde\phi_i/\widetilde m_i .
$$

跨腔实块与辐射块相对旧基的改变量同为 $O(A^{3/2})$，因为归一化迹的总变差距离由 (C1) 为 $O(A^{3/2})$。故更换实基无需重调实体，真实补空间消元项仍为 $O(A^{3/2})$。这些都是在基点上的型和迹估计，没有通过微分小量来估计其形变导数。
