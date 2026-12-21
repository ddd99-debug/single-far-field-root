Run_id: 20261221T040025Z_3d0756f81b2a. Statement: Let $k=1$, $d=e_z$, and $p=e^{iz}$ be the only incident wave, with coefficient one. A legal material is a nonempty bounded path-connected open subset $A$ of three-space, with complete compact connected smooth embedded one-sided boundary and connected exterior $G_A=\mathbb R^3\setminus\overline A$. Its true total field $U_A$ solves $(\Delta+1)U_A=0$ in $G_A$, with zero trace on its whole boundary and scattered field $U_A-p$ outgoing, normalized to $e^{ir}F_A(\omega)/(4\pi r)+O(r^{-2})$. Let $M$ negate $x$ and fix $y,z$, and $e(\lambda)=e_z\cos\lambda+e_y\sin\lambda$.

For every finite nonempty list of distinct $\lambda_i\in(0,\pi/12]$ there are legal bodies, each contained in $1/4<|X|<1/2$, with these simultaneous properties:
* Each entire real line $\mathbb R e(\lambda_i)$ lies in the unbounded common exterior of $A,MA$, and
$$
     \partial_x U_A(t e(\lambda_i))=0\qquad(-\infty<t<\infty)
$$
as a **complex** reading.
* With $a=1/128$, the additional complex number $\partial_xU_A(a e_z)$ can be prescribed arbitrarily in some sufficiently small disk about zero depending on the list. For nonzero choices, $|A\triangle MA|>0$ and $F_A\ne F_{MA}$ as complete complex far fields.

The local construction gives a bounded right inverse on the compatible space of complete first cosine traces plus the independent reading, with real smooth controls for smooth sufficiently small data. State and prove the exact finite compatibility constraints and the nonlinear cost in the spaces used below. Also prove a uniform upper bound
$$
 \big|\partial_x U_A(a e_z)\big|\le C\prod_i\lambda_i
$$
for any legal $A$ in this annulus with the same vanishing along the listed lines in the central ball. Here $C$ is independent even of the list and of the shape. In particular, for $\lambda_i=\pi/(12i)$, $1\le i\le m$, it is $C(\pi/12)^m/m!$.

The vertex in this theorem is **exterior**. No assertion is made of infinite directions, a transverse wall through the vertex, or equality of the complete far fields.
. Proof:
# theorem thm:mt-lines

## statement
Let $k=1$, $d=e_z$, and $p=e^{iz}$ be the only incident wave, with coefficient one. A legal material is a nonempty bounded path-connected open subset $A$ of three-space, with complete compact connected smooth embedded one-sided boundary and connected exterior $G_A=\mathbb R^3\setminus\overline A$. Its true total field $U_A$ solves $(\Delta+1)U_A=0$ in $G_A$, with zero trace on its whole boundary and scattered field $U_A-p$ outgoing, normalized to $e^{ir}F_A(\omega)/(4\pi r)+O(r^{-2})$. Let $M$ negate $x$ and fix $y,z$, and $e(\lambda)=e_z\cos\lambda+e_y\sin\lambda$.

For every finite nonempty list of distinct $\lambda_i\in(0,\pi/12]$ there are legal bodies, each contained in $1/4<|X|<1/2$, with these simultaneous properties:
* Each entire real line $\mathbb R e(\lambda_i)$ lies in the unbounded common exterior of $A,MA$, and
$$
     \partial_x U_A(t e(\lambda_i))=0\qquad(-\infty<t<\infty)
$$
as a **complex** reading.
* With $a=1/128$, the additional complex number $\partial_xU_A(a e_z)$ can be prescribed arbitrarily in some sufficiently small disk about zero depending on the list. For nonzero choices, $|A\triangle MA|>0$ and $F_A\ne F_{MA}$ as complete complex far fields.

The local construction gives a bounded right inverse on the compatible space of complete first cosine traces plus the independent reading, with real smooth controls for smooth sufficiently small data. State and prove the exact finite compatibility constraints and the nonlinear cost in the spaces used below. Also prove a uniform upper bound
$$
 \big|\partial_x U_A(a e_z)\big|\le C\prod_i\lambda_i
$$
for any legal $A$ in this annulus with the same vanishing along the listed lines in the central ball. Here $C$ is independent even of the list and of the shape. In particular, for $\lambda_i=\pi/(12i)$, $1\le i\le m$, it is $C(\pi/12)^m/m!$.

The vertex in this theorem is **exterior**. No assertion is made of infinite directions, a transverse wall through the vertex, or equality of the complete far fields.

## proof
The core claim is the theorem in the statement, with the finite low spherical-harmonic compatibility table of cost3-many. Local chapter references and labels are internal. The cost2-normal subsection is its local zero-wall lemma only, and cost3-controls is excerpted for the finite-dimensional argument only. The fixed-domain proof cited in the fold chapter is also included in lines-base section 3.


# Chapter lines-base

# A real base with pairwise transverse angular integrations

This construction uses the same unit incident $p(X)=e^{iz}$, $M(x,y,z)=(-x,y,z)$. It is for paying the *whole trace* on many lines, with one important relaxation: the common vertex here is exterior. It is not a proof of the required critical sampling assertion at the exposed wall. The small size below serves only to give a simple independent physical check. The base inverse is not obtained by taking the final geometry to zero size.

## 1. The common region

Put the vertex at zero. Let $e_i=\cos\lambda_i e_z+\sin\lambda_i e_y$ for an arbitrary **finite**, nonempty list of distinct angles in $(0,\pi/12]$. Put $v_i=\cos\lambda_i e_y-\sin\lambda_i e_z$. Write $X=r\omega$, $w=(\omega_y,\omega_z)$, $u_i=e_i\cdot\omega$ and
$$
 \omega=u_i e_i+(1-u_i^2)^{1/2}(e_x\cos\phi_i+v_i\sin\phi_i).
$$
The solid torus $T_i$ has as its open meridional section the following *same* rounded rectangle $D$ in $(r,u_i)$. Start with $1/4<r<1/2$, $|u_i|<c=3/5$. Round only inside small corner rectangles. More precisely set $\chi(s)=e^{1-1/s}$ for $s>0$ and zero otherwise and take
$$
 D:\quad \chi((1/4+\delta-r)/\delta)+\chi((r-1/2+\delta)/\delta)
          +\chi((|u_i|-c+\delta)/\delta)<1.
$$
Here $\delta>0$ is small. The gradient at level one never vanishes. These sections are smooth disks, each also in the coordinates $(\rho_i,t_i)=(r\sqrt{1-u_i^2},ru_i)$ with $\rho_i>0$. Parametrize the boundary in the latter coordinates by arclength $s$. On the two circular radial extrema the plateau has $|u_i|\le c-\delta$.

Denote by $\mathcal D=\bigcap_i T_i$ the common open set. It is connected. At fixed radius in the allowed open interval, the $w$-disk intersected with all the open strips $|u_i|<c(r)$ is convex, where $c-\delta\le c(r)\le c$ is obtained from the section. Lift the disk to the two hemispheres, connected through the two available mirror bands, for instance around $\pm e_y$. This also shows that the $x>0$ part is connected. In particular one may route finitely many disjoint smooth connecting paths in the interior. We will use only one crossing path from the positive to the negative half, near $e_y$, meeting the mirror normally at a single point.

There are three distinct constant values of $\phi_i$ near zero for each $i$ with this property: on the three curves $(s,\phi_i)$ **all other** $|u_j|<c-3\delta$. In fact the bound
$$
 |u_j|\le c|\cos(\lambda_i-\lambda_j)|+
                         |\sin\phi_i|\,|\sin(\lambda_i-\lambda_j)|
$$
allows first choosing a sufficiently small common angular interval, then $\delta$. Thus at an interior meridional radius the other tori impose no contact, and near a common radial extremum their relevant boundary is part of the sphere of that radius. At the same $s$ the arguments of $p$ on different copies for $i$ have positive minimum separation modulo $\pi$ (minimum over the compact curves, for the fixed finite list and distinct offsets), because
$$
 z=r\left[u_i\cos\lambda_i-\sqrt{1-u_i^2}\sin\lambda_i\sin\phi_i\right].
$$
They lie in $[-1/2,1/2]$. The assumption $\lambda_i\ne0$ matters in this argument.

## 2. Disjoint short contacts and control supports

Contact arcs from different tori may intersect on the two common spherical plateaus. We first separate them. In the open $w$-disk the curves on a sphere have equations
$$
 w=u_i e_i+b_i\sqrt{1-u_i^2}\,v_i,\qquad b_i=\sin\phi_i.
$$
At offsets zero any two with different axes meet just once at zero and transversely. For all sufficiently small offsets they still have just one intersection on the compact ranges, near zero, by compactness and the implicit function theorem. These intersections are strictly inside the spherical plateaus. For each fixed $i$ choose the offsets so that on its three copies all intersections with other axes have **different** $u_i$ coordinates (on one plateau at a time). Indeed the linearization of the intersection abscissa is
$$
 u_i=(b_j-b_i v_i\cdot v_j)/(e_i\cdot v_j)
$$
where $b_i,b_j$ denote the two actual copies. Distinct pairs give different linear forms by their supports and nonzero coefficients. Avoiding finitely many equalities is possible by taking offsets along a generic line sufficiently close to zero. Arcs from different copies of the same axis do not intersect.

Delete small open subintervals around every such intersection, on both curves, with their projected closures in the $s$ circle disjoint among deletions for the same $i$. Add further cuts, also with disjoint closures for that $i$, so that every remaining closed piece has arbitrarily small length. For instance take disjoint slightly staggered finite meshes avoiding the original finitely many cut centers, then shrink all the cuts. Choose the length so the oscillation of $z$ on each piece is below $1/100$ of the positive argument separation for its axis. Each $s$ still belongs to the interiors of pieces of at least two copies. By a further sufficiently small shrinkage of these closed pieces the same holds. There are now finitely many disjoint short contact arcs. Thicken their parameter intervals slightly for the actual contacts and leave compact interior subintervals for control supports. One may arrange that *open* subintervals where cutoffs equal one give double coverage. All choices are made with strict margins. Include the $M$ images. No reflected arc meets a positive arc.

