Run_id: 20261221T063920Z_6576853257ba. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$


**Finite order along a full closing seam.** There are fixed $b,D>0$ and a fixed analytic local comparison (AR3a), with the following property. For each $N\ge1$ and finite prefix length $J_{\rm pre}$ there is a single legal physical material $A$ with all the following properties.

* $A,MA$ have positive symmetric difference volume and connected common exterior. Their entire boundaries meet just along the circle $\Gamma$ given by $x=0$, $\rho=\sqrt{y^2+z^2}=b$, orthogonally and transversely. The full connected room $MA\setminus\overline A$ has the exact isolated eigenvalue one of multiplicity two in the full real Dirichlet space. Both open sides of the physical wall, $x>0$ and $x<0$, are real analytic. The wall agrees to all orders along $\Gamma$ with the reference sheet of (AR3a) tangent to $\rho-b=x$.
* At **every point** of $\Gamma$ the full physical total has exactly the same jet through order $N+1$ as the analytic comparison $\mathcal T=e^{i\theta}V(x,\rho-b)/\sqrt\rho$ of (AR3a), where $\theta$ goes around the circle from $e_z$ towards $e_y$. In particular the complex pressure vanishes on the entire closed seam and its transverse derivative in physical arclength towards the positive side equals $e^{i\theta}$. The complex mirror derivative rows through order $N$ all vanish there. The chosen comparison is even under $M$ and a true local Helmholtz germ. It is never imposed as a global solution.
* The real and imaginary parts of $\partial_x U(X_j^v)$ vanish simultaneously for both endpoints of every $1\le j\le J_{\rm pre}$ in the visible cone. The complete complex far fields are **different**. In fact an independent exposed point of the reflected wall has $|U|>1/2$.
* One may use the freely prescribed additional term of (AR24) in this construction, with the respective small parameter chosen afterwards.

Prove the loss $d_N=\lfloor N/2\rfloor+1$ in the two-family comparison calculation, including (AR11) and the lower test (AP2). This is a bound for arbitrary normalized rows, not a lower bound on a particular correlated defect.

In addition prove the sharp cost on the **actual final material**, in the norms and variables (AQ1)–(AQ3) of cost14-physical. Use real $C^{m,\beta}$ wall velocities with zero surface jet through $N+1$ along the seam, $m\ge4N+20$ an integer chosen in the construction and $\beta=1/2,1/4$. Write the transported pressure derivative rows in the local chart using the positive conjugating and metric factors and fixed multiplication by $e^{-i\theta}$ in (AQ1). Set $\mathcal F_s=\prod_{j=0}^N(C^{s-j,\beta}(\mathbb S^1))^2$. There is a bounded linear right inverse from $\mathcal F_{m+d_N}$ to those velocities preserving all the finite sample and complete spectral entries to first order. There is no such bound on arbitrary row targets in $\mathcal F_{m+l}$ for integers $0\le l<d_N$, even if the sample and spectral conditions on velocities are dropped. Verify (AQ2) and the stated one-frequency test giving sharpness, and distinguish this arbitrary-target inverse cost from the special error of the matching problem.

There is no assertion of uniform geometry, inverse norm or positive margin in $N$ or the prefix length. This gives no equal-field example and no general uniqueness result. The true plane remains the sole incident wave throughout the realizations. The model scales to every fixed positive frequency and incident direction.
. Proof:
# theorem thm:airy-seam-true-two-phases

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


**Finite order along a full closing seam.** There are fixed $b,D>0$ and a fixed analytic local comparison (AR3a), with the following property. For each $N\ge1$ and finite prefix length $J_{\rm pre}$ there is a single legal physical material $A$ with all the following properties.

