# Interior point tests and many lobes

Author-side pressure test of a proposed universal bound. No independent review. Use the notation (P) of [point-test.md](point-test.md) with $o\in\Omega$ only. There are smooth connected strict nests with a nonzero shell eigenstate $v$ satisfying simultaneously
$$
 \|\mathcal T v\|_{L^2(B)}^2=|B|,\qquad -\Im M(v)=\Pi(v),\qquad
 2\Re L_*(v)-H_*(v)>4\pi+2k^2\int_B(1-c^2)/R
 \quad\text{for every }o\in B .
$$
One and the same state and phase work throughout. This rules out a universal exclusion by these conditions alone. It does not address centers in the exterior or any supplementary momentum equations. The tested state fails the actual matching equation at the origin.

## Parameters and geometry

Use the perforated unit ball of [radial-test.md](radial-test.md), with small hole center $u/3$ along a horizontal unit vector $u$, ground frequency $k_0$, positive $L^2$-unit ground state $f$, and inner pressure $q>0$ in the material normal. The facts used there give
$$
 Q=\int q=O(\sqrt b)>0,\qquad
 Z=\int q e^{-ik_0 z},\qquad |Z|\ge Q\cos(k_0 b),
 \qquad \int_{\text{outer sphere}} n|\partial_n f|^2=-c_b u,\quad c_b>0.
$$
The last identity uses the constant translation stress to transfer the inner moment proved by reflection. Write $V_0=4\pi/3$. Choose $b$ small, then an integer $m\ge 6$ sufficiently large depending on $b$, then lobe radius of placement $T$ sufficiently large depending on both. Finally choose small outer tube radius $\epsilon$, then sufficiently smaller inner radius $\delta$.

For $\theta_j=2\pi j/m$, $0\le j<m$, let $u_j=(\cos\theta_j,\sin\theta_j,0)$, $P_j=T u_j$. Place rotated copies at $P_j$. Join the outer balls radially to the origin, and the holes along the same rays to the origin in the inner solid, extending the inner segments to $P_j+u_j/3$. Use the two rounded trees of the linked radial proof, replacing central radii by $D_m\epsilon,D_m\delta$ where $D_m=10m$ separates the attachments. For each family of circular joins take rounding width a sufficiently small fixed multiple (depending on $m$) of tube radius. Every attachment is transverse with angles bounded away from degeneracy for fixed $m$. Each full boundary is a sphere with $m$ openings closed off by cylinders and punctured terminal spheres, hence smooth, connected and embedded. The two materials are connected, each exterior connected, and the inner compact closure lies in the outer open material. The nominal frequency is the first Dirichlet frequency in the character $e(gx)=e^{2\pi i/m} e(x)$ of the rotation $g$ by $2\pi/m$. This gives actual shell eigenfunctions by orthogonality of characters for the mass and energy forms.

Normalize $\|e\|_2=\sqrt m$. As $\delta\to0$ first, then $\epsilon\to0$, for fixed $m,T,b$, the same two compactness arguments as in the radial proof give $k\to k_0$ and strong $H^1$ convergence of zero extensions, up to subsequences and one overall phase, to the states $e^{i\theta_j} f_j$ in the rotated lobes. Indeed the inner segments are cut off at arbitrarily small energy by logarithmic transverse cutoffs, the outer tubes disappear in volume and the limiting lowest character space has dimension one. In the first limit the outer collar stays fixed so outer pressures converge smoothly. In the second limit it is the inner spheres that have fixed collars. At no point is uniform trace convergence along shrinking tubes assumed.

## Uniformity in the center

We prove the additional estimates needed in the second limit. In the intermediate shell with the fixed inner spheres, the pressures on the entire outer surface are bounded by a constant depending on $b,m,T$ but independent of small $\epsilon$. Here are details.

