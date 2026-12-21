Run_id: 20261221T044811Z_3c1659082937. Statement: Fix $K>0$ and a real unit $d$. Use the three-dimensional sound-soft scattering problem with the sole incident wave $p(X)=e^{iK d\cdot X}$ of coefficient one. A legal material is a nonempty bounded path-connected open set with compact, connected, embedded one-sided $C^\infty$ boundary and connected own exterior. The true total solves the Helmholtz equation in that exterior, vanishes on the whole wall, and its difference from $p$ is outgoing with leading term $e^{iK|X|}F(\omega)/(4\pi |X|)$.

Take two equal-radius distinct spheres $S_+,S_-$ crossing transversely at one point $P$ of their intersection circle. Assume $d$ is not parallel to the line of centers. Denote by $M$ reflection in the perpendicular bisector plane. Write $2c_0>0$ for the center separation, $b>0$ for the intersection radius, $\alpha=\arctan(b/c_0)$. At the single point $P$, a wall is of type $a_0\ge1$ relative to the indicated sphere if in analytic sphere coordinates its normal graph satisfies
$$
 |H(Y)|\le C\exp\{-c |Y|^{-a_0}/\log(e+1/|Y|)\},\quad c>0 .
$$
In particular this holds with sphere Taylor jet and the one-point Taylor remainder bound $C^{N+1}[N!(\log(e+N))^N]^{1/a_0}|Y|^N$ for all $N\ge1$ in a fixed disk, in tangent-plane graph coordinates.

1. Let $A$ be of this type relative to $S_+$. Suppose the fluid-side jet of one fixed real phase projection of the true total at $P$ is even under $M$ (equivalently its normal derivative has zero Taylor series on that plane). This is impossible for irrational $\alpha/\pi$, and for rational $\alpha/\pi=P_1/q$ in lowest terms it is impossible if $q$ is odd, $q=4$, or $a_0\ge q/(q-2)$. In particular this excludes the mirror conditions (9),(10) together for every such crossing, with no genuine sphere patch assumed.
2. For legal $A,B$ having an exposed transverse crossing at $P$ on the boundary of the unbounded common fluid, assume type $a_0$ respectively relative to $S_+,S_-$. Let $\beta$ be the opening of that common fluid sector. If $\beta/\pi$ is irrational or if its reduced denominator $Q$ satisfies $a_0(2\pi-\beta-2\pi/Q)\ge\pi$, the full complex far fields differ. This includes the exponent $a_0=\pi/\beta$ for every angle. For $a_0=1$ the same exclusion holds whenever the fluid normals have the same orientation relative to their respective spheres (both outward or both inward), and with opposite orientations except possibly $\alpha=\pi/q$ with $q\equiv2\bmod 4,\ q\ge6$. In particular a true mirror match of such a material, with $Md=d$, is impossible even at $a_0=1$.

Prove these statements from the complete local power estimates and the physical conditions. No other chamber, star-shapedness, full collar or differentiable family is given. No general uniqueness assertion is made.
. Proof:
# theorem thm:mt-null

## statement
Fix $K>0$ and a real unit $d$. Use the three-dimensional sound-soft scattering problem with the sole incident wave $p(X)=e^{iK d\cdot X}$ of coefficient one. A legal material is a nonempty bounded path-connected open set with compact, connected, embedded one-sided $C^\infty$ boundary and connected own exterior. The true total solves the Helmholtz equation in that exterior, vanishes on the whole wall, and its difference from $p$ is outgoing with leading term $e^{iK|X|}F(\omega)/(4\pi |X|)$.

Take two equal-radius distinct spheres $S_+,S_-$ crossing transversely at one point $P$ of their intersection circle. Assume $d$ is not parallel to the line of centers. Denote by $M$ reflection in the perpendicular bisector plane. Write $2c_0>0$ for the center separation, $b>0$ for the intersection radius, $\alpha=\arctan(b/c_0)$. At the single point $P$, a wall is of type $a_0\ge1$ relative to the indicated sphere if in analytic sphere coordinates its normal graph satisfies
$$
 |H(Y)|\le C\exp\{-c |Y|^{-a_0}/\log(e+1/|Y|)\},\quad c>0 .
$$
In particular this holds with sphere Taylor jet and the one-point Taylor remainder bound $C^{N+1}[N!(\log(e+N))^N]^{1/a_0}|Y|^N$ for all $N\ge1$ in a fixed disk, in tangent-plane graph coordinates.

1. Let $A$ be of this type relative to $S_+$. Suppose the fluid-side jet of one fixed real phase projection of the true total at $P$ is even under $M$ (equivalently its normal derivative has zero Taylor series on that plane). This is impossible for irrational $\alpha/\pi$, and for rational $\alpha/\pi=P_1/q$ in lowest terms it is impossible if $q$ is odd, $q=4$, or $a_0\ge q/(q-2)$. In particular this excludes the mirror conditions (9),(10) together for every such crossing, with no genuine sphere patch assumed.
2. For legal $A,B$ having an exposed transverse crossing at $P$ on the boundary of the unbounded common fluid, assume type $a_0$ respectively relative to $S_+,S_-$. Let $\beta$ be the opening of that common fluid sector. If $\beta/\pi$ is irrational or if its reduced denominator $Q$ satisfies $a_0(2\pi-\beta-2\pi/Q)\ge\pi$, the full complex far fields differ. This includes the exponent $a_0=\pi/\beta$ for every angle. For $a_0=1$ the same exclusion holds whenever the fluid normals have the same orientation relative to their respective spheres (both outward or both inward), and with opposite orientations except possibly $\alpha=\pi/q$ with $q\equiv2\bmod 4,\ q\ge6$. In particular a true mirror match of such a material, with $Md=d$, is impossible even at $a_0=1$.

Prove these statements from the complete local power estimates and the physical conditions. No other chamber, star-shapedness, full collar or differentiable family is given. No general uniqueness assertion is made.

## proof
The two principal proof chapters are cost5-null and cost5-one at the end. The preceding chapters supply the dependencies in full or as excerpts. Only prove the claims in the statement. In cost2-normal we use the boundary finite-order proof, comparison propagation and Jensen step. In cost2-difference and cost5-formal we use the quantitative comparison and its version after subtraction of a small boundary trace. In the HT chapter we need only the proof of the uniform real/complex cap bounds, analytic propagation estimate and the wave-disk justification for varying directions, not any other physical consequence. In cost5-sector we use only the shifted coefficient calculation and the excerpt from §6 converting the remainder to the graph discrepancy with the exponent specified in cost5-null. The symbols E,V0,W there are the ones from sphere-arc. No Mellin proof on an actual corner or historical real matching theorem is required. The sp5 proof of finite angular spectrum and the actual one-sided continuation rule from sphere-arc are part of this chain. The sp5-local counterexample mentioned as context is not a premise. Labels are local to chapters.


# Chapter cost2-normal

# 法线上方有遮挡时，平面射流仍有临界障碍

这里沿用 Kelvin 章第 7 节的局部核估计，补充两步。把一条法线上的零推广到过这条线的整片零平面，再把单个实场的反射关系沿两张同向相切的完整壁传播。传播过程中只用一个比较分支，这个分支事先允许有界。

## 1. 单壁定理

在三维中固定 \(k>0,\ |d|=1,\ p(X)=e^{ik d\cdot X}\)。材料 \(A\) 为原题合法的有界光滑体，完整紧致边界连通，自身外域 \(G=\mathbb R^3\setminus\overline A\) 连通。令 \(U=p+v\) 为真实 Dirichlet 总场，\(v\) 出射，\(V=\Re(\eta U)\)，\(|\eta|=1\) 任意固定。壁上一点 \(P\) 取正交坐标 \((a,u,s)\)，原点在 \(P\)，正 \(a\) 指向流体，局部流体为 \(a>H(Y),\ Y=(u,s)\)。记
\[
 \Pi=\{u=0\},\qquad R(a,u,s)=(a,-u,s),\qquad
 L(r)=\frac1{r\log(e+1/r)} .
\]

**定理 1**　若 \(H\) 满足
\[
 |H(Y)|\le C\exp[-c L(|Y|)]\quad (0<|Y|\ll1),\qquad c>0,       \tag{1}
\]
则 \(V\) 的单侧完整射流限制到 \(\Pi\) 后不可能为零。具体地，必有 \(j,m\ge0\) 使 \(\partial_a^j\partial_s^m V(P)\ne0\)。

**提示词 (9) 的推论**　用 \(t=z-b,\ a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2,\ s=y\)。原镜 \(M:x\mapsto-x\) 交换 \(a,u\)。若 (9) 的全部实读数为零，则 \(V\) 的形式级数关于 \(M\) 偶。事实上 \(x=0\) 上的形式奇部及其一阶法导都为零，再由 Helmholtz 递推全部法阶。由 (1) 和完整 Dirichlet 条件，\(a=0\) 上形式为零，故 \(u=0\) 上也形式为零，违背定理 1。这里比较用的 \(R\) 是第二个反射，与 \(M\) 不同。结论对每个单独预定的实投影成立，允许材料在正法线任意远近处另有阻挡，也无需差室、谱或辅助入射的前件。

只给一条法线上的形式零时，下面的第 2 节只得到这条线上一段真零。向整张平面推进用到了所有 \(m\)。定理没有处理平坦速度低于 (1) 时的整片真反射迹。

## 2. 从射流得到真实零平面片

先在一个小球内把 \(V\) 向材料侧补零，记成 \(V^0\)。其分布源 \((\Delta+k^2)V^0\) 为法导乘面积测度。减去 \(V^0(-a,Y)\) 后，两个源在 \(a=\pm H(Y)\) 上，符号相反、密度相同。该差在较小球内为一项实解析函数加两个局部自由势之差。确实，把小盘上的两个源与 \(-\cos(k|X|)/(4\pi |X|)\) 卷积后减掉，剩余分布在较小球内齐次，故实解析。密度含图的面积因子，有界。

在正 \(a\) 轴上每一充分近的内点，该差在其邻域内就是 \(V\)。固定 \(m\)，沿轴取 \(\partial_s^m\) 后记 \(g_m(z)=\partial_s^m V(z,0,0)\)，先取小正实 \(z\)。导数施于场点，密度无需微分。源横坐标 \(Y=(u',s')\) 的长度记 \(r\)，其纵坐标 \(h\) 取在两图高度之间，核的根式内为
\[
 Q=(z-h)^2+(u')^2+(s-s')^2 .
\]
在 \(s=0\)，取 \(\Re(1/z)>D\)，\(D\) 足够大。若 \(r\le2|z|\)，由 \(|h|\le C_1r^2\) 得 \(\Re(z-h)\ge (D-4C_1)|z|^2\)。否则 \(r>2|z|\)，两个因子 \(z-h\pm ir\) 模长都至少 \(r/2\)。两种情形 \(Q\) 均避开非正实轴。在前者 \(|Q|\gtrsim |z|^4\)，在后者 \(|Q|\gtrsim r^2\)。于是取主支，有限阶 \(\partial_s^m\partial_h\) 核被 \(C_m |z|^{-N}\) 控制，\(N\) 为依 \(m\) 而定的固定正整数。对 \(h\) 积分得到两图的核差界 \(C_m|H(Y)| |z|^{-N}\)，也给出积分关于 \(z\) 的全纯性。

每个 \(r>0\) 在 \(|z|\le r/3\) 内还有 \(\Re Q\ge 8r^2/9\)，分支相合。Cauchy 估计把 \(z^j\) 的系数界为 \(C_m|H|r^{-N}(3/r)^j\)，必要时增大 \(N\)。截去次数小于 \(n\) 的多项式后，余项在前述复域内满足
\[
 C_m |H|\,|z|^{-N}r^{-N}(C_2 |z|/r)^n,\qquad n\ge1 .
\]
当 \(|z|<r/6\) 用几何级数，否则直接合并原核差和有限和并增大 \(C_2\)。由 (1) 各项皆可积分。要辨认到任意固定阶的系数，先多截取 \(N+2\) 项，再在正实轴上与光滑单侧展开比较。解析项有普通几何余项。若定理所说的全部导数为零，合并后只余
\[
 |g_m(z)|\le C_m^{n+1}|z|^{n-N}[n\log(e+n)]^n .                  \tag{2}
\]
这里用到 \(\sup_{x\ge1} x^{n+N}\exp[-cx/\log(e+x)]\le C^{n+1}[n\log(e+n)]^n\)。令 \(y=x/\log(e+x)\)，则 \(x\le C y\log(e+y)\)。在 \(y\le n\) 直接估计，在 \(y=n\tau,\tau\ge1\) 用 \(\log(e+n\tau)\le\tau\log(e+n)\) 及 \(\sup_{\tau\ge1}\tau^{2(1+N)} e^{-c\tau}<\infty\)，固定多项式损失吸收到 \(C^n\)。

取 \(n=\lfloor c_m/(|z|\log(1/|z|))\rfloor\)，常数充分小，(2) 给 \( |g_m(z)|\le C'_m\exp[-c'_m L(|z|)]\)。增大 \(D\) 后 \(f(w)=g_m(1/(D+w))\) 在右半平面全纯有界。若不恒零，取 \(w_0>0\) 使 \(f(w_0)\ne0\)。以 \(w=w_0(1+\zeta)/(1-\zeta)\) 映单位盘，并归一化上界为 1。Jensen 不等式给负对数模在同心圆上的积分统一上界。但在每个小的非零角 \(\theta\) 上，径向下极限至少为 \(c''_m/(|\theta|\log(1/|\theta|))\)，与 Fatou 引理矛盾。

故每个 \(g_m\) 在一段正轴上为零。由流体内部解析性，可延至同一条小正轴段，无需关于 \(m\) 的一致估计。对其中一点固定 \(a\) 后沿 \(s\) 展开，或在此点沿 \((a,s)\) 联合展开，便得 \(V|_\Pi=0\) 的相对开片。实解析 Helmholtz 解 \(V+V\circ R\) 在开片上值和法导皆零，故在邻域内恒零。令 \(D_*\) 为 \(G\cap RG\) 中包含这段小正轴的连通分支，实解析延拓给
\[
                 V=-V\circ R \quad\text{在 }D_* .             \tag{3}
\]
此时只知道 \(P\in\partial D_*\)。

## 3. 边界非平坦性的局部证明

这里记录下面传播时用的事实，避免把解析性误用到光滑边界外。任一连通流体中的非零实 Helmholtz 解，在一张光滑零壁上光滑到界，就不能在该壁一点全部单侧导数为零。

把场乘 \(e^{k\tau}\) 加一个变量，得四维调和函数。取壁上的局部坐标和有符号法距坐标，保留额外坐标 \(\tau\)，并使微分在原点正交。变换后方程为 \(\operatorname{div}(A\nabla f)=0\)，系数为体积 Jacobian 乘逆度量，法向及切向混合块恒零。关于法距奇延拓 \(f\)，偶延拓各系数，得跨平面的弱解。由于零迹，延拓解 \(C^1\)、分侧光滑，通量相合。实对称矩阵场 \(A\) 一致正定、Lipschitz，\(A(0)=I\)。本节 \(A\) 只记矩阵。

在坐标球内记维数 \(\ell=4,\ \nu=X/|X|,\ \mu=\nu\cdot A\nu,\ Z=AX/\mu\)，则 \(Z=X+O(|X|^2),\ DZ=I+O(|X|)\) 几乎处处。令
\[
 D(r)=\int_{B_r}\nabla f\cdot A\nabla f,\qquad
 F(r)=\int_{\partial B_r}\mu f^2 .
\]
两者在小半径严格正。若能量为零则解局部常零，若面项为零亦由能量分部积分得到同一结论，均与原流体内解析性矛盾。分部积分有 \(D=\int_{\partial B_r} f\,\nu\cdot A\nabla f\)，且几乎处处
\[
 F'=\left(\frac{\ell-1}{r}+O(1)\right) F+2D,\qquad
 D'=\left(\frac{\ell-2}{r}+O(1)\right)D+
  2\int_{\partial B_r}\frac{(\nu\cdot A\nabla f)^2}{\mu}.
\]
第一式对切向场 \(\mu\nu-A\nu\) 与 \(\nabla(f^2)\) 的球面积分分部，该场是 \(O(r)\) 且切散度有界。第二式对
\(Z(\nabla f\cdot A\nabla f)-2(Z\cdot\nabla f)A\nabla f\)
取散度，内部得到 \((\ell-2)\nabla f\cdot A\nabla f+O(r)|\nabla f|^2\)，球面上 \(Z\cdot\nu=r\)。分两侧计算时界面项相消。于是 Cauchy 不等式给 \((rD/F)'\ge-CrD/F\)。局部绝对连续性使 \(rD/F\) 在趋零时有上界，积分 \(F'/F\) 得 \(F(r)\ge c r^M\)，\(M\) 有限。若原解在该点平坦，则提升、换坐标和奇延拓后函数值仍超任意幂衰减，矛盾。

## 4. 在同一个比较分支上传播同向接触

**引理 2**　设 \(A_i\) 是两件合法材料，\(G_i\) 是各自外域，\(V_i\) 是各自外域中非零实 Helmholtz 解，光滑到界且在各自完整边界上为零。若在 \(G_1\cap G_2\) 的一个连通分支 \(D_*\) 上 \(V_1=V_2\)，且 \(P\in\partial D_*\) 是两壁同向接触、两图射流相同的一点，则 \(A_1=A_2\)，\(D_*=G_1=G_2\)。

在 \(P\) 附近取同一正法向 \(a\)，两流体为 \(a>H_i(Y)\)。足够小的柱盒内共同流体为 \(a>\max(H_1,H_2)\) 的截段，选盒使两图离上下底有正间隙。该流体连通且与 \(D_*\) 相交，故全在 \(D_*\)。若两图不局部相等，则交换指标后可取 \(Y_n\to0\) 属于开集 \(H_1>H_2\)。在这个开集内 \(V_2(H_1(Y),Y)=0\)，由共同流体内相等和 \(V_1\) 的零迹得到。记 \(h=H_1-H_2\)，用 \(V_2\) 自己的零迹并除以 \(h>0\)，得
\[
 \partial_a V_2(H_2(Y),Y)
 =-h(Y)\int_0^1(1-\sigma)\,
       \partial_a^2 V_2(H_2(Y)+\sigma h(Y),Y)\,d\sigma .          \tag{4}
\]
这条等式在开集上可以任意次微分。右边积分及每个固定阶的导数一致有界，而 \(h\) 的每一阶导数在 \(Y_n\) 上都趋于零。故左边在 \(0\) 的整个射流为零。取 \(r=a-H_2(Y)\) 展平，值及 \(\partial_r\) 的全部切向导数为零。方程中 \(\partial_r^2\) 系数为 \(1+|\nabla H_2|^2\)，递推给出 \(V_2\) 的全部单侧导数为零，违背第 3 节。由此两壁在 \(P\) 的一个邻域内连同流体侧相同。

