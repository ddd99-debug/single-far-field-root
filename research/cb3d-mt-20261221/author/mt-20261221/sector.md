# An all-length sector and a uniform budget for the actual data

We use the conventions of mirror.md. For this calculation $K=\kappa=1$, $b>0$, $v=u_x$, $a(u)=b\exp(v+v^2 h(u))$, $|h|\le1$ (strict inequality for the ordered template including poles). Take $P=b e_z$, $e=\cos\lambda\,e_z+\sin\lambda\,e_y$, $|\lambda|\le\pi/12$. We can rotate $P,e$ together in the mirror, leaving the physical incidence fixed. All the estimates concern one physical solution at a time.

## The body and the cone

The solid is positive radial with $b e^{-2}\le a\le b e^2$, so it and its own exterior are path connected and its whole wall is a smooth embedded sphere bounding the solid on one side. At $v>0$,
$$
 \log\frac{a(u)}{a(Mu)}\ge 2v(1-v).
$$
The ratio is strictly greater than one at $v=1$ too for $\|h\|_\infty<1$. Thus the two walls meet only at the indicated circle, the common exterior is radial outside their maximum and is connected, and the two open differences are connected bands, each diffeomorphic to an open hemisphere times $(0,1)$ under strict ordering. The symmetric difference has volume at least
$$
 v_0=\frac{2\pi b^3 e^{-6}}3(e^{9/8}-1)
$$
by integrating the radius cubes on $1/4\le v\le3/4$ and its mirror. Here that half-band has area $\pi$. At $P$ the tangent equation is $t=x$ in the coordinates of the prompt. All the tested points over $t>0$ lie on the visible mirror outside the circle. Spherical graphs in this class obeying $\|h\|_\infty\le 1-\epsilon$ and $\|h\|_{C^r}\le H_r$ for each $r$ with fixed finite bounds form a compact set for smooth convergence, by diagonal Arzelà–Ascoli. Any further closed constraints preserve compactness. This specifies a possible budget before any iteration, not a claim that relevant shapes fit every choice of bounds.

Here the angle alone would give only a local sector. In fact for every $u_0>0$ the entire closed cylinder
$$
 P+(u_0+\sigma)e+V,\qquad |\sigma|\le u_0/200,\quad V\perp e,\quad |V|\le0.59u_0
$$
lies outside both solids. Indeed write $Y$ for this point, $r=|Y|$, $V=V_xe_x+V_\parallel(-\sin\lambda\,e_z+\cos\lambda\,e_y)$. We have $r\ge b\cos\lambda+0.995u_0$ and
$$
\begin{split}
 r\log(r/b)&\ge r-b\ge 0.995u_0\cos\lambda-|\sin\lambda||V_\parallel|,\\
 r\log(a(Y/r)/b)&\le (1+0.59/0.995)|V_x|.
\end{split}
$$
The second bound holds also for the reflection. The strict inequality
$0.59\sqrt{(1+0.59/0.995)^2+\sin^2(\pi/12)}<0.995\cos(\pi/12)$ proves the assertion.

## Complex radius

For $z=u_0+i\zeta$ with $|\zeta|\le u_0/\sqrt3$, put
$$
 Q=(P+ze-Y)\cdot(P+ze-Y)=(H+i\zeta)^2+\ell^2
$$
using a bilinear dot and the axial and orthogonal components $H,\ell$ (the latter a length) of $P+u_0 e-Y$, $Y$ any real point of the wall. The cylinder excludes $H=0,\ell\le|\zeta|$, so $Q$ avoids $(-\infty,0]$. Also
$$
 |Q|=\sqrt{H^2+(\ell-|\zeta|)^2}\sqrt{H^2+(\ell+|\zeta|)^2}\ \ge (u_0/200)^2.
$$
Indeed either $|H|>u_0/200$ or $\ell>0.59u_0$. For the principal $R=\sqrt Q$, $|\Im R|\le|\zeta|$ follows from $|Q|\le H^2+\ell^2+\zeta^2$. Moreover $|P+u_0e-Y|\le|R|+|\zeta|$ by taking real parts, so $|Y_x|\le (1+200/\sqrt3)|R|$.

