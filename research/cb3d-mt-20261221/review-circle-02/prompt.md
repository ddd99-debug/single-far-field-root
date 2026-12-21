Run_id: 20261221T075442Z_6b4772c28fee. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$




**Infinite-order physical jet equality along a full closing circle.** Use the circle $\Gamma=\{x=0,z+iy=b e^{i\theta}\}$, and use arclength in the wall perpendicular to this circle. There exist $b,D>0$ as above such that, for every finite prefix length $J_{\rm pre}\ge0$, any sequence of directions from the displayed list (repetitions allowed) and any prescribed lower bounds for the successive indices, there is a **single** legal material $A$ with the following simultaneous properties.

* The symmetric difference with $MA$ has positive volume. The common exterior is connected. The complete walls intersect exactly on this circle, orthogonally, and are analytic off the circle. The room $MA\setminus\overline A$ is connected and its Dirichlet eigenvalue $1$ is isolated with multiplicity exactly two in the full real space.
* The true complex pressure $\partial_\nu U$ ($\nu$ into the fluid) vanishes on the entire circle, and its first transverse arclength derivative in the wall towards $x>0$ equals $e^{i\theta}$, $\theta$ measured from $e_z$ towards $e_y$. At **each point of the entire circle**, the complete jets of $U$ and $U\circ M$ agree to **all orders** from their fluid sides. Thus in particular $\partial_t^a\partial_s^b\partial_x\Re U(P)=0$ in the displayed Cartesian frame at all orders, with no phase adjustment.
* The schedule points are visible. At both endpoints $\partial_x U=0$ as a complex equality for every pair of the finite prefix and for one new pair in each successive prescribed direction. The additional indices are strictly increasing above the given lower bounds and the prefix, and may be taken so sparse that the sum of their negative powers is finite for every positive exponent. One may group finitely many at each step, in which case the order inside a group is immaterial for prescribing the directions.
* The full far fields are **unequal**. An independent exposed point of the reflected wall has true $|U|>1/2$.

This is a statement about the physical jet and exact sparse sampling construction. It does not assert a uniform Taylor growth rate, equality on a visible open patch, or a divergent zero sum. No general CB conclusion is claimed. The model scales to every prescribed wave number and incident direction.
. Proof:
# theorem thm:physical_complex_closed_seam_all_orders

## statement
Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$




**Infinite-order physical jet equality along a full closing circle.** Use the circle $\Gamma=\{x=0,z+iy=b e^{i\theta}\}$, and use arclength in the wall perpendicular to this circle. There exist $b,D>0$ as above such that, for every finite prefix length $J_{\rm pre}\ge0$, any sequence of directions from the displayed list (repetitions allowed) and any prescribed lower bounds for the successive indices, there is a **single** legal material $A$ with the following simultaneous properties.

* The symmetric difference with $MA$ has positive volume. The common exterior is connected. The complete walls intersect exactly on this circle, orthogonally, and are analytic off the circle. The room $MA\setminus\overline A$ is connected and its Dirichlet eigenvalue $1$ is isolated with multiplicity exactly two in the full real space.
* The true complex pressure $\partial_\nu U$ ($\nu$ into the fluid) vanishes on the entire circle, and its first transverse arclength derivative in the wall towards $x>0$ equals $e^{i\theta}$, $\theta$ measured from $e_z$ towards $e_y$. At **each point of the entire circle**, the complete jets of $U$ and $U\circ M$ agree to **all orders** from their fluid sides. Thus in particular $\partial_t^a\partial_s^b\partial_x\Re U(P)=0$ in the displayed Cartesian frame at all orders, with no phase adjustment.
* The schedule points are visible. At both endpoints $\partial_x U=0$ as a complex equality for every pair of the finite prefix and for one new pair in each successive prescribed direction. The additional indices are strictly increasing above the given lower bounds and the prefix, and may be taken so sparse that the sum of their negative powers is finite for every positive exponent. One may group finitely many at each step, in which case the order inside a group is immaterial for prescribing the directions.
* The full far fields are **unequal**. An independent exposed point of the reflected wall has true $|U|>1/2$.

This is a statement about the physical jet and exact sparse sampling construction. It does not assert a uniform Taylor growth rate, equality on a visible open patch, or a divergent zero sum. No general CB conclusion is claimed. The model scales to every prescribed wave number and incident direction.

## proof

All proofs below concern real physical shape variables. The notation in the preliminary chapters is local to each chapter. Only the finite geometry, exact central doublet, attainable auxiliary columns, separated-support and thickening arguments are needed from the preliminary chapters. The early radial shape check is not used as the final receiver. In the Airy chapters $N$ denotes the top transverse pressure derivative, regardless of the number of sampled pairs. The pressure $P(U)$ in (AR6) belongs to the comparison field, and the true pressure will be matched to it through the specified finite order. There is no assertion that the comparison field is globally physical.

**mirror.md**


# A fixed real observation of the true exterior total

Take coordinates in which $p=e^{iKz}$ with $K>0$, $M(x,y,z)=(-x,y,z)$, $B=MA$. Use the exact hypotheses of the statement, the actual total $U_A$ throughout $G_A$, and one fixed scalar $|\eta|=1$. Write $E$ for the unbounded component of $G_A\cap G_B$. Reflection preserves this component, since it permutes the components, preserves boundedness and fixes the unique unbounded end. It preserves the incidence, the whole physical boundary condition, the operator and the outgoing condition. Exterior uniqueness gives $U_B(X)=U_A(MX)$ on $G_B$ and $F_B(\omega)=F_A(M\omega)$ in FF4.

On $E$ put $W=U_A-U_B$. It is homogeneous and outgoing. On every nonempty relatively open mirror patch in $E$, $W=0$ and $\partial_x W=2\partial_xU_A$. If
$$
 L_A=\Re(\eta\,\partial_xU_A)=0
$$
there, then $\Re(\eta W)$ has zero Cauchy data there. Tangential differentiation and $\partial_x^2=-K^2-\partial_y^2-\partial_z^2$ on solutions give zero full jet, hence vanishing on connected $E$ by interior analyticity. Thus $\eta W$ is purely imaginary on the whole exterior of a large ball. On every enclosing sphere its flux $\Im\int\overline W\partial_r W$ is zero. In the outgoing expansion this flux tends to $K\|F_A-F_B\|_2^2/(16\pi^2)$, by Sommerfeld and FF4. Consequently $F_A=F_B$ on the whole sphere by continuity. Conversely that equality implies $W=0$ near infinity by Rellich and throughout $E$ by continuation, so $L_A=0$ for every constant phase on every such patch. One can also see the last implication from the spherical harmonic coefficients in the exterior of a large ball: outgoing coefficients are multiples of $h_l^{(1)}(Kr)$ and their leading far-field factors are nonzero.

If $|A\triangle MA|>0$, one successful patch therefore yields a counterexample. No symmetry in $y$ is needed. Only with an extra suitable symmetry (in particular $JA=A$ for $J(x,y,z)=(x,-y,z)$) does $MA=MJA$ give a half turn. The same argument on a hidden disk stops at the real projection in its own connected component. There is no outgoing end there. The comparisons use neither the envelope solution nor a mixed half-space solution with Neumann data stipulated on the test plane. The latter would give a spurious success identically.

At a transverse exposed intersection, continuity from $E$ gives one common gradient. The whole-wall zero of each smooth total makes this gradient orthogonal to both tangent planes, hence zero. Both real components of the physical pressure there must vanish. Taking a phase to kill its real component alone does not rectify a nonzero pressure. At a nonempty open subdomain of either own fluid the two quadratures of the true total are real-linearly independent. A nonzero real combination otherwise vanishes throughout the own exterior by continuation. This is impossible on a ray to infinity parallel to the incident direction, since the corresponding sinusoid of amplitude greater than zero cannot be $O(r^{-1})$.

For physical $k,d$ put $s=K/k$, choose $P\in SO(3)$ with $Pe_z=d$, and use $sP A,sP B$. Composition with $P^\top X/s$ gives the actual fields, still with unit incident coefficient. Substitution in FF4 gives $s F(P^\top\omega)$. The projected derivative in direction $Pe_x$ acquires factor $s^{-1}$. All smoothness, connectivity, visibility, and inequalities of positive volume difference persist.


**sector.md**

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

Consequently in the limit the actual real projection vanishes on every specified ray. For each sufficiently small fixed positive length it is real analytic in the mirror angle on a common open interval containing the angles and their interior limit. It vanishes on that interval by analytic uniqueness, giving a visible open patch. Apply mirror.md. Conversely any exact mirror match in this class satisfies all the rows using just itself. No sign gap at a row is propagated into the limit. A finite set of initial omissions changes nothing. Different shape budgets for different $N$, or successes on moving rows with no limit condition at fixed $j$, would not give this conclusion.



**illumination.md**


# Finite simultaneous control by reflecting plates and a single plane

This auxiliary construction is for a *finite start* of the induction. The only incident field on any actual material is $p=e^{iz}$. The plane superpositions below describe a limit on a fixed compact set. They are never used as incident data on a final body. The limiting ideal plates will be thickened and joined at fixed positive dimensions before any infinite iteration. The starting idea of focusing with a single tilted disk came from the spectrum subproblem. Here we use weak demodulation to treat a finite array, including all multiple scattering. We work with $K=1$, $d=e_z$, $M(x,y,z)=(-x,y,z)$ and fix a point $P$ on the mirror.

## Finite controls needed

Take a fixed smooth compact receiver solid $C$ with connected exterior and closed boundary. Allow $C$ to depend smoothly on parameters in a sufficiently small closed box by smooth diffeomorphisms supported in a fixed ball. The field to be observed is the total field of this receiver inside a second fixed ball, with both balls initially far from the plates. We want to set, jointly,

* any finite jet of its complex physical pressure at $P\in\partial C$ in surface coordinates (the receiver chart there is fixed),
* finitely many values of $\partial_x U$ at distinct fixed fluid points, and optionally finitely many pressure jets at other distinct fixed wall points.

The plane responses of the central receiver alone for illuminations $e^{i\ell\cdot (X-P)}$ span this complex coordinate space even when $\ell$ ranges only over an open cap. Here jet coordinates are derivatives of the scalar normal trace in two wall coordinates, with no repetitions. We give details to avoid a spectral assumption on $C$. A complex annihilator gives a wall distribution $T$ and first derivatives of point masses $D$ at the exterior observation points (signed so that pairing with a field gives the claimed functional). Let $Z$ be outgoing with $(\Delta+1) Z=-D$ and exterior Dirichlet trace $T$. This is the free convolution $\Phi*D$, $\Phi=e^{i|X|}/(4\pi |X|)$, plus the solution for the residual Dirichlet trace. For smooth data, Green's formula and the scattered plane give
$$
 F_Z(-\ell)=\langle T,\partial_\nu U_\ell\rangle+\langle D,U_\ell\rangle
$$
for incidence $e^{i\ell\cdot X}$, where $\nu$ points from the solid into the fluid and the products are bilinear. Indeed the far field due to a homogeneous exterior solution with boundary data $T$ is $\int(T\partial_\nu p_\ell-p_\ell\partial_\nu Z)$, and the outgoing correction to $p_\ell$ removes the second term. For a dipole source, applying the exterior Green formula to that correction gives the additional evaluation of the scattered part, with the same sign as the free dipole term. Translation of the incident phase only multiplies each column by a nonzero factor.

For clarity about distributional data, one may construct the homogeneous solution by transposition. For a test function $f$ smooth with bounded support up to the wall, solve $-(\Delta+1)Y_f=f$, zero wall and outgoing. The cut-ball variational construction in sector.md and local elliptic estimates bound every fixed wall derivative of $\partial_\nu Y_f$ by finitely many norms of $f$. Define the solution paired with $f$ by $\langle T,\partial_\nu Y_f\rangle$. For smooth $T$ this is exactly Green's formula. Smooth approximations converging to $T$ in a sufficiently negative Sobolev space therefore give distributional convergence up to the boundary, smooth interior convergence by elliptic estimates, and convergence of outgoing fields off an enclosing sphere by the exterior representation. If the resulting homogeneous solution is zero in the open fluid, then $T=0$. In fact for any smooth wall test $g$ construct a smooth compactly supported $Y$ in the closed fluid with zero trace, normal derivative $g$, and $(\Delta+1)Y$ flat on the wall. The normal Taylor coefficients follow successively from the equation, and Borel extension with a collar cutoff realizes them. Its forcing is approximable in every finite smooth norm by tests supported in the open fluid, simply cutting it off in a shrinking collar. Hence $\langle T,g\rangle=0$. This argument suffices also with the smooth trace of $\Phi*D$ subtracted.

A zero pairing on a cap gives zero far field by real analyticity, then zero field off the observation points by Rellich and continuation. The distinct dipole singularities cannot be removable unless every coefficient vanishes. Now $T=0$ as just proved. This proves the span assertion, with complex coefficients. The same proof permits value observations with independent monopole coefficients. All the smooth receiver responses vary smoothly in the parameters near the reference solid.

## A planar estimate with its proof

Use a planar ellipse of the form $c+l\mathcal E$, with $l=\sqrt{L}$ large, and $\mathcal E$ a fixed bounded open ellipse in a two-plane. Translation identifies the plane with $\mathbb R^2$. The single-layer trace is convolution with the restriction of $\Phi$ and has Fourier multiplier
$$
 \sigma(\xi)=\frac{i}{2\sqrt{1-|\xi|^2}},\qquad
 \sqrt{1-|\xi|^2}=i\sqrt{|\xi|^2-1}\quad(|\xi|>1).
$$
Indeed damping by replacing 1 by $1+i\epsilon$ in the wave number, the Fourier transform in the plane reduces the equation for the fundamental solution to a one-dimensional ODE with derivative jump $-1$ and decaying branches. The limit follows by local integrability of the square-root singularity and rapid decay of the test transforms. Use the unitary Fourier transform for Plancherel, with phase $-i \xi\cdot X$.

Use the closure of test densities compactly supported in the open ellipse, with energy norm squared
$$
 \|b\|_{\mathcal S}^2=\int |\sigma|\,|\widehat b|^2.
$$
It controls the ambient $H^{-1/2}$ norm with an absolute constant. For any fixed finite ellipse it is equivalent to that norm on the closure: at bounded frequencies the Fourier transform is controlled by testing against a smooth cutoff times an exponential over the support, and at high frequencies the weights are comparable. The form with multiplier $\sigma$ has real part after rotation by $e^{-i\pi/4}$ equal to the squared norm divided by $\sqrt2$. Thus the single-layer trace equation $S b=-f$ is invertible in this space by Lax–Milgram. Its field is the outgoing potential with density $b$ and trace $-f$ on the ellipse. To see the field interpretation, the sheet distribution is locally $H^{-1}$ by the trace inequality. Convolution gives a locally $H^1$ field by elliptic regularity (equivalently subtract the Yukawa kernel to bound the local singular part), and smooth density approximation gives the trace form above. There is no boundary condition beyond the rim. For a fixed smooth density or distribution in this space the field is outgoing by the free-space formula outside a large ball. For the variational interpretation at a rim, see the thickening argument below.

Let the prescribed incoming trace on the plate be
$$
 f(c+lZ)=e^{il\beta\cdot Z}a_l(Z),\qquad |\beta|\le1,
$$
where $\beta$ is tangential, and $a_l$ belongs to a precompact smooth family on a fixed neighborhood of $\overline{\mathcal E}$. A smoothly extended and cut-off test has ambient $H^1$ norm at most $C l$, so $\|b\|_{\mathcal S}\le C l$. For each fixed $|\gamma|<1$ in the plane and smooth test $B$ on a neighborhood of that ellipse, as $l\to\infty$,
$$
 l^{-2}\left\langle b(c+Y), e^{-i\gamma\cdot Y}B(Y/l)\right\rangle
 =-\mathbf1_{\gamma=\beta}\,\sigma(\gamma)^{-1}
   \int_{\mathcal E} a_l(Z)B(Z)\,dZ+o(1).                      \tag{I1}
$$
The error is uniform for precompact smooth families of amplitudes and tests. We use a bilinear pairing with the displayed negative exponential.

Here are the details. For a fixed ambient smooth compactly supported $B$, the left-hand side is bounded in absolute value in the limit by $C\|B\|_2$, since $l^{-1}$ times the $H^1$ norm of its modulated rescaling approaches $(1+|\gamma|^2)^{1/2}\|B\|_2$. It is also bounded uniformly by $C\|B\|_{H^1}$. Every distributional limit is thus $L^2$ supported on the closed ellipse, with no rim mass. For $B$ supported strictly inside, test the equation with this modulated function and replace the multiplier of the density by $\sigma(\gamma)$. The error is at most $\|b\|_{\mathcal S}/l$ times
$$
 \left(\int_{\mathbb R^2}
 \frac{|\sigma(\gamma+\xi/l)-\sigma(\gamma)|^2}{|\sigma(\gamma+\xi/l)|}
 |\widehat{\overline B}(\xi)|^2\,d\xi\right)^{1/2}.
$$
This tends to zero. Near $\gamma$ use smoothness and dominated convergence. Outside a fixed smaller neighborhood, bound the quotient by $2|\sigma|+2|\sigma(\gamma)|^2/|\sigma|$, rescale, and use rapid decay against the locally integrable singularity and at most linear growth at infinity. The incoming term tends to zero for $\beta\ne\gamma$ by integration by parts, and otherwise gives the displayed integral. Density and the lack of rim mass prove (I1). Precompactness proves the uniform version by subsequences. The argument also applies to finite sums of the indicated carriers. It requires nongrazing for the tested outgoing direction only.

## Arrangement and two transfers

Choose finitely many distinct $\omega_j$ in an open cap inside $\{\omega_x>0\}$, and write $\ell_j=-\omega_j$, $n_j=(d+\omega_j)/|d+\omega_j|$, $\mu_j=n_j\cdot d=n_j\cdot\omega_j>0$. With scalar controls $\delta_j$ in fixed bounded intervals, take
$$
 c_j=P+(L+\delta_j)\omega_j,\qquad
 \mathcal E_j=\{Z\perp n_j:|\Pi_{\omega_j^\perp}Z|^2<2\alpha_j\},\qquad
 0<\alpha_j\le\pi .
$$
All plates have the same scale $l=\sqrt L$. Use the generic conditions below. At plate $j$ allow outgoing unit directions
$$
 b_{j0}=-\omega_j,\qquad b_{jk}=(\omega_k-\omega_j)/|\omega_k-\omega_j|,\quad k\ne j,\ k\ne0 .
$$
All are nongrazing. The tangent projection of any $b_{jk}$, $k\ne0$, differs from the tangent projection of $d$. The tangent projection of any $b_{jk}$ (including $k=0$) differs from that of any incoming $-b_{ji}$, $i\ne0,j$. These conditions hold on an open dense set of the finite tuples. For fixed $\omega_j$, varying a different direction varies the chord direction over an open part of the sphere, and equality of projections to a fixed plane has at most two preimages on the sphere. For the return $k=i$ the excluded equality requires the chord normal to the plane. These are proper closed exceptional sets away from collisions. The conditions are compatible with arbitrarily small perturbations of any prescribed finite list, including repetitions. We can also require that the direction from plate $i$ to the mirror of the center of plate $j$ in scaled coordinates,
$$
 \frac{M\omega_j-\omega_i}{|M\omega_j-\omega_i|},
$$
be nongrazing and have different tangential projection from $d$ at $i$. For $i=j$ this direction is $-e_x$ and is nongrazing. The possible equal projection would require $\omega_j=e_x$ or $d=-e_x$, both avoided. For different indices the same varying-direction argument applies.

Use the maximum of $l^{-1}\|b_j\|_{\mathcal S}$ as the array norm. A density bounded in this norm sends to another plate an incident wave of the form used in (I1), with carrier the tangential projection of the chord direction **at the receiving plate**. Its envelope is uniformly bounded with all derivatives on a fixed larger ellipse. Indeed, with $\Delta=\omega_k-\omega_j$, $b=\Delta/|\Delta|$ and $Z,W$ in fixed bounded sets, expand the distance as
$$
 |c_k+lZ-c_j-lW|
  =L|\Delta|+l b\cdot(Z-W)+ b\cdot(\delta_k\omega_k-\delta_j\omega_j)
  +\frac{|\Pi_{b^\perp}(Z-W)|^2}{2|\Delta|}+O(l^{-1}).
$$
All fixed-order derivatives in $Z,W,\delta$ obey that remainder on bounded sets. Thus after factoring the receiving carrier, the pairing defining the envelope has exactly the test form in (I1), including the normalization $L^{-1}=l^{-2}$, with smooth bounded test factors; the ambient $H^1$ test estimate is enough for boundedness. The same holds for a compact receiver with carrier $e^{-i\omega_j\cdot (X-P)}$ and no spatial rescaling of $X$. Here the quadratic term uses just $W$. All finite derivatives in the observation variables are controlled.

Let $T$ be the operator sending the array of densities to the array of responses to the other plates, using the inverse isolated equations with the negative incident sign. It is bounded independently of $L$. Moreover $\|T^2\|\to0$. Indeed the intermediate density is driven by a finite sum of chord carriers with precompact envelopes. By (I1) its contribution to the next incident trace has envelope tending to zero in any fixed smooth norm, since every incoming-outgoing pairing at the intermediate plate has different tangential projections. The conclusion is uniform under a bounded sequence of starting densities, by the derivative bounds just proved and compactness. Applying the inverse once more proves the claim. Hence $I-T$ has uniformly bounded inverse for large $L$ by $(I+T)(I-T^2)^{-1}$.

Let $a$ denote the isolated responses to $p$. Then $Ta=o(1)$ in array norm by the unequal projections of $d$ and the interplate directions. The exact array response to $p$ differs from $a$ by $o(1)$. All these estimates, including the $o(1)$ assertions about $T^2$ and $Ta$, hold with one parameter derivative in $\delta$. Indeed differentiated interplate kernels have the same carriers and bounded smooth amplitudes because only the $O(1)$ shifts are differentiated; the isolated inverse on the translated reference plane is independent of the shifts. Apply (I1) separately to each differentiated term. These arguments prove array inversion, without neglecting the return to an earlier plate.

## Exact feedback with the receiver

On fixed observation balls, the contribution of isolated plate $j$ is, with all fixed smooth norms and one shift derivative,
$$
 e^{id\cdot P+i(L+\delta_j)(1+d\cdot\omega_j)}
       (e^{i\alpha_j}-1)e^{-i\omega_j\cdot(X-P)}+o(1).             \tag{I2}
$$
Indeed the test direction at the plate is now $-\omega_j$, with the same tangent projection as $d$. The factor in (I1) is $-\sigma^{-1}=2i\mu_j$. Projection of the ellipse to the perpendicular disk has area Jacobian $\mu_j$. The remaining integral including the outgoing normalization is
$$
 \frac{2i\mu_j}{4\pi\mu_j}\int_{|Y|^2<2\alpha_j}
        e^{i|Y|^2/2}\,dY=e^{i\alpha_j}-1.
$$
In particular the shift derivative of its coefficient is that coefficient times $i(1+d\cdot\omega_j)$. The sign corresponds to sound-soft reflection.

An array of bounded norm sends a bounded smooth incident field into the central ball. The central receiver sends its response back with array norm $O(L^{-1})$. In fact its outgoing scattered field and first derivatives on the distant plates have pointwise size $O(L^{-1})$ times the norm of the incoming field on a fixed larger ball by the bounded-domain inverse and Green representation on a surrounding sphere. Testing the smoothly cut-off incoming trace on each plate costs only $O(l/L)$ in $H^1$. These estimates include first shape or shift derivatives, by the smooth inverse for the central solid and the uniform kernel bounds. Consequently the array equation with this feedback is a norm-small perturbation of $I-T$ and remains uniformly invertible. The feedback from the direct receiver response to $p$ has the same order. Its total density array still differs from $a$ by $o(1)$, including one parameter derivative. By construction the superposed field is a genuine outgoing correction with zero trace on the receiver and the plates. These calculations also show the central incident field is $p$ plus the sum in (I2) up to $o(1)$, with the same convergence of all the finite central observations, after the response of the central solid is taken. At the mirror of a plate center the true total has modulus $1+o(1)$: the receiver contribution is $O(L^{-1})$, the isolated array contributions are $o(1)$ by the additional generic direction conditions in (I1), and the error in array norm is $o(1)$. This is a separate test of the field, far from the illuminated receiver.

## Choosing the finite controls

Select a complex basis of the target columns in the open illumination cap by the span argument. First allow repeated directions in the **algebraic** superposition. Express the desired target minus the direct response to $p$ in this basis. Split each coefficient into a finite sum of complex numbers of modulus at most two and nonzero, and add cancelling pairs in both real and imaginary directions. Each number is the coefficient in (I2) for some $0<\alpha_j\le\pi$ and some shift modulo $2\pi/(1+d\cdot\omega_j)$. The phase derivatives of two such cancelling groups per direction give full real rank. This algebraic control does not require bounding the number of plates uniformly for all possible targets. Now perturb directions to meet all the generic conditions. Keep the phase at the center of each control interval equal to its previous value by a bounded choice of the central shift depending on $L$, using the new period. In relative shift variables the limiting finite-dimensional system is a small $C^1$ perturbation of the full-rank system. For any sufficiently large fixed $L$ the true receiver and plate system has the same property by (I2) and feedback. One may append independent real equations on the central geometry whose Jacobian in central shape parameters is invertible in the limit, provided their values and first derivatives converge there and they have zero limiting derivative in the shifts. The block derivative is triangular, with no restriction on the feedback of the central shape into the field observations.

In this and subsequent uses, finite-dimensional persistence at an invertible zero follows as follows. Fix an invertible square minor $J$, fixing other parameters at their reference values. On a sufficiently small closed ball around the zero the derivative multiplied by $J^{-1}$ differs from the identity by at most $1/4$. Under sufficiently small $C^1$ perturbations the difference is at most $1/2$ and the new center defect multiplied by $J^{-1}$ is less than half the radius. Subtracting the preconditioned map from the identity gives a self-map contraction with a regular zero. Thus all the nonzero small tolerances above can be chosen *before* choosing a final positive thickness. This argument is for a fixed finite system only.


**receiver.md**

# A right-angle receiver, the complete eigenspace and a physical finite start

We keep $M(x,y,z)=(-x,y,z)$ and $p=e^{iz}$ with $\eta=1$. Here $b$ will be chosen once by a spectral scaling. The new schedule will use $P=(0,0,b)$, $e_s=e_y$, $e_t=e_z$ and a fixed sufficiently large $D$. This separate test is not the $b=4$ computation.

## The central receiver

Start with a unit crossing circle and a positive radial graph $r=\exp(v+v^2 h(v))$, $v=u_x$, with $\|h\|_\infty<1$ and with $r=(1-v)^{-1}$ near zero. This is possible by cutting off the smooth remainder $[-\log(1-v)-v]/v^2$ there. Thus near the seam $r-X_x=1$, a paraboloid. Arbitrary small smooth axial perturbations of the protruding positive side away from the seam are allowed. Write $C$ for this receiver, $Q=MC\setminus\overline C$ for the negative-side room. The room is connected, Lipschitz with a transverse right-angle rim, and has smooth wall elsewhere, including its two axis poles. See sector.md for the elementary ordering argument. On a true mirror match $U_C|_Q$ would vanish at its whole boundary: the inner face has the original condition and the outer face is adjacent to the connected common exterior. It belongs to $H^1_0(Q)$ by the trace theorem. Its two real components are linearly independent by mirror.md, so a double or higher Dirichlet eigenvalue at one is necessary. The same argument applies after the positive-side additions below since the common exterior remains connected.

There is a choice of the axial shape for which the first eigenvalue in azimuth $m=1$ (angle around the $x$ axis) has real multiplicity exactly two in the **full** room, separated from every other eigenvalue. Indeed in the meridian the form for $m\ge0$ has weight $\rho=(y^2+z^2)^{1/2}$ and potential $m^2/\rho^2$. Take the actual Fourier subspaces in $H^1_0(Q)$, including regularity at the axis. For $m\ge1$ the form domains for their radial factors agree: finite angular energy permits cutting off near $\rho=0$ at vanishing cost by the bound on $\int |f|^2/\rho$. Interior smooth functions away from that axis are a common core. Their ground levels increase strictly with $m\ge1$, since $\rho$ is bounded above. The meridian ground state is simple and positive there. Taking absolute value preserves its Rayleigh quotient, and the interior strong maximum principle gives strict positivity on the connected open meridian. A real ground state changing sign is therefore impossible, giving simplicity by orthogonality. Only $m=0$ can coincide.

Here is a way to remove even a multiple accidental coincidence with $m=0$. Use an outward axial bump on the outer cap of the room near its axis pole (induced from the protruding part of $C$). Let its speed there be $\chi(\rho/\delta)$ for a fixed smooth nonnegative cutoff, constant one near zero and supported below one. The first variation matrix on a normalized real eigenspace is
$$
 -\int h_{\rm out}\,\partial_n \phi_i\,\partial_n\phi_j\,dS .
$$
For use also below, this formula follows by pulling the Dirichlet energy and mass forms back under the moving diffeomorphism. Their difference at the eigenvalue differentiates to the integral of
$$
 (\operatorname{div}X)(\nabla\phi_i\cdot\nabla\phi_j-\lambda\phi_i\phi_j)
 -\nabla\phi_i\cdot(DX+DX^\top)\nabla\phi_j .
$$
Integrating the divergence of $X(\nabla\phi_i\cdot\nabla\phi_j-\lambda\phi_i\phi_j)
 -(X\cdot\nabla\phi_i)\nabla\phi_j-(X\cdot\nabla\phi_j)\nabla\phi_i$ gives the formula, as the motion is supported off the rim. A separated cluster is followed by the finite-rank contour projection of the pulled-back Dirichlet resolvent, smooth by inversion of the coercive shifted form and its resolvent on a fixed contour. Project the initial real basis and orthonormalize with the varying mass Gram matrix. On this space the derivative of the energy matrix is exactly the preceding form difference by differentiating the normalization. This proves the splitting formula (the eigenvalue slopes are the eigenvalues of the derivative matrix by the finite matrix norm estimate).

For $m=0$ the wall derivatives are constant plus $O(\rho^2)$ at the pole by smoothness and axial symmetry. Thus at most one magnitude of the negative bump matrix is of order $\delta^2$, all others are $O(\delta^6)$ by restricting to the kernel of evaluation of that constant. If the evaluation is nonzero, the largest magnitude is bounded above and below by positive multiples of $\delta^2$, by testing any eigenvector with nonzero value of that functional. For $m=1$ the normal slope has the nonzero leading form $a\rho\cos\phi$ or $a\rho\sin\phi$ at the pole. To justify nonvanishing, divide the positive meridian factor by $\rho$ and use
$$
 (\partial_x^2+\partial_\rho^2+3\rho^{-1}\partial_\rho+\lambda)(f/\rho)=0.
$$
The quotient is smooth even in $\rho$ up to this wall in the five-dimensional rotational lift. This follows by taking a smooth extension near the pole and projecting to angular order one, then Taylor expanding in $y,z$ to arbitrary order: only $\rho$ times even powers remain, with smooth remainders at every fixed derivative order. The meridian wall is a smooth graph in $\rho^2$ at the pole. The quotient is positive inside off axis, hence strictly positive inside also on axis by the strong minimum principle for a nonnegative superharmonic solution. Its outward derivative at the pole is nonzero by the interior-ball Hopf lemma. Consequently the common $m=1$ variation has magnitude comparable with $\delta^4$. Choose $\delta$ small and then a small nonzero bump magnitude. This separates $m=0$ without splitting the two angular partners. Scaling all lengths by $b=\sqrt{\lambda_1}$, where $\lambda_1$ is the selected post-bump $m=1$ level, puts that level exactly at one. We now fix the circle, point and axes.

There are three further real shape parameters on the protruding face, off the rim, giving a nonsingular derivative onto the three independent entries of the symmetric $2$ by $2$ matrix minus the identity. Take bumps close to points of a common nonpolar latitude with azimuths $0,\pi/4,\pi/2$, where the meridian normal derivative is nonzero by Hopf's lemma. The outer products of $(\cos\phi,\sin\phi)$ span the symmetric matrices for these angles. The same holds for the integrals of sufficiently concentrated smooth bumps. Reserve a separate attachment disk. This sets up full spectral control including splitting. Neither an isolated pair of trial vectors nor a Rayleigh approximation substitutes for the contour projection.

## Legal thickening and simultaneous calibration

Choose $D$ once, large enough for the common tilted-ray cylinder and for all measurements to remain in a protected chart outside the receiver; here $D$ is independent of the positions of the distant plates. Choose a finite prefix of the specified sample pairs. Calibrate, for example, both components of $\partial_x U$ at every minus endpoint in that prefix, setting them to zero. We can also require any fixed finite list of the *other* real readings at distinct fixed points. The requisite independence is proved in illumination.md. Prescribe the following complex jet in physical orthonormal coordinates on the tangent plane of the receiver:
$$
 N=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2,\qquad s=y,\qquad
 q(0)=0,\quad \partial_u q(0)=1+i,\quad \partial_s q(0)=0.          \tag{R1}
$$
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. The local comparison and its finite-order prescription are specified in the Airy chapters below. The preliminary data here illustrate the finite receiver mechanism only. Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

Take the finitely many plates at sufficiently large **fixed** $L$. The positive-side plates lie strictly on $x>0$ and outside the receiver. Join them to the positive protruding face by a finite smooth embedded tree of thin solid tubes there, avoiding the measurement chart, the three control patches at the initial design, and the opposite solid. For example take one trunk exiting from the positive $x$ pole and branches ending at interior points of the plate faces away from their centers. The ray out from the pole has space to turn before reaching any plate. The complement of finitely many disjoint flat disks in that half-space outside a large ball is path connected by detours around the rims, and the finitely many arcs can be separated by small perturbations. Use new attachment points at distinct regular disks of the trunk or replace branch nodes by small rounded hubs. Smoothly thicken each ellipse and round the joins in shrinking neighborhoods. The thickening can be nested between its closed plate and an arbitrarily small neighborhood, by using a smooth rounded slab that contains the plate and smoothing tube unions outwards. The material then contains the receiver. Each tube attaches two different ball-like pieces along end disks. Iterating along a tree leaves a smooth ball-like material with connected boundary. Reflect this entire construction to get the other solid. At the positive additions the original positive-side ordering is preserved. The common exterior is connected: the initial radial union is ball-like with a Lipschitz edge, and the new disjoint trees attach to it only by disks, so the boundary of the union remains one embedded topological sphere with a collar on each side. Equivalently one can reroute exterior paths around each attached ball-like piece along that part of its outer collar separate from the original wall. Likewise the room acquires connected negative-side appendages through attachments on its outer face. There is no hidden component. Smooth small control motions are realized by ambient diffeomorphisms, translating each plate in its own neighborhood, supported in the positive half-space away from the rim and from the reflected solid, and separately moving the receiver patches. At fixed $L$ these maps may be chosen independent of thickness. They transport the rounded connections too.

We detail the positive-width perturbation, as convergence of isolated incident fields would not imply persistence of a zero. For the true exterior, extend totals by zero in the solid inside a large fixed enclosing sphere. The energy spaces are closed subspaces of $H^1$ of that ball with zero value in the solid, using the outgoing boundary form and incoming forcing on the enclosing sphere. At zero width use zero value in the receiver and zero trace on each open plate. The spaces converge in the following sense. A weak limit of admissible functions has those properties by continuity of the trace on fixed interior pieces of the plates and by the receiver constraint. Conversely any member of the limiting space admits strong approximations vanishing in neighborhoods of the plates, solid and arcs. First truncate real and imaginary parts at large levels. Each finite smooth arc and rim has zero $H^1$ capacity, as one sees by a radial logarithmic cutoff between distances $\epsilon^2$ and $\epsilon$ with squared gradient integral $O(1/|\log\epsilon|)$ along the arc and vanishing cost at the ends. Products of finitely many such cutoffs applied to bounded $H^1$ functions therefore suffice at the rims and connecting tree. Off these sets one can cut off near the flat faces on each side and near the receiver using the zero traces. In a normal interval of length $\delta$, the cost $\delta^{-2}\int_0^\delta |v|^2$ is bounded by the integral of $|\partial_n v|^2$ there by the fundamental theorem of calculus. This tends to zero in the integrated charts. Diagonal approximation proves the claim.

The limiting exterior problem has trivial homogeneous kernel: the outgoing sphere form forces zero exterior as in sector.md, and the complement of the receiver and the disjoint finite disks is connected. The solution from the plate potentials solves this limiting variational equation since it has the zero traces and satisfies the equation off the plates, and the preceding strong approximation suffices for testing. The truncated forms are bounded and coercive modulo compact volume and sphere trace terms uniformly. A failure of uniform invertibility would yield unit vectors with form residual tending to zero on their respective spaces. Test their weak limit against the strong approximations to get a homogeneous limiting solution. Compactness makes the lower-order terms tend to zero, contradicting coercivity. Existence at each scale follows from the same Fredholm argument. Solutions converge strongly: test the equations with the difference of the solutions and a strong recovery sequence for their weak limit, then use the coercive bound and compactness. In particular the compact receiver observations converge with every fixed derivative in the unchanged chart by local boundary regularity.

For the room, extend Dirichlet functions by zero in the enclosing ball. A weak $H^1_0$ limit is supported on the closed original room up to a volume-zero set (finite plates and tubes reduced to arcs). Hence it belongs to the original $H^1_0(Q)$ by the Lipschitz boundary. Every test compactly supported in $Q$ is eventually admissible. The resolvents of $-\Delta+1$ with zero extension therefore converge in operator norm on the fixed ball's $L^2$ space. Indeed any weakly converging bounded sequence of right sides has solutions bounded in $H^1_0$, each subsequential limit is identified by testing on compactly supported functions, and the convergence in $L^2$ is strong. Compactness of the limiting resolvent proves norm convergence by contradiction on arbitrary varying unit inputs. Contour projection at $1/2$ in this resolvent gives exactly two modes in a fixed isolating window, with the rest separated.