在 \(\partial A_1\) 上取所有属于 \(\partial D_*\)、并且两壁在邻域内连同朝向相同的点，形成集合 \(S\)。刚才证明 \(P\in S\)。柱盒内的连通性保证 \(S\) 相对开。若 \(P_j\in S\) 趋于 \(P'\in\partial A_1\)，则 \(P'\in\partial A_2\cap\partial D_*\)，两壁法向一致。在 \(P'\) 的共同图坐标内，两图每阶导数在 \(P_j\) 相等，故在 \(P'\) 相等。再次使用 (4) 得 \(P'\in S\)。所以 \(S\) 相对闭，由连通性 \(S=\partial A_1\)。它也在连通的 \(\partial A_2\) 中开闭，故两完整壁相同。两件材料的内侧相同，因而材料相同。例如在去掉共同边界的每个分支中，材料归属恒定，取分支的一个边界点即可比对。自身外域连通即得最后断言。

这一步只从邻域内**已在一个确定分支上证明的场等式**出发。不从远场相等推断某个隐藏分支内两解相等，亦不要求能沿一条直线到达无穷远。

## 5. 纯平面波在无穷远处的封闭

将引理 2 用于 \(A,RA\) 及 \(V,-V\circ R\)。二者各自非零，因为实入射在趋向无穷的适当平行线上为非零常数，而散射项衰减。两图 \(H(u,s),H(-u,s)\) 由 (1) 具有相同的零射流。(3) 已给出分支上的实相等。故 \(A=RA\)，且 (3) 在全部 \(G\) 上成立。

取平行于 \(\Pi\) 的单位方向 \(e\)，只要求 \(e\cdot d=0\)，三维总能取到。沿 \(X+te,\ t\to+\infty\) 两个入射值不变，散射项趋零，故
\[
            \Re\{\eta(p+p\circ R)\}=0
\]
在整个空间成立。于是出射场 \(w=\eta(v+v\circ R)\) 在 \(G\) 上纯虚。仿射平面反射保持 Helmholtz 方程和出射性，例如由出射远场及一阶导数展开直接得到。对每个充分大的半径 \(r\) 都有 \(\Im\int_{|X|=r}\bar w\,\partial_r w=0\)。趋于无穷得到 \(k\int_{\mathbb S^2}|w^\infty|^2=0\)，Rellich 引理及连通性给 \(w=0\)。在共同零壁上取迹便有 \(p+p\circ R=0\)。但 \(X=P+Y_\parallel+u e_u\)，其中 \(Y_\parallel\) 平行于 \(\Pi\)，有
\[
 p(X)+p(RX)=2e^{ikd\cdot(P+Y_\parallel)}\cos(k u\,d\cdot e_u).
\]
其零集为空或离散平行平面之并，无法包含紧致连通无边界光滑曲面。否则该曲面位于一个平面中，又因同维而在该平面内开，矛盾。定理 1 证毕。这个推理也处理了实入射本身恰好关于 \(\Pi\) 奇的相位。


# Chapter cost2-difference

# 临界估计只加在反射图差上的加强

本稿的局部输入是 HT 作者稿 spectrum-point §§1–4 的同侧比较。这里写出所需的实标量版本，将第二场沿法线平移拉回，以免向材料内延拓。在得到开片后使用 [cost2-normal.md](cost2-normal.md) 第 3–5 节的有界分支传播。后者给出下面的全局增强，前者的局部比较沿用原作者机制。

## 1. 增强的单壁结论

沿用单壁定理的 \(P,(a,Y)=(a,u,s),\Pi,R,L\)。现在给任意光滑图 \(a=H(Y)\)，仅要求 \(H(0)=0,\ \nabla H(0)=0\) 和
\[
  |H(u,s)-H(-u,s)|\le C e^{-cL(|Y|)},\qquad
  L(r)=1/(r\log(e+1/r)).                                      \tag{D1}
\]
没有限制图的偶部。在 (D1) 下，物理实投影 \(V=\Re(\eta U_A)\) 的单侧射流限制到 \(\Pi\) 仍不可能为零。

事实上，若限制为零，则正式级数关于 \(u\) 奇。以形式 \(u\) 阶数递推 Helmholtz 方程即可。因此在 \(A,RA\) 各自流体侧，\(V,-V\circ R\) 的射流一致。由下述同侧比较，它们在共同流体局部开集相等。内部解析性把相等关系推广至包含该开集的整个比较分支，(D1) 给两图相同射流。于是单壁定理引理 2 及其第 5 节原封不动给出矛盾。这里无需任何方向上的几何可达性。

当 \(H\) 平面无限阶时，(9) 全零仍给正式 \(u=0\) 零迹。于是排除 (9) 只需 **\(H\) 的 \(R\) 奇部** 遵守 (D1)，偶部即便比临界平坦速度慢也无妨。若 \(H\) 有非平面射流，则不声称从 (9) 到正式 \(u=0\) 零迹这一步普遍成立。

## 2. 拉回后的同侧比较问题

两个壁面 \(a=h_i(Y)\) 在 0 共切，正 \(a\) 指向双方流体。设 \(h=h_2-h_1\) 满足 (D1) 右端的绝对值界，两真实实标量 \(V_i\) 各在自己的流体侧光滑到壁、零迹、满足 Helmholtz，且在 0 单侧完整射流相等。目标是在 0 旁共同流体开邻域内 \(V_1=V_2\)。

首先 \(h\) 的一、二阶导数保留 \(C e^{-c_1 L(|Y|)}\) 型界。固定 \(Y\ne0\)，在半径 \(|Y|/2\) 盘，\(h\) 上界为 \(\epsilon=C e^{-c' L(|Y|)}\)。用阶 \(j=1,2\) 的有限差分，步长取 \(\epsilon^{1/(j+1)}\)。由有界的下一阶导数，微分绝对值为 \(O(\epsilon^{1/(j+1)})\)。步长及有限倍在小时都容于该盘。混合导数可由极化得到。

在第一流体侧定义
\[
 W(a,Y)=V_1(a,Y)-V_2(a+h(Y),Y).
\]
平移自动落入第二流体。缩小图盒消除上端限制。\(W\) 光滑到壁，迹为零，在 0 平坦。记 \(r=|(a,Y)|\)，有
\[
 (\Delta+k^2)W=
 -\big[2\nabla h\cdot\nabla_Y V_{2,a}
       +(\Delta_Y h)V_{2,a}+|\nabla h|^2 V_{2,aa}\big](a+h(Y),Y)
 =O(e^{-c_2 L(r)}),                                            \tag{D2}
\]
其中 \(h\) 各导数只在 \(Y\) 取值，且 \(|Y|\le r\)。

## 3. 倾斜权的边界估计

在第一流体取圆柱变量 \(t=-\log r,\ \omega=X/r\)，\(X=(a,Y)\)，乘积度量 \(dt^2+g_{S^2}\) 和测度 \(dt\,d\omega\)。圆柱微分以下标 \(c\) 表示，取
\[
 \varphi=t+\sqrt r+K a .
\]
壁上向流体外的法向 \(\nu\) 满足 \(\nu_a\le-1/2,\ |X\cdot\nu|\le C r^2\)。故选定充分大的 \(K\)，\(\partial_\nu\varphi\le0\)，圆柱度量下符号相同。对支撑在小的 \(0<r<r_0\)、允许到壁且壁迹为零的光滑 \(v\)，置 \(w=r^{1/2}v\)。恒等式
\[
 (\Delta_c-1/4+k^2r^2)w=r^{5/2}(\Delta+k^2)v
\]
给下述估计的缩放。对所有充分大实数 \(\tau\)，
\[
 \tau^3\int \sqrt r |e^{\tau\varphi}w|^2
 \le C \int e^{2\tau\varphi}r^5|(\Delta+k^2)v|^2 .            \tag{D3}
\]

为核对 (D3)，在本段省略圆柱下标，置 \(Z=e^{\tau\varphi}w\)，先省 \(k^2 r^2\)。共轭算子分成
\[
 S=\Delta+\tau^2|\nabla\varphi|^2-1/4,\qquad
 B=-2\tau\nabla\varphi\cdot\nabla-\tau\Delta\varphi .
\]
实值分部积分给
\[
\begin{aligned}
 2\langle SZ,BZ\rangle
 &=4\tau\int \nabla^2\varphi(\nabla Z,\nabla Z)
    +4\tau^3\int\nabla^2\varphi(\nabla\varphi,\nabla\varphi)Z^2\\
 &\quad-\tau\int(\Delta^2\varphi)Z^2
   -2\tau\int_{\partial}(\partial_\nu\varphi)|\partial_\nu Z|^2 .
\end{aligned}
\]
具体地，拉普拉斯与输运项的交叉中出现 \(2\tau\int\nabla\varphi\cdot\nabla|\nabla Z|^2\)。再次分部得到的体项同 \(-\tau\Delta\varphi\) 产生的梯度平方抵消，边界项用零切导合并成所列符号。乘法势和输运交叉留下乘法势沿 \(\nabla\varphi\) 的导数。

有 \(\nabla^2\varphi=\sqrt r\,dt^2/4+O_K(r),\ \nabla\varphi=\partial_t+O_K(\sqrt r),\ \Delta^2\varphi=O_K(\sqrt r)\)。三次项下界为 \(c\tau^3\int\sqrt r Z^2\)，边界非负。梯度负损失最多 \(C_K\tau\int r|\nabla Z|^2\)。分部积分
\[
 \int r|\nabla Z|^2=-\int rZ\Delta Z+\tfrac12\int (\Delta r)Z^2
\]
且 \(\Delta r=r\)。把 \(\Delta Z\) 换成 \(SZ\) 和乘法项，用 Cauchy 不等式得到损失至多
\(\frac12\|SZ\|^2+C'_K\tau^3\int r Z^2\)。缩小 \(r_0\)，增加 \(\tau\) 后，由 \(\|SZ+BZ\|^2\) 吸收。恢复 \(k^2r^2\) 的平方损失为常数倍 \(k^4\int r^4 Z^2\)，亦可吸收。由此得 (D3)。

给 \(W\) 加固定外截断和排除 \(r<\epsilon\) 的内截断，先固定 \(\tau\) 再令 \(\epsilon\to0\)。平坦性使内截断交换项消失。外截断只损失 \(C^{2\tau+2}\)。由 (D2) 和单壁定理第 2 节 (2) 后的初等上确界估计，
\[
 \sup_{r<r_0} r^{-\tau} e^{-c_2 L(r)}
 \le (C\tau\log(e+\tau))^\tau
\]
对大正整数 \(\tau\) 成立。因 \(-\log r\le\varphi\le-\log r+C\) 且圆柱测度下 \(r^5\) 可积，(D3) 右端有此类上界的平方。左端 \(\sqrt r\, w^2dt\,d\omega=r^{-3/2}v^2dX\)。因此
\[
 \|W\|_{L^2(G_1\cap B_\rho)}
 \le (C\rho\tau\log(e+\tau))^\tau
 \le C' e^{-c_3 L(\rho)}
\]
最后一步取 \(\tau=\lfloor\delta L(\rho)\rfloor\)，\(\delta>0\) 充分小。开半球型光滑图在小球中有一致正体积分数。对 \(B_{\rho/2}\) 中的点以半径 \(e^{-c_3 L(\rho)/4}\) 做均值估计，配合有界一阶导数，得到同型逐点界。两真解同时有定义处，\(V_2(a+h,Y)\) 与 \(V_2(a,Y)\) 之差为 \(O(|h|)\)，整段均在第二流体。故真差 \(D=V_1-V_2\) 在小共同流体满足
\[
                         |D(X)|\le C e^{-c_4 L(r)}.             \tag{D4}
\]
注意这里只使用平移比较函数来估计，以下对真差用齐次方程。

## 4. 法线复域

令 \(z=a+i b,\ \Re(1/z)>D_0\) 其中 \(D_0\) 充分大。由 \(a>D_0|z|^2,\ |h_i(Y)|\le C|Y|^2\)，每个 \((a,Y)\)，\(|Y|\le 2|z|\) 都有半径 \(c|z|^2\) 的球在两流体内。在这些球上 (D4) 以 \(|z|\) 代替 \(r\) 仍成立，允许减小常数。对真差做调和提升 \(e^{k\tau}D\) 并使用球内导数估计，得到任意固定阶导数在各中心同型指数界，有限逆幂损失吸入指数。

对任一固定笛卡尔导数 \(q=\partial^\alpha D\)，用 \(a\) 作参数，在横向平面求
\[
 T_{bb}=(\Delta_Y+k^2)T,\qquad
 T(a,0,Y)=q(a,Y),\quad T_b(a,0,Y)=i q_a(a,Y).
\]
在各 \(z\) 的参数邻域固定一套光滑截断延拓，截断支撑于上述横盘内且等于一至半径 \(3|z|/2\)。严格说，先固定中心 \(z_0\)，用 \(z_0\) 的盘和截断，再在足够小的参数邻域保持截断不动。解可由横向 Fourier 变换逐频率常微分方程取得。局部值只需半径 \(|b|\) 内数据。确实对 \(T\) 及固定横导数，能量密度
\[
 e_T=\tfrac12(|T_b|^2+|\nabla_YT|^2+|T|^2)
\]
的时间导数减去 \(\operatorname{div}_Y\Re(\overline{T_b}\nabla_Y T)\) 为 \((1+k^2)\Re(\bar T T_b)\)，受 \(C_k e_T\) 控制。通量模不超过 \(e_T\)，沿收缩圆盘积分并用 Gronwall 得有限传播，整个平面积分给有限时间 Sobolev 能量界，负时间同理。配合二维 \(H^2\) 控制点值和截断导数有限幂损失，得到
\[
 |T(a,b,0)|\le C_\alpha e^{-c_\alpha L(|z|)} .
\]
\(T_b-iT_a\) 满足同一波方程，在所需的初始横盘上两个数据皆零，第二个用到 \((\Delta_Y+k^2)q+q_{aa}=0\)。故 \(f_\alpha(z)=T(a,b,0)\) 全纯。不同延拓在相交参数域的最终值由有限传播一致。

如单壁定理第 2 节末段，把 \(f_\alpha(1/(D_0+w))\) 映到右半平面后应用 Jensen 与 Fatou，得 \(f_\alpha\equiv0\)。取实轴，所有固定阶真差导数同在一条正法线段上消失。内部解析性给所需共同开片，证明第 1 节。


# Chapter HT-author-spectrum-germ

# At one smooth crossing point, when must a convergent formal wall be the true exposed wall?

**Author result for the original single-plane CB problem.** Fix any $k>0$ and unit $d$, the sole coefficient-one wave $p=e^{ikd\cdot X}$ and the full complex FF4 column for the [original legal materials](../problem.md). We give a local necessary condition for matching at an exposed orthogonal crossing. There is no reflection, rotational, analyticity, or incidence alignment requirement on the actual walls. The estimates imposed at *one* point do not give a decision on general CB.

## 1. The point test

Suppose $A,B$ give the same column. Let $P$ be a transverse seam point with local common exterior sector in the unbounded common component $E$. Suppose $N_A(P)\cdot N_B(P)=0$. Place $P$ at zero, let $x$ be distance coordinate along $N_A(P)$ pointing into $G_A$, and $Y\in\mathbb R^2$ tangential. Write $\partial A$ as $x=h(Y)$ near zero and $T_{N-1}h$ for its Taylor polynomial at **zero** through degree $N-1$. Assume, on one fixed disk, for every positive integer $N$,
\[
    |h(Y)-T_{N-1}h(Y)|
           \le C^{N+1}N!\,(\log(e+N))^N\, |Y|^N .                           \tag{G1}
\]
No neighboring point is required to have this property. In particular no bound on derivatives of $h$ with varying order on that disk is assumed. A Gevrey-2 wall near the point suffices. The formal series of $h$ need not converge.

Suppose the graph of $\partial B$ over its tangent plane has a Taylor series at $P$ with positive convergence radius. Let $S$ be the **sum germ**, an analytic surface. There is no requirement on the rate of flatness of the true $B$ graph relative to $S$. Then

* $U_A$ is exactly zero on the connected local part of $S$ in $G_A$ adjacent to the crossing.
* The exposed $B$ wall equals $S$ on a full one-sided neighborhood of $P$ as a relative graph. Thus if the surface differs there arbitrarily close to $P$, the far fields differ.
* On either [half-turn template](core.md) this also excludes a formal sum surface with zero Gaussian curvature throughout a neighborhood. More generally any independent obstruction on a real exposed patch can be applied to this sum surface.

There is a useful weaker input on $B$. Suppose it has just a **formal analytic transverse arc** through $P$ along $N_A(P)$, meaning a real analytic curve $X(z)=(z,Y_*(z))$, $Y_*(0)=Y_*'(0)=0$, whose formal series lies on the graph of $\partial B$. Then $U_A(X(x))=0$ on that true arc for small positive $x$. If this real analytic arc can be continued within $G_A$ to an unbounded sequence, matching is impossible for the given plane, because $U_A=p+O(|X|^{-1})$ there. The arc need not be a subset of the actual $B$ wall.

Compare [the single exposed ray test](pressure-ray.md). That argument makes **no** quantitative assumption on $A$ but requires a faster-than-critical flat change of $B$ on its exposed side. Here only the Taylor germ of $B$ at one point is used. The case of a plane from [spectrum-point.md](spectrum-point.md), II, also has an alternative comparison hypothesis on $A$ and gives its actual local reflection, which we do not assert for curved $S$.

The proof is by approximation with *auxiliary local analytic Dirichlet problems*, using real errors on shrinking balls. No analyticity of a true solution through the rim, or controlled class of its full jet, is postulated. All approximations are of the true solution at the originally prescribed experiment.

## 2. Small analytic caps and actual real errors

Use $n_j=2^j$, $\ell_j=\log(e+n_j)$ and
\[
            r_j=\delta/(n_j\ell_j),\qquad h_j=T_{n_j-1}h
\]
for a fixed sufficiently small $\delta>0$. The ratios $r_{j+1}/r_j$ are bounded below by a positive constant and above by $1/2$. The following statements hold for large $j$ with positive constants independent of $j$.
\[
\begin{split}
 &\sup_{|Y|\le r_j,\;Y\ \mathrm{real}} |h_j-h|\le C e^{-c n_j},\\
 &|h_j(Y)|\le C |Y|^2 \qquad (Y\in\mathbb C^2,\ |Y|\le 4 r_j).             \tag{G2}
\end{split}
\]
For the first bound use (G1) and $n_j!\le n_j^{n_j}$. For the second, the homogeneous term of degree $m$ has real unit-sphere bound $C^{m+1}m!(\log(e+m))^m$ by (G1) along real rays at zero. Its complex bound costs only another constant to the power $m$ by the polarization formula for the symmetric multilinear form, with cost at most $2^m m^m/m!$ for complex unit arguments. The terms $m=0,1$ vanish. For $2\le m<n_j$ the remaining sum is bounded after division by $|Y|^2$ by a converging geometric series times a polynomial in $m$, since $m\log(e+m)|Y|\le4\delta$. This proves (G2).

Locally write $u=U_A$ and choose a fixed smooth extension $\tilde u$ through the true graph, preserving all boundary derivatives. The extension is only used for estimates. For example one may sum normal Taylor terms on the missing side with cutoffs successively small enough for convergence in each fixed order. Its Helmholtz residual vanishes on the true side and is Lipschitz up to and across the wall. In
\[
              D_j=B_{r_j}\cap\{x>h_j(Y)\}
\]
that residual has size $O(e^{-c n_j})$ by (G2). The same bound holds for $b_j(Y)=\tilde u(h_j(Y),Y)$ by the true zero trace. Solve
\[
         (\Delta+k^2)v_j=0\text{ in }D_j,\qquad
         v_j|_{\partial D_j}=\tilde u-b_j(Y).
\]
This has a unique energy solution by coercivity on the small domains, using zero extension for $H^1_0(D_j)$ and the ball Poincaré inequality. Its graph trace is zero. Moreover
\[
        \|v_j-\tilde u\|_{L^\infty(D_j)}\le C e^{-c n_j}.                     \tag{G3}
\]
Indeed for the real and imaginary differences compare both signs with a sufficiently large multiple of $e^{-c n_j}(2-|X|^2/r_j^2)$. The negative Helmholtz operator on this barrier dominates the residual. The weak comparison follows by testing with a positive part and the same coercivity. This proof uses no high derivatives of the error graph.

## 3. Uniform complex balls for the approximating fields

We verify that $v_j$ extends analytically from its fluid side into the complex ball $|X|<a r_j$ about zero with a bound independent of $j$, where $a>0$ is fixed. Rescale by $r_j$ and flatten the wall by $x=t+g(Y)$ in scaled coordinates, $g(Y)=h_j(r_jY)/r_j$. On a fixed small real half-ball $t>0$ the flattened solution $v$ is uniformly bounded, has zero trace on the flat face and solves
\[
    L v=(1+|\nabla g|^2)v_{tt}-2\nabla g\cdot\nabla_Y v_t+
       \Delta_Y v-(\Delta_Y g)v_t+(kr_j)^2 v=0 .                             \tag{G4}
\]
In the analytic coefficients the squares are ordinary sums of squares. The holomorphic bound in (G2) and Cauchy give bounds $C_0^{m+1}m!$ for derivatives of order $m$ of all coefficients. The principal coefficients differ uniformly little from the identity for large $j$. Smoothness up to the interior of this flat face follows by ordinary tangential difference quotients and (G4) recovering two normal derivatives, iterated locally. More explicitly, the divergence form of (G4) has the same principal matrix and a bounded constant zeroth term. Testing tangential differences against their cutoff squares times themselves bounds their gradients by the previous $H^1$ bounds and coefficient derivatives on a larger half-ball. Tangential differences have zero trace on the flat face. Passing to limits gives $H^1$ for each localized tangential derivative by induction, and (G4) then recovers all remaining derivatives. The initial uniform local $H^1$ bound follows by testing with a cutoff times $\bar v$ and using (G3).

For clarity we give the factorial bound rather than use a qualitative analyticity assertion. For a smooth $w$ zero on the flat face let $\|\cdot\|_r$ denote the $L^2$ norm on the half-ball of radius $r$ there. For $r$ bounded below by a fixed positive number and $r+\lambda$ in a fixed small half-ball,
\[
       \|D^2 w\|_r\le C\bigl(\|Lw\|_{r+\lambda}
           +\lambda^{-1}\|Dw\|_{r+\lambda}+\lambda^{-2}\|w\|_{r+\lambda}\bigr).
\]
Multiply by a radial cutoff between the radii, extend oddly across the flat face and use the whole-space estimate of second derivatives by the Laplacian from Fourier transformation. The odd extension of a smooth zero-trace function is $H^2$ locally, with no measure on the plane in the second derivatives. The small principal error is absorbed, and expanding the cutoff terms gives the estimate.

Fix $R_*$ small enough. For $R_*/2\le r<R_*$, $d_*=R_*-r$ and each derivative of total order $m$ with $p$ normal derivatives we claim
\[
       \|\partial_t^p\partial_Y^\alpha v\|_r
                \le A B^m K^p m!\,d_*^{-m},\qquad |\alpha|+p=m .           \tag{G5}
\]
Choose $K$ large fixed first, then $B$ large and $A$ for the initial orders zero and one. Induct on $m$, and within $m$ on $p$. For $p\le1$ and $m\ge2$ use the second derivative estimate on a pure tangential derivative of order $m-2$, with $\lambda=d_*/m$. The cost of shrinking the gap in previous orders is at most $(1-1/m)^{-(m-1)}\le e$. After division by the target bound, the cutoff terms cost $C K^2(B^{-1}+B^{-2})$. The commutators cost at most
\[
                 C K^2\sum_{j'=1}^{m-2}(C_0/B)^{j'} ,
\]
enlarging $C_0$ if needed. Indeed the sum of multi-binomial factors at derivative order $j'$ is $\binom{m-2}{j'}$ and $\binom{m-2}{j'}j'!(m-j')!\le m!$. The differentiated solution in those terms has at most two normal derivatives. Lower order terms satisfy the same bounds.

For $p\ge2$ differentiate (G4) $m-2$ times using $p-2$ normal derivatives and isolate the order-$m$ term with $p$ normal derivatives. Its coefficient is at least one. Other order-$m$ terms have strictly fewer normal derivatives and cost $C/K$ in (G5). The coefficients depend only on $Y$, so all commutators involve at most $p$ normal derivatives and cost $C\sum_{j'\ge1}(C_0/B)^{j'}$, with the lower order undifferentiated coefficient terms costing $O(1/B)$. The choices of $K,B$ close the induction. Thus (G5) holds uniformly. Sobolev embedding after a fixed further shrink gives pointwise $C^{m+1}m!$ bounds, absorbing a fixed number of extra factorial factors into the exponential. Taylor's formula on the half-ball and convergence in a full complex ball give the asserted extension. Undoing the flattening costs a uniform shrink by (G2), and then undoing the rescaling gives $|X|<a r_j$.

In particular this argument pays for the analytic collar of each auxiliary cap. It makes no such claim about the genuine wall.

## 4. Coherence of the analytic caps at the edge

The analytic extensions satisfy, with a smaller fixed $a_1>0$,
\[
       \sup_{|X|<a_1 r_j,\ X\in\mathbb C^3}
               |v_{j+1}-v_j|\le C e^{-c_1 n_j}.                            \tag{G6}
\]
Indeed, after scaling by $r_j$ the difference is uniformly holomorphic and bounded on a fixed complex ball by §3. It is exponentially small on a fixed real box in that ball on the positive $x$ side by (G2)–(G3). Here is the extrapolation argument. Take the real box $\lambda([1,2]\times[-1,1]^2)$ and the complex ball of radius $\lambda$ for a sufficiently small fixed $\lambda>0$. A polynomial of degree $\le m$ is bounded on the latter by $C_*^{m+1}$ times its real box bound, with $C_*$ independent of $\lambda$. This follows by tensor Chebyshev expansion on the rescaled real box. Each coefficient is bounded by eight times the real supremum by cosine integration, and the one-dimensional polynomials on the fixed complex target grow at most exponentially by their recurrence. The Taylor polynomial of order $m$ of the bounded holomorphic difference about zero has error $\le C(C'\lambda)^{m+1}$ on both sets by the original fixed complex radius. First make $C_*C'\lambda<1/2$ and then take $m=\lfloor c' n_j\rfloor$ with $c'>0$ small compared to the exponent in (G3). This gives (G6).

For each derivative order, the Taylor coefficients of $v_j$ at zero therefore converge, since at each fixed degree the Cauchy losses in (G6) are only powers of $r_j^{-1}$. They converge to the actual one-sided jet of $u$. To check this, for each fixed $m$ all derivatives through $m+1$ of $v_j$ on the smaller ball $|X|<a_1 r_j/2$ are bounded uniformly in $j$ by the telescoping series of (G6) and Cauchy estimates. Their coefficients at zero differ from the limits by $O_m(e^{-c_1n_j/2})$. Evaluate the Taylor formula through order $m$ at $X=r_j V$ on a fixed small open set of real $V$ with $V_x>0$. By (G3) the value is that of $u$ up to an exponentially small error. Comparing the two asymptotic polynomials successively in increasing powers of $r_j$ gives agreement at each degree on the open set, hence as polynomials. This proves the assertion, without differentiating a small sup norm error across a moving wall.

Here is the use of convergence of the **formal** second graph. Let $\mathcal X(\zeta)$ be any analytic chart through zero, one or two parameters, whose formal composition with the true jet of $u$ vanishes. Let $g_j=v_j\circ\mathcal X$. For a fixed small $a_2>0$ these functions are uniformly bounded on $|\zeta|<a_2 r_j$ and
\[
       |g_{j+1}-g_j|\le C e^{-c_1 n_j}
                  \quad (|\zeta|<a_2 r_j)
\]
by (G6) after a fixed shrink. Each coefficient of $g_j$ tends to zero by the preceding jet identification. We claim that
\[
              |g_j(\zeta)|\le C e^{-c_2 n_j},\qquad
                              |\zeta|\le a_2 r_j/4 .                        \tag{G7}
\]
To prove this, restrict to each complex line of unit direction in parameter space. For $m\le\epsilon_0 n_j$ sum the successive differences of the degree $m$ coefficients from $j$ to infinity. Cauchy on radius $a_2r_l/2$ at stage $l$ bounds the value of that homogeneous term on the requested disk by
\[
     C\sum_{l\ge j} e^{-c_1 n_l}(r_j/(2r_l))^m .
\]
Since $\log(r_j/r_l)\le C_1(l-j)$ and $n_l=2^{l-j}n_j$, choose $\epsilon_0$ sufficiently small so this is $O(e^{-c_1 n_j/2})$. The tail $m>\epsilon_0 n_j$ is exponentially small by the uniform analytic bound for $g_j$ at its own scale. Summation proves (G7). The control through a positive fraction of $n_j$ is needed here. Merely knowing each fixed coefficient tends to zero would not suffice.

For our two applications the formal composition vanishes because the two physical fields have the same one-sided jets at $P$. Indeed they agree on $E$ by Rellich and unique continuation, and all their derivatives agree there and have limits to $P$ by the smooth own-wall regularity. The physical $B$ trace vanishes on its entire wall. Thus the formal jet of $u$ vanishes on the analytic sum surface or on the specified formal arc.

## 5. A genuine complex normal direction

Use the chart $\mathcal X(z,s)=(z,Y(z,s))$ of $S$ with $s$ tangential along the seam direction at zero and $Y(z,0)=O(z^2)$. This is possible because $N_A(P)$ is tangent to $S$. In the arc version omit $s$ and use $Y=Y_*(z)$. For each fixed integer $m\ge0$ in the surface case and $m=0$ in the arc case, consider the real function on small positive $x$
\[
                    f_m(x)=
                  \left.\partial_s^m u(\mathcal X(x,s))\right|_{s=0}.
\]
We show it extends holomorphically to $\Re(1/z)>D$ for fixed large $D$ and satisfies
\[
             |f_m(z)|\le C_m \exp[-c_m\Phi(1/|z|)],
                \qquad \Phi(v)=v/\log(e+v).                               \tag{G8}
\]
The full half-plane after inversion, without a fixed loss of aperture, matters here.

Write $z=x+i\tau$. Then $x>D|z|^2$. For $|Y|\le 3|z|$ real, the disk at this $x$ has a physical collar of radius $c_0 x$ inside $G_A$ by $h(Y)=O(|Y|^2)$. The same is true in $D_j$ by (G2) when $4|z|<r_j$. Choose the largest $j$ with $|z|\le a_3 r_j$ for sufficiently small fixed $a_3$. Then $|z|\asymp r_j$ and $n_j\asymp\Phi(1/|z|)$. All the stated real disks with their collars fit in $D_j$ and in the analytic ball of §3. By (G3) the true difference $w=u-v_j$ solves Helmholtz on these real collars with supremum $C e^{-c n_j}$.

For completeness the following continuation works directly with the true field, and with this difference for its bound. On the disks the functions $w$ and any fixed number of their derivatives extend holomorphically in the two base coordinates to imaginary shifts of size $c_4 x$, with estimates $C_m x^{-C_m} e^{-c n_j}$. This follows by lifting $w$ by the factor $e^{kt}$ in one new variable to a harmonic function and using the Poisson formula on balls of radius $c_0x/2$. The complexified kernel is uniformly bounded after scaling to unit radius on a fixed smaller complex ball, and its differentiated bounds lose only fixed powers of the scale. The extensions agree on overlaps. For $u$ alone the same applies without the small factor.

For any such small imaginary base shift solve the wave Cauchy problem in the real base coordinates
\[
        V_{\tau\tau}=(\Delta_Y+k^2)V,\qquad
        V(x,0,Y)=w(x,Y),\quad V_\tau(x,0,Y)=i w_x(x,Y),                       \tag{G9}
\]
using the shifted data. By finite propagation only the disk of radius $|\tau|$ around the evaluation center is used. There is room for differentiation in the parameters, using any local smooth cutoffs outside that disk. The differences $V_\tau-iV_x$ and the imaginary-shift derivatives minus $i$ times the corresponding real-base derivatives solve the same wave equation with zero data on the disk, by Helmholtz and the base holomorphy. They vanish. Thus the resulting values are holomorphic in $z$ and the base argument on the indicated open set. The solution for $u$ gives the continuation from real points. For $v_j$ the construction coincides with evaluation in its complex ball by wave uniqueness, since the holomorphic continuation solves (G9). The solution for their difference and every fixed base derivative is bounded at the evaluation points by
\[
                        C_m |z|^{-C_m}e^{-c n_j} .
\]
Indeed a base cutoff at a fixed multiple of $|z|$ equal to one on the backward disk costs powers of $|z|^{-1}$ only, and $x>D|z|^2$. Apply the wave energy after a fixed number of derivatives and Sobolev embedding on the base. The energy of $|V_\tau|^2+|\nabla_Y V|^2+|V|^2$ on a shrinking unit-speed disk has nonpositive flux term and its remaining derivative is bounded by a constant times the energy. This gives finite propagation and the fixed-time bounds in both signs of time. Full-base existence follows by Fourier transformation of cutoff data.

Since $|\Im Y(z,0)|\le C|z|^2$, the evaluation at $Y(z,0)$ fits these estimates by choosing $D$ large. The real center is also $O(|z|^2)$. Taking any fixed number of $s$ derivatives at $s=0$ uses just finitely many of the base derivatives and bounded chart derivatives. On the other hand (G7) and the Cauchy estimate in $s$ for the cap give
\[
       |\partial_s^m g_j(z,0)|\le C_m r_j^{-m} e^{-c_2 n_j}
\]
after fixing $a_3$ small. Adding the bounds proves (G8). The continuation is of the same true function on all scales. The changing index $j$ is only used in the estimates.

By (G8), $F(w_*)=f_m(1/w_*)$ is bounded holomorphic on $\Re w_*>D$ and must be zero. To see this without invoking an endpoint asymptotic uniqueness theorem, suppose $F(w_0)\ne0$ at some real $w_0>D+1$. Map the unit disk to this smaller half-plane by
\[
          w_*=D+1+(w_0-D-1)(1+\zeta)/(1-\zeta).
\]
Divide by a constant so the modulus is at most one. The circular means of the negative logarithm of the modulus are bounded by its finite value at the center by subharmonicity of the logarithm. But at boundary angles $\theta\ne0$ the values lie on the line $\Re w_*=D+1$ interior to the original half-plane. There the negative logarithm is bounded below by $c'\Phi(1/|\theta|)-C'$ near zero. The integral diverges, contradicting Fatou. Thus every $f_m$ is zero.

## 7. Every transverse angle with its own pointwise rate

The preceding result has the following oblique version. Let $e$ be a unit tangent of the analytic comparison curve into the $A$ fluid, or in the surface case the unit projection of $N_A(P)$ onto the tangent plane of $B$. Write
\[
      \alpha=\arccos(e\cdot N_A(P))<\pi/2,\qquad
      \beta=\pi/2-\alpha,\qquad q=\pi/(2\beta).
\]
Replace (G1) by
\[
 |h(Y)-T_{N-1}h(Y)|
       \le C^{N+1}\big[N!\,(\log(e+N))^N\big]^{1/q}|Y|^N .                 \tag{G10}
\]
Keep the formal analytic germ hypothesis on $B$ or the single analytic formal arc with this tangent. Then the corresponding conclusions of §1 hold at this crossing. In the surface case if the field vanishes on the analytic comparison patch, the proof of §6 now uses a narrow real cone about $e$ instead of $N_A(P)$. In particular no rational-angle restriction other than strict transversality is needed for this implication.

Here are the changes. Use $r_j=\delta(n_j\ell_j)^{-1/q}$ instead. The bound (G2) follows by the same argument with $(m\log(e+m))^{1/q}|Y|$ in the homogeneous term estimate. The ratios of successive radii remain uniformly above zero and below one for fixed $q$. Sections 2–4 go through with unchanged exponential bounds in $n_j$. The degree estimates there use only those geometric radius ratios. At $|z|\asymp r_j$ one now has $n_j\asymp\Phi(|z|^{-q})$.

Parametrize the comparison by $\mathcal X(z,0)=ze+O(z^2)$ with real Taylor coefficients, writing its real and imaginary parts as $U$ and $V$ at each $z$. We use the bent sector of [pressure-ray.md](pressure-ray.md), §2,
\[
          z=\zeta-D\zeta^2,\qquad |\arg\zeta|<\beta .
\]
Take $D$ large and then the radius small. For $n=N_A(P)$ one has
\[
 n\cdot U-|n\times V|\ \ge\
 |\zeta|\cos(|\arg\zeta|+\alpha)
      -D|\zeta|^2\cos(2|\arg\zeta|+\alpha)-C|\zeta|^2 .
\]
The linear coefficient is nonnegative, and the cosine in the quadratic term equals $-\sin\beta$ at the edge directions. Thus the left side can be made at least any prescribed constant times $|\zeta|^2$. Choose it to dominate the errors from the real walls in (G2) and $h(Y)=O(|Y|^2)$, for real points of size at most $4|\zeta|$.

For $V\ne0$ use (G9) **in the direction $V/|V|$**, centered at $U$, with the base plane perpendicular to $V$ and time $|V|$. The full real disk
\[
               \{U+Y':Y'\perp V,\quad |Y'|\le |V|\}
\]
has normal height at least the displayed lower bound, so the disk with a collar of radius $c|\zeta|^2$ is in the two genuine comparison fluids $G_A$ and $D_j$ at scale $|\zeta|\asymp r_j$, choosing the same sufficiently small $a_3$. For $V=0$ use the real value. Local holomorphic dependence on the *complex point* matters now because the direction varies. We spell out why the evaluations are coherent.

At a fixed $U+iV$, the entire family of disks for the segment $U+i tV$, $0\le t\le1$, has the same positive collar. Keep this direction fixed and allow a tiny complex displacement of the evaluation point. Translate the Cauchy direction coordinate and the base real coordinates by the real parts of that displacement, and make the remaining small imaginary base translation by the local harmonic Poisson formula of §5. The wave argument with the fixed axis gives a holomorphic extension to a neighborhood of the entire segment, with Cauchy–Riemann identities in all three coordinates. It agrees with the real solution near $U$. A sufficiently close point $U'+iV'$ has its own segment entirely in that neighborhood. Its evaluation along its own axis agrees with the first one by uniqueness of analytic continuation along the nearby segment starting at the real $U'$. The same reasoning uses a real ball when $V=0$. This proves local holomorphy and consistency, allowing differentiation in the comparison parameter $s$. It uses only the small-real-disk condition at every evaluation, not a rotation of the measured experiment.

The energy estimate now uses a cutoff on the disk with transition width $c'|\zeta|^2$ rather than a fixed multiple of the disk radius. Its losses and the local complex derivative losses are still only fixed powers of $|\zeta|^{-1}$ for each fixed order. Thus (G3), (G7) and the wave bound give
\[
       |f_m(\zeta-D\zeta^2)|
                     \le C_m\exp[-c_m\Phi(|\zeta|^{-q})]
\]
throughout the bent sector, with $f_m$ now defined via $\mathcal X(z,s)$. Substitute $\zeta=w_*^{-1/q}$ on the right half-plane $\Re w_*>D_1$ with the principal branch, $D_1$ large. The same disk-mean contradiction proves vanishing. This establishes (G10), with the real power and logarithmic loss depending on the actual crossing angle. The orthogonal rate in (G1) is recovered at $q=1$.


# Chapter sp5-circle

# A complete circle of two spherical zero sheets forces finite azimuthal spectrum

This argument uses local analytic data on the whole intersection circle. It allows other material outside either ball, with no global spherical envelope. The local obstruction and the additional effect of going around a complete circle are distinct. The companion **sp5-local.md** gives analytic local solutions when the circle is not required.

## 1. Statements and normalizations

Use coordinates \((x,\rho,y)\) about the \(x\)-axis, with \(\rho>0\) the transverse radius and \(y\) the azimuth of period \(2\pi\). Fix \(b>0,\ c_0>0\). Let
\[
  \Gamma=\{x=0,\ \rho=b\},\qquad
  \Sigma_\pm=\{x^2+\rho^2-b^2=\pm2c_0 x\},\qquad
  \alpha=\arctan(b/c_0)\in(0,\pi/2).
\]
Thus \(\Sigma_\pm\) are distinct mirror spheres. For any fixed \(K>0\), suppose a complex or real analytic solution \(U\) of \((\Delta+K^2)U=0\) exists in a neighborhood of **all** of \(\Gamma\), and vanishes on both spherical sheets there. Then \(U\) in a smaller circular tube is a finite Fourier polynomial in \(y\). A mirror-even solution with just one of these zero sheets automatically has the other. No parity is required if both sheets are given.

Consequently these local data on the whole circle are impossible for the actual exterior total of a unit incident plane with wave vector having nonzero transverse component, plus a true outgoing scattered wave, if the tube solution agrees with that total on any nonempty open subset of its connected exterior. The same impossibility holds for any fixed nontrivial real phase projection of such a total. In particular this includes a plane parallel to the mirror \(x=0\). Neither a complete sphere free of attachments nor any control on the obstacle outside the tube is assumed. The hypothesis about an entire circular tube is essential to the Fourier argument. If a genuine wall is spherical on an open neighborhood of this compact circle, local analytic continuation across each clear Dirichlet sphere patch supplies such a tube for the field itself, by spherical continuation or analytic boundary regularity; one still needs the second zero sheet or the mirror symmetry there.

Locally on an arc, decompose the solution into its even and odd parts under \(x\mapsto-x\). On a smaller mirror-invariant neighborhood each part still vanishes on both sheets. The following apply separately to each nonzero part. A rational angle \(\alpha/\pi=p/q\) in lowest terms is necessary. In the even case \(q\) must be even. The leading meridian degree \(n\) is congruent to \(q/2\) modulo \(q\) for an even part, and to zero modulo \(q\) for an odd part. The leading amplitude \(A(y)\) must solve
\[
 P_n(L,\mathcal D;\alpha) A=0,\qquad
     L=b^2 K^2,\qquad \mathcal D=\tfrac14+\partial_y^2.           \tag{Sph1}
\]
The polynomial below has exact degree \(d=\lfloor(q-3)/2\rfloor\) in its second variable for \(L\ne0\). Thus (Sph1) is a nontrivial constant-coefficient obstruction of order \(2d\), and \(q=3,4\) give absolute local exclusion. The whole-circle result follows by proving that among integer pairs \((n,j)\), \(n\ge1,\ j\in\mathbb Z\), only finitely many can satisfy
\[
                    P_n(L,\tfrac14-j^2;\alpha)=0 .               \tag{Sph2}
\]

## 2. The local recurrence

Put \(\zeta=x+i\rho\), \(w=(\zeta-ib)/(\zeta+ib)\), \(z=\bar w\), and regard \(w,z\) as independent variables in convergent power series. The inverse map is \(\zeta=i b(1+w)/(1-w)\). In particular
\[
 x=\frac{-2b\Im w}{|1-w|^2},\quad
 \rho=\frac{b(1-|w|^2)}{|1-w|^2},\quad
 x^2+\rho^2-b^2=\frac{4b^2\Re w}{|1-w|^2}.
\]
The mirror interchanges \(w,z\), and the two sheets give diameters of angles \(\mp\alpha\) modulo \(\pi\). The function \(V=\sqrt\rho\,U\) satisfies
\[
  \partial_w\partial_z V+
  \left[\frac{L}{(1-w)^2(1-z)^2}
                  +\frac{\mathcal D}{(1-wz)^2}\right] V=0 .     \tag{Sph3}
\]
Indeed conjugating the radial part by \(\sqrt\rho\) leaves \(\mathcal D/\rho^2\) in the meridian equation, and the conformal scale squared is \(4b^2/|1-w|^4\). The factor four in the complex Laplacian then gives (Sph3).

For one nonzero parity part take its first nonzero homogeneous meridian degree \(n\), with coefficients viewed as functions on an open \(y\)-interval. It is positive since the field vanishes on the circle. Its homogeneous polynomial is harmonic by (Sph3), hence is \(A(y)(w^n+z^n)/2\) in the even case or \(A(y)(w^n-z^n)/(2i)\) in the odd case. Evaluation at angle \(\alpha\) forces \(\cos(n\alpha)=0\) or \(\sin(n\alpha)=0\), respectively, proving the rationality and congruences. Here \(q\ge3\).

Use \(D\) temporarily for a scalar indeterminate in place of \(\mathcal D\). We compute the residual from one branch \(w^n H(w,z)\), with \(H=\sum h_{ij}w^i z^j\), \(h_{00}=1,\ h_{0j}=0\) for \(j>0\). Symmetrize by adding the interchanged branch and dividing by two in the even case, or subtracting it and dividing by \(2i\) in the odd case. For either part, all higher pure coefficients can thus be assigned by \(h_{r0}\), and all mixed terms are uniquely fixed by (Sph3). This follows directly by solving for the coefficient with both powers positive from terms two or more degrees earlier. For \(i,j\ge1\) the branch recursion is
\[
  (n+i)j h_{ij}
     =-L\!\!\sum_{a=0}^{i-1}\sum_{b'=0}^{j-1}
                (i-a)(j-b') h_{a b'}
       -D\!\sum_{\ell=1}^{\min(i,j)}\ell h_{i-\ell,j-\ell}.      \tag{Sph4}
\]
The shift of the pure power by \(n\) causes no omission: the right side has a factor \(w^n\) before integrating once in each variable.

Write \(S_\ell=\sin(\ell\alpha)/\sin\alpha\) for all integers \(\ell\), with \(S_0=0\). In degree \(n+r\) the normalized trace on the diameter of angle \(\alpha\) is
\[
                         \sum_{i+j=r} S_{i-j} h_{ij}.             \tag{Sph5}
\]
The removed factor is \(-\sin(n\alpha)\sin\alpha\) for the even branch and \(\cos(n\alpha)\sin\alpha\) for the odd branch. In degrees \(1\le r<q\), solve (Sph5) equal to zero by choosing \(h_{r0}\), since \(S_r\ne0\). In degree \(q\) this last pure term drops out, and we define
\[
                 P_n(L,D;\alpha)=\sum_{i+j=q} S_{i-j}h_{ij}.     \tag{Sph6}
\]
For a leading amplitude \(A(y)\) the same entries act as polynomials in \(\mathcal D\) on \(A\); before degree \(n+q\) there is no other free amplitude. Thus (Sph1) follows. All coefficients belong to \(\mathbb Q(\cos\alpha)\), since \(S_1=1\) and \(S_{r+1}=2\cos\alpha\, S_r-S_{r-1}\).

## 3. Exact highest derivative, including the lower boundary corrections

Every factor of \(L\) or \(D\) costs at least two in the shifted degree \(i+j\). Terms purely in \(D\) are radial multiples of \(w^n\) before symmetrizing and give zero trace in (Sph5); all intervening pure boundary corrections vanish for this radial equation. In even shifted degree \(2m\), terms of total parameter degree \(m\) likewise use only the constant part of the potential and are radial multiples. Therefore \(P_n\) is divisible by \(L\), with total degree at most \(m-1\) for \(q=2m\), at most \(m\) for \(q=2m+1\). We prove
\[
 \begin{array}{ll}
 q=2m:\quad [LD^{m-2}]P_n
       =(-1)^{m-1} S_2\,\dfrac{n\,n!\,m(n+m)}{(n+2m-1)!},\\[4pt]
 q=2m+1:\quad [LD^{m-1}]P_n
       =(-1)^m\,\dfrac{n\,n!}{(n+2m)!}.                          \tag{Sph7}
 \end{array}
\]
Both are nonzero. This proves the asserted exact degree also for every fixed small \(n\).

For that coefficient there is a single \(L\) insertion. In the even case the two extra spatial degrees beyond the minimum must come from \(3L(w^2+z^2)\); radial terms give zero and one extra degree cannot be supplied by a radial factor. In the odd case the single extra degree must come from \(2L(w+z)\). All remaining insertions are the constant term \(D\). This counting is unchanged by solving for a pure coefficient in (Sph5), since such a replacement preserves the degree. With just one \(L\) insertion the response splits into the forced mixed terms without pure boundary corrections and the homogeneous responses to those corrections, propagated using the constant potential \(D\).

Let \((a)_j=a(a+1)\cdots(a+j-1)\), \((a)_0=1\). For angular starting power \(k\) the constant-potential radial coefficients in \(u=wz\) are \((-D)^j/(j!(k+1)_j)\), by (Sph4). Compute the forced trace first. For \(q=2m\) use degrees \(2s,\ s\ge2\), divide out \(LD^{s-2}\), and consider the coefficients with \((i,j)=(s+1,s-1)\) and \((s-1,s+1)\). The two forced coefficients before taking their difference are
\[
 \frac{3(-1)^{s-1}\sum_{k=0}^{s-2}(n+k+1)(n+k+2)}
                   {(s-1)!(n+1)_{s+1}},\qquad
 \frac{3(-1)^{s-1}\sum_{k=0}^{s-2}(k+1)(k+2)}
                   {(s+1)!(n+1)_{s-1}} .
\]
Indeed \(k\) counts the constant \(D\) steps before the \(L\) step. In the first term the shift by \((3,1)\) skips \(n+k+1,n+k+2\) in the first denominator sequence; in the second the shift by \((1,3)\) skips \(k+1,k+2\) in the other sequence. The difference simplifies to
\[
               g_s=\frac{(-1)^{s-1}n(2n+s+2)}
                                      {(s-2)!(n+1)_{s+1}} .
\]
The normalized forced trace is \(S_2 g_s\). In the odd case use shifted degrees \(2s+1,\ s\ge1\), divide out \(LD^{s-1}\), and use shifts \((2,1)\) and \((1,2)\). The corresponding difference is
\[
  g_s=\frac{2(-1)^s\sum_{k=0}^{s-1}(n+k+1)}{s!(n+1)_{s+1}}
        -\frac{2(-1)^s\sum_{k=0}^{s-1}(k+1)}{(s+1)!(n+1)_s}
      =\frac{(-1)^s n}{(s-1)!(n+1)_{s+1}},
\]
now with angular factor \(S_1=1\).

To include the boundary feedback let \(\beta=0,1\) for the even and odd cases respectively, and set \(k_0=n+\beta\). At the indicated powers of \(L,D\) the transfer of a normalized pure trace inserted in shifted degree \(2s+\beta\) to degree \(2t+\beta\) is
\[
       T_{ts}=\frac{(-1)^{t-s}}{(t-s)!(k_0+2s+1)_{t-s}},
       \qquad t\ge s .
\]
This is the same radial recursion, now about the corrected pure power. Its unit lower triangular inverse is
\[
        (T^{-1})_{ts}=
             \frac{(k_0+t+s-1)!}{(t-s)!(k_0+2t-1)!}.
\]
For \(t>s\) the product entry in \(T^{-1}T\) reduces, up to a constant, to the alternating binomial sum in \(j=s,\ldots,t\) of \((k_0+t+j-1)!/(k_0+s+j)!\), a polynomial of degree \(t-s-1\), hence zero. Diagonal entries are one. The pure corrections cancel all traces before the final degree and have no free trace at the final degree. Applying \(T^{-1}\) therefore gives the surviving trace as the last component of \(T^{-1}g\), times the stated angular factor.

For the even case the resulting sum, after removing \(S_2 n\,n!/(n+2m-1)!\), is
\[
 \sum_{s=2}^m
 \frac{(-1)^{s-1}(2n+s+2)(n+s+2)_{m-2}}{(s-2)!(m-s)!}
                         =(-1)^{m-1}m(n+m).
\]
For example put \(j=s-2,\ M=m-2\); the polynomial is
\((n+j+4)_{M+1}+(n-M)(n+j+4)_M\).
Use \(\Delta(x)_a=a(x+1)_{a-1}\) for the forward difference. In the odd case, after removing \(n\,n!/(n+2m)!\), the sum is
\[
          \sum_{s=1}^m
           \frac{(-1)^s(n+s+2)_{m-1}}{(s-1)!(m-s)!}
                          =(-1)^m .
\]
This proves (Sph7), with the intermediate pure terms retained.

## 4. The joint high-order polynomial after exact removal of the radial term

Instead of sending only \(n\) or only the azimuthal order to infinity, put \(D=-\gamma n^2\). In this section \(L\ne0\) may be any fixed complex number, and \(\gamma\) may be complex. We prove
\[
 -\frac nL P_n(L,-\gamma n^2;\alpha)=
       J_q(\gamma;\alpha)+O_{q,\alpha,L}\big(n^{-1}(1+|\gamma|)^d\big),
                 \qquad d=\lfloor(q-3)/2\rfloor .                \tag{Sph8}
\]
In particular the bound also holds when \(|\gamma|\) is unbounded. Let \(U_*=WZ\) in two formal coordinates \(W,Z\), and let \(\ell=\ell(U_*)\) be the unique power series with
\[
             \ell=1+U_*\ell(\ell-1+\gamma).
\]
Define
\[
 \begin{split}
   A_{ab}(\gamma)&=[W^a Z^b]\,
       \frac{U_*\ell^2}{(1-W\ell)^2(1-Z\ell)^2},\\
   J_q(\gamma;\alpha)
       &=\sum_{\substack{a>b\ge1\\a+b=q}}
                  (1/b-1/a)\,S_{a-b}\,A_{ab}(\gamma).             \tag{Sph9}
 \end{split}
\]
The use of \(b\) as a summation index is local to these coefficient formulas.

For a proof use \(u=wz\) and remove the **exact** regular radial series \(F_n(u)\) for \(D/(1-u)^2\) from the branch:
\[
 w^n H=w^n F_n(u) B(w,z),\qquad
   uF_n''+(n+1)F_n'+\frac{D}{(1-u)^2}F_n=0,\quad F_n(0)=1 .
\]
All manipulations may be truncated at shifted degree \(q\). The normalized trace operation (Sph5) commutes with multiplication by a radial series, as multiplication by \(u^j\) preserves \(i-j\). Thus all preceding zeros and the first residual at degree \(q\) are unchanged by removal of \(F_n\). With \(r_n=uF_n'/(nF_n)\), \(E_w=w\partial_w,\ E_z=z\partial_z\), the equations become
\[
 \begin{split}
     r_n+r_n^2+\tfrac1n u r_n'&=\gamma u/(1-u)^2,\\
  \left( \tfrac1n E_wE_z+(1+r_n)E_z+r_n E_w\right) B
        &=-\tfrac Ln\,\frac{u}{(1-w)^2(1-z)^2} B .               \tag{Sph10}
 \end{split}
\]
Here \(r_n(0)=0\). For fixed \(\gamma\), through every fixed degree
\[
     r_n=r+O(n^{-1}),\qquad
     r=(g-1)/2,\qquad g=\sqrt{1+4\gamma u/(1-u)^2},
\]
taking the unit branch of the square root. This follows coefficientwise from the first equation, whose linear multiplier in power \(u^j\) is \(1+j/n\). For the second equation the multiplier on a mixed term \(w^i z^j\), \(j>0\), is \(j(1+i/n)\); all \(r_n\) terms act from strictly lower degree. Pure powers \(w^i\), \(1\le i<q\), are determined by the same boundary equations (Sph5). The free pure power at \(q\) is irrelevant and may be set to zero. Consequently, on this finite range, all coefficients are analytic in \(1/n\) near zero for every fixed \(\gamma\). At \(1/n=0\) they give \(B=1\) by the triangular equations. Write \(B=1+n^{-1} B_1+O(n^{-2})\). Then
\[
             ((1+r)E_z+r E_w)B_1
                         =-L\,\frac{u}{(1-w)^2(1-z)^2}.          \tag{Sph11}
\]
In particular no uncontrolled positive powers of \(n\) from derivatives of \(F_n\) remain.

Make the formal change \(w=W\ell(U_*),\ z=Z\ell(U_*)\). It is tangent to identity and radial. Its identity
\[
          1/\ell+U_*\ell=1+(1-\gamma)U_*
\]
gives \(u=U_*\ell^2\) and
\[
      \frac{(1+u)^2}{u}
                =\frac{(1+(1-\gamma)U_*)^2}{U_*},\qquad
      \frac{d\log u}{d\log U_*}=g(u).
\]
For the last equality differentiate the first one, using
\((1-u)^2/u+4\gamma=(1-(1-\gamma)U_*)^2/U_*\) and the unit branch at zero. Thus \(Z\partial_Z\log w=(g-1)/2\), \(Z\partial_Z\log z=(g+1)/2\). The transport operator on the left of (Sph11) is exactly \(Z\partial_Z\) in the new variables. The coefficients of \(B_1(W\ell,Z\ell)\) with \(Z\)-power \(b\ge1\) are therefore \(-L A_{ab}/b\). The holomorphic powers of \(W\) alone cannot contribute at degree \(q\) because \(S_q=0\). To see that the degree-\(q\) trace has been preserved, each normalized trace coefficient of degree \(r\) under the substitution is multiplied by \(\ell^r\) at that degree and above. Lower positive degrees already have zero normalized trace, and \(\ell(0)=1\). This also explains why the pure corrections for the lower boundary equations have not been discarded. Pairing \(a,b\) and \(b,a\) in the degree-\(q\) trace now gives (Sph9) and (Sph8) for each fixed \(\gamma\).

For a precise polynomial and uniform bound, expand
\[
      A_{ab}=\sum_{j=0}^{\min(a,b)-1}
         (a-j)(b-j) [U_*^j]\ell^{a+b-2j}.                        \tag{Sph12}
\]
The coefficients \([U_*^j]\ell\) are polynomials in \(\gamma\) of degree \(j\) with nonnegative coefficients and leading coefficient one. This follows by induction from \(\ell-1=U_*(1+(\ell-1))(\gamma+(\ell-1))\). Consequently \(J_q\) has degree at most \(d\). Its degree-\(d\) coefficient is \(m S_2\) for \(q=2m\), and one for \(q=2m+1\). Indeed only \(a=m+1,b=m-1\) or \(a=m+1,b=m\), respectively, contributes to that degree, with \(j=b-1\); the leading coefficient of \([U_*^j]\ell^h\) is \(\binom{h+j-1}{j}\). This agrees with (Sph7). Both sides of (Sph8) before taking the difference are polynomials of degree at most \(d\) in \(\gamma\). Evaluate the fixed-\(\gamma\) estimate at \(d+1\) distinct fixed points and invert the resulting fixed Vandermonde matrix. The error coefficients are \(O(1/n)\) individually, proving the uniform form of (Sph8).

One useful corollary, without any change of angle, is that **all complex roots** \(D\) of \(P_n(L,D;\alpha)\) satisfy
\[
                                |D|\le C n^2.                     \tag{Sph13}
\]
For large \(n\) the polynomials on the left of (Sph8) have uniformly bounded coefficients and nonvanishing leading coefficients bounded below, so the roots in \(\gamma\) stay bounded (compare the top power with the sum of the others outside a large disk). The finitely many small \(n\) follow from (Sph7). If \(d=0\) there are no roots. Equivalently the characteristic exponents of (Sph1) are \(O(n)\).

## 5. Positivity at a conjugate angle and finiteness of the integral pairs

Let \(\alpha_*=\pi/q\). At this angle \(S_{a-b}>0\) for all indices in (Sph9), since \(0<a-b<q\). From (Sph12) every \(A_{ab}\) is positive for \(\gamma\ge0\), with nonnegative polynomial coefficients. The polynomial \(J_q(\gamma;\alpha_*)\) has strictly positive constant and leading coefficients. Hence
\[
         J_q(\gamma;\alpha_*)\ge c_q(1+\gamma)^d
                          \qquad(\gamma\ge0),                    \tag{Sph14}
\]
for some \(c_q>0\), and a lower bound by a positive constant persists for \(-\delta_q\le\gamma\le0\). At general angles, \(J_q(0;\alpha)=(-1)^{p+1}q\cot\alpha/(2\sin\alpha)\). Indeed at \(\gamma=0\) one has \(\ell=1\) and \(A_{ab}=ab\). The full unpaired sum is \(\sum_{a=1}^{q-1} a S_{2a-q}\); use \(\sum_{a=1}^{q-1} a e^{2ia\alpha}=-q/(1-e^{2i\alpha})\). The positivity for all \(\gamma\ge0\) is needed only at \(\alpha_*\).

We transfer **exact zeros**, with the frequency parameter allowed to change under a field embedding. If \(p\) is even then \(q\) is odd. Replacing \(\alpha\) by \(\pi-\alpha\) multiplies \(S_\ell\) by \((-1)^{\ell+1}\). Each shifted-degree-\(r\) equation (Sph5) receives the common factor \((-1)^{r+1}\), leaving the solved coefficients unchanged, and the final factor at the odd \(q\) is one. This changes \(p\) to the odd numerator \(q-p\), possibly giving an angle greater than \(\pi/2\), harmless here for the algebraic recurrence. We may thus suppose the numerator used in the recurrence is odd, coprime to \(2q\).

The cyclotomic automorphism on the \(2q\)-th roots of unity which takes \(e^{ip\pi/q}\) to \(e^{i\pi/q}\) sends \(\cos\alpha\) to \(\cos\alpha_*\). It therefore sends every \(S_\ell\) to its corresponding value at \(\alpha_*\). Restrict it to the coefficient field and extend it to the field generated also by \(L\) as an embedding into \(\mathbb C\). If \(L\) is algebraic, choose any root of its transported minimal polynomial over the coefficient field. If \(L\) is transcendental, its image may be \(L\) itself, transcendental also over the new number field. In either case the image \(L'\) is one fixed nonzero complex number for all orders. The rational numbers \(1/4-j^2\) are fixed. Thus any solution of (Sph2) gives
\[
                      P_n(L',1/4-j^2;\alpha_*)=0.                \tag{Sph15}
\]
This transfer needs no positivity or reality of \(L'\).

For \(|j|\ge1\), take \(\gamma=(j^2-1/4)/n^2\ge0\) in (Sph8) at the transported parameters. For large enough \(n\), uniformly in \(j\), the error bound is smaller than half the right-hand lower bound in (Sph14). For \(j=0\) use \(\gamma=-1/(4n^2)\) and the bound near zero. Thus (Sph15) is impossible for all sufficiently large \(n\). For the finitely many remaining \(n\), (Sph7) excludes an identically zero polynomial in \(D\), so there are only finitely many possible integers \(j\). This proves the finiteness assertion for (Sph2). The embedding argument is qualitative and does not transfer a numerical lower bound at \(\alpha_*\) to a small nonzero value at the original angle.

## 6. A complete circle and the actual plane wave

A full neighborhood of the compact circle contains a product of a meridian disk about \(w=0\) with the whole angular circle. Decompose into the two mirror parities there. Fourier projection in \(y\) of either parity gives an analytic meridian germ; for instance integrate the Taylor coefficients on a smaller disk of uniform convergence obtained by compactness and local analyticity. The equation and the two sheet traces commute with the projection, and (Sph3) now has \(D=1/4-j^2\). Each nonzero Fourier coefficient has some finite first meridian degree \(n\), and §§2–3 give (Sph2). Thus §5 permits only finitely many azimuthal Fourier indices. If a Fourier coefficient is a zero germ it vanishes throughout the connected smaller disk by analyticity, so one common finite set of indices suffices on that tube. Irrational angles and the excluded low denominators were already settled by §2 and (Sph7). Multiplication back by \(1/\sqrt\rho\) does not change any azimuthal index.

For the physical consequence write \(\mathcal R=\partial_y\) for the infinitesimal rotation about the \(x\)-axis. It is a globally defined first-order differential operator with affine coefficients also in Cartesian coordinates. If all retained indices lie in \([-J,J]\), then
\[
                   \prod_{j=-J}^{J}(\mathcal R-ij)\,U=0            \tag{Sph16}
\]
on the tube. For real fields the product is real. On the open part agreeing with the actual exterior solution, or with its fixed real phase projection, (Sph16) therefore holds for that solution. Its left side is analytic throughout the connected physical exterior, so it vanishes there. This step uses no global rotational symmetry of the body and does not need the full rotations of any near-wall exterior point to stay in the exterior.

At sufficiently large positive \(x\), take a circle of fixed transverse radius \(\rho_*>0\) about the axis. The entire circle lies in the physical exterior since the body is bounded. By (Sph16) and Fourier integration on this circle the angular function belongs to the fixed finite-dimensional space of modes \([-J,J]\). For the complex total multiply by the constant phase \(e^{-iK d_x x}\) on that circle. The outgoing part tends to zero uniformly by the \(O(1/|X|)\) expansion. The limit, up to a nonzero constant phase due to the coordinate origin, is
\[
                     e^{i K \rho_* |d_\perp|\cos(y-y_0)} .
\]
For a real phase projection, take a sequence \(x\to+\infty\) on which the longitudinal incident phase is constant modulo \(2\pi\), using any sequence if \(d_x=0\). The corresponding limit is a nonzero constant multiple of \(\cos(\beta+K\rho_* |d_\perp|\cos(y-y_0))\) for some fixed real phase \(\beta\). Since \(K\rho_*|d_\perp|>0\), neither limit is a finite Fourier polynomial: writing \(Z=e^{i(y-y_0)}\), analytic continuation would identify it with a Laurent polynomial on \(\mathbb C^\times\), whereas along \(Z=-it,\ t\to+\infty\), the growing exponential has size \(\exp(K\rho_*|d_\perp|(t-1/t)/2)\) and cannot be canceled by a decaying exponential in the real-projection formula. A fixed finite-dimensional space of continuous functions is closed under uniform convergence. This is the desired contradiction.

The argument proves exclusion for an actual complete analytic circular germ, even with material elsewhere outside both spheres. It does not assume that local agreement on a shorter arc automatically yields a single-valued continuation around an entire circle.


# Chapter sphere-arc

# From one analytic germ to an entire turn on the universal cover

Continue with (Sph1)–(Sph7) of sp5-circle. The following continuation argument is needed because a physical body given on a small spherical patch is not assumed to have any rotational collar. The argument on the universal cover alone does not give periodicity.

**Continuation claim.** Suppose $V$ is an analytic solution of (Sph3) near $(w,z,y)=(0,0,y_0)$, vanishing on the two indicated diameters, with $K>0$. Here $z=\bar w$ on the real slice, and independent complex variables are used for germs. For every finite $T$ there is $r_T>0$ for which this germ continues as a single analytic function in
$$
            |w|,|z|<r_T,\qquad |y-y_0|<T.
$$
It continues to satisfy the equation and both diameter conditions. The claim does not require a full circle of physical data.

It suffices to treat one parity at a time. Unless the germ vanishes identically we have $\alpha/\pi=p/q$ as in the circle proof. Use $w=r e^{i\phi}$, $z=r e^{-i\phi}$ in each homogeneous polynomial. Thus the angular coefficients at degree $l$ have frequencies $-l,-l+2,\ldots,l$. Put $E=r\partial_r$, $D=\tfrac14+\partial_y^2$, $L=b^2K^2$, and
$$
  V_0(r)=\frac{4D r^2}{(1-r^2)^2},\qquad
  W(r,\phi)=\frac{4L r^2}{(1-r e^{i\phi})^2(1-r e^{-i\phi})^2}.
$$
The equation is $(E^2+\partial_\phi^2+V_0+W)V=0$. We first use only formal series and scalar $D$. Each entry of every triangular matrix below involves finitely many coefficients and is polynomial in $D$.

## 1. Radial conjugation and bounds for large tangential derivatives

Let $C$ send $r^j$ to the regular series
$$
 R_j=r^j\sum_{a\ge0}c_{j,a}r^{2a},\qquad c_{j,0}=1,\qquad
        (E^2+V_0)R_j=j^2R_j .
$$
It is unit lower triangular in the ascending power basis, with
$$
          a(j+a)c_{j,a}=-D\sum_{h=1}^a h\,c_{j,a-h}.
$$
Write $B=C^{-1}rC$ for multiplication by $r$ in this basis, $A=C^{-1}EC$, $N=\operatorname{diag}(0,1,\ldots)$. We have
$$
          A^2+V_0(B)=N^2,\qquad [N^2,B]=2BA+B.                 \tag{R1}
$$
The latter is the conjugate of the commutator of $E^2+V_0$ with $r$. In particular $A_{jj}=j$, $B_{j+1,j}=1$, and $B$ is strictly lower triangular.

For any fixed $H>0$ and $l\ge1$, uniformly for scalar $|D|\le H l^2$,
$$
 \begin{split}
     |C_{lj}|+|(C^{-1})_{lj}|&\le C_H^l,\quad 0\le j\le l,\\
     \|[C^{-1}W C]_{lj}\|_{\phi,1}
                     &\le C_H^{l-j},\qquad j\le l-2 .           \tag{R2}
 \end{split}
$$
Here the angular norm is the sum of the absolute Fourier coefficients, and constants may also depend on the fixed problem. The second bound is zero in the sense that the entries vanish for $j=l-1,l$. Angular degree in that bound is $\le l-j-2$, and parity of the frequencies is that of $l-j$.

For the first bound, the corresponding recurrence for $R_{-l}$ with leading $r^{-l}$ is used only up to $a\le l/2$, far short of its singular step. For $l>0$ use the dual identity
$$
                  (C^{-1})_{lj}=[r^{-j}]R_{-l}.                  \tag{R3}
$$
Indeed $[r^0]R_j R_{-l}=0$ for $0\le j<l$, since applying $E$ to $(ER_j)R_{-l}-R_j ER_{-l}$ gives $(j^2-l^2)R_j R_{-l}$ through degree zero, and the Euler derivative has zero constant term. The pairing is one for $j=l$ and zero for $j>l$. This proves (R3) and does not require a negative degree solution through its later singular step.

For the positive recurrence the divisors are at least $a^2$ in modulus. For the truncated negative one $a(l-a)\ge a^2$ as well. A contribution from $p$ steps with positive increments $h_1+\cdots+h_p=a$ is bounded by
$$
       \frac{(H l^2)^p}{(p!)^2}\,\prod_i h_i
                     \ \le\ e^{2\sqrt H\, l}\, 2^a .
$$
There are at most $2^a$ compositions. The same bounds apply throughout the finite matrix of indices $\le l$ with this same $D$ range, even when the row is smaller than $l$. Consequently $C^{-1}WC$ is bounded by $C_H^l$ by raw multiplication, since $W$ has at most polynomial growth of coefficient norms. For $j<l/2$ this suffices after squaring the constant. The order, angular degree and parity follow directly from the series for $W$ and the radial increments of even size.

The near-diagonal estimate requires more. Restrict the lower triangular identities (R1) to the block $\lceil l/2\rceil\le i,j\le l$. Let $a_h$ majorize the absolute entries of $A/l$ at positive distance $h$ from its diagonal, and $b_h$ the absolute entries of $B$ there. The needed recursions, writing $a(X)=\sum_{h\ge1}a_h X^h$, $b(X)=\sum_{h\ge1}b_h X^h$, are majorized by
$$
          a=a^2+4H\,\frac{b^2}{(1-b^2)^2},
              \qquad b=X+4 b a .                              \tag{R4}
$$
In the first identity take $(i,j)$ with $i>j$; the diagonal terms give $(i+j)A_{ij}$ with $i+j\ge l$. In the second, for $i>j+1$, the diagonal right term gives
$$
    (i^2-(j+1)^2)B_{ij}=2\sum_{s=j+1}^{i-1} B_{is} A_{sj},
$$
with divisor at least $l$ in this block. This justifies (R4) by induction on $h$. The majorant functions with constant term zero are convergent near zero by the finite analytic implicit function theorem and have nonnegative coefficients by recursion. The substitution $C^{-1}W C=W(B,\phi)$ is legitimate on lower triangular blocks. Its absolute angular coefficients are majorized by the coefficients of $4L b^2/(1-b)^4$. This yields the remaining bound in (R2).

## 2. The triangular system and the cost of a resonance

Write
$$
               V=C Y,\qquad Y=\sum_{l\ge0}r^l Y_l(\phi,y).
$$
The matrices are applied formally with $D=\mathcal D$; this substitution is exact since all these operators have constant coefficients in $y$. Each $Y_l$ is an angular trigonometric polynomial of the same parity in $\phi$ as the chosen reflection part, with frequencies in the same degree range as before. Its value at $\phi=\alpha$ is zero because the radial transform commutes with that evaluation. We have $Y_0=0$. Put $W_{lj}=[C^{-1}W C]_{lj}$. Then
$$
   (l^2+\partial_\phi^2)Y_l
              =-\sum_{j\le l-2} W_{lj}(\mathcal D,\phi) Y_j.    \tag{R5}
$$
The right side contains only frequencies of magnitude $\le l-2$. Write $G_l$ for its angular inverse using only these frequencies. For $l\ge2$ the divisor is at least $4(l-1)$. In the fixed reflection part the only remaining term of $Y_l$ is $a_l(y)h_l(\phi)$ where $h_l=\cos(l\phi)$ or $\sin(l\phi)$. For a nonresonant $l$, set
$$
                  a_l=-G_l(\alpha,\cdot)/h_l(\alpha).
$$
The nonzero denominators are bounded away from zero by rationality. For a resonant $l$ one needs $G_l(\alpha,\cdot)=0$ and the coefficient $a_l$ is not determined at that step.

Start at a resonant $n\ge1$. With all $Y_j$ for $j<n$ held as inputs, $Y_n=G_n+a_n h_n$. Solve at $n+1,\ldots,n+q-1$ by the nonresonant rule and form the compatibility at $n+q$. It reads
$$
           \sigma_n P_n(L,\mathcal D;\alpha)a_n
                     +\sum_{j<n} T_{nj}(\mathcal D)Y_j=0,        \tag{R6}
$$
where $\sigma_n=-\sin(n\alpha)\sin\alpha$ in the even case or $\cos(n\alpha)\sin\alpha$ in the odd case. To see the coefficient exactly, set all preceding inputs zero. In the original series the term $r^n a_n h_n$ starts the branch, and each subsequent nonresonant pure harmonic is fixed by the trace, giving precisely (Sph4)–(Sph6). Applying $C$ back adds only terms of zero trace from earlier orders and cannot change the first nonzero compatibility residual. The choice of the pure harmonic at the final degree is immaterial. This argument retains every intermediate order.

For any fixed $H>0$, scalar $|D|\le H(n+q)^2$, the operator from the angular $\ell^1$ coefficient vector to a scalar obeys
$$
                    \|T_{nj}(D)\|\le M^{n-j}/n\qquad(j<n) .    \tag{R7}
$$
Indeed (R2) for intermediate rows $l\in[n,n+q]$ holds with $H$ replaced by $H(1+q)^2$. Multiplication by a trigonometric polynomial costs at most its coefficient norm. Every summand has at least the inverse in the final equation, costing $O(1/n)$. The number of intermediate paths is bounded in terms of $q$, and products of the exponential constants cost at most $C^{n+q-j}$, which can be absorbed as $n-j\ge1$. This is why solving the resonance will not cost an uncompensated power of $n$.

## 3. A uniform norm on the sequence of all tangential jets

For $d=\lfloor(q-3)/2\rfloor$, (Sph7) and (Sph8) give constants $c,C>0$ such that for all the resonant $n\ge1$, writing
$$
    \sigma_nP_n(L,\tfrac14+\partial_y^2;\alpha)
                           =\sum_{a=0}^d p_{n,a}\partial_y^{2a},
$$
we have
$$
     |p_{n,a}|\le C n^{-1-2a},\qquad |p_{n,d}|\ge c n^{-1-2d}.
                                                               \tag{R8}
$$
For the upper bounds take scalar $D$ in a fixed disk of radius proportional to $n^2$ and extract polynomial coefficients by Cauchy, then shift by $1/4$. The explicit leading coefficient is unaffected by the shift, and the finitely many small indices have nonzero leading coefficient by (Sph7).

Fix $B_*>1$ large. For germs in $y$ of index $l\ge1$ use
$$
             \|f\|_l=\sup_{p\ge0}
       \frac{\|\partial_y^p f(y_0)\|}{(B_* l)^p},
$$
using absolute value or the angular coefficient sum. Allow the value infinity until an estimate has been established. The following elementary bound will be used with $j\le l$. If a scalar or angular operator polynomial $T(D)$ has norm at most $M$ for $|D|\le 2(1+B_*^2) l^2$, then
$$
              \|T(\mathcal D)f\|_l\le2M\|f\|_j .
$$
Indeed its $D^a$ coefficient costs at most $M[2(1+B_*^2) l^2]^{-a}$ and each $\mathcal D^a$ costs at most $(1/4+B_*^2 j^2)^a$ in the index-$j$ norm. This estimate also works with the scalar input norm and target both indexed by $j$, using the same disk when $l\ge j$. The recurrence (R7) allows exactly the disks needed after choosing $H$ once, depending only on $B_*$.

The initial derivatives of $a_n$ up to order $2d-1$, when present, have size $\le C_1^n$ at $y_0$. To check it for the transformed coefficients $Y_n$, the original analytic coefficients $V_j$ in $r$ have derivatives of order $h$ bounded in the angular coefficient sum by $C^{j+h+1}h!$ by Cauchy on a fixed small polydisk. Each inverse matrix entry on row $n$ has degree $\le(n-j)/2$ in $D$. By (R2) and Cauchy its coefficient of degree $a$ is bounded by $C_2^n n^{-2a}$. For $2a\le n$ and $p<2d$, $(2a+p)!\, n^{-2a}\le C_d^n$. The binomial expansion of $\mathcal D$ and the sum over the row preserve an exponential bound. In fact the highest angular frequency of $Y_n$ is already unchanged by the lower radial entries.

Apply $\partial_y^p$ to (R6), divide by $|p_{n,d}|(B_* n)^{p+2d}$ and use (R8). The total coefficients multiplying earlier normalized derivatives of $a_n$ are at most
$$
                   (C/c)\sum_{a<d} B_*^{-2(d-a)}<1/2
$$
by our fixed choice of $B_*$. For $d=0$ the sum is empty. The inverse multiplier on the forcing costs at most $C' n$ in the corresponding normalized units. By (R7) that cost is canceled. Induction in $p$ (not an a priori finiteness assumption on the supremum) yields
$$
       \|a_n\|_n\le C_3^n+\sum_{1\le j<n} C_3^{n-j}\|Y_j\|_j.
$$
In using (R7) at degree $n$ the input norm has index $j<n$; the larger polynomial disk for $n+q$ is more than sufficient. Every statement has been obtained from finite differentiations of a germ.

Combining with the angular inverse and the nonresonant trace rule of (R5) gives, on increasing a fixed constant,
$$
           \|Y_l\|_l\le C_4^l+
                       \sum_{1\le j<l} C_4^{l-j}\|Y_j\|_j .
$$
Beginning with zero constant term this proves $\|Y_l\|_l\le C_5^l$, for instance by division by $C_4^l$ and an elementary geometric sum. Going back by $C$ and the first part of (R2) gives
$$
                 \|\partial_y^p V_l(y_0)\|_{\phi,1}
                           \le C_6^l (B_* l)^p                 \tag{R9}
$$
for every $p\ge0$, again by polynomial coefficient bounds. Each $V_l$ consequently has an entire extension with coefficient sum bounded by $(C_6 e^{B_* T})^l$ on $|y-y_0|\le T$. The angular coefficients of $r^l V_l$ are exactly the coefficients of monomials $w^a z^{l-a}$. The full series converges normally on a polydisk of radius, for example, $(2C_6 e^{B_*T})^{-1}$ in $w,z$. It agrees with the given germ. All the identities continue by analyticity. This proves the continuation claim.

## 4. Sliding along the true spherical wall

Assume one solution is the actual total field in the connected exterior of a smooth one-sided material, or any fixed nontrivial real projection of it. Suppose near one point of the intersection circle the material wall agrees with one of the spheres, and the field has an analytic continuation there, zero on that sphere and the second sphere. The field is not identically zero: in the exterior a unit plane plus a decaying correction cannot vanish, and a real projection cannot vanish either by varying the incident phase along a ray.

Use the claim with $T>2\pi+1$. On this lifted circular tube the continued field is analytic and vanishes on both spheres. Multiplication back by $1/\sqrt\rho$ is regular throughout a sufficiently small tube. Starting from the given arc, propagate the property that the true wall is locally the first sphere and that the continuation equals the actual field on the fluid side. We justify the closed step. At a limit along this lifted arc, the circle point lies on the actual wall by closedness. The normals and all wall jets agree by continuity in fixed graph coordinates. Take a ball in a single sheet of the continued tube with a small graph box at that point. In its connected fluid side the continued field and the actual field agree by analytic continuation from earlier points in the same box. Thus the analytic function is zero on the actual graph. Write it in analytic surface coordinates of the sphere as $a H(a,Y)$ with $a$ a signed normal distance and $H$ analytic. The actual smooth graph is $a=f(Y)$ with all jets zero at the origin of the chart. If $f$ is nonzero arbitrarily close to that origin, $H(f(Y),Y)$ vanishes on open sets accumulating there. Its derivatives of every fixed order are zero at the limit by continuity. Their jets are those of $H(0,Y)$ by flatness of $f$. Thus $H(0,Y)$ vanishes identically near the point, giving both zero Cauchy data on the sphere. The analytic solution would be zero, impossible. Hence $f=0$ locally. This proves the closed step, including possible pressure zeros. The property is open by definition, so it persists through an entire turn and a little beyond.

On overlap after a full turn the two germs agree on the actual fluid side with the same physical solution, so they agree by analyticity. This proves periodicity near the circle and gives a single-valued analytic solution in a whole circular tube. No extension across an independently chosen second solid or through a bounded common-fluid component is being imposed. The complete-circle theorem of sp5-circle now applies.


# Chapter cost5-formal

# 整圈只有球面射流时的物理排除

所用代数输入是 sp5-circle 第 2–5 节的首个共振多项式与整数对有限性。这里只在每个固定阶使用有限 Taylor 运算，不把光滑场的形式级数预设为收敛。另一个输入是 [cost2-difference.md](cost2-difference.md) 第 3–4 节的单侧估计。下面给出两处接口以及真实外域的闭合。

## 1. 定理

在实际三维 CB 问题中固定 \(K>0\)、单位方向 \(d\) 和唯一入射 \(p=e^{iK d\cdot X}\)。取两张横截的等半径球面，令 \(x\) 沿两球心连线，\(\rho\) 为到此线的距离，\(y\) 为周角，原点在两球心中点。记
\[
 S_\pm:\ x^2+\rho^2-b^2=\pm2c_0 x,\qquad
 \Gamma:\ x=0,\ \rho=b,\qquad b,c_0>0 .
\]
假设 \(d\) 不平行于球心连线。材料 \(A\) 合法，整圈 \(\Gamma\) 在其壁上，且在圈上每一点，真实壁的无限阶射流与 \(S_+\) 相同。不要求有任何真实球面开片。令 \(U=p+v\) 为其整个自身外域的真实 Dirichlet 总场，\(v\) 出射。

在圈上一点 \(P=(0,b,y_0)\)，令 \(a\) 是到 \(S_+\) 的带号法距，\(t\) 是球面上垂直 \(\Gamma\) 的子午弧长，沿法线保留原表面坐标 \(t,y\)。两者取零于圈和球面相应位置。写真实壁为 \(a=H(t,y)\)，这张图可因射流条件在 \(P\) 附近选取。令
\[
 r=(t^2+(y-y_0)^2)^{1/2},\qquad
 L(r)=1/(r\log(e+1/r)).
\]
只需下面一个**单点**界，其中 \(C,c>0\)：
\[
       |H(t,y)-H(t,y_0)|\le C e^{-c L(r)}\quad(0<r\ll1).         \tag{F1}
\]
它允许任意慢的光滑共同子午平坦项 \(H(t,y_0)\)。特别地，若 \(A\) 相对 \(S_+\) 的两图差满足通常的单点临界估计，则有 (F1)。这是因为固定光滑坐标变换在小域有界双 Lipschitz 常数，图差控制到参考球面的距离，且 \(L(Cr)\) 与 \(L(r)\) 可比。

**定理**　对每个预定 \(|\eta|=1\)，令 \(V=\Re(\eta U)\)。不可能在 \(\Gamma\) 的每一点同时有 \(V\) 的单侧完整射流限制到 \(S_-\) 为零。

**物理推论**　若另一个合法 \(B\) 的壁在 \(\Gamma\) 的每一点与 \(S_-\) 有相同完整射流，且整圈均在无界共同流体边界上，则 \(A,B\) 的完整复远场不同。事实上若相同，Rellich 和内部解析性给出无界共同流体中的同一解，逐阶微分趋圈点得到两侧的全部单侧射流相合。\(B\) 的零迹给出上述禁项。一个壁在一个点具 (F1) 已足够。没有给隐藏共同流体额外同场前件。

## 2. 整圈射流必具有统一有限周向谱

反设限制到 \(S_-\) 的形式迹沿整圈为零。限制到 \(S_+\) 的形式迹则由自身零壁和球面射流前件给出。任意固定横向 Taylor 阶的系数，在 \(\Gamma\) 上是光滑 \(2\pi\)-周期函数。具体地，可在小图中取原流体内的光滑到界解的任一光滑延拓计算，全部结果与延拓无关。各阶沿圈导数就是这些系数的平常周角导数。无需把两侧场接成真实的跨界解。

用 sp5-circle 的记号
\[
 w=\frac{x+i\rho-ib}{x+i\rho+ib},\qquad z=\bar w,\qquad
 \alpha=\arctan(b/c_0),\quad L_0=b^2K^2 .
\]
仅对 \(\sqrt\rho V\) 在 \(w,z\) 的横向 Taylor 系数进行运算。球面形式零迹成为两条角度 \(\pm\alpha\) 直径上的形式零迹。关于 \(x\to-x\) 分奇偶即交换 \(w,z\)，各部分仍满足两个形式零迹。对每个固定整数 \(j\)，先对各阶系数在 \(y\) 上取 Fourier 系数。所得两变量形式级数 \(A_j\) 满足
\[
 \partial_w\partial_z A_j+
     \left(\frac{L_0}{(1-w)^2(1-z)^2}
                +\frac{1/4-j^2}{(1-wz)^2}\right) A_j=0.        \tag{F2}
\]
因每个固定系数只需有限乘积和两次周角微分，(F2) 合法。这里没有逐个周角模在整个物理子午面求解，也没有互换两个无穷级数。

若某 \(A_j\) 非零，在某个非零奇偶部分取其首阶 \(n\ge1\)。由 (F2) 首项横向调和，直径条件迫使 \(\alpha/\pi=p/q\) 有理，\(q\ge3\)，且为 sp5-circle 第 2 节对应的首阶同余类。将首项系数归一，按 (Sph4) 求所有混合项，用 (Sph5) 解出接下来 \(q-1\) 个纯项。第 \(q\) 个纯项系数因 \(\sin(q\alpha)=0\) 从迹上消失，必要条件恰为
\[
                   P_n(L_0,1/4-j^2;\alpha)=0.                  \tag{F3}
\]
这一步只用到 \(n+q\) 阶。sp5-circle 第 3–5 节的 (Sph7)–(Sph15) 是关于该显式有限递推、固定 \(L_0\ne0\) 和整数对 \((n,j)\) 的代数结论，给出只有有限多这样的对。这里使用它的具体内容是，固定 \(n\) 的多项式首系数非零，和在固定数域嵌入后以 \(\gamma=(j^2-1/4)/n^2\) 作参数的统一大 \(n\) 排除。它不以 \(A_j\) 收敛为假设。

因此在所有横向 Taylor 阶和两个奇偶部分中，能出现的 \(j\) 都属于同一个有限集合 \(J\)。若 \(\alpha/\pi\) 无理则集合可取空。用 Fourier 唯一性，每一阶系数本身就是这些频率的有限和。去掉 \(\sqrt\rho\) 并换回任意横坐标，不影响这个周角结论，只需换元与 \(y\) 无关。

## 3. 真实齐次解及其临界小壁迹

令 \(\mathcal J=\partial_y\) 为绕球心连线的欧氏旋转生成元，在轴上用其 Cartesian 光滑向量场定义。取实多项式
\[
       P(D)=D\prod_{j\in\{|l|:l\in J,\ l\ne0\}}(D^2+j^2),
             \qquad W=P(\mathcal J)V .
\]
即使 \(0\notin J\) 也额外保留因子 \(D\)。\(\mathcal J\) 与 Laplacian 交换，故 \(W\) 在完整 \(G_A\) 中齐次 Helmholtz，光滑到壁。由第 2 节，\(W\) 在每一圈点的全射流为零。下面只在 \(P\) 需要这个平坦性。

在 \(a,t,y\) 坐标中 \(\mathcal J\) 仍是保持 \(a,t\) 的 \(\partial_y\)。图上零迹求导给
\[
 (\partial_y V)(H,t,y)=-H_y(\partial_a V)(H,t,y).
\]
更高阶，把 \(V(H(t,y),t,y)=0\) 对 \(y\) 求 \(p\ge1\) 次导数。除 \((\partial_y^p V)(H,t,y)\) 本身外，每项都有至少一个 \(H\) 的正阶 \(y\) 导数。因此 \(W\) 的壁迹是若干含该因子的项的有限和。对迹再作任意固定阶切向微分仍保留此结构。

由 (F1)，\(H-H(t,y_0)\) 的每个固定阶导数都保留同类估计，允许减小指数常数。事实上在以 \((t,y)\) 为中心、半径 \(r/2\) 的邻域内有上界 \(\epsilon=C e^{-c' L(r)}\)，对 \(j\) 阶差分取步长 \(\epsilon^{1/(j+1)}\)，用有界的下一阶导数即得 \(C_j\epsilon^{1/(j+1)}\)。混合导数用极化，步长的固定倍数小于 \(r/2\)。故在 \(P\) 的任一常规欧氏图 \(X=(a',Y),\ \partial A=\{a'=h(Y)\}\) 中，壁迹 \(b_*(Y)=W(h(Y),Y)\) 满足
\[
             |D^\ell b_*(Y)|\le C' e^{-c'' L(|Y|)},
                                   \qquad |\ell|\le2.          \tag{F4}
\]
只使用了有限个固定阶导数，无需关于阶数的统一导数代价。

## 4. 回到真实流体并排除

取正 \(a'\) 指向流体，在小图中减去仅依赖 \(Y\) 的 \(b_*\)，令 \(v_*=W-b_*\)。则 \(v_*\) 壁迹为零、在原点全阶平坦，且
\[
           |(\Delta+K^2)v_*|\le C e^{-c L(|X|)}.
\]
此为 [cost2-difference.md](cost2-difference.md) 第 3 节 (D3) 后的全部输入。固定外截断，先令内截断缩至 0 再在半径 \(r\) 取整数 \(\tau=\lfloor c_1 L(r)\rfloor\)，得到
\[
      \|v_*\|_{L^2(G_A\cap B_r(P))}\le C e^{-c_2 L(r)} .
\]
如该节利用有界一阶导数在更小球平均，再由 (F4) 加回 \(b_*\)，得真齐次解 \(W\) 的同型逐点界。在 cost2-difference 第 4 节的法线复域证明中改用这个 \(W\)。这里只需一张光滑壁，故每一小法线片附近真实流体中有该节所需的横盘。按该节的横向波方程延拓及 Jensen 判据，真 \(W\) 所有固定阶导数均在同一段正法线上为零。内部解析性给 \(W=0\) 在一开集，因 \(G_A\) 连通，遂处处为零。没有把减掉壁迹的非齐次解当作齐次解作复延拓。

于是整个外域中 \(P(\mathcal J)V=0\)，尤其在远方任一完整转圈上 \(V\) 只有同一有限组周角频率。固定任意 \(\rho_*>0\)，沿 \(x\to+\infty\) 取使入射轴向相位固定模 \(2\pi\) 的序列，轴向分量为零时任取。由实际出射散射项一致衰减，圆周上的极限为
\[
               \cos\big(\gamma+K\rho_* |d_\perp|
                                           \cos(y-y_*)\big)
\]
其中 \(\gamma\) 包含平移及投影相位。该函数不是有限 Fourier 和。令 \(Z=e^{i(y-y_*)}\)，若它是有限和则其复化是有限 Laurent 多项式，但在 \(Z=-i t,\ t\to+\infty\) 上，一个指数项的模按 \(\exp(K\rho_* |d_\perp|(t-1/t)/2)\) 增长，另一项衰减，且 \(d_\perp\ne0\)。这与固定有限维空间在一致极限下闭合矛盾。定理得证。

## 5. 下限和历史分工

- HT 的 spectrum-formal-azimuth 已记录一处快余项下有限阶解析表达式的零射流判据。本稿第 3–4 节直接对真实齐次解应用同一临界估计。加入一个额外的角导因子使 (F1) 只限制非旋转部分，共同子午剖面的平坦尺度没有下界。
- 若真实壁在 \(P\) 相对球面满足提示词 (10)，令 \(\alpha_E\ge1\)。取 \(N=\lfloor c_3 |Y|^{-\alpha_E}/\log(1/|Y|)\rfloor\)，由 \(N!\le N^N\) 可得相对图差 \(O(\exp[-c_4|Y|^{-\alpha_E}/\log(1/|Y|)])\)。球面自身的 Taylor 余项是几何界，选同一阶已足够。故 (F1) 自动成立。这里只是禁止整圈球面正式双壁，不禁止不同形式图。
- 一处小弧上的形式限制不足以进行第 2 节的整数 Fourier 分解。sp5-circle 的有限整数对论证及 sphere-arc 的解析芽传播各有自己的前件。本稿不把一般发散的光滑横向 Taylor 级数当作解析芽。


# Chapter cost5-sector

## 2. 局部方程与周角估计

令
\[
 w=(x+i\rho-ib)/(x+i\rho+ib)=r e^{i\phi},\quad
 z=\bar w,\quad V=\sqrt\rho\, U,\quad D=\tfrac14+\partial_y^2,\quad
 L=b^2K^2,\quad E=r\partial_r .
\]
这里 \(y\) 是绕 \(x\) 轴的周角，取开弧内的局部区间。两张球面在 \(w\) 平面化为直径。固定所论扇区的角区间 \(I=(\phi_1,\phi_2)\)，长度为 \(\beta\)。取 \(r\) 小，方程为
\[
 (E^2+\partial_\phi^2+V_0+W)V=0,\quad V|_{\partial I}=0,
\qquad
 V_0=\frac{4D r^2}{(1-r^2)^2},\quad
 W=\frac{4Lr^2}{(1-r e^{i\phi})^2(1-r e^{-i\phi})^2}.                      \tag{M3}
\]
特别地，\(V\) 是 \(w\) 的两个实分量和 \(y\) 的光滑到边角函数，具有通常的整数次 Taylor 系数。其任一固定横向阶 \(j\) 的系数为 \(r^j\) 乘频率 \(-j,-j+2,\ldots,j\) 的三角多项式，未预设系数的指数界。

若 \(\beta/\pi\) 无理，固定每个 \(y\) 的首个非零横向阶必须是具有双直径零迹的调和多项式，这里的首阶取在整个小弧上首个不恒为零的阶，使低阶 \(y\) 导数也为零。此时不可能有这样的首阶，故所有横向系数作为弧上函数均为零。真实场在 \(P\) 为零全射流，由单壁 Dirichlet 边界强唯一延拓与单位入射矛盾。这个边界步骤也可直接用 cost2-difference 第 3 节的零右端估计，固定外截断后令内截断趋零，再令权参数趋无穷。因此以下仅需 \(\beta/\pi\) 有理。


缩小周角区间和 \(r\) 上界后，有实际估计
\[
                 |\partial_y^p V|\le C^{p+1}p! .                        \tag{M4}
\]
理由是绕 \(x\) 轴旋转保持两张球和扇区，生成元 \(J=\partial_y\) 与真实 Laplacian 交换，\(J^p U\) 在两面都有真零迹。取 \(p\) 层嵌套的小管，径向与周角切口每层距离 \(\gtrsim 1/p\)，角面不必截断。把每次的 Helmholtz 方程与乘了截断平方的共轭解积分，得到一层 \(L^2\) 梯度由前层 \(C(1+p)\) 倍 \(L^2\) 范数控制，角面项为零。顶角可先避开圆弧用光滑性取极限。因 \(J\) 的欧氏系数有界，逐层迭代给出 \((Cp)^p\) 的 \(L^2\) 界。再将
\(e^{\sqrt2 K u}|J^p U|^2\)
引入一个新实变量 \(u\)，跨两角面延零。此函数在四维是分布次调和的，面上值及一阶导数均为零，角缝也无附加测度。取固定小半径平均值控制较小管内逐点值，得到 (M4)。

## 3. 带复位移的下三角估计

对 \(I\) 取 Dirichlet 角算子。设 \(\delta\) 为复数，\(|\Re\delta|\le\epsilon<1/4\)，先不限制虚部。把 \(r^{j+\delta}\) 作为第 \(j\) 个基函数，\(j\ge0\)。暂以 \(D\) 表示复标量。采用 sphere-arc 第 1 节的下三角共轭，以下列出复位移下所需的全部估计。

设 \(C\) 把第 \(j\) 个基函数送到
\[
 R_{j+\delta}=r^{j+\delta}\sum_{a\ge0}c_{j,a}r^{2a},
 \qquad c_{j,0}=1,\qquad
 a(j+\delta+a)c_{j,a}=-D\sum_{h=1}^a h c_{j,a-h}.
\]
于是 \((E^2+V_0)R_{j+\delta}=(j+\delta)^2R_{j+\delta}\)。若 \(\ell\ge1\)，则
\[
               (C^{-1})_{\ell j}=[r^{-j-\delta}]R_{-\ell-\delta},
                     \qquad 0\le j\le\ell.                           \tag{M5}
\]
右侧只使用 \(a\le\ell/2\) 的递推。证明是对两个径向方程相减，用 Euler 导数的常数项为零，故 \(j<\ell\) 时
\([r^0]R_{j+\delta}R_{-\ell-\delta}=0\)，因为特征值差非零。对角为一。

记 \(W^c=C^{-1}W C\)。有统一的
\[
\begin{split}
 |C_{\ell j}|+|(C^{-1})_{\ell j}|&\le C_H^\ell,\\
 \|W^c_{\ell j}\|_{L^\infty(I)}&\le C_H^{\ell-j},\quad j\le\ell-2,
                              \qquad |D|\le H\ell^2 .                 \tag{M6}
\end{split}
\]
\(W^c\) 的其余项为零。首先，正递推和 (M5) 的分母至少 \((1-\epsilon)a^2\) 大。累计 \(p\) 步给至多
\[
 \frac{(H\ell^2/(1-\epsilon))^p}{(p!)^2}\,2^a\le C_H^\ell
\]
的路径代价，路径数至多 \(2^a\)，这同样适用于指标 \(\le\ell\) 的整个有限方块。粗乘立即得到第二行在 \(j<\ell/2\) 时的界。


当 \(j\ge\ell/2\)，限于此下三角子块。设 \(B=C^{-1} r C,\ A=C^{-1} E C,\ N_{ii}=i+\delta\)。有
\(A^2+V_0(B)=N^2\)，
\([N^2,B]=2B A+B\)。
若 \(i>j\)，第一式离对角递推的除数为 \(i+j+2\delta\)，模至少 \(\ell/2\)。第二式给 \(B_{j+1,j}=1\)，在 \(i>j+1\) 时
\[
       (i-j-1)(i+j+1+2\delta)B_{ij}
               =2\sum_{s=j+1}^{i-1}B_{is}A_{sj}.
\]
所以对离对角距离依次求界时，\(A/\ell\) 的严格下三角部分和 \(B\) 可由非负系数幂级数
\[
                 a=2a^2+8H b^2/(1-b^2)^2,\qquad b=X+4ba
\]
逐项控制。两式在 \(X=0\) 有零值解析解，由有限维解析隐函数定理即得。注意无需对 \(A\) 的对角给模上界，因此无论 \(\Im\delta\) 多大仍适用。\(W^c=W(B,\phi)\) 由 \(4L b^2/(1-b)^4\) 逐项控制，这给出 (M6)。

所有矩阵元在 \(D\) 的次数至多 \(\lfloor(\ell-j)/2\rfloor\)，且 \(W^c\) 可再减一。以下整块取 \(n\ge1\) 及 \(|D|\le Hn^2\)，所有行列指标不大于 \(n\)。对 \(\ell\le n\) 的 (M6) 第二行用多项式最大模原理在倒数变量上放大圆盘，得到
\[
                 \|W^c_{\ell j}\|_\infty\le
                            (C_H n/\ell)^{\ell-j} .                   \tag{M7}
\]
第一行仍用整块粗界 \(C_H^n\)。关键是任意上升路径的额外代价乘积满足
\[
          \prod_{j\to\ell}(n/\ell)^{\ell-j}
                      \le\prod_{h=1}^n n/h\le e^n .                   \tag{M8}
\]
每条边分配区间 \(j<h\le\ell\)，这些区间互不重叠。

光滑固定图之间的变换保持图差上界的同型，因切向距离可比，参考球面在真切平面坐标中仍为解析图。该解析图的余项为几何界。设 \(T=|Y|^{-a_*}\)，(M2) 乘 \(|Y|^{-N}\) 的上界为 \(CT^{N/a_*}\exp[-c'T/\log(e+T)]\)。置 \(u=T/\log(e+T)\)，则 \(T\le C u\log(e+u)\) 在 \(T\) 大时成立。分 \(u\le N\) 和 \(u=Nv,\ v\ge1\)，后一段用 \(\log(e+Nv)\le v\log(e+N)\) 及 \(v^{2/a_*}\exp(-c'v)\) 有界，得到 \(C^{N+1}[N!(\log(e+N))^N]^{1/a_*}\)。反向由 (G10) 及球面射流取 \(N=\lfloor c_1 T/\log(e+T)\rfloor\)，用 \(N!\le N^N\) 即得 (M2)。\(a_E\ge a_*\) 当且仅当 \(\beta\le2\pi/3\)。


# Chapter cost5-null

# 单点球面射流与真实匹配的临界门槛

本稿不要求任何真球面开片，不要求整条缝有球面射流。关键是沿一条**复特征直线**取真实解的单变量全纯值。在真实匹配时两片自身流体给出的角宽相加，超过 \(\pi\)。球面双零迹的形式相容性则把该全纯函数的有限个周角导数，经过一个可逆的径向积分变换，约化到只含一个等差数列幂次的形式级数。旋转后重叠的角宽给出解析性，继而可用整圆物理排除。

## 1. 命题

取 cost5-formal 第 1 节的等半径球面 \(S_\pm\)，交圆一点 \(P\)，两球心连线为 \(x\) 轴，真实单位入射 \(p=e^{iK d\cdot X}\) 的方向不平行 \(x\) 轴。允许选择坐标原点改变入射的记号，实际入射不变。两件合法材料 \(A,B\) 在无界共同流体边界上的 \(P\) 横截，真实壁在此点与 \(S_+,S_-\) 分别有相同无限阶射流。设其共同外角为 \(\beta\in(0,\pi)\)。两壁在各自球面法坐标中写成 \(a=H(Y)\)，\(Y=0\) 对应 \(P\)。对于指数 \(a_0\ge1\)，记单点条件
\[
        |H(Y)|\le C\exp\{-c |Y|^{-a_0}/\log(e+1/|Y|)\}.              \tag{N1}
\]
每壁常数可不同。按 cost5-sector 第 6 节的初等优化，这等价于两壁在此点有相应球面射流并满足提示词 (10) 形式的估计，指数用 \(a_0\) 代入。

**排除定理。** 两壁均满足 (N1) 时，以下任一条件足以排除完整复远场相等。

1. \(\beta/\pi\) 无理。
2. \(\beta/\pi\) 有理，最简分母为 \(Q\)，且
\[
                  a_0(2\pi-\beta-2\pi/Q)\ge\pi .                     \tag{N2}
\]
3. \(B\) 是 \(A\) 关于两球心中垂面的镜像，入射方向在镜面内。此时只需 \(a_0=1\)，所有交角均可。

因此**所有角度**的两壁单点 (10) 都排除，因为 \(\pi-\beta\ge\pi/Q\) 蕴含 \(2\pi-\beta-2\pi/Q\ge\beta\)。镜像单体条件 (9)、(10) 的独立排除直接见下文 cost5-one 第 1 节。这里没有把只有 (9) 和指数一的图差直接说成真实匹配。

证明采用 sp5-circle 的首个共振多项式、sphere-arc 第 1 节的径向共轭与第 4 节的整圈回接。下面完整写出新的复参数、单点复域、积分变换和临界宽度论证。

## 2. 特征直线上的实际全纯值

反设真匹配。固定 \(y_0\) 为 \(P\) 的周角。用
\[
 w=\frac{x+i\rho-ib}{x+i\rho+ib},\quad
 z=\frac{x-i\rho+ib}{x-i\rho-ib},\quad
 V=\sqrt\rho\,U,\quad D=\tfrac14+\partial_y^2,\quad L=b^2K^2 ,
\]
其中 \(U\) 表示局部真实场。两自身流体中的场在局部重叠区相等，这是因为这里横截且局部共同外角在无界分量内。两者的一切单侧射流相同，满足两球面形式零迹。全射流不能为零，由真实单壁 Dirichlet 强唯一延拓可知，亦见 cost5-sector 第 2 节。

把 \(z=0\)、\(y=y_0\) 代入逆坐标，得到
\[
    X=P+t(e_\rho+i e_x),\qquad t=bw/(1-w) .                             \tag{N3}
\]
\(e_\rho,e_x\) 为在 \(P\) 的实正交单位方向。实部位移为 \(X_1=\Re t\,e_\rho-\Im t\,e_x\)，虚部为 \(X_2=\Im t\,e_\rho+\Re t\,e_x\)，相互垂直且长度均为 \(|t|\)。这条复直线沿实参数的实部方向随参数辐角转动。


对任一壁令 \(\nu\) 指向自身流体。取足够大的固定 \(C_0\)，若
\[
                  \nu\cdot X_1>C_0 |t|^2,                              \tag{N4}
\]
则以 \(P+X_1\) 为中心、在 \(X_2^\perp\) 中半径 \(|t|\) 的闭实盘，除 \(P\) 外同时在实际流体和相切的球面流体中。事实上盘点相对 \(P\) 为 \(Z=s X_1/|t|+v e_y\)，\(e_y\) 是圆的单位切向，且 \(s^2+v^2\le 2s|t|\)。故 \(\nu\cdot Z\ge C_0|Z|^2/2\)，足以支配两个图的二次偏离。将盘再整体向 \(\nu\) 平移任意充分小的正距离，就连 \(P\) 的接触也消失，有了严格内部余量。

这里说明闭盘触 \(P\) 时所用的延拓。对真解的每个固定阶 Cartesian 导数取上述平移量 \(\varepsilon>0\)。先沿盘法向作纯虚位移，位移量从零增至 \(|t|\)。所得函数由横向二维波方程
\(\partial_\tau^2 u=\Delta_\perp u+K^2u\)
给出，初值是真导数，初速度为其沿盘法向导数乘 \(i\)。该公式在有严格余量时给出附近复点的全纯芽，详见 HT spectrum-germ 第 7 节的 (G9) 变方向证明。具体地，固定法向，实中心平移及横向小虚平移都可在一层较小的盘领内由内部解析性给出。对这些参数作同一波传播，因 Cauchy–Riemann 恒等式和波方程唯一性得到复延拓。邻近的变法向路径在同一个全纯管中，沿各自线段的延拓一致。

该评价只需初值的有限阶有界导数。直接可把初值沿一额外实变量 \(v'\) 乘 \(e^{K v'}\)，化为三维通常波方程，再用球面平均公式。评价在 \(v'=0\) 时只用上述盘上的初值、一阶导数和初速度，范数界在小时间内一致。由于真实解光滑到壁，\(\varepsilon\downarrow0\) 时这些球面积分在 (N4) 内局部一致收敛，给出关于 \(w\) 的全纯函数。对两壁盘同时适用处，可将两盘共同向两法向正半空间的内部平移。此极限也等于各自按自身法向平移的极限，因极限球面积分由同一闭盘上的数据给出，在 \(P\) 处也有共同射流。故所得函数在重叠上相等。

\(\partial_y\) 在 \(w,z\) 固定时是原空间绕 \(x\) 轴的旋转生成元。其任意固定次幂只需 Cartesian 导数的有限解析组合，乘 \(\sqrt\rho\) 也无分支问题。因此对于任意预先指定的有限个 \(p\)，有实际的有界全纯函数
\[
                  f_p(w)=\partial_y^p V(w,0,y_0).                     \tag{N5}
\]
这只表示上述逐导数的评价，并没有预设在触点有三复变量解析邻域。

(N4) 经过 \(t=bw+O(w^2)\) 给每壁一个随半径端点缩进 \(O(|w|)\) 的半扇区。两半扇区的轴方向相隔 \(\pi-\beta\)，故它们的并包含
\[
 \mathcal S=\{0<|w|<r_0,\quad
     \theta_-+C_1 |w|<\arg w<\theta_+-C_1 |w|\},\qquad
               \Theta=\theta_+-\theta_-=2\pi-\beta .                   \tag{N6}
\]
这里辐角取一个连续支，\(C_1\) 充分大，\(r_0\) 充分小。沿同一辐角向原点收缩时始终留在 \(\mathcal S\) 内。


## 3. 全扇区上的单点渐近估计

记 \(G_N=[N!(\log(e+N))^N]^{1/a_0}\)，\(G_0=1\)。对固定有限个 \(p\)，在 (N6) 中有
\[
   \left| f_p(w)-\sum_{j<N} f_{p,j} w^j\right|
                      \le C^{N+1}G_N |w|^N,\qquad N\ge1,               \tag{N7}
\]
系数正是共同形式射流按 (N5) 取出的系数。以下专门处理触 \(P\) 的盘和全阶余项。

对各自流体作 HT spectrum-germ 第 2–4 节的解析帽构造。取
\(n_j=2^j,\ r_j=\delta(n_j\log(e+n_j))^{-1/a_0}\)。
因 (N1) 可直接用固定的真参考球面作为帽底而不取截断图。具体地，取真解的一个光滑延拓 \(\widetilde U\)，在 \(B_{r_j}(P)\) 与球面流体之交解 Helmholtz 方程，边值为 \(\widetilde U\) 减去其在球面底的图迹，后者沿图法坐标常延。所得 \(u_j\) 在底面为零。球面图迹和 \(\widetilde U\) 在该域内的 Helmholtz 残差均为 \(O(e^{-c n_j})\)，因点到真壁的差受 (N1) 控制。小球上的强制性与二次比较函数给
\(\sup|u_j-\widetilde U|\le C e^{-c n_j}\)。
球面的解析延拓尺度可用 HT 该稿第 3 节的直接估计。存在与 \(j\) 无关的 \(c_1>0\)，使 \(u_j\) 解析有界于以 \(P\) 为中心半径 \(c_1r_j\) 的复球。其第 4 节实箱外推给 \(u_{j+1}-u_j\) 在稍小复球有上界 \(Ce^{-c n_j}\)。缩小常数和指数后，任意预先指定有限阶导数有同一差界。各阶在 \(P\) 的导数极限是真射流，由正侧开箱上的 Taylor 比较得出。

于是所有固定阶导数在更小实球中一致有界，可由复球差估计望远镜求和。在球面流体的同一更小实球闭包上，\(u_j-\widetilde U\) 的固定阶导数仍然是 \(O(e^{-c' n_j})\)。为核对至底面的估计，可选固定的内指方向开锥，在各点沿这些方向作步长 \(e^{-c n_j/(m+1)}\) 的至多 \(m\) 阶单侧差分。由下一阶导数一致有界，得第 \(m\) 阶方向导数的指数估计。取有限个足以恢复对称张量的方向即可。此处使用 \(\widetilde U\) 的实光滑延拓，不将真场跨壁解析化。

把 \(u_j\) 代入 (N5) 得 \(f_{p}^{[j]}\)。在 \(|w|<c_2r_j\) 的整复盘内它们有界，相邻差 \(O(e^{-c' n_j})\)。在本壁 (N4) 内的同一盘，实际 \(f_p-f_{p}^{[j]}\) 也有这个界，因为 (N3) 的触盘在球面流体闭包内，刚证的有限导数差界可直接代入第 2 节的球面积分。再次缩小 \(c_2\) 保证盘的每个实点都在所需小球。对解析帽本身，球面积分与其复球内解析评价一致。


为推出 (N7)，对每个小 \(w\) 选 \(j\) 使 \(c_2r_{j+1}/2\le|w|<c_2r_j/2\)。把 \(f_p^{[j]}\) 写成固定起始项与之前相邻差的和。每个相邻差的 \(N\) 阶余项由 Cauchy 给
\(C e^{-c'n_l}(C|w|/r_l)^N\)。
对于 \(l\ge j\) 把相邻差的前 \(N\) 项从形式系数中扣除，因 \(|w|/r_l\) 有统一正下界，同样可用这一界并增大 \(C^N\)。实际评价差也由 \(l=j\) 项控制。最后
\[
       \sum_l e^{-c'n_l} r_l^{-N}\le C^{N+1}G_N .
\]
取一半指数求和，另一半分 \(n_l\le N\) 与 \(n_l=Nv\ge N\)，用 \(\log(e+Nv)\le v\log(e+N)\) 即得。因两壁射流相同，这证明整个 (N6) 上同一组系数的 (N7)。

## 4. 共振种子与有限个周角导数

从此只在形式级数中工作。记
\[
  \alpha=\arctan(b/c_0),\qquad
  \partial_w\partial_z V+
    \left(\frac{L}{(1-w)^2(1-z)^2}+\frac D{(1-wz)^2}\right)V=0 .         \tag{N8}
\]
真实双壁射流在直径 \(\arg w=\pm\alpha\) 上为零，\(\beta\) 等于 \(2\alpha\) 或 \(\pi-2\alpha\)。周角 \(y\) 也只用 \(y_0\) 处的形式级数。若横向首个非零系数取在此形式级数环上，它必须是调和齐次式且在两条直径上为零，故不可能有无理角。以下设 \(\alpha/\pi=P_1/q\) 最简，\(q\ge3\)。

将形式级数按 \(w,z\) 互换取偶、奇两部分。各部分分别满足两直径的迹条件。在偶部分可自由进入的共振阶 \(n\) 满足 \(\cos(n\alpha)=0\)，只在 \(q\) 偶时出现，且 \(n\equiv q/2\bmod q\)。奇部分的共振阶满足 \(\sin(n\alpha)=0\)，即正的 \(q\) 倍数。两种阶互不重叠。合起来都在
\[
                    Q\mathbb N,\qquad Q=q/\gcd(q,2)                  \tag{N9}
\]
中，这正是 \(\beta/\pi\) 最简分母的倍数。镜像匹配时，真实共同场关于交换为偶，相应射流也为偶，所以只剩偶部分。若 \(q\) 奇，镜像匹配已经不可能。

令 \(d_0=\lfloor(q-3)/2\rfloor\)。sp5-circle (Sph4)–(Sph7) 的有限递推说明每个首共振 \(n\) 的 \(w^n\) 系数 \(a(y)\) 必须满足
\[
                 P_n(L,D;\alpha)a=0,\qquad
                 \deg_D P_n=d_0 .
\]
在这里 \(L>0\)，最高系数非零。因此 \(d_0=0\) 时没有非零首阶，以下 \(d_0\ge1\)。


将 (N5) 在 \(0\le p<2d_0\) 的系数整理为列向量
\[
             F_j=(j^{-p}f_{p,j})_{0\le p<2d_0},\qquad j\ge1 .
\]
常数项均为零，因交圆上的限制形式为零。我们需要如下精确分解：
\[
     F_j=\sum_{1\le n\le j} t_{j-n}(n)A_n,\qquad t_0=I .                  \tag{N10}
\]
\(A_n\) 是同维列向量，只有 (N9) 的共振阶才可非零，镜像时只在偶部分的共振阶。矩阵 \(t_h(s)\) 的每个分量是 \(s\) 的有理函数，在 \(\Re s\ge1/2\) 无极点，且
\[
               \sup_{\Re s\ge1/2}\|t_h(s)\|\le C^h\qquad(h\ge1).         \tag{N11}
\]
还有一个必需性质，若 \(A_n\) 有指数阶上界，则**完整双变量及周角**的形式解收敛。以下先证分解的构造，再证这些估计。

### 4.1 单个种子与两种奇偶的统一

在任一共振 \(n\) 输入 \(A\)，令纯 \(w^n\) 的系数 \(a_0(y)\) 满足
\(a_0^{(p)}(y_0)=n^p A_p\)，\(0\le p<2d_0\)。本节下标表示位移，\(a_0(y)\) 与 (N1) 的指数无关。写单支
\[
        w^n\sum_{i,j\ge0} h_{ij}(y)w^i z^j,\qquad
                 h_{00}=a_0,\quad h_{0j}=0\quad(j>0).
\]
双支解把这一支加上或减去交换 \(w,z\) 的一支，按首阶的偶、奇性质决定正负。输入单支逐次用 (N8) 决定 \(h_{ij}\) 的所有 \(j>0\) 项，纯项 \(a_h=h_{h0}\) 由边界方程决定。具体地，提去一个共同非零常数后，第 \(n+h\) 阶边界条件正是
\[
                  \sum_{i+j=h} S_{i-j}h_{ij}=0,\qquad
               S_b=\sin(b\alpha)/\sin\alpha .                         \tag{N12}
\]
式子与首阶奇偶无关，故响应矩阵可取同一个。若 \(h\notin q\mathbb Z\)，直接除以 \(S_h\) 求出 \(a_h\)。若 \(h\in q\mathbb Z_{\ge0}\)，在第 \(h+q\) 个位移的条件中，先解完中间的 \(q-1\) 个非共振阶，得到
\[
     \pm P_{n+h}(L,D;\alpha)a_h+
             \text{此前低阶输入的已知项}=0 .                          \tag{N13}
\]
该符号来自 \(S_{h+j}=\pm S_j\)。因此可取 \(a_h\) 的前 \(2d_0\) 个导数任意，以 (N13) 在 \(y_0\) 的逐阶导数决定其余所有导数。对单个种子，在 \(h>0\) 的共振阶把这组低导数指定为零。


于是单个种子完全确定。\(t_h(n)\) 的输出是
\(((n+h)^{-p}a_h^{(p)}(y_0))_{0\le p<2d_0}\)。
任意实际形式解都可逐次扣除此类完整种子。具体地在剩余解首个非零横向阶，它的双支最高谐项必具有唯一的共振奇偶，从该阶的前 \(2d_0\) 个周角导数取输入。由 (N13) 的齐次首阶方程，此输入已唯一决定这一整阶的周角形式级数。扣除后阶数提高。每个固定阶只有有限次扣除，这证明 (N10)。特别是奇、偶都可能出现时，\(A_n\) 并非直接把 \(F_n\) 在共振整数处读出，而须扣除以前两个奇偶的响应。

### 4.2 右半平面的统一估计

在单种子中把 \(n\) 替成复数 \(s\)，\(\Re s\ge1/2\)。保留 (N12) 作为**代数边界规则**，不把 \(s\) 当作真的共振角频率。每个固定位移和固定导数的递推只含有限个有理运算。首个相容多项式 (N13) 对复 \(s\) 仍是相同有理函数，因其在无穷多个整数种子处相等。以下证明无极点与 (N11)。

在 \(w=r e^{i\phi},z=r e^{-i\phi}\) 中，单支位移 \(\ell\) 的项为 \(r^{s+\ell}\) 乘角标 \(j=-\ell,-\ell+2,\ldots,\ell\) 的向量，角标 \(j\) 代表频率 \(s+j\)。范数取这些标签的绝对系数和，不在实角上估计复频率。乘普通三角多项式按卷积进行。(N12) 为角标线性泛函 \(S_j\)，一致有界。用 cost5-sector 第 2–3 节记号 \(E,V_0,W\)，把径向幂基做同一共轭 \(C\)，位移参数 \(\delta\) 换成 \(s\)。即用 \(R_{s+j}\) 替代 \(r^{s+j}\)，满足
\[
 (E^2+V_0)R_{s+j}=(s+j)^2 R_{s+j},\quad
 R_{s+j}=r^{s+j}\sum_{a\ge0} c_{ja} r^{2a},\quad
 a(s+j+a)c_{ja}=-D\sum_{b=1}^a b c_{j,a-b}.
\]
这里 \(j\ge0\) 是径向位移。该径向变换不改变最高角标的系数 \(a_\ell(y)\)，且与角标边界泛函交换。记共轭后的系数为 \(Y_\ell\)。


令 \(m_\ell=|s|+\ell\)，暂将 \(D\) 视作复标量。对于任意固定 \(H>0\)，有
\[
       \|W^c_{\ell j}\|_1\le C_H^{\ell-j},\qquad
       W^c=C^{-1}W C,\quad j\le\ell-2,\quad |D|\le H m_\ell^2 .         \tag{N14}
\]
角频率增量绝对值至多 \(\ell-j-2\)。为验证，在 \(|s|\le\ell,\ j<\ell/2\) 时用 (M5) 的同样 Euler 常数项公式，正、负递推的除数模分别至少 \(a^2\) 和 \(a(\ell-a)\ge a^2\)。因此 (M6) 的粗乘给 \(C_H^\ell\)，此处足够。在 \(j\ge\ell/2\) 或 \(|s|>\ell\) 时用 (M6) 的子块共轭，子块指标 \(j\le v<u\le\ell\)。两个离对角除数中的因子 \(u+v+2s,\ u+v+1+2s\) 的模均至少 \(c m_\ell\)，因为 \(\Re s>0\)。用 \(m_\ell\) 代替 \(\ell\) 归一化 \(A=C^{-1}EC\) 的严格下三角部分。相同幂级数主控只须增大固定常数。角增量界来自 \(W\) 的显式式子和径向变换只升偶阶、不改角标。这里 (M5) 本身对任意 \(\Re s>0\) 适用，因为截断负幂除数无零点。

共轭后的第 \(\ell\) 行，右侧是 \(-\sum_{j\le\ell-2} W^c_{\ell j}Y_j\)，只有角标 \(u\le \ell-2\)。它要除的角算子为
\[
           (s+\ell)^2-(s+u)^2=(\ell-u)(2s+\ell+u).
\]
其模在 \(-\ell\le u\le\ell-2\) 至少 \(c m_\ell\)。确实第二因子模至少 \(c'(|s|+\ell+u)\)，再用凹二次式在区间端点取最小值，及 \(|s|\ge1/2\)。故所有低于最高角标的系数由此前各行确定，且付出 \(C/m_\ell\) 的因子。最高项在非共振行只需再应用 (N12) 并除以远离零的 \(S_\ell\)。共振行则保留 \(a_\ell\) 待定。


在共振位移 \(h\) 将此过程推进到 \(h+q\)，使用 (N13)。系数 \(P_{s+h}\) 不变，因为恢复 \(C\) 只加此前的零迹项。来自 \(Y_j,\ j<h\) 的线性项记为 \(T_{hj}(D)Y_j\)。由 (N14)、角逆和仅固定 \(q\) 层的非共振消元，有
\[
  |P_{s+h}|\le C_H/m_h,\qquad
  \|T_{hj}(D)\|\le C_H^{h-j}/m_h,\qquad |D|\le Hm_h^2 .                  \tag{N15}
\]
每条路径至少有末步角逆，固定 \(q\) 的额外开销可吸收。若 \(P_{s+h}(L,\tfrac14+\partial_y^2)=\sum_{a=0}^{d_0}p_a\partial_y^{2a}\)，则
\[
            |p_a|\le C m_h^{-1-2a},\qquad
            |p_{d_0}|\ge c m_h^{-1-2d_0}.                            \tag{N16}
\]
上界由 (N15) 与 Cauchy。下界由 sp5-circle (Sph7)，写 \(v=s+h\)，去掉固定非零常数后最高系数分别为
\[
      \frac{v(v+m)}{\prod_{i=1}^{2m-1}(v+i)}\ (q=2m),\qquad
      \frac{v}{\prod_{i=1}^{2m}(v+i)}\ (q=2m+1).
\]
在所论半平面内无零无极点。由此所有有限运算也无极点。

为付清周角微分，令
\[
     \|g\|_\ell=\sup_{p\ge0}
       \frac{\|\partial_y^p g(y_0)\|}{(B m_\ell)^p}
\]
其中 \(B>1\) 待取大。若多项式算子 \(T(D)\) 在 \(|D|\le 2(1+B^2)m_\ell^2\) 的范数至多 \(M\)，则 \(j\le\ell\) 时
\(\|T(\tfrac14+\partial_y^2)g\|_\ell\le C M\|g\|_j\)。
这是逐项 Cauchy 加几何求和，\(\tfrac14+B^2 m_j^2\le(1+B^2)m_\ell^2\)。在 (N13) 中逐阶求导后除以 \(|p_{d_0}|(B m_h)^{p+2d_0}\)。由 (N16) 所有较低导数项的归一化系数和至多
\(C'\sum_{a<d_0} B^{-2(d_0-a)}<1/2\)，固定 \(B\) 足够大即可。来自此前 \(Y_j\) 的项乘 \(O(m_h)\) 后，用 (N15) 正好抵消。初始 \(2d_0\) 个导数按构造归一后至多 \(\|A\|\)，且只在 \(h=0\) 出现。依导数阶归纳，再合并非共振行与低角标项，得
\[
            \|Y_\ell\|_\ell\le C{\bf1}_{\ell=0}\|A\|
                    +\sum_{j<\ell} C_1^{\ell-j}\|Y_j\|_j
                         \le C_2^{\ell+1}\|A\|.                        \tag{N17}
\]
不曾预设形式级数有有限范数。由于 \(|s+\ell|\ge c m_\ell\)，读出固定个数的最高角标导数便证明 (N11)。


若 \(\|A_n\|\le C^n\)，把 (N17) 在实际整数种子 \(n\) 上求和，位移 \(\ell\) 和种子 \(n\) 的总阶 \(N=n+\ell\) 满足 \(m_\ell=N\)。把单支及其交换支相加，各总阶共轭系数的导数和至多 \(C_3^N(BN)^p\)。不同种子的径向变换实际是同一个按总阶的 \(C\)，因为起始幂为 \(r^{n+j}\)。对总阶 \(N\) 的逆向恢复，由 (M6) 第一行的粗界（零位移参数）在 \(|D|\le 2(1+B^2)N^2\) 耗费 \(C_4^N\)，仍由上述多项式估计给形式原系数导数和至多
\[
                            C_5^N(BN)^p .                             \tag{N18}
\]
故在任意预定的有限 \(|y-y_0|\le T\) 上每一横向系数的绝对和至多 \((C_5 e^{BT})^N\)，完整形式级数成为解析解，满足两个球面零迹并已在周角通用覆盖上延续任意有限长度。

## 5. 沿每条射线逆转低阶系统

将 \(f_p\) 变为 \(F_p=E^{-p}f_p\)，此处 \(E=w\partial_w\)，
\[
                      E^{-1}g(w)=\int_0^1 g(tw)\,\frac{dt}{t}.
\]
常数项为零，积分收敛。于是列向量 \(F\) 有 (N7) 的同型估计，系数为 (N10) 中的 \(F_j\)。由 (N10)、(N11) 逐项反解，亦得
\[
                       \|A_n\|\le C^{n+1}G_n .                        \tag{N19}
\]
具体地对 \(F_n\) 用 (N7) 除以 \(|w|^n\) 取极限得此界。反解 \(A_n=F_n-\sum_{j<n}t_{n-j}(j)A_j\)，利用 \(G_j\le G_n\) 与几何求和即可。

以下在全纯函数上**实际**反解
\[
           \mathcal T=I+\sum_{h\ge1} w^h t_h(E),\qquad
                             \mathcal A=\mathcal T^{-1}F .              \tag{N20}
\]
对于任意 \(\sigma\ge1/2\)，取固定辐角 \(\theta\) 的截短半径 \(R\)，使 \(0<r<R,\ w=re^{i\theta}\) 在 (N6) 中。令
\[
              \|g\|_{\sigma,R}^2=
                   \int_0^R |g(re^{i\theta})|^2 r^{-2\sigma}\frac{dr}{r}.
\]
有理函数 \(t_h\) 由常数和部分分式组成。对极点 \(\lambda\) 的 \((s-\lambda)^{-j}\) 项，定义
\[
       (E-\lambda)^{-j}g(w)=
         \int_0^\infty \frac{u^{j-1}}{(j-1)!} e^{\lambda u} g(w e^{-u})\,du .
\]
因 \(\Re\lambda<1/2\)，每项可用。变量改为 \(\log r\) 并乘 \(r^{-\sigma}\)，对截断输入向较大半径补零，得到只用更小半径值的卷积。其 Fourier 乘子为 \(t_h(\sigma+i\tau)\)。故对任何此类 \(R,\sigma\)，由 Plancherel 与 (N11)
\[
                    \|t_h(E)g\|_{\sigma,R}\le C^h\|g\|_{\sigma,R}.
\]
不需要各个部分分式系数的一致界。将 \(r_0\) 一次缩到 \(\sum_{h\ge1}(C r_0)^h<1/2\)，\(\mathcal T\) 在所有上述空间可逆，逆范数至多 2。在半径缩小时所得解相容，较大权重空间中的逆在给定输入也属该空间时与较小权重空间的逆一致，由唯一性即知。


先取 \(\sigma=1/2\)。由 \(F=O(w)\)，输入范数在所有截短半径和辐角上一致有界。有限求和、有限迭代所得函数全纯，因每个有限卷积对 \(O(w)\) 全纯输入可在紧集上一致积分，且输出仍为 \(O(w)\)。用上述一致范数界，有限项截断和 Neumann 迭代在每个内部小盘的面积 \(L^2\) 中收敛，故在紧集上全纯收敛。由同一射线权范数收敛与局部一致收敛，所得全纯 \(\mathcal A\) 就是逐射线求得的解。

设 \(P_{<N}=\sum_{1\le j<N} A_j w^j\)。对单项式有 \(t_h(E)w^j=t_h(j)w^j\)。因此
\[
                    |F-\mathcal T P_{<N}|
                              \le C^{N+1}G_N |w|^N .                   \tag{N21}
\]
事实上低阶项由 (N10) 消尽，余项除输入的 (N7) 外仅有 \(j<N,\ h\ge N-j\) 的几何尾，用 (N11)、(N19) 即得。取 \(\sigma=N-\tfrac12\) 反解，在所有相应的截短射线上有
\[
       \|\mathcal A-P_{<N}\|_{N-1/2,R}\le C^{N+1}G_N R^{1/2}.              \tag{N22}
\]
对角端点再缩进 \(C'|w|\) 并缩小 \(r_0\)，可让每个 \(|w|=r\) 的点有半径 \(c r^2\) 的盘留在原域中，盘的所有辐角均能取 \(R=2r\)。在此盘作全纯平均估计，将 (N22) 按角积分，得
\[
                  |\mathcal A(w)-P_{<N}(w)|
                         \le C^{N+1} G_N |w|^{N-1}.                    \tag{N23}
\]
例如面积积分由 \( (2r)^{2N+1}\) 乘 (N22) 平方再乘 \(O(r)\) 的辐角长度控制，最后除以盘面积 \(c' r^4\) 并开方。这一固定次幂损失不改变临界指数。缩小的域仍用 (N6) 表示，角宽 \(\Theta\) 不变。

## 6. 幂次限制、临界宽度与整圈闭合

一般情形取 \(\gamma=2\pi/Q\)、\(\xi=1\)。仅镜像匹配时取 \(\gamma=2\pi/q\)、\(\xi=-1\)。由 (N9) 和镜像共振类，两种情形均有
\[
       P_{<N}(e^{i\gamma}w)=\xi P_{<N}(w)\quad\text{对每个 } N .
\]
设 \(\Omega=\Theta-\gamma\)。在 (N2) 下 \(\Omega\ge\pi/a_0\)。镜像匹配且有非零形式解时 \(q\) 偶，\(\pi-\beta\) 至少 \(2\pi/q\)，亦得 \(\Omega\ge\pi\)。故在相邻两个辐角区间的重叠
\[
        \theta_-+C_1 r<\arg w<\theta_+-\gamma-C_1 r
\]
上，用 (N23) 取 \(N=\lfloor c' r^{-a_0}/\log(e+1/r)\rfloor\)，得到
\[
       |\mathcal A(e^{i\gamma}w)-\xi\mathcal A(w)|
              \le C\exp[-c r^{-a_0}/\log(e+1/r)] .                    \tag{N24}
\]


把重叠角中线转至正实轴。作 \(w=e^{i\theta_c}(\zeta-D_1\zeta^2)\)，取 \(D_1\) 足够大、半径充分小，则整个 \(|\arg\zeta|<\pi/(2a_0)\) 的小扇区映入上述重叠区。临界相等时，在每个端点获得的向内辐角量是 \(D_1 |\zeta| \sin(\pi/(2a_0))+O(|\zeta|^2)\)，足以支付端点缩进。再令 \(\zeta=v^{-1/a_0}\)，\(\Re v>R_1\) 充分大。(N24) 左侧每个全纯分量变成半平面上有界、且模至多
\(C\exp[-c|v|/\log(e+|v|)]\) 的函数。若其一非零，用圆盘到半平面的 Möbius 映射取某个非零值点为圆心像，令边界点 1 映到无穷。归一化至模至多一，Jensen 公式使负对数在各同心圆的均值有统一上界，而 Fatou 及 \(1/(|\theta|\log(e+1/|\theta|))\) 的不积性给矛盾。因此
\[
                    \mathcal A(e^{i\gamma}w)=\xi\mathcal A(w)           \tag{N25}
\]
在上述重叠中恒真。

因为 \(\Theta>\gamma\)，旋转复制 (N25) 覆盖整周，得到去心小盘上的单值全纯函数。具体地若两个副本交叠，选在原角区间内的两个代表辐角，差为 \(\gamma\) 的整数倍，它们之间依次相差 \(\gamma\) 的所有中间角仍在同一区间，故值相合。完整一周的因子为一，镜像时用 \(q\) 偶。由 (N23) 取 \(N=1\) 可知原点可去，且任意阶系数正是 \(A_n\)，只须在固定射线上用 (N23) 取 \(N>n+1\)。这证明 \(A_n\) 有统一指数上界。

由 (N18) 取得解析解 \(U^{an}\)，其射流与 \(U_A\) 一致。还须证明它就是实际场。\(W=U_A-U^{an}\) 在 \(A\) 自身局部流体中是真实齐次解，全射流为零。其壁迹由解析解在球面上的零迹及 (N1) 得到指数一的临界上界，其到二阶切向导数也有同型界，见 cost5-formal 第 3 节的有限差分估计。按该稿第 4 节，即 cost2-difference 第 3–4 节的单侧估计，将壁迹延拓减去，倾斜权不等式给 \(W\) 在小真流体内同型指数界，再用齐次解的法向复域与 Jensen 得 \(W=0\) 在真流体开片。这里若 \(W\) 为复值，分别用于实虚部。

真实壁于是与球面在 \(P\) 的整个邻域一致。若有任意非零平坦偏离，写 \(U^{an}=a H_0(a,Y)\)，对偏离开集上 \(H_0(H(Y),Y)=0\) 逐次求导取极限，得到 \(H_0(0,Y)\) 全阶为零，解析性给零 Cauchy 数据，违背实际总场非零。(N18) 已给任意有限周角的解析延续，sphere-arc 第 4 节用真实壁的同一开闭传播得到整周周期性。最后按 sp5-circle 的全圆有限频结论，实际总场在自身外域满足一个非零定系数周角微分方程。它与唯一入射平面波在远方的非有限周角谱矛盾，详见 cost5-formal 第 4 节。排除得证。


## 7. 反检验和适用下限

- 仅局部解析解可以有两张球面零壁。sp5-local 的例子完全可以满足 (N25) 与 (N18)，但不一定能沿真实球面传播一周并符合实际纯平面波的无穷远数据。矛盾出现在物理回接。
- (N3) 不是把 \(z\) 独立复化后假设三变量全纯。盘触壁恰在 \(P\)，只取固定有限个实导数的波盘极限。逆变换 (N20) 也没有对一个无穷阶切向微分级数逐项求值，实际使用的周角导数个数固定，所有径向积分只向小半径取值。
- (N6) 使用**真实匹配**而非仅单点相同射流。在镜像单体上只给 (9) 和较弱指数一的图差时，本稿没有得到这个宽扇区。必须先有实际匹配，或另用 (10) 取得实际匹配。单个自身流体直接给出的宽度只有 \(\pi\)，减去正的旋转角后不足以使用指数一的临界 Jensen。
- 非镜像一般双体在 \(\pi-\beta=\pi/Q\) 时，(N2) 要求 \(a_0\ge\pi/\beta\)。本稿未在这个边界类普遍降到指数一。也没有从任意实际零壁推出球面射流，更没有排除任意光滑横截。


# Chapter cost5-one

# 单壁投影的直接排除和一般双体的指数一补充

承接 cost5-null，保留 \(S_\pm,K,d,P,\alpha=P_1\pi/q\)、\(\beta\)、\(Q=q/\gcd(q,2)\) 和所有单点射流条件，尤其 \(d\) 不平行两球心连线。令 \(M\) 表示中垂面反射。

## 1. 只用一件真实材料和 (9)

只取 \(A\)，在一处 \(P\) 有 \(S_+\) 的形式壁和 (N1)。取固定 \(|\eta|=1\) 和 \(V=\sqrt\rho\,\Re(\eta U_A)\)。若 \(V\) 的单侧射流关于 \(x\to-x\) 为偶，则其限制到另一球面的形式迹为零。这已由提示词 (9) 保证，因为 \(\partial_x\Re(\eta U_A)\) 的镜面全阶切导为零，Helmholtz 递推得所有奇 \(x\) 阶导数同样为零。此处从未调用真实匹配。

若角无理或 \(q\) 奇，偶形式解只能为零。若 \(q=4\)，首共振多项式为非零常数，结论相同。真实实投影在自身外域非零，因入射的同相投影可在趋向无穷的线上保持非零常值，因此由零壁强唯一延拓排除这些情形。

若 \(q\) 偶且 \(q\ge6\)，只要
\[
                     a_0\ge \frac{\pi}{\pi-2\pi/q}
                                 =\frac q{q-2},                         \tag{O1}
\]
上述射流仍不可能。事实上直接用 cost5-null 第 2–3 节**仅一侧**的特征盘估计，(N6) 改为角宽 \(\Theta=\pi\)，即 \(A\) 一件材料给出的扇区。第 4–5 节不需两片真实流体，形式偶性使所有 \(A_n\) 只可能在 \(n\equiv q/2\bmod q\) 非零。故 (N24) 仍用 \(\gamma=2\pi/q,\ \xi=-1\)，其重叠宽度正为 \(\pi-2\pi/q\)。由 (O1) 可用同一临界 Jensen，得到收敛的解析芽。第 6 节单侧真场回接和纯入射矛盾也只用这一实投影。

对镜像几何有 \(\beta=2\alpha\)，必有 \(\pi-\beta\ge2\pi/q\)，故**(9)、(10) 同时达到即已被排除**。这一证明不依赖 HT spectrum-endpoint 的双体匹配定理，也不需要 \(d\) 平行镜面，只要 \(d\) 不平行球心连线。若没有形式偶性，仅有一个固定实投影的第二球面形式零迹，也可用 \(\gamma=2\pi/Q,\ \xi=1\)，故 \(Q>2\) 时 \(a_0\ge Q/(Q-2)\) 亦能排除。

## 2. 两壁真匹配，只在一点给指数一的余量

设 \(A,B\) 为 cost5-null 所述的任意两体，均在 \(P\) 满足 (N1) 且 \(a_0=1\)，不要求镜像或入射方向平行镜面。若流体相对于各自球面的朝向相同，则总可排除真匹配。若朝向相反，除
\[
         \alpha=\pi/q,\qquad q\equiv 2\bmod 4,\qquad q\ge6              \tag{O2}
\]
外也都可以。这里朝向相同表示两壁的流体侧法向同时指向各自球外或同时指向各自球内，相反则是一个指向球外一个指向球内。不同朝向使共同流体扇区的位置不同。

只需讨论 \(\pi-\beta=\pi/Q\)，因为其余有理角有 \(\pi-\beta\ge2\pi/Q\)，满足 (N2)。无理角与 \(q\le4\) 已排除。以下反设真匹配。


### 2.1 \(q\) 奇

反向时 \(\pi-\beta=2\alpha\ge2\pi/q=2\pi/Q\)，已排除，故两流体同向。共同射流的偶部分必为零。因此 \(U_A\) 与 \(-U_B\circ M\) 在 \(P\) 具有相同完整射流。这两个场的真实零壁分别为 \(\partial A,\partial(MB)\)，在 \(P\) 同向，具有相同的完整射流，且两壁图差满足 cost2-difference (D1)，因为各自以同一球面作比较都有 (N1)。所以由 cost2-difference 第 2–4 节，两个场在局部同向共同流体内相等。该比较不需此处是无界共同分支。

用 cost2-normal 第 4 节引理 2 于任一非零实投影，得 \(A=MB\)，且比较分支即整个自身外域。复场原先的局部相等也延续至整个自身外域。于是 \(p(X)+p(MX)\) 在无穷远衰减。取任意镜面内与 \(d\) 垂直的单位方向，从 \(P\) 沿该方向趋于无穷，入射和恒为 \(2p(P)\ne0\)，矛盾。这里不曾从真匹配直接认定 \(A\) 与 \(MB\) 的有界共同分支内同场。

### 2.2 \(q\) 偶

取真实共同场的一个固定非零实相位投影。对其形式双支，偶部分的纯 \(w^n\) 系数为实，奇部分的为纯虚，因为在实片上 \(z=\bar w\)。在 cost5-null 第 4 节逐种子扣除的过程中这一现实性保持，(N8)、(N12)、(N13) 在整数种子处系数全为实，且交换支按相应正负号加回。因此令 \(\delta=2\pi/q=\pi/Q\)，有
\[
                     \overline{A_n}=-e^{i\delta n}A_n .                \tag{O3}
\]
即在 \(n\in q\mathbb N\) 时种子为纯虚，在 \(n\equiv q/2\bmod q\) 时为实。

把 (N6) 的扇区中心记作 \(c\)。在 (N3) 的方向约定中，同向给 \(c=0\) 或 \(\pi\) 模 \(2\pi\)，反向给 \(c=\pm\pi/2\)。这是因为两法向同向时相加沿 \(\pm e_\rho\)，反向时相加沿 \(\pm e_x\)。扇区宽为 \(\Theta=\pi+\delta\)。所论反向例必有 \(2\alpha=\delta\)，亦即 \(\alpha=\pi/q\)。现在排除同向所有情形及反向 \(4\mid q\) 情形。此时在全部共振阶上 \(e^{2icn}=1\)，前者因 \(2c\in2\pi\mathbb Z\)，后者因 \(n\) 是偶数。


定义两次角反射
\[
                         R_\pm(w)=e^{i(2c\pm\delta)}\bar w .
\]
由 (O3) 及 \(e^{2i\delta n}=1\) 得
\[
                  \overline{P_{<N}(R_\pm w)}=-P_{<N}(w).
\]
每个反射与 (N6) 的重叠宽度为 \(\Theta-\delta=\pi\)，两端只需同样的线性缩进。因此 (N23) 及 (N24) 的指数一临界 Jensen 证明
\[
                     \mathcal A(R_\pm w)=-\overline{\mathcal A(w)}
\]
在相应重叠中成立。复共轭与反全纯复合给出了 Jensen 所需的全纯函数。若 \(w\) 与 \(e^{2i\delta}w\) 的两个辐角依次在原区间内，则 \(R_- w\) 的辐角也在原区间内，因为相对于中线其偏角是原两偏角中点的负值。因此复合两式得
\[
                      \mathcal A(e^{2i\delta}w)=\mathcal A(w).
\]
这正是 (N25) 在 \(\gamma=2\pi/Q\) 时的恒等式。照该稿延成去心圆盘，得到真场的矛盾。

若反向且 \(q\equiv2\bmod4\)，\(e^{2icn}\) 不再对全部共振阶为一，不能照搬这两个反射。对此 (O2) 子情形，本稿没有把 cost5-null 的一般角度 (10) 降为指数一。


Use AGENTS.md to verify the above proof for the statement.