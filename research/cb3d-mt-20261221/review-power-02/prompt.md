Run_id: 20261221T025718Z_1d59d2b8f5d8. Statement: Let $K=1$, $p=e^{iz}$ with coefficient one, $M(x,y,z)=(-x,y,z)$. Use the whole connected exterior of a bounded nonempty path-connected open solid $A$ in Euclidean three-space with smooth compact connected embedded one-sided entire boundary. Denote by $U_A$ its actual Dirichlet total field, i.e. the solution of Helmholtz with zero whole trace and outgoing scattered part with leading term $e^{ir}F_A(\omega)/(4\pi r)$. Prove the following simultaneous existence result, including the geometric rate and the actual nonlinear estimates paying for the infinite blocks.

There exist fixed $b,D>0$ such that for any fixed finite prefix length there are one legal solid $A$, one finite integer $p_*>2$ and positive constants $c,C$ with the following properties. Set $P=(0,0,b)$, $t=z-b$, $s=y$, $N=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. The fixed projection is $L_A=\Re\partial_xU_A$.

* The walls of $A,MA$ meet transversely exactly along $x=0,y^2+z^2=b^2$ at right angles. At $P$ the tangent wall is $N=0$ with fluid towards positive $N$. The symmetric difference has positive volume. Their common exterior and the Lipschitz difference room $Q=MA\setminus\bar A$ are connected. The full real Dirichlet multiplicity of $Q$ at 1 is exactly two.
* The true normal pressure directed into the fluid has zero value at $P$ and linear term $(1+i)u$ in tangent projection coordinates $(u,s)$. Every true fluid-side $\partial_t^a\partial_s^j\partial_x\Re U_A(P)$ is zero for $a,j\ge0$. Both height graphs $H$ at this point have, on one fixed disk, for all $n\ge1$,
$$
 |H(Y)-T_{n-1}H(Y)|\le C^{n+1}(n!)^{p_*}|Y|^n,
$$
where truncation is at the marked point.
* For $j=2^m(2r-1)$, $r\ge1$, put $\lambda_m=\pi/[12(m+1)]$, $e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y$. Use the two visible mirror endpoints $P+(D+(2j+v)^{1/3})^{-1} e_m$, $v=0,1$. The prefix has $L_A=0$ at all minus endpoints. For each fixed $m$ and every sufficiently large $H_1$ there are at least $c_m H_1^{1/(3p_*)}$ distinct $j\le H_1$ with that $m$ and **both** real readings exactly zero, for some $c_m>0$. The selected indices can have finite sum of reciprocals, and the total count up to $H_1$ across directions is at least $c H_1^{1/(3p_*)}$.
* At some exposed reflected wall point $|U_A|>1/2$, so $F_A\ne F_{MA}$. The wall exponent is not the critical exponent $1/2$ with logarithmic allowance. No decision of the original inverse problem is claimed.
. Proof:
# theorem thm:actual-power-control

## statement
Let $K=1$, $p=e^{iz}$ with coefficient one, $M(x,y,z)=(-x,y,z)$. Use the whole connected exterior of a bounded nonempty path-connected open solid $A$ in Euclidean three-space with smooth compact connected embedded one-sided entire boundary. Denote by $U_A$ its actual Dirichlet total field, i.e. the solution of Helmholtz with zero whole trace and outgoing scattered part with leading term $e^{ir}F_A(\omega)/(4\pi r)$. Prove the following simultaneous existence result, including the geometric rate and the actual nonlinear estimates paying for the infinite blocks.

There exist fixed $b,D>0$ such that for any fixed finite prefix length there are one legal solid $A$, one finite integer $p_*>2$ and positive constants $c,C$ with the following properties. Set $P=(0,0,b)$, $t=z-b$, $s=y$, $N=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. The fixed projection is $L_A=\Re\partial_xU_A$.

* The walls of $A,MA$ meet transversely exactly along $x=0,y^2+z^2=b^2$ at right angles. At $P$ the tangent wall is $N=0$ with fluid towards positive $N$. The symmetric difference has positive volume. Their common exterior and the Lipschitz difference room $Q=MA\setminus\bar A$ are connected. The full real Dirichlet multiplicity of $Q$ at 1 is exactly two.
* The true normal pressure directed into the fluid has zero value at $P$ and linear term $(1+i)u$ in tangent projection coordinates $(u,s)$. Every true fluid-side $\partial_t^a\partial_s^j\partial_x\Re U_A(P)$ is zero for $a,j\ge0$. Both height graphs $H$ at this point have, on one fixed disk, for all $n\ge1$,
$$
 |H(Y)-T_{n-1}H(Y)|\le C^{n+1}(n!)^{p_*}|Y|^n,
$$
where truncation is at the marked point.
* For $j=2^m(2r-1)$, $r\ge1$, put $\lambda_m=\pi/[12(m+1)]$, $e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y$. Use the two visible mirror endpoints $P+(D+(2j+v)^{1/3})^{-1} e_m$, $v=0,1$. The prefix has $L_A=0$ at all minus endpoints. For each fixed $m$ and every sufficiently large $H_1$ there are at least $c_m H_1^{1/(3p_*)}$ distinct $j\le H_1$ with that $m$ and **both** real readings exactly zero, for some $c_m>0$. The selected indices can have finite sum of reciprocals, and the total count up to $H_1$ across directions is at least $c H_1^{1/(3p_*)}$.
* At some exposed reflected wall point $|U_A|>1/2$, so $F_A\ne F_{MA}$. The wall exponent is not the critical exponent $1/2$ with logarithmic allowance. No decision of the original inverse problem is claimed.

## proof

The following sections retain file handles to make the cross-references unambiguous. The coordinate $N$ is distinguished from an integer truncation count by context. A "pair" passes if the product of its two real readings is nonpositive. All substantive scattering and planar estimates used below are included. For orientation, the planar symbol and its rotated real part agree with S. N. Chandler-Wilde and D. P. Hewett, Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens (paper_id and arXiv id 1407.6863, theorem_id 3.1 and 1.7). In the three-dimensional wave-number-one setting the exact multiplier on test densities and the energy bound used here are stated and derived in illumination.md. The differentiated exterior equation and boundary condition are derived in edge-exact.md, compare A. Kirsch, The domain derivative and two applications in inverse scattering theory (paper_id DOI 10.1088/0266-5611/9/1/005, theorem_id 2.1, no arXiv identifier used). Neither supplies the calibration or an extrapolation to an infinite block.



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
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. Its trace-generating rule is given in induction.md. We shall need only (R1). Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

Take the finitely many plates at sufficiently large **fixed** $L$. The positive-side plates lie strictly on $x>0$ and outside the receiver. Join them to the positive protruding face by a finite smooth embedded tree of thin solid tubes there, avoiding the measurement chart, the three control patches at the initial design, and the opposite solid. For example take one trunk exiting from the positive $x$ pole and branches ending at interior points of the plate faces away from their centers. The ray out from the pole has space to turn before reaching any plate. The complement of finitely many disjoint flat disks in that half-space outside a large ball is path connected by detours around the rims, and the finitely many arcs can be separated by small perturbations. Use new attachment points at distinct regular disks of the trunk or replace branch nodes by small rounded hubs. Smoothly thicken each ellipse and round the joins in shrinking neighborhoods. The thickening can be nested between its closed plate and an arbitrarily small neighborhood, by using a smooth rounded slab that contains the plate and smoothing tube unions outwards. The material then contains the receiver. Each tube attaches two different ball-like pieces along end disks. Iterating along a tree leaves a smooth ball-like material with connected boundary. Reflect this entire construction to get the other solid. At the positive additions the original positive-side ordering is preserved. The common exterior is connected: the initial radial union is ball-like with a Lipschitz edge, and the new disjoint trees attach to it only by disks, so the boundary of the union remains one embedded topological sphere with a collar on each side. Equivalently one can reroute exterior paths around each attached ball-like piece along that part of its outer collar separate from the original wall. Likewise the room acquires connected negative-side appendages through attachments on its outer face. There is no hidden component. Smooth small control motions are realized by ambient diffeomorphisms, translating each plate in its own neighborhood, supported in the positive half-space away from the rim and from the reflected solid, and separately moving the receiver patches. At fixed $L$ these maps may be chosen independent of thickness. They transport the rounded connections too.

We detail the positive-width perturbation, as convergence of isolated incident fields would not imply persistence of a zero. For the true exterior, extend totals by zero in the solid inside a large fixed enclosing sphere. The energy spaces are closed subspaces of $H^1$ of that ball with zero value in the solid, using the outgoing boundary form and incoming forcing on the enclosing sphere. At zero width use zero value in the receiver and zero trace on each open plate. The spaces converge in the following sense. A weak limit of admissible functions has those properties by continuity of the trace on fixed interior pieces of the plates and by the receiver constraint. Conversely any member of the limiting space admits strong approximations vanishing in neighborhoods of the plates, solid and arcs. First truncate real and imaginary parts at large levels. Each finite smooth arc and rim has zero $H^1$ capacity, as one sees by a radial logarithmic cutoff between distances $\epsilon^2$ and $\epsilon$ with squared gradient integral $O(1/|\log\epsilon|)$ along the arc and vanishing cost at the ends. Products of finitely many such cutoffs applied to bounded $H^1$ functions therefore suffice at the rims and connecting tree. Off these sets one can cut off near the flat faces on each side and near the receiver using the zero traces. In a normal interval of length $\delta$, the cost $\delta^{-2}\int_0^\delta |v|^2$ is bounded by the integral of $|\partial_n v|^2$ there by the fundamental theorem of calculus. This tends to zero in the integrated charts. Diagonal approximation proves the claim.