Both convergence assertions hold in $C^1$ in the finite controls. Pull the equations back using the width-independent diffeomorphisms just described, reflected when acting on the room, to keep the varying space independent of the controls at each width. The forms and mass weights have bounded continuous derivatives converging with the parameters. For the exterior, along any sequence of parameters tending to a limit, strong convergence of the undifferentiated solutions gives convergence of the differentiated right sides as bounded functionals on the fixed ambient space (differentiate the pulled-back forms and forcing). The same uniform inverse and recovery proof gives strong convergence of the derivatives. The argument on an unchanged chart gives convergence of all needed observation derivatives. For the room, use the shifted coercive forms. Their solutions converge also strongly in $H^1_0$ by the energy identity even for weakly converging bounded $L^2$ inputs. Thus form-derivative times solution converges in the dual. The extra differentiated mass term on the input converges in the dual by compactness of the $L^2$ to $H^{-1}$ inclusion. This proves the corresponding operator norm convergence for the resolvent derivatives, hence $C^1$ convergence of the spectral matrices by the fixed contour and mass-normalized frames. Equivalently use the matrix of the inverse shifted operator in those frames with target $\tfrac12 I$, inverting its two-dimensional restriction to recover the energy matrix. The compact parameter sequence arguments give uniform convergence on small closed boxes. These assertions require no variational claim that the original room's fields converge to the *physical* solution there.

It follows by finite-dimensional persistence in illumination.md that the spectral and field conditions can be imposed together at a fixed positive width. Subsequent small smooth changes of the whole material retain a regular finite calibration by the same argument. The mirror of a point of the cap around a plate center belongs to the own exterior and lies on the reflected wall exposed to the common exterior. At the chosen large $L$ above, before thickening, the total has modulus greater than $3/4$ at such a reflected center, uniformly on the control box. The positive-thickness value at a corresponding exposed reflected wall point stays greater than $2/3$ for small thickness by uniform interior convergence and the clearance at the center on this side. Thus the finite system passes (R1) and the spectral test simultaneously, and a separate full-wall test fails.


Use here a fixed smooth parametrization by the sphere agreeing with the original radial map in a collar of the rim. The tree of additions replaces a disk by a smooth disk. A prescribed collar parametrization can be extended over a disk by interpolating increasing angular lifts to a rotation on a smaller concentric circle. Transport this same parametrization by the control diffeomorphisms.


**Preliminary details for the application of the receiver lemmas.** 

The real variable $A$ in the new chart below is a fluidward transverse coordinate, not the symbol for the whole obstacle. For the preliminary lemmas we use the letter names of the corresponding chapters. We spell out the portions needed for the new proof. The open cap referred to is the one in illumination. The imposition of auxiliary data is at the algebraic-superposition stage only. 

**cost9-start §1, density.** 这里可同时要求任意固定有限精度的压力逼近。事实上 illumination 首节的对偶证明直接给出代数平面响应在
\(C^m(\partial C;\mathbb C)\times\mathbb C^d\)
中稠密，其中 \(d\) 包含所有互异有限流体读数，取 \(m\ge4\)，\(C\) 是中央体。消去所有列的连续复对偶是一个壁上有限阶分布 \(T\) 和有限点源组合，恰由该节的转置解、Rellich、点奇性和零解蕴含 \(T=0\) 的证明消除。以实空间看，允许复系数也给出同一稠密性。先减去原单平面的列，逼近目标。再以一组固定有限列小校正，使各指定 jet 和有限读数完全准确。这些是有限坐标的独立读数。稠密逼近的误差可先选到足以支付该固定逆矩阵。


**cost10-zone §1, two-wall stability (also used in cost11-real §5).** In a smooth crossing band, paired defining functions for the two transverse walls form two independent coordinates with the third coordinate along the seam. The new defining functions, normalized close to the original ones and taken together with that third coordinate, give a single inverse change in these coordinates, with small $C^1$ cost when their differences are small in that norm. Use it on a smaller tube, interpolate the defining-function changes to zero in the normal variables off the two walls and extend the regular normal changes on the disjoint remaining pieces. For clarity, in the original defining coordinates $(a,u,S)$ the two perturbed walls are graphs $a=H_1(u,S)$ and $u=H_2(a,S)$ respectively. Subtract these graph functions with cutoffs equal to one at their respective sheets, and keep $S$. Outside the overlap only the corresponding single equation needs to be preserved. On the collar ends the transverse supports of the two extensions can be taken disjoint. These maps are small perturbations of the identity, continuously differentiable in the variables of the proof with at least two derivatives to spare. The same construction applies in a collar of a fixed prescribed width, with the implicit constants depending on that width. Thus one can use the same chamber coordinates, the same two spectral projection seeds and Gram normalization, and the convergence proof in receiver for the pulled-back metrics, including first derivatives as explained below. No fixed natural eigenfunctions are followed separately.

**cost10-light §§2–3.** Use smooth local zero-Dirichlet solutions in the wall tube and near the remote controls ($F_{\rm loc}$ denotes the prescribed local solution in the tube, allowed to be complex). The width $\delta$ here can be any sufficiently small fixed width. The displayed derivative order 40 can be replaced by any prescribed fixed finite order by local estimates on a slightly smaller collar. 


固定小 \(\delta\) 后，照射所用开帽内的中央体平面响应的有限复线性组合，能在 \(7\delta\) 的闭管、保谱支撑的小邻域上以任意 \(C^{40}\) 精度逼近这些局部解。可以同时给指定前缀的各个流体点复导数任意目标（这里取零）。所有支撑远离这些点，连同稍大的邻域都可取使外部余集连通。

具体做法是在略大于 \(7\delta\)、仍小于 \(8\delta\) 的半管和几个略大的壁半球 \(\mathcal O\) 上先作 \(L^2\) 逼近。这些紧壁管的去除不隔断中央外域，可在流体法管内把路径推过人工顶面再绕边，互离有限点的去除也不隔断。取消去所有列的 \(L^2\) 对偶 \(f\) 和有限点导数组合，以 \(-f\) 和相应点分布为源解零壁出射方程。由 illumination 的 Green 恒等式，它在开帽的反方向的远场为零。由解析性、Rellich 和余集连通，解在 \(\overline{\mathcal O}\) 外除有限点外为零，故点源系数全零。对偶解支在 \(\overline{\mathcal O}\)，把各局部齐次解乘支在其定义域内、在相应闭集附近为一的截断，仍有真实零壁迹，代入 Green 恒等式即得 \(f\) 对该局部解亦为零。此对偶论证给联合逼近，局部零迹估计再给所需闭集上的 \(C^{40}\) 逼近。逼近同一个复局部解。在代数极限中保留入射 \(e^{iz}\) 的原项，补足其与目标的差。


For the transfer of the finite algebraic illumination the first estimate is convergence in the measured local smooth orders on the control box, with one derivative, by illumination and receiver. Here are two additional estimates. $A_z$ is the actual array with positive thickness and finite controls, $C$ the central obstacle.
 
2. 对在固定中央棱管内的实或复 Dirichlet 数据 \(g\)，取支在稍大固定管的提升 \(L_g\)。对支在同一固定管的体积对偶源 \(j\)，取 \(H^1\) 零壁空间上的局部对偶范数。可具体把 \(j\) 写成 \((j_0,\mathbf j_1)\in L^2\times L^2(\mathbb R^3;\mathbb C^3)\) 的固定管内分量，作用为 \(\int j_0 v+\mathbf j_1\cdot\nabla v\)，范数用分量平方和。记 \(P_{A_z}g,R_{A_z}j\) 为出射解，后者的源约定为截断变分式的右端。则在稍小的**固定**中央管内，
\[
 \|P_{A_z}g\|_{H^1}+\|R_{A_z}j\|_{H^1}
       \le C(\|L_g\|_{H^1}+\|j\|).                                \tag{E4}
\]
同样成立于各指定流体点附近，且包含一次有限控制导数，保持输入不变。于是 \((P_{A_z}-P_C)g\)、实数据的 \(\Im P_{A_z}g\)、实源的 \(\Re R_{A_z}(ij)\) 在固定棱管内均有 \(C^{35}\) 的同阶界，直接使用齐次方程、零迹和分离边界估计。这里 \(P_C\) 是固定中央体的出射 Dirichlet 解算子。
3. 对 receiver 采用的隔离谱簇，在物理室上有共同的隔离间隙。控制导数下的形式系数、质量归一化标架与所需轮廓逆的界均可一致取定。

下面核对第 2、3 项。

对第 2 项，理想板阵的照射先改成只有中央源或提升。中央体的初始出射解在固定接收球内受 (E4) 右端控制，在远板处的值和固定阶导数由球外表示为 \(O(L^{-1})\) 乘此界，这里 \(L\) 表示板距。按 illumination 的阵列范数和反馈估计，板返回中央球的场及其固定阶导数为 \(O_{\delta}(L^{-1})\) 乘同一界，连同固定移位的一阶导数。因阵列在此时已有限固定，可以把该项取到小于一。由此得理想阵列的 (E4)。

固定该阵列及所有尺度后加厚。零延拓和 receiver 的强恢复论证对支在固定中央管的源和提升同样成立。为说明是算子界，令输入在相应范数的单位球内任意弱收敛，有限参数亦取收敛子列。在固定截断球内有该阵列对应的一致能量界，弱极限对强恢复的试验函数满足极限方程；非零迹先减去同一中央管内的提升即可。较小中央管内的加厚解减去对应同一输入、同一参数的理想阵列解，具有精确零迹且齐次，弱极限为零，故光滑趋零。在测点附近同理。变化有限控制时用 receiver 的宽度无关拉回，固定输入管和测点处等于恒等。变分微分后，右端增加有界形式的一阶导数作用于原解，弱解列与强试验列的配对仍收敛。因而导数差也在上述分离区光滑趋零。这说明可把真实局部算子界取成理想界加一，未将厚度极限与 \(\delta\to0\) 交换。

第 3 项的谱隔离由 receiver 的全室范数 resolvent 收敛保证。变分逆在固定轮廓上从形式对偶到 \(H^1_0\) 的界只取决于轮廓与谱的相对距离，这可在 Dirichlet 本征基上用 \(\sup_\lambda(1+\lambda)/|\lambda-\xi|\) 直接验证。三处中央控制的微分同胚固定，只有有限个预留移位组需要实际移动，每个可在远距已经分离的板邻域整体平移并在更大邻域截断，截断宽度可大于固定常数。把接管的相应部分一起运输。由此移动形式系数的导数一致有界，且固定中央棱管不动。标架按基准谱投影和 Gram 归一化微分，得同样一致界。


**cost10-pay, distant reflected reading.** 在取固定的 \(\delta\) 后选择实际远板距离时，对支在中央固定管内的任意有界源，向各个反射远板中心的贡献一致 \(o(1)\)：中央直射项按 Green 表示为 \(O(L^{-1})\)，其照射阵列的范数亦为 \(O_\delta(L^{-1})\)，阵列到反射中心的核界同 illumination。固定阵列后加厚按 cost10-light §3 的弱序列论证，反射点与源、真实壁分离。
**Dyadic argument used for (J4).** 为明确长周期一致性，对高频作平滑二进分解。频带 \(R\asymp 2^j\) 上，阶 \(l\) 符号乘带截断的实线逆变换有 \(L^1\) 范数至多 \(C R^l\)，由缩放及两次分部积分。低频利用紧支撑 \(H^1\) 及 Cauchy–Schwarz 得同样有界，周期化不增加 \(L^1\) 范数。非整数 \(k+\beta\) 的 Hölder 范数与低频上确界加各频带 \(R^{k+\beta}\) 倍上确界的上确界等价，常数一致。一个方向在每个高频卷积中减 Taylor 多项式，用核的消矩；反向对低于两点距离倒数的部分多微分一次后求和，高于该倒数的直接求和，用带宽导数界即可，该界又由稍宽的平滑截断卷积得到。Hence a symbol of order $l$ maps exponent $a$ continuously to $a-l$ for the noninteger positive exponents used below, by applying a slightly wider cutoff to each input band. 

**Local notation for the proof.** First derive the finite-order Airy lemmas from the physical receiver. These use equal real and imaginary orders. The analogous **rectangular** system and a different all-order construction are in arc-design, arc-multiplier, arc-low and arc-induct, with sparse endpoint insertions in sp15-arc-pairs. Only the lemmas of the finite-order proof are used. The trial spaces, projections, and allowed wall jets for the final theorem are the ones in the arc chapters. The transverse variables $a,u$ there use $\rho-b$, which agrees with the Cartesian $t$ on the central meridian. The letters $D,m,A,U$ have local meanings in estimates. Neither finite jets of different materials nor any auxiliary field are taken as jets of the final material.

**airy-rank**

# Airy determinant for two real families of shape rows

This chapter proves a finite but arbitrarily large rank estimate. The expansion parameter is formal. The next chapter derives the relevant expansion from the physical Dirichlet-to-Neumann operator with an actual remainder bound.

## 1. The formal series

For $y''=\tau y$ put $s=\sqrt{\tau}$. Write $\mathcal F=-y'/y$ (derivatives in $\tau$), with leading term $s$. Its series is the unique solution of
$$
    \mathcal F'=\mathcal F^2-\tau,\qquad
    \mathcal F(s)=s+\sum_{j\ge1}a_j s^{1-3j}.                       \tag{AR1}
$$
Indeed $a_1=1/4$, and
$$
         2a_j=\tfrac{4-3j}{2}\,a_{j-1}
                  -\sum_{i=1}^{j-1}a_i a_{j-i}\quad(j\ge2).
$$
The signs are $(-1)^{j-1}$, and $|a_j|\ge (3j-4)|a_{j-1}|/4$. In particular this is not a convergent Laurent series at infinity. Define $\mathcal F_\pm=\mathcal F(\pm s)$, both satisfying (AR1). Neither branch satisfies a nontrivial polynomial relation of degree at most two over $\mathbb C(\tau)$. For a quadratic this follows by extracting a square root of a rational function at infinity, whose Laurent expansion in $s$ converges by the binomial theorem. The linear case is immediate.

**Coefficient lemma.** For $q=0,1,2,\ldots$, form the square matrix with rows
$$
       \tau^l \mathcal F,\quad \tau^l\mathcal F',
                 \qquad 0\le l\le q,
$$
and columns the coefficients of powers of $s$ with exponents
$$
            1,3,\ldots,2q+1,\qquad -1,-2,\ldots,-q-1 .           \tag{AR2}
$$
The matrix is invertible. The same holds if the underlying equation is $c\mathcal F'=\mathcal F^2-\tau$ with any real $c\ne0$ and the branch leading in $s$. In fact the latter series has coefficients $a_j c^j$ and follows by the substitution $s\mapsto s/c^{1/3}$ and multiplication by $c^{1/3}$, using a real cube root. Either list changes only by nonzero row and column factors.

## 2. Proof by a polynomial determinant

Otherwise there exist polynomials $P,Q$, not both zero, of degrees at most $q$, and a polynomial $R$ of degree at most $q$ such that
$$
              P\mathcal F_\pm + Q\mathcal F_\pm' + R
                             = O(s^{-q-2}) .                     \tag{AR3}
$$
The nonnegative even powers can be removed by $R$. Changing $s$ to $-s$ preserves the estimate. If $Q=0$, the difference of the two equations gives $P=0$. So $Q\ne0$.