Write $q=\partial_\nu U_A$ with $\nu$ pointing into the fluid. Extension by zero into the body has distributional Helmholtz source $q\,dS$ by Green's formula, so
$$
 U_A=p-\int_{\partial A}\frac{e^{iR}}{4\pi R}q(Y)\,dS_Y
$$
in the fluid with real distance $R$. Here and below we use the uniqueness of an entire outgoing homogeneous wave (Green flux and Rellich). The plane contributes zero to $\partial_x$. With the complex $R$ above the absolute derivative kernel is at most
$$
 (1+200/\sqrt3)\frac{e^{|\zeta|}}{4\pi}(|R|^{-2}+|R|^{-1}).
$$
Compact interior subsets allow holomorphic integration. Put $a_1(z)=\partial_x U_A(P+ze)$ using this continuation, and
$$
 f_e(z)=\tfrac12(\eta a_1(z)+\overline{\eta a_1(\bar z)}).
$$
This is holomorphic, with the required real values. With the right half-plane principal cube root and $\tau(w)=1/(D+w^{1/3})$, any $D>0$ works here. We fix $D=1/4$ for the initial graph experiment. Since $|\zeta|\le1/(2D)$, $u_0\ge\sqrt3|\tau|/2$, $|\tau|^{-1}\le D+|w|^{1/3}$ and $|1+w|\ge\max(1,|w|)$, we have
$$
 \left\|g_e=\frac{f_e(\tau(w))}{1+w}\right\|_\infty
 \le C_{\rm ker}\|q\|_{L^1},\quad
 C_{\rm ker}=(1+200/\sqrt3)\frac{e^{1/(2D)}}{4\pi}
 \left[\left(\frac{400(D+1)}{\sqrt3}\right)^2+\frac{400(D+1)}{\sqrt3}\right]. \tag{S}
$$
For a general transverse wall at this angle only the small-radius version is asserted. Uniform $C^2$ charts with a common housing free from other sheets give a cylinder of axial and radial sizes $u_0/200,0.59u_0$ as above for sufficiently small $u_0$, since even the worst tangent plane clearance divided by $u_0$ is at least
$(0.995\cos\lambda-0.59\sqrt{1+\sin^2\lambda})/\sqrt2>0$.
Then take $1/D$ smaller than that chart scale. Change the schedule explicitly if changing $D$. No critical angle for an oblique ray has been used.

## Flux bound with no inverse discretization

One explicit (large) choice uniform even at internal resonances is as follows. Put $R_0=b e^2+1$, $T=R_0+1$, choose radial $\chi=1$ below $R_0$, zero above $T$, with cubic $1-3s^2+2s^3$, $s=r-R_0$, in between. Set $V=U_A-p+\chi p$, so $(\Delta+1)V=F=(\Delta\chi)p+2\nabla\chi\cdot\nabla p$, $\|F\|_2\le(9+3/R_0)(4\pi(T^3-R_0^3)/3)^{1/2}$. Test with
$$
 \mathcal M V=X\cdot\nabla V+(1-i\max(|X|,T))V .
$$
The divergence of $2\Re(\overline{\mathcal M V}\nabla V)+X(|V|^2-|\nabla V|^2)$ equals $2\Re(\overline{\mathcal M V} F)$ plus $|\nabla V|^2+|V|^2$ inside $T$, and $|\nabla V-i\hat X V|^2$ outside. This follows by the product rule, integrating piecewise across the two spheres where the field and first derivatives are continuous. The flux at infinity vanishes since $\partial_r V-iV,\nabla_{\tan}V=O(r^{-2})$, $\Re(\bar V\partial_r V)=O(r^{-3})$. The inner flux density is $-(X\cdot\nu)|q|^2$. Bounding the forcing by $2(2T+1)\|F\|_2$ times the interior energy square root and completing the square gives
$$
 \int_{\partial A}(X\cdot\nu)|q|^2\le(2T+1)^2\|F\|_2^2,\qquad
 \|q\|_1\le (2T+1)\|F\|_2
 \left(\int_{S^2}a(1+|\nabla_{S^2}\log a|^2)\,d\omega\right)^{1/2}.