* $A,MA$ have positive symmetric difference volume and connected common exterior. Their entire boundaries meet just along the circle $\Gamma$ given by $x=0$, $\rho=\sqrt{y^2+z^2}=b$, orthogonally and transversely. The full connected room $MA\setminus\overline A$ has the exact isolated eigenvalue one of multiplicity two in the full real Dirichlet space. Both open sides of the physical wall, $x>0$ and $x<0$, are real analytic. The wall agrees to all orders along $\Gamma$ with the reference sheet of (AR3a) tangent to $\rho-b=x$.
* At **every point** of $\Gamma$ the full physical total has exactly the same jet through order $N+1$ as the analytic comparison $\mathcal T=e^{i\theta}V(x,\rho-b)/\sqrt\rho$ of (AR3a), where $\theta$ goes around the circle from $e_z$ towards $e_y$. In particular the complex pressure vanishes on the entire closed seam and its transverse derivative in physical arclength towards the positive side equals $e^{i\theta}$. The complex mirror derivative rows through order $N$ all vanish there. The chosen comparison is even under $M$ and a true local Helmholtz germ. It is never imposed as a global solution.
* The real and imaginary parts of $\partial_x U(X_j^v)$ vanish simultaneously for both endpoints of every $1\le j\le J_{\rm pre}$ in the visible cone. The complete complex far fields are **different**. In fact an independent exposed point of the reflected wall has $|U|>1/2$.
* One may use the freely prescribed additional term of (AR24) in this construction, with the respective small parameter chosen afterwards.

Prove the loss $d_N=\lfloor N/2\rfloor+1$ in the two-family comparison calculation, including (AR11) and the lower test (AP2). This is a bound for arbitrary normalized rows, not a lower bound on a particular correlated defect.

In addition prove the sharp cost on the **actual final material**, in the norms and variables (AQ1)–(AQ3) of cost14-physical. Use real $C^{m,\beta}$ wall velocities with zero surface jet through $N+1$ along the seam, $m\ge4N+20$ an integer chosen in the construction and $\beta=1/2,1/4$. Write the transported pressure derivative rows in the local chart using the positive conjugating and metric factors and fixed multiplication by $e^{-i\theta}$ in (AQ1). Set $\mathcal F_s=\prod_{j=0}^N(C^{s-j,\beta}(\mathbb S^1))^2$. There is a bounded linear right inverse from $\mathcal F_{m+d_N}$ to those velocities preserving all the finite sample and complete spectral entries to first order. There is no such bound on arbitrary row targets in $\mathcal F_{m+l}$ for integers $0\le l<d_N$, even if the sample and spectral conditions on velocities are dropped. Verify (AQ2) and the stated one-frequency test giving sharpness, and distinguish this arbitrary-target inverse cost from the special error of the matching problem.

There is no assertion of uniform geometry, inverse norm or positive margin in $N$ or the prefix length. This gives no equal-field example and no general uniqueness result. The true plane remains the sole incident wave throughout the realizations. The model scales to every fixed positive frequency and incident direction.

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

**cost14-physical**

# The exact price on the final single-incident material

Use the regular zero in **airy-glue**, with or without (AR24), for a fixed $N\ge1$, $m\ge4N+20$ and the two exponents $\beta=1/2,1/4$ there. Keep the auxiliary choices, the final material, the closed seam, the finite observation list, the incident coefficient and all physical scales fixed. Constants in this appendix can depend on all these choices. We keep the same $d_N=\lfloor N/2\rfloor+1$, and the normalized rows and vector $r_n$ of **cost14-price**.

## 1. The physical derivative and its norms

Use the fixed final chart $X=\Xi(A,U,\theta)$ on the fluid side, including the two geometric changes of **airy-glue**. It agrees to infinite order along the seam with (AR4). Write $\mu>0$ for the smooth conjugating multiplier in the final pullback, so the field there is $Y=\mu\,\mathcal U\circ\Xi$. The multiplier has the jets of $\sqrt\rho$ from (AR5). Perturb the actual wall by a real velocity $V_{\rm wall}$ of class $C^{m,\beta}$ with all jets on the surface through order $N+1$ zero at the whole seam. No variation of the illumination is allowed. Write $\nu$ for the normal into the fluid and $q_{\rm phys}=\partial_\nu\mathcal U$ on the wall. The physical output is the variation of its $U$ derivatives through order $N$, taken on the moving wall in the transported coordinates. It may equivalently be recorded as
$$
 f_j=\partial_U^j\partial_A(e^{-i\theta}\dot Y)|_{A=U=0},
                  \qquad 0\le j\le N,                            \tag{AQ1}