Take formal solutions $y_\pm$ with logarithmic derivatives $-\mathcal F_\pm$. Only the differentiation rule $y_\pm'=-\mathcal F_\pm y_\pm$ and the equation $y_\pm''=\tau y_\pm$ will be needed. Consider
$$
       \mathcal B[y]= Q(y')^2-P y y'+(R-\tau Q)y^2 .
$$
Write $\mathcal B,\mathcal B',\mathcal B''$ as three rows of coefficients in $y^2,yy',(y')^2$ using $y''=\tau y$. Their determinant $\Delta(\tau)$ is a polynomial. Evaluate these three forms on the two squares and their polarized mixed product, dividing each column by the product $y_i y_j$ in it. The resulting determinant is $\Delta$ times a nonzero constant times $(\mathcal F_+-\mathcal F_-)^3$, by the change of basis on symmetric squares.

The first entries of the two pure columns are the quantities in (AR3), nonzero as formal Laurent series by (AR1) and the quadratic observation above. The mixed entry is
$$
    Q\mathcal F_+\mathcal F_- + P(\mathcal F_++\mathcal F_-)/2
                                          +R-\tau Q .
$$
Subtract from it the average of the two pure entries to get $-Q(\mathcal F_+-\mathcal F_-)^2/2$. Thus it is nonzero too, of order at most $s^{2q+2}$. In the evaluated column $(i,j)$ each downward step applies
$$
                       \partial_\tau-\mathcal F_i-\mathcal F_j ,
$$
giving at worst one additional positive power of $s$. The determinant is $O(s^{-2q-4+2q+2+3})=O(s)$, whence $\Delta=O(s^{-2})$ and $\Delta\equiv0$.

On the other hand divide the columns by their respective first entries, and the last two rows respectively by $s,s^2$. The resulting leading constants are the Vandermonde columns $(1,z,z^2)^t$, $z=-2,2,0$. Indeed differentiation of a Laurent series reduces its exponent by at least two, and $\mathcal F_++\mathcal F_-=O(s^{-2})$. This determinant is nonzero, a contradiction. This proves the lemma. No asymptotic convergence of the Airy expansion is being used.

**airy-collar**

# The two complete families of actual wall derivatives along a circle

Work at physical model frequency one, with incident $\exp(iz)$, $M(x,y,z)=(-x,y,z)$. The walls will be complete legal connected obstacles; all comparisons below are local until they are returned to the actual single-incident scattering equation. Fix any integer $N\ge1$ for the highest transverse order of pressure, independently of the finite sample count.

## 1. Analytic reference matching both sheets to unrestricted order

Use the central body of **receiver** with the exact isolated doublet and three distant controls. Keep its circle $\Gamma$ of radius $b$ and use angle $\theta$ measured from $e_z$ towards $e_y$, $\rho=\sqrt{y^2+z^2}$ and $t=\rho-b$. In a fixed tube put
$$
  \mathcal T=e^{i\theta}V(x,t)/\sqrt{\rho},\qquad
   (\partial_x^2+\partial_t^2+1-3/(4\rho^2))V=0,\qquad
   V(0,t)=\sqrt b\,t^2/2,\quad V_x(0,t)=0 .                    \tag{AR3a}
$$
This is an analytic comparison solution of Helmholtz, even in $x$, by the analytic Cauchy theorem and uniqueness. It is not the incident field. Its quadratic part is $\sqrt b(t^2-x^2)/2$, and its cubic part is zero by the equation. Thus one analytic zero sheet is $t=x+O(x^3)$, by dividing $V(x,xv)$ by $x^2$ and taking the simple root $v=1$. Replace the central wall in a narrow band by this one sheet, joining back smoothly. The two curves have the same tangent, so the cost in $C^1$ tends to zero with the band width. As in **cost10-zone** §1, the right angle, complete configuration, accessibility and topology persist. Restore the doublet by the three spectral coordinates away from the band. Fix this tube and body. The analytic even reference meets all finite compatibility tests of an even local solution, independent of the admissibility of a global continuation.

Use isothermal transverse coordinates $U,A$ in the meridian:
$$
        \rho+i x=g(U-iA),\qquad |g'(U)|=\Re g(U),\quad
        g(0)=b,\quad g'(0)=b(1+i)/\sqrt2.                         \tag{AR4}
$$
Here $g$ is the analytic parametrization of the chosen wall by arclength divided infinitesimally by $\rho$, extended holomorphically. $A$ points into the fluid. For a physical field $\mathcal U$ write $Y=\sqrt{\rho}\mathcal U$ in this tube. The equation there is
$$
 (\partial_A^2+\partial_U^2+v(A,U)\partial_\theta^2+w(A,U))Y=0,\quad
 v=|g'|^2/\rho^2,\qquad w=|g'|^2(1+1/(4\rho^2)).                  \tag{AR5}
$$
In particular $v(0,U)=1$, and $c=\partial_A v(0,0)=-\sqrt2\ne0$. Indeed the plane curvature at the marked point is zero, so the normal derivative of $\log |g'|$ vanishes there by the Cauchy–Riemann equations, and $\partial_A\rho=b/\sqrt2$. With $T=\sqrt{\rho}\mathcal T=e^{i\theta}V$ in this chart let
$$
        P(U)=V_A(0,U),\qquad P(U)= b^{5/2} U+O(U^2).
$$
Hence the comparison physical pressure has transverse derivative $e^{i\theta}$ in physical arclength on the wall. It has zero value at every point of the seam.

## 2. Local high-frequency rows

Use real displacements in the chart $A\mapsto A+H$. Consider one angular Fourier frequency $n>1$, put $h=1/n$ (the scalar $h$ is not the displacement) and use the wall profile
$$
         H(0,U,\theta)=\frac{U}{P(U)}\,\varphi(nU)e^{in\theta} .  \tag{AR6}
$$
The quotient extends analytically. Take $\varphi$ smooth real with compact support in $\mathbb R\setminus\{0\}$. Negative frequencies use $|n|$ and conjugate coefficients. Computations of a real-linear map at a positive frequency use its complexification. On the boundary the differentiated term in the Euler equation for $Y$ has datum $-e^{i\theta}U\varphi(nU)e^{in\theta}$. The rows are the real and imaginary parts after multiplication of the answer by $e^{-i\theta}$; they also use the conjugate datum with the shift $-1$ and conjugate reservoir (incoming conjugate of the outgoing problem). Thus at frequency $n$ take half the sum and $1/(2i)$ times the difference of scalar answers for modes $n+1,n-1$. The local operator is real in both cases. The material derivative adds $H T_A$ in the volume, which is zero to all orders at the seam for this single profile. The overall sign can be taken either way when testing invertibility.

The use of the modal equation is local only. No rotational symmetry of the outer Green operator, of the reservoir outside the tube, or of its data is assumed. In §4 we estimate the error of the local Poisson approximation on the actual exterior.

Use dual variable $\xi$ for the Fourier transform in $U/h$, and $y=A/h$. Put $d=(1+\xi^2)^{1/2}$. Denote the sign of the shift by $\epsilon=\pm1$. For boundary wave $e^{i\xi U/h}$ at mode $n+\epsilon$, remove both exponential factors and set
$$
 L_0=\partial_y^2-d^2,\qquad
 L(h)= L_0+2i h\xi\,\partial_U+h^2\partial_U^2
                   -[(1+\epsilon h)^2 v(hy,U)-1]+h^2 w(hy,U).
                                                                    \tag{AR7}
$$
Expand the coefficients in powers of $h$ and construct the decaying profiles $a_0=e^{-dy},a_j(0)=0$ for $j>0$, by killing successively the coefficients of $L(h)\sum h^j a_j$. Each $a_j$ is $e^{-dy}$ times a polynomial in $dy$, with coefficients Laurent polynomials in $d$, polynomials in $\xi$ and smooth functions of $U$. Indeed $L_0^{-1}$ with zero boundary and decay acts on such a profile by $d^{-2}$ times the polynomial solution of $P''-2P'=Q$, $P(0)=0$, in the variable $dy$. This gives both existence and uniqueness.

For the normalized pressure derivatives at $U=A=0$, take
$$
    (h\partial_U)^j (-h\partial_A)
$$
of the solution with the amplitude of the datum $U\varphi(U/h)=h[(U/h)\varphi(U/h)]$ divided by $h$. The normalization is just $-h^j$ on $\partial_U^j\partial_A$ of the original solution. The multipliers on the Fourier transform of $t\varphi(t)$ are the coefficients from $-\partial_y$ at zero followed by $(i\xi+h\partial_U)^j$ at $U=0$. The normalized rows span the equivalent basis
$$
    (i\xi+h\partial_U)^a\,[1-(i\xi+h\partial_U)^2]^l ,
       \quad a=0,1,\qquad 0\le l\le q_a=\lfloor(N-a)/2\rfloor . \tag{AR8}
$$
The triangular change is independent of $n$. Use this basis for both phases.

## 3. First coefficients after elimination of the common degeneracies

Always reduce the polynomials in $\xi$ using $\xi^2=d^2-1$, to the unique form with basis $d^p,(i\xi)d^p$, $p\in\mathbb Z$. Assign a term $h^j d^p$ weight $3j+p$; $i\xi$ in the reduced basis has weight zero. This gives lower bounds on products by adding weights. Derivatives of the smooth coefficients in $U$ preserve the bounds, since $v(0,U)$ is constant. We count powers of $y$ in the polynomial amplitude using $y=(dy)/d$.

Before the final normal derivative, the coefficients of the unshifted, leading-weight solution have weight at least zero, those odd in $\epsilon$ at least one. To check the count, an insertion in the recursion, including $L_0^{-1}$, has the following minimum weights.

* The $r$th Taylor term of $v$, $r\ge1$, contributes $3r-r-2=2r-2$, with equality at zero only for $r=1$.
* An insertion $2\epsilon h$ from the shift in the potential has weight one from $3-2$ for the constant part of $v$, and weight at least three from the nonconstant part. The $h^2$ terms of the shift and of $w$ have weight at least four.
* A slow derivative $2 i h\xi\partial_U$ has weight at least one, an $h^2\partial_U^2$ term at least four. They are independent of $\epsilon$.

Multiplying by $\partial_y$ at zero adds one, and (AR8) adds $2l$, since the principal factor in the brackets is $d^2$, the others of weight at least three. Thus for the real (respectively imaginary) rows the weight is at least $2l+1$ (respectively $2l+2$), and the terms of equality come only from the linear potential $hcy$, with, for the imaginary row, exactly one constant shift $2\epsilon h$. The extra $(i\xi)^a$ in (AR8) is unchanged in these terms.

More explicitly let $F(d,h)$ be the decaying formal normal impedance for $\partial_y^2-d^2-hcy$, with minus sign on $\partial_y$ at zero. It satisfies
$$
      hc\,\partial_{d^2}F=F^2-d^2,\qquad
      F=d+\sum_{j\ge1} a_j (hc)^j d^{1-3j}.                     \tag{AR9}
$$
To see this, translate $y$ by a constant and divide the formal solution by its translated boundary value. The translated series solves the same recursion with $d^2$ replaced by $d^2+hc$ times the translation increment (that is, $d^2+hc\,y_0$ for translation by $y_0$). Uniqueness holds termwise among the exponential times polynomials. Its negative logarithmic derivative solves the displayed Riccati equation. The single constant shift is obtained by differentiating in $d^2$. The minimum-weight terms in our two rows are consequently
$$
       (i\xi)^a d^{2l} F,\qquad
       (i\xi)^a d^{2l} (2h/i)\partial_{d^2}F .                    \tag{AR10}
$$

We now turn the symbolic separation into a finite matrix. Truncate the recursion at some fixed order $J$ sufficiently large, for example $J=4N+20$. Terms $(i\xi)^a d^p$ with $p\ge0$ even are local polynomials and give zero on our inputs at the origin. The other terms occurring through $J$ (together with the desired terms (AR2) if necessary) define independent functionals
$$
       \varphi\longmapsto (2\pi)^{-1}
                \int_{\mathbb R}(i\xi)^a d^p\,
                                   \widehat{t\varphi(t)}(\xi)\,d\xi
$$
on real smooth compactly supported profiles off zero. Indeed any dependence would give an inverse Fourier distribution supported at the origin, hence a polynomial in frequency. Separate even and odd parts in $\xi$, dividing the odd by $i\xi$. A Laurent polynomial in $d$ equal on $d>1$ to a polynomial in $d^2$ cannot contain any selected powers. Each functional is real on real inputs. Choose real profiles dual to the selected terms (AR2) for each $a$ with $q=q_a$, killing all other nonpolynomial terms through $J$. Existence follows from independence on the indicated vector space. There are $2(N+1)$ profiles, all supported in a common compact subset of the punctured line. Their support is fixed before choosing the high-frequency threshold.

With these profiles as input columns, write $\mathbf L_n$ for the matrix from this truncation in the normalized rows. Multiply each row by $h^{-w/3}$ for its minimum weight $w$ and each selected column by $h^{p/3}$. For $h\to0$ the matrix has a limit consisting of the two diagonal blocks of the Airy coefficient lemma, with $c=-\sqrt2$ and the harmless factor $2/i$ in the second family. Indeed every surviving monomial has exponent $(3j+p-w)/3\ge0$; all contributions of equality are retained, since $3j=w-p$ is at most $3(\lfloor N/2\rfloor+1)$. The two blocks are invertible. In particular, with $d_N=\lfloor N/2\rfloor+1\le N$,
$$
             \|\mathbf L_n^{-1}\|\le C_N h^{-d_N}.               \tag{AR11}
$$
This follows from the worst row $w\le2\lfloor N/2\rfloor+2$ and worst column $p\ge-\lfloor N/2\rfloor-1$. The inverse entries are rational functions of $h$ with poles at zero of order at most $d_N$ and so have all corresponding symbol bounds. Use conjugate matrices for negative $n$. Real displacement coefficients are preserved under this rule.

## 4. Error estimate on the entire exterior

Choose a fixed closed collar strictly inside the chart, and the supports of all boundary profiles (AR6) inside a still smaller one for $n$ large. For a single unit Fourier coefficient and one profile, construct the approximate Euler solution with the actual boundary datum as follows. In the formula of §2 superpose
$$
  -h e^{i(n+\epsilon)\theta}e^{i\xi U/h}
                \sum_{j=0}^J h^j a_j(A/h,\xi,U,\epsilon)
$$
against $\widehat{t\varphi(t)}(\xi)d\xi/(2\pi)$, cut off smoothly inside the chart with a function of $(A,U)$ equal to one on the smaller collar, and convert back from $Y$ by dividing by $\sqrt{\rho}$. The datum is exact. The negative sign is for the Euler datum. The cutoff gives zero exterior data at infinity. For any fixed integer $l\ge0$ the residual of the physical equation is supported in the chart and satisfies
$$
                     \|\mathrm{residual}\|_{C^l}
                                 \le C_{l,J} h^{J-l}.             \tag{AR12}
$$
Indeed the formal cancellation to order $J$ leaves $h^{J+1}$ in (AR7). The physical equation costs $h^{-2}$, and the original datum contributed $h$. Each additional derivative costs at most $h^{-1}$. All remaining factors of $y$ are absorbed by the exponential with $d\ge1$. Taylor remainders have the same bound, by the integral formula applied to each smooth coefficient, also after fixed differentiation. The Fourier transform of the profile is rapidly decreasing against every polynomial in $\xi$. On the cutoff transitions with $A$ separated from zero one has exponential decay, and where $|U|$ is separated from zero, repeated integration by parts in $\xi$ yields all powers of $h$ uniformly up to $A=0$; the differentiated profiles satisfy the same polynomial bounds with exponential in $y$. These operations justify (AR12) before appeal to any global inverse.

The exact Euler solution and this approximation differ by the physical outgoing zero-boundary resolvent on the residual (or its conjugate). The fixed exterior inverse on a truncated ball and local estimates up to the smooth wall give on a slightly smaller collar an error at most $C_l h^{J-l-1}$ in $C^l$, using (AR12) through $l+1$ (a deliberately relaxed bound). This includes all angular derivatives and allows mixing of Fourier modes in the error. Smooth fixed coefficients, including conversion to and from $Y$ and rotation after observation, cause no change. The estimate is uniform for small variations supported away from this collar with a uniformly bounded inverse. Any fixed number of derivatives in smooth far parameters have the same bounds by differentiating the pulled-back resolvent, since the local residual and chart are unchanged.

Consequently the matrix on Fourier modes computed through $J$ gives the exact linearized seam operator modulo a remainder which, for any fixed large integer $m$, maps profiles with input coefficients in $C^{m,\beta}$ on the circle to seam rows in $C^{m+N+2}$ (before row normalization), $\beta=1/4,1/2$. Indeed the scalar Fourier coefficients are bounded by $C|n|^{-m}$, and one can use $l=m+2N+3$ in the last error bound to include all transverse derivatives. The resulting series converges absolutely since $J=4N+20$. Uniform convergence justifies taking the limit from Fourier sums, first in a slightly lower input regularity. The local material correction $H T_A$ is absent from these jets as verified below. This proves (AR11) with the actual finite-dimensional low-mode obstruction treated in the next chapter. In particular the preceding Fourier diagonal calculation does not ignore backscatter from distant parts of the wall.

**airy-return**

# A loss-compensated physical equation for all seam rows through any finite order

## 1. Variables and estimates at the edge

Keep $N,d_N,J$ and the local coordinates of **airy-collar**. Fix an integer $m\ge 4N+20$, and work on both ordinary Hölder scales $\beta=1/2,1/4$. Use $\mathcal B=(C^{m,\beta}(\mathbb S^1;\mathbb R))^{2(N+1)}$ for the profile coefficients $B$. For the profiles $\varphi_i$ chosen there, set
$$
 H(A,U,\theta)=\frac{U}{P(U)}
    \sum_{i,\ |n|\ge n_0} B_{i,n} e^{in\theta}
                \varphi_i(|n| U)\chi(|n|A).                     \tag{AR13}
$$
Take a smooth real even cutoff $\chi$ equal to one near zero and compactly supported. Take $n_0$ sufficiently large so that the high-frequency inverses apply, that the support is strictly within the chart, and that $P(U)/U$ does not vanish there. The convention is that negative frequencies are paired to give a real function. The finite unused coordinates of $B$ are harmless; they may be removed or fixed to zero. Use the associated diffeomorphism $A\mapsto A+H$ and the identity elsewhere. Here and below the cylinder includes the full circumference. The fixed local field space may be taken on $0\le A\le a_0,\ |U|\le a_0$ with a collar of room beyond the two artificial sides and top.

Write $d_*=(U^2+A^2)^{1/2}$. For any fixed number of derivatives and $d_*>0$,
$$
                 |\partial^j H|\le C_j\|B\|\,d_*^{m+\beta-j}.
                                                                    \tag{AR14}
$$
Indeed only $|n|\asymp d_*^{-1}$ contribute. Frequency differentiation of each smooth annular symbol to order $l$ costs a factor $d_*^l$, after allowing $d_*^{-j}$ for the $j$ space derivatives. The rescaled inverse Fourier kernels therefore have uniformly bounded $L^1$ norm after removing that factor, by two integrations by parts and periodization. A dyadic band of a $C^{m,\beta}$ input has sup norm $O(d_*^{m+\beta})$ by subtracting the Taylor polynomial in the convolution with a smooth wider cutoff. A finite number of frequencies near $n_0$ do not affect the estimates. The same argument applies on radius $d_*/8$ balls. It follows that $H\in C^{m,\beta}$ with zero jets through order $m$ on the seam. In fact use the next derivative for Hölder differences at distance less than $d_*/8$, and the bound itself otherwise. Differentiability at the seam through the stated order follows successively from the estimates. For smooth input all orders vanish. Small input gives a genuine orientation-preserving displacement with the prescribed side of the wall. We will remove the exact band support in a final step.

Use the physical equation in a fixed-coordinate variational form, including the true outgoing condition at a fixed exterior sphere. In the chart one may use the conjugation $Y=\sqrt{\rho}\mathcal U$ before the change of variables, with the same factor for test functions. Equivalently take a smooth positive multiplier equal to $\sqrt{\rho}$ in a slightly enlarged chart and one elsewhere, use its inverse on trial and test functions, and then pull back. In the chart this gives the symmetric divergence equation (AR5), up to the sign for the variational form. This follows by integration by parts on compactly supported variations with Dirichlet test functions; terms in the multiplier at the true wall multiply the zero test trace. Denote the unperturbed zero-boundary inverse by $R_z$, where $z$ denotes finite controls supported away from the chart. Denote by $K_H$ the old minus new variational operator. It is a real form difference supported in the collar with coefficients analytic in the small shift and first derivatives, retaining smooth fixed factors. For any one such difference coefficient $L$,
$$
 |\partial^j L|\le C_j\|B\|\, d_*^{m-1+\beta-j}.
$$
After removing the linear term the exponent improves to $2(m-1+\beta)-j$ with quadratic norm. These statements follow by product differentiation, with the geometric metric analytic in $A$ on the fixed chart. They include the fixed number of derivatives needed below and norm estimates for the corresponding Fréchet derivatives. The coefficient estimates can also be obtained by geometric series in a small weighted norm using the same product rule.

Let the local trial field be $T+v_*$, with $T$ from (AR3a) in conjugated coordinates and $v_*$ in $C^{m+1,\beta}$, zero on the bottom, with **all** jets through total order $N+1$ zero on the whole seam. Denote this closed real Banach space of complex functions by $\mathcal X$. Use the following additional finite weighted seminorms in its norm, restricting to functions for which they are finite:
$$
 \sup_{d_*>0} d_*^{j-\beta}
 \left(\|\partial^{m+1+j}v_*\|_{\infty,\mathcal D}
       + d_*^\beta[\partial^{m+1+j}v_*]_{\beta,\mathcal D}\right),
      \quad 1\le j\le N+2,                                      \tag{AR15}
$$
where $\mathcal D$ is a ball of radius $d_*/8$ centered at the indicated point and intersected with the closed working tube. Completeness follows by convergence off the seam and in the ordinary norm. No regularity of an arbitrary unknown exterior solution across the wall is being assumed.

For an unshifted response $Y^0_z$, set
$$
            Y=Y^0_z+R_z K_H(T+v_*).                              \tag{AR16}
$$
Only the known unshifted values in the tube and at separated observations are needed. The key decomposition of its field part is
$$
          R_z K'_0[H]T+\mathcal R,\quad
          \mathcal R=R_z\{(K_H-K'_0[H])T+K_H v_*\}.
                                                                    \tag{AR17}
$$
The first term maps $\mathcal B$ boundedly into the local space with ordinary and weighted norms (AR15), prior to imposing its jets. The second maps boundedly and smoothly into $C^{m+1+N,\beta}$ with the same additional weighted bounds, and is quadratic at the origin. Here are the details, which explain why the loss in (AR11) can be paid.

The linear flux consists of coefficients times $\nabla T$ with $\nabla T=O(d_*)$, so its derivatives of order $j$ are $O(d_*^{m+\beta-j})$. This gives $C^{m,\beta}$ globally, and all higher bounds with the corresponding powers on small balls. The linear mass term has at least the same regularity. The coefficients quadratic in $H$ cost no more than the prescribed improved exponent $m+N+\beta-j$, since $m$ is large and $T$ smooth. For $K_H v_*$, the first $N+1$ vanishing orders of $\nabla v_*$ give $O(d_*^{N+1-i})$ for its derivatives of orders $i\le N+1$. For $N+1<i\le m$ the ordinary bound suffices and for $i=m+j>m$ (AR15) gives $O(d_*^{\beta-j})$, in particular at most $O(d_*^{N+1-i})$. Each bound holds with scaled Hölder seminorm added, by one more derivative in the low orders or by the chosen norms. Thus through $m+N+2$ differentiations each flux and mass product in the remainder satisfies the improved estimate on these balls. The global $C^{m+N,\beta}$ statement follows by comparison to the zero jets as in (AR14). These are bounded multilinear estimates, also for differences. This argument uses the jets at every trial field, not merely the desired jets at a putative solution.

Local Dirichlet Schauder estimates up to the actual wall, the exterior $H^1$ inverse and the gap to the edges of the larger chart now give the ordinary norms in (AR17). To obtain (AR15) for either result, subtract its Taylor polynomial of degree $m+1$ at a projected seam point before applying the high-order estimates on balls of radius comparable to $d_*$. The difference is $O(d_*^{m+1+\beta})$ there, and the polynomial vanishes on the flat bottom. Its equation has strong residual $O(d_*^m)$, with derivatives of order $l$ bounded by $C_l d_*^{m-l}$ on those balls, because the original strong right side has zero jets through $m-1$ on the seam. After scaling, the remaining strong sources and their required derivatives in scaled coordinates are $O(d_*^{m-1+\beta})$ before the $d_*^2$ equation factor. Interior or bottom estimates give (AR15), by a finite covering of each indicated ball. Near the artificial sides, sources are absent and one uses the enlarged chart. The same proof applies to differences and directional derivatives, or follows by termwise application to the convergent power series of the coefficients. This proves (AR17).

## 2. The jet map and its kernel

Let $\mathcal Y$ consist of the same tube functions with the regularity and weights of $\mathcal X$, zero on the bottom, but in place of vanishing jets require that (AR5) applied to the function have zero jets through $N-1$ at the seam. The coefficients are fixed. This is a closed space. In particular $\mathcal X\subset\mathcal Y$. Equations (AR16)–(AR17) imply $Y-T\in\mathcal Y$ for unperturbed fields homogeneous in the tube, since the strong form differences have the required vanishing.

Write $\mathcal J$ for the rows
$$
      \partial_U^j\partial_A(e^{-i\theta} Z)(0,0,\theta),
              \qquad 0\le j\le N,                               \tag{AR18}
$$
with both real coordinates of each, for $Z\in\mathcal Y$. Their natural target is $\prod_{j=0}^N(C^{m-j,\beta})^2$. The kernel is exactly $\mathcal X$: the zero bottom trace and these data determine all transverse derivatives through $N+1$ by repeated application of (AR5), including the necessary $\theta$ derivatives. In particular every homogeneous comparison with the same rows has the same full jets through that order.

There is a bounded lifting $\mathcal D$ of this map in the indicated norms, equivariant under simultaneous shifts in $\theta$ and the corresponding constant phase. To see it, first multiply the prescribed complex data by $e^{i\theta}$. Calculate the transverse jet coefficients of every order $l\le N+1$ by the same recurrence, requiring the zero bottom. They lie in $C^{m+1-l,\beta}$: each use of the recurrence expends at most as many tangential derivatives as the transverse orders just supplied. Extend each term $A^a U^b f(\theta)$, $a\ge1$, $l=a+b$, by replacing $f$ by a convolution at scale $d_*$ with a Schwartz kernel of integral one, all positive moments zero (take a real even smooth Fourier cutoff equal to one near zero). Use the periodic extension and a fixed transverse cutoff near the seam. Taylor subtraction to degree $m+1-l$ proves that all jets to degree $N+1$ agree: the polynomial passes unchanged through convolution and the remainder after $j$ total derivatives of the product is $O(d_*^{m+1+\beta-j})$ on the small balls. For orders above $m+1$ the polynomial part differentiates to zero. This proves the lifting bounds, including (AR15), by the same Hölder comparison as (AR14). The convolution depends only on the transverse distance; a constant rotation commutes with it. Thus $I-\mathcal D\mathcal J$ is a bounded projection to $\mathcal X$.

Define $\mathcal C$ on smooth rows by the following Fourier operation. At frequencies $|n|\ge n_0$, normalize by $|n|^{-j}$ with the sign for the chosen Euler derivative, make the constant transformation (AR8), and apply $\mathbf L_n^{-1}$. Choose the overall sign so that $\mathcal C\mathcal J R_0 K'_0[H]T$ equals the high part of $B$ plus the error of §4 of **airy-collar**. In detail, the Euler datum is negative and (AR8) used the minus normal on the **positive** profile datum, so the positive normal on the negative datum gives the same matrix. At low frequencies take the identity on the rows after a fixed identification with the profile indices. This multiplier commutes with translations and is one-to-one on distributions; its inverse preserves smooth functions. From (AR11), by the dyadic multiplier proof of (J4),
$$
 \mathcal C:\prod_{j=0}^{N}(C^{m+d_N-j,\beta})^2
                           \longrightarrow\mathcal B              \tag{AR19}
$$
is bounded. Its value on a general $\mathcal J Z$ need not satisfy this estimate. We apply it only to row combinations for which the following justification holds.

The operator $\mathcal C\mathcal J R_z K'_0[H]T$ equals the high-mode projection of $B$ plus a compact operator into $\mathcal B$ with range in the norm closure of smooth functions. In fact pulling back the local exact solution $T$ and differentiating gives the material derivative $H T_A$ plus the Euler solution with datum $-H T_A$ on the bottom. More precisely the first term is supported in the chart; differentiating the local weak equation there and subtracting this term leaves a globally homogeneous outgoing solution with that datum. No extension of $T$ to the whole exterior is involved. This works because the coefficients of the diffeomorphism difference vanish near the artificial boundaries. The first term has zero jets through $N+1$ by (AR14). The second was estimated in (AR12) and thereafter, for the whole exterior and all nearby supported changes of $z$. The error after $\mathcal C$ gains at least one full derivative. To pass from finite sums one may use smooth Fourier truncation in a lower Hölder exponent, then identify the distributions. No assertion of density in the stronger Hölder space is necessary. For each such $z$ the principal part is identical. For the nonlinear remainder in (AR17), (AR19) applies because $d_N\le N$. All smooth unshifted data are likewise admissible. Thus
$$
 \left(
 v_*-(I-\mathcal D\mathcal J)(Y-T),\
 \mathcal C\mathcal J(Y-T),\ \mathscr Z
 \right)=0                                                     \tag{AR20}
$$
is a well-defined smooth problem in $\mathcal X\times\mathcal B$ and finite dimensions, with the full real first and second components as displayed. The finite residual $\mathscr Z$ is the complete three-entry reduced Dirichlet matrix minus the target and the two real coordinates of each required actual mirror derivative at the finitely many separated endpoints, using the response (AR16) there. As in (L1), spectra use the actual displaced chamber. No auxiliary freedom is created by this normalization: at a zero, $T+v_*=Y$ in the tube, by injectivity and projection.

## 3. Center and finite controls

For clarity the argument for the finite deficiency is given explicitly. Use the fixed central body and the three independent spectral controls from **receiver**, at first without actual plates. At the auxiliary center, $Y^0$ is $T$ in the tube and the unshifted endpoint readings are zero; take zero local field near the spectral controls. Keep this unperturbed local data fixed as the spectral controls vary, before adding response columns. All resolvents, response columns and spectrum are those of the true central domain at the given control. This use of separate local data in the auxiliary equation will be removed by open-cap approximation. At $B=v_*=0$ and zero auxiliary controls this is an exact zero. The derivative in $v_*$ is the identity in the first component and zero in the others since $K_0=0$. The rest of the derivative has a high projection plus compact in the infinite block, and only finite rows and columns in addition. It is Fredholm of equal index on the two Hölder scales. The index prior to adding the finite controls is obtained by starting with the identity on profile coefficients, subtracting the finite low projection and adjoining the fixed finite rows. Adding the same columns on both scales changes it equally.

Allow arbitrary finite additional columns of the central complex response to plane incidences from the open cap of **illumination**, both real coefficient directions. Their contributions to the scaled rows and endpoint readings have in their norm closure every smooth row target together with arbitrary complex endpoint values. Indeed invert $\mathcal C$ on the smooth target, use $e^{i\theta}$ times its Taylor polynomial in $U$ for the desired derivative in (AR18) with the appropriate conjugation and metric conversion, and cut off on the central wall. This specifies smooth pressure data. The full-wall density argument of **illumination**, **cost9-start** §1 gives approximation through any fixed number of derivatives, jointly with the endpoint data. Equivalently, annihilation by a wall distribution and point dipoles gives a zero far field for their outgoing transposed solution by mixed reciprocity; continuation, the dipole singularities and the wall datum first kill all point coefficients and then the distribution. The needed order is finite by (AR19). The columns do not affect the spectrum at the center.

Consequently a functional annihilating the derivative with all such columns kills smooth rows and all endpoint directions, hence the compact remainder of the infinite block. In the auxiliary center the spectral columns affect the chamber matrix invertibly while the unshifted local data are fixed. Thus the functional kills the spectral rows also, and now kills the whole high projection and all low rows. Its component on the field equation had to vanish already. This proves surjectivity after finitely many columns, since the original range is closed of finite codimension. Take the union for the two exponents. The two resulting finite kernels have equal dimension and the stronger is contained in the weaker, so they coincide. Their projections to the profile coefficients and finite controls are injective by the field identity block. Add that many scalar normalization equations, linear combinations of finitely many profile Fourier coordinates and finite control coordinates vanishing at the center and independent on this kernel. This is possible since the coordinates separate vectors. The derivative of the augmented (AR20) is an isomorphism on both scales.

## 4. Single physical incident term

We first return (AR20) to the true positive-thickness problem. This precedes any attempt to remove the exact cutoff in (AR13). All radii, the Fourier threshold, the two exponents and the norms of both center inverses are fixed. The following use of approximation is in equations with regular zeros, and imposes no extra incident term in the result.

Use the reserved independent response columns as canceling pairs with phase derivatives, as in **illumination**. They can be kept as actual shifted algebraic columns in the auxiliary equations already at the center. Only their derivatives at zero were used, and the total unshifted contribution of a pair at its center cancels also under changes of the three spectral controls. On both Banach spaces choose sufficiently small balls giving derivative error less than $1/4$ after preconditioning by the center inverse. This step is before choosing any large superposition to approximate $T$.

Apply **cost10-light** §2 on the fixed analytic collar and near the separated spectral patches, and prescribe the finite endpoint derivatives. The physical target in the collar is $\mathcal T$ and the local solutions to approximate near the spectral supports are zero. Use slightly larger working patches in the density argument. Their complement is connected by the same normal-tube push, and the collar width can have been chosen after the finite endpoints. Apply this to the difference from the fixed plane response. The finite sum gives arbitrary fixed-order accuracy of the unshifted values in the physical coordinates. It can be subdivided into the allowed plate coefficients in the algebraic system. This is uniform with one derivative on a small fixed spectral-control box: on pulling these variations back, the change to the unshifted response is produced by the form difference on the small patches where it was approximated by zero. The inverse and its first derivatives are bounded there and the patches are separated from the collar and observations. Derivatives in the active variables were already included in the fixed pair responses. Thus the approximation needs no bound on the cost of continuing the local data away from the patches. It is enough to approximate through a fixed order higher than $m+2N+6$, in place of 40 if needed in **cost10-light**.

Next realize the algebraic columns by the admissible finite array, with generic small directional changes, large fixed distances, and then positive thickness and tubes, as in **illumination** and **receiver**. The approximation of the maps and their first derivatives is uniform on the chosen balls. In detail:

* Unshifted responses and their finite parameter derivatives need only the indicated smooth local estimates and endpoint readings. They are supplied as in **cost10-light** §3. Smooth errors control both the weighted tube norm and the normalized row norm by (AR19). Endpoint values in these equations are in physical variables, with all supports separated from them.
* For (AR16) the actual and limiting inverse operators on unit form sources differ by a solution homogeneous on the whole enlarged collar with zero bottom trace. The bounds and convergence in **cost10-light** §3 therefore give arbitrarily high smooth local operator-norm accuracy, also for the needed parameter derivatives and separated readings. The sources from the small balls and their first derivatives are bounded form sources by (AR14)–(AR17). No Fourier-diagonal approximation is needed for these changes of resolvent.
* The chamber calculation uses its genuine complete spectral projection enclosed by the original contour. The convergence including first derivatives in **receiver** is uniform on these balls by the same two-defining-function pullback as in **cost11-real** §5. Indeed displacement graphs and unit directions are relatively compact in $C^1$ by (AR14). Along any convergent subsequences the coefficients converge in the variational norms, so the zero-extension, strong recovery and norm-resolvent argument applies with the varying pulled-back coefficients as well. Use two fixed smooth seed vectors for the projection whose Gram matrix is positive definite, possible by density; take them supported away from the collar if desired by interior continuation and linear independence on an open subset. Normalize by the positive Gram square root. Thus the three real matrix entries and their derivatives converge uniformly. The contour still contains exactly the full two levels counting multiplicity.

Keep the true reflected-wall test of **receiver** as a strict inequality. The added sources in (AR16) on the fixed collar have bounded norm. Their transmitted contribution at the reflected plate centers is $o(1)$ as the distance increases, by the separated Green estimates and feedback of **illumination** as in the last paragraph of **cost10-pay**. After fixing the array, convergence with the same clearance holds on thickening, including for the bounded family of form sources by the weak-sequence proof used for the inverse. Leave a strict margin above $1/2$ at a corresponding exposed point.

Choose the approximations on both scales small enough for the preconditioned derivatives to stay within $1/2$ of the identity and the center defects less than one quarter of the respective radii. The contraction argument in the augmented spaces gives a regular zero. We may first fix the weak ball, then choose the stronger ball embedded in it, then take the approximations; uniqueness in the weak ball identifies the zeros. The auxiliary local data have disappeared. In (AR16), $Y^0_z$ is now the actual single-plane total, expressed in the reference coordinates on the unshifted physical material. At the zero, $T+v_*=Y$ everywhere on the support of $K_H$, so the complete variational equation is the true pulled-back equation, with the original incident coefficient one and no extra source. The same argument will apply after the smoothing below.

**airy-glue**

# Removing the exact bands from the physical material

## 1. A smooth perturbation with analytic open faces

The design (AR13) by itself has a defect for the eventual matching problem. Every fixed Fourier coefficient of the shape has an interval of exact zero near the seam. If equality forces the exposed graph analytic throughout its open collar, analytic continuation of each coefficient would remove the entire perturbation there. We now remove the exact support restriction on the **resulting** material, preserving the derivative estimates for the corrections.

Keep the fixed physical array and positive thickness of **airy-return** §4. Parametrize the whole reference wall by a sphere with parameters $\alpha$, longitude $\theta$ and latitude variable $\ell=\alpha_x$. As proved in **receiver**, we may arrange the collar parametrization in advance; take $U$ a positive constant times $\ell$ there, $A=0$. Its sign selects the side $x>0$ or $x<0$ since $g'(0)$ has positive imaginary part. Use constant parametrization in the collar under the finite controls $z$. The transported parametrization elsewhere is smooth in $z$. Denote by $p_{z,B}(\alpha)$ the actual embedding including the displacement (AR13), before smoothing. It is the reference embedding $p_z$ plus a term supported in the collar, independent of $z$, with the bounds (AR14) on the difference in the collar coordinates. In particular this difference is smooth off the equator with every fixed derivative bounded by a fixed power of $|\ell|^{-1}$ on both scales. The same holds for directional derivatives on the input balls.

Take the real integral operator
$$
 \mathcal S_\varepsilon p(\alpha)=
 \frac{\displaystyle\int_{\mathbb S^2} e^{-|\alpha-\alpha'|^2/(4\sigma)}
                                    p(\alpha')\,dS(\alpha')}
      {4\pi\sigma(1-e^{-1/\sigma})},\qquad
      \sigma=\varepsilon e^{-1/\sqrt{|\ell|}},\qquad \ell\ne0,           \tag{AR21}
$$
and its unchanged value at $\ell=0$. The denominator is the integral of the kernel, by direct polar integration. This defines a real analytic map of the position $\alpha$ on each open hemisphere even for a continuous $p$, by analytic dependence under the integral locally where $\sigma>0$. Put $\Delta=\mathcal S_\varepsilon p_{z,B}-p_{z,B}$. For $k,L$ arbitrary fixed nonnegative integers one has
$$
       \|\partial^k\Delta\|\le o_\varepsilon(1)|\ell|^L,\qquad
       \|\partial^k D_{z,B}\Delta\|\le o_\varepsilon(1)|\ell|^L . \tag{AR22}
$$
These bounds hold uniformly on the parameter balls, with the second norm on unit directions. The differences extend smoothly by zero on the seam.

Here are estimates for (AR22). In a finite collection of smooth rotating frames sending a fixed pole to $\alpha$, first keep $\sigma$ independent. Rotating the integration variable with the pole moves angular derivatives to the integrand. Near the pole use a cutoff to chord distance less than $|\ell|/2$ equal to one up to $|\ell|/4$, whose derivatives cost only powers of $1/|\ell|$. Subtract the constant value at the pole in this representation. The difference, also after fixed parameter derivatives and $k$ frame derivatives, is bounded by the chord distance times $C|\ell|^{-D_k}$ by the off-equator bounds. Any fixed number of applications of $\sigma\partial_\sigma$ to the normalized kernel preserves a first absolute moment at most $C\sqrt{\sigma}$; this follows by radial substitution and exponential decay. On the complementary region use the fixed integration variable and differentiate the kernel and cutoff, not the nonsmooth input, bounding the result by a fixed polynomial in $|\ell|^{-1},\sigma^{-1}$ times $\exp(-c\ell^2/\sigma)$. The same bound applies to transition terms of the cutoff. Substitution of $\sigma(\ell)$ costs only additional powers of $|\ell|^{-1}$ with the indicated logarithmic derivatives. These bounds imply (AR22), and its version for higher parameter derivatives, by the explicit exponential choice of $\sigma$. The exponent $1/2$ is intentional. The same smooth-approximation estimates would work with a power $2$, but an overly fast modewise return to the reference can independently obstruct genuine matching by sector uniqueness. No assertion of matching viability follows from using this slower power. Differentiability follows from the same estimates applied to parameter Taylor remainders, using the smooth dependence off the equator and in $C^0$ globally. The estimates are on every fixed smooth order for the **difference**, without claiming such a bound for $p_{z,B}$ on the equator.

## 2. Perturbation of the actual inverse, including the weighted rows

Represent the smoothed geometry as a smooth displacement $D_\varepsilon$ **after** applying $A\mapsto A+H$. Extend $\Delta$ off the unshifted reference wall by a fixed smooth transverse cutoff, constant along the coordinate $A$ wherever $H$ may be nonzero and equal to $\Delta(U,\theta)$ there. This extension can use the $A$ lines in the collar and an ordinary smooth tubular flow elsewhere: a transverse vector field can be interpolated on overlaps since the desired outward component is positive. Use the same transported extension under the finite controls, keeping it fixed in the collar, with support separated from the finite fluid points and the exterior sphere. It gives a diffeomorphism from the fixed reference neighborhood to its image for small $\varepsilon$. In particular $D_\varepsilon$ applied to the shifted boundary gives exactly (AR21). First pull the exterior variational form back by this diffeomorphism only, so the underlying wall for this step is the unshifted wall with the added $\Delta$. In the collar conjugate in the same reference coordinates as before (one may pull the physical multiplier back before applying the $H$ shift). Denote the resulting base operator by $L_\varepsilon$, its inverse by $R_\varepsilon$, the new unshifted total by $Y^0_\varepsilon$, and its form difference for the $H$ pullback by $K_{\varepsilon,H}$. Dependence on $z,B$ is understood. The comparison $T$ and all the projections in (AR18)–(AR20) are kept fixed.

The difference from the old operator $L_0$ has smooth coefficients, arbitrarily small in every needed fixed smooth order, and flat at the seam by (AR22). This remains true in first parameter derivatives. The unshifted fields are close in all required smooth collar and observation norms by ordinary continuous dependence and local regularity, and $Y^0_\varepsilon-T\in\mathcal Y$. Write $D_{\rm src}=K_H(T+v_*)$. The source contribution difference in (AR16) is exactly
$$
 R_\varepsilon (K_{\varepsilon,H}-K_H)(T+v_*)
       +R_\varepsilon (L_0-L_\varepsilon)R_z D_{\rm src}.         \tag{AR23}
$$
We claim this is small in $C^{m+N+1,\beta}$ in the chart with the requisite additional (AR15) bounds, also through one derivative in all the variables. In the first term, differences of the coefficients of $L_\varepsilon-L_0$ before and after the $H$ shift remain small and flat through the needed orders, by (AR14),(AR22) and comparability of $d_*$ before and after the shift. The derivatives away from the seam of $T+v_*$ through $m+N+3$ are bounded by fixed inverse powers of $d_*$ by (AR15). In the second term the same estimates apply to $R_z D_{\rm src}$ by (AR17) on the whole support near the seam. Away from the working chart it solves a homogeneous equation off the fixed source support and has the needed smooth bounds there. Consequently the new fluxes and mass products obey the improved estimates of (AR17) with small constants; use (AR22) with sufficiently large $L$. The estimates for $R_\varepsilon$ are uniform since the smooth coefficients are close, the inverses persist on the fixed truncated domain, and the jets of the operator are unchanged. Differentiating (AR23) gives the same result by the product rule and the differentiated smooth inverse identity. In particular all the local fields satisfy the defining jet relations of $\mathcal Y$ after subtracting $T$, and (AR19) applies to the differences. At the separated fluid points the same changes are small in the required norm. This checks the stronger row topology, which would not follow from mere $C^1$ approximation of the wall.

Both embeddings in the chamber calculation, also with their first parameter derivatives, are close in fixed $C^1$ norms by (AR22); use again the simultaneous two-chart pullback and the isolated projection. Therefore the augmented equation (AR20) admits a $C^1$-small perturbation to the smoothed physical model on both scales. Its zero persists with the two inverses bounded, by the same contraction argument. The strict reflected point reading remains above $1/2$, with a nearby corresponding wall point. The common exterior, chamber, positive volume difference and the topology of the material persist by transversality and the fixed margins. The incidence, phase, frequency and observation points were never parameters of this perturbation.

## 3. Smoothness of the actual wall

We justify the passage from a finite Hölder solution to a smooth one, including the extra seminorms and the nonlocal perturbation. On the tube use the $\theta$ translation by $\tau$ on $B$ and
$$
             v_*(A,U,\theta)\longmapsto
                        e^{-i\tau}v_*(A,U,\theta+\tau)
$$
on the local field. This leaves $T$ fixed and preserves the constrained spaces. It intertwines $\mathcal J,\mathcal D,\mathcal C$ with ordinary circle translations on their corresponding coordinates. The high cutoff and (AR13) commute with the translations. Conjugate the full augmented equation by these actions on the input and output, leaving finite coordinates unchanged. The translated finite normalization rows depend smoothly on $\tau$, as they involve finitely many Fourier coordinates only.

Here are details of smooth dependence of the conjugated equation on $\tau$ in the weaker Hölder spaces. Implement the rotation in the larger chart by angle $\tau$ times a fixed cutoff in the physical transverse meridian variables, equal to one on the closed working tube and all its relevant supports. Choose it even under $M$ and zero before leaving the fixed reference collar. Such a rotation preserves the unperturbed reference surfaces, commutes with reflection and leaves the separated points fixed. Any constant phase needed in writing the transformed local field can likewise be extended smoothly with a cutoff when conjugating a volume equation. The pullback is the identity at the exterior sphere. The unshifted inverse with $H=0$ is smooth in this parameter by smooth coefficients and the bounded inverse theorem in the variational spaces; its parameter derivatives satisfy the corresponding local estimates. On the working tube the unsmoothed operator is invariant under rotation. In particular the leading matrix from §3 of **airy-collar** is unchanged; the error bounds of §4 there apply after every fixed number of parameter differentiations, since the changes are supported away from the working tube. For chamber forms use the same change in both walls and smooth seeds, or transport the seeds by this change. Outside the support of the working displacement all fixed geometric data have smooth dependence and there is no differentiation of $B$ required.

For (AR21) write $p_{z,B}=p_z+p^{\rm loc}_B$. The second summand in the original Cartesian coordinates is equivariant under longitude translations on both input and position, with the compensating rigid rotation of the vector components, because the collar surface is a surface of revolution before displacement. It is extended by zero to the rest of the sphere. The kernel (AR21) has the same equivariance since $\ell$ is unchanged. Thus in the full translation zone the translations on $B$ in its contribution to $\Delta$ cancel exactly after conjugation, leaving only smooth rotations of vector components. The background $p_z$ is smooth. Where the translation cutoff varies, and on the complement away from the seam, $\Delta$ itself satisfies (AR22) and translations of $B$ in its definition can first be transferred to the argument and vector components of its local summand by the same global equivariance. This also applies to the chosen flat extension, which can use constant $A$ lines throughout the translation zone. Thus each fixed number of derivatives in $\tau$ costs only smooth coefficients off the seam and preserves all required flat estimates near it. The arguments of (AR17) and (AR23) apply to the conjugated maps with these derivatives. Equivalently, one can first conjugate on smooth inputs and pass to weaker norms on bounded balls, using the estimates as direct bounds on the conjugated operator formulas. This proves smooth dependence without assuming translation differentiability of unknown Hölder functions.

The strong solution has a continuous translation orbit in the weaker space. For ordinary Hölder norms this follows by interpolation. In (AR15), restrict first to a fixed positive distance from the seam and apply the same argument. For small distance the uniform weaker weighted bounds for the difference are $O(d_*^{1/2-1/4})$ by (AR15) on the stronger scale. The translated solution solves the conjugated equations. The implicit function theorem and local uniqueness on the weaker scale give smoothness of this orbit there, so every $B_i$ has all angular derivatives. Estimate (AR14) at every order applies, with appropriately higher constants, giving an actual smooth displacement flat to all orders along the seam. The final change (AR22) is also smooth and flat there. Thus (AR21) is a smooth embedded complete wall, analytic on each open hemisphere. These arguments require no analyticity across the seam.

## 4. Interpretation of the solution

At the regular zero, (AR16) in the smoothed coordinates is exactly the full physical scattering problem, as in **airy-return** §4. The smoothed unshifted pullback and the $H$-pullback have identity jets at the seam. This also eliminates any difference of the positive conjugating factors there. Since $v_*$ has zero jets through $N+1$, every true physical field derivative through order $N+1$ agrees there with the corresponding derivative of $\mathcal T$. In particular the complete complex pressure is zero and its transverse arclength derivative into the positive side of the wall is $e^{i\theta}$. All pressure derivatives up to order $N$ agree with the local target, in corresponding graph charts. Since $\mathcal T$ is even under $M$, the complex derivatives of $U-U\circ M$ vanish through order $N+1$ **at every seam point**, and all complex mirror derivative rows through order $N$ vanish there, including at $P$. In fact tangential differentiation along the seam of the prescribed transverse equalities is unrestricted. For example on any fixed finite subcone at the marked point the complex mirror reading is $O(r^{N+1})$, with a constant permitted to depend on the resulting material.

The finite sample readings are exactly the physical ones; the transverse and exterior clearances were retained. So were the pressure winding and the complete isolated chamber doublet. A point of the exposed reflected wall with $|U|>1/2$ remains an independent contradiction to equal far fields, since Rellich continuation would give zero there. In particular this result controls every prescribed **finite** order on an entire closed curve while it leaves the full matching question open. It neither constructs one material for unbounded orders nor gives uniform graph, inverse, pressure or far-field bounds in $N$. Scaling to any prescribed $k,d$ uses $X_{\rm phys}=k^{-1}P_{\rm rot} X$ with $P_{\rm rot}e_z=d$ as in **sharp-close**; pressures and derivatives scale by the corresponding powers of $k$, and the far-field column by $k^{-1}$ with argument $P_{\rm rot}^t\omega$.

## 5. Free flat terms in the analytic approximation

There is extra freedom in (AR21). Before solving the perturbed equations, one may replace the *output embedding* in that formula by
$$
              \mathcal S_\varepsilon p_{z,B}
                          +\varepsilon\,G(\alpha),               \tag{AR24}
$$
where $G$ is any preassigned smooth vector on the parameter sphere, analytic in each open hemisphere and flat on the equator. For instance one may take
$\exp[-(\log|\ell|)^2]\exp(\alpha_y+2\alpha_z)\,e_x$,
extended by zero at $\ell=0$. This term has infinitely many azimuthal modes and no bound $C\exp(-c|\ell|^{-a})$ with any $a>0$ along a fixed longitude. The conclusion about the lack of such a bound here concerns this additive term, not an implicit graph representation of the result. For the new $\Delta$ the proof of (AR22) only gains $\varepsilon$ times the corresponding bounds for a fixed flat function. Equations (AR23) and the perturbation argument are unchanged. In the conjugation argument $G$ has no unknown profile dependence and its translated derivatives satisfy the same flat bounds. Thus (AR24) is allowed, choosing $\varepsilon$ sufficiently small after $G$. In particular neither exact frequency support of the final chart nor an imposed rate of flatness of its non-axisymmetric part is a premise of the construction. A free term is not an independent change of the pressure or of the exterior incident wave. It also does not remove the strict distant mismatch proved above.

**cost14-price**

# Appendix to the Airy calculation. A sharp derivative cost at the comparison collar

This appendix concerns the linearized rows of **airy-collar**, at the fixed circular comparison (AR3a)–(AR5). It gives a necessary price for arbitrary row control. It puts no lower bound on the size of the special defects of a nonlinear construction.

## 1. Statement and normalization

Fix $N\ge1$ and use the exact Euler response with local wall datum
$-e^{i\theta}P(U)H(U,\theta)$ for $Y$, with $H$ real. Here $H$ is the displacement in the $A$ coordinate. The physical datum includes the conversion from $Y$. Use a cutoff identically one near the seam, supported in a slightly larger strip still inside (AR4). The rest of the datum $g$ can be arbitrary smooth complex data supported a fixed positive distance from the seam. One can also include finitely many fixed columns with smooth traces near the seam and coefficients $\zeta$. The domain outside the chart can be nonsymmetric. Keep the domain and columns fixed in this linear test.

Take $H$ smooth with zero transverse jets through $N+1$ on the seam. In the material version extend constantly in $A$ near the wall, or use a volume extension with the same vanishing jets as in (AR13). The material term $H T_A$ then has zero jets through $N+1$. This is a constraint on the allowed variations. We do not vary the contact jet or the reference field $T$ in this estimate.

Let $\mathscr J_N(n)$ be the column of Fourier coefficients at $n>1$ of the two real rows of (AR18) for the response, normalized by $h^j$, $h=1/n$, and put into the basis (AR8). Thus take
$$
 (h\partial_U)^a(1-h^2\partial_U^2)^l\partial_A
$$
at the seam on each of the two dephased real coordinates. This uses the sign in the paragraph defining the multiplier in (AR19), with the negative Euler datum. Call the two families $P_l^a,Q_l^a$ in real, imaginary order. Their minimum weights are $2l+1,2l+2$ respectively. Put $q=\lfloor N/2\rfloor$ and $d_N=q+1$. The bounds $0\le l\le q_a$ are
$$
  (q_0,q_1)=
   \begin{cases}(q,q-1),&N=2q,\\
                 (q,q),&N=2q+1 .
   \end{cases}                                                     \tag{AP1}
$$

For all sufficiently large $n$ there is a complex row vector $r_n$ with
$$
 c_N\le |(r_n)_{Q_q^0}|\le \|r_n\|\le C_N.
$$
There is a finite $K_N$ such that for integers $s\ge K_N$ and $0\le\beta<1$,
$$
 |r_n\mathscr J_N(n)|\le
 C_{N,s,\beta}\,n^{-s-\beta-d_N}
 \left(\|H\|_{C^{s,\beta}}+\|g\|_{L^1}+|\zeta|\right).              \tag{AP2}
$$
Use $C^s$ for $\beta=0$. One can equally use $\|B\|_{C^{s,\beta}}$ for the height term for the family (AR13). The estimate is for the exact outgoing map, with both signs of the input frequency allowed. We give the proof and the scope of its sharpness below.

## 2. A row of the scaled inverse

Write $L_n=\mathbf L_n$ for the **truncation** on the selected dual profiles in **airy-collar** through $J=4N+20$. Set
$$
  M(h)=\operatorname{diag}(h^{-w/3})\,L_n\,
                     \operatorname{diag}(h^{p/3}),
$$
using the row weights $w$ and the exponents $p$ of the selected columns, separately in the two parities. Its limit is the two invertible matrices from (AR2), with the factors of (AR10). Use the column $*=(a'=0,p_*=-q-1)$, and define
$$
 r_n=h^{d_N} e_*^t L_n^{-1},\qquad
 (r_n)_i=h^{d_N+(p_*-w_i)/3}(M(h)^{-1})_{*,i}.                     \tag{AP3}
$$
All displayed exponents are nonnegative. For $i=Q_q^0$ the exponent is zero. The limiting entry of the inverse there is nonzero by its cofactor. In block zero delete row $Q_q^0$ and column $-q-1$. The column $2q+1$ then has only the nonzero leading coefficient in row $P_q^0$. Expanding leaves (AR2) with parameter $q-1$, or the empty determinant for $q=0$. The other block is intact, including in the case of the two equal-size blocks for odd $N$. This proves the asserted two-sided bounds.

Consider a general input profile $\varphi$ with $t\varphi(t)$ zero through order $N+1$ at zero, at first of fixed compact support. A term in the reduced symbol of row $i$ has form
$$
    \mathrm{const}\ h^j (i\xi)^{a'}d^p,\qquad
              3j+p\ge w_i,\qquad p+a'\le 2l+a+1\le N+1.            \tag{AP4}
$$
The first bound is the weight count of (AR7)–(AR10). For the second, count both $d$ and $\xi$ with ordinary degree one and $dy$ with degree zero before taking the trace. Every insertion costs two degrees through $L_0^{-1}$ and gains at most one from a slow derivative term. A power $y^r$ lowers degree by $r$. The normal derivative gains one, and (AR8) gains at most $2l+a$. Reduction by $\xi^2=d^2-1$ cannot increase the degree.

Nonnegative even $p$ give local derivatives which vanish. By (AP4), all positive odd $p$ belong to the selected list for their own parity $a'$. Every unselected nonlocal term therefore has
$$
            p\le -q_{a'}-2\le -q-1=p_* .
$$
The last equality case in this inequality is possible for the smaller block at even $N$. For the selected moments of $t\varphi$, the truncated map is precisely $L_n$ applied to their vector, since the dual profiles kill all unselected moments through $J$. Thus $r_n$ on this part gives exactly $h^{d_N}$ times moment $*$. For an unselected term, (AP3) and (AP4) give the exponent bound
$$
       j+d_N+(p_*-w_i)/3\ge d_N+(p_*-p)/3\ge d_N .
$$
Consequently the truncation against $r_n$ is bounded by $C_N h^{d_N}$ times the sum of the absolute values of finitely many moments. This argument does not require any lower bound on the norm of an input in terms of its selected moments.

## 3. Locality and the two shifted modes

For this comparison use a bounded rotational tube in the actual fluid with a piece of its boundary equal to the chart wall over the full circumference. It can be made by rotating a smooth meridian domain with a flat bottom segment in $(U,A)$ coordinates and rounded ends beyond the local data. Keep the supports of those data and the seam strictly inside the common boundary patch. The tube is chosen thin enough to have first Dirichlet eigenvalue greater than one, by the one-dimensional Poincaré inequality in the thin direction, with bounded metric factors. Solve the tube Dirichlet problem there for the local physical datum and zero elsewhere.

After converting back to $Y$ in the observation chart, the difference between this response and the physical response to the local datum has every fixed smooth norm on a smaller seam neighborhood bounded by $C_l\|H\|_{C^0}$. Indeed cut off the tube solution inside the common chart, identically one near both seam and data, and zero near the artificial boundary. Its commutator is supported a fixed distance from the data and the seam. On that support the tube solution and its first derivatives are bounded by a constant times the $L^1$ norm of the data, by the smooth Poisson kernel off the boundary diagonal. The true outgoing zero-boundary inverse applied to this commutator has all the claimed local bounds by interior and boundary estimates. Equivalently the separated kernel bounds follow by taking the source normal derivative of the Dirichlet Green function, which is smooth up to the two separated boundary patches in both variables. The same separated kernel argument on the exterior applies directly to the far datum $g$. The incoming conjugate satisfies the conjugate estimates. Hence errors in the normalized rows, also after multiplication by $r_n$, are bounded for every fixed $L$ by
$$
 C_{N,L}n^{-L}(\|H\|_{C^0}+\|g\|_{L^1}+|\zeta|).                 \tag{AP5}
$$
This follows by integrating in $\theta$ by parts on the output. The constants need not be uniform as columns, separation distances, domains or $N$ change.

In the tube, the dephased complex response at $n$ uses only input $H_n$ at shifted mode $n+1$. Its conjugate at $n$ uses $\overline{H_{-n}}=H_n$ at mode $n-1$. The two real components use their half-sum and difference divided by $2i$ as in (AR10). No independence of the two conjugate coefficients has been introduced. All further mixing, including $n$ to $-n$ beyond this real-coordinate rule, is included in (AP5). This separation is needed even if only one positive-frequency output is tested.

## 4. Profiles whose rescaled support grows

Absorb the local cutoff into $H$. Write
$$
 \varphi_n(t)=\frac{P(t/n)}{t/n}H_n(t/n),\qquad
 b_n=\|\varphi_n\|_{C^{K_N}(\mathbb R)}.
$$
Use the smooth extension of the quotient. These profiles are supported in $|t|\le u_0 n$ with $u_0$ strictly less than the radius of the transverse chart cutoff of the parametrix. The datum after removing angle and sign is $h t\varphi_n(t)$, $t=U/h$. At zero, $t\varphi_n$ has all the vanishings in §2.

Each of the finitely many moments there is bounded by $C_N b_n$ uniformly in $n$ if $K_N$ is large enough. On $|t|\le 2$ use a fixed smooth cutoff and the Fourier decay from finitely many derivatives. On $|t|\ge1$ the inverse Fourier distributions of the symbols are smooth and rapidly decreasing, by taking sufficiently many derivatives in $\xi$ to get integrability, also after multiplication by any fixed power of $\xi$. This controls the integral against $t\varphi_n$ without a support loss.

For the parametrix remainder of (AR12), a loss of $n^2$ suffices. In fact
$$
  |\widehat{t\varphi_n}(\xi)|\le C_{K_N}n^2 b_n
                                      (1+|\xi|)^{-K_N}
$$
by direct differentiation and integration. Choose $K_N$ to dominate all polynomial degrees needed for the finite residual calculation through $l=N+2$ derivatives, in addition to the moment requirement. On the cutoff transitions with $A$ separated from zero the argument of (AR12) is unchanged with this loss. On transitions in $U$ near $A=0$, take the inverse kernel of each amplitude first, with phase $\xi(nU-t)$. The gap gives $|nU-t|\ge c n$. For each amplitude after removing the explicit powers of $h$, $r$ derivatives in $\xi$ are bounded by $C_r(1+|\xi|)^{D-r}$ with a fixed finite $D$, uniformly in $y\ge0$. Indeed differentiating $e^{-dy}$ and the polynomials in $dy$ has this property after absorbing powers of $dy$ into the exponential. The same holds for finitely many scaled spatial derivatives. Hence the kernels away from zero decay to arbitrary power by the preceding integrability argument. Integrate against $|t\varphi_n|$ at cost $C n^2 b_n$. This avoids differentiating a growing-support Fourier transform on these transitions.

The tube inverse with zero data consequently gives an error bounded in $C^{N+1}$ by $C_N h^{J-N-4}b_n$, using the relaxed bound after (AR12). This is $O_N(h^{d_N+1}b_n)$, also in the normalized rows. With (AP5) this proves
$$
 |r_n\mathscr J_N(n)|\le C_N h^{d_N} b_n+
 C_{N,L}n^{-L}(\|H\|_{C^0}+\|g\|_{L^1}+|\zeta|).                  \tag{AP6}
$$
For $j\le K_N\le s$ the $j$th derivative in $t$ costs $n^{-j}$, and a coefficient at frequency $n$ of the resulting wall derivatives is bounded by $C n^{-(s-j)-\beta}\|H\|_{C^{s,\beta}}$. This follows by angular integration by parts and, for $\beta>0$, differencing by $\pi/n$. Hence $b_n\le C n^{-s-\beta}\|H\|_{C^{s,\beta}}$. Choose $L>s+\beta+d_N$ to obtain (AP2). For (AR13) directly use $\varphi_n=\sum_i B_{i,n}\varphi_i$ in (AP6) and the sup norm bound on $H$ from (AR14). In this fixed-profile case one does not need $s\ge K_N$ when using the coefficient norm, provided the displacement and its jets are defined as in (AR13).

## 5. Consequences and limitations

Prescribe at $n$ the target $n^{-s-\beta}e_{Q_q^0}$ in normalized coordinates and its conjugate at $-n$. For arbitrarily large $n$ its unnormalized components have uniformly bounded $C^{s-j,\beta}$ norms for $s\ge\max(K_N,N)$. Any realization, even with all other output frequencies left free, costs at least $c_{N,s,\beta}n^{d_N}$ in the norm on the right of (AP2). On increasing the regularity of the target by $l$ derivatives the same test divided by $n^l$ gives the lower cost $c_{N,s,\beta}n^{d_N-l}$. Thus no derivative loss bounded independently of $N$ can work for right inverses on arbitrary rows in these scales. The exponent is sharp for the diagonal calculation by (AR11). On the dual profile $*$ with unit positive Fourier coefficient and its real partner, the tested exact response is $h^{d_N}+O_N(h^{d_N+1})$ by §§2–4, with the sign convention of §1.

In (AP5) the rapidly decreasing estimate is for bounded far inputs in the indicated norms, or after increasing $L$ for polynomially growing inputs of fixed exponent. It cannot discard a family of arbitrarily expensive new columns or a shrinking separation without further estimates. The conclusion concerns a fixed linear comparison and arbitrary normalized targets. It does not obstruct special correlated defects, unbounded derivative losses in a smooth topology, a change of the contact jet, or a nonlinear construction by another mechanism. In particular it does not decide infinite-order matching for the actual single plane wave.

**arc-design**

# Freeing the wall coefficients on a proper open seam arc

## 1. Claim and conventions

Use the physical setting of **airy-collar** with the same fixed circular seam of radius $b$, reference solution (AR3a), mirror $M$, frequency one and actual incident $e^{iz}$. In this chapter the integer $L=24$ labels a threshold for the induction, unrelated to any array distance. The integer $m$ now indexes a transverse degree, not an azimuthal number or the fixed Hölder order in (AR13). The azimuthal Fourier number is $n$.

Fix any proper closed arc of positive length containing the marked point in its relative interior on the seam. There is a single legal physical material whose two open sides are analytic and for which the complex mirror difference has zero jets **of every order at every point of this arc**. The complex pressure on the entire seam vanishes, with transverse arclength derivative $e^{i\theta}$. The crossing stays orthogonal along the entire circle. The positive-volume difference, connected common exterior, connected room, isolated full real doublet at one and arbitrary prescribed finite prefix of both complex readings at the actual visible endpoints are retained. There is a strict reflected-wall mismatch away from the seam. Thus this is an infinite-order construction and not an equal-field counterexample. No upper bound of type (10) is claimed.

We give the proof in several steps. The reference field supplies finitely many low jets. Starting at transverse degree $L$, the wall Taylor coefficients are variables and higher symmetric field jets are not prescribed. The opening in the arc is used to solve a mean condition. The higher real and imaginary coordinates are those of the field after local multiplication by a known angular factor. This is only a convenient basis for *both* coordinates, not a moving phase in the measured scalar.

Use the coordinates $A,U,\theta$ of (AR4), and the physical coordinates
$$
       a=(\rho-b-x)/\sqrt2,\qquad u=(\rho-b+x)/\sqrt2 ,
      \qquad t=\rho-b .
$$
Thus reflection interchanges $a,u$ and $a=b A+O_2,\ u=b U+O_2$. Here $O_j$ means vanishing to transverse order at least $j$ along the whole seam. The formal pressure jets will be read using $F+iW=e^{-i\theta}\sqrt{\rho}\mathcal U$ in physical coordinates before any change by $A\mapsto A+H$. Equation (AR5) in undeformed conformal coordinates has $\partial_\theta$ replaced by $\partial_\theta+i$. In $a,u$ it has scalar principal part $\partial_a^2+\partial_u^2$ in the two transverse variables and potential
$$
                1+\rho^{-2}(\partial_\theta^2+2i\partial_\theta-3/4).
                                                                    \tag{B1}
$$
We use the real reference $V$ of (AR3a) in this basis.

## 2. The one scalar per degree, and the angular mean

For any such real field $Z$ write
$$
     l_j(Z)=[t^{j-1}]\,\partial_x Z\big|_{x=0}
$$
at each fixed $\theta$, where the brackets take the Taylor coefficient including the factorial. If all lower transverse degrees of both components are symmetric up to the orders entering the right side of the recurrence (B1), the antisymmetric part of the homogeneous term of degree $j$ is harmonic in $a,u$. It has zero value on the diagonal and the indicated derivative determines it, by planar harmonic Cauchy uniqueness. In particular, given that $F$ is symmetric through $m-1$ and $W$ through $m+1$ on an open arc, imposing $l_m(F)=0$ gives symmetry of $F$ through $m$. This then allows $l_{m+2}(W)=0$ to impose symmetry through $m+2$ on $W$. Lower coefficients which vanish on an open arc may be differentiated in $\theta$ there. Symmetry through infinite order extends to the endpoints by continuity.

Choose a smooth real $\chi_*$ supported off the chosen closed arc, separated from it, with normalized mean one. Use the actual circle, with mean $\langle f\rangle=(2\pi)^{-1}\int f$. Set
$$
        \mathcal I f=\partial_\theta^{-1}
                          (f-\langle f\rangle\chi_*),
                                                                    \tag{B2}
$$
where the primitive on the right has mean zero. This bounded map gains one Hölder derivative. At each stage the two target equations on the whole circle are
$$
                  l_m(F)=0,\qquad \mathcal I l_{m+2}(W)=0 .        \tag{B3}
$$
Thus there is no artificial condition on the mean of the second scalar; (B3) makes it zero on a neighborhood of the target arc. We impose $F-V=O_L$, $W=O_{L+2}$ on the whole circle by a low system below. In this system the surface displacement starts at order $L-1$. The orders of $F,W$ suffice to start the symmetry induction. The material need not have the entire wall jet of (AR3a).

## 3. Limiting two-dimensional matrix

Two independent profile coordinates at stage $m$ will supply the two coefficients of a planar homogeneous harmonic $T_{m+1}$ of degree $m+1$. The leading increments in the dephased fields in the conformal variables are
$$
          F_m=(T_{m+1})_A,\qquad
          W_{m+2}=- A\,\partial_\theta T_{m+1}.                    \tag{B4}
$$
Here and until the analytic estimates below, the formulas describe a prospective linearization; no application of flat Cauchy data to the actual curved wall is assumed. Normalized physical transverse coordinates give additional nonzero factors $b^{-m}, b^{-m-2}$ in the two leading rows. The nonsingular linear changes back from $A,U$ in lower orders will be tracked.

On the two-dimensional space of planar harmonics of degree $m+1$, the real functionals
$$
             l_m(T_A),\qquad l_{m+2}(-A T)
                                                                    \tag{B5}
$$
in the flat coordinates are independent. If the first is zero, $T_A$ is symmetric. Then $\Delta_{A,U}(A T)=2T_A$ is symmetric, and the second forces $A T$ symmetric. Thus $T=U Z$ with $Z$ symmetric, and both $U Z$ and $A Z$ are harmonic. Subtract their equations multiplied by $A$ and $U$ to see that $Z$ is radial. A radial polynomial for which $U Z$ is harmonic must be constant, by $Z''(r)+3Z'(r)/r=0$. Here $Z$ has degree $m>0$, so it vanishes. This proves independence. By (B2) the second limiting coordinate in (B3) reads the second functional minus its mean. We can take the profile combination corresponding to the second functional to have mean zero. The first is unrestricted. Both input functions then have exactly the same regularity as the two target functions.

**arc-multiplier**

# Uniform seam estimates for narrow annuli

Throughout, $L=24$, $m\ge L$, $p\ge m$ is an integer and the norm exponent is $p+\beta$, $\beta=1/2,1/4$. Constants here may depend on the finite orders. Fix the smooth reference central inverse in **airy-collar**, in the chart (AR4). Put $\langle n\rangle_*=\max(1,|n|)$. Let the pressure symbol refer to the positive conormal row $\partial_A$ in the coordinates of (AR5) on the negative Euler datum, as in (AR18). The inputs and outputs are dephased as in (B1).

## 1. The narrow profiles

Fix a smooth real compactly supported profile $\varphi$ on the real line. In this chapter it is allowed to meet zero with leading power $s^{m-1}$ or else to vanish in a neighborhood of zero. Use a fixed transverse cutoff $\gamma$ smooth and one around zero. Write
$$
 d_n=\epsilon/\langle n\rangle_*,\qquad
 H_{\epsilon,f}(A,U,\theta)=
     \frac{U}{P(U)}
       \sum_n d_n^{m-1}\varphi(U/d_n)\gamma(A/d_n)
                                      f_n e^{in\theta},            \tag{B6}
$$
where $f\in C^{p+1-m,\beta}$ is real. The actual $H$ will include the sum of two such inputs per degree. We take $0<\epsilon<1$ sufficiently small that all supports lie well inside the fixed collar.

Here are precise norm conventions for any integer $k\ge1$. Write $\mathcal B^k$ for the norm consisting of $C^{k,\beta}$ and
$$
       \sup_{d_*>0}d_*^{\,j-\beta}
               \|\partial^{k+j} Z\|_{0,\beta;\mathcal D}^*,
                  \quad 1\le j,\qquad
       \|g\|_{0,\beta;\mathcal D}^*=\|g\|_\infty+d_*^\beta[g]_\beta.
                                                                    \tag{B7}
$$
Take only the finitely many orders up to a specified maximum; the balls and distances are as in (AR15). When comparing different $k$ the maximum **total** order is kept the same unless specified. All estimates between these spaces are on a fixed tube, with ordinary estimates away from the seam.

At each fixed $\epsilon$ the map in (B6) is bounded into $\mathcal B^p$, with zero jets below $m-1$. More importantly,
$$
             \|H_{\epsilon,f}\|_{\mathcal B^{p-2}}
                   \le C_{p,m}\epsilon^{\,1-\beta}\|f\|_{C^{p+1-m,\beta}}
                               \qquad(p=m).                       \tag{B8}
$$
Here is a proof. Localize the input to a dyadic band $R\ge1$ by smooth Fourier cutoffs, including a bounded low band. Its sup norm is at most $C R^{-(p+1-m+\beta)}\|f\|$. In that band a derivative of order $j$ in space of the output has bound
$$
          C_j \epsilon^{m-1-j} R^{j-p-\beta}\|f\|,
$$
and is supported where $d_*\le C\epsilon/R$. This follows by the same two frequency integrations by parts as (AR14), since each derivative of the amplitude with respect to frequency costs $R^{-1}$ on its support; the factor $U/P(U)$ is smooth. Summing through $j=p$ gives the ordinary derivative bounds; the Hölder difference at the top order follows by using the next derivative for bands below $\epsilon$ divided by the distance and direct bounds above that frequency (including the low band). For $j>p$ sum to $C\epsilon/d_*$ to obtain the bound $C\epsilon^{m-1-p-\beta}d_*^{p+\beta-j}$, with the scaled Hölder bound by one more derivative. For $j=p-2$ and $p=m$, the ordinary Hölder bound costs at most $C\epsilon^{1-\beta}$, summing the band estimates after interpolation with one more derivative. For $p-2<j\le p$ the ordinary derivative bounds times $d_*^{j-p+2-\beta}$ are at most $C\epsilon^{1-\beta}$ by the support, with the corresponding scaled seminorms by the next bound. The same argument works above $p$. The jets follow by convergence of the lower derivatives. This proves (B8), also for each prescribed finite maximum order.

## 2. The retained low rectangular system

For low rows use the boundary values $\partial_U^j\partial_A$ of the pulled-back, conjugated, dephased field, with
$$
            R_j:\ 0\le j\le L-2,\qquad
            I_j:\ 0\le j\le L.                                   \tag{B9}
$$
Here $R,I$ mark real and imaginary parts. Use the projection $\mathcal C_L$ constructed as in (AR18)–(AR19) for these rows, as follows. For each parity $a=0,1$ set $q_a=\lfloor(L-a)/2\rfloor$. Omit row $\tau^{q_a}\mathcal F$ and column $2q_a+1$ in (AR2). This minor is invertible since the omitted column had only that one nonzero entry. Keep the remaining columns $p'$ (the letter $p$ continues to denote regularity). Thus the transformed real rows (AR8) have $l\le q_a-1$, the imaginary rows $l\le q_a$. Use the same normalized truncation and dual profiles off zero for this rectangular-in-order system, which is square in the number of unknown coefficients. Write $\mathbf D_n$ for the matrix before inversion. Its inverse satisfies (AR11) with
$$
                         d_L=L/2+1=13 .
$$
Use this inverse after the $|n|^{-j}$ normalizations and the constant changes of basis, and an identity at low frequencies as before. Then (AR19) holds with the rectangular product on (B9), $\mathcal C_L$ in place of $\mathcal C$ and $d_L$ in place of $d_N$. In particular $\mathcal C_L$ is one-to-one and has a distributional inverse preserving smooth functions. Let $H_{\rm low}$ denote the (AR13) inputs for this matrix. These have zero jets through $p$ on the seam for $C^{p,\beta}$ coefficients.

We record an additional consequence of the weight count of (AP4). For the real rows here $p'+a'$ is at most $L-1$, and for the imaginary rows the same is true: the first insertion odd in the shift uses the inverse of $L_0$ and no $\xi$, losing at least two ordinary degrees. Thus every positive odd power belongs to the selected list in its parity. All polynomial terms give zero against data vanishing to order $L$. Every unselected nonlocal term has $p'\le-q_{a'}-2$. For a term $h^k(i\xi)^{a'}d^{p'}$ of a row of weight $w$ one has $3k+p'\ge w$ in the notation of **airy-collar**. Multiplication by the inverse costs at most $C h^{(p''-w)/3}$ into selected column $p''$, and $p''\ge-\lfloor L/2\rfloor-1\ge p'$. Thus every unselected contribution after this multiplication has a bounded coefficient. All selected moments through the defining truncation are exactly multiplied by $\mathbf D_n$ before inversion. This calculation applies to the **moments** of arbitrary profiles, not just the dual profiles. Higher terms than the defining truncation, selected or not, already contain a factor of higher order than the inverse loss.

## 3. Uniformity in the two frequency scales

Let $\mathscr L H$ denote the first material variation $R_C K'_0[H]T$ at the fixed central inverse and comparison, in dephased chart coordinates. The leading normal rows of this variation are those of its Euler part, since $H$ in (B6) or (AR13) is constant in $A$ near the bottom at each fixed input frequency and the local material term is $H V_A$. More precisely, for (B9) this correction has zero indicated jets: it is real and starts at degree $m$ for (B6). In reading additional physical Taylor rows below, the material term is explicitly removed, regardless of degree. We give estimates for the Euler part, denoted by $\mathscr E H$. All are estimates for a **fixed** central smooth domain, and include its complete outgoing inverse.

We need (AR7) with uniform error when the transverse profile itself has arbitrarily small width. Use physical frequency $\xi$ dual to $U$, $\lambda=(\xi^2+n^2)^{1/2}$, and a smooth cutoff to $\lambda\ge1$, equal to one for $\lambda\ge2$. In (AR7) the same derivation with small parameter $\lambda^{-1}$, variable $y=\lambda A$, angular number $n+\epsilon_1$ ($\epsilon_1=\pm1$), and factor $e^{i\xi U}$ gives, after division by $\lambda^2$,
$$
 \partial_y^2-1+2i\lambda^{-1}(\xi/\lambda)\partial_U
 +\lambda^{-2}\partial_U^2
 -[(n/\lambda+\epsilon_1/\lambda)^2 v(y/\lambda,U)
                   -(n/\lambda)^2]
 +\lambda^{-2}w(y/\lambda,U).                                     \tag{B10}
$$
The recursion now uses $e^{-y}$ and its polynomial multiples. At each order coefficients are smooth on the unit circle of joint directions with bounded derivatives. Thus for the $j$th transverse normal row, on the positive profile (meaning that the Euler boundary datum carries a minus), we have a homogeneous expansion with real-coordinate leading symbols
$$
   R_j:\ (i\xi)^j\lambda,\qquad
   I_j:\ (i\xi)^j \frac{n}{i\lambda},                             \tag{B11}
$$
of orders $j+1,j$ respectively. Subsequent terms decrease by integer orders. Indeed the constant perturbation $2\epsilon_1 n/\lambda^2$ changes the decaying impedance at first order by half this amount. Terms independent of the shift do not enter the second row. For $n>0$ these homogeneous terms at $(\xi,n)$ agree exactly, after division by $n^j$ and the original datum normalization, with (AR7) expanded at $h=1/n$ and $\xi_{\rm old}=\xi/n$. This follows either by the dilation of the normal variable or by uniqueness in the recursion at each joint direction. For $n<0$ use conjugation of the real operator.

Here is a uniform remainder justification. For any required fixed $k$ use sufficiently many orders of (B10), for example $J'>4(k+L+10)$. Use the same collar cutoff as in (AR12). Each mode is integrated against the Fourier transform of its original boundary profile $G_n(U)=d_n^m g(U/d_n)f_n$, $g(t)=t\varphi(t)$. Away from the cutoff transitions, the interior residual and its derivatives through $k+2$ are bounded before integration by $C(1+\lambda)^{k+3-J'}$, by the Taylor remainder calculation of (AR12). For $\lambda<2$ the omitted low-frequency boundary trace has smooth norm controlled by $C_k\sum_{|n|\le 2}\|G_n\|_1$; it may be corrected by a smooth compactly supported trace lifting using the same spatial cutoff. The transition where $A$ is separated from zero has exponential decay in $\lambda$. For the transition with $U$ separated from the supports of all $G_n$, integrate the inverse Fourier kernel first and integrate by parts in $\xi$ to any desired order. Each derivative after removing $e^{i\xi U}$ lowers the joint order by one, with uniform bounds for the polynomial factors in $\lambda A$ times $e^{-\lambda A}$. This gives arbitrary decay in $1+|n|$ in terms of $\|G_n\|_1$, with no cost for derivatives of the rescaled profile. Equivalently insert a frequency cutoff, integrate by parts, and pass to the limit off the diagonal. We have
$$
           \|G_n\|_1\le C d_n^{m+1}|f_n|.
$$
Summing and using the fixed inverse on the residual gives $O(\epsilon^{m+1})\|f\|$ in $C^k$ for the Euler error on the working collar, also for each finite set of separated observations. Here $k$ can be chosen larger than $2p+3L+10$. The approximation is local and vanishes near those observations. This argument proves the expansion for all required output norms, including after the low preconditioner; it does not rely on truncating angular modes of the actual exterior.

For $n\ne0$ away from the bounded cutoff frequencies, integration of any one homogeneous symbol $a_\nu$ of order $\nu$ against the profile gives
$$
 d_n^{m-\nu} f_n\, (2\pi)^{-1}
         \int_{\mathbb R} a_\nu(v,n d_n)\widehat g(v)\,dv.         \tag{B12}
$$
For fixed sign of $n$ the integral depends on $\epsilon$ only. For $\nu\ge0$ it is bounded, for $\nu=-1$ the bound is $C(1+|\log\epsilon|)$, and for $\nu<-1$ it is $C\epsilon^{\nu+1}$ by radial comparison near zero. These bounds, with the cutoff at $|v|\asymp d_n$, apply to the finitely many small frequencies as well; at $n=0$ the imaginary principal symbol is zero. Consequently each coefficient bound with its indicated power of $|n|$ is an operator bound on the corresponding Hölder spaces, by the dyadic multiplier argument. An omitted smooth low-frequency portion for fixed $n$ costs $O(\epsilon^{m+1})$. We use operator norm throughout, not convergence for individual Fourier polynomials only.

For (B9) one must also apply $\mathcal C_L$. For large $n>0$ express the finite symbol expansion in (AR7) normalization using $t=nU$. The datum is
$$
     n^{-1}\,n^{1-m}\epsilon^m g(t/\epsilon) f_n.
$$
Through the defining truncation for $\mathbf D_n$ the argument following (B9) gives bounded coefficients multiplying every nonlocal moment, in addition to $n^{1-m} f_n$. This also holds for the added higher terms in (B10). The coefficients obey the dyadic derivative bounds of order zero since they are bounded rational functions of $1/n$. The moments are bounded by $C\epsilon^{m-(L-1)}$ by $p'+a'\le L-1$ and the integrable rapid decay of $\widehat g$, using $(1+\xi_{\rm old}^2)^{1/2}$ in the moment. Local terms vanish since $g$ vanishes through order $m-1$. Together with the bounded-frequency estimates and the smooth error already proved, this gives
$$
      \|\mathcal C_L\mathcal J\mathscr L H_{\epsilon,f}\|_{C^{p,\beta}}
                  \le o(1)\,\|f\|_{C^{p+1-m,\beta}} .             \tag{B13}
$$
The lifting of the raw (B9) data also tends to zero in the seam norms used in the next section, including the extra derivative for the imaginary component as indicated there.

## 4. The top pair and the old equations

For $R_j$ through $m-1$ use the row norm $C^{p-j,\beta}$, and for $I_j$ through $m+1$ use $C^{p+1-j,\beta}$. By (B11)–(B12) the real rows through $m-2$ tend to zero in these norms. The imaginary principal term contains $n d_n$ as a factor in the integrand of (B12), apart from the denominator $(v^2+(nd_n)^2)^{1/2}$. For $j\ge1$ the integral of the remaining factor is bounded, and for $j=0$ at worst logarithmic; for $n=0$ the term is absent. Thus all imaginary rows through $m$ tend to zero as well. These conclusions include the higher symbol terms by (B12). In particular the lift of (B9) may be taken small in ordinary $C^{p+1,\beta}$ for its real component and $C^{p+2,\beta}$ for its imaginary component, using the recurrence and Taylor lifting detailed below. The real data in that recurrence enter the imaginary part only through a tangential derivative with a gain of two transverse powers.

For the two last rows define
$$
        C_\varphi=(2\pi)^{-1}\int_{\mathbb R}
                               (iv)^{m-1}|v|\widehat g(v)\,dv .
$$
Their limits, in operator norm in the respective spaces, are
$$
       R_{m-1}= C_\varphi f+o(1),\qquad
       I_{m+1}= C_\varphi \partial_\theta f+o(1).                 \tag{B14}
$$
For the second equality use $(iv)^{m+1}/(i|v|)=i(iv)^{m-1}|v|$ and $d_n^{-1}n d_n=n$. Convergence of the principal constants holds by dominated convergence, uniformly in the two sign classes for $n\ne0$. The largest subleading imaginary symbol has degree $m$, so **its crude bound from homogeneity alone need not tend to zero** in the last row. All homogeneous imaginary symbols vanish at $n=0$, term by term. Indeed at angular fraction zero, the factors $(n/\lambda\pm1/\lambda)^2$ coincide in (B10). Thus by smoothness on the unit circle the term of degree $m$ is bounded by $C |n|\lambda^{m-1}$ and contributes $O(\epsilon)$ times an order zero multiplier in the last row. This includes any slow $U$ derivatives or metric factors in the recursion. All lower terms already have a positive power of $\epsilon$ (possibly with a logarithm). This proves (B14). The coefficients $R_j,I_j$ here denote derivatives, not divided Taylor coefficients.

The trace of the Euler field at $A=0$ is real, with transverse degree-$m$ term $-[s^{m-1}]\varphi(s)\,U^m f(\theta)$ and no lower terms. The ordinary recurrence of (AR5) for the Euler field now proves that all its real coefficients through degree $m-1$ and imaginary coefficients through degree $m+1$ tend to zero in $C^{p+1-k,\beta}$ and $C^{p+2-k,\beta}$ respectively for degree $k$. In fact each increase by two transverse orders uses at most two angular derivatives in the same component, and at most one from the opposite component. The same recurrence gives the two leading terms (B4) with errors tending to zero in these norms. Choose the harmonic homogeneous $T$ of degree $m+1$ with $T_A$ the harmonic of degree $m$ determined by the two limiting real data. Such $T$ exists uniquely by integrating homogeneous harmonics (differentiation in $A$ is an isomorphism between the two positive adjacent degrees). The degree $m+2$ imaginary increment solves
$$
                  \Delta_{A,U} Z=-2\partial_\theta T_A,\qquad
                  Z(0,U)=0.
$$
The field $-A\partial_\theta T$ has these properties, and its mixed derivative $\partial_A\partial_U^{m+1}$ at zero is $\partial_\theta\partial_U^{m-1}\partial_A T_A$ by harmonicity of $T$. This is exactly (B14). The conformal coordinate change then gives the stated physical factors in (B5). Only lower, vanishing errors enter from the nonlinear terms of the fixed coordinate change.

Choose one $\varphi$ equal to $s^{m-1}$ near zero times a cutoff, and a second supported in $1<s<2$ with $C_\varphi\ne0$. For the latter use the off-diagonal kernel of $|D|$ on the line, $-1/(\pi t^2)$ at $t\ne0$, and its $(m-1)$st derivative. This kernel follows by differentiating the Poisson kernel $a/(\pi(a^2+t^2))$ in $a$ at zero with negative sign. A nonnegative nonzero profile there suffices. Thus arbitrary real data in the two-dimensional space for $T$ can be prescribed by a fixed nonsingular real matrix acting on the two functions. Absorb the nonsingular matrix in (B5) and the physical scalings into this same choice. Write the two coordinates as $f_1,f_2$, where $f_2$ has mean zero. After application of $\mathcal I$ the limiting new pair is exactly
$$
                 (f_1,f_2)\ \in\
  C^{p+1-m,\beta}\times C^{p+1-m,\beta}_{\rm mean\ 0}.             \tag{B15}
$$
All old pairs of degrees $L\le j<m$ tend to zero under this linear addition in their respective $C^{p+1-j,\beta}$ norms.

For completeness the same mappings, without any smallness claim, hold for each **fixed earlier** profile of index $i$ at each stage $L\le i\le m$ with input $C^{p+1-i,\beta}$. For these use (B12) at that fixed positive width with $i$ in place of $m$ for the datum scaling. The symbols for the real and imaginary normal rows have order at most $j+1-i$ and $j-i$ on the input. The real bottom trace at degree $k$ has order at most $k-i$. Thus the same recurrence gives the same bounds for all jets read through the indicated orders. For the (AR13) low profiles use $i=1$ and fixed width with profiles supported off zero; this just expresses their datum scaling $1/|n|$. These proofs apply with any fixed larger regularity order and to first variations, and use smooth approximations in weaker norms to identify the bounded maps on ordinary Hölder spaces. The Euler coordinates here are used for the singular linear term only; full field and surface composition are checked separately.

**arc-low**

# A low system allowing later changes of the wall jet

Use **airy-return** with the following spaces and projections, identifying local fields and local operator inputs and outputs with their dephased versions. The physical experiment is unchanged.

## 1. Weighted multiplication and the two-order allowance

At integer index $p\ge L$ use (B7) with maximum total order
$$
                    D=p+1+d_L=p+14 .
$$
This $D$ is distinct from the schedule shift. Thus $\mathcal B^D=C^{D,\beta}$. Use maximum $D-1$ for fluxes, $D-2$ for strong sources. Use $C^{p,\beta}$ on the low profile coefficients and $C^{p+1-i,\beta}$ on each additional function at degree $i$ in (B15). The total displacement $H$ is the sum of (AR13) for the low rectangular matrix and finitely many (B6). It is $O_{L-1}$, belongs to $\mathcal B^p$ and has the following bounds at a new stage $p=m$:
$$
       \|\delta H\|_{\mathcal B^{p-2}}=o(1),\qquad
       \|\mathcal J\mathscr L\delta H\|_{\rm low}
        +\|\mathcal C_L\mathcal J\mathscr L\delta H\|_{C^{p,\beta}}
                                                  =o(1).          \tag{B16}
$$
Here $\delta H$ is the entire new term on bounded input balls, the limit being $\epsilon\downarrow0$ in (B6). The low jet norm uses $C^{p-j,\beta}$ on real rows and $C^{p+1-j,\beta}$ on imaginary rows of (B9). These are **separate** controls from (B8),(B13),(B14). The weaker displacement norm alone need not even define the highest row. These linear bounds include derivatives in the new variables. At fixed width the maps are bounded also for $p>m$.

We use two elementary norm facts. First, if factors belong to $\mathcal B^k$ through a common fixed maximum and each vanishes to order $l\le k$, their product belongs to $\mathcal B^{k+l}$ if this order does not exceed the maximum. In derivatives through order $k+l$ terms with at most $k$ derivatives on each factor have the ordinary Hölder bounds. If $k+j$ derivatives land on one, the other vanishes to order at least $j$. The scaled estimates on the balls give $O(d_*^\beta)$ and bounded Hölder seminorm for each such term. Extend by zero on the seam and use comparison to projections on the seam when the distance between two points is not small compared to $d_*$. These extensions are derivatives by difference quotients or integration along limiting off-seam lines. For higher derivatives use the same product rule: a derivative of order $i$ through $k$ has scaled bound $C d_*^{\max(l-i,0)}$, higher ones have $C d_*^{k+\beta-i}$. If both exceed $k$ the summed exponent is at least $k+l+\beta$ minus the total order. This proves the weighted estimates as well. A smooth bounded factor costs no regularity. One may instead multiply a rough coefficient in $\mathcal B^k$ by a fixed smooth factor vanishing to order $l$ without assuming vanishing of the rough coefficient. These are continuous multilinear estimates.

Second, a smooth fixed uniformly elliptic zero-Dirichlet inverse on form sources with $\mathcal B^k$ fluxes and mass terms gives $\mathcal B^{k+1}$ on the working tube through the corresponding maximum. The support is separated from its artificial boundaries. The ordinary estimate is the local Schauder bound with the variational inverse. For additional estimates subtract the solution Taylor polynomial of degree $k+1$ at a nearest seam point, zero on the flat bottom. Its equation matches the strong source through degree $k-1$. Subtract that source Taylor polynomial too; the ordinary Hölder remainder and the bounds (B7) give on the ball the scaled estimate $C d_*^{k-1+\beta}$ before the equation factor $d_*^2$. The difference from applying the operator to the solution polynomial has at least this same scaled bound by Taylor estimation of the smooth coefficients. Scale and apply the higher local estimates of (AR17). This proof does not require zero higher jets of the source. Smooth bounded perturbations with a controlled inverse and the smooth flat changes of (AR23) obey these estimates too.

## 2. The precise jet conditions

Use $\mathcal J$ in (B9) and define the following two closed spaces of tube fields. Their regularity index will be specified when used. They have zero bottom trace.
* The output space $\mathcal Y$ requires zero jets of the reference dephased equation through order $L-3$ real and $L-1$ imaginary, using (AR5) with $\partial_\theta+i$.
* Its subspace $\mathcal X$ requires zero field jets through $L-1$ real and $L+1$ imaginary.

The trace $\mathcal J$ on $\mathcal Y$ has kernel $\mathcal X$. Indeed the same normal recurrence as in (AR18) works, with the imaginary orders needing the real orders two lower, because their only coupling is the first angular derivative. Construct $\mathcal D$ by the Taylor convolution of **airy-return** §2 after dephasing. It realizes the rectangular jet data in $\mathcal Y$ and recovers that jet identically. For ordinary $C^{D,\beta}$ input the corresponding trace orders are $C^{D-1-j,\beta}$ in both coordinates. For the low norm of (B16) the lift is bounded in $\mathcal B^{p+1}$ for the real component and $\mathcal B^{p+2}$ for the imaginary component, with maximum $D$: to recover imaginary coefficients of degree $k$ the real contribution uses at most $k-l-1$ angular derivatives of a degree-$l$ real coefficient. This proves the extra derivative; higher weighted derivatives follow from the convolution as before. Denote $I-\mathcal D\mathcal J$ by $\Pi$.

A trial field $\mathcal V$ has $\mathcal V-V\in\mathcal X$, so in particular $\Re\mathcal V=O_2$, $\Im\mathcal V=O_{L+2}$. For the pulled-back response (AR16), $Y-V\in\mathcal Y$. We verify the orders for $A\mapsto A+H$. In the pullback of (AR5) the real flux difference coefficients are $O_{L-2}$. The mixed coefficients between $\theta$ and a transverse variable are $O_{L-1}$, since they either vanish or have a factor $H_\theta$. These properties also follow by writing the transformed angular derivative as $\partial_\theta-H_\theta(1+H_A)^{-1}\partial_A$. Coefficient derivatives in $\theta$ preserve transverse vanishing through the orders used here, as seen termwise in the finite Taylor jets. The real strong source is $O_{L-2}$, from a flux with $\nabla\Re\mathcal V=O_1$. The imaginary strong source from $\Im\mathcal V$ has more vanishing than needed. For the contribution from the gauge commutator on the real part, the terms have the forms
$$
 \partial_i(L_{i\theta}\Re\mathcal V),\qquad
                  L_{\theta i}\partial_i\Re\mathcal V
$$
up to constants. For transverse $i$ the coefficient is $O_{L-1}$; for $i=\theta$ it is $O_{L-2}$ and angular differentiation does not lower transverse order. Thus the imaginary source is $O_L$ in jets. At $p=L$ it is enough to differentiate through $L-1$ in the imaginary part. The derivatives involving $H$ of nominal order $L+1$ multiply $\Re\mathcal V=O_2$, so the weighted bounds give zero on the seam. Equivalently use the product estimate of §1 on a differentiated coefficient and a vanishing field. The same count holds for the linearized source on $V$ and after flat smooth perturbations. For the unshifted field the assertion follows from homogeneity in the original tube with unchanged operator jets. This proves the output assertion.

## 3. Splitting off the singular linear part

Keep one fixed reference inverse for $\mathscr L$ throughout; take the original central inverse in the matched chart before adding plates. Changes separated from this chart act on supported sources by an operator smooth in the chart, as in (AR12) and **airy-return** §4. For the regular unknown use
$$
   v\in\mathcal X\cap C^{D,\beta},\qquad
   \mathcal V=V+\Pi\mathscr L H+v,\qquad
   Y=Y^0_z+R_z K_H\mathcal V,\qquad
   \mathcal R=Y-V-\mathscr L H.                                  \tag{B17}
$$
Here $R_z,K_H$ incorporate the smooth base perturbation of (AR23) when applicable; the unknowns in it are evaluated before the $H$ shift. We use the same $R_z$ for the separated observations, rotating back from local coordinates in all real physical evaluations. The equations retained through every stage are
$$
     v-\Pi\mathcal R=0,\qquad
     \mathcal C_L\mathcal J(\mathscr L H+\mathcal R)=0,\qquad
     \mathscr Z=0,                                               \tag{B18}
$$
with the full chamber and prefix variables of (AR20) and the finite normalizations below. At a zero, $\mathcal V=Y$ on the support, by injectivity of $\mathcal C_L$, so these really solve the full physical problem.

We give the regularity and small-change estimates for (B17)–(B18). At fixed widths, $\mathscr L H$ is in $\mathcal B^{p+1}$ by §1 applied to the linear form coefficients times $\nabla V=O_1$, as in (AR17). In the dephased imaginary component it is in $\mathcal B^{p+2}$. In fact the linear source there has flux a coefficient times $V=O_2$ and strong terms a coefficient times $\nabla V=O_1$. These belong respectively to $\mathcal B^{p+1}$ and $\mathcal B^p$ by the same argument, through the required maxima. The coupling term from the real component has only one derivative, hence is also in $\mathcal B^p$. Apply the local estimates on a slightly smaller chart. On the artificial sides and top the solution has the required estimates by separation. In particular the low lift is defined also at $p=L$. The corresponding weaker bound for the full $\mathscr L H$ in $\mathcal B^{p-1}$ uses only $\mathcal B^{p-2}$ for $H$. With the **separate** low-jet control of (B16) this gives a weak bound for $\Pi\mathscr L H$ in $\mathcal B^{p-1}$, tending to zero on the new input.

Write the terms of $\mathcal R$ other than the smooth unshifted difference as in (AR17):
$$
 (R_z-R_C)K'_0[H]V
   + R_z\{(K_H-K'_0[H])V+K_H(\Pi\mathscr L H+v)\}.              \tag{B19}
$$
For now $K'_0$ denotes the reference derivative with no smoothing. The terms are bounded and smooth in the **strong output** $C^{D,\beta}$, using just the weaker shape and low jet controls in (B16), the norm of $v$, and fixed finite controls. Indeed the flux coefficients of $K_H$ belong to $\mathcal B^{p-3}$ on the weaker bound and vanish to order $L-2$. Their nonlinear Taylor remainder has at least two such factors with smooth dependence on the small first derivatives. The gradient of $\Pi\mathscr L H+v$ lies in $\mathcal B^{p-2}$ and vanishes through order $L-2$. Thus the product rule of §1 with $k=p-3$, $l=16$ gives $k+l=p+13=D-1$ for the required flux norm. Terms of lower differential order have at least the same bounds. The variational inverse and local estimates give $C^{D,\beta}$. These are smooth maps on open sets with small $C^1$ displacement: to verify this for the rational coefficients, the weighted norms form a multiplication algebra by Leibniz, and the differentiated reciprocal formula gives the same bounds for a denominator bounded away from zero. Local power series in increments give all fixed derivatives. These estimates apply on bounded neighborhoods with fixed lower bounds on denominators. The separated difference of inverses in the first term is controlled in arbitrary fixed smooth norms from the weak form-source norm.

With (AR21)–(AR24) included, (AR22) still holds for the smooth difference, though the old embedding itself is no longer flat relative to its reference. The proof uses only the polynomial bounds for derivatives off the equator, now from (B7),(B8),(B6), and a $C^0$ bound globally. Every fixed higher weighted order of the shape needed for that proof is available, including beyond $D$: choose the maximum in (B7) for the **shape input** as large as needed. Bounds at the new stage still tend to zero in that extended weak norm by (B8). Thus the differences in (AR23) still give small smooth changes in (B19) through $C^{D,\beta}$, with first derivatives, by the flat factors there. Explicitly one applies the flat coefficient times the weak field estimated through total order $D$ and uses the weights to obtain the ordinary flux order $D-1$. In the changed linear form term the flat coefficient is evaluated also at $A+H$, whose transverse distance is comparable to $d_*$ by smallness of the first derivative. The same arguments treat all fixed input derivatives. The difference $Y^0_z-V$ is smooth in these controls with the unchanged equation jets. The finite observations separated from the chart and the chamber entries in $\mathscr Z$ require only the separated estimates, the weak form-source bound, and $C^1$ dependence of the simultaneous pullback. Hence the equations are well defined with the stated norms.

In particular the entire system (B18) changes by $o(1)$ in $C^1$ on adding the new inputs of (B16) on bounded balls at $p=m$. For $\mathcal C_L\mathcal J\mathcal R$ use the strong remainder with (AR19), since $D-1=p+d_L$. For the linear preconditioned part use (B13) directly. This conclusion does not require the unpreconditioned highest row of an arbitrary weak field to be small.

## 4. A regular starting solution

Here are the changes needed in the physical realization of **airy-return**, §§3–4. Start with no (B6) profiles, $p=L=24$, both indicated exponents, the fixed tube and central geometry of (AR3a). Fix the visible schedule and its shift as in the preliminary receiver, with any desired finite prefix. Choose the working tube and supports small enough to avoid these finitely many points. Include the finite normalizations in (B18) as specified below. The new equations and estimates, even with $p$ as small as $L$, are (B9) and (B16)–(B19).

At the auxiliary center take the unshifted field equal to $V$ in the tube, unshifted local field zero near the three distant control supports and endpoint derivatives zero. Use the true central resolvent, exact two-level contour and actual chamber equation. Use the same rule as in **airy-return** for varying the unshifted data and canceling column pairs. With $H=v=0$ all equations are satisfied. The partial derivative in $v$ is the identity in the first component and zero in all the other components. The derivative of the low row block in the low inputs is
$$
                 \mathcal C_L\mathcal J\mathscr L H_{\rm low}.
$$
In fact at this center $R_z=R_C$ and the remainder (B19) has zero differential in $H,v$. The material term has zero low jets. By the rectangular minor at (B9), the proof of (AR11)–(AR12) and (AR19) gives the high Fourier projection plus a compact map with range in the closure of smooth functions. Take the parametrix order and the threshold large enough for the finite exponents at this step. The retained truncated matrix defining $\mathcal C_L$ is fixed from then on. At higher regularities simply continue the expansion farther for the **estimate**, keeping the same multiplier. Every extra term beyond the defining truncation has a gain of at least one angular derivative after applying that multiplier, as does the smooth error. This works for each fixed large regularity without increasing the threshold. The finite omitted frequencies can be kept as null inputs.

The finite deficiency argument in **airy-return** §3 works with this change of row counts. Specifically the three controls give the three spectral entries independently, the endpoint readings are separated and arbitrary, and each smooth low target after inversion of $\mathcal C_L$ is a jet of a smooth prescribed wall pressure. The different top orders of the two coordinates are allowed: set missing real degrees to zero before multiplication by $e^{i\theta}$ and conversion to physical normal units. The open cap of plane columns exhausts those smooth targets in the required topology. The compact remainder, finite-codimension and two-scale argument gives a finite list of columns and the same normalizations on both scales. We take these linear normalizations in low coefficients and finite controls. This gives an invertible derivative on both spaces.

Fix nested small inverse-function balls on the two scales. Apply **airy-return** §4 with smooth approximation orders chosen larger than $D+2L+10$ here. In particular the separated change in $R_z$ acts on the **whole** bounded form source in (B17) with arbitrarily high fixed accuracy in the tube, including first derivatives, so after subtracting the fixed linear term the accuracy is in $C^{D,\beta}$. For the low projection use (AR19) with $d_L$, and for the field residual use the bounded $\Pi$ on the strong output. The weak form bounds and the compactness of the shapes and their variations in $C^1$ used in the thickening argument follow from §1. Hence the two contractions apply, first for the finite actual plate and tube realization and then, near its regular zero, for the smoothing (AR21)–(AR24) by §3. These are fixed positive choices, made once. Keep $G$ fixed, possibly zero. The two solutions agree by uniqueness on the weaker ball, and both derivatives are invertible. We retain strict margins for the geometry, isolated projection and exposed-point test, in particular the actual modulus strictly above $1/2$. This returns to one physical incident $e^{iz}$ on one finite body. There are no more illumination choices during the induction. Integer regularity lifting, including smoothness at this first zero, is proved next.

**arc-induct**

# Regular induction and simultaneous passage to all orders

## 1. Evaluation of the two additional equations

Use the real spaces and two Hölder exponents of **arc-low**. We consider each finite system containing (B18), the same finite normalizations and (B3) for consecutive degrees $L$ through $m$, possibly with the additional finite parameters and endpoints described below. Take $p\ge m$. In the formula for (B3) use the trial (B17) even away from a zero. First undo the material coordinate change in its transverse jets, then read in the undeformed physical coordinates of (B1). The smooth change (AR23) is flat and contributes no term to this jet operation, including in the positive and phase multipliers used there. The same holds for its derivatives in the parameters. The inverse of the direct change preserves $\theta$. It affects the real and imaginary coordinates separately.

Here are the mapping properties, including the lowest index $p=m$. For a transverse homogeneous term of degree $k$, real and imaginary field coefficients used here have regularity
$$
 C^{p+1-k,\beta},\qquad C^{p+2-k,\beta},                           \tag{B20}
$$
respectively, by (B17), including the lifting. We need degrees at most $m$ and $m+2$. The change $A\mapsto A+H$ has identity first jet. The coefficients of degree $l\le p$ of the correction in its formal inverse belong to $C^{p-l,\beta}$ and vanish for $l<L-1$. This follows by inversion of polynomials to successive orders, since all operations are at each fixed $\theta$. A correction coefficient of degree $l$ entering a real term of degree $k$ must have $k\ge l+1$ because the field starts in degree two. For an imaginary term it must have $k\ge l+L+1$ because the field starts at degree $L+2$. Consequently all the required products are defined in (B20). This is a finite polynomial operation on jets, justified for the eventual smooth solutions by the chain rule. In particular, when $p=m$ it uses no nonexistent order $m+2$ derivative of the displacement. It gives the old and new rows (B3) at degree $j$ in
$$
 C^{p+1-j,\beta}\times C^{p+1-j,\beta}_{\rm mean\ 0},              \tag{B21}
$$
by the gain of one derivative in (B2). The field of a physical zero obeys (B1) in the physical fluid.

Now keep all earlier widths fixed and add the two new shape functions of degree $m$ at width $\epsilon$. The trial change at fixed old variables is exactly $\Pi\mathscr L\delta H$. Through the required jet orders, the contribution of $-\mathcal D\mathcal J\mathscr L\delta H$ is small by (B16) and the lifting estimates. In the real part undoing the change of coordinates subtracts the degree-$m$ term of $\delta H V_A$, which cancels the material correction of the central linearization. Indeed this is the only new degree at most $m$ affected directly by the inverse shift: all terms where the new displacement acts on a term of degree above two, or is multiplied by another displacement in the inverse, have larger degree. The quadratic of the trial is exactly that of $V$. In the imaginary part a direct action of this new displacement cannot occur through degree $m+2$. The earlier inverse shift can also act on the increment of the linear field, but these extra terms use only lower degrees of that increment, small by (B14) and its recurrence. The estimates remain true after one parameter derivative on fixed bounded neighborhoods, since the jet products are continuous multilinear operations and the quadratic jet is fixed on the entire trial space. The fixed physical coordinate change is analytic and its higher terms likewise act only on lower degrees. Thus on the **complete nonlinear trial equation** at $p=m$ the earlier rows of (B3) have change $o(1)$, while the new pair has change
$$
                    (f_1,f_2)+o(1)                               \tag{B22}
$$
in (B21), with the errors small in $C^1$ of the inputs on those neighborhoods. This is where allowing the wall coefficients to vary matters. A displacement with all jets zero would supply just the one independent off-center moment in (B14).

## 2. Persistence of the enlarged zero

Assume the earlier system has a smooth zero $x_0$ with invertible derivative on both scales at $p=m$. Write that system as $S(x)$, and the new pair at zero new input as $Q(x)$. The limiting system on adding the new inputs $f=(f_1,f_2)$ is
$$
                   (S(x),Q(x)+f)=0 .                             \tag{B23}
$$
Its derivative at $(x_0,-Q(x_0))$ is triangular with bounded inverse on both scales. In particular the center for $f$ may be very large. First choose fixed bounded balls containing this center, and smaller regular inverse neighborhoods around it, on the two scales. By (B16)–(B19) and (B22) the actual equations converge to these equations in $C^1$ there. The same is true with a fixed finite number of earlier physical observations in the tube, as detailed below. With the radii fixed, take $\epsilon>0$ sufficiently small. The elementary contraction with the inverse of the limiting derivative gives regular zeros near the center on both scales, identical by weak local uniqueness. For instance require the preconditioned derivative difference from the identity less than $1/2$, and the preconditioned center defect less than $1/4$ of the radius. The old variables may thus be changed arbitrarily little at $p=m$ and the total change of displacement made arbitrarily small in $C^{m-2,1/2}$ by (B8). This includes re-solving every old equation. Regularity at higher integer indices for the next application will be established without any smallness in these higher norms.

## 3. Interior observations and angular translation

Here and below one may keep any finite set of additional endpoints at fixed visible points strictly inside the working tube. The added shape columns for these are smooth finite-dimensional terms of (B6) supported off the seam at each fixed step. The initial prefix is still read as in (B18). For definiteness we give two equivalent conventions for the added points at each fixed stage. On the manifold of the other equations with the field and low equations solved, (B17) is the actual field. Therefore we can read at the true inverse image on the trial (B17), or use the actual total at those physical points computed by a separate full physical solution operator at the same shape, independently of $v$. The second is a choice of extension of the residual off the solved manifold. Use this second convention to lift regularity. It does not change the Schur complement in the new finite unknowns, since that is computed on the manifold where they agree. More generally at a zero the two sets of row derivatives differ by bounded linear combinations of the field and low residuals. Indeed their linearized field discrepancy is obtained by solving the full variational equation on the trial defect, as follows.

Compare the trial with $Y$ on the entire working tube, including off the support of $K_H$. Throughout that tube
$$
  \mathcal V-Y
       =(v-\Pi\mathcal R)-\mathcal D\mathcal J(Y-V).              \tag{B24}
$$
The second term is reconstructed from the preconditioned row by $\mathcal C_L^{-1}$ and lifting. For the row operation between the two endpoint conventions only a low regularity, such as $C^2$ near the fixed points and $C^1$ on the support, is needed. To see boundedness, for the inverse multiplier on $C^{p,\beta}$ use the entries of $\mathbf D_n$ (orders $\le0$) and at most $j$ lost derivatives for the $j$th raw row. These data give a $C^{p+1,\beta}$ lift for both components even at $p=L$. The true field minus $Y$ solves the full pulled-back problem with a form source given by $K_H$ on $Y-\mathcal V$ (up to the convention for the difference). In fact subtract $L_z Y=L_zY_z^0+K_H\mathcal V$ from the true equation with $L_z-K_H$ to obtain right side $K_H(Y-\mathcal V)$. To compare with the trial at any of the new observation points, add back $Y-\mathcal V$ from (B24). Normal readings are bounded by the variational and local estimates. The coefficients, coordinate evaluations and inverse are taken at a fixed smooth zero when linearizing (B24), and derivatives of the comparison operators multiply zero residuals. This gives the row operation. The new convention for fixed additional points is smooth in the inputs: use an alternative wall extension on this separate solve, vanishing near those finitely many fixed points, with diffeomorphism on a neighborhood of the current shape. Such coordinates exist by taking normal extensions of the difference from that fixed smooth wall in a sufficiently narrow tubular neighborhood. A standard variational inverse followed by interior estimates on the fixed point balls applies. In particular the change of these equations under a new displacement is small in $C^1$ of inputs by the weak shape estimate and the smooth difference in (AR22).

Use the proof of **airy-glue** §3 for angular translation. In the dephased coordinates translate $v$ as well as every functional shape coordinate by $\theta\mapsto\theta+\tau$. Real finite parameters are left fixed. Translate the field and row outputs, leaving scalars fixed. These are bounded invertible actions on both exponents at every fixed index. We claim that the conjugated system in these spaces is smooth in $\tau$ jointly with its unknowns, including at non-smooth inputs. Here we use the full physical evaluation convention of the preceding paragraph.

In the working tube (B6) and the fixed high cutoffs commute with the rotation. Each fixed finite shape column after conjugation has smooth dependence, as does the cutoff $\chi_*$ in (B2). The preconditioner, lift and projection commute in the dephased coordinates. For $\mathscr L$ the conjugation changes only smooth coefficients separated from the working tube, so its change there is smoothing, with all fixed numbers of $\tau$ derivatives, by the same separated inverse argument as for (B19). In particular the singular term used in (B13) and (B22) is unchanged. The gauge, inverse charts, (B20) and physical Taylor operation have the stated equivariance or smooth transformed coefficients. The chamber, the perturbed inverse and the fixed smoothing obey the same proof as in **airy-glue** §3. There the local summand of the embedding now also contains (B6), equivariant by the same Fourier translation, with the off-equator bounds used in (AR22). Each fixed number of parameter derivatives of the conjugated maps has the estimates of (B19) with possibly different constants. In particular the derivative in $\tau$ need never fall on an untranslated unknown.

For precision in the chamber equation, use a forward extension from fixed seam charts of the two simultaneous embedding displacements. Both vanish on the fixed intersection. In coordinates $(a',u',\theta)$ of the reference transverse pair with sheets $a'=0,u'=0$ write the displacements in Cartesian vector coordinates as $E_1(u',\theta),E_2(a',\theta)$. Use
$$
    \chi(a')E_1(u',\theta)+\chi(u')E_2(a',\theta)
$$
as ambient displacement there, with $\chi$ smooth and one near zero. On each wall the other term vanishes exactly. Use local cutoffs and a partition of unity to join to individual fixed extensions on the separated parts. Use the analogous small relative deformation around the unshifted central chart and the fixed positive-thickness body for the finite controls. This gives a simultaneous diffeomorphism by $C^1$ closeness and is linear in the embedding changes. In a conjugated system do it with the reparametrized embedding changes on both walls, chosen with the same longitude shift near the seam and with the fixed reference rotation removed by the ambient rotation there. This uses only smooth fixed maps and pointwise operations on the varying embeddings. Pulled-back form coefficients use first spatial derivatives and pointwise matrix inverses. Thus all required parameter derivatives exist without differentiating an inverse varying finite-regularity graph as a map into its own spatial regularity class. Smooth interior seeds suffice in the contour projection.

For the additional finite observations the separate exterior solver permits a rotation in its change of variables that acts fully on the collar **wall** and is zero on all the fixed observation balls. More explicitly parametrize the reference complete wall by the same sphere as in (AR21). In its domain perform the inverse longitude shift on the entire support of the profile columns, interpolating smoothly to the identity away from that support within the analytic collar. Compose the wall at the shifted unknowns with this reparametrization. In the full-shift region all translated rough functions cancel and only rotations of smooth coefficients, of the background and of the vector components remain, as in (AR22). The interpolation region is separated from the support, and its smoothed tail has the same property by the global equivariance and smoothness there. Extend the difference of the resulting embedding from that at the fixed center by the narrow extension of the preceding paragraph. This choice needs no rotation of the independent physical observation points. The variational coefficients and the true readings are smooth in $\tau$ and inputs. This also avoids requiring infinitely many derivatives of moving-point evaluation on any fixed finite-order field space.

## 4. Lifting a regular zero and its inverse

Suppose the finite equations have a common zero regular at $p$ on both exponent scales. The strong zero has a continuous angular translation orbit in the weaker exponent by ordinary Hölder interpolation. This orbit solves the conjugated system. By §3 the implicit function theorem and local uniqueness make the weak orbit smooth. All angular derivatives of the functional shape coordinates now exist continuously by the distributional identification of the translation derivatives. Hence (AR13) and each fixed (B6) are smooth through the seam by their estimates with arbitrary larger indices. The physical material is smooth by (AR22), and its total field by Dirichlet regularity. Equation (B17) at the zero gives a smooth $v$, since the fixed linear map and lift on these inputs are smooth. In particular the finite solution itself lies in every higher integer space.

We prove invertibility also at $p+1$. Fix either exponent. Write $\mathfrak A$ for the derivative at this smooth zero, with domain and range as above. It is bounded on each higher scale by the estimates already proved. For data $y$ of index $p+1$, solve $\mathfrak A x=y$ at index $p$. The conjugated derivative
$$
             \mathfrak A_\tau=T_{\rm out}(\tau)
                       \mathfrak A\,T_{\rm in}(-\tau)
$$
is smooth near zero in operator norm at $p$ by §3 applied along the smooth zero orbit. Its inverse is uniformly bounded there. Thus
$$
  \|T_{\rm in}(\tau)x-x\|_p
       \le C\big(\|T_{\rm out}(\tau)y-y\|_p
                     +|\tau|\|x\|_p\big)
       \le C'|\tau|\|y\|_{p+1}.                                   \tag{B25}
$$
This is just the difference of the two linear equations. Bounded angular difference quotients give one more angular derivative at index $p$ by passing to a distributional limit. Indeed on each compact chart one can first take limits with a lowered Hölder exponent and then pass the original Hölder bound pointwise on all pairs. This avoids any differentiability premise for translations at the top Hölder exponent. In particular the **shape** unknowns now belong to index $p+1$.

For the regular field unknown $w=\delta v$ in $x$ we have $w,\partial_\theta w\in C^{D,\beta}$. Its equation takes the form
$$
              w-\Pi R_z K_H w=h,\qquad h\in C^{D+1,\beta}.       \tag{B26}
$$
Here $R_z,K_H$ include the already fixed smoothing at the solution, with smooth coefficients. All terms in $h$ except the given first row arise by differentiating the regular remainder in the shape or finite inputs. They have the indicated extra order by (B19) at index $p+1$ just proved available for those inputs. For $Z=R_z K_H w$ the field and its angular derivative lie in $C^{D,\beta}$ by the local estimates and the same conjugation, or by differentiating the equation with a cutoff rotation. Consequently $\mathcal D\mathcal J Z$ lies in $C^{D+1,\beta}$: a row of order $j+1$ has its value and its angular derivative in $C^{D-j-1,\beta}$, and the lift uses these circle norms. The required equation jets for $Z$ hold since $w$ belongs to the constrained trial difference space.

Now $w-Z=h-\mathcal D\mathcal J Z$ is of class $C^{D+1,\beta}$. Apply the smooth base operator to this equation, using the equation for $Z$. The left side becomes the smooth, uniformly elliptic pulled-back operator on $w$, with zero bottom trace and right side in $C^{D-1,\beta}$. Ordinary local interior and Dirichlet boundary estimates give $w\in C^{D+1,\beta}$ near the support, including up to the seam. Near the artificial edges $Z$ already solves the smooth homogeneous equation in an enlarged chart, so the full closed tube is covered. This proves existence in the stronger domain. Injectivity follows by restriction and the bounded inverse theorem completes the step. Repeat at every required integer. There is no infinite product of inverse estimates.

## 5. Construction of one physical limit

Start at the regular solution of **arc-low** §4. Use §4 above at this first zero. At each step $m\ge L$ one may first insert a finite set of pairs as in **sp15-arc-pairs**, or none. Where pairs are inserted use the equivalence (B24) and the separate physical solver after each insertion. That chapter gives the same regularity hypotheses for the zero before adding the new degree. Apply §§1–2 and §4 for the degree, then repeat. The argument without insertions is independent of that chapter.

The order of choices matters. Fix the finite geometry at the starting solution and choose a small open neighborhood of its embeddings retaining a common compact scale, an embedded one-sided sphere, the complete transverse intersection and the signs of both sides, the true exposed test with a margin, and the isolated contour of rank two. The intersection is fixed by the seam position and tangent, a uniform transverse sign near it and compact separation elsewhere. Use a fixed visible cone and small radial segment at the marked point by the same local tangent and second derivative bounds, with the finite prefix kept in the visible component by its clearance. The material and fluid topologies, connected room and connected common exterior persist by the simultaneous pullback for transverse surfaces. Choose a positive volume lower bound, for example half the starting symmetric difference. These neighborhood requirements use at most fixed low norms and strict inequalities, also for the exposed point by continuity of the true physical solution. All subsequent adjustments can be confined to it.

At step $m$ bound the sum of changes of displacement in $C^{m-2,1/2}$ and changes of finite geometric controls by, for example, $c\,2^{-m}$ in the fixed reference chart norms (decrease further if necessary). For a step with insertions split the allowance between the two operations. This is possible by (B8), (B23) and the finite insertion argument. The small fixed $c$ and individual allowances may ensure that the closure stays in the stated neighborhood. Thus the unsmoothed embeddings and the controls converge in each fixed smooth order. Smoothing is performed with the **same** positive parameter after the entire input displacement at every step. The convergence continues in every smooth order by (AR21)–(AR22), or directly by the integral estimates for the difference with uniform smooth bounds in each finite order. The limiting wall is real analytic on both open hemispheres, with exactly the prescribed crossing. No flatness to the analytic comparison is required for the direct shift.

By continuity of the simultaneous pullback the chamber has the exact isolated full doublet. Variational continuity and local Dirichlet estimates for the pulled-back solutions give convergence through each fixed order to the actual physical total of the smooth limit. For example truncate at the same outer sphere, use persistence of the inverse of the limit problem there, then apply the smooth local estimates to the difference equation in each chart. Each old equation therefore passes to the limit at all its fixed points, or along the whole seam for each fixed jet. In particular the pressure is zero there and its transverse arclength derivative is $e^{i\theta}$ by (AR3a)–(AR5), since the necessary low wall and field orders were retained. The finite prefix retains both complex zeros for every pair. This count refers to the two endpoints of each scheduled pair.

For the limit the order induction of **arc-design** §2 now applies to (B3) on the chosen arc. All orders of the complex mirror difference vanish along it, including at both ends. The conjugating factor $e^{-i\theta}\sqrt\rho$ is even in $x$ and nonzero on this whole chart, so the result holds for the original complex field, hence for every **fixed** scalar projection, in particular phase one in (9). The exact field on the exposed reflected point still has modulus greater than $1/2$, so the full far fields differ. The result is compatible with single-point critical uniqueness only because no estimate of type (10) has been obtained. Scale, direction, pressure and far fields transform as in **airy-glue** §4. This completes the all-order construction.

**sp15-arc-pairs**

# Inserting actual complex endpoint pairs during the arc construction

This chapter is an optional addition to **arc-design**, **arc-multiplier** and the low system and regular induction for (B3). It uses the old equation **at its solved physical body**, with its regular inverse. It does not add any new illumination or change the sampled rays. The new endpoints form an adaptively sparse table. The result does not prescribe an arbitrary pre-existing infinite table.

## 1. Statement and insertion point

For each step of the arc construction prescribe any finite number of directions of the given schedule, with repetitions allowed, and any lower cutoffs for the corresponding indices. Empty steps are allowed. One can add at that step a pair on each listed direction, with indices beyond the prescribed cutoffs, retaining every previously solved equation. At the final single physical limit the complex mirror-normal derivative is zero at **both** endpoints of every added pair. One may also start with the separately given fixed finite prefix. In particular every direction can occur infinitely often. The added indices can be taken so late that the sum of \(j^{-c}\) over the added table converges for every \(c>0\).

Insert one finite group just **before** raising the previously solved transverse order from \(m-1\) to \(m\), at an arbitrarily large finite \(m\ge L=24\). Use the regular old system already on the scale \(p=m\), with both exponents \(\beta=1/2,1/4\). Numbering of transverse degrees, angular modes and profile widths is as in (B6). At every old zero the real and imaginary components of
\[
                  F+i W=e^{-i\theta}\sqrt{\rho}\,U_A
\]
satisfy symmetry through degrees \(m-1\) and \(m+1\) on the target arc respectively. Here \(U_A\) denotes the physical total on the true material, and \((x,\rho,\theta)\) are **physical** coordinates. Use \(\theta=0\) at the marked point and the frame \(e_t=e_z,\ e_s=e_y\) of the construction. All calculations apply after translating the angular origin and the angular control functions consistently. At actual points of the mirror the two readings
\(\partial_x F,\partial_x W\)
vanish simultaneously if and only if \(\partial_x U_A=0\). The multiplier is independent of \(x\) and nonzero. No choice of phase discards a coordinate.

The old system is used with the following properties of the arc induction.

* Its derivative in the old variables is an isomorphism on the two stated scales, with the fixed finite normalizations and any previously inserted endpoints included. The old field trial in pulled coordinates has the form
\[
             V+(I-\mathcal D\mathcal J)\mathscr L H+v_{\rm reg},
                                                                    \tag{SE1}
\]
where \(\mathcal J\) denotes (B9), \(\mathscr L\) is the unperturbed central linear term of **arc-multiplier** and \(v_{\rm reg}\) has at least ordinary \(C^{p+14,\beta}\) regularity in the working chart. In particular one can evaluate new interior observations on this trial. At a zero it is exactly the physical pullback. The finite observations outside this chart continue to use the full physical response.
* The nonlinear estimates for the regular remainder use the weak \(\mathcal B^{p-2}\) shape bound of (B8), including the fixed higher weighted derivatives in (B7). The linear low terms and older scalar rows use (B13)–(B15). These estimates hold on fixed small old neighborhoods with first derivatives, and after conjugating by small angular translations with any fixed few parameter derivatives needed below. The old regular solution can be lifted to higher integral scales as in the arc induction. No uniform inverse bound in \(m\) is used.

We verify below the additional translation, scale and finite-reading assertions needed to reapply this induction. In particular the new observations are fixed physical points, even if their coordinates in the changing chart vary.

## 2. Actual scales and the added variables

Suppose \(k\ge1\) pairs are to be inserted, on specified directions \(\lambda_{r_i}=\pi/[12(r_i+1)]\), \(1\le i\le k\). Choose distinct numbers \(s_i\in(1,2)\). For a small common \(\delta>0\) write the actual mirror point on direction \(\lambda\) at radial increment \(t=\rho-b=b\sqrt2\,\delta s\) as \(X_{\delta,\lambda}(s)\). Along this ray the distance \(u\) from the marked point solves
\[
    \rho^2=b^2+2b u\cos\lambda+u^2,\qquad
    \theta_{\delta,\lambda}(s)
          =\arctan\frac{u\sin\lambda}{b+u\cos\lambda}.
\]
Thus \(u=b\sqrt2\,\delta s/\cos\lambda+O(\delta^2)\) and the angle is \(O(\delta)\) in every fixed \(C^l([0,3])\) norm. The whole interval of angles used lies in the interior of the chosen arc. The actual points with \(s>0\) sufficiently small in physical scale are in the visible fluid by the uniform transverse geometry.

With \(D\) the original sample shift, select \(j_i=2^{r_i}(2l_i-1)\) for each direction so that at the two exact distances
\[
             u_i^v=(D+(2j_i+v)^{1/3})^{-1},\qquad v=0,1,
\]
the scaled coordinates \(s_i^v=(\rho(u_i^v)-b)/(b\sqrt2\,\delta)\) both tend to \(s_i\) as \(\delta\downarrow0\). This follows by rounding the exact continuous index for \(s_i\) in the indicated progression. For each fixed group, \(j_i\asymp\delta^{-3}\), and the rounding changes the scaled coordinate by \(O(2^{r_i}\delta^3)\). The two numbers \(s_i^v\) are distinct and their distance is comparable to \(\delta^3\). Repeated directions cause no collision since their \(s_i\)'s are distinct. The actual constraints will use values and **divided differences at these exact two coordinates**, without assuming an error is small compared with their difference.

Take real \(g\in C^\infty_c((5,6))\) with
\[
                   \int z^a g(z)\,dz=0\quad (0\le a\le3).
\]
Use the profile \(\varphi(z)=g(z)/z\), extended by zero. For either \(f=1\) or \(f=\sin\theta\) take
\[
              H_{\delta,g,f}
                =\frac{U}{P(U)}\,\delta^{m-1}
                      \varphi(U/\delta)\gamma(A/\delta) f(\theta).
                                                                    \tag{SE2}
\]
The sum of finitely many such inputs with real coefficients \(c\) is included *before* the fixed smoothing (AR21) and any fixed (AR24). This is exactly (B6), since \(\langle n\rangle_*=1\) on these angular modes. Each input has zero wall jets to every order at the seam. The support avoids the rescaled observation region, which lies at \(U/\delta=s+O(\delta)\) for \(0\le s\le3\). The smoothing need not preserve this separation, and we do not require it to.

## 3. Re-solving all old equations before measuring

On any given bounded coefficient ball in \(c\), the old equation with the new input converges, in \(C^1\) on a small old neighborhood, to the old equation independent of \(c\). The added weak shape norm is \(O(\delta^{1-\beta})\) by (B8), the normalized low and the old scalar linear terms are small by (B13)–(B15), and the nonlinear estimates use this weak norm. The same assertions hold for fixed angular derivatives of the added profiles, because they have only the three angular frequencies \(0,1,-1\). For any **old** fixed fluid point the new linear term and its required derivatives are small by the separated-kernel estimate or (B10) on a neighborhood of that point. On these neighborhoods the new unsmoothed displacement is zero for all sufficiently small \(\delta\). The smoothing difference is small through every fixed needed order by (AR22) applied with the weak bounds. The finite old measurements on (SE1) at fixed spatial positions can thus include the coordinate changes caused by all earlier displacements. The full isolated spectral projection is affected only by a small \(C^1\) change of both defining embeddings and their parameter derivatives as before.

The old inverse and contraction consequently give old variables depending on \(c\), with difference from the old center \(o(1)\) in \(C^1\) of \(c\). In particular this holds for the regular field term into \(C^{m+14,\beta}\) on the strong scale. We will use the following more precise shape assertion. The change in the *older* profile coefficients tends to zero also with five extra angular derivatives in the weaker exponent. To see it, apply the same implicit comparison to the conjugated old system with translation parameter \(\sigma\), leaving the new amplitudes as prescribed parameters. On the new terms all rotation derivatives of (SE2) preserve the small bounds, and their central Euler errors satisfy (B10) with any fixed additional derivatives. Under conjugation the old angular multipliers commute with translations. The fixed mean correction \(\chi_*\), the far coefficients, and the flat smoothing differences have smooth translated dependence as in the old equations. For clarity about the moving chart points, each old point has a fixed positive distance from the seam, however small. On its coordinate neighborhood the old profile maps and linear fields have bounded derivatives of every required fixed order by (B7), off-seam evaluation and local regularity. The translated old trial term \(v_{\rm reg}\) evaluated at a moving point has all mixed derivatives through order seven as an evaluation map on the indicated scale, since \(m+14\) exceeds that order. The inverse chart on these neighborhoods has the corresponding parameter derivatives by its fixed Jacobian bound. Thus the old equations converge with five translation derivatives, one \(c\) derivative and the needed old-variable derivatives on a possibly smaller neighborhood. This uses the same product and smooth-inverse bounds as for the first derivative. Each differentiation of the form coefficients gives products of the same types in the weak norms, and linear off-seam evaluation uses only that finite number of additional derivatives. Uniform inverse bounds and implicit differentiation give convergence of the translated old solutions and their first \(c\) derivatives through those five orders. At \(\sigma=0\) these are indeed the angular derivatives by strong-to-weak continuity and uniqueness of the translated solution. No infinite differentiability of point evaluation on a single fixed Hölder space is invoked.

In particular, before adding (SE2), the shape displacement formed with the re-solved *older* coefficients converges in \(C^{m+5,1/4}\) to the original one, including one derivative in \(c\), by (B6)–(B7) at fixed earlier widths and (AR14). Its linear field and low lift converge in at least \(C^{m+4,1/4}\) by the corresponding fixed-scale estimates. The lift \(\mathcal D\mathcal J\mathscr L\) of the **new** profiles in (SE1) tends to zero in the latter norm as well. Indeed the low jets tend to zero by (B13) and the raw row estimates in §4 of **arc-multiplier**, with any fixed number of angular derivatives by the finite-mode property and smoothing of the separated error. Use the lifting at the higher regularity. These statements concern only changes in the old coefficients, regular terms and lifting. Ordinary high radial norms of the new Euler solution are not small.

## 4. The two blow-up limits in the true linear field

Use Fourier transform \(\widehat g(v)=\int e^{-ivz}g(z)\,dz\). On \(a\ge0,\ u\in\mathbb R\) put
\[
 \begin{split}
       J(a,u)&=\frac1{2\pi}\int e^{ivu-a|v|}\widehat g(v)\,dv,\\
       T(a,u)&=\frac1{2\pi}\int
                        e^{ivu-a|v|}\widehat g(v)\frac{dv}{|v|}.
 \end{split}                                                        \tag{SE3}
\]
Both are smooth up to the closed side and \(T_a=-J\). Letters \(a,u\) in (SE3) are the **scaled conformal** coordinates \(A/\delta,U/\delta\), not physical coordinates. For the dephased Euler response of (SE2), the limits on compact sets in that closed side are
\[
 \begin{split}
     \delta^{-m}\Re \mathscr E H_{\delta,g,f}
                      (\delta a,\delta u,\theta)&\longrightarrow
                                          -J(a,u) f(\theta),\\
     \delta^{-m-2}\Im \mathscr E H_{\delta,g,f}
                      (\delta a,\delta u,\theta)&\longrightarrow
                                      -a T(a,u) f'(\theta).
 \end{split}                                                        \tag{SE4}
\]
Convergence holds with each prescribed finite number of scaled derivatives, including angular derivatives. The local material correction \(H_{\delta,g,f}V_A\) is zero on the part \(0\le u\le4\) used below.

To verify (SE4) use the volume parametrix (B10), now only at fixed \(n=0,\pm1\). The Euler boundary datum at angular frequency \(n\) in dephased variables is \(-\delta^m g(U/\delta) f_n\). The leading real amplitude before that minus sign is \(e^{-\lambda A}\), where \(\lambda=(\xi^2+n^2)^{1/2}\). For the imaginary coordinate take the shifted difference divided by \(2i\). At fixed \(n\), the first shift-odd term of the volume amplitude, before the datum sign, is
\[
                    -\frac{n}{i\lambda^2}
                         (\lambda A)e^{-\lambda A}.
\]
Indeed in (B10) the constant part of the shifted potential gives \(-2n\epsilon_1/\lambda^2\). For this term the decaying solution correction is \(-n\epsilon_1 y e^{-y}/\lambda^2\), \(y=\lambda A\), since \((\partial_y^2-1)y e^{-y}=-2e^{-y}\). The nonconstant part of \(v\) has a factor \(A\) and \(v(0,U)=1\) for all \(U\). The slow derivative terms, starting at order \(\lambda^{-1}\), have no shift. All other shift-odd terms are thus \(O(\lambda^{-3})\) at fixed \(n\). These bounds hold for the full amplitudes with each fixed number of \(y,U\) derivatives, with bounded polynomial times exponential factors in \(y\). Equivalently each shift-odd insertion has the explicit factor \(n\epsilon_1\lambda^{-2}\), and the remaining nonleading insertions gain at least one inverse power. Multiplication by the negative datum gives the factor \(n/i=-in\) in the second limit.

Set \(v=\delta\xi\). The leading Fourier integrals now give (SE3)–(SE4) by dominated convergence, since the imaginary amplitude after rescaling is bounded by \(C a/|v|\) times \(|\widehat g(v)|\), with polynomial factors for differentiated terms. For the remaining terms one may bound the real error by order \(\lambda^{-1}\) and the imaginary error by order \(\lambda^{-3}\) for \(\lambda\ge1\). Scaled spatial derivatives cost at most fixed powers of \(1+\delta\lambda\). The four zero moments give \(|\widehat g(v)|\le C |v|^4\) near zero, so the latter integrated error even after division by \(\delta^2\) is \(O(\delta)\), using \(\lambda\ge |v|/\delta\). The low frequency omission is harmless by the same bound.

For clarity the global correction in (B10) can here be taken \(O(\delta^{m+5})\) in any preassigned fixed smooth order. For the integrated equation residual choose the parametrix order with four additional powers of decay and use
\(\delta^{m+1}|\widehat g(\delta\xi)|\le C\delta^{m+5}|\xi|^4\)
against the integrable bounds. The low frequency lifting and the outer \(A\)-transition obey the same estimate. On the separated \(U\)-transition, the integrated kernel on the support of the datum is smooth in the source variable through four more derivatives by the off-diagonal integrations by parts in (B10). Subtract its degree-three Taylor polynomial in the source variable before integration. The vanishing moments and the remainder give the same \(\delta^{m+5}\) bound. The fixed inverse on the residual now gives the assertion, including all mixing by the actual exterior. This proves (SE4) for the central linear term used in (SE1), without a symmetry assumption on the rest of the body.

## 5. Removing the old Taylor rows before taking limits

Let \(Q_R(t,\theta)\), \(Q_I(t,\theta)\) be \(\partial_x F,\partial_x W\) read on \(x=0,\ \rho=b+t\) at the old equations re-solved in §3, including the new profiles with parameters \(c\). They are actual physical fields, since the old full field equation has been solved. For a scalar \(h\) let
\[
                [h]_j(s)=h(s)-\sum_{\ell=0}^j
                                      h^{(\ell)}(0)s^\ell/\ell! .
\]
At each **fixed angular argument** inside the arc the old rows give
\[
 \begin{split}
      Q_R(b\sqrt2\,\delta s,\theta)
                      &=[Q_R(b\sqrt2\,\delta\,\cdot,\theta)]_{m-2}(s),\\
      Q_I(b\sqrt2\,\delta s,\theta)
                      &=[Q_I(b\sqrt2\,\delta\,\cdot,\theta)]_m(s).
 \end{split}                                                        \tag{SE5}
\]
Use the identities on the solved old manifold also when differentiating in \(c\). It is essential that they hold identically on a neighborhood in the arc. A flatness assumption only at the marked point would not justify this step.

For \(0\le s\le3\) define the two rescaled readings along each actual ray by multiplying the respective lines in (SE5) by \(\delta^{1-m},\delta^{-m-1}\), and **then** setting \(\theta=\theta_{\delta,\lambda}(s)\). Write \(D_*=\partial_u-\partial_a\) in the coordinates of (SE3), and define
\[
      R_g(s)=\big[D_*(-J)(s,s)\big]_{m-2}(s),\qquad
      I_g(s)=\big[D_*(-aT)(s,s)\big]_{m}(s) .                      \tag{SE6}
\]
The bracket notation in (SE6) applies to the whole function of the single diagonal variable. For a sum of inputs (SE2) indexed by \(i\) with coefficients \(c_i\), the limits of the two readings are
\[
 \begin{split}
    &d_R s^{m-1} + \frac1{b\sqrt2}\sum_i c_i f_i(0) R_{g_i}(s),\\
    &d_I s^{m+1} + \frac1{b\sqrt2}\sum_i c_i f_i'(0) I_{g_i}(s),
 \end{split}                                                        \tag{SE7}
\]
uniformly with one derivative in \(s\), one derivative in \(c\) and their mixed derivatives, on the bounded parameter ball. The constants \(d_R,d_I\) are the old center Taylor coefficients of \(Q_R(t,0),Q_I(t,0)\) at degrees \(m-1,m+1\), respectively, multiplied by \((b\sqrt2)^{m-1},(b\sqrt2)^{m+1}\).

Here is the justification in actual moving coordinates. Split (SE1) into the Euler terms in (SE4) and all remaining terms. The material corrections of the new profiles vanish identically in the indicated comparison subregion. In passing to physical coordinates there the new direct shift is zero, and its smoothing error is small in every fixed needed derivative with one \(c\) derivative by §3. More precisely the chart on this subregion can be represented by omitting the direct new shift while keeping its smooth correction. The resulting smooth-chart coordinates, including the older direct shifts, converge in \(C^{m+4}\) with one \(c\) derivative to the old center. This follows by applying the implicit inverse formula to the chart without the direct new shift. The latter inverse sends the observation set into \(U/\delta\le4\) by the fixed linear jet and a uniform second derivative bound. Thus it is also the inverse of the true chart there. The statement includes a one-sided neighborhood of the seam and one of the positive observation points, so the same identification holds for the needed derivatives.

The regular terms lifted this way converge with a \(c\) derivative in at least \(C^{m+3}\) as fields by §3. Apply Taylor's formula in (SE5) to these terms separately. It removes every possible lower-degree contribution from recalibration, even one without a bound in powers of \(\delta\). The leading regular terms then converge to the two displayed monomials with \(c\) derivative tending to zero. This uses the convergence at fixed \(\theta\), also for an angular derivative, and \(\theta_{\delta,\lambda}=O(\delta)\) in \(C^1\). For example the imaginary normal derivative requires \(m+1\) transverse derivatives and at most one additional angular derivative of that normal derivative, all available in \(C^{m+3}\) of the field.

For the Euler terms the inverse chart at \(x=0,t=b\sqrt2\delta s\) has
\[
     (A/\delta,U/\delta)=(s,s)+O(\delta),\qquad
     \partial_x =\frac{\partial_U-\partial_A}{b\sqrt2}
                       +O(\delta)(\partial_U,\partial_A)
                       +O(\delta^q)\partial_\theta
\]
for every prescribed fixed \(q\) in the last term. These estimates hold with the needed scaled derivatives through order \(m+2\), and the error estimates hold also for a \(c\) derivative. Indeed the direct transverse chart shift is real and leaves the physical angle unchanged. It starts in degree \(L-1\) and all actual smoothing differences are flat to every order. The angular coordinate change and any phase change from dephasing are therefore flat with uniform fixed-order estimates. A change of the positive multiplier has leading factor one and bounded derivatives. Consequently no real component leaks into the imaginary estimate at order \(\delta^{m+1}\). A bounded derivative of the multiplier acting on the *field* itself costs an extra positive power of \(\delta\) compared with the leading normal derivative. Applying (SE4) and the subtractions at the fixed angular argument in (SE5) now gives exactly (SE6)–(SE7). The \(c\) derivative statements follow by the product and chain rules from the same bounds. In particular the leading matrix is independent of \(c\).

## 6. Independent values and first derivatives

The real linear maps on the allowed \(g\)'s
\[
     g\longmapsto (R_g(s_i),R_g'(s_i))_{i=1}^k,\qquad
     g\longmapsto (I_g(s_i),I_g'(s_i))_{i=1}^k                     \tag{SE8}
\]
are separately onto \(\mathbb R^{2k}\). For a proof, the kernels in \(z\) of \(J,T\) are
\[
   \frac{a}{\pi((u-z)^2+a^2)},\qquad
                -\frac1{2\pi}\log((u-z)^2+a^2)
\]
respectively. The first is the elementary half-plane Poisson kernel. For the second, differentiate in \(a\) and use \(T_a=-J\), with both representations tending to zero at infinity because the mean of \(g\) is zero. The separation \(5<z<6\) allows all Taylor differentiations at \(s=0\).

A linear relation in either map makes the corresponding kernel a polynomial of degree at most three on \((5,6)\), because the only restrictions on \(g\) are those four moments. Differentiate in \(z\) once, so every term is rational. The Taylor subtractions at \(s=0\) then have poles only at \(z=0\) if any. At a positive \(s_i\), the two poles before the subtractions are \(z=(1\pm i)s_i\). In the real case \(D_*\) applied to the Poisson kernel gives a genuine pole of order two at each of them, since the directional derivatives of \(u-z\pm i a\) are \(1\mp i\ne0\). The \(s\) derivative raises the order to three because each pole moves with nonzero derivative. In the imaginary case \(D_*(-aT)=T-aD_*T\) gives a logarithmic term and a genuine simple pole, and its \(s\) derivative gives a genuine double pole. After the extra \(z\) differentiation these leading orders are increased by one in each case. The putative rational identity therefore kills first each derivative coefficient and then each value coefficient, since the poles for distinct \(s_i\) are disjoint. This proves (SE8).

Choose \(2k\) profiles dual to the first map with \(f=1\), and \(2k\) dual to the second with \(f=\sin\theta\). Absorb the constant \(b\sqrt2\) into their normalization. Thus the evaluation of (SE7) at the centers and its first derivatives give an affine map with identity linear part on \(\mathbb R^{4k}\).

## 7. Actual pair solution, inverse and passage to the limit

For each rescaled reading \(Z_{\delta,\lambda}\) in §5 impose at the two actual endpoints
\[
       Z_{\delta,\lambda_{r_i}}(s_i^0)=0,\qquad
       \frac{Z_{\delta,\lambda_{r_i}}(s_i^1)
                   -Z_{\delta,\lambda_{r_i}}(s_i^0)}
                 {s_i^1-s_i^0}=0 .                                \tag{SE9}
\]
Convergence in (SE7) and the integral formula for the divided difference imply \(C^1\) convergence in \(c\) of these **exact** equations to the affine map of §6. First fix a bounded ball containing its unique zero with room to spare, then take \(\delta\) small in all preceding estimates. Contraction gives a true regular zero of (SE9) on the re-solved old manifold. No small residual is identified with a zero. At each chosen \(\delta\) the rescalings and the finite differences are invertible real row operations. The Schur complement after the old block is exactly the derivative just proved invertible, so the augmented derivative is an isomorphism on both Hölder scales. The weak and strong solutions coincide by the old contraction and uniqueness. No uniform bound for the new inverse as \(\delta\to0\) is required.

Subsequent equations may use the raw two complex values at the **fixed** points, evaluated on (SE1) at their true inverse images. No differentiated Taylor subtraction is needed then. At the selected positive width each new variable is just a finite smooth input supported off the seam before smoothing and each new point has positive separation from the seam. These finite equations preserve the regularity lifting used by the arc induction. To spell out the extra condition, under the conjugating rotation both the point evaluation and its derivative involve a moving inverse coordinate with smooth dependence on the shape inputs off the seam. The newest narrow profiles in that rotation are finite smooth functions at this fixed width. In the regular field space \(C^{p+14,\beta}\), evaluating at such a point is differentiable in that coordinate with several spare derivatives. One derivative of the conjugated equation, the implicit inverse and the old field regularity argument therefore give the same one-step lift as for the unaugmented problem. In lifting a linear inverse with smoother right-hand side these new rows are finite scalars and their translated right sides are smooth. Iterating the one-step argument suffices. It is unnecessary to assert infinite differentiability of moving evaluation as a map on a single finite-order space. In the next shape addition the unsmoothed new support can be made disjoint from all fixed observation neighborhoods. The smoothing and re-solved positions still act on the old observations and are included in the old equation. A chamber or other global finite entry is never frozen at its unperturbed physical value without solving its equation.

This insertion can be used at every later degree. At degree \(m\) the added profiles have strong norm tending to zero in every prescribed \(C^{m-2,\beta}\) and earlier topology, by (B8), even though their \(C^{m,\beta}\) norms might grow. This smallness also holds for the old re-solution in these earlier norms. Thus for a fixed admissible smooth convergence scheme choose all required earlier error allowances before decreasing \(\delta\). The succeeding degree-\(m\) arc step can still be taken small with the new endpoint equations now in the old list. Summable earlier-norm errors, retained spectral and geometric margins, the fixed smoothing and convergence of the true physical fields give the same limit as in the arc argument, now with each additional finite row passed to the limit at its actual fixed spatial position. To enforce the stated sparsity one can require for the finite group at degree \(m\)
\(\sum_i j_i^{-1/m}\le 2^{-m}\), possible by taking the group late enough. This proves convergence for every fixed positive exponent. In particular no divergent sampling criterion is met by these added groups. The persistent reflected-wall failure is compatible with all these exact complex zeros.

# Passing from the arc argument to the full circle

The rest of the proof is needed to pass from the preceding proper-arc result to the theorem. In particular the choice of $\chi_*$ on the whole circle and the scalar rows (CS1) change the system. One cannot exhaust the circle by taking a limit of the preceding arc materials. We start the physical construction anew with a fixed larger finite system and use the previous lemmas with their respective hypotheses, including the regularity lift and the actual full field residual. The per-chapter labels in parentheses are local. The formulas (D1)–(D10) in **edge-circle-signal** are used only in the whole-circle construction. One may read its §4 as a list of requirements supplied by (P13)–(P26). The final step is **circle-return**. The finite observed prefix and the adaptive exact pair insertions in this entire construction are for the original displayed physical points.

**edge-circle-resonance**

# The scalar missing row closes four degrees later

This calculation uses (AR3a),(AR4) of **../mt-20261221/airy-collar.md** and (B1)–(B5) of **arc-design.md**. The degree labels below are transverse polynomial degrees of the *field*, not orders of pressure derivatives. We use Taylor coefficients throughout. The actual physical interpretation of the local controls requires the remaining induction and profile estimates. The resonance calculation itself is finite linear algebra on jets of the specified analytic reference.

## 1. Scalar jet space and the reference graph

Keep the center, radius $b>0$, frequency one, $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$ and $M(a,u)=(u,a)$ used in (B1). Set
$$
                 z_0=u+ia,\qquad
 \lambda(a+u)=1-\frac{3}{4(b+(a+u)/\sqrt2)^2}
               =\sum_{v\ge0}\lambda_v(a+u)^v,\qquad
                    \lambda_2=-\frac{9}{8b^4}.                    \tag{C1}
$$
The reference has $e^{-i\theta}\sqrt\rho\,\mathcal T=V$ real. The average of the imaginary part after this same dephasing satisfies
$$
                        (\Delta_{a,u}+\lambda)Z=0                \tag{C2}
$$
when computed on a common reference domain. For a single smooth graph meeting the reference along the seam, the same identity holds on the formal physical jets before any material pullback. This follows by integration of (B1) on the periodic coefficient functions. It is not an assertion of common physical angular slices through the variable boundary. In the calculations below **zero trace of $Z$ on the reference sheet** is used for a reference solution, for an auxiliary linearized solution on the undeformed reference, or for the indicated mean of an additive pulse. It need not hold identically for the actual accumulated nonlinear field.

The reference wall has a meridian expansion
$$
              a=H_0(u)=h_3u^3+h_4u^4+h_5u^5+O(u^6).            \tag{C3}
$$
Indeed $V_2=\sqrt b\,au$, $V_3=0$ by the Cauchy data of (AR3a) and the equation. Put $R^2=u^2+a^2$ and define $P_j=\Im z_0^j,\ Q_j=\Re z_0^j$. Solving $\Delta V_4=-\lambda_0 V_2$, including the prescribed zero coefficient of $t^4$ at $x=0$, gives
$$
 V_4=-\frac{\lambda_0}{12}R^2 V_2
                 -\frac{\sqrt b\,\lambda_0}{24}Q_4,\qquad
                          h_3=\lambda_0/24 .                     \tag{C4}
$$
For the check, $Q_4=-t^4$ on $x=0$, $Q_4=u^4$ on $a=0$, and the added harmonic is symmetric. The second identity follows by the trace on $a=H_0(u)$. It is important to retain this cubic graph coefficient even though the curvature at the seam vanishes.

Take the rectangular pressure coordinates
$$
       i_k=[U^{k-1}]\partial_A Z(0,U),\quad k\ge1,
                        \qquad l_k=[t^{k-1}]\partial_x Z(0,t) .   \tag{C5}
$$
The first coordinates use (AR4), the second the physical frame. Let $Z$ be any scalar formal solution of (C2) vanishing on the reference wall. The $i_k$ are free formal Cauchy coefficients. Indeed after an analytic coordinate change the coefficient of the second normal derivative is nonzero, so the field through degree $k$ is determined by $i_1,\ldots,i_k$ by normal recursion, with no condition on these data. For actual auxiliary fields every finite list is realizable locally using an analytic polynomial choice of pressure and analytic Cauchy existence. In particular the result pertains to the unshifted reference in the initial linearized controllability step.

A change in $i_k$ with all lower $i$ fixed changes $Z_k$ by $b^{-k} P_k/k$ per unit. Here (AR4) gives $a=bA+O_2,\ u=bU+O_2$, and the leading changed homogeneous term is harmonic with zero trace on $a=0$. Since
$$
     l_k(P_k)=-k\cos(k\pi/4),\qquad l_k(Q_k)=k\sin(k\pi/4),
$$
we obtain
$$
           \frac{\partial l_k}{\partial i_k}
                      =-b^{-k}\cos(k\pi/4).                      \tag{C6}
$$
In particular a zero diagonal occurs exactly at $k\equiv2\bmod 4$.

## 2. Delayed coefficient at a zero diagonal

Take $j>0$, $j\equiv2\bmod 4$. Hold all data below $j$ fixed, vary $i_j$, and choose $i_{j+1},i_{j+2},i_{j+3}$ to keep $l_{j+1},l_{j+2},l_{j+3}$ fixed, using the nonzero diagonals. The change in $l_j$ is zero. Compute $l_{j+4}$ on this constrained line. We claim
$$
 \left.\frac{d l_{j+4}}{d i_j}\right|_{l_{j+1},l_{j+2},l_{j+3}}
  =-(j+4)\sin((j+4)\pi/4)b^{-j}\Lambda
         \left\{\frac1{12(j+1)(j+3)}-\frac1{180}\right\},
 \quad
       \Lambda=\lambda_2-6\lambda_0 h_3
               =-\frac9{8 b^4}-\frac{\lambda_0^2}{4}.            \tag{C7}
$$
The coefficient is nonzero for every $j>2$ under consideration and every $b>0$. No high-mode or large-radius approximation is used.

Normalize the change so $Z_j=P_j$. Notice $P_j$ is symmetric, and the change through degree $j+3$ must be symmetric. To see this, the right side of each homogeneous equation is symmetric by the preceding degrees and (C1). The odd part is harmonic and is killed by the zero diagonal-normal derivative imposed for the change. In particular $Z_{j+1}=0$ since this term is harmonic with zero trace on $a=0$ by (C3), and has zero $l_{j+1}$. The next term is
$$
      Z_{j+2}=-\frac{\lambda_0}{4(j+1)}R^2 P_j
                                -j h_3 Q_{j+2}.                  \tag{C8}
$$
Both terms are symmetric, and the second gives exactly the trace required by $H_0$. At degree $j+3$, the terms involving $h_4$ and $\lambda_1$ may be nonzero but do not enter the following degree, since $h_2=0$ and the potential starts at degree zero.

The equation at degree $j+4$ is
$$
          \Delta Z_{j+4}
                  =-\lambda_0 Z_{j+2}-\lambda_2(a+u)^2 P_j .
$$
Let $\phi=\arg z_0$. Use $\Delta R^p e^{i q\phi}=(p^2-q^2)R^{p-2}e^{i q\phi}$ to choose a symmetric particular solution. The radial multiples of $P_j$ make no contribution on $a=0$. The term from $Q_{j+2}$ in (C8) gives trace coefficient $\lambda_0 j h_3/(4(j+3))$. For the other term use
$$
 (a+u)^2P_j=R^{j+2}\left(\sin(j\phi)+
            \frac{\cos((j-2)\phi)-\cos((j+2)\phi)}{2}\right).
$$
Its contribution to the particular trace coefficient is
$$
  -\frac{\lambda_2}{2}
       \left(\frac1{12(j+1)}-\frac1{4(j+3)}\right)
                    =\frac{\lambda_2 j}{12(j+1)(j+3)} .
$$
The remaining contributions of the lower terms to the actual trace on $a=H_0(u)$ are $j h_5$ from $P_j$ and $-\lambda_0 j h_3/(4(j+1))$ from (C8). There is no second normal Taylor term from $P_j$ since it is odd in $a$. Adding gives the total trace error of the symmetric prolongation
$$
                     j\left(h_5+\frac{\Lambda}{12(j+1)(j+3)}\right).
                                                                    \tag{C9}
$$
At $j=2$ the reference itself, normalized by its nonzero coefficient of $P_2$, is a symmetric continuation with zero wall trace. Thus $h_5=-\Lambda/180$. At every $j$ in question the error must be removed by the negative of (C9) times $Q_{j+4}$, since $P_{j+4}$ has zero trace and the remaining harmonic is the only other choice. All terms except this multiple of $Q_{j+4}$ are symmetric, and the coefficient of $P_{j+4}$ makes no change to $l_{j+4}$. Multiply by $l_{j+4}(Q_{j+4})$ and the factor $b^{-j}/j$ for unit $i_j$ to obtain (C7).

## 3. Exact blocks for the initial and subsequent systems

For $j=26,30,34,\ldots$ the four consecutive rows
$$
   (l_{j+1},l_{j+2},l_{j+3},l_{j+4})
          \quad\text{on}\quad (i_j,i_{j+1},i_{j+2},i_{j+3})     \tag{C10}
$$
give an invertible matrix at prescribed lower data, entirely independent of $i_{j+4}$ and all higher data. To check this, solve the first three rows for the last three entries at any value of $i_j$ by (C6), then use (C7). At $j=26$, the first delayed coefficient uses $i_{26}$, which is a pressure coefficient of order $25$ in (C5), **above** the last imaginary pressure row of (B9). It is not frozen by the low equations. The formula differs by the Taylor factorial if the raw derivative is used.

At a physical solution with $W=O_{26}$ in (B1), the first average $\langle l_{26}(W)\rangle$ vanishes automatically. The averaged equation is (C2) on formal jets. The first possible homogeneous mean is harmonic with zero trace on the tangent plane by the actual zero wall and $W=O_{26}$. It is a multiple of $P_{26}$, which is symmetric. Thus the mean at $m=24$ in (B3) need not be added as an equation. This automatic assertion only concerns the indicated first mean at the physical zero.

For the initial system take the pressure rows (B9) with $L=24$, the two projected rows with the true constant mean removed from the second for $24\le m\le128$, and all means $\langle l_{m+2}(W)\rangle$ for $25\le m\le128$. At the unshifted algebraic center of **arc-low** §4 one can vary these $104$ means independently without changing the other physical linearized targets. Indeed prescribe $i_1=\cdots=i_{25}=0$ and use (C10) successively at $j=26,30,\ldots,126$ to choose $i_{26},\ldots,i_{129}$. Choose an analytic pressure polynomial extending this finite list and solve (C2) locally with zero trace on the reference sheet. Then
$$
              \delta\mathcal U=
                       i\, e^{i\theta} Z/\sqrt\rho
$$
is a genuine local Helmholtz solution with that Dirichlet trace. It has zero real dephased component and angularly constant imaginary dephased component. Hence all projected rows and the low pressure data are unchanged. It obeys the required zero low jets for a field increment in (B17), so the trial regular increment can be taken equal to this dephased field in the working tube for the ideal column. No displacement is required in this argument. There are only finitely many target polynomials, so one small tube of analytic existence suffices. Use zero target variations at the finite separated observations and the other working patches. In the finite-codimension argument of **arc-low** §4 the ideal columns are limits of the allowed auxiliary columns, by the same local density input and finite derivative accuracy, so a functional killing those columns also kills these mean directions. This calculation asserts the missing rank in that argument, not that an independent incident term may be kept in the physical material.

For a later block let $r=128,132,\ldots$ be the last already imposed degree $m$, and put $j=r+2$. A new scalar reference increment satisfying (C2) with exact zero trace on the reference can target $\langle l_{r+3}\rangle,\ldots,\langle l_{r+6}\rangle$ by (C10). If $i_1,\ldots,i_{r+1}$ of the increment merely tend to zero, they affect these four rows by $o(1)$, with the same statement on first parameter derivatives when those derivatives also tend to zero. The next coefficient $i_{r+6}$ can be unbounded with no effect on this last row. The increment of the already imposed row $\langle l_{r+2}\rangle$ is also $o(1)$ by (C6). This only describes the scalar increment, and does not constrain the pre-existing mean of the accumulated physical solution, which has a variable wall. All the previously imposed means must stay in the actual induction.

**circle-start**

# Starting a whole-circle induction on the actual physical body

## 1. Equations

We make one change in **arc-design** through **arc-induct**. Use
$$
           \chi_*\equiv1,\qquad
           \mathcal I f=\partial_\theta^{-1}(f-\langle f\rangle).
$$
Retain (B3) with this convention. Also require the missing scalar at each degree $m>24$:
$$
                      \langle l_{m+2}(W)\rangle=0.               \tag{CS1}
$$
At $m=24$ the missing scalar is automatic at a physical zero. In fact $W=O_{26}$, and the degree 26 term of its average is harmonic by (B1), because the only term involving the real field in that equation averages to zero. This homogeneous term vanishes at $a=0$ since the actual graph has that tangent and the field has zero boundary trace. Hence it is a multiple of $\Im(u+ia)^{26}$, which is symmetric. At any finite stage the equations on a zero now give symmetry on the whole circle through the indicated orders by the recurrence in **arc-design** §2.

We initialize through $r_0=128$ simultaneously. The integer is just a convenient fixed threshold for the estimates below. Use $p\ge m$ and (B17)–(B21) in the same charts, with $L=24$ throughout. The observation list for this finite start is the given finite prefix only.

## 2. Auxiliary center with all projected equations

Perform **arc-low** §4 at the auxiliary center, stopping before the approximations by actual bodies. We now use all (B3) for $24\le m\le128$ there. First keep only the projected equations (B3), with no (CS1). Add consecutive pairs of (B6) at sufficiently small positive widths. The low system has a regular zero with zero displacement at the center. The residuals use the same artificial local comparison $V$, zero local values near the three spectral controls and zero unshifted endpoint derivatives exactly as there. The center remains an **exact zero** with every added coefficient set to zero, since $V$ is even, real in the dephased coordinates, and all other equations are unchanged there. At each step the triangular comparison (B23) gives invertibility with the same finite normalizations. Lifting to the next integer in **arc-induct** §4 applies also here: the zero itself is smooth, the center derivatives in the unshifted local data are smooth, and all the angular and interior estimates hold for the central inverse and its finite response columns. In fact the regular field diagonal block at the center is the identity. Thus after finitely many choices of widths the full projected system is regular on both scales at $p=128$.

## 3. The finite deficiency for the means

At this same center adjoin (CS1) for $25\le m\le128$. We exhibit a full-rank Schur complement on these 104 rows by adding 104 real auxiliary parameters. First consider arbitrary local infinitesimal pressure data given by imaginary, angularly constant dephased fields $iZ$ on the comparison chart. The scalar $Z$ solves (C2) with zero trace on the analytic sheet (AR3a), and may have arbitrary finite Taylor coefficients of its conormal pressure at transverse degrees $j-1$ for $j=26,\ldots,130$, with all lower ones zero. The analytic Cauchy theorem with a polynomial normal datum in the analytic arclength coordinate gives such germs. Only finite seam derivatives are used, so a smooth wall pressure cut off farther away is enough for the approximation below. Prescribe the unshifted derivatives at the finite endpoints to be zero.

Such perturbations give zero low rows, zero projected rows and zero spectral and endpoint entries. Indeed the low normalizations do not involve the new parameters. At zero displacement the first equation simply adjusts the regular field to the projected local perturbation. After that adjustment a homogeneous perturbation with zero low rows has its original jets in the trial field, and (B3) annihilates these imaginary angular means. The mean rows (CS1) on this family are exactly the scalar rows of **edge-circle-resonance**. For each block $j=26,30,\ldots,126$ the four coefficients at degrees $j,j+1,j+2,j+3$ of the scalar Cauchy family control the four rows of degrees $j+1,\ldots,j+4$. The first three are nonresonant and the fourth has the nonzero compensated coefficient computed there. The coefficient of the next free degree $j+4$ in that fourth row vanishes. Thus the full finite matrix is invertible by forward substitution.

For the genuine auxiliary columns use the open cap density for smooth full-wall pressure and joint point derivatives in **airy-return** §3. Ask for approximation in sufficiently high finite orders (through $p+2L+30$ suffices). The Schur action, including re-solving all projected and low equations, is continuous in those pressure jets and endpoint values. In detail at the center the low residual response is obtained by (AR19), and the effect of the unshifted local field on (B3) and (CS1) after eliminating the field identity block is computed by its seam jets and the lift of its low rows. These jets depend continuously on the prescribed smooth pressure by the homogeneous normal recurrence. The unknown field correction off the seam does not reenter the other differentiated equations, since $K_0=0$. The old bounded inverse handles the rest. Hence approximating the 104 columns closely preserves rank on both scales. Each column can be a fixed linear combination of pair derivatives driven by a single real parameter. All such pairs cancel at the center. The enlarged system now has an isomorphism on the two scales.

## 4. Physical starting solution

Apply **arc-low** §4 with these additional finite controls, fixed widths and higher but finite smooth approximation orders. This uses the same three-entry chamber matrix, the finite prefix, the same actual plate and thickening argument and the smoothing applied last. The estimates (B16)–(B21) at fixed widths give the needed continuity of all 104 new rows and the functional rows. The two small-perturbation contractions therefore give a regular physical zero on both scales, lifted to every fixed higher index by **arc-induct** §§3–4. At this zero the angular mean rows were imposed, with the first scalar supplied by the automatic identity in §1. We do not assume the true field is locally in a pure angular mode. Both analytic open sides belong to the same finite geometry. The true finite prefix, complete spectral projection, strict mismatch and geometric margins can all be kept as in the arc proof.

**sp16-first**

# First correction for a narrow pulse at a variable trial field

## 1. The local assertion

Use **arc-design**, **arc-multiplier**, **arc-low**. Keep \(L=24\) and write
\[
      r\in4\mathbb N,\quad r\ge128,\quad a=r/2,\quad
      p=r+4,\qquad D=p+14=r+18,\qquad \beta=1/2,\ 1/4 .
\]
Here \(a\) is an exponent. Use \(X=(A,U)\), \(d_*=|X|\), and the dephased chart. At fixed values of all previously chosen widths, including any ordinary (B6) columns of the current block, let \(H\) be the displacement with wall vanishing \(O_{23}\) and let \(\mathcal V\) be the trial of (B17). In particular
\[
           H\in\mathcal B^p,\qquad
           \mathcal V\in\mathcal B^{p+1},\qquad
           \mathcal V-V=O_{24},\qquad V=O_2 .                     \tag{P1}
\]
The common maximum in (B7) is at least \(D\). The estimates below are uniform on bounded sets of these spaces with the coordinate Jacobian bounded away from zero, taking the chart small as in (B17). They hold also for one derivative of these inputs, with variations obeying their linear vanishing conditions. No equation for the trial \(\mathcal V\) is assumed.

For fixed smooth profiles \(f,g\) compactly supported inside \((1,2),(3,4)\) respectively, set
\[
   \phi(t,\theta)=f(t)\cos\theta+g(t)\sin\theta,\qquad
   H_1=\delta^a\frac U{P(U)}
            \phi(U/\delta,\theta)\gamma(A/\delta).                \tag{P2}
\]
Take the real cutoff \(\gamma\) of (B6), equal to one near zero. Let \(L_z\) denote the unshifted dephased form operator used in (B17) with any already present smooth base changes. Denote its local form operator after the direct shift by \(L_z-K_H\). The derivative \(K'_H\) below holds that base fixed. Locally the base is exactly (AR5) in the dephased basis up to smooth flat coefficient errors with bounded derivatives through any required fixed order. Thus finite parameters or flat base smoothing can vary in bounded sets of these norms. The effect of *changing* the smoothing on inserting the pulse is treated separately in the full equation.

There are finitely many real linear conditions on each of \(f,g\), independent of all the trial functions, with the following property. One may impose any additional fixed finite linear conditions. Work with bounded amplitudes in any fixed finite collection of the resulting profiles. There exists a smooth zero-bottom field \(Z_1\), supported in
\[
              \delta^{1+\eta}\le d_*\le\delta^{1-\eta},
                \qquad \eta>0\text{ fixed at this block},
\]
such that as \(\delta\downarrow0\)
\[
      \|(L_z-K_H)Z_1-K'_H[H_1]\mathcal V\|_{C^{D-2,\beta}}
                            =o(1).                               \tag{P3}
\]
Use the strong differential expressions in the chart for this estimate, extended by zero outside the collar. The estimate holds in \(C^1\) of all inputs and finite amplitude parameters on the stated sets. The same proof works for any fixed number of such parameter derivatives, interpreting the estimates on bounded differentiable families. For fixed \(\delta\), \(Z_1\) uses only finitely many transverse jets of the old trial and shape, with smoothings in the angle. It is linear in the trial and has **all** seam jets zero. Thus it introduces no new low-order jet projection.

Use \(C^{j,\beta}_{\rm sc}\) on a region of diameter comparable to \(\delta\) to mean \(\delta^\ell\) times derivatives of order \(\ell\le j\) and \(\delta^{j+\beta}\) times the top Hölder seminorm. We can take the supremum on such balls over any indicated region. On the support of \(H_1\) and fixed small rescaled neighborhoods of it we have
\[
 \begin{split}
       \|Z_1\|_{C^{D,\beta}_{\rm sc}}&\le C\delta^{a+1},\\
       \|Z_1-\mathscr L H_1\|_{C^{D,\beta}_{\rm sc}}
                                     &\le C\delta^{a+23}.         \tag{P4}
 \end{split}
\]
Here \(\mathscr L H_1=R_C K'_0[H_1]V\) is the **true central** material response of (B17). For the whole support, if \(R=d_*/\delta\), we will also have
\[
      \|\partial^j Z_1\|_{0,\beta;\,\mathrm{ball}}^*
           \le C\delta^{a+1-j}
                    (1+R+R^{-1})^{-3D},\qquad 0\le j\le D .      \tag{P5}
\]
One may use balls of radius \(\min(d_*,\delta)/16\) in this estimate and the star with that radius, as in (B7). The same derivative statements in the inputs apply to (P4)–(P5). The proof follows.

## 2. A half-plane inverse with finite linear restrictions

For \(x=(y,t)\), \(y\ge0\), write \(R=|x|\). A profile has decay of order \(B>0\) if on every half-annulus of radius \(R\) all its derivatives of each fixed order \(j\), multiplied by \(R^j\), are bounded by constants times \(\min(R^B,R^{-B})\). All profiles used here are smooth off \(x=0\) up to the straight boundary. For a source \(F\) of decay order at least \(B+6\), \(B\) a positive integer, solve \(\Delta_x w=F\), zero on the straight boundary, by the difference of the two logarithmic kernels
\[
       G(x,z)=\frac{1}{2\pi}
                        \big(\log|x-z|-\log|x-\bar z|\big)
\]
with \(\bar z\) the reflection in \(y=0\). Impose
\[
       \int z^\nu F(z)\,dz=0,\qquad
       \int \partial_x^\nu G(0,z) F(z)\,dz=0
                        \quad (|\nu|\le B) .                       \tag{P6}
\]
Use real two-variable multi-indices. All integrals converge absolutely. The solution has decay order at least \(B\).

Indeed at \(R\ge1\) expand the kernel on \(|z|\le R/2\) in \(z\) through degree \(B\). The constant logarithms cancel. The remainder is \(O((|z|/R)^{B+1})\). By the first moments the polynomial terms equal negative tail integrals, bounded by \(C R^{-B}\) from the decay of \(F\). On \(|z|>R/2\) use \(z=R z'\), so the only local singularities are integrable logarithms and the far tail is integrable. This gives the asserted outer bound. At \(R\le1\) use the expansion in \(x\) for \(|z|>2R\) with remainder \(O((R/|z|)^{B+1})\), and the second moments. The omitted small ball is treated by the same rescaling. This gives the inner bound. Higher derivatives follow by rescaling slightly larger annuli and using the interior and flat Dirichlet estimates for the Laplacian. This proof needs only finitely many restrictions for any chosen \(B\), irrespective of the derivative order used on annuli.

We apply this construction a finite number of times to templates linear in **one** of the two input functions of (P2). Whenever a new source is formed from previous templates, (P6) adds only finitely many linear conditions on the already restricted vector space of inputs. The result is a real subspace of finite codimension in the original test-function space, separately in the two support intervals. For complex expressions take real and imaginary parts. There is no need to assume that all these new conditions are Laurent moments of the original input. The bounds for any particular finite-dimensional space of chosen profiles, with derivatives in their amplitudes, follow by linearity.

## 3. Scaled Taylor calculation

Here are detailed order and remainder choices. We may use
\[
       J=a+20,\quad M=10^4 D^3,\quad
       \eta=(100 M)^{-1},\quad Q=10^4 M D .
\]
The large orders are only to avoid optimizing finite restrictions. In particular \(J+6<p\) and \(a+J+2=r+22\). In this section scale only the transverse variables \(X=\delta x\), with \(\partial_\theta\) left unscaled in formal expansions. In estimates use the derivatives \(\nabla'=(\partial_y,\partial_t,\delta\partial_\theta)\) and their Hölder norms on fixed-size balls in this metric or on balls of radius \(R/16\) when \(R<1\). Thus the estimates are ordinary fully scaled norms, including the smaller-ball version at the inner end. Work on
\(\delta^\eta\le R\le\delta^{-\eta}\), allowing factors two on either side.

We record precisely how to use rough input coefficients in a formal expansion. For a scalar \(B\in\mathcal B^p\), replace it by
\[
    \sum_{|\nu|\le J+2} X^\nu\, S_\delta B_\nu(\theta),
        \qquad B_\nu(\theta)=\partial_X^\nu B(0,\theta)/\nu! ,     \tag{P7}
\]
where \(S_\delta\) is convolution on the circle by a periodized Schwartz kernel at scale \(\delta\), with Fourier cutoff equal to one near zero. For \(\mathcal V\) we can use the same formula since it has at least this regularity. The angular jets \(S_\delta B_\nu\) are bounded through \(p-|\nu|\) ordinary angular derivatives with Hölder exponent \(\beta\). Beyond this, each extra angular derivative costs at most \(C_j\delta^{-1}\) per order with the scaled Hölder norm. Thus every such coefficient, differentiated in the angle an additional fixed \(l\) times with \(|\nu|+l\le p\), has uniformly bounded scaled angular derivatives up to every fixed order.

In scaled derivatives through \(D\), with the scaled Hölder estimate on the stated balls, the error of (P7) is bounded by
\[
           C\delta^{J+3}(1+R+R^{-1})^{4D}.                        \tag{P8}
\]
For a direct verification, for derivatives through \(p\) take a Taylor polynomial in all three coordinates at \(X=0,\theta=\theta_0\), centered at the angle of the ball, through degree \(p\). On the scaled ball the differentiated remainder costs \(C\delta^{p+\beta}(1+R)^{p+1}\), including the scaled Hölder bound. Comparing the polynomial with (P7), the terms of transverse degrees \(\le J+2\) have their angular polynomial parts unchanged by the convolution. The angular remainder after convolution and scaling costs \(C\delta^{p+\beta}(1+R)^{J+2}\), by Taylor subtraction in the kernel, also for higher scaled angular derivatives. The omitted higher degree terms cost at most \(C\delta^{J+3}(1+R)^{p+1}\). For derivatives above \(p\) of the actual field use (B7), giving an additional bound by \(C\delta^{p+\beta}R^{p+\beta-j}\) in scaled order \(j\), with the small-ball seminorm. The polynomial of total degree \(p\) has zero derivatives there. These bounds prove (P8), using a periodic lift or a rapidly decaying tail for the angular convolution. They apply also to one derivative in the input.

Multiply both differential expressions in (P3) by the same sign so the unshifted transverse principal part is \(+\Delta_X\). After multiplying by \(\delta^2\), their expansions have the forms
\[
 \begin{split}
    \mathcal P_\delta&=\Delta_x+\sum_{\ell=1}^J
                                    \delta^\ell P_{\ell,\delta}
                                   +\mathrm{error},\\
    \mathcal S_\delta&=\delta^{a+1}\sum_{\ell=0}^J
                                 \delta^\ell F_{\ell,\delta}
                                   +\mathrm{error}.
 \end{split}                                                        \tag{P9}
\]
Here \(\mathcal P_\delta\) acts on the scaled unknown, and \(\mathcal S_\delta\) is the scaled source \(K'_H[H_1]\mathcal V\). The coefficients of \(P_{\ell,\delta}\) and \(F_{\ell,\delta}\) are finite sums of angular coefficients times polynomials of \(x\), with derivatives of the fixed profiles and cutoff also present in \(F_{\ell,\delta}\). The \(F_{\ell,\delta}\) are supported in a fixed compact half-annulus. The operators \(P_{\ell,\delta}\) have order at most two and use **ordinary** angular differentiation. The degree in \(x\) of each polynomial coefficient is at most \(4D\).

We detail the bookkeeping in (P9) to specify which coefficient regularity is used. In scaled coordinates the derivative of the direct shift has entries built from \(\partial_x(H/\delta)\) and \(\delta\partial_\theta(H/\delta)\), where \(\partial_x\) acts on the pair \(x=(y,t)\). The inverse and Jacobian use only these first derivatives and a denominator \(1+H_A\). The form coefficients are smooth functions of these entries and the reference coefficients evaluated at \(\delta x+(H,0)\). Write the divergence outside these coefficients with derivatives \(\partial_y,\partial_t,\delta\partial_\theta\). Dephasing replaces the latter by \(\delta(\partial_\theta+i)\). Lower-order form terms receive the appropriate one or two additional powers of \(\delta\). This follows also by pulling back (AR5) in the weak form. The difference of the smooth base coefficients from their analytic comparison is flat, so it has arbitrarily high order in this calculation. By (P1) the first possible order involving \(\partial_x(H/\delta)\) is 22. In the source variation replace one coefficient variation by that of
\[
       H_1/\delta=\delta^{a-1}
          \frac{\delta t}{P(\delta t)}\phi(t,\theta)\gamma(y).
\]
The quotient is analytic at zero. The remaining trial factor is \(\mathcal V/\delta^2\), starting in degree zero. This accounts for \(\delta^{a+1}\) in (P9), including derivatives falling on the shift or trial factors. In the first and second expansions respectively the components \(H/\delta,\mathcal V/\delta^2\) of the Taylor substitutions have nonnegative power degrees \(|\nu|-1,|\nu|-2\). Every unscaled angular derivative or angular derivative applied to a coefficient costs one power of \(\delta\). Terms of additional power \(\ell\) therefore use angular jets of (P7) with the sum of transverse degree and ordinary angular differentiations on each such jet at most \(\ell+2\). If an operator acting on the unknown expends \(j\) unscaled angular derivatives on it, \(j\le\ell\). The polynomial degree bound follows by counting the underlying powers of \(X\) in these products. Each positive degree from \(H/\delta\) has polynomial degree at most twice its power degree, with a reduction if differentiated in \(x\). The single trial factor costs at most two extra degrees. The bounded smooth coefficients admit the same finite Taylor expansion by the product and chain rules. These facts prove the claimed finite form and the derivative bounds for the angular coefficients.

For use below one may bound the discarded errors in the source, in the scaled \(C^{D-2,\beta}\) norm, by
\[
             C\delta^{a+1+J+1}(1+R+R^{-1})^{M/2}.               \tag{P10}
\]
For the operator the analogous bound is
\(C\delta^{J+1}(1+R+R^{-1})^{M/2}\) when applied to a fixed smooth template with bounded rescaled derivatives through \(D\) and two additional unscaled angular derivatives, including derivatives on the coefficients. More precisely only scaled derivatives through \(D\) of those additional angular derivatives are needed. To verify these bounds, (P8) after the two indicated divisions still gives \(\delta^{J+1}\). Taylor-expand the other smooth coefficients through order \(J\) in the quantities of positive degree. These quantities have scaled \(C^{D-1,\beta}\) bounds \(C\delta(1+R+R^{-1})^{5D}\) or smaller. The highest derivatives needed after the outer divergence are through \(D\) of the shifts and trial field. Integral Taylor remainders are bounded by the product of \(J+1\) such factors times a bounded smooth composition in this scaled norm. Smoothness of the base and the denominator bound justify these operations. Expanding finite products and dropping higher total degrees costs at most the same power of \(\delta\) with additional polynomial factors in \(R+R^{-1}\). For example each monomial in the order-\(J\) coefficient Taylor expansion has at most \(J\) substituted factors in addition to the trial and varied shift factors, each costing at most the displayed \(5D\) in the exponent. Allowing another factor \(D+2\) for the differentiated product and the comparison errors still costs less than \(M/2\). One must not replace an unscaled angular derivative in a discarded term by a pure \(\delta^{-1}\) loss on an unknown. We apply these bounds only to the smooth angular-coefficient templates specified below, with the two ordinary derivatives available as stated. This proves (P10) and the operator estimate, also after differentiation with respect to the inputs.

## 4. Finite recurrence and strong error

Solve the following recurrence with the zero-bottom static inverse of §2, grouping the finite angular coefficients before each inversion:
\[
       \Delta_x w_j=F_{j,\delta}
                      -\sum_{\ell=1}^j P_{\ell,\delta}w_{j-\ell},
                       \qquad 0\le j\le J.                        \tag{P11}
\]
A term of \(w_j\) is an angular coefficient times a fixed half-plane profile linear in \(f\) or \(g\). To see that the profile restrictions are independent of the trial inputs, regard each differentiated angular coefficient in the preceding recurrence as a separate scalar. The operations required on profiles are multiplication by one of finitely many polynomials, differentiation at most twice, addition and static inversion. The terms on the right in the first step are supported off zero and infinity. At step \(j\) require decay order
\[
                       B_j=Q+(J-j)(4D+20)
\]
for each inverted profile. Earlier profiles lose at most \(4D+2\) in the decay order on forming a term of the right side, so each source has at least \(B_j+6\) available. Impose (P6) on each of these sources at that step. This is a finite list independent of the actual angular coefficients. It works for both exponents and also for \(H=0,\mathcal V=V\). Add the conditions \(\int t^h f(t)\,dt=\int t^h g(t)\,dt=0\) for \(0\le h\le4D\). In particular these conditions include the vanishing mean needed for a logarithmic primitive later.

By the angular degree bookkeeping after (P9), any jet of (P7) in an angular coefficient of \(w_j\) uses at most \(j+2\) combined orders. This is true inductively since \(P_{\ell,\delta}\) uses at most \(\ell\) angular derivatives on a preceding term. Thus these coefficients have the two spare ordinary angular derivatives and all required scaled ones by \(J+6<p\). They are smooth at each fixed \(\delta\). The scaled derivatives through \(D\), including two extra ordinary angular derivatives, of the terms of \(w_j\) are bounded by \(C(1+R+R^{-1})^{-Q+2D}\) on the indicated balls, using the annulus derivative bounds of §2 and one extra derivative for the scaled Hölder norm. Constants may depend on the finite block, profiles and reference controls.

Let \(\chi_\delta(R)\) be supported on \([\delta^\eta,\delta^{-\eta}]\), equal to one on \([2\delta^\eta,\delta^{-\eta}/2]\), with \(j\)-th derivatives bounded by \(C_j R^{-j}\) on its transitions. Define
\[
      Z_1(X,\theta)
            =\delta^{a+1}\chi_\delta(d_*/\delta)
                   \sum_{j=0}^J \delta^j w_j(X/\delta,\theta).     \tag{P12}
\]
The support lies in the working chart for small \(\delta\). The new source is in the region where the cutoff is one. Equation (P5) follows from the profile estimates, also after one or any fixed number of parameter derivatives. Each fixed-\(\delta\) profile in (P12) multiplied by the cutoff is smooth up to the bottom and identically zero in a full neighborhood of the seam, so there is no regularity assertion at \(x=0\) needed from a static inverse.

In the region where the cutoff is one, cancellation through \(J\) by (P11) and (P10) bounds the scaled equation residual, including the \(\delta^2\) on the strong equation, by
\[
      C\delta^{a+J+2}(1+R+R^{-1})^M\le C'\delta^{r+22-\eta M}.
\]
Here the products \(P_{\ell,\delta}w_j\) at \(\ell+j>J\) need only two unscaled angular derivatives of the latter term and so satisfy the same estimate. The transitions contribute no more by (P5) with its stronger pre-cutoff exponent \(Q-2D\) and \(\eta Q=100D\). The global ordinary \(C^{D-2,\beta}\) error costs at most an additional \(C\delta^{-D-\beta-\eta}\). Indeed two powers remove the equation factor, \(D-2\) derivatives undo the spatial scaling, and the Hölder norm uses a minimum ball radius comparable to \(\delta^{1+\eta}\), with the sup bound for pairs farther apart. The exponent remaining is
\[
           r+22-\eta M-D-\beta-\eta>0 .
\]
This proves (P3), and the same proof proves its asserted parameter estimates.

For (P4), first take \(H=0,\mathcal V=V\) in the entire construction, without any flat changes, and denote (P12) then by \(Z_1^0\). In this case the exact outgoing solution with the indicated source is \(\mathscr L H_1\). The difference from \(Z_1^0\) has physical source sup norm \(O(\delta^{r+20-\eta M})\), as seen before differentiating the residual, supported in the working chart. The fixed inverse gives the same bound in \(H^1\) on a truncated exterior and then in \(C^0\) on the working tube by local \(H^2\) estimates in three dimensions. On neighborhoods of the pulse support of radii comparable to \(\delta\), the scaled estimates through order \(D-2\) on the source and the scaled Dirichlet estimates therefore give
\[
        \|\mathscr L H_1-Z_1^0\|_{C^{D,\beta}_{\rm sc}}
                             \le C\delta^{r+20-\eta M}.
\]
On that support \(Z_1-Z_1^0=O(\delta^{a+23})\) in the same scaled norm: the first possible order in (P9) involving the old direct shift is 22, and the trial variation divided by \(\delta^2\) also starts at order 22 by (P1). Flat base changes do not occur in the template jets. This gives (P4) and concludes the first correction.

At fixed \(\delta\) the dependence on the old trial in (P12) uses only its transverse jets through \(J+2\) in (P7), and is linear. A further trial increment with zero such jets does not affect \(Z_1\). In particular the derivative of this addition in a regular field variable is square-zero. It is bounded on each of the finite scales needed when \(\delta\) is fixed, by the angular smoothing and the annular cutoff. This last observation concerns change of trial coordinates only, and says nothing about the size of the ordinary \(C^{D,\beta}\) norm of \(Z_1\) as \(\delta\to0\).

**sp16-second**

# The quadratic central response and the exact physical seam coordinates

Use **sp16-first** (P1)–(P12). All shape directions in this chapter are fixed members of bounded sets in finite-dimensional profile spaces, with their first parameter derivatives bounded. Put \(p_1=P'(0)=b^{5/2}\), keep \(H_1\) from (P2), and write
\[
        H_2=\delta^{r-1}\frac U{P(U)}
                  k(U/\delta,\theta)\gamma(A/\delta).            \tag{P13}
\]
The smooth real \(k\) has compact transverse support, angular frequencies \(0,\pm2\), and starts at degree \(r-1\) or higher at zero. We use \(H_1,H_2\) for the two shifts also denoted \(s_1,s_2\) in the return, with wall restrictions \(h_1,h_2\). The frequency-one conjugation and dephasing are fixed as in (B1). Denote by \(L_C\) the fixed unshifted central operator and by \(R_C\) its outgoing zero-boundary inverse. All form derivatives in this chapter are taken at that reference, before any smoothing or trial changes. Define
\[
 \begin{split}
      Z_{10}&=\mathscr L H_1=R_C K'_0[H_1]V,\\
      Z_2&=R_C\{K'_0[H_2]V+K'_0[H_1]Z_{10}
                                  +\tfrac12 K''_0[H_1,H_1]V\}.
 \end{split}                                                       \tag{P14}
\]
These are genuine global central inverses on local form sources. The term \(Z_2\) does not depend on any trial field or earlier displacement. We prove the scaled signal formulas, including the unscaled estimates for extraneous angular modes required in **edge-circle-signal** §4, and the regularity used in the physical return. No rotational invariance of the central inverse is assumed.

## 1. Material and Euler terms

Define the Euler fields by
\[
  E_1=Z_{10}-H_1 V_A,\qquad
  E_2=Z_2-H_2 V_A-H_1\partial_A E_1-\tfrac12 H_1^2 V_{AA}.        \tag{P15}
\]
The local subtractions are extended by zero elsewhere. Then \(E_1,E_2\) are homogeneous outgoing solutions on the unshifted central exterior in the chosen conjugation. Their bottom data are
\[
                  -P h_1,\qquad -P h_2-h_1\partial_A E_1 .        \tag{P16}
\]
To check this, use the formal displacement \(\sigma H_1+\sigma^2 H_2\) of \(A\). Expanding the pullback of \(V+\sigma E_1+\sigma^2 E_2\) gives material terms \(Z_{10},Z_2\). Its variational equation at the two orders is exactly (P14), with the comparison needed only near the support since every changed coefficient is supported there. Equivalently the equation at first order for \(E_1\) follows by differentiating the pullback of the local equation for \(V\), then that for \(E_2\) by the second expansion using the homogeneous equation for \(E_1\). These identities are interior differential identities and extend to the boundary by smoothness, without moving an unknown field through the wall. The subtractions are absent outside the chart, and both material terms have zero trace. Finally \(V_{AA}(0,U)=0\) by (AR5) with zero trace, proving (P16). Near the seam \(H_1\) vanishes for every fixed width. Thus for the purpose of the seam coefficients \(E_2=Z_2-H_2 V_A\) there. In particular \(E_2\) has real trace there since \(P h_2\) is real, and
\(\langle\Im E_2\rangle\)
satisfies the homogeneous real meridian equation of (AR3a) with zero bottom trace in that neighborhood. This last fact is exact: average (AR5) with \(\partial_\theta+i\), using the reference coefficients independent of \(\theta\) on the collar.

## 2. Leading data of the quadratic solution

Use \(t=U/\delta,\ y=A/\delta\), \(G=t\phi\), \(J_y=e^{-y|D_t|}\), and \(\mathcal K=|D_t|^{-1}\) on mean-zero functions on the real line. As in (SE3) the latter uses the kernel \(-\log|t-z|/\pi\) there. The conditions after (P11) include the four vanishing moments of \(G\) in the proof of (SE4). That proof, with \(m\) there replaced by \(a+1\), applies directly to \(E_1\). It gives on the support of \(h_1\)
\[
 \begin{split}
     \delta^{-a}\Re \partial_A E_1(0,\delta t,\theta)
                              &\longrightarrow |D_t|G(t,\theta),\\
     \delta^{-a-2}\Im\partial_A E_1(0,\delta t,\theta)
                              &\longrightarrow -\mathcal K\partial_\theta G(t,\theta).
 \end{split}                                                       \tag{P17}
\]
The convergence holds in every fixed smooth order of \(t,\theta\). Furthermore one can take the terms on the left before these rescalings to be the sum of local expressions with only angular frequencies \(1,-1\) and a remainder \(O(\delta^{a+2+4D})\) in **unscaled** smooth norms on this chart to any prescribed fixed order. Indeed the volume construction of (B10) through sufficiently many terms has just these frequencies in the dephased coordinates of the two real components. In the residual argument after (SE4) use \(|\widehat G(\delta\xi)|\le C\delta^{4D}|\xi|^{4D}\) and subtract the Taylor polynomial through order \(4D-1\) in the source variable on the separated transition, taking sufficiently many extra parametrix terms. This gives the asserted bound after application of the fixed exterior inverse. Each such statement is for a finite desired order. Using more terms to obtain higher estimates leaves the exact response unchanged.

Let \(\mathcal E=\operatorname{span}_{\mathbb R}\{1,\cos2\theta,\sin2\theta\}\). Thus the bottom data of \(E_2\) are
\[
        \delta^r R_\delta(t,\theta)
                      +i\delta^{r+2} S_\delta(t,\theta)+e_\delta, \tag{P18}
\]
where \(R_\delta,S_\delta\) are real, take values in \(\mathcal E\) in the angle and have fixed compact transverse support. In each required fixed smooth norm of \(t,\theta\) the limits are
\[
       R_*=-t k-p_1^{-1}\phi |D_t|G,\qquad
       S_*=p_1^{-1}\phi\mathcal K\,\partial_\theta G.               \tag{P19}
\]
The notation \(S_\delta\) for this imaginary profile is local to this chapter, unrelated to the smoothing in (P7). Indeed \(h_1/\delta^a\to\phi/p_1\) and (P17) applies to (P16). The error \(e_\delta\) comes only from multiplication of the smooth central remainder in (P17) by \(h_1\). In any fixed number of angular derivatives, using at most \(2D\) additional physical derivatives, it is \(O(\delta^{r+2+2D})\), with any harmless smaller power if a Hölder estimate is taken. It is supported in \(U\asymp\delta\).

Here and below the effect of this error on the needed unscaled seam traces is \(o(1)\), including all required angular orders. For the finite orders up to \(D\) in angle and total meridian orders up to \(r+6\), this follows directly from fixed inverse and local boundary estimates using at most \(2D\) derivatives on the data. If a higher fixed angular order is desired, the same argument uses angular differentiations in the rotational collar first. One can cut off a thin rotational Dirichlet tube as in §3 of **cost14-price**, solve with this datum there and commute angular derivatives with its equation. The difference from the global response is controlled in every fixed smooth order on the smaller tube by the separated commutator, uniformly in terms of the \(C^0\) norm of the datum. In fact the tube kernel from the support to the commutator is smooth, and the central inverse on that separated source has the required bounds. This proves the assertion using the higher angular derivative bounds of the datum and only fixed meridian orders. No angular modes of the true exterior solution have been set to zero.

## 3. All the needed scaled Euler jets

Let \([Z]_j\) now denote the transverse homogeneous Taylor polynomial at zero of degree \(j\) in the two displayed variables, with the angular coefficient function left intact. For a polynomial originally in \(A,U\) use its same coefficients in \(y,t\) when comparing with the following limits. Define for any compactly supported smooth real profile \(R\) the regularized primitive
\[
   \mathcal T_R(y,t,\theta)=\frac1{2\pi}\int_{\mathbb R}
        \frac{e^{itv-y|v|}-\mathbf1_{|v|\le1}}{|v|}
                               \widehat R(v,\theta)\,dv .          \tag{P20}
\]
It is smooth up to the half-plane boundary, \(\partial_y\mathcal T_R=-J_y R\), and harmonic in \(y,t\). Its additive constant does not affect any homogeneous degree \(\ge2\) of \(y\mathcal T_R\).

For \(0\le j\le r+4\), in every fixed angular order one has
\[
 \begin{split}
    \delta^{j-r}[\Re E_2]_j
                    &\longrightarrow [J_y R_*]_j,\\
    \delta^{j-r}[\Im E_2]_{j+2}
                    &\longrightarrow
                         [J_y S_*+y\partial_\theta\mathcal T_{R_*}]_{j+2}.
 \end{split}                                                       \tag{P21}
\]
These are coefficients in the **reference** undeformed chart. The imaginary constant at the seam is zero and its first degree is bounded by \(C\delta^{r+1}(1+|\log\delta|)\). In particular the lower degrees omitted from a higher triangular change of coordinates contribute \(o(1)\) after scaling for that higher degree. Moreover all terms of \(E_2\) outside \(\mathcal E\) in these unscaled jets are \(o(1)\), not merely bounded after scaling.

Here are details of the uniform limits and the unscaled assertion. Apply the volume expansion of (B10) with \(n=0,\pm2\) to the finite angular data in (P18), now using a **positive** Dirichlet datum. The omitted low joint frequencies and the full global return have unscaled \(C^q\) error \(O(\delta^{r+1})\) on the chart for any desired fixed \(q\), by the \(L^1\) source estimate in **arc-multiplier** §3. This is sufficient even at the lowest claimed scaled orders. Use the preceding separate estimate for \(e_\delta\). The dephased mode rule here is to take the half-sum of the \(n+1,n-1\) propagators on the real components and their difference divided by \(2i\) from the real to the imaginary coordinate, with the negative of that difference from the imaginary to the real coordinate. The incoming conjugate is used for the second propagator if one uses the global inverse. The local coefficients in (B10) are the same real differential coefficients for both. Thus the local terms have frequencies only in \(\mathcal E\), and the unscaled assertion follows.

For the half-sum the amplitude on \(e^{i\xi U}\) is \(e^{-\lambda A}\) plus terms of order \(\lambda^{-1}\) for \(\lambda=(\xi^2+n^2)^{1/2}\ge1\). For the difference divided by \(2i\), the first term and remainder are
\[
          -\frac{n}{i\lambda^2}(\lambda A)e^{-\lambda A}
                          +O(\lambda^{-3}) .                      \tag{P22}
\]
As after (SE4), the first odd insertion at fixed \(n\) is \(2n/\lambda^2\) times the shift sign, because \(v(0,U)=1\). Solving the decaying constant-coefficient equation with zero increment at the bottom gives (P22). All further insertions with this parity cost at least one more inverse power. The terms and remainder estimates are for bounded smooth amplitudes in \(\lambda A,U\), after factoring the respective powers, with any fixed number of these derivatives. These statements apply to each chosen finite parametrix truncation, with the global errors already bounded.

For the half-sum, put \(v=\delta\xi\) in the Fourier integral with boundary transform \(\delta\widehat R_\delta(\delta\xi)\) or \(\delta\widehat S_\delta(\delta\xi)\) after removing its amplitude power. Scaled derivatives in \(y,t\) of order \(h\) cost at most \(C_h(\delta\lambda)^h\) for \(\lambda\ge1\), including derivatives of the slow coefficient. The leading term converges by dominated convergence to the indicated Poisson extension. The errors have an extra factor \(\lambda^{-1}\) and tend to zero, at worst \(O(\delta(1+|\log\delta|))\) at degree zero. The imaginary-to-real transfer already has an extra factor \(\delta^2\) and causes no difficulty.

In the real-to-imaginary transfer divide the amplitude additionally by \(\delta^2\). For a scaled jet of degree \(h\ge2\), the leading term of (P22) at the origin gives the derivatives of \(y\partial_\theta\mathcal T_{R_*}\), since
\[
          -\frac{n}{i}\,
            \frac{y e^{-y\sqrt{v^2+\delta^2 n^2}}}
                 {\sqrt{v^2+\delta^2 n^2}}
\]
is the amplitude before the tangential exponential. There is at least one additional derivative after differentiating \(y\), making the resulting multiplier locally integrable at \(v=0\). The sign is \(+i n\). The bound on a differentiated remainder, including the extra division, is
\(C_h\delta^{h-2}\lambda^{h-3}\), at most
\(C_h'\delta(|v|+\delta)^{h-3}\)
on the cutoff with fixed \(n\). Its integral is \(o(1)\) against the uniformly rapidly decreasing transforms, also for \(h=2\). For the first derivative the principal integral costs \(O(1+|\log\delta|)\) and the remainder costs \(O(1)\) by integrating \(C\delta(|v|+\delta)^{-2}\). The imaginary constant is zero by (P16) near the seam. This proves (P21) and the first-degree bound. All estimates include one derivative in the amplitudes because the central construction is linear plus quadratic in them.

## 4. Consequences for the exact calibration

In the notation of **edge-circle-signal** write
\[
     i_{j+2}=\left.[U^{j+1}]\partial_A\langle\Im E_2\rangle\right|_{A=0}
\]
for the divided normal coefficients. The angular mean in (P21) kills the derivative of the primitive. Using
\[
               \langle S_*\rangle=
                \frac{f\mathcal K(tg)-g\mathcal K(tf)}{2p_1}
\]
and the off-support kernel \(1/(\pi(t-z)^2)\) of \(-|D_t|\) near \(t=0\), we get
\[
      \delta^{j-r} i_{j+2}\ \longrightarrow\
        \frac{j+2}{2\pi p_1}\int_{\mathbb R}
            t^{-j-3}\big(f(t)\mathcal K(zg(z))(t)
                         -g(t)\mathcal K(zf(z))(t)\big)\,dt
                         \quad(r\le j\le r+3).                   \tag{P23}
\]
In particular the scaled limit does not depend on \(k\), and all coefficients \(i_1,\ldots,i_{r+1}\) tend to zero by (P21) and the low bound there. These are precisely the inputs for (D5).

For the part linear in \(k\) we have \(R_*=-t k,\ S_*=0\). Thus the real degree-\(j\) polynomial in (P21) is a planar harmonic with bottom coefficient \(-[t^j]t k\) and normal coefficient
\(\partial_t^{j-1}|D_t|(t k)(0)/(j-1)!\).
Call it \(B_j\), and let the harmonic \(T_{j+1}\) be the unique homogeneous primitive with \((T_{j+1})_y=B_j\). By (P20), \([\mathcal T_{R_*}]_{j+1}=-T_{j+1}\). So the imaginary degree \(j+2\) contribution is \(-y\partial_\theta T_{j+1}\), as in (D9). For the parts quadratic in \(f,g\) all scaled limits are finite. Passing to the physical coordinates of (B1) in the mirror rows gives the degree factors \(b^{-j}\) and \(b^{-j-2}\). Indeed the linear part is \(a_{\rm phys}=bA,\ u_{\rm phys}=bU\), and every higher Taylor term uses a lower coefficient bounded by (P21) or the first-degree bound with an extra power of \(\delta\) after scaling. The coordinate change has no angular dependence in the reference meridian chart. This proves all of §4 of **edge-circle-signal**, in particular smallness of every old projected row at \(j<r\) and of the unscaled out-of-band parts through \(j=r+4\). The scaled limits here supply the rank calculation. The exact unscaled cancellations still require (D10).

## 5. Weighted bounds, low projection and the strong product

For every fixed order needed through \(D\), the full material field obeys
\[
       \|\partial^j Z_2\|^*_{0,\beta;\mathrm{ball}}
               \le C\delta^r(\delta+d_*)^{-j}
                       \qquad(0\le j\le D) .                      \tag{P24}
\]
One can take balls of radii \(c(\delta+d_*)\) with some small fixed \(c>0\) in the working tube and the star scaled by the corresponding radius. At its outer edges use the larger chart. The estimates hold in each required smooth order away from the seam, with a uniform bound \(O(\delta^r)\) also at fixed separated observations.

For proof, the Euler datum (P18) has sup norm \(O(\delta^r)\) and scaled derivatives at scale \(\delta\) bounded by \(C\delta^r\) through the required orders, from (P17)–(P19) or the local estimates on \(E_1\). The true homogeneous Euler field has the same sup norm bound on the tube. For example use the bounded smooth central cavity between the wall and a fixed thin outer parallel surface. On that surface the separated Poisson kernel gives \(O(\delta^r)\). In the thin layer the first Dirichlet eigenvalue is greater than one by Poincaré in the normal direction. Comparison for each sign of each real physical coordinate against \(C\delta^r(1+A_0(s_0-A_0)/s_0^2)\) gives the bound, with \(A_0\) distance to the wall and \(s_0\) the fixed sufficiently small layer thickness. Indeed the \(-\Delta-1\) image of the barrier factor is positive by the bounded Laplacian of distance and the leading \(2/s_0^2\). The conjugation on the chart is smooth and invertible. Apply rescaled smooth Dirichlet estimates at radius comparable to \(\delta\) where \(d_*\lesssim\delta\), and radius comparable to \(d_*\) where the bottom datum is absent, with the latter range starting sufficiently far beyond the support. This gives (P24) for \(E_2\). For \(H_2 V_A\) the bound follows from \(V_A=O_1\). For \(H_1\partial_A E_1\) and \(H_1^2 V_{AA}\) it follows by their supports and the scale-\(\delta\) bounds in (SE4) or (P4), and smoothness of \(V\). Thus (P24) follows for \(Z_2\). In particular
\[
                     \|Z_2\|_{\mathcal B^{r-1}}
                                  \le C\delta^{1-\beta}           \tag{P25}
\]
through maximum \(D\). The ordinary Hölder bound uses the next derivative and the sup norm by interpolation. In the higher weighted seminorms multiply (P24) at order \(j\) by \(d_*^{j-r+1-\beta}\) and distinguish \(d_*\le\delta\) and \(d_*\ge\delta\).

The field \(Z_2\) lies in \(\mathcal Y\) of **arc-low**: its bottom trace is zero and its equation jets through the required low degrees vanish since the first shift is absent near the seam and the second starts in degree \(r-1\). For the low \(\mathcal J\) rows, (P15) has no contribution from the first shift and \(H_2V_A\) starts in degree \(r\). By (P21) and its first-degree estimate the low data are \(O(\delta^{r-L-1})\) in every fixed smooth angular norm. The same smallness holds for their lift into \(C^{D,\beta}\) and for the finitely normalized smooth norms after \(\mathcal C_L\) by (AR19). The exponent is deliberately relaxed. Thus \(\Pi Z_2=Z_2-\mathcal D\mathcal J Z_2\) obeys (P25) as well, and \(\Pi Z_2\) belongs to \(\mathcal X\). The projection here is important. One must not multiply an arbitrary unprojected nonvanishing low jet by coefficients of limited ordinary regularity and infer full high regularity of the product.

In particular the strong field comparison can include the term \(K_H\Pi Z_2\), with the **old** shift in (P1). Its flux and mass terms tend to zero in \(C^{D-1,\beta}\). Indeed the first form coefficients are bounded in \(\mathcal B^{p-1}\) and vanish in order 22. The gradient of \(\Pi Z_2\) is small in \(\mathcal B^{r-2}\) and vanishes in order 23. Use the product rule in **arc-low** §1 with \(k=r-2,\ l=19\), since \(k+l=r+17=D-1\). The order of each factor is available through the common maximum. The same argument covers terms with smooth flat coefficients and the low differentiated terms. Each estimate holds with one derivative of the inputs by the same bounds and the product rule.

For the other comparison needed at second order, on the annular support of \(H_1\), (P4) gives
\[
 \begin{split}
   &\delta^2\big\|
         K'_H[H_1] Z_1-K'_0[H_1]\mathscr L H_1
                            \big\|_{C^{D-2,\beta}_{\rm sc}}
                                         \le C\delta^{r+22},\\
   &\delta^2\big\|
         K''_H[H_1,H_1]\mathcal V-K''_0[H_1,H_1]V
                            \big\|_{C^{D-2,\beta}_{\rm sc}}
                                         \le C\delta^{r+22}.      \tag{P26}
 \end{split}
\]
Here \(K'_H,K''_H\) use the old chart with its smooth flat base changes, whereas the subscript zero on the comparison terms refers to the unsmoothed central operator. In the scaled form each \(H_1\) costs \(O(\delta^{a-1})\), the earlier shift in the coefficients gains \(\delta^{22}\), and the trial difference is \(O(\delta^{24})\). The first difference can use \(Z_1-\mathscr L H_1=O(\delta^{a+23})\) on these balls. The old vanishing bounds after scaling through order \(D\) follow from (B7) and (P1). This gives (P26) directly by differentiating products, and the strong ordinary errors go to zero since \(r+22>D+\beta\). The distinction between first-order compensation at a variable trial and second-order compensation at a fixed central field is what permits the exponents in these bounds.

**edge-circle-signal**

# The four independent mean signals of a narrow real angular pulse

This note computes the profile rank and the finite-dimensional calibration. The comparison is the analytic circle (AR3a),(AR4), with $U$ the wall coordinate, $A$ the transverse coordinate and $P(U)=V_A(0,U)$, $p_1=P'(0)=b^{5/2}$. The angular coordinates are those of (B1), with angle convention $z+iy=\rho e^{i\theta}$. The companion narrow-pulse estimates are required to transfer the signals to the actual nonlinear equations. The scope of the input used from those estimates is laid out in §4 below.

## 1. Variables

Let $r\ge128$ be a multiple of four, with the rows through degree $r$ already imposed. Add the block $r+1,\ldots,r+4$. Put $a_*=r/2$ and $0<\delta\ll1$. In the fast coordinate $t=U/\delta$, consider the real changes to the wall
$$
 \begin{split}
 h_1&=\delta^{a_*}\frac{U}{P(U)} h(t,\theta),
            \qquad h(t,\theta)=f(t)\cos\theta+g(t)\sin\theta,\\
 h_2&=\delta^{r-1}\frac{U}{P(U)} k(t,\theta).                    \tag{D1}
 \end{split}
$$
Here $f,g$ have compact supports in $(1,2),(3,4)$ respectively, with the same arbitrary finite list of homogeneous linear conditions permitted on each input separately. The lists can also differ. We include the zero moments $\int t f=\int t g=0$. A finite family of extra joint linear conditions may be imposed by requiring their restrictions on each input to vanish separately. These lists are fixed before choosing the profiles. The function $k$ has only angular modes $0,\pm2$, compact transverse support and Taylor series beginning at degree $r-1$ or later. The wall extension in the material change may include the specified normal cutoff equal to one on the wall.

The linear and quadratic Euler boundary changes in the reference coordinates are
$$
        -P h_1,\qquad
        -P h_2-h_1\partial_A e_1
                     -\tfrac12 h_1^2 V_{AA}\big|_{A=0},          \tag{D2}
$$
where $e_1$ is the first Euler field. The last term vanishes because $V$ has zero trace and (AR5) has no first normal derivative. This is the Taylor convention in which the second slot is the actual quadratic contribution, with the factor $1/2$ already included. Both components are those of $F+iW=e^{-i\theta}\sqrt\rho\,\mathcal U$. We shall use

* independent control of the four mean pressure coefficients $i_{j+2}$ of (C5) for $r\le j\le r+3$, by $g$ with $f$ fixed,
* cancellation of the pulse in $l_j(F)$ and the nonconstant part of $l_{j+2}(W)$ for $r\le j\le r+4$, by $k$.

The last degree needed for the second set is one larger. The resonance (C7) is what permits the shorter mean list.

## 2. The skew pairing and its rank under arbitrary finite restrictions

Let $|D|$ have symbol $|\xi|$ on the real line and use
$$
              \mathcal K p(t)=-\pi^{-1}
                       \int_{\mathbb R}\log|t-z|\,p(z)\,dz
$$
for $|D|^{-1}$ on compactly supported smooth zero-integral functions. This convention follows by integrating in the normal variable the Poisson kernel $a/(\pi(a^2+t^2))$ from zero to infinity against the input: the logarithmic constant cancels and the transform on these inputs is $|\xi|^{-1}$. On data supported away from zero, the kernel of $-|D|$ near the evaluation point is $1/(\pi(t-z)^2)$ by the normal derivative of the Poisson kernel.

For clarity the leading terms needed from the first normal derivative of $e_1$ in (D2), on the fast scale, are
$$
  \Re\partial_A e_1\sim\delta^{a_*}|D|(t h),
      \qquad
  \Im\partial_A e_1\sim-\delta^{a_*+2}\mathcal K(t\partial_\theta h).
                                                                    \tag{D3}
$$
These signs correspond to the negative datum in the first slot of (D2). In the frozen half-plane the first real field is the Poisson extension of $-t h$ after removal of $\delta^{a_*+1}$. With the same scaled normal variable $y=A/\delta$, its imaginary companion at the two-order shift solves the equation with source $-2\partial_\theta$ of the real field and zero bottom trace. Its Fourier particular solution is $-y e^{-y|\xi|}\widehat{t\partial_\theta h}/|\xi|$, giving (D3). This calculation is only of the limiting terms. The exact errors are needed as indicated in §4.

The mean imaginary bottom datum in the second slot of (D2), after division by $\delta^{r+2}$, consequently has the limiting value
$$
        B(t)=\frac{f(t)\mathcal K(zg(z))(t)-
                          g(t)\mathcal K(zf(z))(t)}{2p_1}.         \tag{D4}
$$
The real part of the datum has no contribution to the imaginary mean through the reference propagation, since angular averaging removes the only off-diagonal coupling. The pressure derivative of a positive datum uses $-|D|$. The four limits we require for the divided Taylor coefficients are
$$
     \delta^{j-r} i_{j+2}\ \longrightarrow\
     \mathcal L_j(f,g)=\frac{j+2}{2\pi p_1}
       \int t^{-j-3}\left(f(t)\mathcal K(zg(z))(t)-
                         g(t)\mathcal K(zf(z))(t)\right)\,dt,
       \quad r\le j\le r+3.                                      \tag{D5}
$$
Indeed the $(j+1)$-st derivative of the kernel at zero divided by $(j+1)!$ is $(j+2)/(\pi t^{j+3})$. In particular, the factor $p_1$ in (D4) is used only once.

**Rank lemma.** With any fixed finite lists of homogeneous linear restrictions as in §1, one can take one $f$ and four $g$ directions so that (D5) gives an invertible real matrix. The same assertion holds with any finite list of distinct nonnegative indices in (D5).

To prove it, first ignore restrictions on the $g$ directions and choose any finite number of nonzero $f_\nu$ satisfying all the $f$ conditions, with compact supports in pairwise disjoint open intervals whose closures lie in $(1,2)$. Each choice is possible by finite codimension. We show that all the functionals $\mathcal L_j(f_\nu,\cdot)$ are linearly independent on $C_c^\infty(3,4)$, interpreting the same integral formulas there even before imposing the zero moment. Drop the nonzero constants depending only on $j$. If their linear combination vanishes, there are real linear combinations $P_\nu(t)$ of the powers $t^{-j-3}$ with
$$
  \sum_\nu\int f_\nu(t)
                \{sP_\nu(t)-tP_\nu(s)\}\log(s-t)\,dt=0,
                     \qquad 3<s<4 .                              \tag{D6}
$$
Use the holomorphic continuation from this interval into the upper and lower half-planes with the corresponding branches of the logarithm. Both continuations vanish. The difference of their limits at $1<s<2$ gives, up to the nonzero common constant,
$$
 \sum_\nu \left\{s\int_{t>s}f_\nu(t)P_\nu(t)\,dt
                  -P_\nu(s)\int_{t>s} t f_\nu(t)\,dt\right\}=0.   \tag{D7}
$$
The limits hold by the locally integrable logarithmic singularity, for example by splitting at distance $\epsilon$ from $s$ and bounding the short integral by $C\epsilon(1+|\log\epsilon|)$ uniformly as the imaginary part tends to zero.

Consider the rightmost support interval first. Only its own term in (D7) remains there. Drop its index. Writing $A(s),B_0(s)$ for the two integrals, we have $s A=P B_0$. Differentiation gives $A=P' B_0$ since the endpoint contributions cancel. Thus $(sP'-P)B_0=0$. The function $B_0$ is not identically zero on that interval by its derivative $-s f(s)$, so $sP'-P$ vanishes on a nonempty open interval. The allowed negative powers force $P=0$. Descend through the finite list to prove independence.

The subspaces spanned for individual $\nu$ therefore form a direct sum. If there are $d$ restrictions on $g$, their common kernel has annihilator of dimension at most $d$, also algebraically without continuity assumptions on the functionals. Among more than $d$ of these subspaces at least one meets that annihilator only in zero. Take its $f_\nu$ as $f$. The restricted functionals on $g$ are independent, so evaluation onto the finite-dimensional output is surjective. Choose four real directions there dual to the four rows of (D5). This proves the lemma. In particular disjoint transverse supports do not eliminate the mean interaction. The nonlocal logarithmic operator is essential.

## 3. The finite real profile compensator

Consider the contribution of $k$ alone in the real second Euler boundary datum, namely $-\delta^r t k(t,\theta)$. For $j=r,\ldots,r+4$ the two real data we use are
$$
   d_j(k)=-[t^j]\,t k(t,\theta),\qquad
   e_j(k)=\frac{1}{(j-1)!}
                 \partial_t^{j-1}|D|(t k(t,\theta))\big|_{t=0}.  \tag{D8}
$$
These can be independently prescribed within the angular space $E=\operatorname{span}_{\mathbb R}\{1,\cos 2\theta,\sin2\theta\}$. Use cutoffs of the monomials $t^{j-1}$ near zero to prescribe $d_j$. Then use profiles supported away from zero, for instance in $(5,6)$, to correct the remaining $e_j$. The restrictions of those five functionals to this interval are integrals against nonzero constant multiples of $t^{-j}$, by the kernel calculation of §2. They are independent. This gives a fixed linear selection of compactly supported smooth profiles having the required initial vanishing. Their span is finite dimensional.

Use fast planar coordinates $y=A/\delta,\ t=U/\delta$. In degree $j$ let $T_{j+1}$ be the planar harmonic homogeneous polynomial for which $B_j=(T_{j+1})_y$ has value $d_j t^j$ and normal derivative $e_j t^{j-1}$ on $y=0$. These choices are unique because a homogeneous harmonic is determined by its two Cauchy coefficients and differentiation in $y$ is bijective between the harmonic spaces of positive adjacent degrees here. In fast coordinates, the scaled real degree $j$ and imaginary degree $j+2$ limiting terms from $k$ are
$$
                     B_j,\qquad -y\partial_\theta T_{j+1}.       \tag{D9}
$$
Indeed the real leading field has the Dirichlet and normal terms of (D8). The imaginary limiting field has zero trace, source $-2\partial_\theta B_j$ and normal coefficient of degree $j+1$ read by applying $-\mathcal K$ to $\partial_\theta(t k)$ at this order. The identity for the two normal derivatives follows by
$$
          (i\xi)^{j+1}(-1/|\xi|)=(i\xi)^{j-1}|\xi|.
$$
The differentiated multiplier is integrable at zero against the smooth profile transform for $j\ge1$, so this does not require a zero integral on $t k$. Direct differentiation of (D9), using $T_{tt}=-T_{yy}$, gives the same derivative relation. In the original variables and physical frame, the limiting contributions to $\delta^{j-r}l_j(F)$ and $\delta^{j-r}l_{j+2}(W)$ acquire the nonzero factors $b^{-j}$ and $b^{-j-2}$ respectively. Higher terms of the analytic coordinate change have smaller powers after this scaling due to their use of lower degree jets.

For each $j$ the map from $d_j,e_j$ to the real and nonconstant imaginary rows in this limit is onto $E\times E_*$, where $E_*=\operatorname{span}_{\mathbb R}\{\cos2\theta,\sin2\theta\}$. Here is the rank check. For a scalar $T$, vanishing of the first functional in (B5) implies that $T_y$ is symmetric in $y,t$. Then $\Delta(y T)=2T_y$ is symmetric, so if the second functional vanishes, $yT$ is symmetric too. In the two assertions one uses that the odd part is harmonic with zero derivative and zero value on the diagonal. Thus $T=tD$ and $D$ is symmetric, with both $tD,yD$ harmonic. The equations give $yD_t-tD_y=0$, so $D$ is radial. The radial equation $D''+3D'/R=0$ for a smooth radial factor of a linear harmonic forces $D$ constant. Its degree is $j>0$, so $T=0$. These two functionals are independent. In (D9) the second includes an angular derivative which is bijective on $E_*$ and kills the mean. Choose the input for its undifferentiated scalar functional to have mean zero. This gives a linear selection of $5$ real parameters for each $j$ and hence $25$ in all, with invertible limiting map onto the specified rows. In particular the second slot is used only for the projected angular equations here. No claim of a mean rank for the first variation is needed.

## 4. Required narrow-pulse estimates and exact row choices

The notation here specifies precisely how the algebra applies when the central comparison outside the tube is not rotational. Use the second central field $Z_2$ of (CS2) of **../mt-20261221/circle-return.md**, in the normalization in which the material correction of the second displacement must be removed. Near the seam the Euler field for this term is
$$
                    E_2= Z_2-s_2 V_A ,
$$
where $s_2$ is the extended second shift in (D1). The other terms of the material-to-Euler change contain the first shift, zero on a neighborhood of the seam for fixed $\delta$. The field $E_2$ satisfies the original homogeneous dephased equation on the local reference fluid and has real trace near the seam, by (D2). In particular $Z=\langle\Im E_2\rangle$ fulfills exactly (C2) with zero trace on that sheet. The contribution to the averaged rows uses this **exact** reference equation, not just the scaled limiting normal derivatives.

For application the following estimates on $E_2$ are sufficient. They are the inputs from the narrow-pulse proof. Each small-error assertion is on bounded coefficient sets including one derivative in those coefficients.
   
1. For $j=r,\ldots,r+3$ the scaled mean normals $\delta^{j-r}i_{j+2}$ converge to (D5), and $i_1,\ldots,i_{r+1}=o(1)$. The notation in the latter assertion means that each of the listed lower coefficients tends to zero. It is sufficient that the contribution of $k$ to the scaled limits in (D5) be zero.
2. For $j=r,\ldots,r+4$ take the real row $l_j(\Re E_2)$ projected onto $E$ and the imaginary row $l_{j+2}(\Im E_2)$ projected onto $E_*$. After multiplication by $\delta^{j-r}$, the linear contribution of $k$ converges to the invertible map in §3. The remaining contributions to these scaled rows from $f,g$ have bounded quadratic coefficients. For the limiting inverse argument below even convergence of these latter coefficients is unnecessary.
3. The contributions outside $E$ to both rows before scaling tend to zero through the required fixed smooth angular orders. The old projected rows for $j<r$ likewise tend to zero without scaling. Nonzero angular content outside $E$ from the global return must be controlled here, rather than dropped because the shapes in (D1) have few modes.

The errors in replacing the fully pulled-back nonlinear trial by this Euler contribution, and the strong field residual, are separate estimates in the physical return. We have stated the requirements on just the second central term to avoid applying a Fourier truncation to the true field.

## 5. Calibration before dividing back by the powers of the width

Let $\mathsf C$ be the real invertible four-by-four matrix (C10) of **edge-circle-resonance.md** at $j=r+2$, with all lower inputs held at zero. Given $c\in\mathbb R^4$ in any fixed bounded ball, put $d=\mathsf C^{-1}c$, in increasing order of the indices. We select the four $g$ coefficients and the $25$ coefficients of $k$ to enforce **at the finite positive width** the following equations for $E_2$:
$$
 \begin{split}
           i_{r+2+q}&=d_q,\qquad 0\le q\le3,\\
       \operatorname{proj}_{E} l_j(\Re E_2)&=0,\qquad
       \operatorname{proj}_{E_*} l_{j+2}(\Im E_2)=0,
                           \qquad r\le j\le r+4.                 \tag{D10}
 \end{split}
$$
Number the entries of $d$ from zero. The profiles are allowed to depend on the width and the parameter $c$; all remain in their fixed finite spans.

To solve, multiply the first four equations by $\delta^q$ and each projected equation by $\delta^{j-r}$. In coefficient variables $(v,w)$ for $g$ and $k$, the map of left sides has the form
$$
           (v,\ \mathsf B w+\mathsf P_\delta(v))+o_{C^1}(1)
$$
on fixed bounded sets. Here the dual directions of §2 are used; $\mathsf B$ is the fixed invertible matrix of §3; $\mathsf P_\delta$ is polynomial of degree at most two with uniformly bounded coefficients by §4. The scaled right side is $((\delta^q d_q)_{q=0}^3,0)$. The main map has explicit inverse $(v',w')\mapsto(v',\mathsf B^{-1}(w'-\mathsf P_\delta(v')))$. It and its first two derivatives are uniformly bounded on any fixed bounded ball. Applying that inverse gives the identity plus a $C^1$-small error. Contraction on a fixed enlargement of the right-side ball and ordinary differentiation give uniformly bounded selections, including first derivatives in $c$. The functions are smooth in $c$ for fixed $\delta$ by the finite inverse function theorem because the true central map is polynomial in the finite inputs at this order. The same construction works on a neighborhood of the chosen closed ball. It does not require a uniform inverse estimate for the unscaled moment equations.

Now remove the nonzero factors $\delta^q,\delta^{j-r}$. The projected equalities in (D10) are exact. This is essential: a small error in a scaled row need not be small in the original equation. The lower mean normal coefficients of the increment are $o(1)$. By (C10) and §3 of **edge-circle-resonance**, the mean rows at degrees $r+3,\ldots,r+6$ change by $c+o(1)$, the earlier mean rows by $o(1)$, and the unused coefficient $i_{r+6}$ has no effect on these conclusions. All statements hold with one derivative in $c$. The nonconstant imaginary rows before taking the zero-mean primitive, and the real rows, change by $o(1)$ by the exact cancellations and §4. Thus the finite pulse provides the four missing scalar directions while leaving the other measured rows small. This conclusion uses the second-order calculation and the lagged resonance. It would fail if the imaginary signal were replaced throughout by just the angular derivative of the first-order real data.

**circle-return**

# The whole-circle four-degree step in the physical residual

## 1. The setup before adding a finite pulse

Suppose the whole-circle system through $r\ge128$, $4\mid r$, has a smooth regular solution on both Hölder exponents, with (CS1) and (B3) included as in **circle-start**. At this point one may first insert a finite group of endpoints, by **sp15-arc-pairs** with $m=r+1$. That argument uses (B3) on a neighborhood of the marked point. The constant mean projection is allowed here because all earlier means are separately enforced. The added finite mean rows stay small under that insertion by the same estimates for the *raw* imaginary jets in (B14) before taking a primitive. Earlier observations in the tube may be read with the separate physical solver of (B24).

Next add the four projected pairs (B3) for $r+1$ through $r+4$ by **arc-induct** §§1–4, one degree at a time, using $\chi_*=1$. Keep all previous mean rows, including the one at $r$. The raw smallness just cited also applies at each of these steps to every strictly earlier mean row. Take the four widths positive, sufficiently small in succession and now fixed. This gives a smooth regular solution $x_0$ of the resulting system $S$, on both scales with
$$
         p=r+4,\qquad D=p+14=r+18,\qquad \beta=1/2,\ 1/4 .
$$
Here $x$ denotes the variables of this system, including its regular field. The four means not yet imposed are denoted by $Q(x)\in\mathbb R^4$, at degrees $r+3,\ldots,r+6$ of $W$. We now work on small fixed bounded neighborhoods of $x_0$ with the four new widths held fixed. We cannot treat the new pulse below as small in the $p$ norm.

Use $a_*=r/2$ (not the physical variable $a$). The additional real displacement in the chart, before the fixed smoothing, is $s_1+s_2$, of sizes $\delta^{a_*}$ and $\delta^{r-1}$ respectively in coordinates scaled by $\delta$. Both shifts have the fixed outer factor $U/P(U)$. The first has support at transverse distance comparable to $\delta$, and zero seam jets. The second has transverse support at most $C\delta$, begins at degree $r-1$, and has a smooth rescaled profile. The parameters $c$ range in a bounded finite-dimensional ball. The preceding pulse chapters specify the shapes, the unscaled powers and their moment conditions. We use their first two response terms $Z_1,Z_2$ in the trial system, in the same dephased chart. In particular $Z_1$ is a localized correction to the **trial** operator and $Z_2$ uses the exact central inverse, with
$$
  Z_2=R_C\Big\{K'_0[s_2]V
              +K'_0[s_1]\mathscr L s_1
              +\tfrac12 K''_0[s_1,s_1]V\Big\}.                  \tag{CS2}
$$
Primes with subscript zero here refer to the unsmoothed reference chart, as in (B19). Work in the convention that the comparison, trial and inverse are written in dephased coordinates on the tube.

Here are the properties of the corrections used in the argument. All estimates include one derivative in $(x,c)$. Bounds in scaled norms include the corresponding scaled Hölder seminorms.

* $Z_1$ has zero transverse jets through the orders needed for (B3),(CS1), belongs to $C^{D,\beta}$, and has the small strong first-order equation error in the pulse construction. Its dependence on the trial $v$ uses only finitely many seam jets on which $Z_1$ itself is zero. On the support of $s_1$, its difference from $\mathscr L s_1$ in scaled norms through $D$ is $O(\delta^{a_*+23})$ (a loss of one power here is harmless). The localized construction has polynomially bounded norms through $D$ in $\delta^{-1}$, and tends to zero off the seam in the orders used below.
* $Z_2$ is independent of $v$, belongs to $C^{D,\beta}$ at fixed $\delta$, is small in $\mathcal B^{r-1}$ through maximum $D$ and has low row data small in every fixed smooth angular norm. These last two estimates follow also directly from (CS2). For $s_2$, the displacement is small in $\mathcal B^{r-2}$ by (B8) with $m=r$ (or the same scaled bounds for the finitely many angular modes). For the two quadratic terms use the scale bounds on $\mathscr L s_1$ from the first-order calculation. On $d_*\asymp\delta$ the linear coefficients with $s_1$ have size $O(\delta^{a_*-1})$ and $\nabla\mathscr L s_1$ has size $O(\delta^{a_*})$ in the corresponding scaled norms. The quadratic coefficients act on $V=O_2$. Thus the fluxes have size $O(\delta^{r-1})$ and are small in $\mathcal B^{r-2}$ through maximum $D-1$. Use **arc-low** §1. These estimates hold with arbitrarily many *fixed* extra angular differentiations, since the profiles have boundedly many angular frequencies and the central coefficients are invariant on the chart. Derivatives of the localized rotation away from that chart are handled by the separated smooth estimates of **arc-induct** §3. This also proves the assertion for the low rows. In fixed separated smooth regions $Z_2$ tends to zero in every needed fixed order by the smooth homogeneous estimates.

We record two further bounds for clarity. Throughout $d_*\le C\delta$, the $C^{D,\beta}$ norm of $Z_1$ in coordinates scaled by $\delta$ is $O(\delta^{a_*+1})$ by the template bounds, with the angular coordinate scaled as well. For $Z_2$ a rougher bound suffices. Each flux and mass source in (CS2) is supported in $d_*\le C\delta$, of scaled size at most $C\delta^{r-1}$ there. Thus the global variational solution has $H^1$ bound $C\delta^r$, since the support volume is $O(\delta^2)$. On balls of radius comparable to $\delta$ along the seam the rescaled gradient has $L^2$ norm at most $C\delta^{r-1/2}$. The value has the same scaled bound by the zero bottom and Poincaré on slightly larger half balls. The scaled right side has size at most $C\delta^r$ in the corresponding divergence estimates. Local boundary estimates then give
$$
            \|Z_2\|_{C^{D,\beta}_{\rm scaled}}\le C\delta^{r-1/2}
                   \qquad(d_*\le C_0\delta).                     \tag{CS3}
$$
These estimates follow for example by the usual local $L^2$-to-sup bound for a smooth uniformly elliptic equation with smooth source on the fixed larger half ball, followed by Schauder estimates there. The $L^2$-to-sup bound also follows by the local $H^2$ estimate and three-dimensional embedding, since scaled source derivatives are available. The constants are uniform for each fixed $C_0$. The same argument applies after a fixed number of angular derivatives by the cutoff rotation. In particular the jet coefficient of degree $l$ through the low orders is $O(\delta^{r-1/2-l})$ even with the finite extra angular derivatives. The Taylor convolution lifting of those low jets on $d_*\le C_0\delta$ satisfies (CS3) as well. To see this one may use the moment cancellation proof of the lift with smooth coefficients, or directly differentiate the convolution written as an integral of translates with a Schwartz kernel. Terms where derivatives hit its distance scale are controlled by Taylor subtraction through any required fixed order in $\theta$. The recurrence for the remaining low jets only uses fixed smooth multipliers and earlier degrees. Thus (CS3) holds for $\Pi Z_2$.

## 2. Return of the high-cost variation to the true field equation

Write $H$ for the old displacement (including all four new projected pairs) and $\mathcal V$ for the old trial. In the enlarged problem set
$$
        H^+=H+s_1+s_2,\qquad
        \mathcal V^+=\mathcal V+Z_1+\Pi Z_2 .                     \tag{CS4}
$$
In this formula the physical motion includes the change in (AR21). This is an admissible trial in the original constrained variables at every fixed $\delta>0$. In fact the change of field variable is
$$
  v^+=v+Z_1+\Pi\{Z_2-\mathscr L(s_1+s_2)\}.                       \tag{CS5}
$$
Here $Z_2$ is in the jet output space: $s_1$ is supported off the seam and $s_2$ starts in sufficiently high order. The map in the $v$ fiber is an affine isomorphism. The part of $Z_1$ depending on $v$ is linear in its indicated jets, has zero jets there, and hence squares to zero. Everything else added is independent of $v$. Thus one can recover those jets first and then subtract the changes. This holds on the stated scales at the fixed stage. No small inverse norm in $\delta$ for this coordinate change is asserted.

We claim the first two equations of (B18) in these new coordinates are a $C^1$ perturbation tending to zero **in difference from the old equations**. In the field residual it suffices to prove that
$$
                  (\mathcal V^+-Y^+)-(\mathcal V-Y)
                         \longrightarrow0\quad\text{in }C^{D,\beta}
                                                                     \tag{CS6}
$$
on the working tube, with first derivatives. Indeed the first equation is $\Pi(\mathcal V-Y)$, and the second is $-\mathcal C_L\mathcal J(\mathcal V-Y)$. The precise trace regularity in (AR19) follows from $D-1=p+d_L$. We do not apply this last estimate to an individual uncorrected pulse.

To prove (CS6), write $L$ for the smooth unshifted base operator after the fixed smoothing, $K_H$ for its old-minus-pulled difference in (B17), and $L^+,K^+_{H^+}$ for the new ones. A change of finite controls is not made in testing (CS6) at fixed $x$. Since the incident right side on the outer sphere is unchanged, the difference in (CS6) equals, on the working tube, the inverse of $L^+$ applied to
$$
 (L^+-K^+_{H^+})(Z_1+\Pi Z_2)
       -(K^+_{H^+}-K_H)\mathcal V +(L^+-L)Y .                   \tag{CS7}
$$
For this identity extend the two corrections and lift by their global versions (the localized correction and lift by zero off their chart). The use of $R_C$ in (CS2) only specifies a global version on the **central** body. On the actual body cut it off identically one on a neighborhood of the working tube and zero before the chart ends. The commutator terms are smooth and small in all required norms by separation. In particular (CS7) includes no assumption about the distant equality of the two exteriors.

We give the estimates for (CS7). Flat terms have to be distinguished from a generic change of the old coefficients. By (AR22) a change of the smoothing difference caused by $(s_1,s_2)$ is small in every fixed smooth order, with arbitrarily high flat weights at the seam. For a direct check near $|\ell|\le C\delta$ the rescaled derivative bounds cost fixed powers of $\delta^{-1}$, absorbed by the exponential in (AR21). On $|\ell|\ge C\delta$ beyond the supports use the complementary-kernel proof of (AR22), gaining smallness also from the vanishing sup norm of the new displacement. The same assertions hold after a derivative in $x$ or $c$, and after extension off the wall. No change is made in (AR24). The new graph has identity first jet and uniform first derivative bounds. Its differentiated coefficients near the seam are bounded by fixed powers of $d_*^{-1}$, uniformly in $\delta$, since where the added profiles occur $d_*\le C\delta$. Thus evaluating flat coefficients after either shift preserves the needed flat bounds. A flat coefficient times a differentiated $Z_1$ or $Z_2$ is small in every required flux order: use the localized scaled polynomial bounds on $Z_1$ (supported at most a fixed positive power of $\delta$ in distance), and for $Z_2$ its small $\mathcal B^{r-1}$ bound. For the previous trial and response use their uniform weighted bounds and (B19). Off the working support $Y$ has ordinary smooth bounds. These facts bound the last term in (CS7) by small form sources with the needed local flux regularity and allow the smoothing changes in the other terms to be ignored up to the same errors. For a *fixed* flat coefficient difference from the unsmoothed reference acting on the previous trial, use it only in differences, where there is at least one localized pulse factor, or keep it in $L,K_H$. Thus a fixed small smoothing parameter need not tend to zero at successive steps.

In the remaining calculation we can keep the old $L,K_H$ for the trial and its first-order response, using $K'_H$ for those coefficients at the old displacement. In a term containing only the new profiles and the central model, subscripts zero are still unsmoothed. The strong first-order equation for $Z_1$ gives
$$
                 (L-K_H)Z_1-K'_H[s_1]\mathcal V=o(1).
$$
The error is small in form norm and in $C^{D-2,\beta}$ as a strong source. By (CS2),
$$
          (L-K_H)\Pi Z_2=
             K'_0[s_2]V+K'_0[s_1]\mathscr L s_1
                  +\tfrac12 K''_0[s_1,s_1]V+o(1).               \tag{CS8}
$$
Here $\mathcal D\mathcal J Z_2$ is smooth and small on the fixed tube through order $D$, and the fixed unsmoothed operator there is the central one. For $K_H\Pi Z_2$ use the actual projection before multiplying. The gradient of $\Pi Z_2$ is small in $\mathcal B^{r-2}$ and vanishes through degree 22. The old coefficients vanish to order at least 22. The product estimate of **arc-low** §1 with $k=r-2$, $l=19$ gives fluxes small in $C^{r+17,\beta}=C^{D-1,\beta}$. Lower-order products are included. Omitting this projection before multiplying a rough coefficient would lose the vanishing of one factor.

It remains to verify the Taylor substitutions in the last two contributions containing a pulse in (CS7). Write $\Delta K=K_{H+s_1+s_2}-K_H$, now at the same base, and use the following two identities modulo the small errors in (CS8):
$$
 \begin{split}
       \Delta K\,\mathcal V
          &=K'_H[s_1]\mathcal V+K'_0[s_2]V
                        +\tfrac12 K''_0[s_1,s_1]V+o(1),\\
       \Delta K\,(Z_1+\Pi Z_2)
          &=K'_0[s_1]\mathscr L s_1+o(1).
 \end{split}                                                       \tag{CS9}
$$
Here are details for the differentiated norms.

1. On the support of $s_1$ the scaled norms through $D$ of $H$ and $\mathcal V-V$ are respectively $O(\delta^{23})$ and $O(\delta^{24})$. Indeed apply the ordinary Taylor bounds to low derivatives and the higher weighted bounds of (B7) above the ordinary orders. In scaled $C^{D-1,\beta}$ the coefficients have size controlled by products of the first-derivative sizes of their inputs, with extra undifferentiated factors bounded. The size for $\nabla s_1$ is $O(\delta^{a_*-1})$, for $\nabla s_2$ it is $O(\delta^{r-2})$. An ordinary flux of scaled size $O(\delta^\gamma)$ on this support is small through order $D-1$ if $\gamma>D-1+\beta=r+17+\beta$. The main quadratic fluxes have size $\delta^{r-1}$. Replacing their old coefficients by the ones at zero gains at least 22 powers. Replacing the trial by $V$ gains at least 22 powers as well. In $K'_H[s_1]Z_1$, replacing $Z_1$ by $\mathscr L s_1$ gains at least 21 powers by the first-order estimate. Every flux with a cubic power in $s_1$ acting on $\mathcal V$, or a quadratic power acting on $Z_1$, has power at least $3a_*-2$. A mixed product of $s_1$ and $s_2$ on the old field has the same lower bound. The Taylor remainders are bounded by these estimates by the smooth coefficient calculus and the uniform bound on the reciprocal Jacobian. This verifies the substitutions in terms containing $s_1$.
2. On the entire support of $s_2$ use the weighted product estimate for expressions involving the rough old coefficients. The coefficient of one $s_2$ factor is small in $\mathcal B^{r-3}$ and vanishes to order at least $r-2$. In $K'_H[s_2]\mathcal V-K'_0[s_2]V$ the other factor can be taken to vanish to order at least 22, including terms in the old coefficient difference or in $\nabla(\mathcal V-V)$. The same bound holds for terms quadratic in $s_2$. Thus $k=r-3,l=20$ gives the required flux bound. In products with $Z_1$ use the scaled estimates through order $D$ for $Z_1$ and $s_2$ if the coefficients are smooth. For rough coefficients separate their difference from zero displacement as in the preceding product estimate, retaining the vanishing factors as detailed just below.
3. In $\Delta K\,\Pi Z_2$ and terms with $Z_1$ and $s_2$, smooth coefficients give the required smallness even at $d_*\ll\delta$ by (CS3) and the scaled $Z_1$ estimate. The powers for a flux are at least $3a_*-5/2$ for the former and $3a_*-2$ for the latter. To include rough old coefficients throughout the small tube, factor out a smooth bounded function of the fixed geometry and the first derivatives of $H$ and the shifts. In scaled norms the issue can arise only when differentiating these factors more than $p-1$ times on the old displacement gradient. On a ball of transverse distance $d_*\le C\delta$ its order-$i$ derivatives then have scaled-on-the-ball bounds $C d_*^{p-1+\beta-i}$ by (B7). In such a term of order through $D-1$ at most $D-1-p=13$ derivatives remain. Off the $s_1$ support, a first derivative of $s_2$ with $l\le13$ additional derivatives has size
$$
        C\delta^{r-2-l}(d_*/\delta)^{r-2-l}.
$$
This is by its initial Taylor degree. It absorbs the negative powers of $d_*/\delta$ from the rough coefficient, leaving a positive power at least $\beta$ for extension by zero. Other derivatives use the indicated bounds at scale $\delta$; taking the ordinary Hölder seminorm costs at most the corresponding $\delta^{-\beta}$ after absorption. Equivalently, rescale first to a fixed tube of size one. There the old gradients have bounded $\mathcal B^{p-1}$ norms and multiplication by the rescaled gradient of $s_2$ divided by $\delta^{r-2}$ gives ordinary $C^{D-1,\beta}$ by vanishing of the latter and (B7). Smooth functions of these gradients obey the same bounds by Leibniz and pointwise inversion. This proves (CS9), including parameter derivatives which retain the same vanishing and scaling orders.

Equations (CS8)–(CS9) cancel the remaining terms in (CS7). The smooth inverse estimate gives (CS6) on the full tube, including up to its bottom. The same argument gives small changes of the separated endpoint responses by the form bounds and interior regularity. For the additional finite observations in the tube use the separate physical solver convention of (B24), as $s_1,s_2$ tend to zero in $C^1$ with first parameter derivatives. The chamber and finite normalizations are treated by the same forward diffeomorphism and finite coordinates as in the arc proof.

## 3. The pulse in the physical jet equations

Separate from (CS6), calculate the change of the physical jets of the **trial** used in (B3) and (CS1). We show that through degrees $r+4$ real and $r+6$ imaginary it is the Euler second term $E_2$ of the pulse calculation plus $o(1)$ in the row norms of (B20), with one parameter derivative. The assertion concerns the *error*, not boundedness of every unmeasured high coefficient of $E_2$.

For fixed $\delta$, $s_1$ and $Z_1$ vanish in a whole neighborhood of the seam. The difference between $Z_2$ and $\Pi Z_2$ tends to zero in the required jet norms since the finitely many low row coefficients are small in every fixed angular order. To get the physical jet the second-order central material field $Z_2$ is replaced by $Z_2-s_2 V_A$: all the other second-order conversion terms have a factor $s_1$ or its derivative and hence zero jets. This is exactly $E_2$ in the reference coordinates. For the true trial, reverting the added shift has precisely the same leading effect. Indeed $s_2=O_{r-1}$, while $\mathcal V-V$ and $\Pi Z_2$ are $O_{24}$ or better. Thus every term combining $s_2$ with one of those two differences, with a previous displacement of order at least 23, or with a second $s_2$ is above degree $r+6$. For instance combining two shifts in an inverse and then acting on $V$ loses at most two transverse degrees from the sum of their orders and the order of $V$. There is no need to bound a high Taylor coefficient of $s_2$ on its own. Composition of the increment $\Pi Z_2$ with the earlier inverse shift can use only coefficients of that increment through degree $r+6-22$. Those tend to zero in the necessary angular norms by the fixed-order angular estimates for $Z_2$ and its $\mathcal B^{r-1}$ smallness. Earlier shape coefficients have the regularity in (B20) required after multiplication, by the same count as in **arc-induct** §1. This proves the claimed comparison, including parameter derivatives and the fixed conversion to the physical coordinate frame. No leakage from a large real jet into an imaginary one is possible in these inversions since the direct shifts preserve longitude and all changes using the spherical smoothing are flat.

Choose the finite pulse controls **before** removing the powers of the width, as in (D10) of **edge-circle-signal**, for the desired four-vector $c$. Those finite-dimensional inversions use only the fixed central field, and are independent of the current trial $x$. Their conclusion with the preceding comparison is that the full enlarged residual changes to
$$
                 (S(x),Q(x)+c)+o_{C^1}(1).                       \tag{CS10}
$$
The small error includes all of the old and new functional rows in (B21), the prior means (in particular the resonant one at $r+2$), the unique full physical field residual, the three chamber entries, the endpoint equations and the four new scalar entries. Here zero of the first two equations of (B18) identifies the trial as the unique field on the tube, as before. A potentially large free imaginary normal coefficient at degree $r+6$ cannot enter the last of the new means, by (C7)–(C10). Scaling a defect by a positive power of the width without exact cancellation of the necessary high rows would not give (CS10).

## 4. Iteration

Fix inverse neighborhoods of $(x_0,-Q(x_0))$ in the two scales. Choose the finite parameter balls to contain those neighborhoods and take $\delta>0$ sufficiently small afterwards. By (CS10) the derivative is a small perturbation of the isomorphism of the triangular system there. The two preconditioned contractions give the same regular zero on both scales. The earlier variables converge to their old center in these coordinates as $\delta$ decreases. By (CS5) the physical system at the chosen positive width, in the usual variables, also has an invertible derivative on both scales. Here the only added unknowns are $c\in\mathbb R^4$, with fixed smooth dependence of the new profiles on $c$ at that width. They act as finite smooth shape columns in the next step. The standard field coordinate uses the entire linear displacement in (B17), so it does not retain any auxiliary layer or approximate source term. Apply **arc-induct** §§3–4 to those usual variables. Indeed every such finite profile is smooth for fixed width, its shift starts at least at order 23, and the derivative of the conjugated finite column as a function of the rotation is smooth. The high-lift argument applies to the complete equations including the finite mean rows, which are ordinary scalar projections of the same jets. It gives smoothness and isomorphisms at all higher integer orders. Neither (CS5) nor the singular estimates have to be uniform as $r$ increases.

The pulse can be taken arbitrarily small in $C^{a_*-1,1/2}$ since the direct shifts in scaled norms are $O(\delta^{a_*})$ and $O(\delta^{r-1})$. At each multiple $r$ of four choose this norm for the total allowance of the endpoint insertion, the four projected changes and the pulse plus all recalibrations. All earlier operations allow the same or stronger smallness in shape and finite geometric controls. Choose for example a total less than $\epsilon_*2^{-r}$ in the fixed chart norms with $\epsilon_*$ sufficiently small, and decrease further for any strict margins. Thus every fixed smooth order is summable after finitely many steps. Use **arc-induct** §5 to pass to one physical limit with the same fixed smoothing. At each point of the entire circle the full complex field jets have reflection symmetry by (CS1), (B3) and the automatic degree 26 identity, followed by the physical recurrence. All the other conclusions there, including optional sparse complex endpoint pairs on the same material, hold simultaneously. The final physical material still fails the exposed reflected-wall test. No claimed part of this construction is a solution of the full matching problem.

For strict index order one may take one added pair per successive four-order step, including the previous maximum among the new lower bounds. No assertion of order within an optional simultaneous group is needed. All statements about dephased fields are local to the tube where $\rho>0$. Analyticity off the circle concerns the actual material wall, not an extension of dephasing to either pole.


Use AGENTS.md to verify the above proof for the statement.