The limiting exterior problem has trivial homogeneous kernel: the outgoing sphere form forces zero exterior as in sector.md, and the complement of the receiver and the disjoint finite disks is connected. The solution from the plate potentials solves this limiting variational equation since it has the zero traces and satisfies the equation off the plates, and the preceding strong approximation suffices for testing. The truncated forms are bounded and coercive modulo compact volume and sphere trace terms uniformly. A failure of uniform invertibility would yield unit vectors with form residual tending to zero on their respective spaces. Test their weak limit against the strong approximations to get a homogeneous limiting solution. Compactness makes the lower-order terms tend to zero, contradicting coercivity. Existence at each scale follows from the same Fredholm argument. Solutions converge strongly: test the equations with the difference of the solutions and a strong recovery sequence for their weak limit, then use the coercive bound and compactness. In particular the compact receiver observations converge with every fixed derivative in the unchanged chart by local boundary regularity.

For the room, extend Dirichlet functions by zero in the enclosing ball. A weak $H^1_0$ limit is supported on the closed original room up to a volume-zero set (finite plates and tubes reduced to arcs). Hence it belongs to the original $H^1_0(Q)$ by the Lipschitz boundary. Every test compactly supported in $Q$ is eventually admissible. The resolvents of $-\Delta+1$ with zero extension therefore converge in operator norm on the fixed ball's $L^2$ space. Indeed any weakly converging bounded sequence of right sides has solutions bounded in $H^1_0$, each subsequential limit is identified by testing on compactly supported functions, and the convergence in $L^2$ is strong. Compactness of the limiting resolvent proves norm convergence by contradiction on arbitrary varying unit inputs. Contour projection at $1/2$ in this resolvent gives exactly two modes in a fixed isolating window, with the rest separated.

Both convergence assertions hold in $C^1$ in the finite controls. Pull the equations back using the width-independent diffeomorphisms just described, reflected when acting on the room, to keep the varying space independent of the controls at each width. The forms and mass weights have bounded continuous derivatives converging with the parameters. For the exterior, along any sequence of parameters tending to a limit, strong convergence of the undifferentiated solutions gives convergence of the differentiated right sides as bounded functionals on the fixed ambient space (differentiate the pulled-back forms and forcing). The same uniform inverse and recovery proof gives strong convergence of the derivatives. The argument on an unchanged chart gives convergence of all needed observation derivatives. For the room, use the shifted coercive forms. Their solutions converge also strongly in $H^1_0$ by the energy identity even for weakly converging bounded $L^2$ inputs. Thus form-derivative times solution converges in the dual. The extra differentiated mass term on the input converges in the dual by compactness of the $L^2$ to $H^{-1}$ inclusion. This proves the corresponding operator norm convergence for the resolvent derivatives, hence $C^1$ convergence of the spectral matrices by the fixed contour and mass-normalized frames. Equivalently use the matrix of the inverse shifted operator in those frames with target $\tfrac12 I$, inverting its two-dimensional restriction to recover the energy matrix. The compact parameter sequence arguments give uniform convergence on small closed boxes. These assertions require no variational claim that the original room's fields converge to the *physical* solution there.

It follows by finite-dimensional persistence in illumination.md that the spectral and field conditions can be imposed together at a fixed positive width. Subsequent small smooth changes of the whole material retain a regular finite calibration by the same argument. The mirror of a point of the cap around a plate center belongs to the own exterior and lies on the reflected wall exposed to the common exterior. At the chosen large $L$ above, before thickening, the total has modulus greater than $3/4$ at such a reflected center, uniformly on the control box. The positive-thickness value at a corresponding exposed reflected wall point stays greater than $2/3$ for small thickness by uniform interior convergence and the clearance at the center on this side. Thus the finite system passes (R1) and the spectral test simultaneously, and a separate full-wall test fails.

## Removing local symmetries before the infinite induction

There is no need to keep any flat plate, round join, circular patch of revolution or prescribed artificial interface in the exposed face. Before using this start take a fixed smooth parametrization by $S^2$, equal to the original radial parametrization in a collar of $v=0$. Such parametrizations exist because the attached trees replace a disk by a smooth disk, with the collar unchanged. One can extend the collar parametrization by a disk diffeomorphism on each side (an orientation-preserving boundary circle diffeomorphism can be interpolated to a rotation on a smaller concentric circle by interpolating increasing lifts). Use the same parametrization transported by the control diffeomorphisms. A useful analytic comparison parametrization in this collar, continued separately to each side, is
$$
 H_*(u)=\frac{b\,u}{1-v+v^2 \exp(-1/v^2)}.
$$
Its series at the seam agrees with the receiver's. The parametrization difference is flat there, in all controls as well. Multiply its quotient by a cutoff equal to zero near $v=0$ and one outside a slightly larger collar, with divisor $\exp(-1/\sqrt{|v|})$ off $v=0$. This smooth function (extended by zero) can be approximated to arbitrary fixed finite smooth accuracy, including first control derivatives, by polynomials in the sphere coordinates with smooth control dependence, for example by spherical harmonic partial sums. Multiplying back by $\exp(-1/\sqrt{|v|})$ and adding $H_*$ gives arbitrarily close families since the discarded original difference is flat. They are real analytic on each open hemisphere and have identical parabolic jets at the seam. Choose the approximations with some nonzero component in the radial direction of the polynomial at $P$ uniformly on a small control box. This can be done by adding a small multiple of $u$ after approximating a cutoff quotient identically zero near the seam. In particular the exposed wall differs from the exact paraboloid arbitrarily near $P$. 

Smooth embeddings with the exhibited ordering, clearance away from the seam and transversal intersection there retain all these properties under sufficiently small changes with the fixed jets. For instance in the seam charts the two heights differ by $2x+O(x^2)$ with uniform constants, while away from them the two compact parts are separated. Small families also preserve the topology of both differences and common exterior by ambient isotopy: in each chart flatten the two transverse sheets by their defining functions, or equivalently solve both normal-velocity constraints locally on their overlap and use a partition of unity and the flow of the resulting smooth ambient velocity. For the spectral form argument one needs only a uniformly small $C^1$ pullback. The new receiver pair and its true observations therefore have a regular calibrated point by persistence once again. No open patch is kept from a prescribed local round or planar model. The whole exposed face is connected and analytic. Suppose a nonzero infinitesimal rotation is tangent on a nonempty open patch of that exposed face. The analytic tangency identity extends over the entire connected open face. For each point of the rim the identity and all its derivatives in both wall variables therefore vanish from the exposed side. Since the parametrization agrees to infinite order with the paraboloid there, the tangency function for the analytic paraboloid has identically zero jet, and by analyticity vanishes on the whole paraboloid. Tangency at the rim alone would not suffice: $(z,0,b-x)$ is tangent to the parabolic tangent planes along the circle. Having obtained tangency everywhere on the paraboloid, the rotation flow preserves that closed surface by local invariance and continuation of the flow. It fixes the unique vertex of maximal Gaussian curvature, since for the graph $x=(y^2+z^2-b^2)/(2b)$ that curvature is $b^{-2}(1+(y^2+z^2)/b^2)^{-2}$. It also preserves the normal line there. This forces a rotation about the $x$ axis. Such a rotation is excluded by choosing generic plate positions: the orbit of a positive plate center about that axis contains a point separated from the finite plates, tree and receiver. The same separation holds at a nearby exposed wall point, and persists under the final perturbations. This observation only checks the absence of an accidental rotational patch.

The nonzero polynomial component above allows a direct check on (10) for this particular stress family. In the exposed wall the graph differs from its convergent Taylor paraboloid by a quantity of order $\exp(-1/\sqrt v)$ along the positive meridian near the marked point, up to nonzero bounded factors. Indeed the radial component at the seam may be chosen along $u$ with the other components of the polynomial there arbitrarily smaller, hence with a nonzero projection on the wall normal. The parametrization-to-graph conversion is transverse. The collar correction of $H_*$ itself is exponentially smaller. Such a lower bound is incompatible with (10), as checked at the end. Separately, the unfitted wall value obstructs a physical mirror match independently of this choice of exposed flat term. These examples are for testing the reach of successive genuine calibrations; they are not proposed as final matching bodies.


**induction.md**

# A nonlinear induction at one physical crossing


## The independent rows in three dimensions


Let $x,t=z-b,s=y$ be the physical coordinates near the marked point. The tangential coordinates of the tangent plane of the wall are $(u,s)$ and the normal is $N$, as in (R1). Reflection exchanges $u,N$. Zero of all $J_{ab}$ is equivalent to zero of the whole jet of $V=\Re(U_A-U_A\circ M)$: the value on the mirror plane vanishes to all orders, the first $x$ derivative has jet twice the specified rows, and the Helmholtz equation determines higher normal derivatives successively. All comparisons are between one-sided jets computed from the corresponding smooth fluids. No continuation across the wall has been assumed.

The formal boundary is the paraboloid $|X|-x=b$ to every order at $P$. The actual surface need not be that paraboloid on either side. For a formal solution with zero boundary trace, the pressure jet through degree $n$ in the two tangential variables determines the field jet through degree $n+1$ and conversely. Indeed in graph coordinates the coefficient of the second normal derivative in the equation is positive, and the zero trace and true normal derivative determine the coordinate Cauchy data. Differentiating successively gives the assertion, with the differences at the first new degree given by the flat homogeneous harmonic Cauchy problem. At each step all reference geometry jets are fixed.

There is a possible extension obstruction: a partial symmetric jet might cease to admit symmetric extensions at higher degree. We verify explicitly that it does not occur for this *formal* wall. Use
$$
 x=(S^2-T^2)/2,\quad (z,y)=ST(\cos\phi,\sin\phi),
 \qquad S=\sqrt b+\xi,\quad T=\sqrt b+\zeta .