$$
using both real components and a pullback whose volume velocity jets through $N+1$ vanish at the seam. The extension constant transversely near the wall works. The corrections below have such a pullback automatically. The multiplier in any changing chart is chosen to have fixed jets at the seam.

Indeed the bottom identity for a zero Dirichlet field is
$$
 \partial_A Y=\mu\,(\Xi_A\cdot\nu)\ q_{\rm phys}\circ\Xi .
$$
Its factor is positive, and its variation has zero $U$ jets through order $N$ since the varied normal uses one wall derivative. Thus (AQ1) differs from the transported pressure rows only by the fixed phase and a smooth invertible triangular transformation using lower orders. This transformation and its inverse are bounded on
$$
    \mathcal F_s=\prod_{j=0}^N (C^{s-j,\beta}(\mathbb S^1))^2
       \qquad(s\ge m).
$$
The derivative in (AQ1) can also use the Euler response $\mu\,\dot{\mathcal U}_{\rm Eul}\circ\Xi$, since the local material correction has all the required zero jets. In the fixed frequency-one coordinates of (AR4), the following estimates hold.

* The physical derivative from wall velocities to (AQ1) has a bounded linear right inverse on $\mathcal F_{m+d_N}$ with values in $C^{m,\beta}$ wall velocities of the indicated kind. One can demand in addition zero variation of the complete three spectral entries and all the prescribed finite fluid readings. Smooth targets can be realized by smooth velocities.
* For every such velocity, even without any auxiliary conditions, the normalized coefficient $\mathscr J_N(n)$ of (AQ1) satisfies
$$
    |r_n\mathscr J_N(n)|
         \le C n^{-m-\beta-d_N}\|V_{\rm wall}\|_{C^{m,\beta}}
                 \qquad(n\ \text{large}).                       \tag{AQ2}
$$
Consequently $d_N$ is the sharp loss in these norms for arbitrary rows. The same test at frequency $n$ as in §5 of **cost14-price** costs at least $c n^{d_N}$, and at most $C n^{d_N}$ with all the extra controls, when its $\mathcal F_m$ norm is bounded and its positive normalized coefficient is $n^{-m-\beta}e_{Q_q^0}$. In particular the lower bound is a statement about actual wall velocities, independent of the choice of a profile basis.

## 2. Lower estimate at the physical solution

In the fixed chart let
$$
  H=\frac{V_{\rm wall}\cdot\nu}{\Xi_A\cdot\nu},\qquad
  \widehat q=\partial_A Y|_{A=0}
             = e^{i\theta}P(U)+U^{N+1}a(U,\theta)                 \tag{AQ3}
$$
with $a$ smooth. The second identity follows from the prescribed jets, by Taylor division in $U$ at every $\theta$. The outgoing Euler response has chart datum $-H\widehat q$. This follows by differentiating the zero trace, with no incident derivative, using the fixed exterior inverse after pullback. Cut off inside the chart as in **cost14-price**. The complementary part is separated and contributes $O_L(n^{-L}\|V_{\rm wall}\|_{C^{m,\beta}})$ for each $L$, by the separated boundary kernel. All constants below are for one fixed smooth solution.

**Comparison with the thin rotational tube.** In this chart the true equation and (AR5) have smooth divergence form coefficients whose differences are flat at the seam. The first-order and mass coefficients have the same property, using the same variational density and conjugation. Apply the comparison tube solve of §3 of **cost14-price** to the *entire local datum* of (AQ3). Cut this solution off and pull it to the true fluid in the fixed chart. The commutator on the cutoff region has the separated bounds there. The new source from the coefficient differences gives arbitrarily smooth seam traces with each fixed norm bounded by $C_l\|V_{\rm wall}\|_{C^{m,\beta}}$, as follows.

