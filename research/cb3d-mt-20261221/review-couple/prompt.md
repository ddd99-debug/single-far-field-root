Run_id: 20261221T050717Z_193990ac2b88. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$

There are fixed $b,D>0$ with the following property. For any finite $N$ and any sequence of finite positive integers $k_n\to\infty$ there is one legal material $A$ and an increasing sequence of powers of two $J_n>N$, $J_n>2k_n$, with disjoint successive blocks $J_n<j\le J_n+k_n$ such that:

* $A,MA$ meet transversely along a single smooth seam through $P$, at a right angle at $P$. The common exterior is connected, $|A\triangle MA|>0$, and the connected room $MA\setminus\bar A$ has a Dirichlet level at one of real multiplicity exactly two in its full space. A fixed open cone contains the scheduled directions in the mirror, with all the samples visible.
* In a wall chart $a=H(u,s)$ with fluid above, $H$ has zero Taylor coefficients through degree three and the entire wall is real analytic off $P$. The pressure $q=\partial_\nu U$ toward the fluid satisfies
$$
       \Re q=u+O(|(u,s)|^3),\qquad \Im q-\Re q=us+O(|(u,s)|^3).
$$
* The **complex** fluid-side jet of $U-U\circ M$ is zero at $P$. For both $v=0,1$ we have $\partial_x U(X_j^v)=0$ exactly, for every $1\le j\le N$ and every index of every one of the blocks. In particular all scheduled directions have infinitely many such successes. The blocks can be chosen with $\sum_n\sum_{j=J_n+1}^{J_n+k_n} j^{-2/3}$ arbitrarily small.
* On a fixed outer arc $P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y)$, $0\le\theta\le\pi/12$, $\Re\partial_x U>1/2$. At an exposed reflected-wall point in $G_A$, $|U|>1/2$. The complete far fields differ.

Prove the two-phase induction and the gains in the indicated parameter norms, with the full old system retained. The theorem does not claim the critical Taylor remainders on $H$, nor divergent critical weight on any ray. The compactness and nondegeneracy assertions during the construction are for a single sequence of blocks with their specified locations, not across changes of $N$ or of their locations.
. Proof:
# theorem thm:coupled-true-jets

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

There are fixed $b,D>0$ with the following property. For any finite $N$ and any sequence of finite positive integers $k_n\to\infty$ there is one legal material $A$ and an increasing sequence of powers of two $J_n>N$, $J_n>2k_n$, with disjoint successive blocks $J_n<j\le J_n+k_n$ such that:

* $A,MA$ meet transversely along a single smooth seam through $P$, at a right angle at $P$. The common exterior is connected, $|A\triangle MA|>0$, and the connected room $MA\setminus\bar A$ has a Dirichlet level at one of real multiplicity exactly two in its full space. A fixed open cone contains the scheduled directions in the mirror, with all the samples visible.
* In a wall chart $a=H(u,s)$ with fluid above, $H$ has zero Taylor coefficients through degree three and the entire wall is real analytic off $P$. The pressure $q=\partial_\nu U$ toward the fluid satisfies
$$
       \Re q=u+O(|(u,s)|^3),\qquad \Im q-\Re q=us+O(|(u,s)|^3).
$$
* The **complex** fluid-side jet of $U-U\circ M$ is zero at $P$. For both $v=0,1$ we have $\partial_x U(X_j^v)=0$ exactly, for every $1\le j\le N$ and every index of every one of the blocks. In particular all scheduled directions have infinitely many such successes. The blocks can be chosen with $\sum_n\sum_{j=J_n+1}^{J_n+k_n} j^{-2/3}$ arbitrarily small.
* On a fixed outer arc $P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y)$, $0\le\theta\le\pi/12$, $\Re\partial_x U>1/2$. At an exposed reflected-wall point in $G_A$, $|U|>1/2$. The complete far fields differ.

Prove the two-phase induction and the gains in the indicated parameter norms, with the full old system retained. The theorem does not claim the critical Taylor remainders on $H$, nor divergent critical weight on any ray. The compactness and nondegeneracy assertions during the construction are for a single sequence of blocks with their specified locations, not across changes of $N$ or of their locations.

## proof
We first supply the necessary physical, analytic and geometric constructions, with the finite marked chart (K8) and independent arc. The last chapter coupled.md specifies the finite prescriptions and proves the new coupled induction. All symbols for fields, radii and indices are local to the chapter. In particular the letter F in coupled.md denotes the real total, distinct from the FF4 column with subscript A. The original radial examples in the sector proof are only preliminaries. The finite shape is kept fixed in size after calibration.

The following sections retain file handles to make the cross-references unambiguous. The coordinate $N$ is distinguished from an integer truncation count by context. A "pair" passes if the product of its two real readings is nonpositive. All substantive scattering and planar estimates used below are included. For orientation, the planar symbol and its rotated real part agree with S. N. Chandler-Wilde and D. P. Hewett, Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens (paper_id and arXiv id 1407.6863, theorem_id 3.1 and 1.7). In the three-dimensional wave-number-one setting the exact multiplier on test densities and the energy bound used here are stated and derived in illumination.md. The differentiated exterior equation and boundary condition are derived in induction.md, compare A. Kirsch, The domain derivative and two applications in inverse scattering theory (paper_id DOI 10.1088/0266-5611/9/1/005, theorem_id 2.1, no arXiv identifier used). Neither supplies the calibration or an extrapolation to an infinite block.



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
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. The relevant finite prescription will be specified in §3 of coupled.md. Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

Take the finitely many plates at sufficiently large **fixed** $L$. The positive-side plates lie strictly on $x>0$ and outside the receiver. Join them to the positive protruding face by a finite smooth embedded tree of thin solid tubes there, avoiding the measurement chart, the three control patches at the initial design, and the opposite solid. For example take one trunk exiting from the positive $x$ pole and branches ending at interior points of the plate faces away from their centers. The ray out from the pole has space to turn before reaching any plate. The complement of finitely many disjoint flat disks in that half-space outside a large ball is path connected by detours around the rims, and the finitely many arcs can be separated by small perturbations. Use new attachment points at distinct regular disks of the trunk or replace branch nodes by small rounded hubs. Smoothly thicken each ellipse and round the joins in shrinking neighborhoods. The thickening can be nested between its closed plate and an arbitrarily small neighborhood, by using a smooth rounded slab that contains the plate and smoothing tube unions outwards. The material then contains the receiver. Each tube attaches two different ball-like pieces along end disks. Iterating along a tree leaves a smooth ball-like material with connected boundary. Reflect this entire construction to get the other solid. At the positive additions the original positive-side ordering is preserved. The common exterior is connected: the initial radial union is ball-like with a Lipschitz edge, and the new disjoint trees attach to it only by disks, so the boundary of the union remains one embedded topological sphere with a collar on each side. Equivalently one can reroute exterior paths around each attached ball-like piece along that part of its outer collar separate from the original wall. Likewise the room acquires connected negative-side appendages through attachments on its outer face. There is no hidden component. Smooth small control motions are realized by ambient diffeomorphisms, translating each plate in its own neighborhood, supported in the positive half-space away from the rim and from the reflected solid, and separately moving the receiver patches. At fixed $L$ these maps may be chosen independent of thickness. They transport the rounded connections too.