Work in $\mathcal X_i(s,z',y)=X_i(s,\phi_i+z')+y\,n_i(s,\phi_i+z')$, normal coordinates of $\partial T_i$, with positive $y$ outside the solid torus. Here $z'$ is an angular increment, not the physical height $z$. Make a disjoint narrow capsule inside each chart with wall
$$
             y=-{z'}^2 A_i(s,z'),\qquad A_i(s,0)>0
$$
on the whole required contact interval, passing smoothly to a positive clearance at the ends. For example take
$$
       (1+y/\epsilon)^2+({z'}/\epsilon)^2+\xi(s)<1,
$$
with $\xi$ zero on the contact interval and increasing smoothly to above one across each end, crossing one regularly. Extend the zero set a little beyond all control supports. This is a smooth topological ball. Its closure is inside all the closed solid tori: for others the transverse angular coordinates have the margin above and only the radial limits need checking, which are already imposed by $\overline{T_i}$. It meets no other observation surface except on the common radial caps. Where $r$ is near one of those limits, the observation surface of any $j\ne i$ near the contact is the corresponding sphere. For the coordinates of that observation on this sphere one has
$$
    \partial_{z'} u_j=\sqrt{1-u_i^2}\cos(\phi_i+z')\, e_j\cdot v_i
$$
on the parametrized $i$ meridian surface, hence the derivative stays nonzero on the sphere graph over that surface near all common contacts. In fact the same angular expression with a smoothly changed meridional latitude holds on the normal offset to the sphere, as the meridian normal flows preserve $\phi_i+z'$. The graph is $y=B(s)\ge0$, independent of $z'$, near such contacts. The sign is because $\overline T_i$ is between the two spheres and its outer normal has strictly positive inner product with the relevant spherical outward normal of that annulus there. Thus the cross observation in an active chart has a gap $B(s)+{z'}^2 A_i$. One can cut off in $s$ within these charts and retain a positive clearance everywhere else except in fixed inactive portions of the wall. The physical $\phi_j$ integration over a cross chart can use $s$ as variable at fixed $u_j$ because the indicated derivative is nonzero. This is the transversality used below.

## 3. Genuine complex pressure rank

We give details of the thin-set limit used twice. A finite union of smooth compact arcs in a bounded ball has $H^1$ capacity zero. For an arc of bounded length use a Lipschitz cutoff equal to one up to distance $a^2$, tapering linearly in log distance to zero at $a$. Its $L^2$ norm goes to zero and its squared gradient integral is $O(1/|\log a|)$ by the $O(t^2)$ tube volume estimate on dyadic shells. Taking a finite maximum works for unions. One may smooth these cutoffs with slightly adjusted inner and outer widths.

Consider exterior Dirichlet solutions on a fixed enclosing ball, zero extended through all solids and equipped with the exact outgoing boundary operator for the scattered field. Suppose the solids contain a fixed smooth solid (possibly a finite disjoint collection, or empty), the extra material lying in shrinking neighborhoods of fixed arcs. Assume the limiting exterior is connected. The closed subspaces of $H^1$ of functions zero in the solids have weak limits contained in the subspace for the fixed solid. Conversely every element of that limiting subspace can be approximated strongly by functions in the varying subspaces. First approximate by smooth functions vanishing near the fixed solid, by the smooth-boundary zero-trace property, then multiply by one minus a cutoff as above, using a diagonal sequence. These statements apply even if the extra material has little smooth junctions exterior to the fixed solid.

For completeness the boundary form on this ball is
$$
 a(f,g)=\int (\nabla f\cdot\nabla\bar g-f\bar g)
                 -\int_{\partial B}(\mathcal T f)\bar g,\qquad
 a(U,g)=\int_{\partial B}(\partial_n p-\mathcal T p)\bar g,
$$
where $\mathcal T$ is the outgoing Dirichlet-to-Neumann map. It is bounded from $H^{1/2}$ to $H^{-1/2}$ with nonpositive real part in the trace pairing. For example each spherical degree has eigenvalue $({h_l^{(1)}})'(R)/h_l^{(1)}(R)$ at radius $R$. The squared modulus of $h_l^{(1)}(R)$ is $R^{-2}$ times a polynomial in $R^{-2}$ with positive coefficients. To see this, $R h_l^{(1)}(R)$ is a unit-modulus constant times $e^{iR}$ times a polynomial of degree $l$ in $i/R$ with real coefficients and constant one, by the elementary spherical recurrence. For $f=|R h_l^{(1)}(R)|^2$ the radial ODE gives
$$
 f'''+4(1-l(l+1)R^{-2}) f'+4l(l+1)R^{-3} f=0.
$$
With $f=\sum c_m R^{-2m}$ this gives
$c_{m+1}/c_m=(2m+1)(l(l+1)-m(m+1))/(2(m+1))$ up to the terminating index. Hence the real part of the logarithmic derivative for $h_l^{(1)}$ is between $-(l+1)/R$ and $-1/R$, and the Wronskian gives imaginary part $1/f\le1$. This proves the stated bound.

The form gains coercivity by adding twice the mass. The limiting homogeneous outgoing problem has only the zero solution by the positive imaginary Wronskians and interior continuation in the connected exterior. This proves uniform boundedness of the total solutions: divide an unbounded sequence by its $H^1$ norms, take a weak limit and use the strong testing approximation just proved. The limit solves the homogeneous limiting problem and vanishes. Compactness in $L^2$ and the coercive estimate then contradict normalization. For the bounded solutions the same argument identifies the limit and gives strong convergence by testing with the difference from a strongly approximating sequence for it. The equation yields smooth local convergence away from the changing sets, including on fixed smooth boundary pieces where the geometry remains unchanged. This uses the ordinary interior and homogeneous Dirichlet local estimates with nested smaller patches.

First shrink the disjoint capsules to their finitely many separate arcs. All closures then lie in arbitrarily small disjoint smooth neighborhoods of those arcs, chosen so that the oscillation in incident phase in each neighborhood is still below $1/50$ of the corresponding separation. The limiting solution is $p$. Thus on **all** the enclosing boundaries the true total lies strictly inside the chosen sector of complex width below $1/5$ of the separation, centered at a reference incident argument of each arc. Both real projections defining the open sector have strictly positive outer values, and zero values on that component. The interior maximum principle and boundary point lemma give strictly positive derivatives into the fluid for both projections at every contact. Indeed the Helmholtz operator in these neighborhoods becomes a uniformly elliptic operator without zero-order term upon writing the function as $\cos(z)$ times a new unknown and dividing by $\cos(z)>0$. The neighborhoods may be chosen as elementary tubes with connected annulus outside the capsule. Thus fixing sufficiently thin **positive** capsules gives pressure vectors positively separated from collinearity at all required pairs of tips. This argument does not presume the pressure itself has the incident amplitude.

Connect the positive components by a tree of thin tubes and use its reflection for the negative ones. A single bridge crosses near $e_y$ as above. The paths attach on back sides with positive clearance from every observation surface. For explicit routing, inside the common open set first use a short inward path from each contact arc midpoint to a point a fixed small distance inside all tori, in its own disjoint chart. Join those points in the open connected $x>0$ part, also including one point for the bridge, by finitely many simple smooth arcs with disjoint interiors, possible by small general-position perturbations in dimension three. Use a straight short segment across the mirror near $r e_y$ and its half-connections. All compact subarcs off the initial paths have positive clearance from the contact arcs. This routing can be fixed before choosing the capsule radii. Junctions may be separated along the back of each capsule, or one can use interior tree junctions. For fixed capsules take the compact connecting arcs with ends normal to the wall and thicken them to much smaller radius. Use ordinary circular tubes away from junctions and small balls at interior vertices. Smooth transverse rims outward in arbitrarily small neighborhoods, preserving the fixed tips. For example in two local defining coordinates replace the minimum defining the union by its smooth concave regularization equal to the minimum outside a small neighborhood of equality and no bigger than the minimum. On the zero level here the coordinate gradients are independent. This adds only a vanishing neighborhood of the seams. The construction adds material and the graph of connections is a tree. The boundary remains connected, smooth, embedded and one-sided, since each tube joins separate components after deleting one disk from each sphere and inserting an annulus. This also shows the complement is connected, or one can use separation by the connected closed boundary. In the second thin limit the true pressure on the compact active tips converges smoothly to its fixed-capsule values. Choose fixed connecting dimensions small enough to retain the rank everywhere.

We may also arrange that $\Re U>1/2$ on the sphere of radius $3/4$, first for the capsules by convergence to $p$ ($\cos(3/4)>1/2$), then for the connections by the second limit. Consequently $\Re U>0$ in the fluid inside that sphere and $\partial_\nu\Re U>0$ on the whole wall, again by the quotient maximum principle and Hopf. The interior fluid in this ball is connected because paths in the exterior can be brought inside the enclosing sphere by radial truncation beyond all the material. This strict bound persists for small smooth perturbations by continuity. In particular it is an independent obstruction to a physical crossing match for these specific small shapes.

## 4. Auxiliary patches and the free sections

Choose two reflected small patches in the interior of the common open set on a tube away from all junctions and active tips. Flatten a disk and insert the smooth family of pits in the annulus lemma below, preserving reflection. The flattening on a sufficiently small patch is arbitrarily small in $C^1$ by using a cutoff of the quadratic remainder in tangent coordinates. Insert the pits with arbitrarily small $C^1$ size. The true solutions and pressure at the fixed tips depend continuously under this modification: the pullback of the bounded-ball form to the old domain changes arbitrarily little in operator norm on $H^1$ and is uniformly invertible by the old inverse, and the tips have unchanged charts. Local estimates likewise apply to the sphere at radius $3/4$. Keep the two strict margins. Finite additional normal controls supported on the flat annuli can later be chosen without any contact constraint.

In this construction we may keep the whole closed material away from the compact portions, $1/4\le r\le1/2$, of the following free sections for each $i$:
$$
 w=a e_i-\beta\sqrt{1-a^2}\,v_i,\qquad -1\le a\le1,\qquad x>0\quad (|a|<1).
$$
Take a common $\beta<1$ sufficiently close to one. Indeed the positive material is bounded away from $x=0$ except near the single bridge at $+e_y$, and near that bridge $w\cdot v_i>0$ for every $i$. At the limiting ends the axial directions themselves are away from the material by the strip bounds. These sections have open clearance for all finite radii. They allow analytic continuation of the independent ridge derivatives in the adjoint argument. Also for each boundary parameter of each torus there is a free open azimuthal interval with $\cos\phi_i\ne0$.

We now have one fixed symmetric legal base $A_0$. Its original plane response is symmetric so every first cosine integral vanishes. Near each active part the entries of the two-real-row principal matrix for its own observation are nonzero real multiples of the respective true pressures, and every point has rank two with a uniform bound for this fixed construction. These conclusions include the smooth modified base, not just the disconnected limit. No bound uniform in the number or separation of the axes is claimed.


# Chapter cost2-normal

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


# Chapter cost3-annuli

# 小凹坑外平环上的单个实双线性压力律

本稿给出可预先固定的光滑壁片。两支可能完全未知的零迹场只要在这些平环上满足同一个实压力关系，就必须在流体中互为常数倍的复共轭。所用的是两个法导，区别于 HM 的 mirror-phase-rigidity 中一个横过真实壁的比较场值与一个法导。这里只构造一类壁片，不对任意无解析子片的壁作此断言。

## 1. 壁面和结论

取正交局部坐标 \((Y,t)\in\mathbb R^2\times\mathbb R\)，正 \(t\) 指向流体。原点在原平壁内部。令
\[
 r_n=2^{-n},\quad Y_n=r_n e_n,\quad
 \epsilon_n=e^{-1/r_n^2},\quad a_n=e^{-1/r_n^4}.
\]
\(e_n\) 为预定单位平面向量，每个尾列稠密。例如依次串接 \(m=1,2,\ldots\) 的等分圆周点列。取 \(0\le\chi\in C^\infty_c(B(0,1))\)，积分正。在平壁一小盘改成
\[
 t=-h(Y),\qquad
 h(Y)=\sum_{n\ge n_0}h_n(Y),\qquad
 h_n(Y)=a_n\chi((Y-Y_n)/\epsilon_n),                         \tag{A1}
\]
流体在上方。起始 \(n_0\) 充分大，各 \(B(Y_n,r_n/8)\) 互离且在给定盘内。每个固定阶 \(j\) 的导数代价 \(O_j(a_n\epsilon_n^{-j})\) 比 \(r_n\) 的任意幂小，故总图在 0 平坦且光滑。加大 \(n_0\) 可令任意预定有限数目的光滑范数任意小。记可改平环
\[
 \Gamma_n=\{t=0,\ 5\epsilon_n<|Y-Y_n|<r_n/16\}.              \tag{A2}
\]

**引理**　令 \(U,Z\) 在该壁同侧的局部流体中解 \((\Delta+k^2)U=(\Delta+k^2)Z=0\)，光滑到界、零 Dirichlet 迹。设 \(U\) 的任一固定非零实投影均不在此局部流体恒零。若每个 \(\Gamma_n\) 上有
\[
                   \Re\{(\partial_t U)(\partial_t Z)\}=0,     \tag{A3}
\]
则存在实常数 \(c\) 使得 \(Z=i c\,\overline U\) 在局部流体中成立。因而在两者都齐次的同一连通分支内处处成立。无需假设原点压力非零。

对真实单向平面波总场，投影前件自动满足。在整个连通自身外域内作解析延拓，再在无穷远处沿入射相位保持且相应实投影非零的直线取极限即可。

## 2. 平面上的实际迹及逐坑分解

设
\[
  q(Y)=U_t(Y,0),\qquad z(Y)=Z_t(Y,0).
\]
二者光滑，坑口内是流体内导数，平环上才直接使用 (A3)。令 \(f_n(Y)=U(Y,0)\) 在第 \(n\) 个坑口盘上取实际值，盘外延成零。它是光滑紧支函数，因为截断处有平壁零迹。其伴随版本记 \(b_n\)。以下 \(O(r_n^\infty)\) 指对每个 \(N\) 有 \(O_N(r_n^N)\)。由完整零壁条件
\[
 \begin{split}
 f_n(Y)&=\int_{-h_n(Y)}^0 U_t(Y,t)\,dt
       = h_n(Y)\big(q(Y_n)+O(\epsilon_n+a_n)\big),\\
 b_n(Y)&= h_n(Y)\big(z(Y_n)+O(\epsilon_n+a_n)\big).              \tag{A4}
 \end{split}
\]
此处仅在该坑口盘内积分，盘外两边均为零。每阶固定的 \(C^j\) 范数都是 \(O(r_n^\infty)\)，可将积分写成 \(h_n\) 乘固定区间内的积分后微分，逐阶使用壁侧真解的有界导数。体积
\(m_n=\int h_n=a_n\epsilon_n^2\int\chi>0\) 虽极小，下面的全部误差在除以 \(m_n\) 后仍超任意幂小。

置 \(G_k(X)=\cos(k|X|)/(4\pi |X|)\)，并在 \(t>0\) 取
\[
     P_n(Y,t)=-2\partial_t\int G_k(Y-Y',t)\, f_n(Y')\,dY'.        \tag{A5}
\]
它在上半空间齐次，平面迹为 \(f_n\)。\(k=0\) 是标准 Poisson 核 \(t/(2\pi |X|^3)\)，修正项在固定小球内为 \(O(t/|X|)\)。故在该球上 \(|P_n|\le C\|f_n\|_\infty\)。对固定 \(j\)，有
\[
   \|\partial_t P_n(\cdot,0)\|_{C^j}
           \le C_j \|f_n\|_{C^{j+2}}                             \tag{A6}
\]
在固定小盘内成立。对调和部分，先将横导数移到密度上，再在 \((P_n(Y,t)-f_n(Y))/t\) 的近区 \(|Y'-Y|<1\) 减掉一阶奇项。被积余项受 \(C|Y'-Y|^{-1}\|f_n\|_{C^2}\) 控制，远区可积。含 \(k\) 的修正除以 \(t\) 后也是局部可积的同阶核。这还证明了一阶法导连续到界，其余阶可由齐次方程递推或使用平面椭圆边界正则性。

在 \(B((Y_n,0),r_n/8)\) 上半球，\(U-P_n\) 的平面迹全零。奇反射得到整个球内一致有界的真实 Helmholtz 解。记其平面法导为 \(Q_n\)，对 \(Z,b_n\) 同样得到 \(Z_n\)。由 (A6)
\[
 Q_n-q,\quad Z_n-z = O(r_n^\infty)\quad\text{在第 }n\text{ 盘上每个固定阶范数内}.       \tag{A7}
\]
任取实单位平面方向 \(\theta\)，把这两个背景法导限制至 \(Y_n+w\theta\)，仍记 \(Q_n(w),Z_n(w)\)。它们在 \(|w|<\delta r_n\) 全纯且一致为 \(O(r_n^{-1})\)，其中 \(0<\delta<1/32\) 与 \(n,\theta\) 无关。这可由乘 \(e^{k\tau}\) 作四维调和提升并在半径 \(r_n/16\) 的四维球应用 Poisson 公式直接看到。场点沿一个方向复移小于固定倍数的球半径时，核分母平方距仍离零有固定比例余量，求一次法导至多损失一个逆半径。

## 3. 负一次 Laurent 系数

在 \(w>5\epsilon_n\) 的平环上，(A5) 的平面法导等于
\[
 T_n(w)=\int K(\ell) f_n(Y')\,dY',\qquad
 K(\ell)=\frac{\cos(k\ell)+k\ell\sin(k\ell)}{2\pi\ell^3},
 \qquad \ell=|Y_n+w\theta-Y'| .
\]
在复环 \(5\epsilon_n<|w|<\delta r_n\) 上选
\[
 \ell=w\left(1-\frac{2\theta\cdot (Y'-Y_n)}w
                  +\frac{|Y'-Y_n|^2}{w^2}\right)^{1/2}.
\]
括号的值位于 1 的半径 \(11/25\) 内，取近 1 分支。这是从正实 \(w\) 继续，无须与负实方向的物理核相等。由 (A4)，在 \(|w|=\delta r_n/2\) 有
\[
 \frac{T_n(w)}{m_n}=q(Y_n)K(w)+O(\epsilon_n r_n^{-4}+a_n r_n^{-3}). \tag{A8}
\]
确实 \(\ell-w=O(\epsilon_n)\)，而这一小邻域内 \(K'=O(r_n^{-4})\)。对 \(Z\) 的同类项记 \(S_n(w)\)，把 (A8) 中的 \(q\) 换成 \(z\) 即可。

实压力律 (A3) 说明正实区间上
\[
       \Re\{(Q_n+T_n)(Z_n+S_n)\}=0.
\]
令该全纯乘积为 \(F\)，则 \(F(w)+\overline{F(\bar w)}\) 在整个复环恒零。故 \(F\) 的各个 Laurent 系数均为纯虚。背景乘积 \(Q_nZ_n\) 没有负次项。在 (A8) 的积分圆上除以 \(m_n\) 后，两奇项乘积是 \(O(m_n r_n^{-6})\)，两个混合项的余量是 \(O(\epsilon_n r_n^{-5}+a_n r_n^{-4})\)。它们对负一次系数的贡献仍是 \(O(r_n^\infty)\)。因此由
\[
 K(w)=(2\pi)^{-1}\big(w^{-3}+\tfrac{k^2}2 w^{-1}+O(w)\big)
\]
提取负一次系数、取实部，乘 \(4\pi\) 并代入 (A7) 可得
\[
 \Re\{q\,\partial_{\theta}^2 z+z\,\partial_{\theta}^2 q
                                      +2k^2 qz\}(Y_n)=O(r_n^\infty).
\]
另一方面，\(\Re(qz)\) 在距离 \(Y_n\) 为 \(6\epsilon_n\) 的平环上及其邻域恒零，逐阶微分后使用平面上统一有界的下一阶导数即可知其在 \(Y_n\) 的各阶导数都是 \(O(r_n^\infty)\)。两式相减给出
\[
              \Re\big((\partial_\theta q)(\partial_\theta z)\big)(Y_n)
                         =O(r_n^\infty).                       \tag{A9}
\]
此处负一次系数隔离的是核的单极与背景二阶项。不能直接将超小凹坑的压力效应和一个含未知解析背景的有限 Taylor 截断作数量比较。先消去整个正幂背景才可除以 \(m_n\)。

## 4. 形式分式给出实常数

一个光滑函数若在 \(Y_n=r_ne_n\) 上为 \(O(r_n^\infty)\)，则其在 0 的所有 Taylor 系数为零。否则最低非零齐次项在某个弧上远离零，与每个尾列的方向稠密性矛盾。对 (A9) 只取 \(\theta=(1,0),(0,1),(1,1)/\sqrt2\) 即可极化为任意方向。于是以下是关于 \(Y\) 的形式级数恒等式
\[
           \Re(q z)=0,\qquad
           \Re\big((\partial_\theta q)(\partial_\theta z)\big)=0
                       \quad\text{对全部实 }\theta.             \tag{A10}
\]

\(q\) 的实部虚部作为形式级数实线性无关。否则某非零实投影的 \(U\) 在 0 具有零法导射流，壁面 (A1) 在 0 平坦，故同一投影的值射流沿平面也为零。由 Helmholtz 方程递推得全射流零，违背光滑 Dirichlet 壁的有限消失阶，见 [cost2-normal.md](cost2-normal.md) 第 3 节的局部频率证明。

令 \(K_0=\operatorname{Frac}\mathbb R[[Y_1,Y_2]]\)。第一式在 \(K_0[i]\) 中给 \(z=i b\,\bar q\)，其中 \(b=-i z/\bar q\in K_0\)。因
\(\Re(i b\,\partial_\theta q\,\partial_\theta\bar q)=0\)，第二式给
\[
 (\partial_\theta b)\,\Im(\bar q\,\partial_\theta q)=0
                      \quad\text{在 }K_0[\theta_1,\theta_2]\text{ 中}.
\]
第二个一次多项式不恒零。否则 \(\Im q/\Re q\) 的两导数皆为零，即该比值为实常数，违背刚证明的独立性。这里常数域确为实数，例如将 \(K_0\) 嵌入迭代 Laurent 域 \(\mathbb R((Y_1))((Y_2))\)，先按 \(Y_2\) 求导再按 \(Y_1\) 求导。由无零因子性 \(\partial_\theta b\) 恒为零，故 \(b=c\in\mathbb R\)。

此时 \(Z-i c\overline U\) 的平面法导射流为零，平面值射流也由壁的平坦性为零。再次由方程递推和光滑零壁的有限消失阶，得到该差在流体中真实为零。引理证毕。

**限制**　本引理使用特制的局部无源几何、完整真零迹及每一小平环上的实关系。若壁片换成未改动的解析平面，仅给一条类似 (A3) 的关系不够。解析 Cauchy 问题允许 \(q\) 为任意非零解析复数据、\(z=i b\bar q\) 中 \(b\) 为任意非常数实解析数据，在局部“造出”这种自由度。这些局部场未必来自指定的全局辐射问题。


# Chapter cost3-cokernel

# 离轴环体的完整一阶余核排除与额外真实观测

这里研究沿镜面内一条直线的一阶角向投影。处理不含接收球、全部材料都在离轴环体闭包内的模型。证明覆盖**任意分布**对偶，不要求在触壁处预先建立伴随正则性。核心是 [cost3-annuli.md](cost3-annuli.md) 的真实双法导引理。几何实例与有限控制见 [cost3-controls.md](cost3-controls.md)。

## 1. 假设和结论

令 \(L\) 是直线，取绕它的柱坐标 \((\rho,\phi,t)\)，第一横向坐标为 \(x=\rho\cos\phi\)。\(M\) 反射 \(x\mapsto-x\)。对一组有限互不相交、闭包互离的光滑有界盘 \(D_j\Subset\{\rho>0\}\)，设
\[
 T_j=\{(\rho,\phi,t):(\rho,t)\in D_j\},\quad
 \Sigma_j=\partial T_j,\quad T=\bigcup T_j,\quad
 \Sigma=\bigcup\Sigma_j,\quad E_0=\mathbb R^3\setminus\overline T .
\]
\(E_0\) 连通，其每条非轴角轨道整圈可用。用 \(s\) 表示各 \(\partial D_j\) 的弧长变量，\(X_j(s,\phi)\) 为相应壳点。取合法障碍物 \(A\subset T\)，外域 \(G=\mathbb R^3\setminus\overline A\)，允许 \(\partial A\) 触及 \(\Sigma\)。多个分离环体且各有材料时，本节也允许中间模型的材料分量分离，只要求整体外域连通、真实 Dirichlet 问题良定和光滑完整壁。不能据此把分离的多件材料当成原题单件合法材料。单环体中可有多个内流体分支。

假设如下。

1. \(T\cap G\) 有有限个连通分支 \(C_\ell\)，每支都从一片 \(\Sigma\cap G\) 开口可进入 \(E_0\)。这一开口只须局部非空，角轨道不必全开。
2. 每个 \(s\) 至少有一处角度使 \(X_j(s,\phi)\in G\)。可有多个触壁支、变触角或大块接触，不要求一个固定角度处处可用。
3. 在每支 \(C_\ell\) 内侧邻接的真实壁上、距 \(\Sigma\) 正距离处，有一片按小凹坑引理 (A1) 制作的壁。允许实光滑法速 \(h\) 支撑于这些壁片的平环 (A2) 并集内。用 \(\mathcal H\) 记所有这种紧支撑法速，单个速度只需有限多个环，且不碰接收位置或额外压力测点。

令 \(U\) 为真实单向单位入射 \(p=e^{ikd\cdot X}\) 的全外域总场，\(q=\partial_{\nu_A}U\)，\(\nu_A\) 指向流体。令 \(V_h\) 为真实出射形导，在全壁取值 \(-h q\)。定义固定壳的读数
\[
 (\mathcal F V)_j(s)=\int_0^{2\pi}\cos\phi\, V(X_j(s,\phi))\,d\phi .  \tag{B1}
\]
在共边处取光滑单侧值。这里只用固定壳和支撑远离壳的真实法速，因此 \((\mathcal F U)'h=\mathcal F V_h\)。实际应用中 \(d\) 平行于原镜面，\(M\) 保持入射，故 \(\mathcal F p=0\)。证明密度不需要这一对称性。

还可同时取下列有限额外读数，合称 \(P V_h\)。

- \(E_0\) 内有限个不同的**非轴点**的任意有限阶复空间射流，取模去掉局部 Helmholtz 方程导致的线性关系。精确定义是各点所有局部 Helmholtz 解的该阶射流所成有限维空间。允许其任意独立实坐标组合。
- \(\partial A\cap T\) 上远离各控片的有限个不同点的复压力 \(\partial_{\nu_A}V_h\)，含任意固定阶壁切向射流。这些点周围材料不动，故也是实际压力导数。壁面不要求解析。

**定理**　实线性映射
\[
 h\in\mathcal H\longmapsto
             (\mathcal F V_h, P V_h)                              \tag{B2}
\]
在 \(\prod_j C^\infty(\partial D_j;\mathbb C)\) 与上述有限维读数空间的直积中稠密，均看作实空间。因而同一基体上每个有限维商都可精确补齐。未断言单靠这些法速即可满射到无穷维光滑函数空间。

## 2. 真实伴随与小凹坑引理

假定某实连续线性泛函消去 (B2)。将它写作复线性泛函的实部，令
\[
 \Lambda(v)=\sum_j\langle g_j,(\mathcal F v)_j\rangle
             +\ell_{\rm ext}(v)+\ell_{\rm wall}(v),             \tag{B3}
\]
其中 \(g_j\) 为任意复分布，\(\ell_{\rm ext},\ell_{\rm wall}\) 是第 1 节两组读数的复组合。实部测试为 \(\Re\Lambda(V_h)=0\)。任一实线性泛函 \(\lambda\) 的复化可取 \(\lambda(v)-i\lambda(iv)\)，不需要把实速度复化。分布配对为双线性。

记 \(\mathcal L=\Delta+k^2\)。\(R_A f\) 为紧支光滑右端 \(f\) 在 \(G\) 的零 Dirichlet 出射解，约定 \(\mathcal L R_A f=f\)。允许 \(f\) 光滑到壁，支撑可碰壁。定义转置
\[
                     \langle Z,f\rangle=\Lambda(R_A f).         \tag{B4}
\]
这里在光滑到界的测试函数上也保留这个定义。其连续性来自标准光滑外域 Dirichlet 正则性。例如可在一大球截断并加精确外部出射 DtN 条件。固定紧集右端的解由唯一性和 Fredholm 估计在局部 \(H^1\) 连续，再由远离截断球的光滑 Dirichlet 椭圆估计逐阶提高，到界取迹、与有限阶分布配对均连续。亦可用球外自由势和光滑壁的可逆组合层势表示。这里只调用通常的正向出射问题，不使用某个有界内域在 \(k^2\) 非共振。

在开集 \(G\) 内作为分布，
\[
 \mathcal L Z=S+\ell_{\rm ext},\qquad
 \langle S,v\rangle=\sum_j\langle g_j,(\mathcal F v)_j\rangle .    \tag{B5}
\]
此处 \(S\) 也按同一公式定义在整个空间，\(\ell_{\rm ext}\) 选任意点导数代表。测试 \(f=\mathcal L v,\ v\in C^\infty_c(G)\) 时 \(R_A f=v\)，得 (B5)。即使点射流只取 Helmholtz 子空间，也可任意线性延到全射流，用于定义 (B4)。不同延拓在相应点以外不影响论证。

在远离 \(\Sigma\) 和有限测点的每个控片附近，\(Z\) 是光滑到界、零 Dirichlet 迹的真解。它在远方出射。为核对这些断言和边界配对，取 \(\mathcal L_x G_A(x,y)=\delta_y\) 的出射 Dirichlet Green 核。Green 第二公式给双线性互易 \(G_A(x,y)=G_A(y,x)\)，两个出射项在大球的反对称通量趋零。离开对角线，核在各自两变量光滑到壁、各变量壁迹为零。在分离紧集上，这也可从局部椭圆估计和互易逐阶得到。具体地，固定彼此严格分离的两块，右端支撑在一块，则解在另一块齐次且零边值，由任意阶局部估计得到该解算子从 \(L^2\) 到任意固定阶的一侧平滑。用互易得另一侧平滑，配合中间截断可同时取得两侧平滑。中间截断取在两块间，交换子是一阶并支撑于第三个分离区域，在该区域的核对右端、在测试块的核对该区域分别作上述估计后复合。远场出射则由大球表示，源参数和其有限阶导数均可在固定球迹上先取再作出射延拓。

于是 \(Z(x)=\Lambda_y G_A(x,y)\) 在这些位置成立。对光滑 Dirichlet 数据 \(-h q\) 的出射解，Green 公式给
\[
        V_h(y)=\int_{\partial A}h(X)q(X)
                  \,\partial_{\nu_A(X)}G_A(X,y)\,dS_X .
\]
核的符号来自 \(\nu_G=-\nu_A\)。由于法速支撑与 (B3) 的支撑分离，可把 (B3) 移入积分。任意实测试得
\[
            \Re\{q\,\partial_{\nu_A}Z\}=0
                  \quad\text{在所有可改平环上}.                  \tag{B6}
\]
没有在壳面接触处对 \(Z\) 作点值或能量假设。小凹坑引理对每个 \(C_\ell\) 给出实常数 \(c_\ell\)，满足
\[
                Z=i c_\ell\,\overline U\quad\text{在 }C_\ell.     \tag{B7}
\]

## 3. 角导传播和有限测点

写 \(\mathcal J=\partial_\phi\) 为绕 \(L\) 的无穷小刚体旋转，在轴上按 Cartesian 向量场定义。令 \(\mathcal B=\mathcal J^2+1\)，与 \(\mathcal L\) 交换，且在整个空间的分布意义下
\[
                         \mathcal B S=0.                         \tag{B8}
\]
确实 \(\mathcal J\) 无散度，沿每个角轨道分部两次即得 (B8)，没有对不规则 \(s\) 系数求导。

固定 \(C_\ell\)，在它的一个自由开口附近取小球，避开所有测点和材料。由 (B5)、(B8)，
\(\mathcal B(Z-i c_\ell\overline U)\)
在该球内分布齐次，而由 (B7) 在球的内侧为零。解析性和唯一延拓使它在整个小球为零，并在去掉有限测点的连通 \(E_0\) 中为零。沿远处轴线，\(\mathcal J\) 的向量场值为零，故 \(\mathcal J^2 f=\mathcal J(\mathcal J f)\) 也为零，对任何轴上光滑函数都成立。此时 \(\mathcal B f=f\)，没有轴上额外项。因此
\[
         Z=i c_\ell\overline U\quad\text{在远处轴线上}.
\]
左边出射衰减，右边模趋于 \(|c_\ell|\)，故 \(c_\ell=0\)。逐分支应用后
\[
       Z=0\quad\text{在 }T\cap G,\qquad
       \mathcal B Z=0\quad\text{在 }E_0\text{ 去掉有限测点处}.    \tag{B9}
\]

先消除 \(\ell_{\rm ext}\)。每个非轴测点可置于小的柱坐标乘积盒内，盒内不含其他源。对去掉测点所在经线基点 \((\rho_*,t_*)\) 的横向基盘，每条角线均满足常微分方程 \((\partial_\phi^2+1)Z=0\)。取两个不穿过测点且正弦余弦矩阵可逆的固定角度，由这两片上的解析值解出两个解析系数，表示该盒中的 \(Z\) 为
\[
                    A(\rho,t)\cos\phi+B(\rho,t)\sin\phi .
\]
系数在基点也解析，故表示式给去心解的解析延拓，并由连续性在同一角轨道的其余点相符。这一延拓齐次。原分布和延拓至多相差支撑在该点的分布。由 (B5)，在该测点的源等于 \(\mathcal L\) 施于这样的点分布，必消去任意局部齐次解。于是 \(\ell_{\rm ext}\) 在约定的射流空间上为零。可从 (B3) 删去它，按新泛函重做 (B4)，在有限点以外所得函数不变。此时 (B9) 在整个 \(E_0\) 成立。

再消除 \(\ell_{\rm wall}\)。在每一内壁压力测点附近取与壳和其余测点分离的小图盒。给任意光滑紧支法导数据 \(a\) 在此壁片，可构造光滑到界的局部紧支函数 \(v\)，满足零迹、\(\partial_{\nu_A}v=a\)，且 \(\mathcal L v\) 在壁上平坦。方法是用法距坐标逐次解出所有法阶射流，使每阶方程在壁上成立，法二阶系数为一。用带缩小截断的 Taylor 和实现该射流，亦即将第 \(j\) 项在法距方向截断至足够窄使其在所有 \(\le j-1\) 阶范数中小于 \(2^{-j}\)，低阶单独保留，最后在图盒内截断。支撑可保持在给定盒中。因 \(\mathcal L v\) 平坦，它在所有固定光滑范数下均可由盒内离壁紧支函数逼近，只须在法距 \(\epsilon\) 内截断后令 \(\epsilon\to0\)。这些函数均被 (B9) 的内侧零分布消去。由 (B4) 的到界连续性及 \(R_A(\mathcal L v)=v\) 得
\[
               0=\Lambda(v)=\ell_{\rm wall}(v).
\]
法导 \(a\) 任意，故壁压读数的系数也全为零。在 (B3) 中删去它们不影响开流体内 \(Z\)，因为支撑局限测点且所取压力射流坐标独立。

## 4. 任意分布壳源的消除

令 \(\Psi\) 为全空间自由出射势
\[
 \Psi=\left(-\frac{e^{ik|X|}}{4\pi |X|}\right)*S.
\]
在 \(G\) 内 \(H=Z-\Psi\) 为齐次分布，故解析，且远方出射。由旋转卷积或 (B8) 知 \(\mathcal B\Psi=0\)。在壳的两侧 \(\Psi\) 沿每一条完整角轨道为纯余弦模态，写作 \(\psi(\rho,t)\cos\phi\)。这是因为它满足该角向方程，又关于 \(\phi\mapsto-\phi\) 偶。由 (B9)
\[
 H=-\Psi\quad\text{在 }T\cap G,\qquad
 \mathcal B H=0\quad\text{在 } E_0 .                            \tag{B10}
\]
关键是 \(\Psi\) 在整个 \(T\) 内光滑，\(H\) 在所有自由开口处跨壳光滑，而不必在接触处单独估计 \(Z\)。

定义一个全空间拼合场，在 \(T\) 取 \(-\Psi\)，在 \(E_0\) 取 \(H\)。固定任一壳基点 \(s\)。由假设 2 有一个跨壳经线小盘与一个开角区间，其乘积全在 \(G\)。在该区间中选两个角度使正弦余弦矩阵可逆。由 \(H\) 在这两片上的解析值解出解析系数 \(A,B\)。盘的内侧由 (B10) 知 \(A=-\psi,\ B=0\)。盘的外侧有完整自由轨道且满足角方程，故 \(H=A\cos\phi+B\sin\phi\) 对外侧全角成立。在整盘 \(A\cos\phi+B\sin\phi\) 即给内外两式的统一解析延拓，自动齐次。这实现了跨过同一经线基点上所有接触角度的拼合。逐点作此操作，两侧已经相同的函数保证延拓唯一。得到全空间齐次出射解，故恒为零。特别
\[
                         \Psi=0\quad\text{在 }T .                \tag{B11}
\]

最后不从分布 \(g_j\) 直接取单层势的点迹。任给 \(f\in C^\infty(\Sigma;\mathbb C)\)，在 \(E_0\) 解以 \(f\) 为边值的出射 Dirichlet 问题，并把解光滑延入 \(T\)，记全空间光滑函数为 \(w\)。延拓只供测试，不要求在里面解方程。此时 \(\mathcal L w\) 支撑在 \(\overline T\) 且到壳平坦，由 (B11) 以及向内截断逼近得 \(\langle\Psi,\mathcal L w\rangle=0\)。在无穷远处 \(w,\Psi\) 同为出射解，反对称 Green 通量趋零。因此
\[
    \sum_j\Big\langle g_j,\int_0^{2\pi}\cos\phi\,
                            f(X_j(s,\phi))\,d\phi\Big\rangle
      =\langle S,w\rangle=\langle\Psi,\mathcal L w\rangle=0 .
\]
具体地，可对 \(w\) 先作半径 \(R\) 至 \(2R\) 的径向截断，交换项积分分部后为
\(\int\nabla\chi_R\cdot(\Psi\nabla w-w\nabla\Psi)\)。两出射展开使径向括号为 \(O(R^{-3})\)，故趋零。不需共轭。令 \(f(X_j(s,\phi))=b_j(s)\cos\phi/\pi\)，得所有 \(g_j=0\)。由实 Hahn–Banach 定理即证 (B2)。

## 5. 适用边界

若只需 \(L^2\) 余核，直接取 \(g_j\in L^2\) 即为以上证明的特例。证明不假设内谱缺失，不把原题的真实入射换成任意多项式，不从无界共同流体的外场相等推断隐藏流体场相等。第 3 节的轴上论证只用于迫使常数为零。轴上点观测不能随意加进独立的额外读数。例如当 \(\mathcal F V_h=0\)，整个外部余弦一阶投影由出射 Dirichlet 唯一性为零，轴上 \(\partial_x V_h\) 必然为零。第 3 节的孤立点延拓特意要求额外测点不在轴上。

若材料穿过环体壳，若另有接收球反射项改变了壳源，或同时用多个不同的轴，(B8) 或第 4 节整轨道拼合不再自动成立。本文不将这些情形列入结论。


# Chapter cost3-controls

## 2. 有限个约束可以在原实体逐个增补

对 (B2) 输出取任意独立实连续泛函 \(l_1,\ldots,l_N\)。独立性在定理的目标直积空间中判定，非轴点射流先取模。线性图像
\[
 h\longmapsto (l_j(\mathcal F V_h,P V_h))_{j=1}^N
\]
在有限维空间中稠密即满射。故固定实体上存在实速度 \(h_1,\ldots,h_N\) 使矩阵恰为 \(I_N\)。各速度只需有限个平环，所有新旧控制的支撑与接触壳、测压点分离。增补新约束时，在全部旧约束核内对新独立约束仍满射，这是对新旧坐标一次性满射的直接推论。

令 \(A(c)\) 在这些固定环内作法图 \(\sum c_j h_j\)。在足够小的参数球内有同一环境微分同胚管，材料拓扑和固定壳接触均保留。整个物理 Dirichlet 解在这些有限实参数中光滑依赖。具体地，拉回原域并在固定大球加精确出射 DtN，系数在任意固定光滑范数中光滑依赖，原有界逆的局部扰动公式给解的参数微分，再在固定图上用椭圆估计逐阶提升。支撑远离壳和额外测点，故 (B1) 及点值、压力射流均可直接微分，物理形导迹由移动零迹求导为 \(-h q\)。对所选有限坐标，导数为 \(I_N\)，通常逆函数定理给
\[
 c(y)=y+O_N(|y|^2)
\]
实现全部坐标相对基线精确改变量 \(y\)，含令旧坐标保持不变。每个固定阶的法图代价为
\[
 \left\|\sum_j c_j(y)h_j\right\|_{C^r}
 \le \left(\sum_j\|h_j\|_{C^r}^2\right)^{1/2}
                         (|y|+C_N |y|^2).
\]
这些常数和参数半径均可依赖所取有限泛函。没有关于 \(N\to\infty\) 的支付结论。

## 3. 触壁线性算子的有限余核

设另有真实触壁控制空间 \(X\)，给出线性响应 \(T_0:X\to Y\)，其中 \(X,Y\) 为实 Banach 空间，\(Y\) 是壳读数的有限阶 Sobolev 空间或任意包含光滑函数为连续稠密子空间的目标空间。假设 \(T_0(X)\) 闭且有限余维。另加有限观测的有界一阶响应 \(C:X\to\mathbb R^m\)。则
\[
             \mathcal R=\{(T_0 x,Cx):x\in X\}
\]
亦闭且有限余维。事实上将第二坐标模去 \(C(\ker T_0)\)，在商空间中 \(\mathcal R\) 是 \(T_0(X)\) 上的有界线性图，由 \(X/\ker T_0\to T_0(X)\) 的有界逆得到。取 \(Y\times\mathbb R^m\) 对 \(\mathcal R\) 的商空间，维数记作 \(q\)。商坐标拉回光滑读数和额外有限读数成为独立实连续泛函。由第 2 节，选择 \(q\) 个固定平环实法速，在此商上恰给标准基。这时合并触壁和非接触速度的线性响应满射。

若原 \(T_0\) 在值域上有有界线性右逆 \(R\)，合并后也有有界线性右逆。先用商坐标给出上述 \(q\) 个法速的系数，扣除其响应，余下 \((f,b)\in\mathcal R\)。再用 \(R f\)，最后在 \(\ker T_0\) 中用有限维提升实现 \(b-C Rf\in C(\ker T_0)\)。全部附加代价为固定有限个光滑法速和有限矩阵的代价。若使用光滑尺度，需另核查触壁右逆、参数依赖与有限提升在相应尺度上相容。

## 4. 实际反检验

在第 1 节对称基体，取镜面内远离轴的一个外点 \(X_*\in E_0\)，可把复数 \(\partial_x U(X_*)\) 作为独立额外读数，因为局部 Helmholtz 射流允许任意一阶导数。初始它为零。第 2 节说明可在任意给定的有限个壳坐标都精确保零时，将这个实际量改成任意充分小非零复值。也可同时保持若干远离控制的内壁压力读数。甚至在第 3 节的线性前件下，全壳读数的一阶变化可以为零而该实测量的一阶变化非零。

这一非零实测量严格排除该新实体与其镜像等远场。否则入射不变，Rellich 与沿 \(E_0\) 的解析性将给 \(U=U\circ M\) 在 \(E_0\) 成立，镜面的 \(x\) 导数只能为零。由此，保任意有限壳坐标乃至在可解时保一条轴的角模态，都应另测其他远处方向。第 3 节只给一阶结论，不由它推断实际全壳保零。


# Chapter cost3-many

# 共顶点多轴的精确有限余核

这里采用 lines-base 的离轴几何。主结论是完整的低球谐关系表，包括内外两套径向解，并证明它们恰好穷尽实法速的连续余核。证明不对交叠的球面平台逐张分离源，因而不要求平台互不相交。

## 1. 输出、几何和范围

取任意固定有限个不同的 \(\lambda_i\in(0,\pi/12]\)，\(1\le i\le m\)，以原点为各轴顶点。令
\[
 e_i=\cos\lambda_i\,e_z+\sin\lambda_i\,e_y,\qquad
 v_i=\cos\lambda_i\,e_y-\sin\lambda_i\,e_z,\qquad
 M(x,y,z)=(-x,y,z).
\]
用 \(X=r\omega,\ w=(\omega_y,\omega_z),\ u_i=e_i\cdot\omega\) 和
\[
 \omega=u_i e_i+\sqrt{1-u_i^2}(e_x\cos\phi_i+v_i\sin\phi_i),\qquad
 (\rho_i,t_i)=(r\sqrt{1-u_i^2},ru_i).
\]
取 lines-base 第 1 节 \(1/4<r<1/2,\ |u_i|<3/5\) 的圆角矩形 \(D\)。记 \(T_i=\{(r,u_i)\in D\}\)，\(\Sigma_i=\partial T_i\)，\(\mathcal D=\bigcap_i T_i\)，\(s\) 为 \((\rho_i,t_i)\) 平面内的边界弧长。定义
\[
   F_i(V)(s)=\int_0^{2\pi}\cos\phi_i\,V(X_i(s,\phi_i))\,d\phi_i .       \tag{C1}
\]
实光滑法速 \(h\) 只支撑在下述可改平环上，\(V_h\) 是真实全壁外域形导，迹为 \(-h q\)，\(q=\partial_{\nu_A}U\)。单位入射为 \(p=e^{ikz}\)，\(k>0\)，\(U=p+\) 出射散射场，\(U|_{\partial A}=0\)。取 \(k=1\) 即本轮模型。

要求合法材料 \(A\subset\mathcal D\)，允许触及所有壳面。以下是本稿需要的额外几何条件。

1. 在 \(\partial A\cap\mathcal D\) 有一片 [cost3-annuli.md](cost3-annuli.md) 型小凹坑控片，闭包与所有壳面分离。可用该稿 (A2) 平环并集内的任意实光滑紧支法速。只需一片，不需每个交叠室均连到它。
2. 对每个 \(i\)，存在实解析截面 \(w=w_i(u)\)，\(|w_i(u)|<1,\ e_i\cdot w_i(u)=u,\ -1<u<1\)。在 \(x>0\) 的提升 \(X=r(\sqrt{1-|w_i(u)|^2},w_i(u))\) 对**所有** \(r>0\) 都避开 \(\overline A\)。例如
\[
                 w_i(u)=u e_i-\sigma_i\sqrt{1-u^2}\,v_i,\quad 0<\sigma_i<1 .
\]
只要 \(\sigma_i\) 足够近 1 且材料与其所靠的那侧角带有正间隙即可。在 \(|u|\le3/5\) 上，该截面的 \(y/r\) 方向严格偏负且 \(x/r\) 可统一任意小，故可在连接正负两面的桥只靠 \(+e_y\)、其余几何与镜面保持角裕量时实现。更精确地，只须在 \(1/4\le r\le1/2,\ |u|\le3/5\) 时避开材料，其余参数由 \(A\subset\mathcal D\) 自动避开。

记 \(G=\mathbb R^3\setminus\overline A\)。**额外读数优先包括一条新镜面方向。** 取不平行于任一 \(e_i\) 的镜面单位向量 \(e_*\)，\(X_*=a e_*,\ 0<a<1/4\)，测 \(\partial_x V_h(X_*)\) 的完整复值。更一般地，可在有限个不同点 \(0<r<1/4\) 或 \(r>1/2\)、不在任一整条轴上的位置，取任意固定有限阶局部 Helmholtz 射流，模去方程导致的线性关系，或其独立实坐标。允许 \(x=0\)。所选自由截面须避开这些有限点。对镜面点这是自动的，对其他点可在上述角间隙内稍调 \(\sigma_i\) 避开有限个取值。还允许在 \(\partial A\cap\mathcal D\) 远离控片的有限个不同点测真实壁压及其有限阶壁切导数。这里 \(P\) 只记这些有限读数。

## 2. 完整余核表

令 \(P_l\) 为 Legendre 多项式，\(j_l,y_l\) 为球 Bessel 第一、第二类实函数。取复系数 \(a_{il},b_{il}\)，对每个 \(1\le l\le m-1\) 满足两条关于 \(w\) 的多项式恒等式
\[
     \sum_{i=1}^m a_{il} P_l'(e_i\cdot w)=0,\qquad
     \sum_{i=1}^m b_{il} P_l'(e_i\cdot w)=0 .                    \tag{C2}
\]
在各自 \(T_i\) 定义内场
\[
 \Psi_i^-(X)=\frac{x}{r}\sum_{l=1}^{m-1} P_l'(u_i)
                     \big[a_{il}j_l(kr)+b_{il}y_l(kr)\big].      \tag{C3}
\]
\(T_i\) 远离原点，故第二类函数也光滑。取 \(\Psi_i^+\) 为其边值的 **单个实心环体 \(T_i\) 外部** 出射 Dirichlet 解。内外值相同，外法向 \(\nu_i\) 从 \(T_i\) 指向其外部。两场均为余弦一阶角模，由旋转投影及外域唯一性得到。定义光滑 \(g_i\) 满足
\[
      (\partial_{\nu_i}\Psi_i^+ -\partial_{\nu_i}\Psi_i^-)
             (X_i(s,\phi_i))=\frac{g_i(s)}{\rho_i(s)}\cos\phi_i. \tag{C4}
\]
面积元为 \(\rho_i(s)\,d\phi_i\,ds\)，故全空间拼合场 \(\Psi_i\) 的 \((\Delta+k^2)\) 源作用正是 \(V\mapsto\langle g_i,F_i(V)\rangle\)。全程双线性配对。

记 \(Y_*\) 为所有复光滑壳向量 \(f=(f_i)\) 中满足
\[
              \sum_i\langle g_i,f_i\rangle=0                     \tag{C5}
\]
对全部 (C2)–(C4) 成立者，\(E_P\) 为所选额外读数空间。

**定理**　在 \(\prod_i C^\infty(\partial D;\mathbb C)\times E_P\) 的实拓扑中，
\[
     \overline{\{((F_i(V_h))_i,PV_h):h\text{ 为允许实法速}\}}
                          =Y_*\times E_P .                      \tag{C6}
\]
(C5) 恰有 \(m(m-1)\) 条独立复关系，即 \(2m(m-1)\) 条独立实关系，全部由光滑密度给出。对于 \(m=1\) 清单为空。实际 \(F(U)\) 只要材料仍在 \(\mathcal D\) 中就自动满足 (C5)，无须前述两个附加条件或镜面对称。故对该类材料的真实变化，(C5) 没有造成额外目标误差。该定理是**完整一阶连续余核**结论。未由稠密性单独推出全壳非线性满射。

## 3. 伴随场及乘积微分

若一个实连续泛函消去所有读数，照 [cost3-cokernel.md](cost3-cokernel.md) 第 2 节，写成
\[
        \Re\Lambda(V),\quad
 \Lambda(V)=\sum_i\langle g_i,F_i(V)\rangle+
                     \ell_{\rm ext}(V)+\ell_{\rm wall}(V),       \tag{C7}
\]
这里先允许任意复分布 \(g_i\)。令 \(\mathcal L=\Delta+k^2\)，\(S_i\) 为全空间分布 \(V\mapsto\langle g_i,F_i(V)\rangle\)。令 \(Z\) 为实际零壁出射解算子 \(R_A\) 的双线性转置，即 \(Z(f)=\Lambda(R_A f)\)。前稿第 2 节的到界定义、分离支撑的核估计以及边界配对直接适用，那里未使用壳间分离。特别
\[
 \mathcal L Z=\sum_i S_i+\ell_{\rm ext}\ \text{在 }G,\qquad
 \Re(q\partial_{\nu_A} Z)=0\ \text{在每个控环}.
\]
设 \(\Psi_i=- (e^{ik|X|}/(4\pi |X|))* S_i\) 为自由出射势，暂时不预设 (C3)。则
\[
         H=Z-\sum_i\Psi_i
\]
在 \(G\) 中除了有限外部测点以外为齐次解析出射场。每个 \(\Psi_i\) 在 \(T_i\) 光滑且为余弦一阶模，因绕 \(e_i\) 的角向二阶导数加一消去其源，卷积保持这一性质及余弦的偶性。故内支可写
\[
                 \Psi_i^-=x f_i(r,u_i) ,                        \tag{C8}
\]
其中 \(f_i\) 在 \(D\) 实解析。小凹坑引理给出一个实常数 \(c\)，使 \(Z=i c\bar U\) 在 \(\mathcal D\cap G\) 的一个流体开集成立。没有对其他区域的 \(Z\) 作拼接假设。

在每个 \(x\ne0\) 的半球中取固定 \(r\) 的平面变量 \(w\)，写
\[
  D_i=v_i\cdot\partial_w,\qquad
  \mathcal P=\prod_{i=1}^m D_i,\qquad \mathcal P_i=\prod_{j\ne i}D_j .
\]
这些微分相互交换。在该流体开集避开 \(x=0\) 后，
\[
 \frac{H-i c\bar U}{x}=-\sum_i f_i(r,u_i),\qquad
              \mathcal P\big((H-i c\bar U)/x\big)=0 .           \tag{C9}
\]
后式解析延拓至 \(G\) 中 \(x\ne0\) 且非测点的所有位置。为避免半球连通假设，写 \(Y=(y,z)\)，直接计算
\[
 D_i=r\left(v_i\cdot\partial_Y-\frac{v_i\cdot Y}{x}\partial_x\right).
\]
对任一解析函数 \(K\) 施 \(n\) 个这样的算子于 \(K/x\)，乘以 \(x^{2n+1}\) 即成为穿过 \(x=0\) 的解析函数，只需避开 \(r=0\)。这由逐次求导得出。连通开流体删去有限点仍连通，因此乘幂后在整个域传播，再在 \(x\ne0\) 处除回。

沿固定 \(|w|<1\) 的远处正半球，出射 \(H\) 及 \(\bar U-e^{-ikz}\) 和它们任意固定阶角导均为 \(O(r^{-1})\)，由大球表示逐阶微分即得。它们除以 \(x\) 后的 \(\mathcal P\) 贡献为 \(O(r^{-2})\)。另一方面
\[
 \mathcal P\!\left(\frac{e^{-ikr w_z}}{r\sqrt{1-|w|^2}}\right)
 =\frac{(-ik)^m r^{m-1} e^{-ikr w_z}}{\sqrt{1-|w|^2}}
                      \prod_i(v_i\cdot e_z)+O(r^{m-2}).
\]
各 \(v_i\cdot e_z=-\sin\lambda_i\ne0\)，故 (C9) 迫 \(c=0\)。于是
\[
                 \mathcal P(H/x)=0 .                            \tag{C10}
\]

## 4. 自由截面与 \(H\) 的全空间延拓

对每个 \(i\)，在预留截面取值
\[
 B_i(r,u)=\left.\mathcal P_i(H/x)\right|_{w=w_i(u),\ x>0}.
\]
这是 \(r>0,\ -1<u<1\) 上的实解析函数。由 (C10)，\(\mathcal P_i(H/x)\) 沿 \(v_i\) 方向局部为常数，故在截面附近的**开集**中
\[
                    \mathcal P_i(H/x)=B_i(r,u_i).
\]
将此式乘以 \(x^{2m-1}\)，在 \(G\) 删去全部轴线和有限测点后用解析性传播，再在 \(x\ne0\) 除回。这个删点删线的域仍连通，因为在三维开连通集内可用微扰后的有限折线路径避开有限条线及有限点。这里没有沿被材料阻断的同一角轨道强作延续。

令 \(c_i=\prod_{j\ne i}v_j\cdot e_i\ne0\)。取 \(B_i/c_i\) 对 \(u\) 的 \(m-1\) 重原函数 \(K_i(r,u)\)，各次积分常数取在 \(u=0\) 为零，\(m=1\) 时直接取 \(K_i=B_i\)。这些函数在同一条带上实解析。对于
\[
                   R=H/x-\sum_i K_i(r,u_i)
\]
有 \(\mathcal P_i R=0\) 对全部 \(i\)。事实上其他单变量项被乘积中的对应因子杀掉，本项给 \(c_i\partial_u^{m-1}K_i=B_i\)。\(m\) 个齐次符号 \(\prod_{j\ne i}v_j\cdot\xi\) 构成平面 \(m-1\) 次齐次多项式空间的一组基，在 \(\xi=e_k\) 取值即得非零对角阵。故 \(R\) 的所有 \(m-1\) 阶 \(w\) 导数为零。

取 \(w_0=w_1(0)\) 的正半球提升。对每个 \(r>0\)，在该自由方向附近，\(R\) 是 \(w\) 的至多 \(m-2\) 次多项式，系数取 \(w_0\) 的有限 Taylor 数据，对 \(r\) 实解析。记这一多项式为 \(Q(r,w)\)，\(m=1\) 时为零。得到
\[
            H=x\left(\sum_i K_i(r,u_i)+Q(r,w)\right).           \tag{C11}
\]
右边在整个空间删去有限条轴线之后解析，特别在 \(x=0,\ |u_i|<1\) 处没有除法。两边从 \(w_0\) 邻近开集起，故 (C11) 在 \(G\) 删去轴线和有限测点后成立。右边齐次 Helmholtz 方程亦由解析性从开集延至其定义域。

因材料与测点均远离各轴，(C11) 延拓越过完整材料和所有这些点。轴与原点附近则保留原有解析的 \(H\)。两者拼成全空间齐次出射解，故为零。此时作为分布的 \(H\) 在 \(G\) 内至多有支撑在测点的项。对每个测点，\(\mathcal L H\) 的点源于是消去所有局部齐次解，故 \(\ell_{\rm ext}\) 在约定读数空间上为零。按前稿第 3 节可删去该泛函，去掉这一无关的点分布代表。

这也解释了为什么新方向上的 \(\partial_x V_h(X_*)\) 是独立复读数。虽然 \(X_*\) 位于 \(x=0\)，它与所有轴分离，(C11) 给出穿过其完整小球的解析场。即便点源是 \(x\) 法向偶极，也不能隐入被乘幂消掉的项。点分布经过 \(\mathcal L\) 必消去局部解，而局部解 \(\sin(kx)/k\) 的 \(x\) 导数在此为一。乘任意复数就给该读数的两种实方向。若测点恰在一个已列轴上，\(|u_i|=1\)，上述延拓没有给出相同结论。

## 5. 只余两套低球谐

回到 (C9) 的局部开集。因 \(H=0,\ c=0\)，有 \(\sum_i f_i(r,u_i)=0\)。对每个 \(i\) 施 \(\mathcal P_i\) 得 \(\partial_{u_i}^{m-1}f_i=0\)。它先在一个开集的经线投影成立，因解析性在整个连通 \(D\) 上成立。因此 \(m=1\) 时内场即零，否则每个 \(f_i\) 在一块小矩形中是 \(u_i\) 的次数 \(\le m-2\) 多项式，系数对 \(r\) 解析。

多项式 \(P_l'(u),\,1\le l\le m-1\) 依次具有次数 \(0,\ldots,m-2\)，构成一组基。球面函数 \(\omega_x P_l'(e_i\cdot\omega)\) 是 \(l\) 阶球谐。可将轴 \(e_i\) 沿 \(e_x\) 在单位球上转动，对区域球谐 \(P_l(e_i\cdot\omega)\) 求该参数的导数得到。将 \(x f_i=r\omega_x f_i\) 以此基展开，代入 Helmholtz 方程，球面开集内各基函数独立，故每个径向系数 \(d_l\) 满足
\[
           d_l''+\frac2r d_l'
                     +\left(k^2-\frac{l(l+1)}{r^2}\right)d_l=0.
\]
两个独立实解为 \(j_l(kr),y_l(kr)\)。由解析性，从局部矩形得到的 (C3) 在整个 \(T_i\) 成立。

各 (C3) 都解析到去掉原点的整个空间，既已在非空开集相加为零，就在该空间恒为零。按球谐阶及两个独立的径向解分离，各项必须满足 (C2)。反之 (C2) 使 (C3) 的内场之和在所有公共内点、并按连续性在各闭包的交中为零。由 \(H=0\)，\(Z\) 在 \(\mathcal D\cap G\) 为零。若有壁压读数，在每个内壁测点取小图盒，按 [cost3-cokernel.md](cost3-cokernel.md) 第 3 节末段的法距射流测试，取零迹、任意指定法导、\(\mathcal L v\) 到壁平坦的局部试函数 \(v\)。于是
\[
               \ell_{\rm wall}(v)=\Lambda(v)=Z(\mathcal L v)=0
\]
由向内截断逼近成立，故所有额外壁压读数的系数为零。

还有一处需要证明。原来可能为分布的 \(g_i\)，必须确实是 (C4) 的光滑密度。固定 \(i\)，以 (C3) 的光滑内场作外 Dirichlet 延拓并拼合，给出 (C4) 定义的光滑密度 \(\tilde g_i\)。这个拼合场是其全空间自由出射势，因为二者有同一源，相差全空间齐次出射解。两势之差是 \(g_i-\tilde g_i\) 的自由势，且在整个 \(T_i\) 内为零。单独针对这一个光滑环体应用 [cost3-cokernel.md](cost3-cokernel.md) 第 4 节末段的分布论证。给任意光滑壳值，取真实外 Dirichlet 出射解光滑延入环体，方程残差支撑在环体闭包且到壳平坦，与两势之差配对为零。两个出射项的反对称通量趋零。因此源差消去所有壳值，取 \(b(s)\cos\phi_i/\pi\) 即得 \(g_i=\tilde g_i\)。这个单环体测试不受其他壳交叠影响，且没有假定内 Dirichlet 特征值缺失。

## 6. 清单独立性和实际自动相容

对固定 \(l\)，多项式 \(P_l'(e_i\cdot w)\) 的最高齐次项为公共非零系数乘 \((e_i\cdot w)^{l-1}\)。任何低次项的和都可由最高齐次项的和在 \(w\) 上反复施平面 Laplacian 并乘常数得到，因为 \(|e_i|=1\)，且次数同奇偶。故只须最高齐次和为零。由于 \(\cos\lambda_i>0\) 且 \(\tan\lambda_i\) 互异，展开最高齐次项得到秩 \(l\) 的 Vandermonde 矩阵。两套径向系数的复维为
\[
                     2\sum_{l=1}^{m-1}(m-l)=m(m-1).
\]
从系数到密度向量是单射。若密度全零，则各自拼合场是全空间齐次出射解，内支为零，进而所有系数为零。

反向，取清单给出的光滑密度 \(g_i\) 和它们的自由势。对实际入射 \(p\) 有 \(F_i(p)=0\)，因为 \(p\) 关于 \(M\) 偶。把真实总场补零到材料内，减去 \(p\)，得出射分布，其源为 \(q\,dS_{\partial A}\)。这是由零迹分部积分得到，法向从材料指向流体。它就是该壁源的自由出射单层势。于是
\[
       \sum_i\langle g_i,F_i(U)\rangle
           =\int_{\partial A} q(Y)\sum_i\Psi_i(Y)\,dS_Y=0.        \tag{C12}
\]
这里用自由核的双线性互易，不取共轭。壳和壁可接触，因为光滑紧曲面上的 \(1/|X-Y|\) 对单个曲面变量局部可积，积分在另一点变化时一致有界，由有限个图块即得，故可交换积分。各 \(\Psi_i\) 在其壳上连续，且 \(\partial A\subset\bigcap_i\overline T_i\)，所以和在整壁为零。这也证明了实际兼容性不依赖小凹坑或自由截面。

对所选非接触法速，足够小的实际变形仍保持 \(A\subset\mathcal D\)，故微分 (C12) 得
\(\sum_i\langle g_i,F_i(V_h)\rangle=0\)。测量的壳固定，所有支撑与壳分离。由此每条清单关系的实部和虚部都在真实余核中。第 3–5 节已经从任意实湮灭泛函得到清单，故实 Hahn–Banach 定理给出 (C6)。

## 7. 有限补控和新方向的物理核查

对任何连续包含光滑函数为稠密子空间的壳读数 Sobolev 空间，先按 (C5) 取闭子空间。清单密度光滑，故这些兼容关系在任何固定有限阶 Sobolev 空间连续。光滑兼容向量在闭子空间稠密，可先光滑逼近再用有限个光滑基向量修正清单值。由 (C6)，平环响应在这个闭子空间与额外读数的直积中稠密。若另有真实触壁响应的值域在此闭子空间中闭且有限余维，则 [cost3-controls.md](cost3-controls.md) 第 3 节的商空间论证适用。加入 \(P\) 的读数后仍只需有限个平环实法速精确补齐剩余余核。对称基体上若只关心 (C1) 与镜面 \(X_*\) 的 \(\partial_x\) 读数，两者都只读奇部。在控片成镜像对时，可将速度反对称化而不改变这些读数。全壳实际非线性问题还需要触壁响应的求逆与非线性分析。

若只取任意给定的有限个独立壳坐标，(C6) 已经给出有限矩阵满秩。用 [cost3-controls.md](cost3-controls.md) 第 2 节有限维逆函数定理，可将这些壳坐标保持在原值，并独立实现 \(P\) 的任意充分小实际改变量。特别是在 \(A=MA\) 基线上，可使镜面新方向处 \(\partial_x U(X_*)\) 为任意充分小非零复数。若新体和镜像具有相同完整复远场，则在无界共同流体上两解相等，迫使该镜面法导为零。在本几何 \(X_*\) 确实可见。整个内球 \(r<1/4\) 无材料，从内球可沿任意已列整轴出到无穷远，因为材料及其镜像均在每个离轴环体中。故非零的新方向读数严格否定镜像匹配。

这里顶点在流体内部。没有让材料穿过顶点，也没有把任何有限轴列表的独立性外推至无限方向族。


# Chapter sp3-fold

# A real folded observation of the actual outgoing solution

MT author theorem. This note proves the nonlinear bound; **sp3-symbol.md** computes the principal term and **sp3-inverse.md** gives the local inverse including its finite-dimensional defect. We use a fixed positive frequency, the prescribed unit plane \(p(X)=\exp(ikd\cdot X)\), one true sound-soft obstacle, and the whole outgoing Dirichlet solution at every shape. No freely assigned field on a meridian is used.

## 1. Observation surface and choice of controls

Let \(D_0\) be an original legal smooth body, \(G_0=\mathbb R^3\setminus\overline D_0\), and write \(U_0\) for its true exterior total. Let \(s\in\mathbb T_l=\mathbb R/l\mathbb Z\) parametrize a smooth closed generating curve. In the standard case, use cylindrical coordinates \((\rho,\phi,t)\) around a line in the mirror plane with \(x=\rho\cos\phi\), and put
\[
 X(s,\phi)=(\rho(s),\phi,t(s)),\qquad
 \rho(s)\ge c>0,\quad |\rho'(s)|^2+|t'(s)|^2=1 .
\]
Assume a smooth embedded observation torus in \(\overline G_0\), with finitely many full disjoint contact circles in the sense of parameter curves \(\phi=\phi_i\), and a positive clearance off any small neighborhoods of those curves. We only need the following local assumptions, which allow smooth changes of the observation torus in real space such as composing the coordinates with a smooth inversion away from its pole.

Near branch \(i\) write \(z=\phi-\phi_i\), \(X_i(s,z)=X(s,\phi_i+z)\), and choose a smooth unit normal \(n_i(s,z)\) pointing to the fluid at contact. Use disjoint tubular coordinate patches
\[
                \mathcal X_i(s,z,y)=X_i(s,z)+y n_i(s,z)
\]
throughout which the **actual** wall is the graph \(y=-z^2 A_i(s,z)\), \(A_i\) smooth, \(A_i\ge c>0\), fluid above. Tubes may be taken smaller as needed. The only part of the observation surface meeting such a tube is its own chart at \(y=0\). More generally separate observation patches integrated in the same \(s\) variable suffice if their physical contact neighborhoods are disjoint and all other observations have positive clearance. The metric \(g_i\) of \(X_i(s,z)\) is positive definite, and the normal coordinate \(y\) measures physical length.

Consider
\[
       F(a)(s)=\int w(s,\phi) U_a(X(s,\phi))\,d\phi,                \tag{F1}
\]
with fixed smooth weight, in particular \(w=\cos\phi\). In each contact patch put \(D_s=-i\partial_s\) and prescribe the wall
\[
      y=-z^2\{A_i(s,z)+\chi_i(z)(e^{-z^4D_s^2}a_i)(s)\}.           \tag{F2}
\]
Here \(\chi_i=1\) near zero and is smooth with compact support in a smaller \(z\) interval. Each \(a_i\) is **real**. This is a specific smooth extension of the varied quadratic coefficient at the tip, using smoothing length \(z^2\). Large changes or a variation constant along the entire angular section are not asserted to obey the estimates below. The rest of the wall is unchanged. At \(z=0\) the same observation point and tangent plane remain fixed. If \(\|a\|_\infty\) is small the gap remains positive for \(z\ne0\), by contraction of the heat kernel in sup norm. With smaller controls in the norm below the entire shape varies by a compactly supported diffeomorphism. Hence all original topological conditions persist. For smooth controls the walls are smooth.

For an integer \(m\ge2\), \(0<\alpha<1/2\), set
\[
 r=m+\alpha,\qquad b=r+3/2=m+1+(\alpha+1/2),\qquad
 \mathcal X=(h^r(\mathbb T_l;\mathbb R))^J,\qquad
 \mathcal Y=h^b(\mathbb T_l;\mathbb R^2).
\]
Here \(J\) is the number of branches and \(h^{n+\beta}\) is the closure of smooth functions in \(C^{n,\beta}\) for \(0<\beta<1\). Identify the complex output with its real and imaginary parts. The conclusion is that (F1) is real analytic in a ball about zero as a map
\[
                              F:\mathcal X\longrightarrow\mathcal Y . \tag{F3}
\]
In particular there are \(C,R>0\) such that for \(\|a\|,\|a'\|\le R/2\)
\[
 \|F(a')-F(a)-DF(a)[a'-a]\|_{\mathcal Y}\le C\|a'-a\|_{\mathcal X}^2,
 \quad
 \|DF(a')-DF(a)\|_{\mathcal X\to\mathcal Y}\le C\|a'-a\|_{\mathcal X}.       \tag{F4}
\]
There is no loss in either endpoint exponent in these two bounds. The nonsmooth Banach-space shapes are only an intermediate extension for inversion. The smoothness recovery in **sp3-inverse.md** is required for applications to the original class.

R1768, Proposition 273 concerns an angular average of *complex continuations* from a two-dimensional wall at ordinary contact. R1904, Proposition 331 varies the wall in a differentiated quotient integrated on those complex contours. The real observation (F1), its one-dimensional control and the smoothing in (F2) use neither of those analytic continuation inputs.

## 2. Fixing the observation exactly while gaining one derivative

Write \(A=A_i\) and \(a=a_i\) temporarily. Use a smooth cutoff \(\zeta_i(z,y)\) supported inside the tube, equal to \(\chi_i(z)\) on the affected part of the original wall; for instance multiply \(\chi_i(z)\) by a \(y\) cutoff equal to one around all those wall points. Define
\[
 \begin{split}
 \Psi_a:\quad (s,z,y)&\longmapsto(s,z,y+H(s,z,y)),\\
 H(s,z,y)&=\frac{y\zeta_i(z,y)}{A(s,z)}
       \left[e^{-\lambda(s,z,y)D_s^2}a\right](s),
 \qquad
 \lambda(s,z,y)=\frac{y^2+z^4}{1+A(s,z)^2}.                         \tag{F5}
 \end{split}
\]
Variable-time Fourier multipliers here mean evaluation at the indicated time *after* applying the constant-time multiplier. In particular on \(y=-z^2 A\) the time is exactly \(z^4\), giving (F2). Every \(y=0\) point is fixed. Elsewhere use the identity. The definition is understood for real data as a physical diffeomorphism via \(\mathcal X_i\). For complex data we use the transformed equation in the fixed real coordinate patches with its coefficients as explained in §3.

The estimate used below is
\[
 \|H\|_{C^{m+1,\alpha}}\le C\|a\|_{C^{m,\alpha}} .                  \tag{F6}
\]
There is also a local higher derivative bound. On any patch with \(|y|+z^2\asymp d_0\), \(0<d_0\le1\), one has
\[
          \|D^{m+1+j} H\|_\infty
                   \le C_j d_0^{\alpha-j}\|a\|_{C^{m,\alpha}},
                   \qquad j\ge1.                                   \tag{F7}
\]
Here \(D^k\) comprises all derivatives in the three real coordinates. All constants are uniform on the fixed neighborhood.

For a proof take a smooth even dyadic Fourier partition on the circle. On the band of physical frequencies \(|\xi|\asymp L=2^n\ge1\), the piece \(a_L\) has norm \(\|a_L\|_\infty\le C L^{-r}\|a\|_{C^r}\). This follows by writing the band cutoff on the \(m\)-th derivative of \(a\) with a factor \((i\xi)^{-m}\), subtracting its value at the evaluation point in the mean-zero kernel, and using its \(\alpha\)-moment. For these cutoffs the estimates follow by scaling a smooth compactly supported symbol on the line and periodizing its rapidly decreasing inverse transform.

Insert a slightly enlarged smooth frequency cutoff equal to one on that band. For each derivative of total order \(j\) on the multiplier in (F5), including differentiations of \(e^{is\xi}\), its operator from the band sup norm to the output sup norm at \((s,z,y)\) is bounded by
\[
                C_j L^{j-1}\exp[-c L^2(y^2+z^4)] .
\]
Indeed rescale frequency by \(L\), \(y\) by \(L^{-1}\) and \(z\) by \(L^{-1/2}\). The leading factor \(y\) provides \(L^{-1}\); each differentiation costs at most \(L\), and the rescaled polynomial factors are absorbed in the exponential. The same bound holds for up to two derivatives of the scaled frequency symbol, after removing \(e^{is\xi}\). This gives the kernel \(L^1\) estimate by two integrations by parts on the line and periodization, with output parameters frozen. The finitely many low frequencies obey ordinary smooth bounds. Consequently the \(m+1\) derivatives of the bands have sup norms \(O(L^{-\alpha})\), and their next derivatives \(O(L^{1-\alpha})\). Splitting differences at the reciprocal separation proves (F6); retaining the exponential in the higher bounds gives (F7). The proof also gives (F6)–(F7) for all derivatives in auxiliary smooth parameters of the cutoff and of the positive factors multiplying \(y^2,z^4\) in the heat time. For real data small in \(\mathcal X\), (F6) ensures a uniformly invertible near-identity diffeomorphism.

## 3. The pulled-back full exterior inverse

In Cartesian variables (F5) is \(X\mapsto X+H n_i(s,z)\) in each support. The dependence on \(a\) is linear there even if the underlying wall is merely smooth. Put
\[
     J_a=\det D\Psi_a,\qquad B_a=J_a(D\Psi_a)^{-1}(D\Psi_a)^{-t},
 \qquad L_a u=\operatorname{div}(B_a\nabla u)+k^2J_a u .
\]
These are rational functions of the first derivatives of the displacement near the identity. For complex values use ordinary transpose, without conjugation of the variable coefficients. Thus \(B_a-I,J_a-1\) are analytic into \(C^{m,\alpha}\) for sufficiently small complex parameters, and supported in a fixed bounded set. On real shapes \(V_a=U_a\circ\Psi_a\) has zero trace on the fixed wall and solves \(L_a V_a=0\). Its incident plane at infinity is exactly \(p\), because the map is the identity outside the support.

Let \(\mathcal R\) denote the outgoing inverse of \(\Delta+k^2\) with zero Dirichlet trace on the fixed exterior, on sources supported in this fixed bounded neighborhood. It maps \(C^{m-1,\alpha}\) sources boundedly into \(C^{m+1,\alpha}\) on a larger bounded neighborhood up to the physical wall. One justification is to use the exact spherical outgoing Dirichlet-to-Neumann boundary form on an enclosing ball. The coercivity after a mass shift, compactness and outgoing uniqueness argument is given in **sp-screen.md** §6, with the general \(k\) case by scaling. This gives the \(H^1\) bound on the larger ball. Boundary and interior Schauder estimates on smaller balls with smooth physical wall give the claimed bound, first using local \(H^2\) regularity and the embedding into continuous functions for the sup norm. No inverse at an interior eigenvalue or auxiliary incident field is involved.

Restrict to a bounded region large enough to contain the supports and observations with a collar. Extending the perturbation source by zero near the outer truncation, the equation is
\[
                           V_a=U_0-\mathcal R (L_a-L_0)V_a .
\]
By (F6), \(\mathcal R(L_a-L_0)\) has norm \(O(\|a\|_{\mathcal X})\) on \(C^{m+1,\alpha}\) of that fixed region. Inverting by a convergent series gives analyticity and a uniform bound for \(V_a\) there on a fixed small complex ball. On the real ball the pulled-back solutions are the actual full exterior solutions by exterior uniqueness.

## 4. Half a derivative from the angular integral

We need a bound uniform over the *complex* ball, including the two sides of every angular tip. At \(X_i(s,z)\) for \(0<|z|\ll1\) the distance to the fixed wall is comparable to \(d_0=z^2\), by the graph and smooth coordinates. On a ball of radius \(c d_0\) there one has \(|y|+z^2\asymp d_0\). We claim
\[
                |D^{m+2} V_a(X_i(s,z))|\le C d_0^{\alpha-1}.     \tag{F8}
\]
This estimate concerns the pulled-back field on the fixed domain. It is stronger than a bound obtained by differentiating the global sup estimate alone.

Use a multi-index \(|\beta|=m+1\) and put \(W=\partial^\beta V_a\) on this interior ball. All fields and coefficients are smooth there by (F7) and interior regularity. The differentiated equation has the form
\[
     \operatorname{div}(B_a\nabla W)=-\operatorname{div}G-H_0,\qquad
 G=\sum_{0<\gamma\le\beta}\binom{\beta}{\gamma}
       (\partial^\gamma B_a)\nabla\partial^{\beta-\gamma}V_a,\qquad
 H_0=k^2\partial^\beta(J_a V_a).
\]
Write \(\|\,\cdot\,\|_{\alpha,d_0}\) for the sup norm plus \(d_0^\alpha\) times the \(\alpha\)-Hölder seminorm on that ball. For each \(B_a,J_a\) the derivatives through order \(m\) are bounded in this norm, and the order \(m+1\) derivatives have norm \(O(d_0^{\alpha-1})\). The latter follows by (F7) for \(j=1,2\), the product rule and the scaled mean value estimate. As \(\|V_a\|_{C^{m+1,\alpha}}\) is bounded,
\[
                   \|G\|_{\alpha,d_0}+\|H_0\|_{\alpha,d_0}
                        \le C d_0^{\alpha-1}.
\]
Rescale the ball to fixed radius. The oscillation of \(W\) is \(O(d_0^\alpha)\) by the global bound. Subtract its center value and use the interior \(C^{1,\alpha}\) estimate for divergence form with right side \(-\operatorname{div}(d_0 G)-d_0^2H_0\) in the rescaled variables. The rescaled first derivatives of \(W\) are \(O(d_0^\alpha)\) on a smaller ball. This proves (F8). The estimate applies to the two real components with complex coefficients because the matrices are small \(C^\alpha\) perturbations of the identity. Equivalently apply interior estimates to the real system with uniformly strongly elliptic principal part, whose symmetric quadratic form is a small perturbation of two copies of the identity. The bounded lower order term has already been included in \(H_0\).

Since \(\Psi_a\) fixes the observation, use \(V_a\) in (F1). For \(|\Delta s|=t\ll1\), differentiate \(m+1\) times in \(s\) and split the difference of the integrals near each tip. In \(|z|\le\sqrt t\) the integrand difference is bounded by \(C t^\alpha\) from the fixed-domain estimate and the smooth charts. Outside this strip near the same contact it is at most \(Ct |z|^{2\alpha-2}\) by (F8). Away from all contacts the cost is \(O(t)\). Thus the difference is bounded by
\[
          C t^{\alpha+1/2}+C t\int_{\sqrt t}^{c_1}z^{2\alpha-2}\,dz
                        +O(t)\le C' t^{\alpha+1/2}.                 \tag{F9}
\]
Both the strict upper bound \(\alpha<1/2\) and the \(z^2\) smoothing length matter. In particular no borderline Lipschitz estimate at \(\alpha=1/2\) is being used.

## 5. Analyticity at the endpoint norm

For the analytic extension take one complex scalar output (F1) without splitting into real parts, and restrict later to real \(a\). The Neumann expansion of §3 gives complex analyticity into the weaker \(C^{m+1,\alpha}\) norm. Section 4 gives local boundedness in \(C^b\) on the same complex ball. Here is a direct way to pass to the stronger norm. At a base point inside a smaller ball apply the one-variable Cauchy formula along each complex line of unit direction. Estimate every derivative evaluation through order \(m+1\) and every normalized Hölder difference of those derivatives under the Cauchy integral using (F9). The homogeneous Taylor coefficients of order \(j\) therefore have \(C^b\) norm bounded by \(C R_0^{-j}\) in every unit direction, with \(R_0\) any fixed smaller line radius. Polarization makes them continuous multilinear maps with values in the stronger space. Their Taylor series converges there on a smaller ball and agrees with the weak-space map. This proves the stronger analyticity. At smooth controls the output is smooth by fixed-wall regularity. Taking limits of smooth controls now proves (F3) on the little Hölder spaces and the same argument gives the claimed bounds (F4). More explicitly, a uniform bound \(M\) on the strong output norm on a ball of radius \(R\) gives a second differential bound \(C M/R^2\) on the concentric half ball by Cauchy estimates and polarization, with an absolute constant \(C\). This supplies the quadratic remainder even when arbitrarily high frequencies of a small shape variation are present.


# Chapter sp3-symbol

# The complete principal coefficient at a folded observation

Continue with **sp3-fold.md**, (F1)–(F5). In this note \(q_i(s)\) denotes the complex physical pressure \(\partial_{\nu_0}U_0\) at \(X_i(s,0)\), with \(\nu_0\) pointing into the true exterior. Set \(p_i(s)=\sqrt{g_i^{ss}(s,0)}\), where the superscript refers to the inverse surface metric, and put
\[
 c_i(s)=\int_{\mathbb R} Z^2\exp[-Z^4-p_i(s)A_i(s,0)Z^2]\,dZ,\qquad
 Q_i(s)=w(s,\phi_i)q_i(s)c_i(s).                                    \tag{S1}
\]
In a patch formulation use the weight at \(z=0\), including any integration Jacobian. Each \(c_i\) is smooth and strictly positive. For the ordinary arclength surface of revolution \(p_i=1\), with \(w=\cos\phi\) the coefficient is \(c_i q_i\cos\phi_i\). Identify each \(Q_i\) with its two real components. For \(\Lambda=(1+D_s^2)^{1/2}\),
\[
             DF(0)b=\sum_i Q_i(s)\Lambda^{-3/2}b_i+K b .          \tag{S2}
\]
Here \(K:h^r\to h^{r+3/2}\) is compact. More precisely the remainder gains two derivatives wherever these Hölder indices are nonintegral. The proof below computes the output on every high Fourier mode with arbitrary differentiable remainders. It treats the true curved exterior problem.

## 1. The boundary data

For a smooth variation \(b_i\) supported in one control, let \(u\) be the Eulerian derivative of the total field at zero. It is outgoing and solves the homogeneous Helmholtz equation on the full fixed exterior, with only the following Dirichlet data on the changed wall:
\[
   u(\mathcal X_i(s,z,-z^2 A_i))=
     z^2\chi_i(z)\,(e^{-z^4D_s^2} b_i)(s)\,B(s,z),\quad
     B(s,z)=\big(\nu_0\cdot n_i(s,z)\big)\,
                       \partial_{\nu_0} U_0(\mathcal X_i(s,z,-z^2 A_i)).
                                                                    \tag{S3}
\]
Indeed the Eulerian derivative is the material derivative of **sp3-fold.md** minus the displacement dotted with \(\nabla U_0\). The material derivative has zero boundary trace and the displacement equals \(-z^2\chi_i(e^{-z^4D_s^2} b_i)n_i\) there. On every compact fluid set the physical equation may be differentiated, and outside the deformation region the differentiated incident wave is zero. This proves (S3) with its sign. Evaluation on the observation surface is unchanged by the coordinate perturbation, so the derivative of (F1) is the integral of \(u\). In particular \(B(s,0)=q_i(s)\). Extend this calculation linearly in a Fourier test \(b_i=e^{i\kappa s}\) by combining the two real variations, with \(\kappa=2\pi n/l\). We first calculate the scalar complex output operator on real controls and take its two real parts after Fourier synthesis.

## 2. A curved boundary construction for high frequency

Omit \(i\) temporarily. Straighten the *actual* wall by
\[
      t=y+z^2 A(s,z),\qquad t\ge0\quad\text{on the fluid side}.
\]
Thus the observed torus has \(t=z^2 A(s,z)\). In this chart write the full Helmholtz operator as
\(L=\sum a_{jk}\partial_j\partial_k+\sum b_j\partial_j+k^2\).
All coefficients are smooth. The metric at \(z=t=0\) has the normal direction orthogonal to both tangents and normal length one, because the first derivatives of \(z^2A\) in \(s,z\) vanish there. Hence at that locus
\[
              a_{tt}=1,\quad a_{ts}=a_{tz}=0,\quad a_{ss}=p(s)^2 .
\]
The \(s,z\) cross term need not vanish.

For \(\lambda=|\kappa|>0\), \(\sigma=\operatorname{sign}\kappa\), introduce
\[
        \varepsilon=\lambda^{-1/2},\qquad Z=z/\varepsilon,\qquad
        T=t/\varepsilon^2.
\]
The carrier is \(e^{i\kappa s}\). After conjugation by that carrier and division by \(\lambda^2\), the operator is obtained by replacing each derivative by
\[
       \partial_s\mapsto i\sigma+\varepsilon^2\partial_s,\qquad
       \partial_z\mapsto\varepsilon\partial_Z,\qquad
       \partial_t\mapsto\partial_T
\]
in the second-order terms. First-order terms have an additional \(\varepsilon^2\) and the zero-order term a factor \(\varepsilon^4\). Evaluate coefficients at \((s,\varepsilon Z,\varepsilon^2 T)\). Expansion in \(\varepsilon\) to any fixed order gives
\[
                L_0+\varepsilon L_1+\cdots,\qquad
                L_0=\partial_T^2-p(s)^2 .                          \tag{S4}
\]
Each \(L_j\) is a differential operator with smooth periodic \(s\)-coefficients polynomial in \(Z,T\). In particular the angular derivatives, lower-order metric terms and Helmholtz term occur in this recursion.

Seek the trial solution
\[
 u_{\rm app}=e^{i\kappa s}\varepsilon^2\,
        \chi_0(z,t)\sum_{j=0}^{N}\varepsilon^j V_j(s,Z,T) .          \tag{S5}
\]
Here \(\chi_0\) is supported inside the collar and equals one near the whole contact curve. In (S3) expand \(B(s,\varepsilon Z)\) in \(\varepsilon\), writing its coefficients as \(B_j(s,Z)\), so \(B_0=q\). For order \(j\) require
\[
 \begin{split}
 L_0 V_j&=-\sum_{a=1}^j L_a V_{j-a},\\
 V_j(s,Z,0)&=Z^2 e^{-Z^4} B_j(s,Z),\qquad V_j\to0\quad(T\to\infty).
 \end{split}
\]
In particular
\[
                       V_0=q(s) Z^2 e^{-Z^4-p(s)T}.
\]
Every \(V_j\) is \(e^{-Z^4-p(s)T}\) times a polynomial in \(Z,T\) with smooth \(s\) coefficients, possibly depending on \(\sigma\). Indeed all the differentiated sources have this form. After the exponential is removed, the equation in \(T\) is \(P''-2p P'=Q\). Solving for the polynomial \(P'\) by descending coefficients is possible because \(p\) has a positive lower bound, and its integration constant in \(P\) is fixed by the boundary value.

We justify this expansion for the true global solution. For every fixed integer \(j_0\ge0\), on any such trial the residual after division by the carrier and the scale \(\varepsilon^2\lambda^2\) is bounded by
\[
           C_{j_0,N}\varepsilon^{N+1}
                   (1+|Z|+T)^{M_{j_0,N}}e^{-c(|Z|^4+T)}
\]
through \(j_0\) derivatives in \(s,Z,T\), after slightly reducing \(c>0\). Taylor's formula for \(a(s,\varepsilon Z,\varepsilon^2 T)\) gives this bound after multiplication by the exponential-polynomial factors; the same reasoning applies to differentiated coefficients. Derivatives of \(\chi_0\) act only where \(|z|\) or \(t\) is bounded below and produce faster-than-power errors. The boundary residual after removal of \(e^{i\kappa s}\varepsilon^2\) has the same bound at \(T=0\), since \(\chi_i\) and \(\chi_0(\,\cdot\,,0)\) equal one near zero. Outside the support of the construction any leftover boundary data are exponentially small. In physical coordinates one derivative costs at most \(\varepsilon^{-2}\), including the carrier. Therefore for every prescribed \(a_0,M_0\), choosing \(N\) sufficiently large makes the physical volume and trace residuals both \(O(\lambda^{-M_0})\) in \(C^{a_0}\).

Extend (S5) by zero off the collar. Subtracting it from the true solution gives an outgoing problem on the fixed full body. The smooth boundary residual may be lifted into a fixed collar by a smooth cutoff constant along normals at the wall. The lift costs a fixed finite number of derivatives in the volume source. Apply the same fixed-domain inverse as in **sp3-fold.md** §3 to this compactly supported source. By choosing the initial \(a_0,M_0\) large enough, the correction is \(O(\lambda^{-M})\) in any specified \(C^a\) norm on the whole compact observation torus. In particular no other branches or distant scattered return have been dropped without a bound.

## 3. Integration and compact remainder

At observation \(T=Z^2 A(s,\varepsilon Z)\), \(dz=\varepsilon dZ\). Insert (S5) and expand \(A\), the weight, and all coefficients at \(\varepsilon=0\). Every fixed number of \(s\) derivatives costs only a polynomial in \(Z\) after the carrier is removed. The estimates follow by Taylor's formula under an integrable bound \(C(1+|Z|)^M e^{-c|Z|^4}\), since \(A>0\) on the chosen chart. Thus for every fixed \(L,a\) the output on a nonzero high mode is
\[
 e^{i\kappa s}\left[
  \lambda^{-3/2}Q_i(s)+\sum_{j=1}^{L}\lambda^{-(3+j)/2} C_{j,\sigma}(s)
                  +E_\kappa(s)\right],\qquad
 \|E_\kappa\|_{C^a}\le C_{a,L}\lambda^{-(4+L)/2}.                   \tag{S6}
\]
All \(C_{j,\sigma}\) are smooth. The global residual estimate in §2 is taken with enough extra powers to absorb differentiation of the removed carrier. The leading term is exactly (S1). The angular integration is with \(d\phi\); no surface density factor is inserted in this observation. In cylindrical coordinates the full radial dependence has already entered the coefficients of (S4).

For a smooth factor multiplying a one-sided multiplier \(\mathbf 1_{\{\pm\kappa>0\}}|\kappa|^{-d}\) on the circle, the map \(h^s\to h^{s+d}\) is bounded when both exponents are positive and nonintegral. A direct proof uses the dyadic kernel estimate in **sp3-fold.md** §2 on each enlarged band, with sup norm cost \(O(L^{-d})\) and its \(j\)-th derivative cost \(O(L^{j-d})\). Summing derivatives and taking first differences at the reciprocal scale gives the Hölder estimate; use smooth density for the little spaces. The same proof applies to a multiplier with symbol derivatives of order \(j\) bounded by \(C_j|\kappa|^{-d-j}\) away from zero, also with negative \(d\). Low modes have finite rank. The difference between \(|\kappa|^{-3/2}\) and \(\langle\kappa\rangle^{-3/2}\) has order \(-7/2\). In (S6) the explicit terms after the first have order at most \(-2\). For the final error, take \(a>s+2\) an integer and \(L\) so large that the physical-mode \(C^a\) norms of \(e^{i\kappa s}E_\kappa\) are summable. This part then maps bounded functions to \(C^a\), since their Fourier coefficients are bounded. The remainder gains at least two derivatives for \(s=r\). Its inclusion in \(h^{r+3/2}\) is compact. Equation (S2) follows first for smooth controls, then for the full real Banach space by density and (F3).


# Chapter sp3-cross

# Short arcs and transverse observations in the true exterior

This extension of **sp3-fold.md**, **sp3-symbol.md** is useful for multiple axes. It treats compactly supported changes on disjoint arcs, allows further fixed contacts outside the changed arcs, and isolates exactly the regularity needed of *other* angular integrations through the same spatial patch. The extra regularity is nonlinear. A high-frequency formula at one smooth shape alone would not give it.

## 1. Spatial arrangement and spaces

Use finitely many observed smooth tori or smooth parametrized observation sheets \(X_j(s_j,\phi_j)\) with \(s_j\in\mathbb T_{l_j}\), fixed smooth integration weights, all in the closure of the true exterior. All the observation maps have rank two where used. Allow a finite decomposition by smooth cutoffs on the parameter domains. Use a single true incident plane and the same true outgoing solution for *all* observations. The following assumptions are local.

* There are finitely many pairwise disjoint physical wall neighborhoods (“arcs”) indexed by \(i\). Designate one observation \(j=j(i)\) for each. Its coordinates near the arc are \(s=s_j,\ z=\phi_j-\phi_i(s)\), with \(\phi_i\) smooth. Use exactly the normal-coordinate charts of **sp3-fold.md** on an open interval \(I_i\) in \(s\). The wall in this patch is \(y=-z^2 A_i(s,z)\), \(A_i\ge c>0\), with \(y\) increasing into fluid. This holds throughout an open neighborhood of the support of the change, including a margin. There is no condition on how the contact ends past that margin, except smoothness of the wall and admissibility of all observations.
* Use a real cutoff \(\gamma_i\in C^\infty_c(I_i)\) multiplying the entire change in (F2), **after** the heat operator, and similarly multiplying \(H\) in (F5). As before \(a_i\) is a real function on the whole \(s_j\) circle. All changed collars are disjoint. Denote by \(S_i\) the compact arc \(z=y=0,\ s\in\operatorname{supp}\gamma_i\). At every observation parameter mapping to any \(S_i\), either this is the designated chart, called a direct observation here, or the next hypothesis holds.
* For every other such observation its angle fiber is transverse in the following precise sense. Write \(v=s_j\) for this observation's parameter. The map \((v,\phi_j)\mapsto(v,s)\), with \(s\) the first coordinate in the physical \(i\)-chart, has nonzero Jacobian. In coordinates \((v,s)\) it has
\[
         (s,z(s,v),g(s,v)),\qquad g(s,v)\ge0,                    \tag{C1}
\]
where \(z,g\) are smooth on an open rectangle. We require this near the parameters in question, with ordinary smooth partitions allowed. When the surfaces coincide, it suffices that \(dv/dz\ne0\) at fixed \(s\) on that surface. This includes distinct projected axes on a common spherical radial plateau whenever the corresponding angle derivative of \(s\) is nonzero. The condition \(g\ge0\) also permits departure into the outward side of the designated surface, including flat departure at a platform end.

Choose disjoint small physical collars and cutoffs as above. By compactness the preimages of these small collars are covered by the declared open observation charts, shrinking collars about \(S_i\) if necessary. A smooth partition gives three types of terms. There are direct charts at \(y=0\), cross terms satisfying (C1), and terms away from all \(S_i\). In the last type we can arrange positive separation from the support of the full deformation by shrinking the latter further. Even contact with the fixed wall is allowed there. The pulled-back solution has all derivatives bounded near this last observation set by boundary or interior regularity for the fixed local homogeneous equation. No positive gap is needed at the fixed contacts. In particular a smooth flat lift of an arc beyond the active region causes no singularity in this argument.

Let \(m\ge6,\ 0<\alpha<1/2,\ r=m+\alpha,\ b=r+3/2\). Use the product real Banach spaces
\[
 \mathcal X=\prod_i h^r(\mathbb T_{l_{j(i)}}),\qquad
 \mathcal Y=\prod_j h^b(\mathbb T_{l_j};\mathbb R^2).
\]
For a small ball in \(\mathcal X\), write the actual observation vector as
\[
                  F(a)=D(a)+C(a).                               \tag{C2}
\]
Put all direct terms in \(D\), using cutoffs summing to one at the designated preimages of each \(S_i\). Put cross terms and the separated remainder in \(C\). Then

1. \(D:\mathcal X\to\mathcal Y\) is real analytic. Its derivative at zero has the direct symbol (S2) in each block, with
\[
 Q_i=\gamma_i(s) w_{j(i)}(s,\phi_i(s))\,q_i(s)
       \int_\mathbb R Z^2 e^{-Z^4-p_i(s) A_i(s,0)Z^2}\,dZ.       \tag{C3}
\]
Here the metric used in \(p_i=\sqrt{g_i^{ss}}\) is in the new \((s,z)\) coordinates. Terms outside these principal blocks are compact.
2. \(C\) is \(C^2\) as a map from \(\mathcal X\) into \(\prod_j C^{2m-2}(\mathbb T_{l_j};\mathbb R^2)\) with bounded first and second derivatives on a smaller ball. This space embeds compactly into \(\mathcal Y\). Moreover at every real \(a\) small in \(\mathcal X\) which belongs to the higher little Hölder space of exponent \(M+\alpha\), \(M\ge m\) an integer, one has
\[
                       C(a)\in\prod_j C^{2M-2}.                   \tag{C4}
\]
No high-norm smallness is required for (C4).

The first assertion follows from (F5)–(F9) with the additional smooth factors, and the compactly supported amplitudes of (S3)–(S6). Derivatives of \(\gamma_i\) enter later terms in the expansion. All amplitudes of (S5) constructed on this interval are supported in \(\operatorname{supp}\gamma_i\) in the \(s\) variable, so extension by zero creates no error at the ends. We prove the second assertion next.

## 2. Angular differentiation costs half the order

Use first smooth real controls. Write \(t=y+z^2A(s,z)\) so the old wall is \(t=0\). In this chart use \(Z=\partial_z|_{s,t}\), \(D\) for arbitrary coordinate derivatives and
\[
 n_h=m+1-\lceil h/2\rceil,\qquad 0\le h\le 2m-2,\qquad
 d=t+z^2\quad(t\ge0).
\]
Work near an active arc in slightly smaller coordinate charts as necessary. Constants may depend on the fixed chart. Estimates in this section hold also with up to three derivatives in real controls in unit directions, at smooth controls and in smooth directions. Put \(V=U_a\circ\Psi_a\) on the fixed exterior, expressed here in \((s,z,t)\).

We claim, uniformly on a small ball, that
\[
 \|Z^h V\|_{C^{n_h,\alpha}}\le C,\qquad
 |D^l Z^h V|\le C_l d^{n_h+\alpha-l}
              \quad (0<d<1,\ t\ge c_0d,\ l>n_h).                 \tag{C5}
\]
The second estimate is only needed in the indicated interior region, for an arbitrary fixed \(c_0>0\).

First, the dyadic bound of **sp3-fold.md** §2 for \(D^l Z^h H\) applied to the \(L\)-band of \(a_i\) is
\[
       C_{h,l} L^{l+h/2-1}e^{-cL^2(t^2+z^4)}\|(a_i)_L\|_\infty.  \tag{C6}
\]
Indeed in \(T=Lt,\ W=\sqrt L z\) the factor \(y\) becomes \(L^{-1}(T-W^2 A)\), and the rescaled positive heat time times \(L^2\) is comparable to \(T^2+W^4\). All its differentiated polynomial factors are absorbed by the exponential. A \(Z\) derivative costs at most \(\sqrt L\); the proof for the band kernels with their output parameters frozen is unchanged. In particular \(Z^h H\) is bounded in \(C^{n_h,\alpha}\). For a coefficient \(B\) of the pulled-back divergence form, including the chart and mass factors, one obtains
\[
 \|Z^h B\|_{C^{n_h-1,\alpha}}\le C,\qquad
 |D^l Z^h B|\le C_l d^{n_h-1+\alpha-l}\quad(l>n_h-1).
                                                                    \tag{C7}
\]
For the high derivative estimates the summation uses (C6) with \(d\asymp |t|+z^2\). In a differentiated product each factor has at least the retained regularity \(n_h-1+\alpha\); the sum of the positive losses \((l_j-(n_h-1+\alpha))_+\) is at most \((\sum l_j-(n_h-1+\alpha))_+\). The inverse of the Jacobian has the same bounds by differentiation, as it remains uniformly bounded. These arguments give (C7) on smaller balls of radius \(c d\) in the scaled Hölder norm \(\|\cdot\|_{\alpha,d}\) of (F8), by also using the next derivative.

For the global regularity part of (C5), extend \(Z\) to a smooth compactly supported vector field tangent to the old wall by a cutoff. Its flow preserves the entire exterior. Pull the equation back by this flow with parameter \(\theta\). The \(j\)-th derivatives in \(\theta\) at zero of the transformed coefficients are bounded in \(C^{n_j-1,\alpha}\) by (C7) and differentiation of the smooth flow. The differentiated fields still have zero boundary trace and are outgoing for \(j\ge1\). Use induction in \(h\). The \(h\)-th differentiated equation for the field has the original operator \(L_a\) and a compact source consisting of divergences of products of a \(j\)-th differentiated coefficient and the gradient of a field differentiated \(h-j\) times, \(1\le j\le h\), and the analogous mass terms. These products before divergence are bounded in \(C^{n_h-1,\alpha}\). Since \(n_h\ge2\), the inverse of **sp3-fold.md** §3 at exponent \(n_h\) gives the first estimate, starting at \(h=0\). The ball is chosen small at the finitely many needed exponents. Control derivatives follow by the same argument, inducting first on \(h\), then on their number. If \(j=0\) in a source containing a differentiated coefficient, that coefficient has at least one control derivative, so the field factor has fewer. The flow agrees with translation in \(z\) near the smaller chart, proving the assertion for \(Z^h V\).

For the interior part use induction in \(h\), and for each \(h\) successively gain arbitrary orders \(l>n_h\) on rescaled balls of radius comparable to \(d\). In the flattened chart, apply \(\partial^\beta Z^h\), \(|\beta|=l-1\), to the divergence equation, also differentiating in controls as desired. In the principal divergence keep the term with all derivatives on the field. The remaining divergence sources and the mass terms have scaled \(\alpha\)-norm \(O(d^{n_h+\alpha-l})\). To see this, a coefficient with \(a\) of the \(\beta\) derivatives has loss at most \((a-(n_h-1+\alpha))_+\) by (C7). In its product with a field gradient the field loss is at most \((l-a-(n_h+\alpha))_+\). Their sum is at most \(l-n_h-\alpha\), by taking the two endpoints in \(0\le a\le l-1\) of this convex expression. When \(a=0\) the field in this remaining term has fewer \(Z\) derivatives, or the same number and fewer control derivatives, so its needed derivative of order \(l\) is already available. For \(a\ge1\) only previous orders in \(l\) are used. Mass terms require one fewer derivative. The induction is in \(h\), then number of control derivatives, then \(l\), with all finite lower levels of the outer inductions available.

For \(l=n_h+1\) subtract the center value of the differentiated unknown, whose oscillation is \(O(d^\alpha)\). For larger \(l\) use the previous scaled sup bound \(O(d^{n_h+\alpha-l+1})\). The same rescaled interior \(C^{1,\alpha}\) estimate as for (F8) proves the derivative bound and its scaled \(\alpha\)-norm. At each finite order choose nested balls inside the interior region, invoking the lower order estimate for a smaller positive \(c_0\) if needed. This proves (C5).

For (C4), repeat the estimates with \(m\) replaced by \(M\). The \(L_a\) inverse at high orders in the real case follows from the low inverse and ordinary successive Schauder estimates on the fixed compact set, because \(B_a,J_a\) are bounded in \(C^{M,\alpha}\), with constants depending on that bound, and uniformly elliptic by low-norm smallness. No series expansion in a large high norm is needed. The argument applies on bounded high-norm sets within the small low ball.

## 3. Actual observation at a crossing and nonlinear compactness

Use (C1). At fixed \(s\), suppress \(s\) in the notation. For real controls define
\[
 \eta+H(s,z(v),\eta)=g(v),\qquad
 T(v)=\eta+z(v)^2 A(s,z(v)),\qquad \delta=g(v)+z(v)^2.
\]
Here \(H\) is in the original \(y\) coordinates. Since \(H(s,z,0)=0\) and \(1+H_y\) is uniformly positive and bounded, \(\eta\ge0,\ \eta\asymp g,\ T\asymp\delta\). Thus (C5) applies at \(t=T,\ d\asymp\delta>0\). The **physical** solution in the crossing integral is exactly
\[
                       V(s,z(v),T(v)).                            \tag{C8}
\]
Both the cutoff and the Jacobian in the new integration variable \(ds\) are smooth and independent of \(a\). There is no assumption that a point with \(g>0\) is fixed by the deformation.

Write \(\partial_a^p\) for any mixed directional derivative in the controls, \(0\le p\le3\). We have
\[
 |\partial_v^j\partial_a^p T|\le C\delta^{(1-j/2)_+}
                   \qquad(0\le j\le 2m-2).                      \tag{C9}
\]
In fact \(|g'|\le C\sqrt g\) on the smaller rectangle follows from nonnegativity and Taylor's formula with bounded second derivative. The same estimate holds with \(g\) replaced by \(z^2A\). This gives the required weights for the prescribed terms. For \(\eta\) use implicit differentiation. The equation at order zero gives \(\eta=O(\delta)\), and \(|H_z|\le C|\eta|\) at fixed \(y=\eta\) since \(H(s,z,0)=0\) and \(H_{zy}\) is bounded. Thus \(|\eta'|\le C\sqrt\delta\). The fixed-\(y\) version of (C6) gives
\[
   |\partial_z^h\partial_y^\ell\partial_a^q H(s,z,\eta)|
         \le C_{h,\ell}\left(1+\delta^{m+1+\alpha-h/2-\ell}\right).
\]
Indeed each \(z\) derivative still costs only \(\sqrt L\); the exponent cannot be zero for the allowed \(\alpha\). The same estimates and vanishing at \(y=0\) hold for one control derivative of \(H\); higher ones vanish.

Move the term \(H_y\partial_v^j\partial_a^p\eta\) to the left with the identity. In every other product a partial derivative with \(h\) derivatives in \(z\) and \(\ell\) in \(y\) multiplies \(\ell\) already bounded differentiated \(\eta\) factors, and smooth \(z\) factors consuming at least \(h\) of the \(v\)-derivatives. Inducting in total order gives a product weight at least \(\delta^{(\ell-(j-h)/2)_+}\) in the sense of a bound by a constant times this power. Combined with the displayed estimate this controls all potentially growing terms, because \(m+1+\alpha-j/2>0\). For \(j=0,1\) one needs the positive powers of (C9) as well: they follow from the product weight when \(\ell\ge1\), and from \(H,H_z=O(|\eta|)\) when \(\ell=0\), also for one control derivative. This proves (C9).

Now differentiate (C8) with \(j\le2m-2\) derivatives in \(v\) and \(p\le3\) in controls. Each term contains a field derivative \(\partial_t^\ell Z^h\partial_a^q V\), together with \(\ell\) differentiated \(T\)'s and smooth factors, consuming at least \(h\) of the \(v\)-derivatives in \(z\). By (C9) the weight for these \(T\)'s is again \(\delta^{(\ell-(j-h)/2)_+}\). If \(\ell>n_h\), combine (C5) with
\[
       n_h+\alpha-\ell+\ell-(j-h)/2
                \ge m+\tfrac12+\alpha-j/2>0 .
\]
For \(\ell\le n_h\) use the bounded part of (C5). These bounds hold also at \(\delta=0\) by smoothness for the current smooth controls. At such points \(T=0\); if the vanishing set has interior, the total field there is identically zero. Thus the differentiated integrands are uniformly bounded through all the indicated orders. Integration in \(s\) proves the \(C^{2m-2}\) bound, including the bounds for first, second and third control derivatives on unit smooth directions.

Finally the fundamental theorem of calculus on line segments between smooth controls gives Lipschitz bounds through the second control derivative in these strong operator norms. By density in the little Hölder spaces they extend to the full ball and Taylor's formula identifies them as the actual first and second Fréchet derivatives. The value agrees with the physical solution by the low-norm convergence of \(V,\Psi_a,\Psi_a^{-1}\). The same reasoning on bounded high-norm sets (using only values and first derivatives) proves (C4). In particular it is legitimate to treat \(C\) as a compactly smoothing summand of the derivative and to iterate (C4) at a rough solution. No joint \(C^\infty\) translation conjugacy of this cross term has been assumed.


# Chapter sp3-inverse

# A finite-defect nonlinear inverse using real smooth controls

This is the inverse statement for **sp3-fold.md**–**sp3-symbol.md**, including the multiple-axis short-arc case of **sp3-cross.md**. In the single case take \(D=F,\ C=0\); in the multiple case use \(F=D+C\) as in (C2). Take \(m\ge6,\ 0<\alpha<1/2,\ r=m+\alpha,\ b=r+3/2\) throughout. All linear spaces and ranks are over the reals, with two output components per complex value. Data and norms are for the full observation integral of the actual solution.

## 1. Hypothesis and conclusion

Assume that for **each** \(s_j\) the columns (C3) of its designated charts span \(\mathbb R^2\). In the single case the columns are (S1). This is a condition on the *actual incident pressures* with their specified weights and support cutoffs. It allows changing the active pair of columns with \(s_j\). Equivalently, for each block \(Q_j\) the matrix \(Q_jQ_j^\top\) has eigenvalues uniformly bounded below by a positive constant. Write \(L=DF(0)\).

Then \(\operatorname{im}L\) is closed and has finite codimension \(e\). There are \(e\) smooth real two-component output vectors \(v_1,\ldots,v_e\), collectively denoted \(v\), and a \(C^2\) local solution of
\[
        F(a(g,\kappa))=F(0)+g-v\,c(g,\kappa),\qquad
        g\in\mathcal Y,\quad \kappa\in\ker L,\quad c\in\mathbb R^e, \tag{I1}
\]
for small \((g,\kappa)\). The parameter \(a\) is obtained by adding \(\kappa\) to an element of a fixed closed complement of \(\ker L\) in \(\mathcal X\). All sufficiently small exact solutions arise by imposing \(c(g,\kappa)=0\). For smooth \(g,\kappa\) the constructed control and body are smooth, including when the finite defect has not vanished. The solution stays on the original physical class for smooth small real controls. Additional fixed finite smooth wall changes away from the observations may be included as independent variables in the derivative and inverse, provided they act by smooth compactly supported diffeomorphisms away from the changing collars and their observations. They have only smooth finite-column effects on this construction.

If \(e=0\), every sufficiently small increment \(g\) is achieved. Otherwise (I1) leaves a genuine finite-dimensional test. It does not assert that \(g=-F(0)\) is small enough or that its defect vanishes.

## 2. Linear complement and radius

Let \(B_j=Q_j^\top(Q_jQ_j^\top)^{-1}\), blockwise \(B=(B_j)_j\). For \(\Lambda_j=(1+D_{s_j}^2)^{1/2}\) define
\[
             P=B\Lambda^{3/2}:\mathcal Y\longrightarrow\mathcal X .
\]
The norm is bounded in terms of the fixed multiplier norms and \(C^r\) multiplication norms of \(B_j\), which involve the lower rank bound and the derivatives of \(Q_j\). Then
\[
                D'(0)P=I+K_D,\qquad LP=I+K_F,                   \tag{I2}
\]
with both remainders compact. Indeed (S2), (C3) give the identity upon commuting \(B\) past the smoothing power. For a single Fourier monomial the commutator of \(\Lambda^{-3/2}\) with multiplication, followed by \(\Lambda^{3/2}\), is multiplication by that monomial times a multiplier of order \(-1\) (the shifted difference of the two powers). The dyadic argument in **sp3-symbol.md** §3 gives compactness. Approximation of the smooth \(B\) by finite Fourier sums in all the required multiplication norms proves it in general. The additional term \(C'(0)P\) is compact by (C4) and its proof.

Thus \(LP\) is Fredholm of index zero. In this setting one can see this by approximating its compact part in norm by finite-rank maps, using bounded Fejér convolutions converging strongly to the identity on little Hölder space, hence uniformly on compact sets. A small-norm perturbation of identity is invertible and a finite-rank perturbation then has equal kernel dimension and cokernel dimension by finite-dimensional linear algebra.

Write \(Y_0=\operatorname{im}(LP)\), \(d=\dim\ker LP=\operatorname{codim}Y_0\). Choose \(d\) smooth test functionals \(\ell\) on \(\mathcal Y\) that give an isomorphism from \(\ker LP\) onto \(\mathbb R^d\); pairings with smooth Fourier modes separate every nonzero vector. Since \(\operatorname{im}L\) contains \(Y_0\), it is closed and \(\dim(\operatorname{im}L/Y_0)=t\le d\). Choose smooth controls \(u_1,\ldots,u_t\) whose \(L\) images give a basis of that quotient. Use density of smooth functions and finite dimensionality of the quotient. Likewise choose smooth output vectors \(v\) completing the basis modulo \(Y_0\), so \(e=d-t\). In a chart with extra finite control variables, extend \(P\) by zeros in those coordinates.

Define
\[
 \mathcal G_\kappa(f,\beta,c)=
  \big(F(\kappa+Pf+u\beta)-F(0)+vc,\ \ell f\big),
 \quad
 (f,\beta,c)\in\mathcal Y\times\mathbb R^t\times\mathbb R^e .
\]
The differential in the displayed variables at zero for \(\kappa=0\) is an isomorphism onto \(\mathcal Y\times\mathbb R^d\). Take the first component modulo \(Y_0\) to recover \(\beta,c\), then solve for \(f\) with the prescribed \(\ell f\). In particular the restriction \((f,\beta)\mapsto Pf+u\beta\) to \(\ell f=0\) is injective with closed image, mapped by \(L\) isomorphically onto \(\operatorname{im}L\). This proves the complement assertion. The Banach inverse function theorem applied to \(\mathcal G_\kappa=(g,0)\) proves (I1) at the stated Banach regularity.

For the slice \(\kappa=0\) a sufficient radius uses \(K=\|D\mathcal G_0(0)^{-1}\|\), \(M_2\) an upper bound on the second differential of \(\mathcal G_0\) on a ball of radius \(R\) in the displayed variables, taken inside the domain of the estimates and the low-norm ball used below. For example a bound for \(\|F''\|\) times \((\|P\|+\|u\|)^2\) suffices in sum norms. Take \(0<\rho\le R/2\) with \(K M_2\rho\le1/2\). The iteration with the fixed inverse of the derivative at zero is a contraction on the closed radius-\(\rho\) ball for \(\|g\|\le\rho/(2K)\), and gives
\[
 \|(f,\beta,c)\|\le2K\|g\|,\qquad
 \|a\|\le2K(\|P\|+\|u\|)\|g\| .
\]
This radius depends on the genuine global inverse, the arc geometry, all cutoffs, and the true rank and Fredholm bounds. It is not uniform along an unestimated family of moving bodies. For \(\kappa\ne0\) one can use the same argument after shrinking the ball to absorb the derivative change and replacing \(g\) by \(g-F(\kappa)+F(0)\).

## 3. Translation conjugacy for the direct block only

For the angular torus of each output let \(T_\tau f(s)=f(s+\tau)\), with the same real \(\tau\) on all circles, also acting on the associated controls and leaving finite variables fixed. These translations are strongly continuous on the little Hölder spaces. We will use that
\[
                 (\tau,a)\longmapsto T_\tau D(T_{-\tau}a)         \tag{I3}
\]
is \(C^\infty\) in the **same** low spaces on a small neighborhood. Translation of a rough function alone does not give this. We give the geometric argument because differentiating the individual translations in (I3) would lose derivatives.

Use the physical charts and direct cutoffs of **sp3-cross.md**. Choose a smooth compactly supported cutoff \(\theta(s,z,y)\) equal to one on a neighborhood of the whole changing support and of the direct observation cutoffs. In the short-chart case this is accomplished by first shrinking both inside the margin. In the full-circle case cut off only in the transverse variables. Define
\[
 \begin{split}
  s'&=s+\tau\theta(s,z,y),\qquad z'=z,\\
  y'&=y\,A(s',z)/A(s,z)
       +\frac{y\zeta_i(z,y)}{A(s,z)}\,
          \gamma_i(s+\tau)
          \left[e^{-(y^2+z^4)D_s^2/(1+A(s,z)^2)}a_i\right](s).
                                                                    \tag{I4}
 \end{split}
\]
Use \(\gamma_i\equiv1\) for a full-circle branch. The support of the shifted \(\gamma_i\) times \(\zeta_i\) remains in the region \(\theta=1\) for small \(\tau\). Extend by the identity. On the old wall \(y=-z^2A(s,z)\), the rescaled first term gives the old graph at \(s'\). The second is precisely the prescribed variation for \(T_{-\tau}a_i\) there, because the heat time on the wall is \(z^4\), and \(s'=s+\tau\) wherever this variation may be active. Conversely no shifted wall change can lie in the cutoff transition region, by the fixed margin. On the direct observation cutoffs \(y=0\) and the map sends \(s\) to \(s+\tau\) at fixed \(z\). If the designated angle varies with \(s\), keeping \(z\) fixed already moves with that angle; the shifted weights in the integral are smooth. The map is a small \(C^1\) perturbation of identity and a diffeomorphism for real small parameters.

In Cartesian coordinates (I4) is a smooth base map depending on \(\tau\) plus a scalar linear heat lift times \(n_i(s',z)\). In particular every \(\tau\)-derivative enjoys (F6)–(F7) for the lift, without any derivative of \(a\). The fixed-domain inverse of **sp3-fold.md** §3 is therefore \(C^\infty\) in \(\tau\) and analytic in \(a\) into \(C^{m+1,\alpha}\); real \(\tau\) suffices. Each mixed derivative enjoys (F8) as well. For clarity, differentiating the equation in parameters gives divergence sources made of differentiated coefficients times gradients of fields with fewer parameter derivatives, and similar mass terms. In the proof of (F8) the order \(m+1\) spatial differentiations of these additional products have scaled norm \(O(d_0^{\alpha-1})\): the case where no spatial derivative hits the coefficient uses (F8) for lower parameter order, in the scaled \(\alpha\)-norm supplied by its proof. This inducts over the number of parameter derivatives. Hence (F9) holds for all mixed derivatives, uniformly for unit control directions of any fixed order. One more uniform derivative bound gives the corresponding strong-norm Taylor remainders by integrating along line segments. Smooth density gives (I3) on the little spaces. The same argument covers fixed finite smooth changes away from all these charts.

Neither the inverse of a rough coordinate change evaluated on a crossing surface nor an off-diagonal shift of the cross term is used in this conjugacy.

## 4. Smoothness by recovering one derivative at a time

Suppose \(g,\kappa\) are smooth, and use the low-space solution \((f,\beta,c)\) of (I1). Put \(u_*=u\beta+\kappa\), smooth and fixed, and \(a=Pf+u_*\). For the actual solution write
\[
                 q=D(a)=F(0)+g-vc-C(a).                          \tag{I5}
\]
In the low space \(D'(a)P\) is Fredholm of index zero, since by (I2) it is \(I+K_D\) plus an operator small in norm for small enough \(\|a\|_{\mathcal X}\). This uses only the fixed low norm. Choose a smooth output complement \(v_*\) and smooth test functionals \(\ell_*\) for its kernel as in §2, now for \(D'(a)P\). The augmented derivative
\[
            (h,d_*)\longmapsto (D'(a)Ph+v_*d_*,\,\ell_* h)
\]
is an isomorphism on the resulting low spaces. This augmentation is only for regularity; it does not change the physical equation or replace the defect \(c\) in (I1).

Consider near \((\tau,\tilde f,d_*)=(0,f,0)\) the equation
\[
 \left(
 T_\tau D(P T_{-\tau}\tilde f+u_*)+v_*d_*,\,\ell_*\tilde f
 \right)
                  =\left(T_\tau q,\ \ell_*T_\tau f\right).        \tag{I6}
\]
Its left side is jointly smooth by (I3), since \(T_\tau PT_{-\tau}\) only shifts the smooth matrix \(B\) and \(T_\tau u_*\) is smooth in \(\tau\). The second datum is smooth by moving the shift to the smooth test functions. If \(q\in h^{b+j}\) for an integer \(j\ge1\), the first datum is \(C^j\) in \(\tau\) in the low space. The implicit function theorem therefore gives a \(C^j\) solution germ in \(\tau\). But \((T_\tau f,0)\) is a continuous solution by (I5), so it is that germ by uniqueness. Its derivatives at zero identify distributionally with the spatial derivatives of \(f\), all in \(h^b\), whence \(f\in h^{b+j}\) and \(a\in h^{r+j}\). The little Hölder assertion also follows by convolving all these derivatives with the same smooth approximate identity.

Start at \(M=m\). If \(a\) belongs to the little Hölder space of order \(M+\alpha\), then (C4) and (I5) give \(q\in h^{b+j}\) for \(j=M-m+1\) because
\[
               2M-2>b+M-m+1\qquad(M\ge m\ge6).
\]
Consequently \(a\) has regularity \(M+1+\alpha\) by (I6). Iteration gives \(C^\infty\) smoothness. In the single case \(C=0\) one may take every \(j\) immediately. This proof never requires the shape to be small in an infinite sequence of high norms. It also explains why transverse compactness at the linearized smooth seed alone would have been insufficient.

The conclusion is conditional on the actual rank, locality, radius and finite-defect tests. It supplies no choice of a body satisfying those tests at prescribed zero observations by itself.


# Chapter lines-close

# Simultaneous physical inversion and the independent reading

In the preceding chapters use the real shape variables, always with the same coordinates, same incident plane and true outgoing exterior field. In particular no field is selected independently inside the annuli. The frequency argument in the local zero-wall section justifies the finite order used for the pits. The outgoing estimate in lines-base §3 supplies the bounded-ball argument referred to also as the fixed-domain estimate in the fold proof.

Use $m_0\ge6$ and $0<\alpha<1/2$ for the regularity degrees in the fold inverse (there $m$ denotes $m_0$, distinct from the number of axes). Set $r_0=m_0+\alpha$, $b=r_0+3/2$. The complete output is the tuple of first cosine readings on $\partial T_i$ in $h^b$, plus the complex number at $a e_z$. The free input is a finite tuple in $h^{r_0}$ on the contact charts, and finitely many smooth real wall controls on the annuli. All observations are fixed in space. The additional point is well separated and its actual response is smooth as a map of the controls by the pullback and interior estimates. For the shared radial plateaus the transversality and the sign of the secondary gap were proved in lines-base §2. The closure of the material, including all its changes for sufficiently small controls, stays inside every $\overline T_i$. At each changed tip the positive quadratic gap to the designated wall remains positive away from the tip, and the remaining torus constraints in the patch are only radial bounds already implied by that wall. Changes on the annuli are strictly interior. Real smooth controls preserve the full physical class by small ambient diffeomorphisms.

Denote by $Y_*$ the closed subspace of the first cosine output satisfying precisely (C5) of cost3-many, in the little Hölder topology. Smooth compatible tuples are dense here. Indeed the finitely many independent relations are continuous and one can correct ordinary smooth approximations by finitely many fixed smooth representatives for the quotient. By (C12) the observed nonlinear output always belongs to $Y_*\times\mathbb C$. In the little spaces this follows as well by continuity from smooth controls. The derivative on just the folded charts has closed finite-codimensional image in the full target by (I2), still so upon adjoining the extra complex point. To see this last statement, use $P$ on the function part and zero on the finite part; subtracting the identity from the resulting square operator leaves a compact operator, since all extra rows and columns are finite rank. The same finite-rank convention will be used below. The real annulus responses are dense in $Y_*\times\mathbb C$ by the multi-axis adjoint proof, since convergence there in $C^\infty$ implies convergence in the little spaces. Hence modulo the closed image of the folded charts, finitely many such real responses span the remaining compatible quotient. Include exactly such a finite collection of controls with their actual normal speeds. Their smooth extensions supported away from the observations preserve the contact hypotheses and add smooth columns. Thus the full derivative has image exactly $Y_*\times\mathbb C$.

Apply (I1) with $\kappa=0$, using smooth columns $v$ representing the quotient by this last image and the augmented test rows of (I2). Additional finite output entries require only the finite-rank convention above. In the smoothness recovery the right side for the direct function blocks is still (I5), with all finite variables frozen at the solution. Only those blocks are translated. For data in $Y_*\times\mathbb C$ the coefficient $c$ of $v$ must vanish, since the actual output, the base and the target are compatible. At the symmetric base all the readings are zero, by uniqueness for the reflected Dirichlet problem. The inverse and the contraction bounds of the inverse chapter therefore hold for these increments. In particular for output $(0,\zeta)$ every $|\zeta|$ below the stated positive radius $\rho/(2K)$ is attained by one smooth real shape, at low-norm cost at most $2K(\|P\|+\|u\|)|\zeta|$ with the fixed slice and sum norms of that chapter. This uses the actual operator inverse and second-derivative bounds at the constructed positive widths. They can depend on the list, and the fixed collars and the plateaus can depend on it too. No compactness claim over all lists is used.

For clarity about passage from a torus to a line, on the exterior of each $\overline T_i$ take the first cosine coefficient of $U_A$ times $\cos\phi_i/\pi$, where the coefficient is the integral without normalization. This is an angular projection of the genuine solution. It commutes with the full Laplacian by rotations and a reflection, is regular on the axis, and is outgoing because $p$ has zero first cosine integral. It is zero on the boundary by the target trace. Exterior Dirichlet uniqueness gives zero throughout that exterior. At each point of the axis, the first cosine integral divided by $\rho_i$ tends to $\pi\partial_x U_A$ by first-order Taylor expansion, proving the identity. Each axis is free to infinity; $a e_z$ connects to it in the inner ball. If $\zeta\ne0$, reflection and exterior continuation therefore prohibit equality of the far fields. Indeed $U_{MA}=U_A\circ M$, and equality implies equality of these fields on the unbounded common exterior by Rellich and continuation. Equality of the bodies likewise would force $\zeta=0$. For distinct smooth one-sided open bodies the symmetric difference has positive volume: an interior point of one outside the other either has a neighborhood disjoint from the other or is a boundary point there with an open exterior side.

## A shape-independent loss when extending the list

Apply the fixed outgoing form of lines-base §3 on the unit ball for any such annular body. It is uniformly coercive without shifting in this case. For $f$ extended by zero into the body, write $u(r)=r f(r\omega)$. First for smooth $f$ on the ball,
$$
 \int_0^1 r^2|\partial_r f|^2\,dr+|f(\omega)|^2
       =\int_0^1 |u'|^2\,dr
       \ge \frac{\pi^2}{4}\int_0^1 |u|^2\,dr .
$$
The equality follows by direct differentiation and the inequality is the Dirichlet-at-zero, free-at-one interval inequality, equivalently odd reflection at zero and even reflection at one in the interval proof. Integrate and use density in the ball. The nonnegative angular energy and the bound $-\Re\mathcal T\ge I$ at radius one thus give a fixed positive multiple of the squared $H^1$ norm for the real part of the form. The incident boundary functional has bounded norm independent of the body. Consequently the $H^1$ norm of the total in the unit ball is uniformly bounded.

In $|X|<1/4$ the field is free. Its lift $e^s U_A(X)$ is harmonic in a four-dimensional ball there, with a uniform sup bound on radius $1/8$ by the interior mean-value estimates. The Poisson formula on that sphere extends the spatial derivative holomorphically and boundedly to complex points with Euclidean norm below $1/32$, at $s=0$. Indeed for complex vector $Z$ of this size and pole $W$ on the sphere, the bilinear denominator $(Z-W)\cdot(Z-W)$ has difference from $|W|^2$ bounded by $(1/2+1/16)|W|^2$. The derivative kernel therefore has a uniform bound too. For complex $|\lambda|\le1$, $|a e(\lambda)|\le a\sqrt{\cosh(2)}<1/32$. Hence $h(\lambda)=\partial_x U_A(a e(\lambda))$ is bounded by an absolute $C$ in the unit disk. Divide by the finite disk Blaschke product for its distinct listed zeros and evaluate at zero, obtaining
$$
              |h(0)|\le C\prod_i\lambda_i .
$$
This is a nonlinear range bound on an independently prescribed reading. It does not use linearized costs or a common analytic bound for the walls. It also shows why this construction with a fixed positive lower bound at that reading cannot simply be extended to all listed directions.


Use AGENTS.md to verify the above proof for the statement.