$$
Then the wall has formal equation $\zeta=0$, the mirror swaps $\xi,\zeta$, and $(u,N,s)$ at first order are $(\sqrt{2b}\,\xi,\sqrt{2b}\,\zeta,b\phi)$. For $F=\sqrt{ST}\,U$ the Helmholtz equation becomes
$$
 (\partial_\xi^2+\partial_\zeta^2+V(\xi)+V(\zeta))F=0,\qquad
 V(a)=(\sqrt b+a)^2+(\sqrt b+a)^{-2}(\partial_\phi^2+1/4).
$$
This follows by first removing $\rho^{-1}\partial_\rho$ with the square root of $\rho=ST$ and then multiplying the planar Laplacian equation by $S^2+T^2$.

Write $D_c(a)$ for the formal solution operator of
$(\partial_a^2+V(a)+c)D_c=0$, $D_c(0)=0$, $D'_c(0)=1$.
Its coefficients are polynomials in $\partial_\phi^2,c$ and commute. Hence for $j,l\ge0$
$$
 [c^{2j}]\,D_c(\xi)D_{-c}(\zeta)\phi^l
$$
is a symmetric formal solution with zero trace. Its least total degree is $4j+2+l$, with first transverse degree $4j+2$. To see this, a term $c^p\partial_\phi^{2q}$ in one factor requires power at least $1+2p+2q$ by the ODE recurrence. The term of degree $1+2p$ at $q=0$ has coefficient $(-1)^p/(2p+1)!$ for $c^p$. The transverse monomial $\xi^{4j+1}\zeta\phi^l$ therefore has nonzero coefficient and there is no lower total degree.

Conversely at homogeneous degree $d_0$ a harmonic polynomial symmetric under the swap and zero on the tangent wall is zero on both coordinate planes. Decompose by powers of $s$. At its least transverse degree $m$ the coefficient is harmonic in $(u,N)$, hence proportional to $\Im(u+iN)^m$ after imposing zero on $N=0$. Swapping $u,N$ preserves precisely the even degrees $m\equiv2\pmod4$ among the sines also zero on $u=0$. Equivalently the missing mirror-odd factor in the angular coordinates of the question is $\cos(m\pi/4)$. The formal elements above supply each allowed leading term with $l=d_0-m$. Subtract the corresponding leading homogeneous polynomial and repeat at larger transverse degree. This gives a basis including all the three-dimensional corrections forced by the $s$ derivatives. By subtracting the full formal solutions one degree at a time, any partial symmetric field jet satisfying the equation and wall to that order extends formally. In particular at stage $n$ (field degree $n+1$) there are
$$
 p_n=n+1-\lfloor(n+3)/4\rfloor
$$
new real independent rows. Subtract the extension selected linearly from the already symmetric lower degrees, then project the degree $n$ real pressure to a complement of the allowed leading subspace. Denote this map by $F_n$. Extend the linear row definitions to all lower jets by any fixed linear splitting. On changes with zero lower jet, its principal map is a surjective linear map $T_n$ on homogeneous real pressure polynomials of degree $n$. This construction lets every compatible free coefficient respond to the actual plane. The only extra low equations here are the finite start (R1), which includes both phases.



**edge-exact.md**

# Real pressure coefficients controlled from a shrinking annulus

This is a local inverse theorem for the **actual exterior problem**. It treats only the real projection of the pressure. Neither the other phase nor any spectral row is assumed to be preserved by this inverse.

## Statement

Use the prescribed single incident plane with coefficient one and fixed real $K>0$. Fix $|\eta|=1$. Let $P$ be on a smooth legal wall. In physical orthonormal coordinates $(a,Y)=(a,U,S)$ centered at $P$, $a$ points along the normal into the fluid. In the application $a=(t-x)/\sqrt2$, $U=(t+x)/\sqrt2$, $S=y$, $P=(0,0,b)$ and $\eta=1$. Translation of coordinates retains the original phase. In $B_{20r}(P)$ require that the **old** wall be the fixed analytic paraboloid $|X|-x=b$ of the application (written $a=H(Y)$, fluid above), or any fixed analytic graph with $H(0)=dH(0)=0$. No analyticity outside this ball is required.

Let $q=\partial_\nu U_A$ on the actual wall, $\nu$ directed from material into fluid, in the tangential graph variables. Assume
$$
              \Re(\eta q)(0)=0,\qquad
          \nabla_Y\Re(\eta q)(0)=(1,0).                        \tag{E1}
$$
In particular the first term is $U$ and the imaginary pressure may have a nonzero constant. Assume uniform fixed-order physical estimates as specified below. Fix any nonempty open patch $\mathcal A\subset\{1<|y|<2\}$ in the two scaled tangential variables $y=Y/r=(u,s)$. Use real heights $f$ compactly supported in $\mathcal A$ to change the graph to $H(Y)+f(Y/r)$, leaving all other wall points unchanged. Let $q_f$ be the new actual pressure, still evaluated near the **unchanged** point $P$. For integer $L\ge1$ use ordinary Taylor coefficients (including the factorial divisors), and put
$$
    \mathcal F(f)_\beta=r^{|\beta|}[Y^\beta]\Re\{\eta(q_f-q)\},
                       \qquad 0\le|\beta|\le L .               \tag{E2}
$$
Thus heights are in physical length units and their norms below are in the scaled variables. Row vectors have Euclidean norm.

**Theorem.** There are constants $r_0,C>0$, an integer $J$, and constants $C_j$ for $j\ge0$ such that, for all $0<r\le r_0$ and all $L\ge1$ independently, the derivative at zero has a continuous choice of real right inverse $R$ with
$$
 \begin{aligned}
  \|D\mathcal F(0)f\|&\le e^{C L}\|f\|_\infty,\qquad D\mathcal F(0)Rz=z,\\
  \|Rz\|_{C^j(\mathcal A)}&\le C_j e^{C L}|z|.
 \end{aligned}                                                   \tag{E3}