We detail the positive-width perturbation, as convergence of isolated incident fields would not imply persistence of a zero. For the true exterior, extend totals by zero in the solid inside a large fixed enclosing sphere. The energy spaces are closed subspaces of $H^1$ of that ball with zero value in the solid, using the outgoing boundary form and incoming forcing on the enclosing sphere. At zero width use zero value in the receiver and zero trace on each open plate. The spaces converge in the following sense. A weak limit of admissible functions has those properties by continuity of the trace on fixed interior pieces of the plates and by the receiver constraint. Conversely any member of the limiting space admits strong approximations vanishing in neighborhoods of the plates, solid and arcs. First truncate real and imaginary parts at large levels. Each finite smooth arc and rim has zero $H^1$ capacity, as one sees by a radial logarithmic cutoff between distances $\epsilon^2$ and $\epsilon$ with squared gradient integral $O(1/|\log\epsilon|)$ along the arc and vanishing cost at the ends. Products of finitely many such cutoffs applied to bounded $H^1$ functions therefore suffice at the rims and connecting tree. Off these sets one can cut off near the flat faces on each side and near the receiver using the zero traces. In a normal interval of length $\delta$, the cost $\delta^{-2}\int_0^\delta |v|^2$ is bounded by the integral of $|\partial_n v|^2$ there by the fundamental theorem of calculus. This tends to zero in the integrated charts. Diagonal approximation proves the claim.

The limiting exterior problem has trivial homogeneous kernel: the outgoing sphere form forces zero exterior as in sector.md, and the complement of the receiver and the disjoint finite disks is connected. The solution from the plate potentials solves this limiting variational equation since it has the zero traces and satisfies the equation off the plates, and the preceding strong approximation suffices for testing. The truncated forms are bounded and coercive modulo compact volume and sphere trace terms uniformly. A failure of uniform invertibility would yield unit vectors with form residual tending to zero on their respective spaces. Test their weak limit against the strong approximations to get a homogeneous limiting solution. Compactness makes the lower-order terms tend to zero, contradicting coercivity. Existence at each scale follows from the same Fredholm argument. Solutions converge strongly: test the equations with the difference of the solutions and a strong recovery sequence for their weak limit, then use the coercive bound and compactness. In particular the compact receiver observations converge with every fixed derivative in the unchanged chart by local boundary regularity.

For the room, extend Dirichlet functions by zero in the enclosing ball. A weak $H^1_0$ limit is supported on the closed original room up to a volume-zero set (finite plates and tubes reduced to arcs). Hence it belongs to the original $H^1_0(Q)$ by the Lipschitz boundary. Every test compactly supported in $Q$ is eventually admissible. The resolvents of $-\Delta+1$ with zero extension therefore converge in operator norm on the fixed ball's $L^2$ space. Indeed any weakly converging bounded sequence of right sides has solutions bounded in $H^1_0$, each subsequential limit is identified by testing on compactly supported functions, and the convergence in $L^2$ is strong. Compactness of the limiting resolvent proves norm convergence by contradiction on arbitrary varying unit inputs. Contour projection at $1/2$ in this resolvent gives exactly two modes in a fixed isolating window, with the rest separated.

Both convergence assertions hold in $C^1$ in the finite controls. Pull the equations back using the width-independent diffeomorphisms just described, reflected when acting on the room, to keep the varying space independent of the controls at each width. The forms and mass weights have bounded continuous derivatives converging with the parameters. For the exterior, along any sequence of parameters tending to a limit, strong convergence of the undifferentiated solutions gives convergence of the differentiated right sides as bounded functionals on the fixed ambient space (differentiate the pulled-back forms and forcing). The same uniform inverse and recovery proof gives strong convergence of the derivatives. The argument on an unchanged chart gives convergence of all needed observation derivatives. For the room, use the shifted coercive forms. Their solutions converge also strongly in $H^1_0$ by the energy identity even for weakly converging bounded $L^2$ inputs. Thus form-derivative times solution converges in the dual. The extra differentiated mass term on the input converges in the dual by compactness of the $L^2$ to $H^{-1}$ inclusion. This proves the corresponding operator norm convergence for the resolvent derivatives, hence $C^1$ convergence of the spectral matrices by the fixed contour and mass-normalized frames. Equivalently use the matrix of the inverse shifted operator in those frames with target $\tfrac12 I$, inverting its two-dimensional restriction to recover the energy matrix. The compact parameter sequence arguments give uniform convergence on small closed boxes. These assertions require no variational claim that the original room's fields converge to the *physical* solution there.

It follows by finite-dimensional persistence in illumination.md that the spectral and field conditions can be imposed together at a fixed positive width. Subsequent small smooth changes of the whole material retain a regular finite calibration by the same argument. The mirror of a point of the cap around a plate center belongs to the own exterior and lies on the reflected wall exposed to the common exterior. At the chosen large $L$ above, before thickening, the total has modulus greater than $3/4$ at such a reflected center, uniformly on the control box. The positive-thickness value at a corresponding exposed reflected wall point stays greater than $2/3$ for small thickness by uniform interior convergence and the clearance at the center on this side. Thus the finite system passes (R1) and the spectral test simultaneously, and a separate full-wall test fails.


Use here a fixed smooth parametrization by the sphere agreeing with the original radial map in a collar of the rim. The tree of additions replaces a disk by a smooth disk. A prescribed collar parametrization can be extended over a disk by interpolating increasing angular lifts to a rotation on a smaller concentric circle. Transport this same parametrization by the control diffeomorphisms.

**induction.md**

## The actual shape derivative and its scale

On a smooth wall with $\nu$ pointing toward the fluid, a real displacement field $\mathcal X$ induces speed $h=\mathcal X\cdot\nu$. For fixed fluid points the Eulerian derivative $V_h$ of the total is outgoing, solves the homogeneous equation and has whole-wall trace $-h q$. This follows by differentiating the pulled-back variational problem of sector.md, undoing the pullback at fixed interior points, and differentiating the zero trace. There is no incident derivative. In a height chart $N=H(u,s)$ a vertical variation $\delta H$ has $h=\delta H/\sqrt{1+|\nabla H|^2}$, and $dS$ cancels this denominator. Let $G(X,Y)$ be the outgoing zero-wall Green function with $-(\Delta_Y+1)G=\delta_X$, constructed by correcting the free kernel. The outgoing boundary term at infinity cancels in bilinear Green's formula; the outward normal of the fluid along the wall is $-\nu$. Thus
$$
 DL_X[\mathcal X]=-\Re\int_{\partial A} h(Y)q(Y)
                  \partial_{X_x}\partial_{\nu_Y}G(X,Y)\,dS_Y.          \tag{D1}
$$

**edge-exact.md**

## 1. True Green function and fixed-order estimates

Take $G$ satisfying $-(\Delta+K^2)G(\cdot,Y)=\delta_Y$, zero wall value and outgoing radiation. One can solve on a large truncated exterior with the exact outgoing spherical boundary operator. Its spherical harmonic multipliers at radius $R_*$ are $K(h_l^{(1)})'(KR_*)/h_l^{(1)}(KR_*)=-(l+1)/R_*+O(1)$. Indeed the outgoing radial solution is proportional to
$$
      \frac{e^{it}}{t}\sum_{j=0}^l
            \frac{i^j(l+j)!}{j!(l-j)!(2t)^j}