$$
The last formula uses $dS/(X\cdot\nu)=a(1+|\nabla\log a|^2)\,d\omega$. Only a first derivative bound enters the latter constant.

## Physical continuity and the nested quantifier

Here are the analytic facts about changing the solid used below. On any fixed smooth member cut the exterior at a larger fixed sphere. Impose the exact outgoing Dirichlet-to-Neumann condition on the scattered part there. The spherical harmonic multipliers of the condition are $K(h_l^{(1)})'(KR)/h_l^{(1)}(KR)$, well-defined by the Wronskian, with positive imaginary part and equal to $-(l+1)/R+O(1)$ at high angular order by the fixed-argument Hankel expansion. Thus the $H^1$ variational form on the truncated domain, constrained by zero inner trace, is coercive up to compact terms (compact volume and boundary $L^2$ embeddings). Its homogeneous kernel vanishes by the imaginary part, outgoing extension and continuation. Fredholm inversion therefore applies. Small smooth changes are pulled back by a smooth near-identity diffeomorphism, equal to the identity away from the wall, obtained in a tubular collar by extending the normal graph change with a cutoff. The forms then converge in norm, and the inverse persists by Neumann series. Interior and smooth-boundary elliptic regularity give smooth convergence on smaller charts after pullback, by bootstrapping the difference equation with coefficients converging at every order. The same argument gives smooth dependence to any fixed finite order in smooth parameters, and analytic dependence in analytic parameters with fixed smooth spatial charts and an analytic family of pullback coefficients. Observations on a fixed exterior compact set may use pullbacks equal to the identity there. This also gives uniform bounds at any fixed order over a compact family. These facts require no simplicity condition for a bounded complementary spectrum.

For $j=2^m(2r-1)$ use the prescribed ray $\lambda_m=\pi/[12(m+1)]$, endpoints $\tau(2j),\tau(2j+1)$. Suppose that in **one** such compact class the simultaneous sign requirements up to $N$ are met for unbounded $N$. Pass to a single smoothly convergent subsequence. At each fixed $j$ the product of the two readings is continuous, hence nonpositive in the limit. This still works with violations whose positive parts tend to zero for each fixed $j$. By the intermediate value theorem each such interval gives one real zero $\xi_j\in[2j,2j+1]$ in the half-plane variable of that ray. These intervals are disjoint.

For a bounded holomorphic function $g$ on the right half-plane and any finite selection of distinct real zeros $\xi>0$,
$$
 |g(w)|\le\|g\|_\infty\prod_{\xi}\left|\frac{w-\xi}{w+\xi}\right|.
$$
Map the half-plane to a disk. Each factor has modulus tending to one uniformly towards the disk boundary. Divide by the finite product, remove the singularities, use the maximum principle on concentric disks and pass to the limit. For any fixed $w$ in the half-plane,
$$
 1-\left|\frac{w-\xi}{w+\xi}\right|^2=\frac{4\xi\Re w}{|w+\xi|^2}.
$$
Thus divergence of $\sum 1/j$ for that ray forces vanishing identically. It diverges on each prescribed class at fixed $m$. At $w=1$ the factor is bounded by $j/(j+1)$. With $c\le |g(1)|$, $C\ge\|g\|_\infty$ and $c>0$, a successful set on this ray must satisfy $\sum\log(1+1/j)\le\log(C/c)$.

Consequently in the limit the actual real projection vanishes on every specified ray. For each sufficiently small fixed positive length it is real analytic in the mirror angle on a common open interval containing the angles and their interior limit. It vanishes on that interval by analytic uniqueness, giving a visible open patch. Apply mirror.md. Conversely any exact mirror match in this class satisfies all the rows using just itself. No sign gap at a row is propagated into the limit. A finite set of initial omissions changes nothing. Different shape budgets for different $N$, or successes on moving rows with no limit condition at fixed $j$, would not give this conclusion. In particular the separate finite blocks of FIX do not supply this hypothesis.