Write $d_*=(A^2+U^2)^{1/2}$. The comparison solution has $H^1$ norm bounded by the displayed velocity norm by the tube inverse and a trace lifting. Decompose the difference fluxes and mass sources into dyadic annuli $d_*\asymp t$, leaving the divergence outside the partitioned flux. By flatness each such source has variational dual norm at most $C_B t^B\|V_{\rm wall}\|_{C^{m,\beta}}$ for every $B$. Its true zero-boundary inverse has that $H^1$ bound up to a fixed factor and is homogeneous on $d_*<c t$. Local rescaling and zero-trace regularity therefore bound its derivatives through any fixed order $l$ on the seam by $C_{B,l}t^{B-l-3/2}\|V_{\rm wall}\|_{C^{m,\beta}}$. Sum with $B>l+2$. To identify the traces, first take smooth data. Then omitted tails of the flat products tend to zero also in every fixed smooth norm for these data, by the same flatness with differentiated partitions, so ordinary regularity identifies the sum. For finite regularity approximate the data in $C^{m-1}$ by smooth data. The summation bounds actually use only the trace lifting norm, and ordinary boundary estimates identify the limiting derivatives through $N+1$. This proves the asserted smooth angular estimates for those traces, including high tangential derivatives by convergence. Thus the error, including any additional sign mixing of the two angular frequencies, contributes $O_L(n^{-L}\|V_{\rm wall}\|_{C^{m,\beta}})$ for arbitrary fixed $L$ in the normalized rows.

**The finite pressure defect.** The first part of (AQ3) in the tube is exactly the comparison estimate (AP6). In applying it we may take $K_N=N+8<m$. In fact before the final normal differentiation the amplitudes in (AR7) have ordinary degree at most zero in the count of (AP4), including after slow differentiation. Application of the differential equation adds at most two powers of $1+|\xi|$, and the residual derivatives through order $N+2$ add at most $N+2$. The integrated bound in §4 of **cost14-price** follows with $K_N=N+8$, also covering all moment orders in (AP4). The cutoff transition argument differentiates symbol kernels, with no additional derivatives on the input needed.

For the second part of (AQ3), the two shifted modes in the tube use, respectively, the Fourier coefficients at $n$ of $e^{-i\theta}aH$ and $e^{i\theta}\overline a H$, absorbing the strip cutoff. Denote either of these coefficients by $b(U)$. For $0\le j\le K_N$,
$$
     |\partial_t^j b(t/n)|\le
             C n^{-m-\beta}\|V_{\rm wall}\|_{C^{m,\beta}}
             =: E_n .
$$
Here the $n^{-j}$ from rescaling compensates for the $j$ fewer angular derivatives, as after (AP6). Up to sign its boundary datum before applying the scaled normal multiplier is
$$
           h\,[n^{-N}t^{N+1} b(t/n)],\qquad t=U/h.
$$
Every moment of the bracketed function occurring through the truncation, **in either phase separately**, is bounded by $C n^{-N}E_n$. Indeed on bounded intervals use the $K_N$ derivatives and (AP4)'s ordinary degree bound. On the complement use the rapidly decreasing inverse symbol kernels against the polynomial growth $|t|^{N+1}$. This also allows all local polynomial terms. For the remainder, the $L^1$ norms of the derivatives through $K_N$ of the bracketed function are at most $C n^2 E_n$ since $|t|\le u_0 n$. The residual argument of §4 of **cost14-price** thus gives $O(h^{J-N-4}E_n)$ in the normalized rows. The vector $r_n$ is bounded, and $N\ge d_N$. Hence this defect satisfies (AQ2) without needing any of the Airy cancellations. This proves the full lower estimate. For $N=1,2$ the defect estimate uses equality in $N\ge d_N$ and we make no claim of a smaller error there.

## 3. Upper estimate with all physical linear equations

This step uses the augmented **regular** zero, not a presumed surjectivity at an arbitrary geometry. Work at the final fixed zero of the smoothed (AR20). Quantities $R_\varepsilon,K_{\varepsilon,H}$ below refer to **airy-glue**. In this section $H$ denotes the already solved (AR13) displacement, which is smooth and flat to all orders on the seam. The term (AR24), when present, stays fixed. Put
$$
                 \Lambda W=R_\varepsilon K_{\varepsilon,H} W
$$
for local tube fields $W$, retaining the global response at the separated fluid observations as well. Let $f\in\mathcal F_{m+d_N}$ be the desired rows and set $W=\mathcal D f$, using the lifting after (AR18). Then $\mathcal J W=f$, $W\in\mathcal Y$, and
$$
 \|W\|_{\mathcal Y}+\|\mathcal C f\|_{\mathcal B}
      \le C \|f\|_{\mathcal F_{m+d_N}} .