$$
by substitution. Dividing the sum by its last term gives coefficients of $(-it)^m/m!$ equal to $\prod_{j=0}^{m-1} 2(l-j)/(2l-j)$ for $m\le l$. They are at most one and tend to one at fixed $m$, giving convergence to $e^{-it}$ with first derivatives on compact intervals. The Wronskian with the conjugate rules out a positive real zero. Thus the form for $-\Delta-K^2$ on $H^1$ with zero inner trace is coercive plus compact, using the positive multiplier $(l+1)/R_*$ in the coercive part and compactness of the volume and trace embeddings into $L^2$. Its kernel is zero by outgoing flux and interior continuation. This gives the inverse bound for loads in the dual space. Inhomogeneous wall data use a lift. Green's function is obtained by correcting the free kernel, and $G(X,Y)=G(Y,X)$ by bilinear Green identity with cancellation of the outgoing flux at infinity.

The inverse bounds persist under small $C^1$ changes by pullback fixed near the outer sphere and the inverse perturbation series. Local fixed-order derivative bounds up to homogeneous walls on smaller charts follow from local $L^2$ bounds and fixed finite smooth chart bounds. In detail, flatten the wall, apply the energy estimate with a cutoff, then tangential difference quotients with the zero trace condition. The gradient of each quotient on a smaller patch is bounded by its $L^2$ norm and the previous energies times coefficient derivative bounds, by testing with the cutoff square times the quotient. The equation recovers the second normal derivative. Iteration and Sobolev embedding give the assertion at any fixed order with a finite increase in required smoothness. Smooth data can first be lifted with a vertical cutoff. For the actual total the forcing at the outer sphere is prescribed by the incident field. These estimates give in particular a uniform $C^2$ bound on that total. Pullbacks also give differentiability in finite smooth shape parameters by differentiating the form and its inverse.

Use scaled coordinates $X=(a,y)$ without changing the directions of the frame, $g(y)=H(ry)/r$, and $G_r(X,Y)=rG(P+rX,P+rY)$ in this frame. The scaled wave number is $Kr$. On fixed bounded **separated** sets in the scaled chart $G_r$ has uniform local $L^\infty$ bounds up to the wall. Indeed a scaled $L^2$ source of norm one in a bounded set corresponds to a physical load $r^{-2}f((\cdot-P)/r)$ of $L^{6/5}$ norm $O(r^{1/2})$. The inverse and Sobolev embedding give bounded scaled $L^6$ norm and Dirichlet energy for the solution. Local homogeneous estimates at separated targets give bounded evaluation. By duality this bounds the kernel in $L^2$ in the load variable. Use the homogeneous equation also in that variable by reciprocity to get pointwise bounds on smaller separated charts. The same argument with fixed physical separations controls kernels and their first derivatives at an enclosing sphere with an inner pole near $P$.




**kelvin.md finite geometry**

## 4. Finite regular family and geometric coordinates

Use the central material of receiver.md with the three spectral controls **prior to the plates**. Its parametrization on the sphere with coordinates $(v,w,z_0)$ equals $b(v,w,z_0)/(1-v)$ near the seam $v=0$. We now change its circle to a smooth seam tangent to a line to all orders at just the marked point. Its first-order coordinates at the north pole are $Y^\circ=(\sqrt2 b v,bw)$. For a small $\tau>0$ put $d(z_0)=e^{-\tau/(1-z_0)}$, $f(1)=1$, $f'=d$, and take
$$
 A_*=\sqrt{z_0^2+w^2d^2+v^2d},\qquad
 X_*=b\big(v,\ w+v w d/A_*,\ f(z_0)+v z_0/A_*\big).               \tag{K8}
$$
Extend $d$ by zero at one. These functions are smooth on the sphere and analytic off its north pole. At $v=0$ the planar curve $(w,f(z_0))$ has nonzero tangent $(z_0,-w d)$, and its in-plane transverse velocity under $\partial_v$ before scaling by $b$ is the perpendicular unit vector $(w d,z_0)/A_*$. The $x$ velocity before scaling is one. This proves orthogonality of the mirror crossing. Near the north pole $X_*$ differs from the affine parametrization $P+(0,Y^\circ)$ in the $(a,Y)$ frame by terms bounded with every fixed number of derivatives by $C_j e^{-c_j/|Y^\circ|^2}$.

In a small collar $|v|<\epsilon$ interpolate from the old surface to $X_*$ by a smooth cutoff equal to one on its middle half. At $\tau=0$ use $d=1$, $f(z_0)=z_0$; this interpolation costs $O(\epsilon)$ in $C^1$ by first-order agreement on the seam. For $\tau\downarrow0$ one has $C^1$ convergence on the fixed collar. Indeed with $\rho_0=\sqrt{v^2+w^2}$ near the pole, $d,\rho_0\nabla d$ are bounded uniformly, and derivatives of $vwd,w^2d^2+v^2d$ cost $O(\rho_0)$ there, as does $\nabla f(z_0)$. Elsewhere convergence is smooth. The perturbed central pair is therefore still embedded and ordered, with connected common exterior and connected room by transverse stability. For precision, one may identify the two nearby domains by near-identity maps: in a collar of the rim take the two original defining heights and the angular coordinate along the rim as coordinates. Sending those heights to the corresponding new ones with the same angular coordinate identifies both sheets by a $C^1$-small map by the inverse function theorem and $C^1$ proximity of the graph defining functions. Off a smaller collar the faces are separated. Extend the correspondence there by a single graph map, interpolating its tangential reparametrization and normal coordinate displacement with the collar map in flattened boundary coordinates. The resulting $C^1$-small change suffices for the pulled-back energy forms and the original three parameter derivatives supported away from the collar. Thus the double level and controls persist by finite recalibration. The tangent at $P$ is unchanged, and the rays have a common cone. Fix $D$ for a new schedule in that chart.


Use the finite illumination and positive-width construction on this receiver, with the finite pressure prescription, endpoints and arc specified below. Make the finite calibration at a regular point, then the following analytic approximation and recalibration.

Here the smooth finite family agrees with $X_*$ in a collar of the seam in the transported sphere coordinates. Approximate its difference from $X_*$ divided by $v^2d(z_0)$, extended by zero in that collar, by finite spherical polynomials with smooth control coefficients. Multiply back and add $X_*$. After arbitrary finite smooth accuracy including first parameter derivatives, recalibrate all the finite rows at this regular perturbation. Denote the result by $X_0$. It is analytic except possibly at $P$, with the same seam and right angle. The local difference from the affine chart has Gaussian flat bounds with each fixed number of derivatives.


**arbitrary.md finite arc addition**

In addition to the complex prefix readings, take
$$
 \mathcal C=\{P+(D+1)^{-1}(\cos\theta\,e_z+\sin\theta\,e_y):
                                         0\le\theta\le\pi/12\}.
$$
It is disjoint from the prefix, contained in the common visible chart, and at positive distance from the central wall and from its reflection. At the finite start we can ensure $\Re\partial_x U>3/4$ throughout $\mathcal C$ while keeping all the finite equations. Here are the details of the small addition to illumination.md.

For a fixed receiver, append to the finite complex pressure and point coordinates the entire restriction of $\partial_x U$ to $\mathcal C$, in the uniform norm. The span of the plane responses from the available open cap is dense in this product. In the annihilator proof of illumination.md an extra term is a finite complex measure on the arc applied to $\partial_x U$. The corresponding field is the integral of the source $x$ derivative of the Dirichlet Green function against this measure. It is locally integrable near the arc, since the free derivative singularity has order two in dimension three and the correcting term is smooth there. It gives the corresponding far-field pairing by the same Green identity. Rellich and continuation force the combined auxiliary field to vanish off the finite points and arc: removing a finite smooth compact arc and finitely many points leaves the connected three-dimensional exterior connected, by small polygonal detours or general position of paths. The point derivatives are therefore zero as in illumination.md. In a neighborhood of the arc the combined function is locally integrable and zero almost everywhere. Applying the operator distributionally implies the measure paired with $\partial_x$ is the zero distribution. Tests of the form $x f(y,z)$ times a cutoff, with $f$ arbitrary near the arc, give the zero measure. The wall part vanishes by the original argument. This proves the claimed density by separation.