$$
There is a continuous choice of real height $f(z)$ for
$$
       |z|\le r^J e^{-C' L},\quad
       \mathcal F(f(z))=z,\quad
       \|f(z)\|_{C^j(\mathcal A)}\le 2 C_j e^{C L}|z|             \tag{E4}
$$
for a sufficiently large $C'$. All heights use one fixed compact subpatch. In particular one can set any subset of the real coefficient changes to zero, paying for the new rows while preserving every included old real coefficient. Continuity means in the target and in the old material for smooth continuous families, at fixed $L$ and positive $r$ (also with $r$ varying continuously and the cap present). A single exponent $C$ serves all fixed orders $j$. In a schedule such as $r=\delta L^{-p}$ **none** of $C,C',J,r_0,C_j$ depends on $p$ or on $\delta$. A uniform physical family and the same local analytic graph and patch must be used for this assertion.

The physical uniformity required is a common bounded housing and regular wall charts, a bounded inverse in the truncated exterior $H^1$ problem below, and bounds in a sufficiently large **fixed finite** smooth norm of those charts. These hold, for example, on a small fixed high-finite-order neighborhood of a smooth compact family of legal embedded walls, using smooth members of the neighborhood. Only local analyticity of the fixed graph in the indicated shrinking ball is used to handle large orders or arbitrarily many fixed profile derivatives. The constants may depend on those fixed bounds, the graph, $K$ and the patch.

## 1. True Green function and fixed-order estimates

Take $G$ satisfying $-(\Delta+K^2)G(\cdot,Y)=\delta_Y$, zero wall value and outgoing radiation. One can solve on a large truncated exterior with the exact outgoing spherical boundary operator. Its spherical harmonic multipliers at radius $R_*$ are $K(h_l^{(1)})'(KR_*)/h_l^{(1)}(KR_*)=-(l+1)/R_*+O(1)$. Indeed the outgoing radial solution is proportional to
$$
      \frac{e^{it}}{t}\sum_{j=0}^l
            \frac{i^j(l+j)!}{j!(l-j)!(2t)^j}
$$
by substitution. Dividing the sum by its last term gives coefficients of $(-it)^m/m!$ equal to $\prod_{j=0}^{m-1} 2(l-j)/(2l-j)$ for $m\le l$. They are at most one and tend to one at fixed $m$, giving convergence to $e^{-it}$ with first derivatives on compact intervals. The Wronskian with the conjugate rules out a positive real zero. Thus the form for $-\Delta-K^2$ on $H^1$ with zero inner trace is coercive plus compact, using the positive multiplier $(l+1)/R_*$ in the coercive part and compactness of the volume and trace embeddings into $L^2$. Its kernel is zero by outgoing flux and interior continuation. This gives the inverse bound for loads in the dual space. Inhomogeneous wall data use a lift. Green's function is obtained by correcting the free kernel, and $G(X,Y)=G(Y,X)$ by bilinear Green identity with cancellation of the outgoing flux at infinity.

The inverse bounds persist under small $C^1$ changes by pullback fixed near the outer sphere and the inverse perturbation series. Local fixed-order derivative bounds up to homogeneous walls on smaller charts follow from local $L^2$ bounds and fixed finite smooth chart bounds. In detail, flatten the wall, apply the energy estimate with a cutoff, then tangential difference quotients with the zero trace condition. The gradient of each quotient on a smaller patch is bounded by its $L^2$ norm and the previous energies times coefficient derivative bounds, by testing with the cutoff square times the quotient. The equation recovers the second normal derivative. Iteration and Sobolev embedding give the assertion at any fixed order with a finite increase in required smoothness. Smooth data can first be lifted with a vertical cutoff. For the actual total the forcing at the outer sphere is prescribed by the incident field. These estimates give in particular a uniform $C^2$ bound on that total. Pullbacks also give differentiability in finite smooth shape parameters by differentiating the form and its inverse.

Use scaled coordinates $X=(a,y)$ without changing the directions of the frame, $g(y)=H(ry)/r$, and $G_r(X,Y)=rG(P+rX,P+rY)$ in this frame. The scaled wave number is $Kr$. On fixed bounded **separated** sets in the scaled chart $G_r$ has uniform local $L^\infty$ bounds up to the wall. Indeed a scaled $L^2$ source of norm one in a bounded set corresponds to a physical load $r^{-2}f((\cdot-P)/r)$ of $L^{6/5}$ norm $O(r^{1/2})$. The inverse and Sobolev embedding give bounded scaled $L^6$ norm and Dirichlet energy for the solution. Local homogeneous estimates at separated targets give bounded evaluation. By duality this bounds the kernel in $L^2$ in the load variable. Use the homogeneous equation also in that variable by reciprocity to get pointwise bounds on smaller separated charts. The same argument with fixed physical separations controls kernels and their first derivatives at an enclosing sphere with an inner pole near $P$.

For the imaginary part there is a uniform improvement on the entire local chart, **including the diagonal**:
$$
                      |\Im G_r(X,Y)|\le C r^3 .                  \tag{E5}
$$
In physical coordinates $2i\Im G(X,Y)$ equals the enclosing-sphere integral of
$\overline{G(Z,Y)}\partial_\nu G(Z,X)-G(Z,X)\partial_\nu\overline{G(Z,Y)}$
by Green's identity. Each factor is smooth in its own interior variable up to the homogeneous wall and zero there. This gives one power of $r$ from each, in addition to the scaling factor, and extends the imaginary part smoothly through the diagonal as a homogeneous solution in both variables. No estimate treating the real part as an independently outgoing field is used.

## 2. Analytic estimates on a fixed scaled chart

We record details for uniformity in the order. On any fixed smaller local patch inside scaled radius 20 the dilated graph $g$ has a holomorphic extension with all fixed derivatives $O(r)$, since $H$ is fixed analytic with zero first jet. A bounded scaled homogeneous solution $w$ with zero graph trace extends holomorphically through each smaller graph patch on fixed complex balls, bounded by $C\sup|w|$ there. The radii may depend on the real clearance from other boundaries, including poles, but not on $r$. Interior versions also follow by the harmonic lift $e^{Kr q}w(X)$ with an extra real variable.

To prove the graph assertion flatten by $t=a-g(y)$. The equation becomes
$$
 \mathcal L w=(1+\nabla g\cdot\nabla g)w_{tt}
 -2\nabla g\cdot\nabla_y w_t+\Delta_y w-(\Delta g)w_t+(Kr)^2w=0 .
$$
The coefficients are independent of $t$ and have derivative bounds $C_0^{j+1}j!$ by Cauchy. Normalize the real supremum to one. On concentric half-balls write $\|\cdot\|_d$ for $L^2$. For a zero-flat-trace $v$ use
$$
 \|D^2 v\|_d\le C\big(\|\mathcal L v\|_{d+\lambda}
                +\lambda^{-1}\|Dv\|_{d+\lambda}
                +\lambda^{-2}\|v\|_{d+\lambda}\big).
$$
Cut off radially and extend the cutoff product oddly. Its first derivatives have matching traces, so use $\|D^2\cdot\|_2=\|\Delta\cdot\|_2$ by Plancherel. Absorb the small second-order perturbation before expanding the cutoff. The smoothness for these calculations at any fixed order follows by the local procedure of §1 on the analytic graph.

For fixed small $d_0$ and $d_0/2\le d<d_0$ induction on $m$, then on $p$, gives
$$
 \|\partial_t^p\partial_y^\beta w\|_d
       \le A B^m D^p m!(d_0-d)^{-m},\qquad p+|\beta|=m .
$$
Take $D$ large, then $B$ large, with the initial orders zero and one by the energy estimate on a slightly larger half-ball. For $p\le1$ apply the second-derivative estimate to a tangential derivative of order $m-2$ using $\lambda=(d_0-d)/m$. The smaller-order gap loss is bounded by $e$. Relative to the proposed bound the cutoff terms cost $C D^2(B^{-1}+B^{-2})$, and commutators cost at most $C D^2\sum_{j=1}^{m-2}(C_0/B)^j$, using $\binom{m-2}j j!(m-j)!\le m!$. For $p\ge2$ solve the differentiated equation for that derivative. Other top derivatives cost $C/D$ since they have fewer normal derivatives, and smaller terms cost $C/B+C\sum_{j\ge1}(C_0/B)^j$ since no normal derivative hits a coefficient. This closes the induction. Sobolev embedding on a fixed shrink absorbs fixed factorial shifts into an exponential. Taylor's remainder with the resulting $C^{m+1}m!$ bounds gives the claimed extension, followed by the analytic inverse flattening.

We shall also use the elementary analytic Cauchy estimate in the converse direction. A prescribed holomorphic normal derivative $J(y)$ with zero value data determines a regular local solution. On the graph the vertical derivative is $J/\sqrt{1+\nabla g\cdot\nabla g}$, using the root positive on real points. In flattened coordinates solve the equation for $w_{tt}$ and form the Taylor series in $t$. On scaling a fixed input disk to unit size with data norm bounded by $M$ the successive Cauchy coefficients satisfy
$$
       \|\partial_t^j w(0,\cdot)\|_\rho
                   \le C M C_1^j j! (1-\rho)^{-j},\qquad \rho<1 ,
$$
where these norms are suprema on complex tangential polydisks. For index $j+2$ use tangential Cauchy estimates with gap $(1-\rho)/(j+2)$ on the right side of the equation. Derivatives of index $j+1$ require at most one tangential derivative and those of index $j$ at most two. Gap shrink costs at most $e$, giving relative bound $C(C_1^{-1}+C_1^{-2})$. This proves the estimate and local convergence with norm at most $C M$ on a fixed smaller ball. It applies to analytic solutions already present by Taylor uniqueness. We use only fixed small balls, never continuation from a small disk to a larger disk by a Cauchy estimate.

Here is a useful consequence of analyticity along a finite chain. Suppose a sequence of functions is holomorphic on uniform complex balls along the chain with bounds $\le e^{C L}$, where $L\ge1$ may vary along the sequence. Say a quantity is negligible if it is $\le e^{-A L}$ eventually for **every** fixed $A>0$. If the functions are negligible on a fixed real open box, then they are negligible on a smaller complex neighborhood and along fixed finite chains of overlapping smaller balls carrying the same analytic germs, including any fixed derivatives there. For the first step truncate at degree $\lceil B L\rceil$ on a small box centered inside the known complex ball. A polynomial of degree $m$ on a comparable complex ball has norm at most $C_2^{m+1}$ times the supremum on the box. This follows by tensor Chebyshev expansion, since cosine integration bounds each coefficient by $2^d$ times the real supremum in dimension $d$, and the recurrence bounds each Chebyshev polynomial exponentially on a fixed scaled disk. Shrink the box so the Cauchy tail times $C_2^{m+1}$ decreases geometrically in $m$, apart from the original $e^{C L}$. For each desired $A$ take $B$ large, then use the negligible real error. Iterate and use Cauchy estimates on smaller balls. This reasoning also applies to bounded $L$ and errors tending to zero.

## 3. The dual row and its two parts

Write $\partial_n$ for the true unit normal derivative, pointing into the fluid in scaled coordinates, and
$$
 \mathcal J_\beta(w)=[y^\beta](\partial_n w)(g(y),y),\qquad
 W(Y)=\sum_{|\beta|\le L}\gamma_\beta \mathcal J_\beta^X G_r(X,Y)
$$
for a real unit vector $\gamma$. Put $W_1=\Re W$, $W_2=\Im W$, and $Q(y)+i I(y)=\eta q(ry)$. A variation by physical vertical height $f(y)$ has normal speed $f(y)/\sqrt{1+\nabla g\cdot\nabla g}$. Its Eulerian derivative $V$ solves the homogeneous equation with trace minus this speed times $q$ and is outgoing. Indeed the wall trace is obtained by differentiating the zero value on the graph, and the prescribed plane stays fixed at infinity. In the scaled exterior the Green representation has positive derivative of $G_r$ into the fluid, by the opposite orientation of the fluid's outward normal. The surface Jacobian cancels the denominator in the speed. At the observation graph the physical normal derivative introduces one factor $r^{-1}$. Thus
$$
 \gamma\cdot D\mathcal F(0)f=-\int f(y)B_\gamma(y)\,dy,\qquad
 B_\gamma=\frac Qr\,\partial_n W_1
                    -I\,\partial_n(W_2/r)                        \tag{E6}
$$
on the scaled support. The observation and its full germ are fixed in this differentiation.

The following bounds hold uniformly. The sizes denoted by $e^{C L}$ can have different fixed constants at different occurrences.
 
* On any fixed half-shell bounded away from zero inside scaled radius four, $W_1$ solves the homogeneous equation and has zero graph value. It and its holomorphic extensions on smaller fixed neighborhoods are bounded by $e^{CL}$. Use the separated bound of §1, then §2 in the first variable and the Cauchy coefficient bound on the graph, and finally §2 in the other variable. The number of rows is polynomial in $L$. The inner radius of the shell may be any sufficiently small **fixed** number, with constants depending on it.
* On a full half-ball about zero, $W_2/r^3$ solves the homogeneous equation, vanishes on the graph and has the same type of bounds through the graph, this time including the pole, by (E5) and §2 successively in the two variables.
* The two scaled real fields $\Re(\eta U_A(P+rX))/r^2$ and $\Im(\eta U_A(P+rX))/r$ are uniformly bounded in a fixed smaller scaled half-ball containing the support. This follows from the uniform physical $C^2$ bound, the wall trace and (E1), which gives zero real gradient at $P$. Taylor bounds at a boundary point can be taken in flattened coordinates. By §2 their normal derivatives $Q/r$ and $I$ have bounded holomorphic extensions on fixed local disks including a disk about zero. In particular
$$
          Q(u,s)/r=u+O((|u|+|s|)^2)
$$
on a small fixed complex disk, uniformly. This uses the actual real projection as a real solution before continuing it. No complex-variable real-part operation is used.

These statements already prove the upper estimate and bounds $C_j e^{C L}$ for the actual density on compact subpatches in fixed $C^j$ norms, with a common $C$, by Cauchy estimates. They also show that
$$
                     T=I\,\partial_n(W_2/r)
$$
is holomorphic on a fixed full disk about zero with exponential bound. In particular a possibly nonzero imaginary pressure at zero costs no negative power of $r$. This does not warrant dropping $T$ at large orders.

## 4. Lower bound by regular Cauchy data and a small hemisphere

Fix any smaller nonempty open subpatch with compact closure. We prove
$$
                 \sup_{\text{subpatch}}|B_\gamma|\ge e^{-C L}.    \tag{E7}
$$
If it fails, take a sequence of allowed $r,L$, bases and unit vectors for which $B_\gamma$ is negligible on that subpatch in the sense of §2. In every fixed closed subannulus of $0<|y|<3$ the identity
$$
                  (Q/r)\partial_n W_1-T
                       \quad\text{is negligible}                  \tag{E8}
$$
holds on fixed small complex neighborhoods by §2, using finite chains covering the intervening real graph annulus. We **do not** propagate this assertion through $y=0$.

Use a small fixed complex polydisk about zero where $Q/r$ and $T$ are holomorphic and
$$
                    Q(u,s)/r=(u-\zeta(s))D(u,s)
$$
with $D$ holomorphic, bounded and bounded away from zero, $\zeta(s)=O(s^2)$ holomorphic and real for real $s$. Indeed $\partial_u(Q/r)$ is uniformly close to one there and the expansion at the origin is uniform. The zero follows by contraction in $u$ at fixed $s$ on a sufficiently small disk, and $D$ is the integral of the $u$ derivative along the segment from that zero.

For $s$ in a small fixed real interval of **positive** values, $(\zeta(s),s)$ is in a fixed real subannulus. Thus $T(\zeta(s),s)$ is negligible by (E8). This single-variable holomorphic function has exponential bound on its full disk. Propagate through zero in this regular function by §2. It is negligible on a smaller fixed disk. Hence
$$
             J(u,s)=\frac{T(u,s)-T(\zeta(s),s)}{Q(u,s)/r}
$$
is holomorphic and bounded by $e^{C L}$ on a fixed smaller polydisk, by the same divided-difference formula. The subtraction is essential. Simply using $T/(Q/r)$ could introduce a pole.

Solve the regular local Cauchy problem with zero cap value and normal derivative $J$, obtaining $Z$ on a fixed ball about zero by §2 with exponential bound. Choose $\sigma>0$ small enough that all such Cauchy constructions are regular on the closed ball of radius $4\sigma$, including the monomial tests below. Choose it also small enough that $|Q/r|$ is bounded below by a fixed positive number on a small uniform neighborhood of $(u,s)=(\sigma,0)$. The choice is possible by the uniform linear term. At this patch (E8) and the subtraction formula show that $\partial_n(W_1-Z)$ is negligible on a smaller complex graph neighborhood. The trace itself is zero. The analytic Cauchy estimate of §2 shows that $W_1-Z$ is negligible in an interior ball there. Analytic propagation around the fixed small hemisphere
$$
          \Sigma=\{|X|=\sigma,\ a>g(y)\}
$$
makes the difference and its first derivatives negligible throughout $\Sigma$, up to its edge by analytic extension across the graph. This uses only an annular shell bounded away from the pole, for instance $\sigma/3<|X|<3\sigma$, with the unit-order observation annulus joined to it as in (E8). Uniform chains exist by flattening and the uniform small slope of $g$, with fixed interior and through-graph analytic radii on smaller sets. The hemisphere may be very small. No estimate assumes that analytic continuation from a radius of order one automatically gives a regular field on the unit hemisphere.

For every $|\tau|\le L$ let $p_\tau$ be the regular local Cauchy solution with zero cap value and normal derivative $y^\tau$. Its data on the fixed complex disk cost at most an exponential in $L$, so it has that bound with first derivatives on $\Sigma$. Green representation with the **real** Green kernel in this local domain has only the spherical part since the graph traces are both zero. Applying $\sum\gamma_\beta\mathcal J_\beta$ to it is permitted by separation of $\Sigma$ from the observed point. Using the radial outward derivative $\partial_R$ on the sphere gives
$$
 \gamma_\tau
       =\int_{\Sigma}(W_1\partial_R p_\tau-p_\tau\partial_R W_1)\,dS .
$$
Replacing $W_1$ by $Z$ costs negligible error uniformly in $\tau$. The resulting integral is zero by Green's identity for two regular solutions on the cap with zero graph values. Thus every $\gamma_\tau$ is negligible. Their number grows only quadratically, contradicting unit norm. This proves (E7).

## 5. Continuous inverse and finite shape payment

Choose a fixed nonnegative $\chi\in C_c^\infty(\mathcal A)$ at least one on a neighborhood of the closure of the subpatch of §4. Write $B$ for the column of scalar row densities in (E6) and put
$$
          \Gamma=\int\chi B B^{\mathsf T},\qquad
                 Rz=-\chi B^{\mathsf T}\Gamma^{-1}z .
$$
The first derivative upper bound on $B_\gamma$ preserves half of the lower bound (E7) on a disk of radius at least $e^{-CL}$, after enlarging $C$. Thus $\gamma^{\mathsf T}\Gamma\gamma\ge e^{-CL}$ uniformly over unit vectors. The formula gives the continuous right inverse in (E3). The $C^j$ bounds follow by the common analytic estimates on the support and fixed derivatives of the cutoff. Smooth variation of the kernels and their required traces at fixed separated points follows by the inverse perturbation argument of §1 and local regularity, with the poles separated from the observation chart of the other variable. Equivalently the differentiated Green kernel can be recovered by duality with separated loads and the uniform interior and graph estimates in §1–2. This gives continuity in smooth families, with no eigenvector or variable minor selection.

For some fixed integers $s_*,J_0$ the following second derivative estimate holds for smooth real heights:
$$
 \|D^2\mathcal F(f)[g_1,g_2]\|
       \le r^{-J_0} e^{C_0 L}\|g_1\|_{C^{s_*}}\|g_2\|_{C^{s_*}},
                       \qquad \|f\|_{C^{s_*}}\le c r^{s_*}.        \tag{E9}
$$
To check this, an ambient vertical cutoff realizes the chart by a diffeomorphism with small fixed $C^{s_*}$ displacement when $c$ is small. One may use a cutoff in a collar of thickness comparable with $r$. Every physical derivative of the cutoff or of the scaled height costs at most a factor $C/r$. Thus the fixed-order inverse bounds persist and the material stays legal. Differentiating the zero trace at fixed horizontal variables, the first variations $V_i$ have data $-g_i(Y/r)\partial_a U_f$. The mixed Eulerian second derivative has data
$$
    -g_1(Y/r)\partial_a V_2-g_2(Y/r)\partial_a V_1
                    -g_1(Y/r)g_2(Y/r)\partial_a^2 U_f
$$
on the displaced graph, all vertical derivatives now in physical coordinates. All variations are outgoing. To control the mixed derivative in $H^1$ it suffices to bound these data in $C^1$ via a lift. This uses the first variations in $C^2$ and the total in $C^3$ or higher fixed norm. Estimate the total first in the fixed order required for those first-variation data, then the first variations and then the mixed derivative, by the local procedure of §1. This takes only finitely many derivatives, fixing $s_*$ large enough throughout. Only fixed powers of $r^{-1}$ occur. On the unchanged inner chart $|X|<1/2$ in scaled variables one consequently has a sup bound for the mixed variation on a smaller chart with at most a further fixed power of $r^{-1}$ by the local homogeneous estimates. The original **analytic** cap is still present on this smaller chart. Section 2 then gives all its normal Taylor coefficients up to $L$ at cost $e^{C_0 L}$ times a fixed power, including $r^{-1}$ for the physical normal derivative. This proves (E9) without any assumption of analyticity on the newly displaced annulus.

Write $f=Rt$. The derivative of $t\mapsto\mathcal F(Rt)$ is the identity at zero. Its second derivative is bounded by $r^{-J_0} e^{C_2 L}$ by (E9) and (E3). Take $J,C'$ sufficiently large so the ball $|t|\le2|z|$ lies in the permitted region of (E9) and the derivative differs from the identity there by at most $1/2$ whenever (E4) holds. Then
$$
                  t\longmapsto t+z-\mathcal F(Rt)
$$
is a contraction of that ball into itself. Its fixed point, obtained from zero by iteration, depends continuously on the data and old material by uniform geometric convergence. This includes $z=0$ by the norm bound. Equation (E3) now yields (E4).

All large-order estimates used only the fixed local graph in scaled coordinates, a fixed finite covering of scaled sets and fixed physical bounds. In particular the power $J$ is independent of angular or Taylor order. The theorem does not provide a bound on the actual residual in the coordinates (E2). That must be supplied separately in any iterative use.


**probes.md**

# Adding a growing number of genuine point rows to the pressure inverse

Use all the assumptions and notation of edge-exact.md. In particular $r$ is the physical dilation, $G_r(X,Y)=rG(P+rX,P+rY)$, the actual old wall in $B_{20r}(P)$ is the analytic reference graph, and the real pressure has a simple zero with linear term $u$. Use the right-angle setting, and take a single ray $e=e_\lambda=\cos\lambda\,e_z+\sin\lambda\,e_y$, $0\le\lambda\le\pi/12$. At this step the ray may be any one in the interval. No direction changes for a given measurement.

There are small fixed $\ell_*>0$ and $\delta>0$ such that the following enlargement of (E2) still satisfies (E3)–(E4), with possibly larger constants. For $1\le m\le L$ take any distinct lengths $\ell_i\in[\ell_*-\delta,\ell_*+\delta]$. Append the $m$ real Newton rows for $i=1,\ldots,m$
$$
 [\ell_1,\ldots,\ell_i]_\ell\,
       (L_{A_f}-L_A)(P+r\ell e),                               \tag{P1}
$$
where $[\cdots]_\ell$ is the divided difference in scaled length (order $i-1$). The constants are independent of the lengths and their minimum spacing. Only a single such cluster is imposed in an individual solve. The physical pressure observations remain unchanged in notation. The height is still supported in the fixed scaled annular patch. All estimates below hold for the actual radiation field, with the other real phase retained in the kernel.

## Proof of the uniform lower bound

To $W$ of (E6) add $m$ terms with real coefficients $\gamma_i'$:
$$
 \gamma_i'[\ell_1,\ldots,\ell_i]_\ell\,
             \partial_{X_x}G_r(\ell e,Y).
$$
The coefficient vector including the old jet part has norm one. All rows have the common physical factor $1/r$ in (E6). Indeed $\partial_{X_x}$ is the derivative in the fixed physical $x$ direction in scaled coordinates. The bounds and analyticity for the imaginary part hold on the same smaller fixed disks, **regardless of how small** $\ell_*$ is, for lengths in a sufficiently small fixed closed interval around zero on the nonnegative axis. This follows by the joint through-wall estimates for the smooth imaginary kernel divided by $r^3$. Use a fixed circle of holomorphy in the length variable (or the real simplex formula and Cauchy bounds), at cost $e^{CL}$. Thus the analytic disk controlling $T$, the small disk for the simple zero of $Q/r$, the quotient and the Cauchy solution $Z$ in §4 of edge-exact.md can be sized before choosing $\ell_*$. In particular reserve a radius $4\sigma$ of regularity there. Use $\ell_*=\sigma/4$ and then $\delta<\ell_*/100$, decreasing it further as needed. On real wall subannuli bounded away from the pole at the origin the real kernels have joint analytic bounds for the inserted terms as well, since all the new poles have a common positive separation from that wall in scaled coordinates. On any fixed region separated from both the origin and the entire cluster segment use the same estimates for the real part. The divided differences cost only an exponential there by the simplex formula, since each length derivative divided by its factorial is bounded by a fixed exponential. In particular the density and fixed derivatives on the control patch have the same bounds.

Suppose the combined unit row violated the exponential lower bound. Using the meaning of negligible in edge-exact.md, (E8) still follows on the real graph annuli and on their smaller complex neighborhoods. Although the interior poles may lie above a chart, one can propagate *on the graph* by a chain of fixed sufficiently small through-graph neighborhoods avoiding them. The analytic quotient subtraction and regular Cauchy solution now give that $W_1-Z$ is negligible on a small interior ball near $(u,s)=(\sigma,0)$. Continue to both of the following surfaces, including first derivatives:
$$
 \{|X|=\ell_*/4,\ a>g(y)\},\qquad
 \{|X-\ell_* e|=\ell_*/8\}.
$$
The second lies wholly in the fluid. The first bounds a cap containing no inserted point. Uniform finite chains exist inside $|X|<3\sigma$ avoiding the origin and a closed smaller tube about the whole cluster segment, with the analytic boundary charts for the rim of the first surface. For example the cluster fits in a ball of radius $\ell_*/50$ around $\ell_* e$ whose distance to the graph is greater than $\ell_*/2$ at small scales. Routes in the half-ball outside this ball and $|X|\le\ell_*/8$ are connected with fixed clearances to the excluded poles, uniformly by compactness of the directions and small scaled slopes. Use a collar of the graph to reach the first rim.

Recover each pressure coefficient by the cap Green test of edge-exact.md on the first surface. The additional terms contribute zero flux there since they are regular solutions on that cap with zero graph values. To recover the coefficient numbered $j$ of the second group, solve the regular scaled Helmholtz equation near the second ball with zero plane value on $X_x=0$ and plane derivative
$$
                \prod_{k<j}(e\cdot X-\ell_k).
$$
Its norm with first derivatives there is at most $e^{C L}$ by the analytic Cauchy estimate, using the polynomial on a fixed complex disk, shrinking $\sigma$ in advance if needed. Its Newton divided differences on the length nodes are exactly the coordinate vector numbered $j$: earlier ones are zero, the $j$-th is one, higher ones vanish by degree. Green representation on the second sphere applied to this test therefore recovers $\gamma'_j$. The pressure pole terms are regular there. Substituting $Z$ changes the flux only negligibly, and the replaced flux is zero since the two local solutions are regular. All coefficients in both groups are negligible, contradicting unit norm. This proves the lower bound. It is essential to put the point cluster **inside the fixed Cauchy radius** and to avoid moving it towards the wall as $L$ increases in these scaled coordinates.

The Gram inverse proof of (E3) applies verbatim since there are still only $O(L^2)$ rows. The second derivatives in (E9) satisfy the same bound for (P1). On a fixed tube about the cluster the twice-differentiated fields have at most a fixed-power loss in $r^{-1}$ by the physical estimates of that proof, and interior analytic estimates and the simplex formula again give the factor $e^{C L}$. This proves (E4) with continuous choices. No interior fundamental source was added to the scattered field: those singularities occur only in the dual tests.

**blocks.md**

# A power remainder on a single physical all-orders solution

Here the goal is to pay infinite *blocks of jets* without readjusting a success threshold at each degree. Unlike the sparse point blocks, the jet blocks below contain **every** order beyond a fixed initial order, with a preassigned geometric ratio of radii. The price is a fixed large exponent $p_*$ in the wall remainder. Throughout this note the incident wave is still $e^{iz}$, and only the fixed real projection $\eta=1$ is used for the parity condition.

## An order-compatible coordinate system

In the formal parabolic coordinates of induction.md, take the orthonormally normalized variables $w=\sqrt{2b}\,\xi$, $v=\sqrt{2b}\,\zeta$ and $\sigma=b\phi$. The scalar real field $F=\sqrt{ST}\Re U_A$ formally solves
$$
 (\mathcal L_w+\mathcal L_v)F=0,\qquad
 \mathcal L_w=\partial_w^2+B(w)\partial_\sigma^2+C(w),              \tag{B1}
$$
where $B(w)=b/[2(\sqrt b+w/\sqrt{2b})^2]$, $C(w)=[(\sqrt b+w/\sqrt{2b})^2+1/(4(\sqrt b+w/\sqrt{2b})^2)]/(2b)$. The analogous operator in $v$ commutes with this one. Put $f=\partial_v F(w,0,\sigma)$. It is the actual real pressure in the corresponding Taylor coordinates times a fixed analytic nonzero metric factor. For $j=2a+\epsilon$, $\epsilon=0,1$, define rows
$$
 b_{jl}=\frac{\partial_w^\epsilon\partial_\sigma^l\mathcal L_w^a f(0,0)}{j!\,l!} .
$$
The forbidden rows are precisely
$$
           b_{jl}=0\quad\text{when } j\not\equiv1\pmod4.            \tag{B2}
$$
Indeed $F(w,0,\sigma)=0$ formally. All generalized two-variable jets
$\partial_w^\epsilon\partial_v^\delta\mathcal L_w^a\mathcal L_v^c F(0,0,\sigma)$
with $\delta=0$ vanish by moving the powers of $\mathcal L_v$ onto the $w$ powers with sign $(-1)^c$. Those with $\delta=1$ are $(-1)^c\partial_w^\epsilon\mathcal L_w^{a+c} f(0,\sigma)$. Symmetry requires the latter to vanish for $\epsilon=0$ or for $\epsilon=1$ with $a+c$ odd, and these conditions suffice. The coordinates determine the ordinary jet at each finite truncation: the leading pure transverse derivatives have coefficient one and all other terms have fewer transverse derivatives without increasing total order. This proves the assertion also through each finite degree, field degree one greater than pressure degree. No constraint is put on allowed rows beyond the initial degree and the conditions needed to retain the leading pressure.

Here is a quantitative property of this triangular change which does not follow from mere finite invertibility. Up to total degree $L$ give pressure coefficients in the physical tangent coordinates the weights $R^{|\beta|}$, and $b_{jl}$ the weights $R^{j+l}$. In both directions the Euclidean operator norm is at most $e^{C L}$ for every $0<R\le R_0$ and $L\ge1$, with a fixed constant. First perform the degree rescaling. Analytic coordinate substitutions fixing zero and analytic nonvanishing multipliers in either direction are uniformly bounded on fixed smaller complex disks after rescaling: extend an input coefficient array by the polynomial with those coefficients and use Cauchy estimates, paying at most an exponential. It remains to consider $\mathcal L=\partial_w^2+B(Rw)\partial_\sigma^2+R^2 C(Rw)$ on scaled variables. For the forward direction use the polynomial extension again and spend equal radius losses $c/(L+1)$ successively, $2a+\epsilon+l$ derivatives in total. The cost is at most $(C_0(L+1))^{j+l}/(j!l!)\le e^{C_1 L}$ after normalization. The coefficients are uniformly bounded on the starting polydisk.

For the inverse let $y_{aij}=(\partial_w^i\partial_\sigma^j\mathcal L^a f)(0,0)$ in the rescaled variables, at total index $m=2a+i+j\le L$. Indices $i=0,1$ are exactly supplied by the inputs after multiplying by $(2a+i)!j!$. For $i\ge2$ write
$$
 y_{aij}=y_{a+1,i-2,j}-
 \sum_{t=0}^{i-2}\binom{i-2}{t}\big(
 B_R^{(t)}(0)y_{a,i-2-t,j+2}+C_R^{(t)}(0)y_{a,i-2-t,j}\big).
$$
With input bounded by one, $|y_{aij}|\le m! D^i$ by induction on $i$ for a sufficiently large fixed $D$. Indeed $|B_R^{(t)}|+|C_R^{(t)}|\le C_2^{t+1}t!$ at zero and $\binom{i-2}t t!(m-t)!\le m!$, so after division the bound is at most $D^{-2}(1+\sum_{t\ge0} C_2^{t+1}D^{-t})$. Set $a=0$ and divide by $i!j!$, giving the exponential inverse. This avoids a product of one exponential loss for each earlier order.

## Statement of the power version

Keep the model, fixed observation phase, parabolic formal jet, pressure normalization (R1), complete double level, nonzero reflected reading and legal geometry of receiver.md. The following design is separate from the construction by individual orders. For any given finite prefix one can have, on a **single** such body, all real parity rows (9), zeros at the prefix minus endpoints, and a more regular sequence of passing pairs:

* There are an integer $L_0\ge1$, a finite integer $p_*$ sufficiently large, a constant $R_*>0$ and $h=2^{p_*}$. At steps $i=1,2,\ldots$ take $L_i=2^iL_0$ and $r_i=R_* h^{-(i+1)}$. Choose one angle $\lambda_{m_i}$ per step, $m_i=\operatorname{ord}_2 i$. One can impose **both** exact real endpoints at $L_i/2$ consecutive indices in the arithmetic progression $2^{m_i}(2a-1)$ near $(\ell_*r_i)^{-3}/2$. The exact rule is below. Thus there are at least $cH^{1/(3p_*)}$ successful pairs up to $H$ for all sufficiently large $H$ on the same finite body. For each fixed prescribed direction one has the same lower bound with a direction-dependent positive constant. The displayed subcollection still has summable weight.
* At $P$ both actual walls in their tangent coordinates satisfy, with one constant on one fixed disk,
$$
       |H(Y)-T_{j-1}H(Y)|\le C^{j+1}(j!)^{p_*}|Y|^j,\quad j\ge1.    \tag{B3}
$$
Here $H$ denotes a height, distinct from the count variable. This is a **large** exponent, far from the $1/2$ with logarithmic allowance in (10). The construction gives a uniform estimate of the same type for the intermediate sequence.

The proof uses a continuous nonlinear inverse for all real pressure coefficients and one cluster of divided differences, edge-exact.md with probes.md. We supply the actual right sides at every step. In particular a local openness radius without a comparison with that right side would not suffice.

## Starting with the finite rows

Choose a sufficiently high but fixed smooth order $s_0$ controlling the physical inverse and estimates in edge-exact.md, including the uniform $C^2$ bound on both parts of the totals. Enlarge it for the fixed-order graph and exposure estimates below if necessary. The power loss $J$ in (E4) and the fixed differentiability orders can be fixed independently of the number of coefficients and of all particular geometry sizes. Indeed the powers there arise only from finitely many differentiations of scaled cutoffs, fixed-order elliptic estimates in dimension three, and rescaling one normal derivative. Constants in front may depend on all the finite design choices. Increase $J$ and $s_0$ once to cover the estimates for extra annular additions below. Take $L_0$ a multiple of four greater than $100(J+s_0+1)$.

Use the joint finite construction of receiver.md, including the full real jet through $L_0$. Take $q_R=\Re q$ with the prescribed leading $u$, zero value, and (B2) through that order, using the invertible change just proved to choose one such jet. There is no prescription of one harmonic mode at all orders. In fact the allowed entries $b_{jl}$ of this initial higher jet can be chosen arbitrarily for $2\le j+l\le L_0$. In addition take auxiliary targets consisting of the three entries of the symmetric spectral defect, the three imaginary pressure entries of (R1) minus their target, and the finite prefix minus readings. Each target can be varied independently on a small closed ball around zero with a continuous, smooth finite-dimensional solution family while the initial real pressure jet stays fixed. This is exactly the finite submersion in receiver.md, using extra complex jet entries there if convenient. Track the spectral matrix by one fixed projection chart after the final finite tube and plate choices. Its zero always sets the whole rank-two cluster. The eigenvalues off this contour have a positive gap.

There is a convenient way to have both exact local analytic caps at intermediate steps and an analytic exposed face at the limit. Use the analytic exposed approximation of receiver.md with factor $\exp(-1/\sqrt{|v|})$ across the seam; $v$ here is the original spherical parameter. Use the actual common parabolic graph $H_0(Y)$ in tangent coordinates near $P$. The difference $E(Y)$ from it for the approximated family is flat at $P$, and for every fixed smooth order $j$ has bounds
$$
             |D^j E(Y)|\le C_j\exp(-c_j |Y|^{-1/2}).
$$
This follows directly in the original parametrization by differentiation, since the absolute seam parameter is $O(|Y|)$, and the graph projection and its local inverse have bounded derivatives of every fixed order. The polynomial and graph data depend smoothly on the finite controls. The bounds hold also for first parameter derivatives. Use a fixed smooth radial cutoff $\chi$ zero for arguments below $40$, one above $80$, and initially replace this perturbation by $\chi(|Y|/r_0) E(Y)$, $r_0=R_*h^{-1}$. This is a small perturbation of the finite calibration in every fixed order with one parameter derivative for large $h$. Recalibrate the initial rows **after** this operation. By the finite inverse theorem on a smaller common closed target ball, the initial families may be taken continuous in the auxiliary targets, with all fixed finite smooth bounds uniform as $h\to\infty$. Their $E$ refers to their own full uncut approximation. The initial zeroth cap of radius $20r_0$ is now exact.

Use a fixed small $R_*$ and fixed control box. Take uniform constants for an $s_0$-neighborhood of these initial shapes. Choose the neighborhood to retain the embeddings, topology, transverse order, the housing, clearance margins for all the rays, a common spectral chart, a fixed positive lower bound on volume difference, and a test value on the exposed reflected plate greater than $1/2$. Use the regularity and perturbation arguments of sector.md and receiver.md. If using the factor with power $1/2$ above, also keep the nonzero normal projection of its polynomial at $P$. All later annular controls have support in a fixed scaled disk $\mathcal A\Subset\{1<|Y|<2,\ u<-1/2\}$ on the buried side. Only their physical dilations change. The initial finite geometry, the dimensional constants and $L_0$ precede the choice of $h$. No lower bound on a physical near resonance inverse is used without fixing these finite parameters first.

## Passing from order $L$ to $2L$

Suppose $L=L_{i-1}$ and $S=r_{i-1}$. The old shape has the exact analytic cap on $B_S(P)$, is in the uniform neighborhood, and satisfies the real pressure conditions through degree $L$. The next radius is $r=S/h$ and $L_i=2L$. Take $h>40$, so the local right inverse at $r$ does have the required old exact cap on $B_{20r}(P)$. Take the first $L$ indices of the indicated progression at or above $(\ell_*r)^{-3}/2$. Their $2L$ scaled endpoint lengths
$$
                  (D+(2j+v)^{1/3})^{-1}/r,\qquad v=0,1,
$$
lie in the interval of probes.md when $h$ is sufficiently large, uniformly in $i$: the relative displacement of the indices is $O(2^{m_i}L r^3)$ and the denominator shift costs $O(Dr)$. Use increasing index and endpoint order for the divided differences. The blocks are disjoint and beyond the fixed prefix by enlargement of $h$.

Write $C$ for constants in exponents which may be enlarged finitely often but are independent of $h$ and $i$. The old real pressure coefficients and their (B1) coordinates through degree $2L$ at scale $S$ are bounded by $e^{C L}$. Indeed the real solution divided by $S^2$ is uniformly bounded in the scaled cap by its zero value and gradient, with bounded second derivatives. Apply the analytic estimates of edge-exact.md at $\rho=S/40$, so $B_{20\rho}(P)\subset B_S(P)$. They give a fixed positive complex radius in variables scaled by $\rho$, thus a fixed positive (smaller) radius in variables scaled by $S$. Restoring $S$ weights through degree $2L$ from $\rho$ weights costs at most $40^{2L}$ apart from fixed factors, absorbed into $e^{CL}$ also for the Cauchy estimates of the readings below. Use Cauchy and then the change of coordinates. The (B2) defect at scale $r$ through degree $2L$ is therefore at most $e^{CL} h^{-L}$, since these exact rows of degree $d$ scale by $(r/S)^d$ and vanish up to $L$. Select prescribed pressure changes with these forbidden rows corrected and **zero change** in all allowed coordinates of degrees through $2L$ at this step. Their scaled physical norm is at most $e^{C L}h^{-L}$ by the inverse bound. In particular the low real pressure jet is retained. The allowed rows above $L$ keep the actual values reached before this step; they are not assigned a fixed formal series.

The old $L_A$ has no Taylor terms below degree $L$ by (B2) and the equation. In the same local analytic cap it is bounded in a fixed complex scaled disk at scale $S$, so after changing to $r$ its values on a fixed complex disk containing the length interval are bounded by $e^{CL}h^{-L}$. The $2L$ divided differences satisfy the same type of bound by the Cauchy integral formula. The next block will be assigned a real **parameter vector** $y_i$ of desired divided differences satisfying
$$
                         |y_i|\le a_i=h^{-L/2}.                    \tag{B4}
$$
The freedom is needed because later changes affect these readings. We are not assuming a path on which the old readings stay fixed.

In the same step add the fixed exposure correction
$$
                  e_i(Y)=(\chi(|Y|/r)-\chi(|Y|/S))E(Y).
$$
No wall point with $|Y|<40r$ is affected by this term. In each needed fixed norm the error is at most $C_j r^{-j}\exp(-c_j S^{-1/2})$. Previous buried corrections have support outside the new control annulus, and the graph additions simply sum, even where an exposure correction meets another chart contribution. This procedure restores the desired analytic exposed face off $P$ in the limit. At stage $i$ the updated wall is still the exact paraboloid inside $B_{r_i}(P)$ because $h$ is large and the annular control at $r_i$ starts at radius $r_i$. This restores the inductive cap on exactly the stated radius, with no claim of a cap on $B_{20r_i}(P)$.

For precision about the perturbation of the inverse, apply the inverse in probes.md at the **old** wall, with no assumption that the exposure term by itself preserves the pressure zero. Express the unknown annular control as $Rz$, $R$ the linear right inverse in (E3) for the enlarged list through order $2L$. The output is the change in real physical pressure coefficients with weights $r^{|\beta|}$ and in the cluster of Newton rows. At zero exposure and $z=0$ its derivative in $z$ is the identity. With the added $e_i$ the center error and derivative error are bounded by
$$
                  r^{-J} e^{C L}\exp(-c S^{-1/2}).                 \tag{B5}
$$
Indeed first and mixed variations with this extra height have the same boundary data rule and fixed-order estimates as (E9). The extra height in physical fixed norms costs at most the stated powers and exponential, and all observation charts of scaled radius bounded sufficiently below one at $P$ and about the interior cluster remain unchanged. Those estimates give analytic continuation for the varied fields on the observation charts with the same scaled radii, followed by Cauchy and divided-difference estimates at cost $e^{CL}$. They also give the second derivative bound $r^{-J}e^{CL}$ on the small control ball, increasing $J$ by a fixed amount if needed. This uses no uniform analyticity on the support of the control or of the exposure perturbation.

For all steps simultaneously, take $h$ so large that
$$
 e^{C L} h^{-L}\le a_i/100,\qquad
 r^{-J}e^{CL} a_i\le 1/1000,\qquad
 r^{-J}e^{CL}\exp(-c S^{-1/2})\le a_i^2/100.
$$
These inequalities hold with any finitely many needed constants: $r^{-J}=R_*^{-J}h^{(i+1)J}$, $(i+1)J<L/20$, and $S^{-1/2}=R_*^{-1/2} h^{i/2}$ dominates $L\log h$ uniformly for $h$ large. Take the correction target to be the pressure changes specified above and the desired values (B4) minus the old Newton values. Its norm is at most $2a_i$. The map subtracting the output discrepancy from $z$ is a contraction on $|z|\le 5a_i$ by these bounds. Its continuous fixed point solves the exact new real jet and point equations, using at most
$$
                C_j e^{C L} a_i \le C_j h^{-0.45 L}              \tag{B6}
$$
in every fixed scaled $C^j$ norm of the added height. The common $C$ in the exponent is independent of $j$, by (E3). In physical $C^j$ norms multiply the right side by $r^{-j}$. For $j\le s_0$ the full physical increment including exposure is bounded by $h^{-0.4L}$ on enlarging $h$. This verifies the smallness assumptions on the neighborhood inductively. Every higher fixed norm has a summable tail since $L=2^{i-1}L_0$. This proves a common smooth budget with rates and continuous dependence at every step.

## The last simultaneous choice

It would be incorrect simply to pass all the old readings to the limit as zeros. The construction so far preserves exactly the real low jet coordinates. The additional readings and the finite auxiliary equations must be restored.

For each fixed $i$ the change in the length-$i$ cluster output vector at step $j>i$ is bounded by
$$
                      e^{C L_i}h^{-0.4 L_{j-1}}.                 \tag{B7}
$$
Here the length nodes and weights of step $i$ are always used. To verify it, the old finite physical inverse and smooth pullback estimates give a uniform $C^1$ bound on the change of the total of size $C h^{-0.4 L_{j-1}}$ in the common interior tubes of radius $c r_i$ about the measurements. More explicitly use a smooth chart diffeomorphism with displacement bounded in high fixed norms by that physical increment (a fixed-width normal cutoff suffices). The pulled-back difference solves a uniformly invertible equation with small coefficient differences. Local boundary estimates at fixed order bound the difference in $C^1$ uniformly, and undoing the pullback costs the same order by uniform $C^2$ bounds. The measurement tubes have fixed relative clearance by the cone and are unchanged as subsets of the common fluid. The interior analytic estimate for the derivative field in these tubes and the simplex formula give (B7), with no factor depending on the minimum gap. Equivalently one may allow a fixed power of $r_i^{-1}$ by using local $L^2$ estimates first and absorbing it by the initial choice of $L_0$. The sum of (B7) is less than $a_i/2$ for every $i$ by the geometric growth of $L_j$ and the choice of $h$. The initial auxiliary targets drift by less than half their fixed ball radius by the same physical estimates, continuity of the finite spectral chart, and the summability of the initial smooth norm increments. All estimates hold uniformly over the parameter balls.

For a last step $n$, run the construction on the product of the initial auxiliary ball and the closed balls (B4) through $n$. The final output on this product in each group of coordinates is its chosen parameter plus a continuous error vector of norm less than half that group's radius. Map the product to itself by the negatives of these errors. Brouwer's theorem gives a fixed point, at which the auxiliary targets and all the indicated output groups are exactly zero. In particular the Newton rows are zero and hence the actual readings vanish. Take a diagonal convergent subsequence of parameters as $n\to\infty$, completing unused coordinates by zero. The $i$-th construction depends continuously on the finite parameters through $i$. Uniform summable tails in every smooth norm give a single limiting material with all these equalities, including (R1) in both phases and the whole spectral condition. The bound on diameter, volume difference and nonzero exposed test, and all legality requirements apply to that same limit. No new remote elements were added during the induction.

For each pair-index bound $H$ use the last completed group. The location is comparable to $r_i^{-3}$, and successive locations have ratio bounded above by a constant depending on the fixed $h$. The number of pairs in group $i$ is $L_i/2$. This proves the stated count with exponent $1/(3p_*)$. For a fixed angle the gap of qualifying steps is $2^{m+1}$, still a fixed constant, giving the same exponent. On the other hand $\sum_i L_i r_i^3<\infty$. The number of imposed pairs, though polynomial in $H$, does not give the harmonic weight needed in sector.md.

## The wall estimate

For $|Y|$ comparable to $r_i$ the buried control (B6) is bounded by $C\exp(-c |Y|^{-1/p_*})$. This follows from $L_{i-1}=2^{i-1}L_0$ and $r_i=R_*2^{-p_*(i+1)}$. Its support annuli are disjoint. The exposure term even before the limit satisfies the same bound since $p_*>2$. All Taylor coefficients of these changes at $P$ vanish. The difference of the actual graph from the analytic paraboloid therefore has this bound on a fixed disk. For any $j\ge1$, optimizing $x^{p_* j}e^{-c x}$ for $x>0$ and using $j!\ge(j/e)^j$ gives (B3), after adding the convergent graph's Taylor remainder. Reflection preserves this estimate. For the deliberately visible independent physical obstruction of the present example, (10) fails. The construction has not reduced the exponent to the logarithmic endpoint.

In the comparison that closes the induction, the favorable factor is $h^{-L}$ while one must spend $e^{C L}$ to invert on a calibrated annulus and leave enough for later corrections. The proof takes $h=2^{p_*}$ large **once**, not separately at different stages. It gives no permission to set $h=\sqrt 2$ for the same proof. The quantitative gap does not imply a lower bound against a different geometric design or against all simultaneous solutions.

In this proof (10) means the following estimate in tangent graph coordinates at $P$, with one constant $C>0$, on one fixed disk for all integers $N\ge1$:
$$
 |H(Y)-T_{N-1}H(Y)|\le C^{N+1}\sqrt{N!\,(\log(e+N))^N}\, |Y|^N.     \tag{10}
$$
Here $T_{N-1}$ is the Taylor polynomial at zero through degree $N-1$. Put $r=|Y|$ and $N=\lfloor c/(r^2\log(1/r))\rfloor$. For all sufficiently small $r$, $N\ge c/(2r^2\log(1/r))$ and $\log(e+N)\le3\log(1/r)$. With $N!\le N^N$ the bound is at most $C(C\sqrt{3c})^N$, hence at most $C2^{-N}$ if $c$ is small enough. The convergent paraboloid graph has Taylor tail bounded by $C_0(C_0 r)^N$ on a smaller disk by analyticity. Its jet is identical to this wall's. Thus (10) would force a bound $C'\exp[-c'/(r^2\log(1/r))]$ for their difference. Along the positive meridian $r$ is comparable with $v$ by the immersion and the difference has a lower bound $c_0\exp(-1/\sqrt v)$ by the nonzero normal component proved in receiver.md. This contradicts the forced bound. Only this direct proof of failure of (10) on the constructed body is used here. 
The constants used to select the circle and the initial chart for $D$ belong to the central geometry before the finite prefix calibration. The uniform strict margin there persists under the later small perturbations. The preceding simultaneous construction is for the specified one physical experiment, and this proves the assertion.


Use AGENTS.md to verify the above proof for the statement.