$$
Here $\mathcal Y$ carries the same ordinary norm and (AR15) weights as the local space in **airy-return**. The second bound is (AR19). We do not assume that $W$ itself lies in $C^{m+N+1,\beta}$.

The field $\Lambda W$ is bounded in $\mathcal Y$ and has $\mathcal C\mathcal J\Lambda W$ bounded in $\mathcal B$ by the same right side, with bounded separated readings. To see this, the coefficients of $K_{\varepsilon,H}$ are now smooth and flat to arbitrary order, since the already solved $H$ has this property. Their support is interior to the working tube except at the true bottom. Multiplying them by $W,\nabla W$ gives precisely the improved flux and mass bounds used for (AR17). Indeed the weighted derivatives through $m+N+3$ of $W$ grow at worst by the fixed inverse powers from (AR15) on the scaled balls, and the coefficients absorb all these powers. This gives $C^{m+N+1,\beta}$ for $\Lambda W$ and the weighted estimates by the rescaled proof there, using the smooth inverse of (AR23). In particular (AR19) applies. The required jets of the strong equation vanish because its source is flat through those orders and the operator jets are unchanged.

Use the unknowns $(\dot v_*,\dot B,\dot z)$ of the augmented derivative, where $\dot z$ denotes all finite controls. Write $Z$ for the derivative of the right-hand side of the smoothed (AR16) in these unknowns, **before** adding the lift. In the original linearized problem replace $Z$ by
$$
                         Z_{\rm tot}=Z+\Lambda W.                  \tag{AQ4}
$$
Impose
$$
  \dot v_*-(I-\mathcal D\mathcal J)Z_{\rm tot}=0,\qquad
  \mathcal C\mathcal J Z_{\rm tot}=\mathcal C f .
$$
Require zero variation of the spectral matrix, the fluid readings evaluated using (AQ4), and the finite normalizations. This is the original augmented derivative with a known right side. Indeed the lift changes neither geometry nor spectrum directly and affects the fluid readings only by its separated response. All right sides have just been bounded. The isomorphism retained in **airy-glue** therefore gives a solution depending linearly and boundedly on $f$ on the stated scales.

Injectivity of $\mathcal C$ gives $\mathcal J Z_{\rm tot}=f$ and hence $Z_{\rm tot}=\dot v_*+W$ on the tube. In differentiating the physical fixed-point equation for the total field, every geometric derivative in $Z$ was taken at the actual field. The only term using the trial field derivative is $\Lambda\dot v_*$. Formula (AQ4) changes this into $\Lambda Z_{\rm tot}$ since $K_{\varepsilon,H}$ is supported in the tube. Thus (AQ4) solves exactly the linearized physical equation for the velocity $(\dot B,\dot z)$, by uniqueness of the pulled-back outgoing problem. The lifting introduces no incident or volume source in that equation. The finite fluid conditions and the matrix conditions therefore refer to the physical derivatives. The wall velocity is bounded in $C^{m,\beta}$ by (AR14) and (AR22), with the required zero seam jets, since finite geometric controls prior to smoothing have separated support. This proves the upper estimate.

For smooth $f$, the solutions on the two scales coincide by uniqueness on the weaker scale. Translate the linearized problem as in §3 of **airy-glue**. The base solution translates smoothly in the weaker space there. The additional right sides also translate smoothly, because $\mathcal D$ is equivariant, $f$ is smooth, and the base displacement and all its translated derivatives are smooth and flat along the seam in the estimates for $\Lambda W$. The translated inverses are smooth by the isomorphism and the conjugated operator estimates there. Consequently $\dot B$ has all angular derivatives, and the resulting wall velocity is smooth by (AR14),(AR22). This proves the smooth assertion.

The result measures how costly arbitrary *linearized* rows are at one material designed for each finite $N$. In particular no bounded derivative loss independent of $N$ can suffice for these right inverses. This gives no lower estimate for specific nonlinear correction targets, no uniform bounds in $N$ for the materials or inverses, and no decision about infinite-order matching. Fixed scaling and rotation to any prescribed wave number and incident direction only change the constants and the fixed triangular conversion of the rows.


Use AGENTS.md to verify the above proof for the statement.