Approximate the desired vector, including constant one on the arc, after subtracting the direct response. Correct the finite coordinates exactly by a previously chosen finite basis whose map into continuous arc functions is bounded. The further coefficient splitting, insertion of cancelling pairs for the finite derivative rank, and perturbation to generic positions use only finitely many directions. The response on the arc changes by arbitrarily little by continuity. In the plate limit and then in the positive-width construction, convergence on a fixed neighborhood of the arc controls the restriction uniformly. Thus retain the arc margin in the whole small finite calibration box. The independent failed reflected-wall test of receiver.md is also retained. The infinite small correction will leave $\Re\partial_x U>1/2$ on the arc. Here one may initially make the finite approximation error less than $1/16$.


**coupled.md**

# A coupled inverse for the two phases of the actual exterior total

We use one real graph displacement to control two consecutive, differently normalized degrees of the two phases. There are two essential issues. The allowable wall jets may change, and the value of the displacement on the tangent plane cannot be replaced by an independent complex function. The one lost row at each step is accounted for on the **actual curved wall**.

## 1. The variables and the one dependent row

Write
$$
             F=\Re U,\qquad G=\Im U-\Re U,\qquad
             j_B(t,s)=(\partial_x B)(0,t,s)
$$
for $B=F,G$, using coordinates $(x,t,s)$ centered at $P$ on the right. In $(a,u,s)$, $M$ interchanges $a,u$. An order denotes total degree, and brackets $[\,]_i$ denote the homogeneous Taylor component of order $i$, with factorials. Taylor identities at $P$ use fluid-side derivatives. Equivalently one may use any smooth extension through a wall to compute the jet. For $B$ satisfying Helmholtz, $[j_B]_i=0$ for $0\le i\le m-1$ is equivalent to invariance of the full jet of $B$ through order $m$ under interchange. In fact $B-B\circ M$ has zero value on the mirror formally and first derivative $2j_B$, so all further derivatives follow by the equation. At each homogeneous degree $n$, the antisymmetric part of a harmonic polynomial in three variables has dimension $n$, via its arbitrary first normal derivative of degree $n-1$ on that plane. The inverse is the finite odd Cauchy series.

Use the graph $a=H(u,s)$ with $H(0)=0$, $dH(0)=0$. In the proof our real and second-phase fields start with $au$ and $aus$ respectively. Throughout the induction $n\ge n_0$, where we can and do take a fixed $n_0\ge8$. Suppose that
$$
               j_F=O_{n-1},\qquad j_G=O_n,                       \tag{D20}
$$
where $O_k$ means vanishing in degrees $<k$. The next independent targets are
$$
 [j_F]_{n-1}=0,\qquad [j_G]_n=0\ \text{except for the coefficient of }t s^{n-1}.
                                                                  \tag{D21}
$$
When these targets hold the omitted coefficient is zero as well. We prove this without imposing any symmetry on the geometry beyond its marked tangent and the mirror operation.

The seam has $u=a=\zeta(s)=H(\zeta(s),s)$, where $\zeta=O_2$, its mirror coordinate $t=\sqrt2\zeta(s)$. At the seam let $p=H_u$, $w=H_s=(1-p)\zeta'$, $Q=B_a$ evaluated there. Differentiating the trace gives
$$
 j_B(\sqrt2\zeta(s),s)=-(1+p)Q/\sqrt2.
$$
After (D21), $Q_F=O_n$, $Q_G=O_{n+1}$, including the latter estimate because the only permitted degree-$n$ term has a factor $t$. Also
$$
 \begin{split}
 B_{uu}&=-2p B_{au}-p^2 B_{aa}-H_{uu}Q,\qquad
 B_{ss}=-2w B_{as}-w^2 B_{aa}-H_{ss}Q,\\
 B_{as}&=Q'-\zeta'(B_{aa}+B_{au}),\qquad
 B_{aa}+B_{uu}+B_{ss}=0 .
 \end{split}                                                     \tag{D22}