The modulus of a Dirichlet eigenfunction extended by zero satisfies $-\Delta |e|\le k^2 |e|$ distributionally. This follows inside by regularizing the modulus as $\sqrt{|e|^2+\tau^2}-\tau$, whose normal derivative vanishes on a zero wall, then passing to the limit after zero extension. Thus $\|e\|_\infty\le C$ by comparison with the whole-space Yukawa potential of $(1+k^2)|e|$, whose kernel $e^{-|x|}/(4\pi|x|)$ is in $L^2$. Comparison follows by testing with the positive part of the difference. In particular $-\Delta |e|\le C$.

Let $N$ be the maximum of this zero-extended modulus on the $m$ unmodified unit spheres. Inside each ball comparison with $N+C(1-|x-P_j|^2)$ bounds the modulus. The connector outside the closed unit balls lies in $|z|\le C_m\epsilon$, so comparison there with $N+C((C_m\epsilon)^2-z^2)$ gives a bound $N+O_m(\epsilon^2)$, where constants throughout this paragraph may also depend on $T,b$. If $N>0$, its maximizing point lies within $C_m\epsilon$ of an attachment pole. A ball there of radius $K_m\epsilon$ contains a fixed positive fraction outside the outer solid. Indeed the connector is confined to the slab, and in the half-space beyond the tangent plane of the corresponding ball at the maximizing point, a subball of comparable radius lies above the slab for sufficiently large fixed $K_m$ since the pole normal is horizontal up to $O_m(\epsilon)$. The other unit balls are far away. Inside the averaging ball the preceding two comparisons bound the modulus by $N+C_m'\epsilon$. The submean inequality for the modulus plus a suitable positive multiple of squared distance from that point gives
$$N\le (1-\eta_m)(N+C_m'\epsilon)+O_m(\epsilon^2),$$
where $\eta_m>0$. Thus $N=O_m(\epsilon)$.

On every outer boundary patch at scale $\epsilon$ the solution therefore has supremum $O_m(\epsilon)$ in a fixed multiple of that scale. The scaled boundary charts have uniform smooth bounds and a uniform positive chart radius for fixed $m$: on the cylinders and central node this follows by scaling, at terminal joins the scaled sphere converges smoothly to a plane meeting the cylinder transversely and the scaled smoothing has fixed width. The rest consists of unchanged spherical patches. Boundary gradient estimates after rescaling thus give $|\partial_n e|\le C_{b,m,T}$. Away from the attachment poles the derivatives on the unchanged spheres converge smoothly by fixed-collar regularity.

The outer surfaces also satisfy
$$
 \operatorname{area}(\partial B\cap B_s(o))\le C_{b,m,T}s^2
$$
uniformly in centers and small $\epsilon$. Below a fixed multiple of $\epsilon$ use the scaled charts. Above that scale each straight tube contributes at most $C\epsilon s$, nodes and rounded joins contribute $O_m(\epsilon^2)$, and the spherical cap bounds are uniform. In particular the integral of $1/R$ on $\partial B\cap B_s(o)$ is $O_{b,m,T}(s)$ by annuli. The same bounds hold on the limiting spheres. The tube and joint areas vanish. It follows that $L_*,H_*$ converge uniformly for centers in a fixed box containing the solids to their sums on disjoint spheres. To see this, discard the singular part $R<s$ with the preceding bounds, use boundedness of the remaining kernels and smooth trace convergence off arbitrarily small caps, then let $s$ decrease. Dependence on the converging frequency is uniform on the box. The first limit at fixed outer tubes likewise preserves uniformity by smooth trace convergence. The volume integral in (P) passes to the limiting balls uniformly by local integrability with $\int_{R<s}1/R=2\pi s^2$ in three dimensions and vanishing volume of the connectors. The limiting formulas are evaluated also for centers in the former connectors. The bounds apply to all actual centers before passage to the limits.

## Coherent incident moment and normalization

For each large $T$ take
$$ d=\big((k_0T)^{-1},0,\sqrt{1-(k_0T)^{-2}}\big). $$
In the limiting lobes each conjugate plane integral of the outer pressure equals its inner counterpart by Green. Therefore for fixed $m,b$ as $T\to\infty$,
$$
 M(e)=Z\sum_j e^{i\theta_j-i\cos\theta_j}+o(1),\qquad
 \Pi(e)\le C m Q^2+o(1).
$$
In the first formula expand $e^{-i\cos\theta}$ to degree one. The constant part sums to zero, the next part sums after weighting to $-im/2$, and the error has magnitude at most $\sum_j\cos^2\theta_j/2=m/4$. In the second formula the absolute integral per lobe is at most $Q$. Distinct-lobe cross terms tend to zero since the sphere integral of the relative phase equals $4\pi\sin(k_0|x-y|)/(k_0|x-y|)$ and the inner spheres separate. Thus for small $b$ we have $|M|\ge mQ/10$, $\Pi\le C m Q^2$ with absolute constants after all choices are sufficiently accurate.

As in the radial proof, $\mathcal T e$ converges in volume norm by fixed outer and then fixed inner surface representations. In the disconnected limit $\mathcal T e=\tilde e+S^+_{\partial A}q_e$, with each inner density having absolute integral $Q$. The self-contributions have total volume norm at most $C\sqrt m Q$ by integrating the $L^2$ volume kernel bound. The other-lobe contributions tend to zero for fixed $m$ as $T\to\infty$. Since $|B|\to mV_0$, $a_*=\sqrt{|B|}/\|\mathcal T e\|$ is bounded above and below by absolute positive constants, uniformly in the choice of large fixed $m$ after taking $T$ large and tubes thin. For sufficiently small initial $b$ we have $a_*\Pi<|M|$. Choose $|\eta|=1$ with $\Im(\eta M)=-a_*\Pi$. Then $v=a_*\eta e$ satisfies both exact scalar identities on the actual connected geometry.

## Simultaneous point inequalities

All relevant centers have $|o|\le T+2$ and bounded vertical coordinate, since the radial tree is horizontal. Except for at most one index, $|P_j-o|\ge \kappa_m T$ for $\kappa_m=\sin(\pi/m)/2$. Call these distant indices. On each such sphere,
$$
 Y=Y_j+O_m(T^{-1}),\quad Y_j=(P_j-o)/|P_j-o|,\qquad
 c=O_m(T^{-1}),\qquad a=O_m(T^{-1}).
$$
At least $\lfloor m/2\rfloor$ indices have $u_j\cdot o\le0$, all distant and with $Y_j\cdot u_j\ge1/3$ for large $T$. The other distant indices have $Y_j\cdot u_j\ge-2/(\kappa_m T)$. The possible exceptional lobe has bounded contribution independent of $m,T$ to every point integral, with constants depending on $b$, by smooth reference pressure and the uniform single-sphere and single-ball integrals of $1/R$.

It follows from the signed moment and from $h=ik\bar p+O_m(1/T)$ on distant spheres in the limit that for the actual states
$$
 H_*(e)\le -c_b\lfloor m/2\rfloor/3+C_b+o(1),\qquad
 |L_*(e)-ik M(e)|\le C_b+o(1),\qquad
 2k^2\int_B(1-c^2)/R\le C_b+o(1).
$$
Here each error is uniformly small by choosing first $T$ sufficiently large for fixed $b,m$, then $\epsilon$ sufficiently small, then $\delta$ sufficiently small. In particular constants multiplying errors need not be uniform in $m$. The exact optical phase now gives $\Re(ikM(v))=k\Pi(v)\ge0$. Thus the left side of (P) exceeds its right side at every interior center for all sufficiently large fixed $m$ depending on $b$. The strict comparisons and both scalar normalizations persist under rotation and dilation to prescribed $k,d$, using the total-field scaling of $v$.

The common test state cannot satisfy $\mathcal T v=p$. Its layer transforms by the nontrivial character and vanishes at the origin. This is a stress test of the stated necessary inequalities only.