$$
Consequently
$$
 (1-p^2-w^2+2w\zeta')B_{aa}
       =(2p-2w\zeta')B_{au}+(H_{uu}+H_{ss})Q+2wQ'.
$$
Dividing by the unit on the left and substituting into $(B_{uu}-B_{aa})/2=\partial_t j_B$ shows that on the seam
$$
             \partial_t j_B=C(s)B_{au}+O_k
                  \quad\text{if }Q=O_k ,
$$
where the same $C(s)$ works for both fields since $w=O_1$. For $F$, $F_{au}(0)=1$ and $\partial_t j_F=O_{n-1}$ there, so $C=O_{n-1}$. For $G$, $G_{au}(0)=0$, so $\partial_t j_G=O_n$ there. But its degree $n-1$ coefficient on the seam is the omitted coefficient, proving the assertion. This calculation applies only after the retained equations are exact. It does not require differentiating a projected equation on an unknown parametrization.

## 2. Exact rank of the joint blow-up

Use the upper half-space $a>0$ and let $h$ be a real smooth rapidly decreasing profile on $(u,s)$ vanishing through degree $n-2$ at zero. Put $f(u,s)=-u h(u,s)$ and
$$
 \begin{split}
 T(a,u,s)&=-\frac1{2\pi}\int_{\mathbb R^2}
         \frac{f(y_1,y_2)}{\sqrt{a^2+(u-y_1)^2+(s-y_2)^2}}\,dy,\\
       F_h&=T_a,\qquad G_h=sT_a-aT_s.                            \tag{D23}
 \end{split}
$$
These are the two harmonic Poisson extensions of $f,s f$, by differentiation of the kernel. The Neumann potential $T$ is smooth up to the plane: in tangential Fourier variables its multiplier is $-|\xi|^{-1}e^{-a|\xi|}$ acting on $\widehat f$, as follows by integrating the Poisson multiplier from infinity. This is locally integrable in two dimensions, and all jets depend continuously on Schwartz data. All coordinates in this section are scaled, and the Helmholtz-to-harmonic limit will be proved in §4.

The polynomials $T_{n+1}=[T]_{n+1}$ obtained this way are exactly all harmonic homogeneous polynomials of degree $n+1$ satisfying
$$
               \partial_a T_{n+1}(0,0,s)=0.                       \tag{D24}
$$
Indeed any degree-$n$ prescribed normal derivative divisible by $u$ is obtained by choosing $[h]_{n-1}$. The remaining freedom is the value of $T_{n+1}$ on $a=0$, an arbitrary homogeneous polynomial of degree $n+1$. It is supplied by profiles supported in any disk of $1<|y|<2$, $y_1<-1/2$. To see this, the order-$n+1$ derivatives of $|y|^{-1}$ are linearly independent there. In the basis $(\partial_{y_1}+i\partial_{y_2})^j(\partial_{y_1}-i\partial_{y_2})^{n+1-j}$ they have distinct angular characters with nonzero coefficients, as is seen on $(z\bar z)^{-1/2}$, $z=y_1+i y_2$. The common multiplier $y_1$ does not affect this conclusion. Harmonic Cauchy extension gives the assertion, including dimension $2n+2$ in (D24).

The linear map from (D24) to (D21) using $F_h,G_h$ has rank $2n$. For this purpose, the omitted coefficient of $j_{G_h}$ equals the corresponding coefficient of $s j_{F_h}$ independently of (D21). Indeed, in the expression for $\partial_t\partial_x=(\partial_u^2-\partial_a^2)/2$ at $a=u=0$, the extra term from $-a(T_{n+1})_s$ is $(T_{n+1})_{as}(0,0,s)=0$. If all retained rows vanish, $(T_{n+1})_a$ and $a(T_{n+1})_s$ are thus symmetric. For the second assertion, apply harmonic Cauchy uniqueness first to the two harmonic polynomials $F_{h,n},G_{h,n+1}$ and then subtract $s F_{h,n}$. Hence
$$
                (T_{n+1})_s=u Z,\qquad Z(a,u,s)=Z(u,a,s)
$$
with $Z$ homogeneous of degree $n-1$. Both $uZ$ and $aZ$ are harmonic. Subtraction of their Laplacian equations after multiplication by $a,u$ gives $a Z_u-u Z_a=0$. Thus $Z$ is a polynomial in $a^2+u^2$ and $s$. For $R=\sqrt{a^2+u^2}$ its equation is
$$
                  Z_{RR}+3R^{-1}Z_R+Z_{ss}=0.
$$
The coefficients of successive even powers of $R$ are determined by the term at $R=0$, a multiple of $s^{n-1}$. This gives at most one dimension. When $(T_{n+1})_s=0$, the derivative in $a$ is an injective map on the resulting two-dimensional space of planar homogeneous harmonics of degree $n+1$, since $u^{n+1}$ is not harmonic. Its symmetric image has dimension at most one by the ordinary angular sine and cosine basis. The kernel therefore has dimension at most two, proving the rank claim by the output count. In particular using annuli **only**, which would suppress the first set of boundary data, would miss rows for $n>2$.

We will append to these rows arbitrary finite lists of mirror readings with length derivatives at distinct rays, all at scaled length one. Use both $j_{F_h}$ and $j_{G_h}$, subtracting their Taylor polynomials through degrees $n-2$ and $n-1$, respectively, at zero before taking readings. On each ray include all length derivatives from zero through any prescribed finite index. They remain independent together with (D21).

Here are details. On the profile disk in the preceding argument the kernels from jets at zero are derivatives of the Newton kernel at the origin or zero. For an observation of scaled length $\ell$ and direction angle $\lambda$ the denominator has quadratic
$$
      Q=a^2+(u-y_1)^2+(s-y_2)^2,\quad
    a=u=\ell\cos\lambda/\sqrt2,\qquad s=\ell\sin\lambda .
$$
At $\ell=1$ these are distinct irreducible complex conics with no component on $y_1^2+y_2^2=0$. Indeed after translation the constant term is nonzero and their homogenized matrices are nonsingular. Before subtraction and after removing the profile multiplier the two kernels are $\partial_x\partial_a Q^{-1/2}$ and $y_2\partial_x\partial_a Q^{-1/2}$ up to the same nonzero factor. Here $\partial_x$ is taken before restricting to $x=0$. After $d$ length derivatives their leading numerators at $Q^{-5/2-d}$ are proportional on the conic to
$$
            a\, y_1(\partial_\ell Q)^d \,(1,\ y_2).
$$
Indeed $\partial_x Q=-\sqrt2 y_1$ at the observation. Thus no nonzero combination of these two leading numerators vanishes identically there. A relation on the disk would continue along complex paths to a generic point of any selected conic, avoiding all other singularities. Such paths exist off a finite union of complex algebraic curves, for instance by using generic complex lines and detours around finitely many intersections. Approaching transversely and descending from the highest order eliminates both coefficients at every order, including in the presence of the subtracted Taylor terms. The joint rank just proved handles the remaining relation.

We may use profiles of the form $h(y)=e^{-|y|^2}p(y)$ with $p$ a real polynomial vanishing through degree $n-2$. Indeed polynomials times this Gaussian are dense in Schwartz space. For detail, the scaled Hermite basis diagonalizes $-\Delta+4|y|^2$ by the raising and lowering formulas, with eigenvalues $4(|j|+1)$ in two dimensions. Completeness follows since an $L^2$ function orthogonal to all polynomial Gaussians has zero entire Fourier transform after Gaussian multiplication by the vanishing of every Taylor coefficient. Iterating the oscillator on a Schwartz function gives faster than power decay of the Hermite coefficients by integration by parts. Multiplication by coordinates and differentiation change indices by one with coefficients $O(\sqrt{1+|j|})$ by the same formulas. This gives convergence in every weighted derivative $L^2$ norm and hence every Schwartz seminorm by Sobolev embedding. Subtract the small finite Taylor error times a Gaussian, correcting the polynomial by the Taylor jet of $e^{|y|^2}$, to retain the exact vanishing. The maps proved onto are continuous in this topology. We therefore fix a finite square invertible list of these profiles for the specified new rows.

## 3. A finite legal start and the new chart

Take the finite base just given using (K8), i.e. the central body and thickened plates with pressure coordinates and spectral controls, including the outer arc modification. In the two-phase induction there is no infinite correction with a fixed flat graph jet. The following specifies exactly which finite coordinates are needed.

* Prescribe the pressure of $F$ through degree $n_0-2$ and of $G$ through degree $n_0-1$ in the $(u,s)$ chart to those of the symmetric regular Helmholtz solutions with leading harmonics $au$ and $aus$, zero on $a=0$. In each case multiply the leading harmonic by a radial power series in $a^2+u^2+s^2$ with constant one, using the equation recursively. The denominators for degree $l$ harmonic and radial power $j\ge1$ are $2j(2l+2j+1)$ by differentiation, so the series converge. The wall at the start has plane jet. Graph coordinates, zero trace and pressure determine the jet through one order above the pressure by solving for the second normal derivative and differentiating the equation. Thus (D20) holds at $n=n_0$.
* Use both endpoint readings for the finite prefix (both real coordinates), the full symmetric spectral matrix and the independent reflected check. The arc construction uses every distinct prefix point in the finite list. Including both points costs just a larger finite list in the independence proof, since they are disjoint from each other and the arc. The two pressure sets are obtained by an invertible real linear change on complex coefficients followed by a projection. Retain the strict margins $>1/2$ on the arc and for the modulus on the independent wall test.

These coordinates have a regular exact solution by the supplied finite construction. After the analytic approximation off $P$ and finite recalibration as there, an entire family near this solution has fixed marked point, tangent and Gaussian flat agreement of the parametrization at $P$ with the affine one from (K8). Fix the positive length parameters and all widths now. No new external control device will be needed.

Suppose at stage $n$ all these equations and (D21) for prior stages and all previous endpoint blocks hold at a regular zero. The physical conclusions in (D20) then follow by §1, provided the initial pressure specifications still determine the claimed starting field jets, which we check. All changes from the finite start have height of order at least $n_0-1$. When the pressure conditions are imposed, changing to that graph from the planar jet affects the trace of a field beginning with $au$ only from order $n_0$ onward, and with $aus$ only from order $n_0+1$. This follows by substitution and the factors of orders one and two in their first derivatives. The conormal data change from orders at least $n_0-1$ and $n_0$, respectively, by the same calculation with one derivative lost. Equivalently compare the specified regular solutions restricted to the actual graph with the prescribed Cauchy data and use the graph recurrence. This verifies the initial statement through the needed degrees at every subsequent exact stage, including the leading terms.

In transported sphere coordinates $(v,w,z_0)$ near the north pole as in (K8), let $Y^\circ=(\sqrt2 b v,bw)$. Use the following additive displacement of the sphere parametrization, with $\mathbf e_a$ the fixed physical direction of increasing $a$:
$$
   r^{n-1} h(Y^\circ/r)\exp[-(1-z_0)^2/r^2]\,\mathbf e_a ,
   \qquad h=\sum_i d_i h_i .                                    \tag{D25}
$$
The profiles are from §2. They make this formula global and analytic on the parameter sphere. The height and every parameter derivative have physical $C^j$ norm at most $C_j r^{n-1-j}$ on bounded parameter balls, for each fixed $j$, and vanish through order $n-2$ at $P$. In the local physical tangent coordinates the leading scaled height tends to $h(y)$, $Y=r y$, smoothly on compact sets because the parametrization derivative is fixed there. Everywhere away from $P$ all fixed derivatives are smaller than every power of $r$. In a fixed small chart, scaled derivatives of every fixed order have a Gaussian bound times a fixed polynomial in $|y|$, since the two tangential coordinates are uniformly comparable to $Y^\circ$, and $1-z_0=O(|Y^\circ|^2)$. These estimates include fixed old family derivatives: the old local tangent projection has identical value and differential at the pole. We use no cutoff creating a flat open part on the actual wall.

In the old finite family take as parameters the old residuals themselves (real coordinates) by an invertible minor. Use the following scales **before** adding (D25), with independent bounded coordinates called $c$:
$$
 \begin{array}{c|c}
 \text{old residual} &\text{scale multiplying the coordinate}\\ \hline
 q_F(P)&r^{n-1}\\
 q_G(P)&r^n\\
 [q_G]_1 & r^{n-1}\\
 \text{all others}&r .
 \end{array}                                                       \tag{D26}
$$
Here $q_B=\partial_\nu B$, $B=F,G$, and all pressure coefficients use the physical chart. The old fields at $P+r X$ divided by $r^2$ for $F$, by $r^3$ for $G$, converge smoothly in scaled coordinates on compact sets up to the wall to $au$, $aus$. This holds with two bounded-parameter derivatives, the limiting polynomials being constant in those parameters. Indeed the value and first pressure scales for $G$ eliminate the lower-order terms after division by $r^3$, the value scale does the same for $F$, and the old smooth finite family controls the remainders. The old graph divided by $r$ in the scaled coordinates tends to the plane.

## 4. The two physical scales, including the radiation coupling

We prove that the leading scaled changes in $F$ and $G$, divided respectively by $r^n$ and $r^{n+1}$, are (D23). At the moving wall a change in a jet is always taken in **physical** coordinates at the fixed point $P$. All convergences in this section hold with up to two derivatives in the bounded $(c,d)$ sets. In particular no reality assumption on the outgoing resolvent is used.

Pull the new problem back by a diffeomorphism equal near the pole to vertical translation by the actual added height times a cutoff in the normal graph coordinate $(a-H(Y))/r$ on the old domain, equal to one at the wall. Off the chart use a smooth collar extension with the same scale, interpolating in a fixed overlap. There the displacement with all fixed derivatives is smaller than every power of $r$. Write the truncated sesquilinear operator of the old problem as $\mathscr A$, with exact outgoing operator, and the change as $\mathscr B$. It is a **real** volume form supported in the collar; the forcing on the outer sphere is unchanged. Its norm from energy space to its dual is $O(r^{n-2})$. More precisely the coefficient changes have scaled smooth bounds $O(r^{n-2})$ with rapidly decreasing tails as in (D25), since one derivative of the displacement is involved. We use energy space $H^1$ with zero inner trace on the fixed truncation, with the old family identified smoothly for parameter differentiation. Local charts can use $Y$ and the signed vertical displacement from the old graph, so rescaling and parameter differentiation preserve these bounds. The old family, including parameters varying old jets, has fixed tangent at $P$ and uniformly bounded fixed-order derivatives before the new motion.

Let $D$ temporarily denote the change of the pulled-back complex field. It satisfies
$$
 D=-\mathscr A^{-1}\mathscr B U_{\rm old}
             -\mathscr A^{-1}\mathscr B D .
$$
The energy dual bounds for $\mathscr B F_{\rm old}$ and $\mathscr B G_{\rm old}$ are $O(r^{n+1/2})$ and $O(r^{n+3/2})$. Indeed the gradients have sizes $O(r)$ and $O(r^2)$ times fixed polynomials in the scaled position on the support, by (D26) and Taylor estimates, and the volume gives $r^{3/2}$ in the norm. The undifferentiated terms are smaller. Gaussian decay allows this argument on the entire chart. The energy estimate and small form perturbation give $\|D\|_{H^1}=O(r^{n+1/2})$, so the second term is $O(r^{2n-3/2})$ in that norm. The same estimates after differentiation follow by the product rule and smooth bounded inverse derivatives of the old family.

For either real input $B=F_{\rm old},G_{\rm old}$ let $D_B=-\mathscr A^{-1}\mathscr B B$. Then
$$
           D=(1+i)D_{F_{\rm old}}+iD_{G_{\rm old}}
                      +O_{H^1}(r^{2n-3/2}).
$$
The imaginary part of each $D_B$ solves a **homogeneous** equation throughout the old local graph chart with zero wall trace, since its volume load is real. Its $C^j$ norm on a smaller fixed chart is bounded by $C_j$ times its energy bound by the local boundary estimates. For parameter derivatives use the flattened equation and differentiate it; extra sources there involve only bounded smooth coefficients and already estimated derivatives of the imaginary part, with the same size. Thus the leakage of $D_{F_{\rm old}}$ into the pulled-back second phase is $2\Im D_{F_{\rm old}}$, of size $O(r^{n+3/2})$ in every fixed scaled smooth norm near $P$ by the zero trace and the factor $r$ gained by any scaled derivative. It is negligible even after division by $r^{n+1}$. The other leakage from the imaginary part of $D_{G_{\rm old}}$ is smaller. This use of the old outgoing inverse takes place **before** estimating the higher-order remainder. A common bound at the first scale would not justify the second one.

Here are details on passage to smooth limits. The energy bound $O(r^{n+1/2})$ gives bounded scaled $L^6$ and gradient $L^2$ for $D/r^n$ by extension through the zero wall and Sobolev embedding; use a fixed outer extension or cutoff. The equation with coefficients of the new pulled-back problem has right side $-\mathscr B U_{\rm old}$, bounded in all local scaled smooth norms after the same normalization and scaling the differential equation by $r^2$. This follows from (D25),(D26) in divergence form. Scaled local estimates with zero trace give uniform bounds of each order on smaller compact sets. For the remainder $-\mathscr A^{-1}\mathscr B D$, the energy estimate just given for the remainder gives scaled $L^6$ and gradient size $O(r^{n-3})$ after division by $r^{n+1}$. Its equation has smooth scaled load of that same order by the bound on $D/r^n$ and the additional factor $r^{n-2}$ in $\mathscr B$. Hence the remainder tends smoothly to zero there. Each of the two linear terms separately has scaled smooth bounds at its own scale by exactly the energy and local estimates with its own load. These estimates hold for fixed parameter derivatives as well, by differentiating the pulled-back equations and proceeding in order, including one more parameter derivative for compactness. They also hold for any fixed larger scaled compact set, with constants depending on the set and the stage.

Take subsequential limits of the respective scaled pulled-back changes. Their $L^6$ norms and gradient energies are finite on the full half-space, by the scaled estimates for the real linear terms at their own scales and local disappearance of the leakages and remainder. Subtract from each limit the derivative of its leading polynomial ($au$ or $aus$) along the limiting scaled vector field of the displacement, namely the vertical field $h(u,s)$ times the collar cutoff. This gives the limits of Eulerian changes at interior points by Taylor expansion of the inverse diffeomorphism, since the scaled coordinate displacement is $r^{n-2}$ times that vector field and the scaled old fields are of orders $r^2,r^3$. The adjusted limits are harmonic by the fixed-point equations in the interior, including after taking the parameter derivatives, and have the respective traces $-u h$ and $-us h$. They still have finite gradient energy and $L^6$ norm. The unique such harmonic solutions are (D23): Poisson extensions of Schwartz data have these bounds by the Fourier formula and decay, and the difference extends oddly to a harmonic $L^6$ function on the whole space. This proves convergence without subsequences, also for the differentiated limits by the same argument (or parameter compactness).

At $P$ the change in the Cartesian jet through each fixed order after scaling has precisely the same adjusted limit. Indeed in the scaled charts, compose the old term with the inverse map, whose first variation is minus the scaled vector field at order $r^{n-2}$, and compose the scaled pulled-back change itself with a map tending smoothly to the identity. This chain rule at the fixed boundary point uses only one-sided jets. The same change formula at positive length near one holds with arbitrary fixed length derivatives. Consequently
$$
 \begin{array}{ll}
 \Delta [F]_j=r^{n-j}([F_h]_j+o(1)),&
 \Delta [G]_j=r^{n+1-j}([G_h]_j+o(1)).                       \tag{D27}
 \end{array}
$$
The differences compare members with and without the motion (D25) at the **same** old parameters. In particular the pressure value and linear coefficient changes have the corresponding derivative scalings (one less power, or two less), since the tangent and second wall derivatives at $P$ do not change in this motion. The leading scaled linear pressure changes come from the normal derivative of (D23); any curvature term multiplying a value change carries one extra power of $r$.

At every fixed old interior observation the change with derivatives is $O(r^{n+1/2})$ by the original energy bound and fixed interior estimates. Also the three spectral entries change by $O(r^{n-2})$. In using this last assertion a fixed choice of coordinates on the room suffices: near the seam identify the two defining heights and seam coordinate by the transverse chart, off it use graph charts as in the finite construction. These changes are $O(r^{n-2})$ in $C^1$, hence form small. For clarity regarding derivatives, use a fixed reference embedding near the current finite solution, take the two defining heights, and solve for the two transverse coordinates at fixed reference seam parameter. The functions being inverted change by $O(r^{n-1})$ with first derivatives $O(r^{n-2})$ and with each further spatial derivative costing $r^{-1}$. In coordinates pulled back by the old family the bounds persist on parameter differentiation: old displacements and their derivatives vanish at $P$, and are bounded by $C|X-P|$ there, absorbing each such loss under the Gaussian bound. The new implicit correction and its derivatives cost at most $O(r^{n-1})$ in value and $O(r^{n-2})$ in first spatial derivative, by implicit differentiation. One may interpolate with the outer chart on a fixed overlap where all changes are smaller than every power. In these coordinates use a fixed contour, project a fixed reference basis and evaluate the matrix of the energy form minus the mass form on its projections, as in the finite argument. The resolvent identity and product rule give the asserted bounds with parameter derivatives. The spectral chart can be kept the same throughout the construction by using small neighborhoods of the initial embedding and the same projected vectors. There is no assumption about following two selected eigenvalues through a multiple crossing.

## 5. Exact old equations, clustered endpoints and costs

Use the pressure and field changes in (D27) for the old rows and divide their residuals by the respective scales in (D26). All these old equations take the form
$$
                   c+B d+o(1)                                    \tag{D28}
$$
in $C^2$ on bounded sets, with a fixed real matrix $B$ at this step. The smallest powers at old mirror rows are $r$ from $[j_F]_{n-2}$ and $[j_G]_{n-1}$. For the initial pressures the largest fitted indices are $n_0-2,n_0-1$, and the exceptional scales for the low pressures are exactly those of (D27). Old endpoints and the spectral equations use the last estimates of §4. For any fixed bounded $d$-ball, solve these old equations exactly by a contraction in $c$ on a sufficiently large ball. The solutions are $c=-B d+o(1)$ in $C^2$ by differentiating (D28). The old unscaled parameters and their first two derivatives there are $O_n(r)$.

Now (D21) changes on this exact chart by the specified jet map in §2 plus $o(1)$, with the initial residual tending to that on the old material at $c=0$, by smoothness and (D27). At points $P+r\ell e_m$ near $\ell=1$ the analogous charts for the new readings are
$$
 \begin{split}
 r^{-(n-1)}j_F^{\rm new}(r\ell e_m)
   &= [j_F^{\rm old}]_{n-1}(\ell e_m)+
                   (1-T_{n-2})j_{F_h}(\ell e_m)+o(1),\\
 r^{-n}j_G^{\rm new}(r\ell e_m)
   &= [j_G^{\rm old}]_n(\ell e_m)+
                   (1-T_{n-1})j_{G_h}(\ell e_m)+o(1).             \tag{D29}
 \end{split}
$$
The notation for points uses just their two mirror coordinates. The old terms on the right are at the exact preceding solution. Here $T_j$ on readings is the Taylor polynomial through degree $j$. Indeed by (D20), now exact on the new material after the old solve, we may subtract these polynomials from its readings. Apply the subtraction separately to the smooth family without (D25) at the recalibrated old parameters and to the change at those same parameters. Taylor's theorem on the first and (D27) and its fixed-point version on the second give (D29), with every fixed number of length derivatives near one and two parameter derivatives. This step avoids dividing a small change of an old pressure or angle by the high power at the new point.

Number the given block lengths starting at $n_0$. For $J$ a power of two larger than $2 k_n$ and beyond all older indices choose
$$
        r=(D+(2J)^{1/3})^{-1},\quad
        \ell_{i,v}=\frac1{r(D+(2(J+i)+v)^{1/3})},
               \quad 1\le i\le k_n,\quad v=0,1 .
$$
The assigned direction of $J+i$ is exactly that of $i$. Within each ray the scaled lengths are distinct, tend to one and have mutual gaps comparable with $r^3$ for this fixed block, by differentiating in the argument of the cube root. Use the Newton divided differences on successive length nodes for **each** of the two scaled readings. Their joint vanishing is equivalent to all the exact endpoint equations. For $j$ previous nodes on a ray the divided difference tends to the order-$j$ length derivative at one divided by $j!$, by the integral formula obtained by applying the fundamental theorem of calculus over a simplex. The convergence holds in $C^2$ of parameters by (D29).

Thus on the exact old chart the combined new system has the form
$$
                      b_n+M_n d+o(1)                              \tag{D30}
$$
in $C^2$ on fixed bounded sets, with $M_n$ invertible by §2. In particular the last system uses only the independent equations in (D21). Take the parameter ball of radius $2+2\|M_n^{-1}\|(1+|b_n|)$, choose the old solve on it, then take $J$ large enough that the error and both derivatives there are bounded by $1/[8(1+\|M_n^{-1}\|)]$. Subtract $M_n^{-1}$ times the equations to contract on the unit ball about $-M_n^{-1}b_n$. The solution is exact with derivative invertible and a quadratic Taylor remainder in the equations bounded by $|d-d'|^2/[16(1+\|M_n^{-1}\|)]$. The parameter displacement of the old solution has quadratic remainder at most $C_n r|d-d'|^2$. The full chart is regular by the two invertible blocks, undoing the invertible divided differences and the rescalings. By §1 even the omitted equation holds. This closes the induction step, without any assumption of a uniform inverse as $n$ grows.

Here is a comparison of residuals with genuine gains after dividing out **the same** factors. At each step use Euclidean norm on velocities of the coordinates $(c,d)$ before recalibration. This induces a norm on the corresponding physical normal velocities since an infinitesimal vector with zero normal velocity has zero differential of every physical equation by the shape derivative and by reparametrization invariance, hence is zero by full rank. For the spectral chart use this statement at an exact doublet: a change of the transported frame differentiates its zero defect matrix to zero. We measure costs on the exact old system, which always includes this doublet. Equivalently use the $d$ norm there with constants of equivalence bounded by (D28).

Consider one reading ($F$ or $G$) after retaining the old rows, (D21), the previous nodes of that coordinate on this ray in the block and any other independent equations in (D30) not involving this new node of that coordinate. Take the next divided difference, and do not include later differences involving it in the retained set. The gain in its scaled coordinate, on the tangent kernel of the retained equations, is bounded above and below by positive constants depending on the stage, uniformly for sufficiently large $J$. For the upper bound use (D30), for the lower apply its bounded inverse differential to the coordinate vector and lift via (D28). This is equivalently the dual distance from the retained span by orthogonal projection. Before dividing out the old zeros the raw reading and its constrained differential include exactly the product of the length gaps from the previous nodes on that ray in this block. This is Newton's formula and its derivative with the previous values fixed at zero. For the finite old half-plane Blaschke product $\mathfrak B$ of the retained zeros of the same coordinate on that ray, each fixed earlier-stage factor tends to one in modulus at the new $w=2(J+i)+v$, and each factor from this block has modulus comparable to $r^3$. Thus for $\mathfrak g_B(w)=j_B((D+w^{1/3})^{-1}e_m)/(1+w)$,
$$
 \left|\mathfrak g_B(w)/\mathfrak B(w)\right|\le C_n r^{d_B+3},
 \qquad
 c_n r^{d_B+3}\le
 \sup_{\|\dot z\|\le1,\ \mathrm{D}R\,\dot z=0}
   \left|\mathrm{D}\mathfrak g_B(w)[\dot z]/\mathfrak B(w)\right|
                    \le C_n r^{d_B+3},
 \qquad d_F=n-1,\quad d_G=n .                                     \tag{D31}
$$
Here $R$ is the retained system and the point is on that system in the stated bounded chart. In particular the order for the actual real reading is $r^{n+2}$ and that for the independent second coordinate is $r^{n+3}$. The normalization is used at the nodes; a larger $D$ chosen at the finite start gives also the usual uniform sector of half-angle $\pi/6$ and the holomorphic projections as above, since the wall tangent is fixed, with a common $C^2$ bound. Division at retained zeros is removable for the first variation by the actual layer representation or differentiation on compact subdomains. No small gain is inferred from a small value alone.

A nonzero-price instance on this same physical chart is obtained by setting the new scaled divided difference to a sufficiently small fixed $\epsilon\ne0$ with all other divided differences and (D21) and the old equations at zero. The contraction works with this shifted target. The residual in (D31) then has modulus comparable to $|\epsilon|r^{d_B+3}$ and its linear price is comparable to $|\epsilon|$. The nonlinear cost to return to zero is bounded by $C_n|\epsilon|$ in the chart, with old physical changes at most $C_{n,j}r|\epsilon|$ and new height at most $C_{n,j}r^{n-1-j}|\epsilon|$ in $C^j$ at each fixed order. At the exact zero of course the residual is zero and the gain stays positive. This is a cost estimate on real profiles with both phases retained, not a claim of a uniform gain for unit velocities in every physical norm.

## 6. One nondegenerate limit

At stage $n$ require the total change in each embedding norm $C^j$, $j\le n-2$, to be at most $\epsilon_*2^{-n}$ with fixed sufficiently small $\epsilon_*>0$. This is possible by (D25), (D26) and the bounded-parameter solution. There is also a common analytic domain off the pole on which to arrange convergence. Use complex local sphere coordinates. The initial analytic parametrizations have holomorphic extensions locally uniform for a small closed parameter box away from the pole: the formulas are (K8) and finite polynomial approximations with smooth real parameters. Use neighborhoods where
$$
               \Re(2 b^2 v^2+b^2 w^2+(1-z_0)^2)>0 .
$$
These cover the punctured real sphere. On each compact subset of these fixed neighborhoods the new polynomial Gaussian term tends to zero faster than any power as $r\downarrow0$ for that step. The changes of the old finite family tend uniformly to zero there by its explicit analytic formula and continuity of its finite parameters. Impose also change $\le2^{-n}$ on the first $n$ compact sets of a countable exhaustion. Finally take the contribution of this block to the sum of $j^{-2/3}$ below $\epsilon' 2^{-n}$ for any preassigned $\epsilon'>0$. These finitely many requirements at each step hold for all sufficiently large powers of two $J$. Set $J_n=J$ and keep every endpoint at its exact physical point thereafter.

The limit is smooth on the sphere and analytic off the pole. Small total $C^1$ change keeps embeddedness, the two legal domains and their connected exteriors, connected room and common exterior, and the single transverse seam by the transverse-chart identification already described. The marked point and tangent stay fixed and the first allowed change of height order is $n_0-1$. Only the orthogonality at the marked point, not an exact global angle constraint, is needed. The initial schedule can use a uniform cone and $D$ for a sufficiently small neighborhood of the central marked graph (all finite point and plate operations occur with that cone clear). A positive lower bound on the symmetric difference follows also by retaining a small closed ball strictly in the initial room. The entire sequence with its limit is in a compact smooth family for this construction. The outgoing solutions converge with every fixed required derivative on the pulled-back charts by the variational and local bounds above. The spectral contour stays separated and its exact matrix condition passes to the limit. Each fixed old finite system therefore passes to the limit, giving all jets and all the stated complex endpoints on **one** material. Since $k_n\to\infty$, each direction occurs on infinitely many blocks. No layer in this argument was driven by additional incident waves in the final experiments.

By making the neighborhoods small retain the strict arc test and the exposed reflected-wall test (using the corresponding transported point). Either test rules out an equal complete far field by reflection and continuation. In particular this example separates even complete complex Taylor matching and the simultaneous exact successes from true matching. Its construction provides no uniform bound of the form (10) on the changed wall jets. For any prescribed frequency $k>0$ and unit $d$, take a rotation $P_*$ sending $e_z$ to $d$ and use $X_{\rm phys}=P_*X/k$. The total is the pullback under the inverse map, the incident coefficient remains one, the outgoing FF4 column is $k^{-1}F_A(P_*^T\omega)$, and vanishing derivatives and the geometry transform by the same similarity. The numerical normalizations in the theorem are in model units.


Use AGENTS.md to verify the above proof for the statement.