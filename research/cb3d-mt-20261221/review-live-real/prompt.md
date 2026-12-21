Run_id: 20261221T084950Z_a8efec04649f. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
$$
 t=z-b,\qquad s=y,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2.
$$
For $j=2^m(2i-1)$, $i\ge1$, define
$$
 \lambda_m=\pi/[12(m+1)],\qquad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}}\quad(v=0,1).
$$



**Sharp regularity budget for the true real projection on an entire closed crossing circle.**
Let $\Gamma=\{x=0,\rho=b\}$ with $\rho=\sqrt{y^2+z^2}$, $z+iy=\rho e^{i\theta}$. In the rest of this statement set $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. Assume the real wall is $a=H(u,\theta)$ on a tube around the entire circle, $H=H_u=0$ at $u=0$, the fluid above it, and the positive opening at $P$ in the unbounded common exterior. Require
$$
         \partial_t^j\partial_x\Re(\eta U)(0,0,\theta)=0
                              \quad(j\ge0,\ \text{every }\theta)
$$
for one fixed unit phase, in $(x,t,\theta)$ variables. Use the averaged costs $C_l^{\rm av}$ of (TC1),(TC10), and $C_l^{\rm circ}$ of (EB7)–(EB8) and their definitions, on fixed small intervals and disks.

Prove (TR4) and (TC11), in particular that **divergence** of
$\sum_{j\ge1}1/(j(C_{2^j}^{\rm av})^2)$ forces equality of the two complete complex far fields. Prove also the sufficient condition (TC2), its consequence (TC3), and the geometric comparison of (TC14). The latter has no assumption about the field rows. For positive arbitrary budgets $B_l$, $l\ge2$, define $I_N$ by (EB1). Prove the following sharpness.

* $I_\infty<\infty$ if and only if some legal material as above with unequal mirror far fields has $C_l^{\rm av}=O(B_l)$. In that case a **single** such material exists with $C_l^{\rm circ}=o(B_l)$ and (RG16) for all $\lambda>1$, with the following additional features.
* In the construction $b,D$ can be fixed first. Given any finite prefix length, the single material uses phase one, has $\partial_x U=0$ as complex equalities at both endpoints for every pair of the prefix, and the schedule points are visible. The complete walls meet just on the orthogonal circle, with positive symmetric difference volume and connected common exterior. The room $MA\setminus\overline A$ is connected and has the exact isolated Dirichlet eigenvalue one of full real multiplicity two. The true pressure has zero real part along the circle, with transverse arclength derivative of its real part one. At $P$ the complex pressure is zero and its linear term is $(1+i\epsilon)u$ for some $\epsilon>0$. At an exposed reflected-wall point $|U|>1/2$.
* Fix that prefix. There is a common smoothly precompact family of such examples, with legal limits, the additional features above and common disks, for which both choices $C_l=C_l^{\rm av}$ and $C_l=C_l^{\rm circ}$ satisfy
$$
   \inf_A \sup_{2\le l\le N} C_l(A)/B_l\asymp\sqrt{I_N}
$$
uniformly in the finite budget and $N\ge2$. Here the tail infimum defining $I_N$ stops at $N$.

The examples necessarily fail (TC2). There is no equality example or general uniqueness result. The construction does not prescribe the imaginary jet all around the circle.

**Sharp simultaneous interpolation on moving whole circles.** Keep each of the preceding sharp physical versions, fixing all its preliminary finite choices first. There is an $s_*>0$ such that for any finite or countable list of distinct $0<s_i\le s_*$ and integer multiplicities $m_i\ge1$ with $\sum_i m_i s_i^2<\infty$, one may in addition impose
$$
       \partial_t^j\partial_x\Re U(0,s_i,\theta)=0
                    \quad(0\le j<m_i,\ \text{all }\theta,\ \text{all }i).
$$
The circles are visible with positive diagonal from the seam. For the common compact-family and minimax statements take a fixed finite upper bound on the mass of the list. Within each version one family can be used for every such list and every allowed regularity budget. Both the necessity of this mass condition and its simultaneous sharpness with the budget condition are claimed. Prove also the necessary quantitative bounds and finite sampling rules in the chapter Actual mirror zeros at positive distance from the seam, in particular (LV1), (LV3), (LV12). A finite mass alone does not imply that a given wall passes those observations. The physical materials with these extra tests are still strictly nonmatching. No uniformity in the fixed prefix or in the finite secondary pressure order is claimed.
. Proof:
# theorem thm:physical_sharp_whole_moving_circles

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



**Sharp regularity budget for the true real projection on an entire closed crossing circle.**
Let $\Gamma=\{x=0,\rho=b\}$ with $\rho=\sqrt{y^2+z^2}$, $z+iy=\rho e^{i\theta}$. In the rest of this statement set $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. Assume the real wall is $a=H(u,\theta)$ on a tube around the entire circle, $H=H_u=0$ at $u=0$, the fluid above it, and the positive opening at $P$ in the unbounded common exterior. Require
$$
         \partial_t^j\partial_x\Re(\eta U)(0,0,\theta)=0
                              \quad(j\ge0,\ \text{every }\theta)
$$
for one fixed unit phase, in $(x,t,\theta)$ variables. Use the averaged costs $C_l^{\rm av}$ of (TC1),(TC10), and $C_l^{\rm circ}$ of (EB7)–(EB8) and their definitions, on fixed small intervals and disks.

Prove (TR4) and (TC11), in particular that **divergence** of
$\sum_{j\ge1}1/(j(C_{2^j}^{\rm av})^2)$ forces equality of the two complete complex far fields. Prove also the sufficient condition (TC2), its consequence (TC3), and the geometric comparison of (TC14). The latter has no assumption about the field rows. For positive arbitrary budgets $B_l$, $l\ge2$, define $I_N$ by (EB1). Prove the following sharpness.

* $I_\infty<\infty$ if and only if some legal material as above with unequal mirror far fields has $C_l^{\rm av}=O(B_l)$. In that case a **single** such material exists with $C_l^{\rm circ}=o(B_l)$ and (RG16) for all $\lambda>1$, with the following additional features.
* In the construction $b,D$ can be fixed first. Given any finite prefix length, the single material uses phase one, has $\partial_x U=0$ as complex equalities at both endpoints for every pair of the prefix, and the schedule points are visible. The complete walls meet just on the orthogonal circle, with positive symmetric difference volume and connected common exterior. The room $MA\setminus\overline A$ is connected and has the exact isolated Dirichlet eigenvalue one of full real multiplicity two. The true pressure has zero real part along the circle, with transverse arclength derivative of its real part one. At $P$ the complex pressure is zero and its linear term is $(1+i\epsilon)u$ for some $\epsilon>0$. At an exposed reflected-wall point $|U|>1/2$.
* Fix that prefix. There is a common smoothly precompact family of such examples, with legal limits, the additional features above and common disks, for which both choices $C_l=C_l^{\rm av}$ and $C_l=C_l^{\rm circ}$ satisfy
$$
   \inf_A \sup_{2\le l\le N} C_l(A)/B_l\asymp\sqrt{I_N}
$$
uniformly in the finite budget and $N\ge2$. Here the tail infimum defining $I_N$ stops at $N$.

The examples necessarily fail (TC2). There is no equality example or general uniqueness result. The construction does not prescribe the imaginary jet all around the circle.

**Sharp simultaneous interpolation on moving whole circles.** Keep each of the preceding sharp physical versions, fixing all its preliminary finite choices first. There is an $s_*>0$ such that for any finite or countable list of distinct $0<s_i\le s_*$ and integer multiplicities $m_i\ge1$ with $\sum_i m_i s_i^2<\infty$, one may in addition impose
$$
       \partial_t^j\partial_x\Re U(0,s_i,\theta)=0
                    \quad(0\le j<m_i,\ \text{all }\theta,\ \text{all }i).
$$
The circles are visible with positive diagonal from the seam. For the common compact-family and minimax statements take a fixed finite upper bound on the mass of the list. Within each version one family can be used for every such list and every allowed regularity budget. Both the necessity of this mass condition and its simultaneous sharpness with the budget condition are claimed. Prove also the necessary quantitative bounds and finite sampling rules in the chapter Actual mirror zeros at positive distance from the seam, in particular (LV1), (LV3), (LV12). A finite mass alone does not imply that a given wall passes those observations. The physical materials with these extra tests are still strictly nonmatching. No uniformity in the fixed prefix or in the finite secondary pressure order is claimed.

## proof

All proofs below concern real physical shape variables. The notation in the preliminary chapters is local to each chapter. Only the finite geometry, exact central doublet, attainable auxiliary columns, separated-support and thickening arguments are needed from the preliminary chapters. The early radial shape check is not used as the final receiver.  There is no assertion that the comparison field is globally physical.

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
Here $t=z-b$, $N$ points to the fluid, and $u,s$ parametrize the wall by orthogonal projection. The leading term in the total is $(1+i)Nu$ by the equation and the zero boundary value, compatible to this order with the true mirror. At the finite start we may also prescribe a higher finite pressure jet, provided the resulting field is mirror compatible to the desired initial order. The local comparison in this proof is (RG10) below. The preliminary data here illustrate the finite receiver mechanism only. Keep the three spectral equations on $Q$ as well. In the zero-thickness limit they involve only the receiver. The preceding spectral controls and illumination.md give a regular joint finite system at the plate limit. The assembly can be performed as a perturbation of the algebraic center. In particular, the plate shifts are true geometry parameters, not changes of incident field.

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

**Reading conventions.** The preliminary material is used for the ordinary central geometry, separated source and plate lemmas only. The finite-order Airy construction is not used. The analytic comparison in (RG10) is real and uses angular frequency zero. The two-domain solution is an auxiliary equation up to (RG21). Each chapter uses local numbering. In particular ED uses minus the operator RG1, the letter T there denotes the outer radius, and its frequency is one. All estimates for an isolated material have the required finite priors by smoothness, compactness and interior accessibility. All uniform claims over the constructed family are for the same fixed finite prefix.

**sp16-transverse**

# A transverse criterion on the entire circle

## 1. Statement

Use the true physical coordinates of the statement, in units \(k=1\). Thus \(M\) changes the sign of \(x\), \(p=e^{iz}\), \(z+i y=\rho e^{i\theta}\), and
\[
    t=\rho-b,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2 .
\]
Consider one smooth legal material with own fluid \(a>H(u,\theta)\) in a tube around the entire circle, \(H(0,\theta)=H_u(0,\theta)=0\). The radial opening through \(\theta=0,\ x=0,\ t>0\) for small \(t\) is in the unbounded common exterior. Write \(U_A\) for the actual sound-soft total field and \(V=\Re(\eta U_A)\) with **one fixed unit** \(\eta\). Assume
\[
  \partial_t^j\partial_x V(0,0,\theta)=0
            \quad(j\ge0,\ \theta\in\mathbb R/(2\pi\mathbb Z)) .   \tag{TR1}
\]
The arguments displayed for \(V\) are \(x,t,\theta\). No derivative in a rotating phase is required. Full complex reflection symmetry of the jets implies (TR1).

A cap at scale \(s\) with accuracy index \(N\ge1\) is a graph \(a=q(u,\theta)\), real for real \(u\), smooth and periodic in real \(\theta\), holomorphic in \(|u|<4s\), with
\[
 \begin{split}
    &\sup_{|u|<4s,\theta}\sum_{d=0}^2|\partial_\theta^d q(u,\theta)|
                                                   \le B_qs^2,\\
    &\sup_{|u|\le s,\theta,\ u\ {\rm real}}|H(u,\theta)-q(u,\theta)|
                                                   \le B_q e^{-N}.
 \end{split}                                                       \tag{TR2}
\]
The same holomorphy applies to the indicated angular derivatives. In particular their higher angular norms need not be bounded uniformly. A chain with start \(s_0\) uses such caps at
\[
  s_{i+1}\le s_i/2,\qquad N_i\ge N_0+i,\quad i\ge0 .
\]
All later examples have increasing accuracy indices. For the general assertion one can and does first replace $N_i$ by $\inf_{h\ge i}N_h$. This keeps $N_0$, the lower growth bound and the cap inequalities. It also keeps $K$ since the denominator in (TR3) increases and the new indices do not exceed the old ones. Define the effective index and total cost by
\[
   K=\inf_{i\ge0}\frac{N_i}{1+\log(s_0/s_{i+1})},\qquad
   \mathscr B=\sum_{\rm starts} s_0^2 K.                          \tag{TR3}
\]
Use any finite or countable collection of chains with starts decreasing by factors at least two, all sufficiently small. A chain may be a tail of another chain. Apart from the start separation the chains need no consistency.

There are constants \(C,c>0\) such that
\[
 \boxed{\displaystyle
     \mathcal E^2=\|F_A-F_A\circ M\|_{L^2(S^2)}^2
                       \le C\exp(-c\mathscr B).}                  \tag{TR4}
\]
Constants and the cutoff for \(s_0\) can use the tube bounds, \(b,B_q\), a \(C^2\) bound for \(H\), a \(C^3\) bound for the physical \(V\) up to its own wall, and the common exterior path and field priors specified in §6. No prescribed nonzero phase reading, no angular analyticity of \(H\), and no a priori radial bounds between the selected scales appear in (TR2). In particular \(\mathscr B=\infty\) forces the actual complete complex far-field equality. This implication by itself asserts neither equality nor a bound on \(\mathscr B\) for an arbitrary smooth material. **sp16-transverse-cost** gives ways of verifying the hypotheses.

## 2. The cap solution and its conormal

At one scale \(s\), extend \(V\) across its own wall with a bounded \(C^2\) norm and residual
\[
    |(\Delta+1)\widetilde V|\le C(H-a)_+
\]
near the wall. For \(a<H\), take a linear combination of \(V(H+j(H-a),u,\theta)\) for \(j=1,2,3\) with coefficients \(c_j\) satisfying \(\sum c_j(-j)^d=1\) for \(d=0,1,2\). In flattened coordinates the two-jets match. The residual estimate follows by one-sided third derivative bounds. In using these bounds the fixed smooth chart may include its \(C^3\) norm. Alternatively, with only \(C^2\) chart control, the terms with \(H''\) in the residual are sums of bounded second derivatives of the graph times first derivatives of \(V\) evaluated at reflected points. Their coefficients cancel at the foot point, and subtracting the foot values costs \(O(H-a)\). All remaining terms have the same Lipschitz bound in \(a\) at fixed \(u,\theta\).

In \(|u|<s,\ q(u,\theta)<a<s\) solve the homogeneous Helmholtz equation for \(V_s\) with Dirichlet data \(\widetilde V(a,u,\theta)-\widetilde V(q(u,\theta),u,\theta)\). In particular the data on the cap are zero. The thin \(a\)-interval gives coercivity by the one-dimensional Dirichlet Poincaré inequality with bounded cylindrical Jacobian ratios. The weak maximum principle follows by testing positive parts and the same coercivity. The graph error and \(2-a^2/s^2\), a positive barrier with \(-(\Delta+1)(2-a^2/s^2)\ge c/s^2\), give
\[
          |V_s-\widetilde V|\le C e^{-N}.                         \tag{TR5}
\]
Here the estimate on \(\widetilde V(q,\cdot)\) uses \(V(H,\cdot)=0\).

Scale \(A=a/s,\ U=u/s\), put \(\psi(U,\theta)=q(sU,\theta)/s\), and set \(T_s=\sqrt\rho\,V_s\). Before flattening its equation is
\[
 [\partial_A^2+\partial_U^2+
        s^2(1+\rho^{-2}(1/4+\partial_\theta^2))] T_s=0,
                 \qquad \rho=b+s(A+U)/\sqrt2.                    \tag{TR6}
\]
After putting \(Y=A-\psi\), the gradient for the principal form is
\[
  (\partial_Y,\ \partial_U-\psi_U\partial_Y,\
                    s\partial_\theta-s\psi_\theta\partial_Y)
\]
with diagonal coefficients \(1,1,\rho^{-2}\), Jacobian one. Write \(D_s=(\partial_Y,\partial_U,s\partial_\theta)\). On \(0\le Y<1/2,\ |U|<1/2\) the principal matrix is an \(O(s)\) perturbation of \({\rm diag}(1,1,b^{-2})\), also in first \(D_s\) derivatives. In the nondivergence equation every coefficient has \(l\)-th \(U\) derivative bounded by \(C^{l+1}l!\), by (TR2) and Cauchy's estimate. The lower order coefficients are bounded uniformly. All integrations below use \(dY\,dU\,d\theta\).

Here are details of the uniform estimate at \(Y=0\). For a compactly supported cutoff times a function with zero trace there, Plancherel after odd extension in \(Y\) bounds \(\|D_s^2 f\|_2\) by a constant times the \(L^2\) norm of the constant diagonal operator applied to \(f\). The Fourier frequencies in the last slot are \(s\ell\), \(\ell\in\mathbb Z\). Absorb the small principal perturbation, and control first derivatives by \(\epsilon\|D_s^2 f\|_2+C_\epsilon\|f\|_2\). Smoothness on this local patch for each fixed \(s>0\) follows from ordinary local Dirichlet regularity, or by difference quotients in \(U,\theta\) in the divergence equation followed by solving for \(\partial_Y^2\). No uniform high regularity is invoked there. A cutoff energy test in the divergence equation and (TR5) bound the first derivatives locally. Thus for some \(R_0<1/2\)
\[
 A_k(R)=\sum_{d=0}^2\|D_s^d\partial_U^k T_s\|_{L^2(0<Y<R,\, |U|<R,\,S^1)},
                   \qquad A_0(R_0)\le C .
\]
All traces \(\partial_U^k T_s\) vanish at \(Y=0\). Apply the same estimate to a cutoff of \(\partial_U^k T_s\) on \(R<R'<R_0\) and write \(d=R'-R\). The differentiated coefficients and cutoff give, for \(k\ge2\),
\[
 A_k(R)\le C\left(d^{-1} A_{k-1}(R')+d^{-2}A_{k-2}(R')
       +\sum_{l=1}^k {k\choose l} C^{l}l! A_{k-l}(R')\right).
\]
For \(k=1\), on a slightly larger \(R_0\) patch the \(H^2\) bound for \(T_s\) is available by shrinking \(R_0\) once. Use a fixed gap there to bound \(A_1(R_0)\). For \(k\ge2\) take \(d=(R_0-R)/(k+1)\). Substitution proves \(A_k(R)\le C_0 B^k k!(R_0-R)^{-k}\) by induction. Indeed the change of radii costs at most \((1+1/k)^k\), and the two cutoff terms cost a constant times \(B^{-1}+B^{-2}\) of the proposed bound. The commutator costs \(C\sum_{l\ge1}(C/B)^l\). Choose \(B\) large.

Consequently
\[
    Q(U,\theta)=(1+\psi_U^2+s^2\rho^{-2}\psi_\theta^2)
                          \partial_Y T_s(0,U,\theta)              \tag{TR7}
\]
is holomorphic in \(|U|<c_0\) with values in \(L^2(S^1)\), norm at most \(C\). Indeed take the trace in \(Y\), then the one-dimensional Sobolev estimate in \(U\) with one more derivative, absorbing \(k+1\) in an exponential. Taylor's integral formula yields the asserted holomorphy. This argument does not differentiate \(\theta\) to growing order.

## 3. Continuation after angular integration

Extend \(T_s\) by zero through its cap. On a small fixed real meridian disk its angular Fourier coefficient \(T_{s,\ell}\), with convention \((2\pi)^{-1}\int e^{-i\ell\theta}\cdot\,d\theta\), has distributional equation
\[
 (\partial_A^2+\partial_U^2+q_\ell)T_{s,\ell}
   =\operatorname{avg}_{\theta} e^{-i\ell\theta}
                 Q(U,\theta)\delta(A-\psi(U,\theta)),
    \qquad q_\ell=s^2(1+(1/4-\ell^2)/\rho^2).                  \tag{TR8}
\]
Indeed the distributional source is the upward conormal times the graph measure over \(U,\theta\), yielding exactly (TR7) since the flattened tangential derivatives vanish there. The coefficient \(\rho\) in (TR6) is independent of \(\theta\). All angular fluxes in (TR8) have thus been retained.

For clarity we construct the two-dimensional kernel for the **source** variable. Use \(z'=U+iA,\ w'=U-iA\) and parameters \(\zeta=U_0+iA_0,\ \xi=U_0-iA_0\) for the observation. The variables in each complex pair are independent after complexification. On small fixed concentric bidisks the potential is holomorphic with norm \(O(s^2(1+|\ell|)^2)\). Let \(I\) denote successive integrations from \(\zeta\) to \(z'\) and from \(\xi\) to \(w'\) along segments. The solution
\[
                 B=1-I(q_\ell B)/4
\]
is holomorphic in all four arguments and bounded by \(C\exp(Cs|\ell|)\). In fact the iterate at depth \(j\) is bounded by \((C s(1+|\ell|))^{2j}/(j!)^2\). The restrictions to \(z'=\zeta\) and \(w'=\xi\) are one. Hence
\[
      R=\frac1\pi\left(\frac{B_{z'}}{w'-\xi}
                         +\frac{B_{w'}}{z'-\zeta}\right)
\]
is holomorphic and has the same type of bound on smaller bidisks by Cauchy. The kernel
\[
  \mathcal K=\frac{B}{4\pi}\big(\log(z'-\zeta)+\log(w'-\xi)\big)+E,
              \qquad E=-I(R+q_\ell E)/4                          \tag{TR9}
\]
has analytic factors \(B,E\) bounded by \(C\exp(Cs|\ell|)\), using the same iteration. For real source and observation the sum of logarithms is the real log of the squared distance. The kernel has source operator \(4\partial_{z'}\partial_{w'}+q_\ell\) equal to the unit delta. The log term gives that delta with coefficient \(B(\zeta,\xi)=1\) plus \(R\) by differentiation off the diagonal and the local log flux. The correction cancels \(R\).

Multiply (TR8) by a fixed smooth meridian cutoff equal to one near zero and recover the cutoff solution by pairing its source with (TR9). This follows by integration by parts for real observations on the fluid side separated from the graph. The derivatives in the cutoff commutator can be moved onto the kernel and cutoff, so (TR5) suffices there. This part is holomorphic in the observation on a smaller bidisk with bound \(C\exp(Cs|\ell|)\), since source and observation stay separated and a local analytic branch of the log of squared distance agrees with its real value. The same holds for the part of the graph source outside \(|U|\le h\), taking \(h<c_0/4\) fixed so that the cutoff is one on that inner graph. For the separated graph terms a uniform conormal bound on the local patch follows from §2, taking the cutoff inside the corresponding trace patch.

For the remaining graph integral, \(z'=U+i\psi(U,\theta)\), \(w'=U-i\psi(U,\theta)\). The integrand apart from the logs is holomorphic in \(U\) after angular integration by (TR7) and bounded multiplier holomorphy. Start with real \(A_0\) near \(h/32,\ |U_0|<h/64\), and small enough \(s\) that \(|\psi|\le h/1000\) in the required disk. Split the logs into lower and upper half-plane branches. Move the \(U\)-integral for \(\log(z'-\zeta)\) from \([-h,h]\) to the broken line with the same endpoints and long horizontal edge at imaginary part \(-h/3\). For \(\log(w'-\xi)\) use \(+h/3\). The initial signs of the imaginary parts are preserved throughout these respective homotopies. The \(L^2_\theta\) conormal can be paired with the holomorphic multipliers on each contour, so ordinary Cauchy deformation applies to the resulting scalar integral. On the deformed contours the arguments stay uniformly away from zero for complex \(|A_0|,|U_0|<h/12\). The logarithm branches continued from the starting values are bounded uniformly there, for instance by expanding around the starting values on the long and short edges separately. The term \(E\) needs no deformation.

We have proved a continuation with bound
\[
 \sup_{|a|,|u|<c_1s} |T_{s,\ell}(a,u)|\le C e^{Cs|\ell|}.         \tag{TR10}
\]
Here the Fourier mode in unscaled physical coordinates denotes the analytic function agreeing with the positive-side solution. Equality extends from the starting observations to the connected real region above all cap graphs inside this bidisk by real analyticity of interior solutions, reducing \(c_1\) if necessary. In particular the positive diagonal \(a=u=t/\sqrt2\) for \(C s^2<t<c_1 s\) lies there. The analytic function need not coincide below the graph with the zero extension used for the calculation.

## 4. Telescoping a transverse row

For each chain and each \(\ell\) put
\[
   d_i(t)=e^{-|\ell|}
        \partial_x \left(T_{s_i,\ell}/\sqrt{\rho}\right)(0,t),
 \qquad
   d(t)=e^{-|\ell|}\operatorname{avg}_{\theta}
                           e^{-i\ell\theta}\partial_x V(0,t,\theta).
\]
In this notation \(\partial_x\) is taken at fixed \(t\), equal to \((\partial_u-\partial_a)/\sqrt2\). By (TR10) and Cauchy, \(d_i\) is holomorphic on \(|t|<c_2 s_i\) with norm at most \(C/s_i\), uniformly in \(\ell\), taking all starts suitably small. We may suppose \(K\) exceeds a sufficiently large fixed constant, treating bounded \(K\) by the uniform physical estimate of §5. For \(t\) in \([\gamma s_{i+1},2\gamma s_{i+1}]\) with fixed small \(\gamma\), the original wall lies well below the observation, whereas a cap satisfying (TR2) alone might have a vertical offset \(O(s_i^2)\). We therefore distinguish two cases when comparing successive caps.

* If \(s_0\ge e^{-N_0/K_*}\) for a sufficiently large constant \(K_*\) and \(K\ge K_*\), then
\[
           \log(1/s_{i+1})\le N_0/K_*+N_i/K\le 2N_i/K_*.
\]
By (TR2), \(q_i\) and \(q_{i+1}\) on the relevant real intervals are bounded above by \(C u^2+B_q e^{-N_i}\). This places real balls of radius \(c s_{i+1}\) around those observations in all three fluids by taking \(K_*\) and then the fixed lower cutoff for \(N_0\) large. For agreement with the continuation in (TR10), use the connected upper region of the cap. Along the positive diagonal all the way from these \(t\)'s to the starting positive patch the same inequality \(q_i\le C u^2+B_qe^{-N_i}\) applies. By (TR5) and the interior gradient estimate,
\[
 \sup_{[\gamma s_{i+1},2\gamma s_{i+1}]}
       (|d_i-d|+|d_{i+1}-d|)\le C s_{i+1}^{-1} e^{-N_i}.         \tag{TR11}
\]
* If \(\log(1/s_0)>N_0/K_*\), we discard the start. Its \(s_0^2K\) is at most \(K_*s_0^2\log(1/s_0)\), summable over the allowed starts. Bounded \(K\) also costs a bounded total. All such omissions are absorbed in \(C\) in (TR4).

We recall the elementary interpolation used next. If a holomorphic function on \(|z|<1\) is bounded by \(B\), and by \(B\epsilon\) on \([\gamma',2\gamma']\) for a sufficiently small fixed \(\gamma'>0\), its supremum on \(|z|\le\gamma'\) is bounded by \(CB\epsilon^\alpha\) with \(\alpha>0\) fixed. For a degree \(l\) polynomial, interpolation at \(l+1\) equally spaced points of the interval costs at most \(C_1^l\) there, since the denominators are \((\gamma'/l)^l j!(l-j)!\) and the numerators at most \((3\gamma')^l\). Apply this to the Taylor truncation, whose tail on \(|z|\le 2\gamma'\) is \(O(B(2\gamma')^{l+1})\). Choose \(2C_1\gamma'<1/2\), then \(l\) proportional to \(\log(1/\epsilon)\) with a small constant. This proves the claim, with trivial adjustment at bounded \(\log(1/\epsilon)\).

Apply the claim at \(c_2s_{i+1}\) with \(\gamma\) chosen accordingly. Thus
\[
 \sup_{|t|\le c_3s_{i+1}} |d_i(t)-d_{i+1}(t)|
                       \le C s_{i+1}^{-1} e^{-cN_i}.             \tag{TR12}
\]
For each \(0\le j\le\varepsilon K\), using \(s_0/s_{i+1}\le e^{N_i/K}\), the coefficient differences of degree \(j\) at zero satisfy
\[
   |[t^j](d_i-d_{i+1})|
       \le C s_0^{-1}(c_3s_0)^{-j}e^{-cN_i/2},                  \tag{TR13}
\]
by decreasing \(\varepsilon\) and increasing \(K_*\). Their sum converges with \(e^{-c'N_0}\) in place of \(e^{-cN_i/2}\).

The limits of these coefficients through degree \(k=\lfloor\varepsilon K\rfloor-1\) are zero. To see the necessary uniformity, write \(d_i=d_0-\sum_{h<i}(d_h-d_{h+1})\). On \(|t|\le c_3s_i/2\) the geometric remainders of the terms after degree \(k\) are bounded by
\[
    C s_0^{-1}\left(\frac{|t|}{c_3s_0}\right)^{k+1}
      \left(1+\sum_{h<i} e^{-cN_h/2}\right)
\]
by (TR12) with the same conversion as in (TR13) at \(j=k+1\), decreasing \(c_3\) within the \(d_0\) radius. At \(t=c_3s_i/4\) the error \(d_i-d\) is \(O(s_i^{-1}e^{-N_i})\) by the interior estimate as in (TR11). This is \(o(s_i^k)\), since \(\log(s_0/s_i)\le N_i/K\) and \(s_0\) is now fixed. The tails of (TR13) beyond \(i-1\) are also \(o(s_i^k)\) after multiplication by the corresponding powers of \(t\). Indeed \(N_h\ge K\log(s_0/s_i)\) for \(h\ge i\), and the remaining half exponent is summable. Decrease \(\varepsilon\) once for this comparison. By (TR1) the smooth true \(d\) is \(o(t^k)\). Hence the limiting polynomial of degree at most \(k\) is \(o(t^k)\) along this positive sequence, which forces all its coefficients to vanish.

Now (TR13) bounds the first \(k+1\) coefficients of \(d_0\), and its analytic norm bounds the tail. Thus
\[
           \sup_{|t|\le c_4s_0}|d_0(t)|
                            \le C s_0^{-1}e^{-cK}                \tag{TR14}
\]
for a fixed \(0<c_4<c_3/2\). The argument needed no uniform bound on the high derivatives of the actual field. The loss in (TR3) accounts for arbitrarily large gaps between neighboring scales.

## 5. Boundary windows in the physical half-plane

For \(\Re w>0\) take the principal square root and write
\[
  \tau=(D_1+\sqrt w)^{-1},\qquad
  f_\ell(w)=\operatorname{avg}_\theta e^{-i\ell\theta}
                          \partial_x V(0,\tau,\theta).           \tag{TR15}
\]
Here and below the continuation in \(\tau\) is that of the actual field. Take \(D_1\) large and fixed. At fixed \(\theta\) write \(e_\rho,e_\theta\) for the orthonormal polar frame in the \(y,z\) plane, and \(\tau=\tau_1+i\tau_2\). The disk centered at \((b+\tau_1)e_\rho\), perpendicular to \(e_\rho\) with radius \(|\tau_2|\), has \(t\ge\tau_1\). On it
\[
      a\ge (\tau_1-|\tau_2|)/\sqrt2
              \ge D_1|\tau|^2/\sqrt2,\qquad |u|\le C|\tau|.
\]
Thus it is in the true fluid with clearance \(c|\tau|^2\) by the uniform quadratic bound on \(H\). For \(G=\partial_x V\), put
\[
  Y_\omega=(b+\tau_1)e_\rho+\tau_2(\omega_1 e_x+\omega_2 e_\theta).
\]
The holomorphic value used in (TR15) is
\[
  \partial_{\tau_2}\!\left[\tau_2\operatorname{avg}_{S^2}
                e^{\tau_2\omega_3}G(Y_\omega)\right]
  +i\tau_2\operatorname{avg}_{S^2}
                e^{\tau_2\omega_3}\partial_{e_\rho}G(Y_\omega).
                                                                    \tag{TR16}
\]
The ordinary wave formula in the two transverse directions and one auxiliary direction with exponential factor gives the imaginary-time Cauchy data by \((\Delta+1)G=0\). Equivalently expand the spherical average at zero to obtain the holomorphic Taylor series, and continue the Cauchy–Riemann identity by real analyticity on the disks down to \(\tau_2=0\). This proves bounded holomorphy in (TR15), uniformly over all \(\ell\), up to finite boundary values by the same clearance. Only fixed low field derivatives enter.

Choose a fixed large \(A_*>0\) so that on a window
\[
                 w=iv,\qquad A_*/s_0^2\le v\le 2A_*/s_0^2       \tag{TR17}
\]
we have \(|\tau|\le c_4s_0/2\) and the disks are strictly within the cap coordinate box. Also \(|\tau|\ge c s_0\) for all small enough starts. They lie in the cap fluid for \(s=s_0\) as well, since we kept only starts with \(e^{-N_0}\le s_0^{K_*}\). This applies also to the subdisks as \(\tau_2\) goes to zero with \(\tau_1\) fixed. The angular average of the continued cap derivative, damped by \(e^{-|\ell|}\), equals \(d_0(\tau)\) by agreement on a real interval and analytic continuation on those subdisks. The difference between the two real solutions on the disks with collars of radius \(c s_0^2\) is \(O(e^{-N_0})\) by (TR5). The first two interior derivative estimates and (TR16) cost at most \(C s_0^{-4}\). It follows from (TR14) that
\[
          |e^{-|\ell|} f_\ell(iv)|\le C s_0^{-4} e^{-cK}
                                            \quad\text{on (TR17)}. \tag{TR18}
\]

The windows are disjoint, and their harmonic measures at \(|w-1|\le1/4\) are comparable to \(s_0^2\), by the half-plane Poisson kernel. The maximum principle for \(\log|e^{-|\ell|}f_\ell|\), using any finite number of windows, gives
\[
                   |f_\ell(w)|\le C e^{|\ell|-c\mathscr B}
                         \qquad (|w-1|\le1/4).                    \tag{TR19}
\]
Indeed use the uniform upper bound on the complement and (TR18) on the windows. The costs \(\sum s_0^2(1+\log(1/s_0))\) are bounded. The principle follows, for example, by the disk submean inequality after mapping the chosen point to zero and taking the boundary limit with the uniform upper bound. Take increasing finite subsums for an infinite family.

## 6. Removal of the damping and the outgoing estimate

At \(t_*=(D_1+1)^{-1}\) the real circle in the mirror plane has a uniform neighborhood in the fluid. The local Helmholtz interior estimate gives a holomorphic extension of \(\partial_x V\) with bounded norm for \(|t-t_*|\le d_*,\ |\Im\theta|\le d_*\) for some \(d_*>0\). One direct proof uses the harmonic lift \(e^v\partial_x V\) and the Poisson formula on real four-dimensional balls of fixed radius there. The Poisson kernel denominator is nonzero on a fixed smaller complex ball and the polar substitution is uniformly analytic. Shrink \(d_*\) so that \(|(1/t-D_1)^2-1|\le1/4\). Fourier contour translation then gives \(|f_\ell|\le C e^{-d_*|\ell|/2}\) on this smaller complex \(t\)-disk. The geometric interpolation of this bound with (TR19), using a sufficiently small fixed positive power of (TR19), gives
\[
              |f_\ell|\le C e^{-c\mathscr B-c'|\ell|},\qquad c'>0.
\]
The series now yields a bound \(C e^{-c\mathscr B}\) for \(\partial_x V\) in a fixed complex neighborhood in the mirror plane of \(Y_0=(b+t_*)e_z\). The Cartesian tangential coordinates there are analytic polar substitutions in either direction.

For completeness take \(r>0\) sufficiently small for the latter neighborhood and the Cauchy formula below. Suppose an enclosing sphere of radius \(R\) has chains of length at most \(J\) from \(Y_0\) ending within \(r/2\) of each point, with steps at most \(r/2\) and balls of radius \(4r\) in the unbounded common exterior. Fix a bound on \(|\mathcal W|=|\eta(U_A-U_A\circ M)|\) on all these balls. Such priors are available on each fixed exposed geometry by connectedness and compactness, as in **sp12-farfield**. Uniform estimates for families require common priors.

The real difference \(V_\Delta=\Re\mathcal W\) has mirror Cauchy data \(0,2G\), where \(G=\partial_x V\) on the mirror. Its value for real \((x,y,z)\) near \(Y_0\) is
\[
       2x\,\operatorname{avg}_{S^2}
                     G(y+i x\omega_1,z+i x\omega_2)\cos(x\omega_3).
\]
Indeed the coefficient after factoring \(2x\) at degree \(2j\) is \((-1)^j(\partial_y^2+\partial_z^2+1)^jG/(2j+1)!\) by the spherical moments. Hence \(V_\Delta=O(e^{-c\mathscr B})\) on the starting ball of radius \(r\). By the homogeneous harmonic expansion of \(e^v V_\Delta\), the root mean square on spheres of radii \(r,2r,4r\) satisfies geometric interpolation. The mean value estimate on balls of radius \(r/2\) then bounds the supremum on the next ball of radius \(r\) by \(C\) times the square root of that on the previous ball. After at most \(J\) steps, \(V_\Delta,\partial_\nu V_\Delta\) on the sphere are \(O(e^{-c2^{-J}\mathscr B})\), using the fixed interior gradient estimate. The imaginary component \(J_\Delta\) and its gradient are bounded by the path priors. The coefficient-one incidence cancels under the reflection, and the outgoing flux identity gives
\[
 \frac{\mathcal E^2}{16\pi^2}
   =\int_{|X|=R}(V_\Delta\partial_\nu J_\Delta-
                                  J_\Delta\partial_\nu V_\Delta)\,dS
\]
with far-field convention \(e^{i|X|}/(4\pi|X|)\). This follows by the conserved imaginary Green flux from that sphere to infinity. The estimates prove (TR4).

**sp16-transverse-cost**

# Which transverse orders must be paid on the entire circle?

Use the physical hypotheses and notation of **sp16-transverse** (TR1)–(TR4). All additional bounds on the true wall in this chapter involve only a fixed \(C^8\) norm on the tube. Define
\[
 E_n(s)=\inf_P \frac1{2s}\int_{-s}^s
             \operatorname{avg}_{\theta}|H(u,\theta)-P(u,\theta)|\,du,
 \qquad P(u,\theta)=\sum_{d=0}^n p_d(\theta)u^d .                  \tag{TC1}
\]
The \(p_d\) may be arbitrary real integrable functions of the circle. There is no charge for their variation, no prescription of Taylor coefficients, and no agreement condition among different \(P\)'s. The measure in (TC1) is equivalent up to bounded factors to normalized wall area in the local band.

Here is a sufficient condition for equality of the true complete complex far fields. Start with a sufficiently large integer \(n_1\), let \(j_0\) be a fixed large constant, and use
\[
 \begin{split}
    n_j&=\lceil(\log(j+j_0))^{1/3} n_{j-1}\rceil,\quad j\ge2,\\
    s_j&=\frac{\delta}{\sqrt{n_j\log(e+n_j)}} ,\\
    E_{n_j}(s_j)&\le C s_j^2 e^{-\lambda n_j}
                           \quad\text{for all sufficiently large }j .
 \end{split}                                                      \tag{TC2}
\]
Here \(\lambda,\delta>0\) can be arbitrarily small constants. The adjacent ratios of tested **degrees** tend to infinity and the successive relative widths tend to zero. There are no intermediate radial tests. In particular on any such material with the strict exposed reflection mismatch, for each \(\delta>0\),
\[
    \liminf_{j\to\infty}
      \frac1{n_j}\log^+\frac{s_j^2}{E_{n_j}(s_j)}=0 .              \tag{TC3}
\]
This follows from the result just stated, using \(+\infty\) at zero and the fixed positive far-field discrepancy. A positive discrepancy also follows directly if a reflected boundary point accessible from the common exterior belongs to the original fluid and the original field is nonzero there. Indeed full equality implies equality throughout that exterior by the exterior spherical expansion and unique continuation, incompatible with those boundary values.

We prove (TC2) and also give a running cost inequality. The argument first allows averaged analytic approximants and then constructs them from sparse polynomial data.

## 1. From averaged caps to low angular regularity

Suppose for some \(0<s\ll1\) there is a family \(Q(u,\theta)\) holomorphic in \(u\) on \(|u|<8s\) with values in \(L^1(S^1)\), real on the real interval, such that
\[
  \sup_{|u|<8s}\|Q(u,\cdot)\|_{L^1_{\rm avg}}\le B s^2,\qquad
  \frac1{2s}\int_{-s}^s
       \|H(u,\cdot)-Q(u,\cdot)\|_{L^1_{\rm avg}}\,du
                                          \le B s^2 e^{-N}.     \tag{TC4}
\]
Then for \(N\) sufficiently large there is a cap (TR2) of width \(c_0s\) and index \(c_1N\) with uniform constants. In fact the same conclusion holds if only the angular Fourier coefficients up to \(\exp(\epsilon N)\) are supplied separately, with both inequalities in (TC4) imposed on each scalar coefficient and fixed sufficiently small \(\epsilon>0\). We may pair the positive and negative modes by conjugate reflection of the analytic approximants.

Indeed work in \(v=u/s\), divide by \(s^2\), and write \(h_l,Q_l\) for the normalized true and approximating Fourier coefficients. For each retained \(l\), the normalized error has bounded first derivative on \([-1,1]\) by the low graph norm and the Cauchy estimate. Its \(L^1\) bound gives
\[
       \sup_{[-1,1]} |h_l-Q_l|\le C e^{-N/2}.
\]
On this interval \(|h_l|\le C(1+|l|)^{-6}\) by integration by parts six times and \(H,\partial_u H\) vanishing at zero, using two more derivatives. For \(|l|\le e^{\epsilon N}\) with \(\epsilon<1/24\) we have the same real bound for \(Q_l\). By interpolation from the real segment to a small fixed complex disk as in (TR12),
\[
        \sup_{|v|\le 4c_0}|Q_l(v)|\le C(1+|l|)^{-9/2}.            \tag{TC5}
\]
To obtain exponent \(3/4\) in that interpolation, truncate at degree \(m\) on the unit disk and use the equally spaced interval \([\gamma,2\gamma]\) with polynomial cost \(C_1^m\) independent of \(\gamma\). Balance \(C_1^m d\) and \((2\gamma C_1)^m\) at \(m=\lfloor\log(1/d)/\log(1/(2\gamma))\rfloor\), where \(d\le1\) is the normalized real bound. Taking \(\gamma\) small makes the resulting exponent \(1-\log C_1/\log(1/(2\gamma))\) at least \(3/4\). Use \(4c_0\le\gamma\). Larger \(d\) is harmless. Thus the sum of the retained modes times \(s^2\) obeys the first part of (TR2), with two angular derivatives. On the real interval the error of the retained modes is at most \(C s^2 e^{-(1/2-\epsilon)N}\), while the discarded true tail is at most \(C s^2e^{-5\epsilon N}\). This proves the assertion. Only finite trigonometric sums are used for the new caps.

An immediate illustration of the scale gaps allowed by (TR3) is one averaged cap (TC4) at each
\[
  s_j=\exp[-j\sqrt{\log(e+j)}],\qquad
  N_j=\lambda/(s_j^2\log(1/s_j)).
                                                                    \tag{TC6}
\]
Indeed use all sufficiently late tails after the fixed change of width and index. The log width gaps are comparable to \(\sqrt{\log(e+j)}\). The quotients \(N_j/(1+\log(s_j/s_{j+1}))\) are comparable to an eventually increasing \(N_j/\sqrt{\log(e+j)}\). In the infimum (TR3) the denominator for \(i\ge j\) costs at most \(C(i-j+1)\sqrt{\log(e+i)}\), whereas \(N_i/\sqrt{\log(e+i)}\) increases at least geometrically from some point on. Consequently \(K_j\ge c N_j/\sqrt{\log(e+j)}\), and \(\sum s_j^2 K_j\) diverges by comparison with \(\sum 1/(j\log(e+j))\). Thus (TC6) suffices for equality. The polynomial assertion (TC2) removes even the complex-disk part of the test.

## 2. Sparse real polynomial tests

For a polynomial \(P\) of degree at most \(n\) in \(u\) with \(L^1_\theta\) coefficients write \(\|P\|_{[s]}\) for its averaged norm as in (TC1). We will use
\[
  \sup_{|u|\le hs}\|P(u,\cdot)\|_{L^1_{\rm avg}}
          \le C(n+1)^3 e^{Cnh}\|P\|_{[s]}\quad(0<h\le1/2) .       \tag{TC7}
\]
To see the real bound on \([-s,s]\), scale to \([-1,1]\) and use the reproducing kernel of the first \(n+1\) Legendre polynomials for normalized measure. Its supremum is at most \(\sum_{j=0}^n(2j+1)=(n+1)^2\) since \(|P_j|\le1\) there in normalization \(P_j(1)=1\). The latter follows from
\(P_j(\cos t)=\operatorname{avg}_{\phi}(\cos t+i\sin t\cos\phi)^j\), by the generating series. Expand next in Chebyshev polynomials. Each coefficient norm is at most twice the preceding real bound. For \(|v|\le h\), \(|\cos(j\arccos v)|\le e^{Cjh}\) by the analytic branch near zero. This proves (TC7).

Choose \(P_j\) on the \(j\)-th interval within \(2Cs_j^2e^{-\lambda n_j}\) of \(H\) in averaged norm for all late \(j\). Put
\[
     L_j=n_j/n_{j-1},\qquad r_j=\varepsilon s_j/L_j
\]
with a sufficiently small fixed \(\varepsilon>0\). Successive \(P_j\)'s need not be related. Nevertheless
\[
  \|P_j-P_{j-1}\|_{[s_j]}
     \le C s_j^2 \big(e^{-\lambda n_j}
                     +(s_{j-1}/s_j)^3 e^{-\lambda n_{j-1}}\big).
\]
Here \(s_{j-1}/s_j\asymp\sqrt{L_j}\), \(L_j\asymp(\log(j+j_0))^{1/3}\), and \(\log n_j\asymp j\log\log j\) for large \(j\). These follow by taking logs of (TC2) and summing, using the last half of the indices for the lower bound. Apply (TC7) with \(h=16\varepsilon/L_j\). The exponential loss is at most \(e^{16C\varepsilon n_{j-1}}\). The remaining fixed powers of \(n_j,L_j\) are \(e^{o(n_{j-1})}\). Thus for some \(c>0\)
\[
    \sup_{|u|\le16r_j}\|(P_j-P_{j-1})(u,\cdot)\|_{L^1_{\rm avg}}
                          \le C r_j^2 e^{-c n_{j-1}} .           \tag{TC8}
\]
The radii eventually decrease by factors at least two. Cauchy and summation of (TC8) show
\[
             \sup_{|u|\le8r_j}\|P_j''(u,\cdot)\|_{L^1_{\rm avg}}
                                                       \le C .
\]
The first fixed polynomial has a finite contribution, bounded by (TC7) and its averaged real bound for that fixed start.

For the two lower coefficients we need no data at the center. Use the real interval \([-r_j,r_j]\) and its normalized measure. The polynomial \(P_j(0)+uP_j'(0)\) has averaged norm at most
\[
    C r_j^2+C(s_j/r_j)s_j^2 e^{-\lambda n_j}\le C' r_j^2
\]
by the bound on \(P_j''\) and \(H=O(u^2)\). Taking zeroth and first moments bounds \(\|P_j(0)\|_1+r_j\|P_j'(0)\|_1\) by \(C r_j^2\). This gives the first inequality of (TC4) on width \(r_j\). The error on that interval is at most \(C r_j^2 e^{-\lambda n_j/2}\) by restriction. Apply §1 with \(N=\lambda n_j/2\).

For these new widths \(c_0 r_j\) the log gaps are \(O(1+\log\log j)\). For \(i\ge j\) the denominator of (TR3) on the \(j\)-th tail is at most \(C(i-j+1)(1+\log\log i)\). The sequence \(n_i/(1+\log\log i)\) grows at least geometrically eventually. Thus the effective index \(K_j\) is at least \(c n_j/(1+\log\log j)\), and
\[
   \mathscr B\ge c\sum_{j\ {\rm large}}
        \frac{1}{j(\log j)^{2/3}(\log\log j)^2}=\infty .          \tag{TC9}
\]
This proves (TC2) by (TR4). The same argument even permits \(L_j\) defined by the ceiling rule in (TC2) with factor \(\sqrt{\log(j+j_0)/\log\log(j+j_0)}\). The log gaps and \(\log n_j\) are still of the indicated orders. The last sum then has terms comparable to \(1/(j\log j\log\log j)\). We make no optimality assertion about the largest permissible gaps.

## 3. A running cost using averaged transverse errors

For the true wall, let \(C_n\ge2\) be nondecreasing numbers sufficient for
\[
  E_{l-1}(s)
     \le C_n^{l+1}[l!\log^l(e+l)]^{1/2}s^l
                 \quad (3\le l\le n,\ 0<s\le s_*).              \tag{TC10}
\]
Use a fixed sufficiently small \(s_*>0\) in the chart. The least running values are finite for every finite \(n\) by smoothness. We claim
\[
       \mathcal E^2\le C\exp\left(-c
                \sum_{j\ge2}\frac1{j\,C_{2^j}^2}\right) .        \tag{TC11}
\]
This applies to any finite initial sum with just the corresponding costs supplied, still under (TR1) at all orders. Constants are uniform with the low graph, field and path priors. In particular no prescribed cost is needed for derivatives in the angular direction above the fixed low-order norm. The running estimate does not replace (TR1) by a finite Taylor test.

Take a dyadic \(n=2^j\) sufficiently large and good in the sense \(n\ge C_n^8\). For that fixed order and every \(i\ge0\), put
\[
        s=s(i)=\frac{\delta\,2^{-i}}{C_n\sqrt{n\log(e+n)}} .
\]
At the chosen width let \(Q_l\) be the Legendre projection of \(H\) onto polynomials of degree less than \(l\), acting in \(u\) alone. On \(|u|\le8s\) the operator norm from the averaged real \(L^1\) norm to \(L^1_\theta\) is at most \(C_*^l\). This follows by the real kernel bound of §2 and the Chebyshev recurrence on the fixed complex disk. The \(Q_3\) contribution is at most \(C s^2\). By cancellation on degree less than \(l\),
\[
 \sup_{|u|\le8s}\|(Q_{l+1}-Q_l)(u,\cdot)\|_1
                                    \le 2C_*^{l+1} E_{l-1}(s).
\]
For \(3\le l\le n\), (TC10) gives
\[
  \frac{E_{l-1}(s)}{s^2}
  \le C_n^3\, l\log(e+l)
       \left(\delta\,2^{-i}
                 \sqrt{\frac{l\log(e+l)}{n\log(e+n)}}\right)^{l-2}
  \le [l\log(e+l)]^{3/2}(\delta\,2^{-i})^{l-2}.                   \tag{TC12}
\]
The last inequality uses one factor of the square root to absorb \(C_n^3\). Choose \(\delta\) sufficiently small. Summation bounds \(Q_n\) as in the first part of (TC4). The real error of \(Q_n\) is bounded by \((1+n^2) E_{n-1}(s)\) by the projection estimate. Hence the second inequality of (TC4) holds with \(N=c(1+i)n\).

By §1 these give a chain at each good \(n\) with effective index at least \(c'n\). Use the even and odd \(j\)'s separately to ensure the required start separation, which follows from monotonicity of \(C_n\). One of the two costs pays at least half the desired good sum. The discarded bad orders have \(\sum_{n=2^j<C_n^8}1/(j C_n^2)\le\sum_j 2^{-j/4}/j<\infty\). The bounded initial cutoff also costs a fixed constant. This proves (TC11).

## 4. A strict distinction between regularity tests

The distinction here concerns the function classes only. Consider in the tube the smooth graph
\[
  h(\theta)=\sum_{j\ge1} M_j^{-10j}\cos(M_j\theta),\quad
  M_j=2^{10^j},\qquad
  H(u,\theta)=u^2\sum_{j\ge1} M_j^{-10j}
          e^{-M_j^2 e^{-1/u^2}}\cos(M_j\theta),                  \tag{TC13}
\]
with \(e^{-1/u^2}=0\) at zero. The series in the heat parameter \(v=e^{-1/u^2}\) is smooth up to \(v=0\) since every fixed number of \(\theta,v\) derivatives has an absolutely summable majorant on \(v\ge0\). On both open sides it is analytic by normal convergence in complex neighborhoods where \(\Re v>0\). We have
\[
           |H(u,\theta)-u^2 h(\theta)|\le C |u|^2 e^{-1/u^2}.
\]
This yields (TC2) and bounded running costs (TC10). For the latter, maximize \(s^{-(l-2)}e^{-1/s^2}\) over \(s>0\) to get \(((l-2)/(2e))^{(l-2)/2}\), absorbed by \(C^l\sqrt{l!}\).

In contrast a joint two-variable Taylor remainder bound of type (10) fails at **every** angular base point in these local variables. At the adjacent derivative orders \(k=10j+4,10j+5\), the \(j\)-th harmonic in \(h^{(k)}\) has amplitude \(M_j^4,M_j^5\), respectively. One of the corresponding sine and cosine values has modulus at least \(1/\sqrt2\) at each point. Earlier harmonics have total amplitude \(O(jM_j^{3/2})\), since \((10(j-i)+5)10^{i-j}\le3/2\) for \(i<j\). Later harmonics have vanishing total amplitude since \(k-10i\le-5\) there. The Taylor coefficient of \(u^2(\theta-\theta_0)^k\) is \(h^{(k)}(\theta_0)/k!\). A joint bound of type (10) at degree \(k+2\) bounds this coefficient by
\(C_0^{k+3}[(k+2)!\log^{k+2}(e+k+2)]^{1/2}\), contradicting the indicated growth. Indeed take the limit on real rays in the remainder estimate to bound the homogeneous Taylor part on a real unit disk, then bound its coefficients with an exponential loss by real polynomial interpolation on a contained square. This comparison is also unchanged by analytic local chart changes with invertible linearization. For a graph transformation one may check at the level of formal coefficients as follows.

Put \(m_n=[n!\log^n(e+n)]^{1/2}\) for \(n\ge1\), \(m_0=1\). It is log convex by convexity of \(x\log\log(e+x)\) on \(x\ge0\) and log convexity of factorials. For positive \(d_i\) with sum \(n\),
\[
                m_k\prod_{i=1}^k m_{d_i}\le m_n m_1^k .
\]
In fact by log convexity the product is at most \(m_{n-k+1}m_1^{k-1}\), and \(m_km_{n-k+1}\le m_1m_n\). Normalize instead by \(m_n/m_1^n\). For the normalized weights the factor \(m_1^k\) disappears. Thus substitution of zero-constant formal series with coefficients bounded in each degree by \(C^{n+1}m_n\) is controlled, after division by normalized weights, by composition of convergent scalar majorants. The local formal inverse has the same coefficient class. Indeed write the inverse equation as its linear part plus higher terms composed with the inverse and apply the same inequality at each degree. A scalar majorant for the weighted coefficient sums solves \(Y=Cz+\sum_{k\ge2}C^{k+1}Y^k\), convergent at zero by the analytic implicit function theorem. Fixed linear maps only change the constants. Applying these facts to parametrization and inversion of the tangent projection proves the stated obstruction in other analytic graph coordinates as well. Thus the example separates the regularity hypotheses even with analytic open faces. It is not asserted to carry any physical mirror data.

The same strict regularity comparison occurs on globally legal radial geometries. For \(\omega\in S^2\) put \(v=\omega_x\), \(D(v)=1-v^2+e^{-1/v^2}\) with the same convention at zero, and take the positive radial function
\[
 \begin{split}
    r(\omega)&=b\exp\left(v+\epsilon v^2 g(\omega)\right),\\
    g(\omega)&=\sum_j M_j^{-10j}
                 \Re\!\left[\left(\frac{\omega_z+i\omega_y}
                              {\sqrt{D(v)}}\right)^{M_j}\right].       \tag{TC14}
 \end{split}
\]
Here the real part is taken **after** raising to the power \(M_j\). Take \(0<\epsilon\ll1\). Away from \(v=0\) this is real analytic, including at the poles. Indeed the modulus of the base is strictly less than one locally and the series of the two conjugate powers extends normally. Near \(v=0\) the factor multiplying each cosine is
\[
 \exp\left[-\tfrac12 M_j\log(1+e^{-1/v^2}/(1-v^2))\right].
\]
The argument of §4 gives smoothness, with \(g-h=O(e^{-1/v^2})\) flat along the entire circle. The radial material has connected interior and exterior and smooth connected one-sided embedded boundary. The ratio of the two radii at reflected directions is \(e^{2v}\). Thus their symmetric difference has positive volume. Their boundaries intersect transversely on the common circle, with an exposed common radial opening there.

In the actual meridian coordinates put \(x=v r,\ t=\sqrt{1-v^2}\,r-b\). Then \(u_v(0,\theta)=\sqrt2 b\), \(a_v(0,\theta)=0\). The upper fluid is \(a>H(u,\theta)\), with \(H=O(u^2)\). Replacing \(g\) by \(h\) produces a graph \(\widetilde H\) holomorphic in a fixed \(u\)-disk uniformly in real \(\theta\), by inversion of a uniformly analytic one-variable map with derivative \(\sqrt2 b\). This graph differs from the actual one by at most \(C u^2 e^{-c/u^2}\) near zero. In fact the two \((a,u)\) parametrizations at fixed \(v\) differ by \(O(v^2e^{-1/v^2})\), and their inverse \(u\) parameters differ by the same bound by the uniform real lower derivative bound. Taylor approximation of \(\widetilde H\) gives (TC2) and bounded costs (TC10). Yet (10) at any point of the circle would bound the coefficients of \(\log(r/b)-v\) in \(v,\theta-\theta_0\) by the composition and inversion result just proved. Its \(v^2\) coefficient is \(\epsilon h(\theta)\), already excluded. These are geometric comparisons only. No actual jet condition (TR1) is inferred for (TC14), and no nonuniqueness example follows from the geometry.

**edge-dual-odd**

# Critical circle jets. A uniform inequality for antisymmetric tests

Native Rethlas author note ED, 2026-12-21 UTC. This is a local Green-function estimate. The artificial boundary below belongs only to the local inverse.

## 1. Statement

Fix $b>0$, $K=1$, $t=\rho-b$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$, $z=a+iu$, $d=|z|$ and $M(a,u)=(u,a)$. Work in the circular tube $d<T$, with the genuine angular variable $\theta$ and with zero Dirichlet outer condition at $d=T$. The unitary conjugation $Y=\sqrt\rho\,U$ from volume $\rho\,da\,du\,d\theta$ to product measure and the Fourier expansion in $\theta$ give, for $-\Delta-1$, the operators
$$
 L_n=-\Delta_z+V_n(t),\qquad V_n(t)=\frac{n^2-1/4}{(b+t)^2}-1,\quad n\in\mathbb Z.
 \tag{ED1}
$$
Here $\Delta_z$ is the ordinary planar Laplacian. Write $N=|n|$. We fix $T$ sufficiently small in terms of $b$ so that $T<\min(b/4,1/8)$, $V_n\ge-C_b$ and $4/T^2>2C_b$. Then $\varphi=2-d^2/T^2$ has $L_n\varphi>0$. Testing by $v/\varphi$ in the ground-state identity
$$
 \int (|\nabla v|^2+V_n|v|^2)=
 \int\varphi^2|\nabla(v/\varphi)|^2+\int (L_n\varphi/\varphi)|v|^2
$$
for zero Dirichlet functions gives coercivity. Dividing by $\varphi$ gives the comparison principle on every subannulus as well. Let $G_n$ be the corresponding real Dirichlet Green kernel on the planar disk, equivalently the angular mode kernel after multiplication of the tube kernel by the two endpoint factors $\sqrt\rho$. It is invariant under simultaneous $M$ at both arguments by uniqueness.

Consider
$$
 v(z)=\sum_{j=0}^J c_j\left.\partial_{x_y}\partial_{t_y}^{\,j}G_n(z,y)\right|_{y=0},\qquad c_j\in\mathbb C.
 \tag{ED2}
$$
The estimate holds equally for every distribution near the center solving $L_nv=0$ off the center in the disk, smooth up to $d=T$ from inside away from the center, vanishing there, and satisfying $v(Mz)=-v(z)$ off the center. In particular odd point tests of any finite order are allowed. Singular distributions supported exactly at the center are ignored when taking norms on punctured regions.

Let $C_0\ge0$, $\lambda>1$, $A>0$, and put
$$
 \mathcal O_r=\{0<d<r,\ a<-C_0d^2\},\qquad
 \Phi_\lambda(d)=\frac{1}{d^2(\log(1/d))^\lambda},\qquad
 D_r(v)=\|e^{-A\Phi_\lambda(d)}v\|_{L^2(\mathcal O_r;da\,du)}.
$$
Thus the squared-norm density may be $e^{-\Phi_\lambda}$ on taking $A=1/2$. For $\ell=\log(1/r)$ set
$$
 E_r=1+\ell+A r^{-2}\left(\ell^{-\lambda}+\frac{\ell^{1-\lambda}}{\lambda-1}\right).
$$
There exist constants $c_b,C_b',\epsilon_b>0$ such that, for $0<R\le T/8$ and $0<r<\min(\epsilon_b R,1/(10^4(1+C_0)))$,
$$
 \sup_{R/2\le d\le2R}\bigl((1+RN)|v|+R|\nabla v|\bigr)
 \le \exp(C_b'E_r-c_b NR)\,D_r(v).
 \tag{ED3}
$$
Constants are independent of the number, order and coefficients of the poles and of $n$. The same constants apply when $T$ is further decreased subject to $R\le T/8$. We prove (ED3) for real $v$ with $D_r(v)\le1$. Division by $D_r(v)+\delta$ and passage to $\delta\downarrow0$ cover the zero-norm case. Real and imaginary parts give the complex case, with a harmless absolute factor.

We will only use the finite-order growth assertion
$$
 |v|+|\nabla v|\le C(v,n)d^{-m(v,n)}
 \quad\text{near }0.
 \tag{ED4}
$$
For completeness, a distribution of order $k$ locally at $0$ pulled back to unit coordinates on a ball of radius $d/4$ about a point of modulus $d$ has norm $O_v(d^{-2-k})$ on unit-ball tests of $C^k$ norm one. Hence it is bounded by the same quantity in $H^{-k-2}$ by planar Sobolev embedding. On the scaled ball the potential and all fixed derivatives are bounded for fixed $n$. Interior elliptic regularity on nested balls then gives (ED4), including the inverse length factor for the derivative. The gain from negative orders follows by applying $(1-\Delta)^{-1}$ on the plane to the equation with a cutoff, whose commutator costs at most one derivative, and iterating. Formula (ED2) defines such distributions, for example by the Dirichlet inverse on finite derivatives of point masses, or by transposition against the jets at zero of the smooth Dirichlet solution on a test function. In particular $D_r(v)$ is finite.

## 2. Exterior mass bound and holomorphic reduction

Put $d_0=r/10$ and $B=\max_{d=d_0}|v|$. For $N\ge N_b$ one has $V_n\ge\nu_bN^2$ with $\nu_b>0$. Then $B\exp(-\sqrt{\nu_b}N(d-d_0))$ is a supersolution on the annulus $d_0<d<T$, including the favorable contribution from the radial first derivative. For the remaining modes use $B\varphi$ as supersolution. By comparison with both signs of $v$,
$$
 |v|\le C_b B\exp(-c_bN(d-d_0)),\quad d_0\le d\le T.
 \tag{ED5}
$$
Here and below $C_b,c_b$ can change between occurrences. Interior estimates on balls of radius $cR/(1+NR)$ with small absolute $c$ yield
$$
 \sup_{R/2\le d\le2R}\bigl((1+RN)|v|+R|\nabla v|\bigr)
 \le C_b B e^{-c_b NR}.
 \tag{ED6}
$$
Indeed we may first take $r<R/10$. A ball of this size lies where $d-d_0\ge R/4$. On scaling a ball of radius $h<1$ with $Nh\le1$ to unit size, $h^2V_n$ and its derivatives are bounded uniformly in $n$. Thus the estimate follows from (ED5), absorbing $1+NR$ into a reduced exponential rate. Likewise,
$$
 |\nabla v|\le C_b(r^{-1}+N)B,\qquad 0.4r\le d\le0.6r.
 \tag{ED7}
$$

Let $\psi=\psi_n(t)$ solve $\psi''=V_n\psi$, $\psi(0)=1$, $\psi'(0)=0$. For the high modes this function is positive and nondecreasing on each ray starting at zero. The ray derivative of its logarithm obeys $g'=V_n-g^2$, $g(0)=0$, so lies between zero and $C_b(1+N)$ by comparison. For the finitely many remaining modes diminish $T$ in terms of $b$ to ensure positivity and a uniform logarithmic derivative bound. Thus on the disk
$$
 \psi>0,\qquad |\nabla\log\psi|\le C_b(1+N).
$$
Use $\partial=(\partial_a-i\partial_u)/2$ and $\bar\partial=(\partial_a+i\partial_u)/2$. For real $p=v/\psi$ the equation is $\mathrm{div}(\psi^2\nabla p)=0$. Consequently on the punctured disk
$$
 w=2\psi\partial p,\qquad \bar\partial w=-(\partial\log\psi)\overline w.
$$
In particular $|w|=\psi|\nabla p|$. Set $\beta=-(\partial\log\psi)\overline w/w$ on $0<d<r$, $w\ne0$, and set it to zero elsewhere. Then
$$
 S(z)=\frac1\pi\int_{|\xi|<r}\frac{\beta(\xi)}{z-\xi}\,dA_\xi,\qquad
 |S|\le C_b(1+N)r,\qquad H=e^{-S}w
 \tag{ED8}
$$
give a continuous $S$ and a holomorphic $H$ on $0<d<r$. Indeed translation continuity of the locally integrable kernel on bounded sets gives continuity, and $\bar\partial S=\beta$ distributionally. Mollifying $S$ proves $\bar\partial H=0$ locally away from $0$ by uniform convergence and $L^1_{\rm loc}$ convergence of the mollified right side. By (ED4), $H$ has at most a finite pole at zero. No bound on its order enters the constants.

Antisymmetry gives $p=0$ where $a=u$. Integrate $p$ along the circle $d=d_0$ starting at such a point and use the logarithmic derivative bound on $\psi$ to obtain
$$
 B\le C_b r \exp(C_b(1+N)r)\sup_{d=d_0}|H|.
 \tag{ED9}
$$

## 3. Reaching the two sides at the critical angle

The weight forces care with the angle near the origin. Put $\kappa=8(1+C_0)$ and
$$
 z=\Psi(\zeta)=\zeta+\kappa(1-i)\zeta^2,\qquad \zeta=X+iY,\qquad s=r/2.
$$
On $|\zeta|\le 2r$ this map is injective by the difference formula, its image contains $d\le r$ by the boundary argument principle, and $0.95|\zeta|\le d\le1.05|\zeta|$. Explicitly,
$$
 a=X(1+\kappa X+2\kappa Y)-\kappa Y^2,\qquad
 u=Y(1+\kappa Y+2\kappa X)-\kappa X^2.
$$
If $X\le0$ and $0<|\zeta|\le s$, then $a\le-|X|/2-\kappa Y^2\le-\kappa|\zeta|^2\le-(C_0+2)d^2$. If $Y\le0$ the corresponding bound holds on $u$. By oddness and preservation of $d$, the reflected observation region $M\mathcal O_r$ has the same weighted norm. Thus all these points, including both boundary rays of the first quadrant, have a ball of radius
$$
 h=\frac{c\,d^2}{1+Nd^2}
$$
in one of the controlled regions, with $c>0$ an absolute small constant. In fact the gradients of $a+C_0d^2$ and $u+C_0d^2$ are bounded by $2$ there. On this ball the modulus lies between $|\zeta|/2$ and $2|\zeta|$. The scaled interior $L^2$ to $C^1$ estimate and (ED8) now imply
$$
 \log^+|H(\Psi(\zeta))|
 \le C_b\left(1+Nr+\log\frac1{|\zeta|}
     +\frac{A}{|\zeta|^2\log^\lambda(1/(2|\zeta|))}\right).
 \tag{ED10}
$$
Here and below $\log^+0=0$. Indeed $|w|\le|\nabla v|+C_b(1+N)|v|$ is bounded at the center by $C_b h^{-2}$ times the unweighted $L^2$ norm on the ball since $Nh\le1$. This last norm is at most the exponential of $4A/(|\zeta|^2\log^\lambda(1/(2|\zeta|)))$. Finally $\log(1+Nd^2)\le Nr$. On the whole arc $|\zeta|=s$ one also has
$$
 \log^+|H(\Psi(\zeta))|
 \le \log^+ B+C_b(1+\ell+Nr)
 \tag{ED11}
$$
by (ED5), (ED7), (ED8) and $\log(1+Nr)\le Nr$.

## 4. Removing the pole without a loss depending on its order

Map the first quadrant $|\zeta|<s$ by $\xi=\zeta^2$ onto the upper half-disk of radius $s^2$. There the function
$$
 h_*(\xi)=\log^+|H(\Psi(\sqrt{\xi}))|
$$
is subharmonic. Let $g(\tau)$ be the right side of (ED10) evaluated at $|\zeta|=\sqrt{|\tau|}$ for $0<|\tau|\le s^2$, extended by zero outside this interval. It is integrable since
$$
 \int_0^{s^2}\frac{dt}{t\log^\lambda(1/(2\sqrt t))}
     =\frac{2}{\lambda-1}\ell^{1-\lambda}.
 \tag{ED12}
$$
Write $\mathcal P g(\xi)$ for the upper half-plane Poisson extension. Define
$$
 \omega(z)=\frac2\pi\arg\frac{1+z}{1-z}, \qquad |z|<1,\quad \Im z>0.
$$
This is the harmonic measure of the upper unit semicircle. Its values lie between zero and one. The side bound (ED10) and the arc bound (ED11) imply
$$
 h_*(\xi)\le\mathcal P g(\xi)+
 \omega(\xi/s^2)\bigl(\log^+B+C_b(1+\ell+Nr)\bigr).
 \tag{ED13}
$$
To justify the missing endpoint at zero, first cut out $|\xi|\le\varepsilon$ and add to the right side
$$
 C_{v,n,r}(1+\log(1/\varepsilon))\,\omega(-\varepsilon/\xi).
$$
This dominates the inner boundary data by (ED4), (ED8). All other sides have the required domination by nonnegativity and the specified boundary limits. The finitely many corner points can be omitted by adding arbitrarily small positive multiples of $\log(4s^2/|\xi-\xi_{\rm corner}|)$ on this bounded domain, applying the maximum principle, and then decreasing these multiples to zero. At each fixed interior point $\omega(-\varepsilon/\xi)=O(\varepsilon/|\xi|)$ as $\varepsilon\downarrow0$. This proves (ED13) for each finite pole before taking any supremum over tests.

At $d=d_0$, the preimage satisfies $|\zeta|\asymp r$ and $|\zeta|\le s/2$, so $|\xi|\asymp r^2$ and $|\xi|\le s^2/4$. Thus the harmonic measure factor in (ED13) is bounded by an absolute $\eta<1$. For $|\tau|\le c_1 r^2$ with small absolute $c_1$, the Poisson kernel is $O(1/r^2)$. Integrate (ED10) on that portion using (ED12) and $\int_0^{s^2}\log(1/t)\,dt=O(r^2(1+\ell))$. On the remaining portion use the uniform bound for $g$ there and Poisson mass at most one. This gives $\mathcal P g(\xi)\le C_b(E_r+Nr)$.

For preimages outside the open first quadrant, (ED10) already gives the same bound. Hence
$$
 \sup_{d=d_0}\log^+|H|\le\eta\log^+B+C_b(E_r+Nr).
$$
By (ED9), $(1-\eta)\log^+B\le C_b(E_r+Nr)$. Inserting this in (ED6) and choosing $\epsilon_b$ small enough to absorb the $Nr$ term proves (ED3).

## 5. Scope

The proof only needs control of the two curved sides to order $d^2$ with a fixed margin, plus the points outside their intervening quadrant on the inner comparison circle. It uses neither analyticity of a physical wall nor a replacement of the original PDE by its frozen symbol. The outer Dirichlet condition is used in (ED5). An arbitrary regular addition to the kernel cannot be silently inserted. The estimate for all finite odd tests is uniform, so it applies to their completion under the observation norm for the exterior observation map. It does not follow that a norm limit still has a pole of finite order. The borderline $\lambda=1$ makes (ED12) divergent, which locates the failure of this argument and does not itself prove impossibility. The symmetric low rows, the realization of a control by a physical wall, and any implication for a genuine matching obstacle require separate arguments.

**ring-low**

# Completing the full-circle moment estimate with the low jets

## 1. Conventions and ranges

Use a circle of fixed radius $b>0$ in $x=0$, $\rho=\sqrt{y^2+z^2}$, $t=\rho-b$, $z+iy=\rho e^{i\theta}$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$, $d=\sqrt{a^2+u^2}$. The physical frequency is 1. The real field times $\sqrt\rho$ has scalar Fourier equations
$$
        L_n=\partial_x^2+\partial_t^2
                    +1+(1/4-n^2)/(b+t)^2 .                      \tag{RG1}
$$
Choose a fixed disk $d<R_*$ small compared to $b$ with the first Laplace Dirichlet eigenvalue exceeding $2+1/b^2$ after shrinking further if needed for coercivity of $-L_n$ for every $n$. We can take $|t|<b/2$ and any further smallness in the preceding antisymmetric estimate. The disk is the meridional cross-section of the entire solid tube. Take its **zero Dirichlet** Green function for $-L_n$. Use the source region and radial weight
$$
  \mathcal H_r=\{d<r,\ a<-K d^2\},\qquad
  w(d)=\exp\big(-d^{-2}\log^{-\lambda}(e+1/d)\big),
                 \qquad \lambda>1,                               \tag{RG2}
$$
for a fixed $K>0$ chosen later and sufficiently small $r$. A constant positive multiplier of the exponent or a further fixed shrinking of the working radii makes no difference in the argument. For a real linear functional $D$ on finite derivatives at the origin, let $Y_D$ be that functional in the first argument of the Green kernel, viewed as a function of the second argument away from zero. Use as tests the span of
$$
 \partial_x\partial_t^j\quad(j\ge0),\qquad
 \partial_t^j\quad(0\le j\le4).                                  \tag{RG3}
$$
Only finite combinations are taken. By (RG1) this is exactly all antisymmetric jets and all jets through order four, modulo the equation. The odd tests give antisymmetric functions, the latter five symmetric ones. All exponents below use $|n|$.

For a fixed small working circle $d=R$ inside the disk, and $r$ sufficiently small depending on it, we claim the estimate
$$
    \|Y_D\|_{C^1(d=R)}\le C e^{-c|n| R}
                     \|w Y_D\|_{L^2(\mathcal H_r)} .             \tag{RG4}
$$
Here $C^1$ includes both ambient meridional derivatives. The constants may depend on the selected radii and $\lambda$ but are independent of the functional, its order and the Fourier number. The preceding antisymmetric estimate gives the odd case. It suffices to allow a loss $C_r e^{C_1|n|r}$ when separating the odd and the five other tests, where $C_1$ is independent of sufficiently small $r$. Indeed the odd proof has a fixed exponential gain in $R$ once $r$ is sufficiently small, and the symmetric component also has this gain by the same exterior-annulus decay.

## 2. Quantitative separation of the five symmetric tests

Write $v=Y_{D_e}$ with $D_e=\sum_{l=0}^4 A_l\partial_t^l$ on the seam, $A=(A_0,\ldots,A_4)$. In any annulus $c_0 r<d<c_1 r$ with fixed positive bounds the solution satisfies
$$
       \|v\|_{C^j}\le C_{r,j}(1+|n|)^{N_j}|A| .                  \tag{RG5}
$$
For this, against a smooth $L^2$ test supported in a slightly larger annulus use self-adjointness, coercivity and the equation for its inverse near zero. Interior estimates iterated through order six there cost at most polynomial powers of $1+|n|$, since the meridional potential and each fixed derivative have that bound. This first gives $L^2$ in the annulus and then (RG5) on a smaller one.

Conversely $|A|$ is bounded by $C_r e^{C_2|n|r}$ times the $L^2$ norm on $r/4<d<r/2$. Here is a direct estimate without taking any limit of singular expansions. Let $Z_l$ solve the analytic Cauchy problem for (RG1) with $Z_l(0,t)=t^l/l!$, $\partial_x Z_l(0,t)=0$. Then on $d<r$
$$
             |Z_l|+|\nabla Z_l|\le C_r e^{C_2 |n| r}.            \tag{RG6}
$$
For clarity, expand in $x$ as $\sum_{j\ge0}(-1)^j x^{2j}(\partial_t^2+V_n)^j(t^l/l!)/(2j)!$, with $V_n$ the potential of (RG1). On complex $|t|\le 2r$ use $j$ equally spaced analytic radii between $2r$ and a fixed sufficiently small radius $c b$ and Cauchy's derivative estimate. Each application costs at most $C(j^2+1+n^2)$. Divide by $(2j)!$ and use $(j^2+1+n^2)^j\le C^j(j^{2j}+(1+|n|)^{2j})$. On $|x|\le 2r$ the first sum is geometric for small $r$, the other bounded by an exponential series in $C(1+|n|)r$. Cauchy estimates on smaller disks prove (RG6). Now pair the distributional equation for $v$ with $Z_l$ times a smooth cutoff equal to one through $d=r/4$ and vanishing before $r/2$. The pairing gives $A_l$ exactly, and the commutator is controlled by (RG6). This proves the converse.

Take a disk $B_-$ of radius $c_3 r$ strictly within that annulus near the negative diagonal $a=u<0$. It lies in the measured region together with its reflection, for all sufficiently small $r$. We have
$$
     |A|\le C_r e^{C_4 |n| r}\|v\|_{L^2(B_-)}.                    \tag{RG7}
$$
Indeed propagate smallness from this disk to $r/4<d<r/2$ by a fixed number of chained three-ball inequalities on the enlarged annulus, with exponents independent of $r,n$. To check the uniformity directly lift to the harmonic function of four real variables
$$
          e^w e^{in\theta}\,v(x,t)/\sqrt\rho .
$$
Here $w$ is the extra coordinate in this formula only. It is harmonic by (RG1). On any ball centered at $w=0$ in the specified region the norm of this function is controlled by the meridian norm on the projected disk. Conversely the meridian norm on a concentric smaller disk is controlled by that ball norm, with only radius factors since the modulus is independent of angle. All local charts are uniformly comparable for small $r$. The squared ball norms of a harmonic function are log-convex as functions of log radius by the expansion in orthogonal homogeneous harmonics. Use balls with radii fixed multiples of $r$ and chains in one fixed longitude, taking finitely many to cover the scaled annulus. This gives for some fixed $\mu>0$ the bound
$$
 \|v\|_{L^2(r/4<d<r/2)}
    \le C_r \|v\|_{L^2(B_-)}^\mu
                   ((1+|n|)^N |A|)^{1-\mu}
$$
by (RG5). Combining with the converse to (RG5), and absorbing polynomial factors into $C_r e^{|n|r}$, proves (RG7), also when $A=0$.

On $B_-$ one has $2v=Y_D+Y_D\circ M$. Thus (RG7) bounds the coefficient size by $C_r e^{C_4|n|r}\|wY_D\|_{L^2(\mathcal H_r)}$. The full weighted norm of $v$ is at most $C_r(1+|n|)^N|A|$: on dyadic annuli in $d<r$, (RG5) costs only a fixed inverse power of the annulus radius by its proof with rescaled interior estimates and the global coercive inverse. The weight absorbs these powers. Hence the odd measurement is bounded with the announced loss by the triangle inequality. For the symmetric output at $R$ use (RG5),(RG7) at $d\asymp r$ and then exterior-annulus decay with zero outer data. Explicitly for $|n|$ sufficiently large, $L_n$ has potential at most $-c_b^2 n^2$. The positive comparison $\exp(-c_b |n|(d-r))$ is a supersolution for $-L_n$ on $d>r$. The maximum principle bounds each component by its inner supremum times this factor, and the gradient estimate on balls a fixed fraction of $R$ uses just polynomial losses. Bounded frequencies use coercivity or (RG5). This proves (RG4) by choosing $r/R$ small. The constants in the exponential losses preceding that choice are independent of $r$, unlike the unrestricted prefactor $C_r$.

## 3. A simultaneous real correction

Let $B$ be a real homogeneous solution in the physical tube $d<R_1$, $R_1>R$. In this chapter we use the conjugated field $B=\sqrt\rho\,B_{\rm phys}$, and the same convention for other real solutions. For each normalized Fourier coefficient $B_n$ the functional on tests determined by
$$
 \langle wY_D, X_n\rangle_{L^2(\mathcal H_r)}=-D B_n(0)
                                                                    \tag{RG8}
$$
has norm at most $C e^{-c|n|R}\|B_n\|_{C^1(d=R)}$. The pairing in (RG8) is real bilinear with real tests, extended by solving separately on the two real coordinates of the datum. Use Green's identity on $d=R$ between $B_n$ and $Y_D$, justified distributionally by a cutoff as for (RG6). Then apply (RG4). Consequently there is a bounded linear choice $X_n$ in the real closed span of the weighted tests, with the two coordinates paired by conjugation at opposite frequencies. The Cauchy circle norm here is bounded by $C\|B\|_{L^2(d<R_1)}$ by the usual fixed interior estimates for $B_{\rm phys}$ before taking Fourier coefficients.

Write $\mathcal H$ for the real Hilbert space of these closed spans in square-summable Fourier sequences, with $X_{-n}=\bar X_n$. By (RG8) we have a linear map $\mathfrak T:B\mapsto X$ into $\mathcal H$. For any $X$ in this Hilbert space let $\mathcal P X$ be the conjugated Dirichlet solution in the **whole original tube** $d<R_*$ with source $w X$, extended by zero outside the source region for the right side. In physical units the source is divided by $\sqrt\rho$ and $-\Delta-1$ is used. The variational inverse is bounded by coercivity and the angular decomposition. In particular its kernel near the middle of the tube is the real physical fundamental solution $\cos |X-Y|/(4\pi|X-Y|)$, with the corresponding smooth multiplier factors, plus a jointly real analytic correction there. Here $X,Y$ in the kernel denote spatial points only. To see the analytic bound one can subtract this fundamental solution, solve with its negative boundary value, and use analytic dependence of the latter on the interior source position with the bounded Dirichlet inverse and interior analytic estimates. All radii used for this assertion are strictly inside the larger tube. We can also use the physical Euclidean volume form directly, with the conversion of densities above.

Every derivative of $\mathcal P X$ at the seam from the side separated from the sources is obtained by differentiating the kernel under the integral. The next chapter proves the smooth and Taylor remainder estimates justifying this assertion. The meridional Fourier version gives (RG8), hence
$$
        B+\mathcal P\mathfrak T B
    \quad\text{has zero jets through degree four and zero
    antisymmetric jets to every order on the full circle}.          \tag{RG9}
$$
Here degrees count transverse derivatives. The missing higher normal derivatives are obtained from (RG1), since its potential is independent of $x$. All angular derivatives of these identities follow from smoothness. Only the **correction to an analytic reference**, not the desired total field, is made zero to low order. In particular (RG9) does not impose all the reflection-even coefficients at subsequent degrees.

**ring-wall**

# The graph and its actual Taylor cost at every point of the seam

## 1. Geometry and estimates for sources to one side

All distances in (RG1)–(RG9) are in the physical model. The comparison in this part is different from (AR3a). Use angular frequency **zero** for the real comparison, not frequency one. Set
$$
   (\partial_x^2+\partial_t^2+1+1/(4\rho^2))T=0,
       \qquad T(0,t)=\sqrt b\, t^2/2,\qquad T_x(0,t)=0 .           \tag{RG10}
$$
It is real analytic, even under $M$, with leading term $\sqrt b\,au$, cubic term zero. The sheet $a=h_0(u)$ of its zeros tangent to $a=0$ is analytic with $h_0=O(u^3)$, by the simple factor after dividing $T(uv,u)$ by $u^2$. The true physical comparison for the real field is $T/\sqrt\rho$. In a collar of this sheet choose the auxiliary boundary
$$
          h_-(u)=h_0(u)-\sigma u^2\chi(u),                        \tag{RG11}
$$
where $\sigma>0$ is small, and $\chi$ is a smooth cutoff between zero and one, identically one on a smaller strip and zero outside a compact substrip. All charts have a fixed margin within the tubular neighborhood; observation points are disjoint from the working collar. The real auxiliary domain is $a>h_-(u)$ there. Choose $K$ in (RG2) large enough that throughout the smaller strip $h_-(u)>-(K/4)u^2$ for $u\ne0$, and choose $r$ so small that the entire source region is on the excluded side. We may shrink the fixed strip and use the wider observation region $a\ge -(K/2)u^2$ near the seam in estimates.

For an integration point $Y$ in (RG2) put $s=d(Y)$. Its distance from this observation region near the seam is at least $c s^2$. Indeed $a+(K/2)u^2$ there is nonnegative and at $Y$ is at most $-(K/2)s^2$, and its spatial gradient is bounded. Each point $P$ of the seam has distance at least $s$ from $Y$. Differentiated kernels of $\mathcal P$ of each fixed order are bounded on this whole part of the closed half tube by a fixed polynomial in $1/s$. Thus $\mathcal P$ maps bounded subsets of $\mathcal H$ into bounded sets of all fixed smooth orders there. Weak convergence gives smooth convergence in each of these orders on smaller compact portions, by pointwise weak convergence and the next derivative bounds. This includes the seam by dominated convergence. The same properties hold in separated chart regions and for the trace on (RG11).

Define
$$
                   M_j=[j!\log^{\lambda j}(e+j)]^{1/2},
                         \qquad M_0=1.
$$
For every fixed derivative order $k$ the Taylor coefficients of a derivative of $\mathcal P X$ through degree $j$ at any $P$ have the bound $C_k^{j+1} M_j\|X\|_{\mathcal H}$ at degree $j$. The corresponding Taylor remainders after degrees $<j$ are bounded by
$$
             C_k^{j+1} M_j |Z-P|^j\|X\|_{\mathcal H}              \tag{RG12}
$$
throughout the indicated smaller observation tube. This applies to physical or conjugated kernels and to fixed local analytic coordinates. For each source point the kernel with those derivatives extends in the observation variable about $P$ to a complex ball of radius $c s$ with bound $C s^{-B_k}$. Use the real free kernel and the analytic correction described after (RG8), choosing the square root near its positive value. Cauchy estimates give both assertions before integration with majorant $C^{j+1}s^{-B_k-j}$ for the coefficients and for the remainder divided by the $j$th power of distance. In the remainder argument for distances $\ge c s/2$ use the fixed polynomial bound at the observation point as well as the individual Taylor terms, increasing $B_k$ if needed. For integration the fixed negative powers are absorbed by half the weight. For $v=1/s$,
$$
       \sup_{v\ge1} v^j\exp[-v^2/(2\log^\lambda(e+v))]
                           \le C^{j+1}M_j .
$$
Indeed up to $v=j^2$ bound the logarithm by a constant times $\log(e+j)$ and optimize an ordinary Gaussian, using $j!\ge(j/e)^j$. Above $j^2$ the exponential dominates $v^j$ uniformly for large $j$. Finitely many small $j$ are harmless. Cauchy–Schwarz now proves (RG12). The same bound on each smaller chart holds for real analytic solutions on a fixed neighborhood with a uniform bound there, by interior real analyticity and the analytic coordinate changes.

## 2. Division at the seam and conversion to tangent graph coordinates

Let $B$ be as in (RG8), sufficiently small, and in a smaller tube put
$$
                 Y=T+B+\mathcal P\mathfrak T B .                 \tag{RG13}
$$
The observation side in §1 is sufficient to define this expression even slightly behind the auxiliary boundary. By (RG9), $Y$ has all the comparison derivatives through degree four along the seam. In particular one can define the desired root as $a=u^2 z(u,\theta)$, by dividing
$$
             D(u,\theta,z)=u^{-3}Y(u^2 z,u,\theta).               \tag{RG14}
$$
Here $z$ is a graph parameter, not the longitudinal spatial coordinate. For bounded $|z|<K/2$, division is smooth by Taylor's formula in $u$ at fixed $z,\theta$ with integral remainder using the third derivative. The entire path in this formula lies in the observation set of §1: its first two coordinates are $(\tau^2 u^2 z,\tau u)$. Varying the first by just a factor $\tau$ would not have this property. One has $D(0,\theta,z)=\sqrt b\,z$, since $T$ has zero cubic term. On a smaller strip the implicit function theorem gives a unique smooth solution close to $h_0(u)/u^2$, with
$$
                 h(u,\theta)=u^2 z(u,\theta)
                      =h_0(u)+O(\|B\|u^4).                       \tag{RG15}
$$
The order follows by the fourth-order matching and the integral formula. The solution depends smoothly into every fixed smooth norm on the analytic input equipped with the larger-tube $L^2$ bound, by (RG8), the uniform kernel bounds and implicit differentiation. In particular $h>h_-$ off $u=0$ when $\chi=1$, for sufficiently small inputs. At $u=0$ the two walls have the same first jet. By (RG9) all the mirror-odd derivatives of $Y$ are zero on the circle.

Here are details that the graph satisfies the full **two-variable** pointwise remainder bounds at every seam point, in its physical tangent coordinates. In (RG14) use the integral of the third derivative in the argument of $Y(\cdot^2 z,\cdot,\theta)$ at $\tau u$ times $(1-\tau)^2/2$. The estimates (RG12) give for $D$ the same coefficient and remainder bounds at $(0,\theta_0,0)$ as functions of $(u,\theta-\theta_0,z)$. Indeed expand the fixed finitely many derivatives of $Y$ at $(0,0,\theta_0)$, multiply by the polynomial factors of the chain rule and substitute $(\tau^2u^2 z,\tau u,\theta-\theta_0)$. Terms discarded after degree $j-1$ are bounded by $C^{j+1} M_j$ times the $j$th power of the input length on a small box. There are at most exponentially many coefficients and the substitution is polynomial of bounded degree with no constant term. Integrate this bound on $0\le\tau\le1$.

To check the implicit estimate and the subsequent analytic chart change at once, add equations giving the two physical tangent coordinates $\xi$ by orthogonal projection of the point $(u^2z,u,\theta)$ relative to the seam point onto its physical tangent plane. Include the equation for its normal height. They are analytic, and together with $D=0$ their Jacobian in the unknowns $(u,\theta-\theta_0,z,\text{height})$ is invertible at zero. Indeed the projections of the two chart tangent vectors there are independent, and $D_z=\sqrt b$. The bounds just obtained apply to all these equations uniformly in $\theta_0$.

We detail a finite polynomial argument for implicit estimates with these bounds. Let $Q_j=\sqrt{j\log^\lambda(e+j)}$. Truncate each equation in all coordinates through degree $j-1$ for $j\ge3$. Its homogeneous terms of degree $2\le i<j$ have coefficient sum bounded by $C^{i+1} M_i\le C_1^{i+1} Q_j^{i-2}$: use $M_i\le Q_i^i$ and absorb the extra $Q_i^2$ into the exponential constant. Thus on complex balls of radius $c/Q_j$ the nonlinear derivative is small compared to the fixed Jacobian inverse for sufficiently small $c$. By contraction the polynomial system has a unique small holomorphic solution on $|\xi|\le c'/Q_j$, with bound $C/Q_j$, and identical Taylor coefficients to the actual smooth solution through degree $j-1$. On a smaller real ball the actual solution has size $O(|\xi|)$ and lies in the contraction region. The residual of the polynomial equations there is at most $C_2^{j+1}M_j|\xi|^j$, hence so is the difference of solutions up to a fixed factor. Cauchy estimation of the holomorphic solution supplies the same bound for its Taylor remainder since $Q_j^j\le e^{j/2}M_j$. Outside the smaller ball but in the fixed real chart, use the bound for the actual solution and the Cauchy bounds for every retained Taylor coefficient at this same truncation, absorbing the fixed radius ratios to the power $j$. Orders one and two follow by smoothness. In particular if the graph in these physical tangent coordinates is $\mathcal G$, then
$$
       |\mathcal G(\xi)-T_{j-1}\mathcal G(\xi)|
                   \le C^{j+1} M_j|\xi|^j,\qquad j\ge1.           \tag{RG16}
$$
All constants and the chart size may be taken uniform along this one circle. Orthogonal reflection gives the result on the second wall as well.

**ring-pure**

# Closing the full-circle real moment problem on a single physical material

## 1. Choice of the two domains used in the equation

Use the fixed central receiver, orthogonal circle, complete room doublet and three spectrally independent controls of **receiver**. We use the frequency-one unit incident $e^{iz_{\rm phys}}$. All phase choices in the eventual observation are exactly one. Replace its collar by the analytic sheet $a=h_0(u)$ of (RG10). This is the **real** comparison with angular frequency zero. The change has arbitrarily small $C^1$ norm if confined to a sufficiently narrow collar, since the tangent is unchanged. Restore the full two-level matrix by the three far controls, and fix this analytic collar and its positive margins. We denote the central physical domain of the fluid by $G_0$, the material by $C_0$. The wall in the working tube is a surface of revolution about the $x$ axis, with $\theta$ from $e_z$ toward $e_y$. The entire central material is not required to have a symmetry. The sampling shift can be chosen once in the visible cone before the working strip widths below. For any specified finite prefix of the original rays and both endpoints, take the working strips so small that all these points lie outside them. We keep the strict margin of the full visible segment, including each endpoint: locally by the tangent and uniform small first derivatives, away from the chart by the fixed clearance. Later attachments are far and avoid the required segment as in **receiver**.

Use (RG11) for the boundary of the **auxiliary** real fluid $G_-$, leaving every other portion as for $G_0$. The cutoff is supported in the analytic comparison collar and equals one on a smaller fixed band. Use sufficiently small $\sigma>0$ so the inverses described below are bounded. The actual physical fluid $G_h$, initially $G_0$, will carry the imaginary component. Its wall in this chart is $a=h_0(u)+h(u,\theta)$, where now $h$ denotes the displacement, not the whole graph in (RG15). Outside the strip use the same surfaces for both fluids, allowing the same finite-dimensional geometry parameters $z_f$ away from the strip. The two collared materials are spheres topologically, one connected fluid for each. On a single large sphere the two real unknowns $(F,G)$ are coupled by the real and imaginary coordinates of the ordinary **one** outgoing exterior operator on $F+iG$, with the usual forcing of the one incident wave. The components solve real Helmholtz on $G_-$ and $G_h$ respectively. This is a computational formulation. Only the solution of its full residual will be restricted to an actual exterior.

For bounded small $X\in\mathcal H$ prescribe on the inner boundaries respectively
$$
       F|_{\partial G_-}
          =\big(T+\chi_0\mathcal P X\big)/\sqrt\rho,\qquad
       G|_{\partial G_h}=0.                                      \tag{RG17}
$$
Here and in boundary specifications the inner boundary is meant, and the real datum is set equal to zero outside the collar. The term $T$ is taken exactly on $a=h_-(u)$, so is zero wherever $\chi=0$. The smooth cutoff $\chi_0=1$ near the seam has compact support where $\chi=1$. Choose the larger local Dirichlet tube of (RG1) first so that these supports are well inside it, and use the estimates there with the source region sufficiently small. The unshifted mixed operator is invertible by a small real form perturbation of the ordinary complex one, extending (RG11) by a fixed cutoff. This works also for small $C^1$ changes $h$. At the array stage the local inverse version in **cost16-plate** is used to make the choice before moving the distant pieces. Only smooth dependence on $X$ in fixed trace orders is needed, which was proved after (RG11).

The solution on the real side has a crucial local representation:
$$
        B=\sqrt\rho F - T-\mathcal P X                             \tag{RG18}
$$
is a homogeneous solution of the conjugated equation on the real auxiliary side near the seam, vanishing on the analytic boundary there. Consequently it extends to an entire fixed smaller tube $d<R_1$ as a homogeneous solution, with norm controlled by its original local $L^2$ norm. Here “entire” refers to all angles and both transverse sides inside this tube, not to unbounded space. This uses analytic elliptic Dirichlet regularity at a real analytic boundary with homogeneous data. To make the norm assertion precise one can first take analytic extensions of individual such solutions by analytic boundary regularity and use the following uniformity argument. In the Banach space of local $H^1$ solutions with zero wall trace, the sets extending through the seam to $d<1/l$ with $L^2$ bound $l$ are closed by weak compactness and interior estimates. Restrict to $l$ sufficiently large to stay in the chart. These countably many sets cover the space by compactness of the seam and uniqueness of continuation from the original side. By Baire and subtraction there is a ball at zero with a fixed extension and bound. Linearity and uniqueness give a bounded extension operator on a fixed tube. The $H^1$ norm on the original smaller region is controlled by $L^2$ on the larger by boundary Caccioppoli. This argument applies also to differences and derivatives satisfying the same zero trace condition. Use nested smaller tubes as needed. In particular the extension is compact in $L^2$ on one more strictly smaller tube by interior estimates. Choose $R_1,R,r$ in (RG4)–(RG9) in that order. The extension radius depends on the fixed auxiliary analytic boundary and the uncut region where $\chi_0=1$, not on the chosen value of $r$ or on $X$, since the homogeneous difference has zero boundary there.

## 2. Returning the real zero to the true domain

For the equations away from a zero compute
$$
          X'=\mathfrak T B,\qquad
          \widetilde Y=\sqrt\rho F
                     +\chi_1(\mathcal P X'-\mathcal P X).         \tag{RG19}
$$
Here $\chi_1$ is a smooth spatial cutoff equal to one on a smaller seam neighborhood and supported within the homogeneous difference tube where $\chi=\chi_0=1$. Only its values near the chart graphs are needed. In that neighborhood (RG19) equals (RG13), so use (RG14)–(RG15) for the zero graph. On the remainder of the strip use the nearby simple real zero of $\widetilde Y$, and denote the resulting displacement from $h_0$ by $h'$. The two constructions agree on the overlap by uniqueness of the nearby root. In these formulas $F$ is the actual mixed solution at the given inputs, subject to the auxiliary center convention below while building the map.

We spell out the domain issue. At the unperturbed center $\sqrt\rho F=T$ throughout the local chart and all displacements are zero. For all sufficiently small inputs and local solution errors, the central root on the narrower band is still strictly above $h_-$ when $u\ne0$ by (RG15). In the overlap and out to the ends of the support of $\chi_0$, the lower margin on compact subintervals off zero holds by continuity since $\chi=1$ there. Farther out, at $a=h_-$ the value is exactly $T(h_-(u),u)$ by (RG17). Its sign is opposite to $T_a$ there wherever $\chi>0$, and $T_a$ is uniformly away from zero on this remaining part for the fixed strips. For a perturbation close in $C^1$ the vertical derivative has the same sign and a fixed lower bound on its magnitude. Hence the zero is on or above $h_-$, at distance at most a fixed multiple of $\sigma u^2\chi$, with agreement at $h_0$ where $\chi=0$. This also proves the bound through the taper even without a positive lower bound on $\chi$. Smooth dependence of the simple root holds through the ends by extending the function from a smooth fixed half-chart in each required finite order and using the implicit function theorem there. No continued Helmholtz equation beyond this auxiliary boundary is needed. Thus the displacement is supported on this fixed closed strip and can be taken in a small neighborhood of zero in the space of $C^{8,1/2}$ functions supported there and vanishing together with their first transverse derivative at $u=0$. The resulting graph is smooth in space on all pieces by the preceding argument. In particular the trial graph for the imaginary equation may vary on a full open ball of this Banach space. Inclusion of the physical fluid in the real one is needed only at the returned zero.

The other equations are a finite output $Z$ including the actual entire isolated room matrix of the physical geometry minus the identity and both coordinates of $\partial_x(F+iG)$ at each finite scheduled endpoint. Also include the three real coordinates
$$
    q_G(P),\qquad \partial_u q_G(P),\qquad
                         \partial_\theta q_G(P),                 \tag{RG20}
$$
where $q_G$ is the physical normal pressure of the imaginary component on the actual graph. Use $P$ at $\theta=0$. Initially target zero in these three entries. They may be changed by an arbitrarily small amount after the regular-zero construction. Coordinates at fixed $u,\theta$ and the unit normal pointing into the fluid are used throughout. By boundary regularity these entries have continuous first derivatives under the graph pullback. The complete equation is
$$
                       X-X'=0,\qquad h-h'=0,\qquad Z=0 .          \tag{RG21}
$$
No artificial density is used in choosing the incident data or on the outer sphere. At a zero (RG19) equals $\sqrt\rho F$ in the chart, and $F$ is zero on the actual boundary there and everywhere else by (RG17). The actual fluid lies in $G_-$, with no volume source there. Restricting $F$ and using $G$ gives the unique physical total on that very fluid. Equation (RG9) supplies the full real mirror jet along the circle, and (RG16) controls both actual wall graphs on a common small disk at every point.

**cost16-plate**

# A finite illuminated receiver with the two real components on different domains

We use the ordinary plate and chamber estimates in **illumination**, **receiver** and **cost10-light** §3. This chapter gives the transfer to the mixed equations on a whole circular collar. It does not use a density assertion for the mixed equations. All plate realizations use just $p=e^{iz}$. The superpositions in the statement occur only on the central receiver used for the comparison.

## 1. Domains, local data and statement

Keep the physical Cartesian coordinates, frequency one, the reflection $M$, center point $P=(0,0,b)$ and meridional variables $(a,u)$ of the circular construction. Let $C_0$ be the fixed smooth central solid with the analytic wall $a=h_0(u)$ in a tube containing the whole circle, fluid on the increasing $a$ side. It may already have its three independent chamber controls as in **receiver**, with the restoration after the analytic collar change understood. Use a small closed parameter box for these controls, realized by smooth diffeomorphisms with supports disjoint from a slightly larger tube. Reserve a separate attachment patch. The additional plate controls are denoted by their shifts below. The entire argument permits a fixed finite number of other central parameter changes with the same support separation.

On the real component use $C_-$ with the wall
$$
               a=h_0(u)-\sigma u^2\chi(u),\qquad \sigma>0,          \tag{MP1}
$$
where $\chi$ is fixed, nonnegative, smooth and supported in the tube. The two solids are identical elsewhere. For instance take the map from the original fluid to this fluid which subtracts $\sigma u^2\chi(u)\chi_0(a-h_0(u))$ from $a$, with a fixed smooth cutoff one near the original wall and supported inside the chart. Leave $u,\theta$ unchanged. Its $C^1$ distance from the identity is at most $C\sigma$. For the imaginary component use $C_0$. A further small local change of its wall by a diffeomorphism of $C^1$ size $\kappa$ from the identity can be included as specified below. Put the identical array and identical attached positive-thickness pieces outside the central tube on both solids. The maps in the tube extend by the identity to all these geometries.

Write $F,G$ for the real-valued components on their respective fluids. The equations here use physical real and imaginary components. In particular multiplication by a complex constant need not commute with their solution operator. At a sphere enclosing the full arrangement impose the **single complex** boundary condition
$$
       (\partial_r-\Lambda)(F+iG)=(\partial_r-\Lambda)I,          \tag{MP2}
$$
where $\Lambda$ is the outgoing exterior Dirichlet-to-Neumann map at one. The components solve their own real Helmholtz equations in the interior of this truncation. Use zero wall conditions except for lifted data in the tube, in particular real data on the retreated wall and zero imaginary data. The lift can include the restricted value of a prescribed local real solution and a variable correction. Throughout, physical-data derivatives in variable regions are taken after pullback. On the central comparison $I$ can be a finite sum of entire incident waves. On the illuminated body $I=p$. The solution outside the sphere is $I$ plus an outgoing wave, so moving the sphere outward defines the same problem.

Choose nested fixed portions of the tube, allowing their closures to meet the true wall. Put the map changes and local sources in the innermost portion, leave a buffer to the artificial boundaries of the larger portions, and use a still larger unchanged central neighborhood whenever local estimates require it. We use lifts $w=(w_1,w_2)$ in $H^1$, supported there, and local real form sources
$$
       j(v)=\sum_{\mu=1}^2
              \int (j_{\mu,0}v_\mu+\mathbf j_\mu\cdot\nabla v_\mu).
                                                                    \tag{MP3}
$$
Use the sum of the $H^1$ lift norm and the $L^2$ norms of these localized source components. This includes a localized variational dual source by representing it on the local $H^1$ space, extending from the zero-trace subspace by Hahn–Banach if necessary. The data in (MP3) are already pulled back, so differentiability of moving distributions in a fixed physical norm is not a premise.

Here is the transfer assertion. Use the geometry, directions and admissible cap of **illumination**. Prescribe any fixed finite list of incident comparison directions $\ell_\nu$ with $-\ell_\nu$ in the positive-$x$ plate cap. Choose bounded smooth complex scalar functions $c_\nu$ on a fixed small parameter box with bounded first derivatives. Repeated directions and cancellations are permitted. For a given finite comparison take
$$
           I_{\rm alg}=p+\sum_\nu c_\nu
                           e^{i\ell_\nu\cdot(X-P)}.               \tag{MP4}
$$
The central comparison uses (MP1)–(MP3) with (MP4). For all sufficiently small $\sigma$ chosen using the central constants, and initially with $\kappa=0$, one can approximate its following outputs to arbitrary fixed accuracy by (MP1)–(MP3) on a single finite illuminated, thickened, connected family at $I=p$.

1. The unshifted values in the central tube and the other fixed central charts converge with any prescribed finite number of derivatives for smooth local data. This includes jets through each fixed order at the common seam, and fixed finite values or derivatives at separated fluid points. Pull back any moving central patches. Use the true physical points for exterior readings.
2. The response to the localized lifts and form sources is bounded uniformly in local $H^1$ and converges in operator norm to the corresponding response of the comparison. The **difference** of the two responses converges in any fixed smooth norm on smaller common charts, even over the whole unit ball in the indicated data norm. For individual responses to rough sources use smooth norms only where the data are separated or sufficiently regular. The difference estimate includes the chart of the sources.
3. The assertions include first control derivatives. For families of data use the indicated norms for their derivatives as well. The homogeneous response columns are real-linear in their incident inputs, including the two columns produced by an incident direction and $i$ times it. A nonzero prescribed lift or source is counted only once. An invertible comparison derivative for a finite system or a bounded-space system therefore persists if the remaining, geometric part of that system has the stated convergence in its required norm.
4. The full physical chamber projection and the three real reduced matrix entries converge, with first derivatives, in the sense of **receiver**. The geometry for these entries is the one used for the physical wall, with the indicated local changes if any. There is no second spectral condition on the auxiliary retreated wall. At a reflected exposed plate point the true mixed exterior value stays arbitrarily close to $p$ in the limits below, uniformly for bounded data and the chosen fixed collection of parameters. Thus one can leave a strict margin above $1/2$ in modulus.

The assertions concern the limit under successive choices of directions, large distance and positive thickness. At each prescribed tolerance the choice is finite. Local $H^1$ bounds for the zero-incident data operators and the smallness threshold for (MP1) can be fixed before the number and cost of the eventual finite approximation are known. No uniform bound for the entire exterior inverse as the enclosing sphere tends to infinity is assumed. We prove these statements next.

## 2. The standard central inverse seen from the tube

First use the ordinary **common** wall $C_0$ on both components. On a sphere enclosing the geometry use the real bilinear form obtained by taking the real part of
$$
         \int(\nabla U\cdot\nabla\bar v-U\bar v)
                     -\int_{\partial B}\Lambda U\,\bar v .
$$
Write $R_A$ for its zero-trace inverse with zero incident term on a geometry $A$. The same notation allows ideal open plates with zero trace in the screen energy space of **receiver**. All fields in the following local estimates are real two-vectors when convenient. Denote by $T_A$ the restriction of $R_A$ on (MP3) to $H^1$ on a fixed common portion $E$ containing the support of all local perturbations with a buffer. Use the same sources on any of these spaces, by the chart identification. Take $E$ slightly larger than the desired observation charts in this tube. Auxiliary outputs of $R_A$ at other separated places are allowed.

Let $C$ denote the central $C_0$ at the current values of the finite central controls. For an array $A$ with that center we will use
$$
     T_A-T_C\longrightarrow0,\qquad
     \|T_A\|+\|\partial T_A\|\le C_{\rm loc},                   \tag{MP5}
$$
in local operator norm, with convergence also of first derivatives. The constant can be taken to be the corresponding central bound plus a fixed allowance, by increasing distance and then decreasing thickness as needed. In a shift derivative $T_C$ is unchanged. The difference in (MP5) has the stronger smooth estimates in item 2 and the same convergence at separated observations. Here is the argument, including how the uniformity in sources is obtained.

**Ideal plates.** Use centers $c_j^*=P+(L+\delta_j)\omega_j$, scale $\sqrt L$, ellipses with parameters $\alpha_j$ and all the generic directions of **illumination**, including the conditions for the reflected centers. In the maximum array norm of that proof the interplate operator $T_{\rm pl}$ is bounded and $\|T_{\rm pl}^2\|\to0$. Thus $\mathrm{Id}-T_{\rm pl}$ has bounded inverse. The array sends to the central region a smooth incident field with norm at most a constant times the density norm. A response of the central receiver to such a field, scattered back to the plates, has array norm $O(L^{-1})$ times that norm. These estimates include one center-shape or bounded shift derivative as proved there, so the full feedback equation has a bounded inverse for large $L$. The constants of this step may depend on the chosen finite array.

For data (MP3) alone, the starting outgoing field $R_C j$ has norm controlled by the fixed central inverse on a bounded truncation. In particular on a sphere surrounding its source and receiver its value and first derivative are controlled by the source norm. Green representation on that sphere gives $O(L^{-1})\|j\|$ bounds, including every fixed number of spatial derivatives, at the plate regions. On the plane of a plate the $H^1$ test of its cut-off trace costs at most $C\sqrt L\,L^{-1}\|j\|$. By the single-plate estimate in **illumination** divided by $\sqrt L$, the added array input is $O(L^{-1})\|j\|$. It follows that the entire returning array has this size in array norm and the same order of smooth error is obtained in the central region after the ordinary receiver response. Differentiation of the central inverse, separated kernels and bounded feedback equation gives the same conclusion for first derivatives in the parameters. These estimates are for all inputs in the norm ball, with no compactness assumption on them. They prove (MP5) and its smooth difference estimates for ideal plates. In particular the chart difference has zero trace and is homogeneous there even for a rough input.

**Positive thickness.** At fixed $L$ use the disjoint tree of thin tubes to the positive side, rounded slabs containing the closed plates, and width-independent finite control motions of **receiver**. All changes are separated from the central charts needed here. The zero-extended energy spaces on a fixed enclosing ball have the weak-limit and strong-recovery properties proved there. In particular this uses zero capacity of the connecting curves and plate rims and zero traces on both sides of each open screen. The sphere forms, pulled back under the motions, have uniform bounded inverses for small thickness at this fixed $L$. We recall the operator-difference argument of **cost10-light** §3. If uniform convergence in (MP5) failed along thicknesses tending to zero, take a subsequence of parameters converging in their box and of unit inputs weakly converging in (MP3). The bounded solutions subconverge weakly. Tests by strong recovery sequences identify the weak limit with the unique ideal solution. The ideal solutions at the same varying inputs and parameters have this same weak limit. Their differences solve the homogeneous zero-trace problem in the common central chart. Interior and Dirichlet estimates on a slightly larger common chart therefore give convergence in every desired fixed smooth norm there, and hence the asserted local norm convergence. The same argument uses interior estimates at separated points.

For derivatives at varying inputs, first differentiate the pulled-back variational equations keeping the source fixed. The new right side contains the differentiated form applied to the undifferentiated solution. Its pairing with strong recovery tests converges because the coefficients have strongly convergent first parameter derivatives and the solution converges weakly. The uniform inverse gives the weak-limit conclusion also for the differentiated solutions. On the source chart the finite motions are the identity. On a moving but common central patch the differentiated difference has source given by the differentiated local coefficients acting on the already smoothly small difference. Local estimates therefore give smooth convergence there too. Input derivatives are handled by adding the original estimate on the differentiated input. This proves (MP5) and the asserted strengthened comparisons for the thickened array. The same proof works for finitely many higher derivatives when all the coefficient families and input derivatives involved are correspondingly bounded, but only first derivatives are needed here.

## 3. The one incident plane and the real response columns

For the ordinary total let $S_A I$ denote the zero-wall solution with incident $I$ and no local source on the common domain $A$. The fixed-plane comparison from **illumination** gives on each fixed central region
$$
 S_A p=S_C\left(p+
             \sum_j e^{i d\cdot P+i(L+\delta_j)(1+d\cdot\omega_j)}
                     (e^{i\alpha_j}-1)e^{-i\omega_j\cdot(X-P)}
                         \right)+o(1),\qquad d=e_z .              \tag{MP6}
$$
The errors are small through any prescribed fixed number of derivatives, with one control derivative, after taking $L$ large and then the thickness small. For ideal plates this is (I2) with the full feedback. The estimate at nonzero width follows by the same recovery proof, now for a fixed smooth incoming term. This is the only use here of superposition in the incident input of the ordinary solution.

One convenient way of obtaining (MP4) in $C^1$ uses only shifts of plates of fixed shape. At first allow repetitions of a direction and let $\alpha_j=\pi/3$, so $|e^{i\alpha_j}-1|=1$. For a real part $a(z)$ of any one of the desired coefficients as a function of controls $z$, choose an integer $N$ so $|a|/(2N)<1/2$ throughout their box. Increase $N$ further if needed so that the first derivatives of $a/(2N)$ have norm at most one. Use $N$ pairs of phases
$$
                       \pm\arccos(a(z)/(2N)).
$$
Their exponentials sum to $a(z)$. Do the same for the imaginary part with $\pi/2$ added to the phases. This permits smoothly parameterized cancelling pairs and simultaneous derivatives in arbitrary finitely many real directions. Perturb the repeated directions to distinct generic ones in the cap, taking $\omega$ close to $-\ell_\nu$. Choose each $\delta_j$ so that the coefficient phase in (MP6) is the specified one. Explicitly subtract $d\cdot P+L(1+d\cdot\omega_j)+\arg(e^{i\alpha_j}-1)$ from that phase, add a fixed integral multiple of $2\pi$ to make the central value bounded, and divide by $1+d\cdot\omega_j$. This denominator is bounded away from zero for the fixed cap after shrinking it if necessary. At fixed $L$ the integer is constant on the parameter box. The shifts and their first derivatives are bounded independently of $L$. By continuity of the finite central responses, with derivatives, the error due to the changes of direction can be made as small as desired before increasing $L$. The phase choices are real translations of the respective plates with their local attachments. The physical incoming term in this family remains exactly $p$.

In particular the difference $S_Ap-S_C I_{\rm alg}$ tends to zero to the stated tolerances. There is no requirement that a single arrangement send each summand separately into the central region. Taking affine coefficient functions near the parameter center controls their sum and any desired finite list of first response columns at that center. The constant in (MP5) can be taken independent of the size of this finite representation since the plate error there is made small after fixing the list. Bounds on $S_C I_{\rm alg}$ itself are, of course, needed for any claimed bounds on the absolute field.

## 4. Local inversion of the mixed return

Pull the real and imaginary domains back separately by the two maps in §1. They agree with the common geometry outside the fixed tube, so (MP2) is unchanged. On the common reference space the form is the ordinary real two-coordinate form plus a form supported in the tube. If $\Phi_\mu$ is the map on component $\mu$, write
$$
    J_\mu=|\det D\Phi_\mu|,\qquad
    A_\mu=J_\mu(D\Phi_\mu)^{-1}(D\Phi_\mu)^{-t}.
$$
The added functional at a field $x$ is
$$
  (Kx)(v)=\sum_{\mu=1}^2\int
     ((A_\mu-\mathrm{Id})\nabla x_\mu\cdot\nabla v_\mu
                              -(J_\mu-1)x_\mu v_\mu).             \tag{MP7}
$$
In this formula the maps are fixed on the plate attachments and do not involve the array. In particular $K$ factors from $H^1(E)$ into (MP3), with norm at most $C(\sigma+\kappa)$, and its parameter derivatives are bounded by the corresponding $C^1$ variations. The matrix formula uses just first spatial derivatives and pointwise inverses. The interpretation as a real-linear perturbation is essential.

Write $x$ for the pullback of the mixed total restricted to $E$. Denote the ordinary local form of the lift $w$ by $B w$, so in (MP3) it uses $\mathbf j_\mu=\nabla w_\mu$, $j_{\mu,0}=-w_\mu$. The lift is zero near the enclosing sphere and outside $E$. Subtracting it and solving the resulting common zero-trace equation gives the exact formulas
$$
 \begin{split}
    x&=(\mathrm{Id}+T_A K)^{-1}
           \big((S_A I)|_E+w+T_A(j-Bw)\big),\\
    U_{\rm pull}
       &=S_A I+w+R_A(j-Bw-Kx).
 \end{split}                                                      \tag{MP8}
$$
These hold for the central comparison as well. In the last term $Kx$ uses the *whole* field in the collar including the lift. The term $Bw$ uses the ordinary form only. Thus no boundary correction has been counted twice. Conversely a solution of the first line gives by the second the required full field with the exact traces and sphere condition. For arbitrary extra global zero-trace forcing one can first solve by $R_A$ and add that field to the ordinary response on both lines, proving existence and uniqueness on each truncated geometry.

By (MP5) take $\sigma$ and the allowed $\kappa$ small enough, before the choice of the actual finite array, that
$$
                         \|T_A K\|\le\tfrac12                     \tag{MP9}
$$
on all the comparisons and sufficiently accurate stages, with the same bound on the central solid. This is a Neumann series on the **fixed central portion**. For example take a bound for the ordinary central inverse there plus one. Then require (MP5) within this allowance by increasing the array distance and next decreasing thickness. The assertion does not compare the local perturbation to the norm of the inverse on the entire distant truncation. In particular it applies to the limit of ideal plates and then the thick bodies with the same smallness choice. There is no decoupling of the two coordinates at infinity.

Use $I=p$ on the array and $I=I_{\rm alg}$ on the receiver alone. In the common chart with the same data the first equation of (MP8) implies
$$
 (\mathrm{Id}+T_AK)(x_A-x_C)
     =(S_Ap-S_C I_{\rm alg})|_E
                          +(T_A-T_C)(j-Bw-Kx_C).                 \tag{MP10}
$$
Thus the difference is arbitrarily small in $H^1(E)$, uniformly for bounded local data. This holds with one control derivative, by differentiation of (MP10) and (MP5)–(MP6). For example the inverse derivative is
$-(\mathrm{Id}+T_AK)^{-1}\partial(T_AK)(\mathrm{Id}+T_AK)^{-1}$. For the operator on unit local data use (MP10) with zero incident terms. The absolute $H^1$ bound on $x_A$ follows from (MP8) by twice the ordinary bound on the right side. For the unshifted values one may equivalently use the already approximated central *mixed* total in (MP10). In particular the $S_C I_{\rm alg}$ contributing to this bound can be localized by the first line of (MP8), if only a mixed local approximation is given.

For the fixed smooth retreat, the difference satisfies homogeneous equations with the **same** local coefficients and zero boundary trace on the whole common chart. Local estimates therefore give convergence in any prescribed fixed smooth order on smaller charts from (MP10), even for arbitrary unit form inputs. Differentiating the difference equation on these charts gives the same conclusion, since the new right side is the derivative of the common coefficients acting on the already smoothly small difference. Pulling back the observations to the physical coordinates on each side preserves the comparison in the indicated norms. For central observations away from the tube and at separated endpoints use the second line of (MP8), the corresponding separated kernels in (MP5)–(MP6), and (MP10). For an endpoint in the common chart use the same interior estimates at its two true inverse images, with positive clearance in the respective domains. Individual derivative readings are taken away from rough sources. All bounds at any fixed finite set of such points may depend on their clearances. Off the seam the two maps are allowed to be different. In particular the proof does not evaluate both components at a common *pulled-back* point when the physical locations would then differ.

If the imaginary wall is also moved, (MP8)–(MP10) apply as stated in $H^1$ under (MP9). Smooth difference estimates in a changed chart require the corresponding finite coefficient bounds there. For rougher subsequent variations one may keep the inverse at the smooth unshifted mixed geometry, put the local form differences in the class (MP3), and use the chart estimates on that fixed geometry. More explicitly, let $\mathcal R_A^-$ be the mixed zero-trace inverse for the fixed real retreat and the unshifted imaginary wall. A new local form difference $\Delta B$ changes the equation by the source $-\Delta B\,x$. Its response in the unshifted charts uses precisely $\mathcal R_A^-$ and the preceding difference bounds. A bounded differentiable family of such form sources can thus be inserted before any local regularity argument. If solving this second change directly, the same local Neumann argument works for small norm of $\Delta B$. An assertion of arbitrarily high smooth estimates in a rough moving chart is not needed.


A further useful bound concerns the absolute local response from one component to the other. For zero incident term and rough real-component inputs only, the imaginary field on the original collar is homogeneous with zero trace. Its $H^1$ bound from (MP8) therefore controls every fixed smooth norm on the smaller chart at the smooth base, with the same bound for finite control derivatives supported off that chart. For inputs in the imaginary component alone the real field has the corresponding estimate on the retreated collar. In particular the support of rough sources in the forced component may reach the seam. Coupling on the sphere does not put a volume source in the opposite component. If a new imaginary-wall perturbation is handled by the fixed inverse and an extra imaginary source as above, this last smooth real estimate still applies. It also holds on patches separated from all rough data in the same component. These estimates use the ordinary local bounds plus an arbitrarily small array error and the fixed constant in (MP9).

One can include sources on additional common central patches disjoint from the attachment by using the union of finitely many buffered patches for the sources in §2 and keeping $E$ for the inversion of $K$. The same proof works with the data fixed after the central pullback. On such a moving patch a lift contributes its ordinary pulled-back form with the central coefficients there. The two configurations share that form, so the homogeneous difference argument and its differentiated version are unchanged.

For clarity, denote the mixed zero-lift, zero-source central total for incident $I$ by $S_C^- I$, with the imaginary map included if used. Denote its zero-incident response to the local data by $D_C^-(j,w)$. With $\pi_\nu=e^{i\ell_\nu\cdot(X-P)}$, the comparison in the two physical components is exactly
$$
      D_C^-(j,w)+ S_C^-p+
      \sum_\nu \big((\Re c_\nu) S_C^-\pi_\nu+
                      (\Im c_\nu) S_C^-(i\pi_\nu)\big).            \tag{MP11}
$$
Each summand is a pair of real fields on its respective domains. This follows immediately from (MP8) over the reals. Both columns for each direction survive the construction in §3. Interpreting $S_C^-(i\pi_\nu)$ as $iS_C^-\pi_\nu$ would generally change the problem. In particular the real datum in (RG17) is lifted once, including the prescribed trace of the angular-frequency-zero field $T/\sqrt\rho$ from (RG10). Its compactly supported extension in the fixed reference chart can be obtained by multiplying its boundary value by a fixed cutoff of the normal coordinate. For this application all the fixed finite orders of that trace and of its derivative in $X$ are bounded by the estimates after (RG11).

Here are details on the stronger differentiable comparison used in (RG18)–(RG21). Let $h$ range in a small ball of $C^{8,1/2}$ in the imaginary-wall chart. Use a fixed normal-coordinate or graph cutoff extension to define its map. Suppose the real data are the same on both configurations and all unlifted local equations are homogeneous. The $H^1$ difference estimate for the fields and the derivative estimate from (MP10) are uniform on that ball, including the operator norm for $h$-directions of norm at most one. Indeed the ordinary $T$ and $S$ in that formula do not move with $h$, and only the explicitly bounded $K$ and data need to be differentiated. On a fixed smaller chart the **real** difference has smooth fixed coefficients and homogeneous boundary data to every order, including after these differentiations. Thus the estimates are arbitrarily small to every prescribed fixed order there. The fixed extension bound for the zero-trace homogeneous remainder in (RG18) then applies also on the continuation region. On the imaginary chart the pullback matrices are uniformly $C^{7,1/2}$, as are their first variations in unit graph directions. Homogeneous zero-trace local elliptic estimates bound the $H^6$ norm on a smaller half-chart of the undifferentiated difference by its local $H^1$ norm. In the differentiated equation the extra source is the divergence of a product of the variation matrix with the gradient of that difference, plus a lower-order product. Its $H^3$ norm on this smaller chart is bounded by the same small quantity. On a further smaller chart the differentiated difference is therefore small in $H^5$, hence in $C^2$ up to the boundary. The physical pressure and its first tangential derivatives are recovered with the graph normal, first inverse Jacobian and their tangential derivatives, all uniformly bounded with their first variations. This proves the convergence required for (RG20), also in operator norm for the infinite-dimensional graph directions. One can obtain the asserted differentiability in the same norms by applying these estimates to difference quotients after the $H^1$ differentiation, since the variable coefficients are continuously differentiable in their indicated norms.

## 5. A separated reflected observation

Use a nonempty array, adding a cancelling group in §3 if necessary. On the ideal arrangement take $Y_j=M c_j^*$. By the generic conditions in **illumination**, a ball of fixed radius around this point is clear of all direct plates and the center for $L$ sufficiently large. At each such point
$$
       U_{\rm mix}(Y_j)=p(Y_j)+o(1),                              \tag{MP12}
$$
with an error uniform over any fixed bounded family of the indicated data and controls. Here both maps are the identity. For the ordinary incident part this is the estimate following (I2). More explicitly, each isolated plate has a distinct testing and incident tangential frequency in this observation, so (I1) gives $o(1)$. The array error is $o(1)$ in array norm and each kernel to the observation is bounded on this norm. These conclusions persist at bounded offsets and with any fixed finite number of spatial derivatives of the error, as the separated kernels after demodulation are modified only by smooth bounded amplitudes converging on the rescaled disk. The same reasoning applies to one shift derivative, including motion of $Y_j$. Equivalently, the error is a homogeneous field small on a slightly larger fixed ball and one can use interior estimates for the spatial derivatives. When differentiating a moving point the derivative of $p(Y_j)$ itself is retained.

To estimate the source term outside the support of the lift in (MP8), write $b_*=j-Bw-Kx_A$. Its norm stays bounded for the given comparison, by (MP8)–(MP10), also for each indicated derivative when the input derivatives are bounded. The contribution $R_A b_*$ at $Y_j$ for ideal plates is $O(L^{-1})\|b_*\|$. In fact the central outgoing field and the returning array have precisely these respective pointwise and array bounds by §2, and the observation kernels are separated. The proof works for the first parameter derivatives using $\|b_*\|+\|\partial b_*\|$. Constants in this reflected estimate can depend on the entire list of directions and comparison amplitudes. The distance is chosen after this list.

At fixed sufficiently large $L$ take the positive-thickness approximants of **receiver** and choose a point on the exposed cap tending to a plate center, away from the attachment. Its mirror $Y_{j,\epsilon}$ remains in the own exterior on the exposed reflected wall with fixed clearance from the direct material. The compactness argument in §2 applies on this observation ball as well, with interior estimates and motion of the observation point. In particular the error from thickness tends to zero for the whole unit input ball of local sources, including first derivatives as above. It suffices to take a fixed cap point in the translated local slab chart, so the motion converges with first derivatives. Consequently the mixed exterior value at this point has modulus greater than $2/3$, say, through the final small parameter changes if the tolerances have been chosen accordingly. This test uses the true field on the shared fluid at the reflected point. It does not impose any homogeneous boundary data there.

## 6. The full chamber and the physical geometry

The geometry underlying this test is the chamber of the body with **imaginary** wall $a=h_0(u)+h(u,\theta)$, including the common attachments. At $h=0$ this is the central physical wall of §1. Let $A_{\epsilon,h}$ denote this body with finite plate placement and positive width $\epsilon$ and set
$$
       Q_{\epsilon,h}=MA_{\epsilon,h}\setminus
                              \overline{A_{\epsilon,h}}.
$$
For width zero in this section use only the original central chamber $Q_{0,h}$ without appendages. This convention for the chamber differs from the screen problem used for the scattering field.

At fixed large $L$ the positive-side array can be thickened and joined as in **receiver**. Take an attachment disk away from the spectral patches, working collar and observed segments on the positive protruding face. Choose a tree reaching the plates in $x>0$, outside the opposite body and disjoint from the protected regions and the reflected observations. It can exit through the clear positive side and branch outside the fixed central region. Each plate is entered away from its center. At this fixed configuration the branches can be separated by perturbing arcs, and a path can detour around each plate rim. Round the disjoint slabs, tubes and hubs at small positive width, containing the closed plates, with only the prescribed end-disk attachments. Each edge joins distinct connected subtrees, so the resulting solid remains ball-like with a single smooth boundary. The reflected additions to the room are connected to its outer wall on the negative side. Adding the two disjoint trees to the original union through disks preserves its single sphere boundary, including the transverse seam. Thus the common exterior stays connected and the reflected cap test of §5 is exposed. This describes the physical geometry. The same tree can be used on the computational real solid since it is unchanged there.

The control maps for the chamber can all be taken independent of width as in **receiver**. For the local graph this can be seen directly. In the circular tube write
$$
  a'=a-h_0(u),\qquad u'=u-h_0(a),\qquad
             \psi(v)=v-h_0(h_0(v)).
$$
Here $M$ exchanges $a$ and $u$. The displayed coordinate change and $\psi$ are diffeomorphisms in sufficiently small fixed neighborhoods since $h_0(0)=h_0'(0)=0$. Assume $h(0,\theta)=0$ and use support strictly inside this coordinate tube. In the original $(a,u,\theta)$ coordinates add the displacement
$$
    \big(\zeta(a')h(\psi^{-1}(u'),\theta),\
          \zeta(u')h(\psi^{-1}(a'),\theta),\ 0\big),             \tag{MP13}
$$
using a fixed smooth cutoff $\zeta$ equal to one near zero and extending the compactly supported terms by zero. On $a'=0$ the first coordinate displacement is exactly $h(u,\theta)$ and the second is zero. The opposite wall has the reflected displacement. The map fixes the intersection and is a diffeomorphism for small $C^1$ size. With $h_u(0,\theta)=0$ the right angle also stays fixed. This forward map depends linearly in displacement on $h$ and is equivariant under the reflection. There is no parameter differentiation of an inverse of a rough graph. Combine it with the supported central motions on both sides and the plate motions and their reflections. All are the identity near the outer sphere. The same ambient maps at all widths carry the room and preserve the topology and separation. In particular a pulled-back form derivative need cost only one spatial derivative of a direction in the graph.

Here are the operator details to include the infinite-dimensional directions in the spectral comparison. Work on a fixed enclosing ball $\mathcal B$ at the chosen $L$. In reference coordinates extend the Dirichlet spaces of all the chambers by zero. Use the shifted coercive form $a_z$ for $-\Delta+1$ and mass $m_z$ after the common ambient pullback, where $z$ collectively denotes the controls and graph. These are restrictions of forms with the same coefficients at every width for each $z$. The mass weight on the entire ball is bounded above and away from zero. Both forms have bounded first derivatives in unit control directions, in $H^1$ and $L^2$ form norm respectively. Their coefficient families are precompact in $C^0$ for the finite controls and a bounded small graph ball in $C^{8,1/2}$. Constants here may depend on $L$.

Let $R_{\epsilon,z}^{Q}$ be the shifted chamber inverse, viewed as an operator from $L^2(\mathcal B)$ to $H^1_0(\mathcal B)$, defined by $a_z(R_{\epsilon,z}^{Q} f,v)=m_z(f,v)$ on the reference chamber space. Then
$$
 \begin{split}
  &\sup_z\|R_{\epsilon,z}^{Q}-R_{0,z}^{Q}\|_{L^2\to H^1}
                                                        \longrightarrow0,\\
  &\sup_{z,\|\dot z\|\le 1}
       \|\partial_{\dot z}(R_{\epsilon,z}^{Q}-R_{0,z}^{Q})\|_{L^2\to L^2}
                                                        \longrightarrow0 .
 \end{split}                                                      \tag{MP14}
$$
In fact a weak limit of bounded chamber functions at vanishing width is supported on the closed central chamber up to the limiting disks and arcs of volume zero, and hence belongs to the original Dirichlet space by its Lipschitz boundary. Compactly supported interior tests there are eventually admissible. Along weakly converging bounded $L^2$ inputs and uniformly converging coefficients one gets weak convergence to the limit equation by those tests, strong $L^2$ convergence by compactness, and strong $H^1$ convergence by the energy identity and uniform coercivity. The solutions in the fixed limit chamber have the same strong convergence. A contradiction argument using arbitrary varying unit inputs proves the first assertion. For the second, abbreviate $R=R_{\epsilon,z}^{Q}$. Differentiating in the fixed space at that width and using symmetry gives for every $f,g$ on the enclosing ball
$$
       m_z(\dot R f,g)=\dot m_z(f,Rg)-\dot a_z(Rf,Rg).
$$
Subtract the same formula at width zero. The first line of (MP14) and the uniform form-derivative bounds give the second line including the supremum over directions, with no compactness of that set of directions required.

The central room has the isolated full doublet of **receiver** near shifted inverse eigenvalue $1/2$. Use a fixed isolating contour on a sufficiently small parameter neighborhood. Uniform boundedness of its resolvent follows by self-adjointness in $m_z$ and the gap, and persists by (MP14). Its projection thus converges in $C^1$ in operator norm and has exactly the limiting rank two. Project two fixed seeds independent after central projection, and normalize by the inverse square root of the two-dimensional mass Gram matrix. The resulting shifted inverse matrix in this frame converges with first derivatives. Invert it and subtract the identity to get the matrix of the Dirichlet Laplacian. In particular the three independent entries minus their target at eigenvalue one converge with first derivatives, including graph derivatives. There are no unexamined angular subspaces in this passage. The three central shape directions controlling these entries retain their rank, and pure plate shifts give zero derivative on the limiting central chamber since the shifts are supported away from it. There is no corresponding claim about the chamber of the auxiliary retreat.

For completeness the sizes of the chamber form derivatives and of the inverse on an isolating spectral contour can be controlled before taking distant arrays. The shifts in §3 and their first derivatives are uniformly bounded on a fixed cap compactly contained in the open hemisphere, by increasing the number of pairs as specified there. For each finite list take $L$ large enough to use disjoint motion cutoffs constant throughout the plate and its immediate attachment, with a transition width at least a fixed large constant and gradients as small as required. Translate the included portion of the tree together with each plate. The $C^1$ bounds are suprema over disjoint regions. This controls the form derivatives independently of the number of plates. The shift of the central graph and the other central motions already have fixed support bounds. The gap after (MP14) can be required to retain any fixed smaller central margin. On a contour in the spectral variable $\xi$ of the Laplacian the inverse form bound from $(H^1_0)^*$ to $H^1_0$, using the shifted energy norm, is then bounded by
$$
                \sup_{\lambda\in\mathrm{spec}(-\Delta_Q)}
                            \frac{1+\lambda}{|\lambda-\xi|}.
$$
This follows by expansion in the complete Dirichlet basis on the physical chamber. The ambient pullbacks have uniformly equivalent norms. The normalized frames can use fixed central seeds with zero extension and keep a fixed Gram margin by (MP14). These bounds are local in the selected parameter box and spectral window. The convergence rate in thickness can still depend on the entire fixed apparatus.

## 7. Use at a regular zero

Choose the central collar, support buffers and spectral controls first, then the small retreat and graph size by the central bounds in (MP9). After all local operators and tolerances have been set, fix the finite comparison and the required columns in (MP11). Realize them by the phase families of §3. First perturb directions, next take the distance large, then keep that distance fixed and take sufficiently small **positive** thickness. At every step use the same finite parameter box, shrinking it beforehand if needed. This proves the transfer with any required fixed accuracies for all the conclusions simultaneously. For very large coefficients the value of the central incident response and the list cost can enter the required distance and thickness. They do not enter the initial smallness threshold in (MP9).

To see precisely what is inherited, suppose the comparison system has a regular zero after choosing a square set of parameters, possibly including Banach variables. Suppose its remaining local operations at a neighborhood of that zero act continuously differentiably in the norms of the preceding field, continuation and chamber estimates. Then a sufficiently close transfer preserves a regular zero. Indeed precondition by the bounded inverse of the derivative at the comparison zero. Restrict first to a closed ball where the resulting derivative differs from the identity by less than $1/4$. At sufficiently small comparison error the transferred derivative differs by less than $1/2$ throughout that ball and the preconditioned center defect is less than half the radius. Subtracting the preconditioned map from the identity yields a contraction into the ball with invertible derivative of the residual at its fixed point. In this application comparisons are local on the small ball. The field estimates were uniform there, and continuity at the base point suffices for the derivative bounds of the subsequent operations after decreasing the ball. This argument applies as well when first approaching a regular comparison by finite responses and only then using illuminated plates, provided both errors are small in the stated system norms.

Finally suppose the actual fluid of the returned graph is contained in the real auxiliary fluid, the real field vanishes on the entire actual wall, and there is no forcing in this actual fluid other than the prescribed incident wave at the enclosing sphere. The imaginary component already has the actual Dirichlet condition. Restricting the real component and combining the two gives a single Helmholtz field there with zero wall trace and the single complex condition (MP2) at $I=p$. Uniqueness of the ordinary exterior Dirichlet problem identifies it with the physical total, including at the reflected point and the scheduled endpoints. This step requires no extension of the imaginary component through its wall. The transfer establishes neither density of the mixed comparison columns in a local solution space nor a zero of the nonlinear return by itself. Those are separate inputs to this application.

**ring-density**

# Local data for the actual mixed operator and finite completion

## 1. Independent approximations by the two quadratures of illumination

At the fixed central geometry use (RG17) with **homogeneous** inner data for the incremental fields in this section. Consider increments driven by an entire plane from a nonempty open cap, with both independent coefficients $1,i$. They are used only as real-linear columns. In general multiplication of a mixed response by $i$ does not give the response to an incident multiplied by $i$.

Use the real and imaginary working neighborhoods of the seam in $G_-$ and $G_0$, respectively, separated smooth boundary patches for the three control supports, and small balls about the observation points. The working neighborhoods can include the whole strip where the two walls differ, with room beyond it. For the local real and imaginary homogeneous Helmholtz solutions on these neighborhoods require zero trace on the respective walls. We claim joint approximation by the finite columns, in $L^2$ and hence in each fixed smooth order on slightly smaller neighborhoods, with both components chosen independently. They may include the zero targets near the controls and arbitrary local solutions in the observation balls. Use the same open cap as in **illumination**.

Here is the real duality proof. Work on a sphere enclosing the central body and those neighborhoods. Use the symmetric bilinear form on the real pair with sign $+$ on the first and $-$ on the second scalar volume form. The outer contribution is the real part of the complex **bilinear** Dirichlet-to-Neumann form for the pair on the sphere. It is symmetric by the outgoing exterior Green identity (or the spherical multipliers). This is just the real system tested after changing the sign of its second test coordinate. It is invertible by the small perturbation already noted. Represent a real $L^2$ annihilator by the inhomogeneous solution $(Z_1,Z_2)$ with these volume sources (incorporate the minus sign of the second source), zero inner traces and homogeneous outer condition. Outside the sphere $Z=Z_1+iZ_2$ is an ordinary outgoing Helmholtz solution. By symmetry, testing against the plane responses gives the real part of the free incident boundary pairing with $Z$. In detail, with outward sphere normal and outgoing map $\mathcal N$, this is
$$
               \Re\int_{\partial B} Z(\partial_\nu p-\mathcal N p).
$$
Since $\mathcal N$ is symmetric and $\partial_\nu Z=\mathcal N Z$ this is the real part of the ordinary Wronskian pairing. With the second coefficient it also tests its imaginary part. By the exterior representation with the free outgoing fundamental solution it is, up to the common sign convention, the far-field coefficient of $Z$ at the reversed direction, with the same nonzero incident centering factor for both tests. Thus the far field is zero on the opposite cap, hence on the sphere by analyticity. Rellich gives $Z=0$ outside the sphere.

Each real component now vanishes off the corresponding closed patches by interior continuation in its own fluid. For clarity choose the wall neighborhoods as thin bands in boundary normal coordinates containing the desired smaller neighborhoods, with transverse room on their sides and top. Removing such closed bands does not disconnect the remaining exterior: push paths in a slightly larger tubular neighborhood outward beyond their thickness, reconnecting endpoints away from the closed bands. The same proof works for the full circular strip and the disjoint control patches, and disjoint small interior balls can be bypassed in larger concentric balls. The auxiliary and physical sides can use separate paths. Thus the two dual components are supported on the patches up to the wall. Green's identity, or the weak equations using local target solutions cut off beyond those supports, then shows the annihilator vanishes on every such pair of local solutions. The dual fields have zero trace on the inner walls and zero extension on the artificial sides. This proves the claim by real Hilbert space duality. One may take the local solutions on any slightly larger neighborhoods for this argument and use ordinary boundary and interior estimates to upgrade accuracy on the smaller ones. For nonzero prescribed datum subtract the particular mixed solution with this datum and the prescribed incident before applying the approximation. The same procedure reaches arbitrary pressure jets (RG20) by local analytic Cauchy solutions on the fixed analytic chart. For example one can specify an analytic pressure with those jets in $(u,\theta)$ on the entire small circular strip, using $1,u,\sin\theta$, and shrink neighborhoods or the original strip if necessary. The analytic Cauchy solutions exist on a fixed thin tube by compactness and uniqueness.

## 2. Smooth residuals and the finite-dimensional defect

Here and until the physical approximation, work with local background data at zero displacement and zero new density, plus the true central operator for all incremental sources. Keep the finite spectral parameters $z_s$ supported away from the seam. At the auxiliary center prescribe $F=T/\sqrt\rho$ on the larger real chart, $G=0$ in the corresponding imaginary chart, zero on neighborhoods of the spectral-control supports and zero endpoint readings. These are **local unshifted data**, not a putative plane-wave solution. They meet (RG17) at $X=0$, and are held fixed under $z_s$ until the approximate physical realization. All incremental mixed inverses, the shape displacements of the actual wall, the room spectrum and the plane response columns are computed on the actual controlled central geometry. At this auxiliary center $X=h=0$ is a solution. In particular the mixed imaginary component can be zero at the auxiliary center only because the approximation has not yet been made.

We specify the local response construction to make the regularity and approximation requirements clear. Pull $G_h$ back from the physical wall to $G_0$ by $a\mapsto a+\chi_a h$ in the strip, with a smooth cutoff one near the graph and supported in the larger working tube. The real side is fixed there. Use a smooth trace lifting $W(X)$ for the real datum increment in (RG17) supported in the working neighborhood. It depends linearly and compactly on $X$ into each required fixed smooth order by the kernel bounds. If $L$ denotes the mixed unshifted operator and $K_h$ the old minus new variational difference on the imaginary component, then the local and separated response is obtained from
$$
       Y=Y^0+W(X)+ L^{-1}\{K_h Y-L W(X)\}.                      \tag{RG22}
$$
Here the inverse has homogeneous boundary data, $LW$ denotes the form on zero-boundary tests, and only $Y$ on the support of $K_h$ is required on the right. The prescribed base datum is included once in $Y^0$. The response in $H^1$ on a fixed larger chart follows by inversion on the support, since the form norm of $K_h$ is $O(\|h\|_{C^1})$. The inverse uses only the bounded map from supported form sources to local $H^1$. Dependence on all inputs is smooth there, with the analogous statement for the separated readings. On the **real** side the solution is homogeneous with the given smooth trace near the entire strip. This follows also with the auxiliary local background by subtracting the local lift equation. All prescribed smooth local bounds there and their first parameter derivatives follow by local real Dirichlet estimates with compact trace lifting and the local variational norm. On the imaginary side use the actual pulled-back boundary estimates in the $C^{8,1/2}$ chart, in particular for (RG20). These statements need no uniform high derivative bound on an arbitrary unknown global shape. The three entries of the complete isolated spectral projection use the transverse-pair pullback of the preliminary chapters. One can use the forward extension in **arc-induct** §3, or extend the two simultaneous Cartesian displacements by adding their fixed coordinate extensions near the intersection where both vanish on the common seam. Each extension is constant in the corresponding transverse coordinate with a cutoff. On the other sheet its trace is zero. Off the intersection use disjoint extensions. Thus the coefficients vary in the form norms with their first derivatives and the fixed contour and Gram normalization apply.

For the root map in (RG19), (RG18) is bounded on a larger tube and compact on the tube used for (RG8). This holds for derivatives as well. Use (RG12)–(RG15) near the seam and the simple root charts elsewhere. On the latter the recovered graph has all required fixed higher smooth bounds on bounded input neighborhoods, by the **real** estimates for (RG22) even when the other wall has just finite regularity. In (RG14) differentiating at fixed parameters uses only three additional derivatives in the field. Thus both $X'$ and $h'$ are smooth compact maps into the respective spaces locally, including bounded derivatives that are compact at a point. In particular composition in the simple-root charts can be taken with any finite number of spare field derivatives. This proves that (RG21) has a Fredholm derivative of index zero before any finite rows or columns, and is Fredholm with only finite change of index upon adjoining the finite rows and spectral controls.

We prove surjectivity with finitely many further real plane columns. First allow all cap plane columns at the auxiliary center. If a functional kills this augmented derivative, its parts on the two-component finite observations and (RG20) vanish by §1. Indeed take real target zero in the strip and vary the imaginary target and both targets in fluid balls independently, with no physical displacement, so the first two residuals have zero variation in the limit. In this argument the readings of the derivative are in the variables of (RG21), before solving for $h$. Varying a column leaves the actual graph fixed. Approximating imaginary increments near $P$ needs only a small patch there, disjoint from the observations. Similarly the three spectral controls at the auxiliary center affect the three matrix entries invertibly and leave all the local unshifted data fixed, so the functional has zero spectral part.

Next vary $h$ in the derivative at the center. Its effect on the response in (RG22) is zero, since the displaced field in the imaginary component vanishes on a neighborhood of the support. The second row is therefore the identity in $h$, and the remaining functional must have zero graph part. Only the functional on the $X$ equation could remain. Contributions of $X'$ to the derivative in $X$ have the form $\mathfrak T \dot B$ with $\dot B$ from (RG18), homogeneous with zero real auxiliary trace in a fixed seam neighborhood. They are norm limits of $X'$ contributions from the cap columns. Indeed approximate $\dot B/\sqrt\rho$ on a slightly smaller real patch by §1 with zero boundary trace. Smallness in the fixed real chart implies smallness of the extended difference in (RG8) by the extension bound, choosing the extension radius with room from the outset. This argument only requires the *local* approximation near the seam, as the graph component of the functional already vanished. Thus the functional kills the full derivative of $X'$ in $X$. Its action on the identity in $X$ must vanish as well. Surjectivity after finitely many chosen columns follows from finite codimension and closed range. Each selected column is realized at the algebraic center as the derivative of a canceling pair as in **illumination**, with the phases chosen before taking the real-linear mixed response.

Add finitely many continuous real linear normalization equations separating the finite kernel, vanishing at the auxiliary center. For example take independent coordinate functionals on the kernel and extend by Hahn–Banach. The augmented residual has an isomorphism at the center. The normalizations impose conditions only on allowed shape, density and finite variables within the construction. They introduce no physical source or variable incident coefficient into the returned problem.

## 3. True finite illumination and the limit of the equations

Use a small fixed ball so that the derivative of the normalized system preconditioned by the center inverse differs from the identity by less than $1/4$. The small ball is chosen with all interval, geometry, spectral and regularity margins. Only now approximate the local auxiliary background. At zero spectral displacement subtract the actual central mixed response to the unit incident plane with the given base real datum, and approximate the resulting local differences by §1. Use the fixed larger working patches, zero targets near the three control supports and endpoint readings as required. The differences have homogeneous trace there. Use the finite cap superposition to any required fixed smooth accuracy with first control derivatives as follows. Under small spectral motions the new source from pullback is the form difference supported where the full superposed field was made small. Invert on those patches and use the positive separation to the other working regions, differentiating this formula once in the controls. This gives uniform accuracy on the already fixed ball independently of the size of the superposition elsewhere. The canceling pairs used as variables already have their actual central incremental responses at each controlled geometry. Hence the same comparison holds with one derivative in them. Dependence on $X,h$ is handled by (RG22) and the local estimates following it.

Apply the finite realization and then positive thickening and connections of **illumination**, **receiver**, **cost16-plate**. The local mixed inverse on supported form sources, unshifted data and finite readings converge in the norms used for (RG22), including the requisite parameter derivatives. In the real chart where (RG18) is used all differences have zero trace there, so the analytic extension bound gives convergence in the input to (RG8). The same local estimates and smoothness of the zero maps transfer this convergence to the full equations and their first derivatives. The spectral entries on this ball converge with derivatives by the simultaneous pullback and the full two-level argument. In particular convergence of the mixed physical equations is required only near these controls and in these norms. Retain the independent exposed reflected point with actual modulus greater than $1/2$ as in the plate calculation. The new local sources in the mixed computation are bounded on the fixed central sets, so their additional distant field is small in the same calculation.

Take the approximations sufficiently accurate, the distances fixed and finite, and the thicknesses fixed and positive. Make the new preconditioned derivative difference less than $1/2$ and the center defect less than one fourth the ball radius. Contraction gives an exact regular zero of the actual augmented system. We may change the middle target in (RG20) to a fixed sufficiently small **positive** number $\epsilon$ by the same argument, keeping the other two zero. Hence the actual pressure is zero all around the circle in its real coordinate, is zero in both coordinates at $P$, and at $P$ it starts with $(1+i\epsilon)u$ in the physical wall chart. The coefficient one comes from $T_2=\sqrt b\,au$, the conjugation and the unit tangent, using (RG9). The sign of the real transverse derivative on the full circle is positive. The imaginary coordinate away from the prescribed point is not claimed to vanish. Smoothness of the physical wall follows from $h=h'$ and the real-chart bounds in every fixed order, because $X$ is in the indicated Hilbert space and the real datum is smooth by (RG12). No bootstrap of an approximate matching solution outside the real domain is being assumed.

By (RG21) this is one exact true physical body. All topology and the positive-volume margin persist by transversality and the fixed small neighborhoods on the final finite realization. The observation rays and the full isolated doublet are those of this material. In particular there are real mirror jets of **all** orders at **every** circle point with the actual estimates (RG16) on both walls. There is no equality on any visible open patch by the strict exposed test and the mirror equivalence. This construction is for each fixed $\lambda>1$. None of its upper constants or radii is asserted uniform as $\lambda$ tends to one.

**edge-dual-budget**

# One budget for all real mirror jets around a circle

Author supplement EB to **edge-dual-odd** and **ring-low**. We use the radial profiles of **sp11-budget** §3, with proofs of the profile estimates needed here. The only shape hypothesis in the transfer to a wall is the stated nondegenerate local root. Selection and physical realization of the homogeneous input are separate.

## 1. Data, normalization and the radial profile

Taylor order will be denoted by $m$, angular mode by $n$, and the upper index of a budget by $N\in\{2,3,\ldots\}\cup\{\infty\}$. For arbitrary positive finite numbers $B_m$ on $2\le m\le N$ put
$$
 \beta_m=\inf_{m\le l\le N} B_l,\qquad
 I_N=\sum_{j\ge1,\ 2^j\le N}\frac1{j\beta_{2^j}^2},
 \qquad b_m=\sqrt{I_N}\,\beta_m .                                  \tag{EB1}
$$
We assume $I_N<\infty$. The scalar $b_m$ is unrelated to the fixed circle radius $b$. By the first term $1\le b_m$ and $b_m$ is nondecreasing. With
$$
 \ell(t)=\log(e^e+t),\qquad y(t)=\log\ell(t),\qquad
 k(y)=\max(2,\lfloor\exp(\exp y)-e^e\rfloor)
$$
take $f(y)=b_{k(y)}^{-2}$ for $k(y)\le N$ and zero thereafter, extended constantly below $1$. It is nonincreasing with supremum at most one. On each interval $[y(2^j),y(2^{j+1}))$ it is bounded by $b_{2^j}^{-2}$ when that index is defined, and otherwise vanishes. The interval lengths are at most $C/j$, so $\int_1^\infty f\le C$ by (EB1).

Take $f_1=f$, with the following alternative for $N=\infty$. Since $f$ is nonincreasing and integrable, $vf(v)\to0$ by integration from $v/2$ to $v$. Choose $v_i\uparrow\infty$, $v_i\ge1$, with $v_i f(v_i)+\int_{v_i}^\infty f\le 2^{-i}$ for $i\ge1$, and set
$$
 f_1(y)=f(y)+\sum_{i\ge1} f(\max(y,v_i)).
$$
This increases the supremum and integral by at most one each, keeps monotonicity and gives $f_1(y)/f(y)\to\infty$ by counting the $v_i\le y$. Both choices below work with exactly the same uniform constants.

Define
$$
 \begin{split}
  g_0(y)&=f_1(y)+(1+\max(1,y))^{-2},\\
  g(y)&=\int_0^\infty e^{-v}g_0(y-v)\,dv,\qquad
  W(t)=\frac{g(y(t))}{\ell(t)},\\
  \Phi(T)&=T^2 W(T^2),\qquad w(d)=\exp(-A\Phi(1/d)),\quad A>0 .
 \end{split}                                                     \tag{EB2}
$$
Here $A$ can be fixed once, for instance $A=1$. The function $g$ is nonincreasing, at least $g_0$, locally absolutely continuous with $g'=g_0-g$ almost everywhere. Its supremum and integral on $[1,\infty)$ are uniformly bounded by integration in $v$ including the bounded constant extension. Thus
$$
 \begin{gathered}
  0\ge \frac{d\log W(t)}{d\log t}\ge-\frac2{\ell(t)},\qquad
  1\le\frac{W(t)}{W(q)}
        \le\left(\frac{\ell(q)}{\ell(t)}\right)^2\quad(0\le t\le q),\\
  \frac1{\ell(t)(1+y(t))^2}\le W(t)\le\frac{C}{\ell(t)},\qquad
  \int_1^\infty W(t)\,\frac{dt}{t}\le C.                          \tag{EB3}
 \end{gathered}
$$
For the ratio use $-1\le(\log g)'\le0$, and for the integral use $dy=dt/((e^e+t)\ell(t))$. In particular $\Phi$ is increasing, changes by bounded factors at fixed multiples of its argument, and $\Phi(T)/T$ increases beyond an absolute threshold. The floor in (EB3) gives $\Phi(T)/T\to\infty$ uniformly. We use the same $w$ for all angular modes and every derivative order.

## 2. Uniform estimate for the actual test space

Keep the true Dirichlet tube, coordinate conventions and modes of (ED1), (RG1), with opposite sign conventions on the two displayed operators. Take $K=C_0$ in the observed set $\mathcal H_r=\mathcal O_r$ of (RG2), (ED3). Use the norm $\|w v\|_{L^2(\mathcal H_r)}$. In (ED3) we may replace $E_r$ by
$$
  E_r(W)=1+\log(1/r)+A r^{-2}
            \left(W(r^{-2})+\int_{r^{-2}}^\infty W(t)\frac{dt}{t}\right)
     \le C\big(1+\log(1/r)+A r^{-2}\big).                         \tag{EB4}
$$
All constants in this replacement are uniform over (EB1). Indeed (ED4) still implies finiteness of the norm, by the uniform floor in (EB3). In (ED10) the weight term becomes at most $C A|\zeta|^{-2}W(|\zeta|^{-2})$, since moduli on the interior ball are between $|\zeta|/2$ and $2|\zeta|$. On the diameter after squaring, the corresponding singular majorant has integral on the positive half
$$
 C A\int_0^{s^2} W(1/t)\frac{dt}{t}
       = C A\int_{s^{-2}}^\infty W(q)\frac{dq}{q},
       \qquad s=r/2 .
$$
On the part $c_1r^2\le |t|\le s^2$ it is bounded by $C A r^{-2} W(r^{-2})$. These give exactly the two weight terms of (EB4) when estimating the Poisson integral in (ED13). The rest of that proof is unchanged.

For the five other tests in (RG3), the coefficients in (RG7) cost at most the additional uniform factor $\exp(C A r^{-2}W(r^{-2}))$ on the disk $B_-$ by (EB3), since $d\asymp r$ there. The contribution of those five tests to the weighted norm near zero is bounded by the polynomial losses of (RG5) times a common constant, by the floor of (EB3). Thus (RG4) remains valid with a common constant at any fixed sufficiently small $r\ll R$, with no change in its mode gain apart from a common reduction of the exponent. In particular the simultaneous real moment return $\mathfrak T_W$ of (RG8) satisfies
$$
  \|(\mathfrak T_W B)_n\|_{L^2(\mathcal H_r)}
       \le C e^{-c|n|R}\|B_n\|_{C^1(d=R)} .                       \tag{EB5}
$$
The test space to which Riesz representation is applied is defined separately for each weight. Its ambient $L^2$ space is common. Neither multiplication by a ratio of two weights nor equivalence of the completed test norms is needed.

## 3. One estimate for all moments

Set
$$
 L_m=\sqrt{m/W(m)},\qquad M_m=(m!)^{1/2}W(m)^{-m/2}
       \quad(m\ge1),\qquad M_0=1 .
$$
Here $L_m$ denotes a number, not the operator in (ED1). Uniformly for each fixed $\gamma>0$,
$$
 \sup_{T>0}T^m e^{-\gamma\Phi(T)}
       \le C_\gamma^{m+1} M_m\quad(m\ge0),\qquad
 M_m\le L_m^m\le e^{m/2}M_m\quad(m\ge1).                          \tag{EB6}
$$
The latter follows from elementary factorial bounds. The sequence $L_m$ increases and grows at most polynomially by (EB3). Thus $\ell(L_m^2)\le C\ell(m)$, so $W(L_m^2)\ge c W(m)$ by the ratio estimate, including the case $L_m^2<m$ by monotonicity. It follows that $\Phi(L_m)\ge cm$. For $v\ge1$, eventual monotonicity of $\Phi(T)/T$ gives $\Phi(vL_m)\ge c'vm$ with a common smaller constant covering the initial compact interval by (EB3) and $L_m\ge c>0$. Boundedness of $v\exp(-\gamma c'v)$ proves (EB6) for $T\ge L_m$, and $0<T<L_m$ is immediate. The case $m=0$ is direct.

## 4. Passage to the wall with uniform chart size

Use the actual observation side and the comparison of (RG10)–(RG15) in **ring-wall**. Replace $M_j$ in (RG12), (RG16) by $M_j$ of §3 and $Q_j$ in the polynomial proof by $L_j$ of §3. We spell out why the constants stay common.

The conjugated Dirichlet potential $\mathcal P_W X$ has source $w X$ on $\mathcal H_r\times S^1$ and zero elsewhere, with $X$ measured in the common unweighted $L^2$ norm via Plancherel. Denote a source point by $Y'$ and set $s=d(Y')$. The fixed margin between $a<-K s^2$ and $a\ge-(K/2)u^2$ gives physical distance at least $cs^2$ to every point in the smaller observation region, and distance at least $s$ to each seam point $P$. For each fixed derivative order $k$ the kernel has bound $C_k s^{-B_k}$ in the real region and on a complex ball of radius $c s$ about $P$, with $B_k$ finite and independent of the profile. This follows exactly from the local free kernel plus analytic correction after (RG8), taking the square root on its branch at the positive distance. The same statements hold in analytic local coordinates with common chart bounds. Consequently the kernel Taylor remainder through degrees $<m$, divided by the $m$th power of the distance from $P$, is at most $C_k^{m+1}s^{-B_k-m}$. For small distances this is Cauchy's estimate. For distance $\delta\ge cs/2$ the kernel value uses the real bound and each retained term uses $(C\delta/s)^j$, $j<m$, whose sum is bounded by $C'^{\,m+1}(\delta/s)^m$ in that range. Absorb $s^{-B_k}$ with half the weight by the uniform floor in (EB3) and use (EB6) for the other half. Cauchy–Schwarz over the fixed source volume proves (RG12) and its corresponding homogeneous coefficient bound for every $m$ with the new $M_m$, uniformly along the entire circle. All fixed smooth orders on smaller compact portions of the observation region have common bounds too. These estimates justify the differentiations in (RG8)–(RG9) by dominated convergence. An analytic input bounded on a larger tube obeys the same local estimates since $W$ is uniformly bounded above.

By (EB5) the response to the homogeneous input has common fixed-order bounds linear in the norm of that input. The smallness required in (RG13)–(RG15) can thus be chosen independently of (EB1). In (RG14) the divided function $D$ uses the weighted path $(\tau^2u^2 z,\tau u,\theta)$, $0\le\tau\le1$, and only a fixed finite number of derivatives. The error estimate through degrees $<m$ for the resulting equations follows from (RG12) by the same bounded-degree substitutions. In particular for $0\le i\le m$ one has $M_i\le C^{m+1}M_m$ by monotonicity and the common upper bound on $W$, so the discarded terms of total degree $\ge m$ have the required bound on the fixed small box.

For completeness the joint implicit step uses $D=0$ and the analytic tangent projection and height equations of **ring-wall** §2. In cylindrical graph coordinates one can simply use $D=0$ and height $u^2 z$. The origin Jacobian in the unknowns has uniformly bounded inverse by $D_z=\sqrt b$ and the independent tangent vectors. The polynomial truncation through degrees $<m$, $m\ge3$, has degree $i\ge2$ coefficient sums at most
$$
   C^{i+1} M_i\le C_1^{i+1} L_m^{\,i-2}
    \quad(2\le i<m)
$$
because $L_i\le L_m$ and $L_i^2$ is at most polynomial in $i$ uniformly. On complex balls of radius $c/L_m$ the nonlinear first derivatives are bounded by the sum of $i C_1^{i+1}c^{i-1}/L_m$, uniformly small for small $c$, using $L_m\ge c_0>0$. Inverting the constant linear part and using contraction gives a holomorphic solution for independent coordinates $|\xi|\le c'/L_m$, bounded by $C/L_m$. The true solution is $O(|\xi|)$ uniformly by the common low-order estimates, so lies in the contraction ball for these real inputs after decreasing $c'$. Its substitution error in the polynomial equations is at most $C^{m+1} M_m|\xi|^m$. The same bound, up to a fixed factor, applies to its distance from the holomorphic solution. They have identical Taylor polynomials through degree $m-1$. On the half-radius ball the Cauchy remainder of the holomorphic solution costs at most $C^{m+1} L_m^m|\xi|^m$. Outside this ball on the fixed real chart, the identical estimate follows by bounding the true solution and each retained coefficient using that same Cauchy radius. Apply (EB6), and use the common low-order bounds at the first two orders. Thus in either graph convention, writing $\mathcal G_P$ for the height and $T_{m-1}$ for Taylor truncation at $P$,
$$
 \sup_{P\ {\rm on\ circle}}
    |\mathcal G_P(\xi)-T_{m-1}\mathcal G_P(\xi)|
     \le C^{m+1}M_m|\xi|^m\qquad(0<|\xi|<d_*,\ m\ge1).           \tag{EB7}
$$
All constants, including $d_*>0$, are uniform under the common input bound. An orthogonal reflection preserves the estimate.

## 5. Running costs and a single normalization

Define $C_l^{\rm circ}$ as the least number at least two such that (EB7) holds simultaneously for $1\le m\le l$, with the right side replaced by
$$
    (C_l^{\rm circ})^{m+1}\,[m!\log^m(e+m)]^{1/2} |\xi|^m .
$$
We may impose both chart conventions simultaneously on a common disk. The purely transverse Taylor remainder at each $\theta$ is included by taking $\xi=(u,0)$ in the cylindrical convention. This also bounds the running cost in (TC10) of **sp16-transverse-cost** by choosing the actual transverse Taylor polynomial as an admissible approximant at all radii.

For all $l\ge2$, (EB7) gives
$$
 C_l^{\rm circ}\le C\left(1+g(y(l))^{-1/2}\right) .
$$
Indeed $W(m)^{-1}=\ell(m)/g(y(m))$, $\ell(m)/\log(e+m)$ is bounded and $g$ is nonincreasing. Hence for a single profile, used without changing the return at any later order,
$$
 \sup_{2\le l\le N}\frac{C_l^{\rm circ}}{B_l}
       \le C\sqrt{I_N}.                                           \tag{EB8}
$$
Here $g(y(l))\ge b_l^{-2}$, $b_l\ge1$ and $\beta_l\le B_l$. The physical field and graph must satisfy the common local assumptions in §4. No estimate on a global physical inverse follows from the local moment inequality alone. At $N=\infty$, the enlarged $f_1$ gives $b_l\to\infty$ and $g(y(l)) b_l^2\to\infty$, so $C_l^{\rm circ}=o(B_l)$. For either profile (EB3) gives $C_l^{\rm circ}\le C(1+\log\log(e^e+l))$, which on that same graph implies all the power-log bounds with $\lambda>1$, allowing the constants to depend on $\lambda$.

Conversely, whenever the independent hypotheses of (TC11) hold with common constants and a **uniformly positive** lower bound on the full reflected far-field discrepancy, these costs satisfy
$$
   \sup_{2\le l\le N} C_l^{\rm circ}/B_l\ \ge\ c\sqrt{I_N}.
$$
In fact the discrepancy bound makes the partial sums of $\sum_j (j(C_{2^j}^{\rm circ})^2)^{-1}$ bounded by (TC11), adding the first term separately. If the left side is $S<\infty$, monotonicity gives $C_l^{\rm circ}\le S\beta_l$ and hence $I_N\le C S^2$. This last assertion uses an actual physical lower bound and uniform continuation priors and is conditional on them. For a single fixed nonmatching material the same deduction uses its own constants.

## 6. Compactness for variable profiles

Here is a uniformity fact for coupling the local return. Fix once the geometry, $K,r,R$, and a larger radius $R_1>R$ inside the Dirichlet tube. Equip the real homogeneous inputs $\mathcal B$ on $d<R_1$ with the conjugated $L^2$ norm and view $\mathcal P_W\mathfrak T_W$ as a linear operator into $C^p$ on a smaller compact observation collar as in §4. At each fixed $p$ these operators form a relatively compact family in **operator norm**, even though the Riesz subspaces need not be identified for different profiles. The assertion includes restriction to the fixed auxiliary graph, and to other compact subsets separated from the source closure in the inner tube.

Indeed the restriction $B\mapsto B|_{d=R}$ including its ambient first derivatives is compact into the supremum norm by interior regularity on a larger collar. By (EB5) and Fourier coefficient bounds, the $\mathfrak T_W$ norm on the difference of two inputs is bounded uniformly by a constant times the distance of those restrictions in that norm. The potentials have uniform $C^{p+1}$ bounds on this unit input ball by §4. The restricted input unit ball is totally bounded, so for any tolerance we may take a finite input net in this restriction metric. At each of its points, potential values are precompact in $C^p$ by the uniform next derivative bound. A finite net argument gives total boundedness in operator norm. One may apply this simultaneously for all finite orders by a diagonal subsequence.

More explicitly, from any sequence one may also extract a subsequence of $g$ converging locally uniformly by the common Lipschitz and supremum bounds. Its limit has (EB3), including the integral bound by Fatou, and the same floor. The maps $\mathfrak T_W$ into the common ambient $L^2$ space have a weak operator convergent subsequence by boundedness and separability. Write $\mathfrak T_*$ for its limit and $w_*$ for the limit weight. For each fixed mode and finite test, $wY_D\to w_*Y_D$ in $L^2$ by (ED4) and the common floor. Thus (RG8) passes to the limit. The kernel against any fixed observation derivative, multiplied by the weight, also converges strongly in $L^2$ by the bounds in §4. The operator limit just obtained is therefore $\mathcal P_*\mathfrak T_*$ and retains the equation off the source, (RG9), (EB5) and all fixed-order bounds. Minimal norm of a limiting representative is neither required nor asserted. In particular one should not infer continuity of orthogonal projections onto the changing closed spans merely from pointwise convergence of the weights.

## 7. Using compactness with (RG17)–(RG22)

There is a convenient common-space form of the varying-profile equation. It avoids imposing any norm-continuity of the individual Riesz choices. Write $J=\mathcal P_W\mathfrak T_W$ and take an independent variable $B^0\in\mathcal B$ as in §6. In (RG17)–(RG21) substitute
$$
     \mathcal P X=J B^0,\qquad \mathcal P X'=J B,\qquad
     B^0-B=0\quad\text{in place of } X-X'=0,                      \tag{EB9}
$$
where $B$ is still the actual extension of (RG18). A zero of (EB9) gives the original zero with $X=\mathfrak T_W B$. Conversely any original zero gives one in (EB9) by taking $B^0=B$. No independent physical information is imposed. Only traces and local values on the closed real side and the indicated observation regions are required of the potentials.

The derivative properties transfer exactly. Denote all other variables, including any finite controls, by $y$. Write the derivatives of $B$ and of the remaining residuals after forming $X'$ in the original variables as $A_1 X+D_1y$ and $C_1 X+E_1 y$. The two linearizations are eliminations of the single system
$$
 (X,B^0,y)\longmapsto
   \big(X-\mathfrak T_W B^0,\ B^0-A_1 X-D_1 y,\ C_1 X+E_1 y\big).
$$
Eliminating the second variable leaves the original derivative plus an identity factor, up to bounded invertible triangular operations. Eliminating the first gives the derivative in (EB9) plus an identity factor. This preserves surjectivity, Fredholm properties and invertibility, including after adjoining the same finite columns. The same argument applies to a limit response in §6 using its bounded representative into the common ambient source space, when the original proof requires only the moment identities and bounds on that representative.

For clarity, the following is the uniform-selection implication of (EB9). Suppose each operator in the compact closure from §6 admits a finite control completion and regular local return with strict open margins by a proof using those identities and bounds. Suppose also that its realization for a fixed finite apparatus uses the smooth mixed responses and strict conditions of (RG17)–(RG22). Then only finitely many choices of the finite apparatus, neighborhoods and implicit inverse bounds are needed for the whole family. Indeed for each such fixed choice the residual and its variable derivative vary continuously in $J$ in the operator norms of §6, taking sufficiently many fixed smooth orders. In the extension (RG18), subtraction for two inputs leaves a homogeneous, zero-Dirichlet difference with the same fixed extension bound. This proves continuity there as well. Division near the seam uses the fixed integral in (RG14), since all the compared operators have (RG9). Thus the implicit contraction or regular-zero argument persists in a relative neighborhood of that response. A compact cover gives the assertion. If the auxiliary controls in a proof include fixing a finite supplement of kernel coordinates by affine equations, these coordinates can instead be fixed in the common variables after (EB9), or a fixed complemented subspace can be chosen at the regular zero in those variables. The argument is local for each member of the compact closure and requires no continuous assignment of apertures, columns, or source minimizers. This implication does not supply regularity of a physical zero by itself.

## 8. Verification of the uniform-selection hypotheses for the ring construction

Apply the preceding implication with **ring-pure**, **ring-density** and the physical approximation results used there. We record the dependencies because a new Fredholm inverse for every budget without compactness would not justify a common constant in (EB8).

Fix the central geometry, supports, prefix, tube radii and all unshifted charts there before taking a profile. The choice below (RG18) is independent of the weight, since only the equation and zero trace of the difference on the fixed auxiliary boundary determine the extension. Use (EB9) on the same strictly smaller homogeneous input tube for all responses. For **every** response in the compact closure in §6, $J B^0$ is smooth and homogeneous throughout the required real observation side. Its trace, its local values and every fixed finite derivative there have the common compactness bounds. In particular $B+J B$ satisfies (RG9) with the low-jet and odd-jet rows exactly as before. The original potential maps in (RG17)–(RG19) now occur only as $J B^0$ and $J B$. Thus (RG18) is still the homogeneous zero-trace difference, and (RG19) near the seam is $T+B+JB$. All the estimates in §§3–4 hold for these limit responses by the last paragraph of §6. For (RG22) the lift of $J B^0$ is compact into the required trace orders. Its norm and the operator norm of a difference of two such lifts are controlled by finitely many of the indicated operator seminorms on $J$. For the remaining maps, the local perturbations of the mixed inverse, the imaginary graph pullback and the three spectral constraints are exactly those of **ring-density** §2.

Here is a direct check of finite completion in (EB9). At the auxiliary center $B^0=h=0$, the derivative of the first two residuals has identity diagonal plus compact entries, by (RG18), (RG19), (RG22) and the common compact embeddings, also for limit responses. After adjoining finite rows and controls, consider a functional on the residuals annihilating all derivative columns, including all plane columns of **ring-density** §1. Real target zero on the strip, arbitrary imaginary pressure data and independently chosen observation-ball data eliminate the observation and (RG20) parts of the functional. The three spectral controls eliminate its spectral part. Since the imaginary response at the auxiliary center vanishes near the graph, varying $h$ now eliminates the graph part by the identity column. If $B^0$ varies, the induced $\dot B$ is a homogeneous extension with zero real trace on the fixed seam neighborhood. The same local mixed approximation gives plane-column limits for that $\dot B$ in the homogeneous input norm, by the extension bound of (RG18) with the fixed chart margins. Only this last neighborhood is needed, since all the other parts of the functional have vanished. The remaining functional therefore kills the induced $\dot B$ and must vanish on the identity column in $B^0$. This proves surjectivity after a finite choice of columns by finite codimension, without using any property of the representing source beyond the local properties proved in §6.

Now apply the finite kernel normalization in the common variables and the realization of **ring-density** §3 for that fixed response. In this application (RG22) only uses the compactly lifted local traces from $J B^0$, and the estimates for differences of (RG18) and for the root use the same zero trace and moment identities. The finite apparatus and nonzero thickness chosen at the regular zero are kept fixed when invoking its open implicit neighborhood in §7. The strict reflected test, isolated doublet margin, geometric clearances and smooth bounds therefore persist on this neighborhood. The small positive target for the middle entry of (RG20) can be chosen after the finite cover by taking the minimum of the permitted positive target radii about zero. Equivalently take the cover at zero target, retaining a product neighborhood in the target variable at each stage. This proves (EB8) on actual returned materials with common constants, conditional only on the physical chapters used in this application. The material may vary with the prescribed budget. The enlarged profile at $N=\infty$ needs just one material.

If the lower estimate of §5 is desired, at each center of this cover the exposed reflected test gives strictly positive full far-field discrepancy by continuation from infinity. This lower bound persists up to a fixed factor on a smaller neighborhood by continuity on a fixed enclosing sphere, using the physical mixed realization at its zero. Before selecting the finite cover take these smaller neighborhoods. The path priors of **sp16-transverse** §6 hold there as well. At the center choose the enclosing sphere and finitely many common-exterior paths from the visible axial neighborhood to a cover of that sphere, with compact clearance. These paths persist under the small graph and parameter changes. On smaller neighborhoods the same local field bounds hold on their compact tubes by convergence in the fixed realization and interior estimates. Refining the paths into ball chains and then using the finite cover gives common constants, or one can apply (TC11) separately on each member of that finite cover and take the worst bound. The uniform finite low-order chart and field bounds used in that inequality follow from the fixed neighborhoods, (RG22), the implicit graph bounds, and finitely many apparatuses. Hence, using (TC11), the normalized upper and lower bounds in §5 hold on that family, also for the weaker running transverse costs (TC10) alone. This comparison does not assert a uniform far-field gap for all physical materials.

**ring-close**

# Common geometry and the critical failure

Use the finite cover and derivative argument of **edge-dual-budget** on the equations just proved. The family of physical geometries may be taken to have compact smooth closure inside legal configurations. Indeed in each ball the solutions have uniform bounds into every fixed order for the real part near the chart by the fixed-domain extension, kernel and Dirichlet estimates for (RG22). The trial geometry has entered only through a bounded coupled solve, and the real equation has a fixed wall there. The returned zero graph then has the same uniform smooth control by (RG14) and the simple-root and taper arguments. Elsewhere the geometry uses only finitely many smooth parameters on compact closures. The contractions and neighborhoods can be chosen with strict intersection, spectral contour, visibility, positive-volume and separated exposed-test margins also on their closures. Smooth limits retain their topology and all equations of each fixed order by the transverse pullback, exterior inverse and local estimates. Thus there is no compactness assumption across growing finite prefixes.

Let $C_n^{\rm av}$ be the least running cost (TC10) with a common sufficiently small interval, taken to be 2 at $n=2$. Let $C_n^{\rm circ}$ be the cost in §5 of **edge-dual-budget**. By restricting to a meridian and using its Taylor polynomial,
$$
           2\le C_n^{\rm av}\le C_n^{\rm circ}.
$$
The two-sided estimates of that chapter now apply, using (TC11) and (EB8). The first summand in (EB1) is included in the lower estimate by hand since $C_2^{\rm av}=2$. For a single material without uniform priors the lower implication holds individually whenever (TR1) holds and the far-field difference is positive. If $I_\infty<\infty$ the one enlarged profile of (EB1)–(EB3) gives $o(B_l)$ on the same returned wall through all orders and also (RG16) for every $\lambda>1$. This proves the asserted equivalences. The fixed-budget material necessarily fails (TC2), even though every real mirror row vanishes on the whole circle. Indeed (TC3) applies to its true graph.

For general prescribed wave number $k>0$ and incident unit direction $d_{\rm inc}$ send the material point $X$ to $k^{-1}P_{\rm rot}X$ with $P_{\rm rot} e_z=d_{\rm inc}$ a rotation. Pull back the total with no amplitude factor. The scattered far-field column becomes $k^{-1}F_A(P_{\rm rot}^t\omega)$ in the stated normalization, and the chamber eigenvalue becomes $k^2$. Both graph sizes and the least costs change by fixed scale constants only. The model constructions use just one experiment.


**live-poles**

# The new odd bound with moving positive poles

We only need radii $0<t_l\le s_*\ll r$ and zero inner cutoff. In (ED2), in addition to finite jets of any order at zero, take an arbitrary finite sum of tests
$$
        \partial_x\partial_t^j\big|_{x=0,t=t_l},
              \qquad 0\le j<m_l .
$$
Use distinct positive $t_l\le s_*$, counting each radius once with maximum prescribed order. Put $\mathscr S=\sum m_l t_l^2$. Each pole is at $z_l=(1+i)t_l/\sqrt2$ in the $z=a+iu$ plane. The new estimate is (ED3) with an additional factor
$$
                           \exp(C\mathscr S/r^2),                  \tag{MV1}
$$
also with the substitution (EB4). All constants are uniform in the locations, number and multiplicities of poles. The term independent of $\mathscr S$ in the estimate may increase by a fixed factor. One may take $s_*=r/1000$ after shrinking $r$ in the original proof.

Indeed all comparisons on and exterior to $d_0=r/10$ still hold, as does integration starting at the diagonal point on that circle. The even potential and odd sources retain antisymmetry. The side estimates at the images under $\Psi$ of the two full rays and outside their quadrant are unchanged: these points use balls in the negative measurement region or its mirror, all disjoint from the poles. In (ED8) the pole set is finite. Define the bounded coefficient $\beta$ to be zero there as well. The holomorphic reduction on its complement gives $H$ with a finite pole at zero and poles of order at most $C m_l$ at $z_l$. Indeed, the local distribution given by transposition has order at most $m_l+2$ since a test right hand side in $C^{m_l+2}$ gives bounded derivatives through $m_l$ of its Dirichlet inverse by coercivity, interior Sobolev estimates and embedding. Terms from other poles are smooth in this argument. On scaling a ball of radius comparable to the distance $s$ from the pole, disjoint from the others for sufficiently small $s$, the distribution norm on unit-scale tests of that order is $O(s^{-m_l-4})$. Interior estimates on the scaled homogeneous equation and one gradient cost give $O(s^{-m_l-5})$ for $w$ and the holomorphic representative near the pole. All growth constants can depend on the finite test. This proves the required order bound with an absolute multiplier. The smallness of the radius at which the growth bound starts does not enter the rest of the proof.

In the upper half-disk argument of (ED13) put $\xi_l=(\Psi^{-1}(z_l))^2$. Since $\Psi$ commutes with reflection, the inverse images are on the positive diagonal and $\xi_l$ is on the positive imaginary axis with $|\xi_l|\le 2t_l^2$. To the majorant on the right of (ED13) add
$$
            \sum_l C m_l
                       \log\left|\frac{\xi-\overline{\xi_l}}
                                            {\xi-\xi_l}\right|.    \tag{MV2}
$$
The summands are positive in the upper half-plane away from their poles and vanish on the real line. The logarithmic coefficients may be taken strictly larger than the pole orders. They dominate at sufficiently small circles about the poles, one finite test at a time. The boundary argument at zero works for each finite list by shrinking the inner side past every positive pole before letting it go to zero. This proves the majorant on the punctured half-disk with no constant depending on pole separations. At $d=d_0$ one has $|\xi|\ge c r^2$ and $|\xi_l|\le|\xi|/2$. Each logarithm is at most $C t_l^2/r^2$, by the triangle inequality. The unchanged absorption of the outer-boundary factor strictly below one proves (MV1). Both the original logarithmic weight and the general profiles of (EB3) use exactly this estimate. Passage to any finite or countable list of finite mass is by bounding every **finite linear combination** in the defining dual problem, not by positing a meromorphic function with infinitely many prescribed poles at an interior point.

**sp16-live**

# Actual mirror zeros at positive distance from the seam

## 1. Physical statement

Use the model wave \(p=e^{iz_{\rm phys}}\), frequency one, the true sound-soft total \(U_A\), and \(M(x,y,z)=(-x,y,z)\). Fix a single complex number \(\eta\) of modulus one. Write
\[
 \begin{split}
    V&=\Re(\eta U_A),\qquad G=\partial_x V,\qquad
          g_\theta(t)=G((b+t)e_\rho(\theta)),\\
    e_\rho(\theta)&=(0,\sin\theta,\cos\theta),\qquad
    \mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)} .
 \end{split}
\]
The physical chart along the entire circle is that of **sp16-transverse**. Thus \(\rho=\sqrt{y^2+z_{\rm phys}^2}\), \(t=\rho-b\), \(a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2\), and the own fluid is \(a>H(u,\theta)\) with \(|H|\le B_H u^2\) on a uniform tube. The positive radial opening belongs to the unbounded common exterior. Require fixed upper bounds on \(G,\nabla G\) up to the wall on this tube. Use a positive clearance path from the opening to an enclosing sphere and upper bounds on the complex difference along that path and the sphere, detailed in §4. Every fixed legal exposed configuration admits such choices. For uniform inequalities we use common bounds. No nonzero reading, vanishing boundary jet, or geometric Taylor remainder hypothesis is made.

There are \(t_0>0\), \(c,C>0\) depending on these data such that for distinct \(0<t_j\le t_0\), if
\[
       \partial_t^h g_\theta(t_j)=0
          \quad (0\le h<m_j,\ \theta\in\mathbb S^1),
             \qquad m_j\ge1\ \text{integers},
\]
then for any finite or countable list
\[
              \boxed{\displaystyle
              \mathcal E^2\le C\exp\left[-c\sum_j m_j t_j^2\right].}
                                                                    \tag{LV1}
\]
All derivatives here are evaluated at genuine positive distances. The field used is the original one on its connected exterior. For the conjugated variable \(\sqrt\rho V\), multiplication of \(g_\theta\) by \(\sqrt{b+t}\) leaves the vanishing orders unchanged.

We prove a more general estimate. At **each** \(\theta\), count any certified positive radial zeros with their multiplicities, using each location at most to its actual order. Let \(S(\theta)\) be any nonnegative measurable lower bound for the resulting sum of \(m t^2\), including the value \(+\infty\). The lists, multiplicities, radii, and even the sets of measured angles may vary arbitrarily. Section 2 gives an effective replacement using finite weak signs or small values. For any finite positive nonzero Borel measure \(\nu\) on the angular circle and a measurable cap \(T(\theta)\in[0,\infty]\) define
\[
 \begin{split}
  L(\theta,\phi)&=\log\frac{2}{|e^{i\theta}-e^{i\phi}|},\\
  D(\nu,T)&=\nu(\mathbb S^1)+
      \sup_{\phi\in\mathbb S^1}\int \min(T(\theta),L(\theta,\phi))\,d\nu(\theta),\\
  \mathcal B(\nu,T;S)&=
           \frac{\displaystyle\int\min(S(\theta),T(\theta))\,d\nu(\theta)}
                         {D(\nu,T)} .
 \end{split}                                                       \tag{LV2}
\]
Use only \(D(\nu,T)<\infty\), with \(L=+\infty\) on the diagonal. Then
\[
                  \mathcal E^2\le C\exp[-c\mathcal B(\nu,T;S)] .    \tag{LV3}
\]
One can take the supremum of the budgets over any admissible choices without changing \(C,c\). The denominator accounts for arbitrary angular concentration and even permits point masses with finite caps. Taking normalized length measure and \(T=\infty\) gives
\[
                  \mathcal E^2\le C\exp[-c\operatorname{avg}_\theta S(\theta)],
                                                                    \tag{LV4}
\]
which proves (LV1) in particular. No simultaneous set of radii good at all longitudes is needed.

## 2. Radial Blaschke factors and the finite error rule

Choose \(D\ge2\) sufficiently large from the tube geometry, and set
\[
      \tau=(D+\sqrt w)^{-1},\quad f_\theta(w)=g_\theta(\tau),
          \qquad \Re w>0,\qquad t_0=1/(2D)
\]
with the principal square root. Write \(\tau=\tau_1+i\tau_2\). We use the physical continuation of the **fixed real projection**. Indeed \(\tau_1-|\tau_2|\ge D|\tau|^2\). With \(e_\theta=\partial_\theta e_\rho\), the disks
\[
        X_\omega=(b+\tau_1)e_\rho+
                   \tau_2(\omega_1e_x+\omega_2 e_\theta),
                                      \qquad \omega\in S^2,
\]
have \(t\ge\tau_1,\ a\ge D|\tau|^2/\sqrt2,\ |u|\le C|\tau|\), so they lie in the true fluid with clearance \(c|\tau|^2\). Increase \(D\) to ensure these assertions in the chart. Formula (TR16), expanded, reads
\[
 f_\theta(w)=\operatorname{avg}_{S^2}e^{\tau_2\omega_3}
       \left((1+\tau_2\omega_3)G(X_\omega)
        +\tau_2(\omega_1e_x+\omega_2 e_\theta+i e_\rho)
                                      \cdot\nabla G(X_\omega)\right).
                                                                    \tag{LV5}
\]
The spherical averages give the holomorphic radial Taylor series at \(\tau_2=0\) by \((\Delta+1)G=0\). Equivalently use the wave formula in the two transverse directions and an extra direction with exponential factor. The Cauchy–Riemann equations extend from a neighborhood of the positive real axis by real analyticity along the subdisks down to \(\tau_2=0\). Thus \(f_\theta\) is holomorphic and bounded by a common \(M_0\ge1\) on the right half-plane.

Each selected zero occurs at \(x_j=(1/t_j-D)^2\ge D^2\) with unchanged multiplicity. A finite product of the corresponding factors \(b_x(w)=(w-x)/(w+x)\) to those orders divides \(f_\theta\) with quotient of norm at most \(M_0\), by the maximum principle on the half-plane or after mapping to a disk. At \(|w-1|\le1/4\)
\[
          1-|b_{x_j}(w)|^2
             =\frac{4x_j\Re w}{|w+x_j|^2}\ge 1/x_j\ge t_j^2.
\]
Hence for \(c_0=1/4\), allowing a harmless factor for the error rule,
\[
         |f_\theta(w)|\le 3 M_0 e^{-c_0 S(\theta)}
                                \qquad(|w-1|\le1/4).             \tag{LV6}
\]
Take increasing finite subsums if needed. A divergent radial sum forces the entire \(f_\theta\) to vanish, without any prescribed Taylor information at the seam.

Here is a version of (LV6) for signed pairs. At a given longitude take any finite list of disjoint closed intervals \([t_i^-,t_i^+]\subset(0,t_0]\), allowing degenerate intervals. If \(g_\theta(t_i^-)g_\theta(t_i^+)\le0\), take a root anywhere in the interval. Each interval then pays \((t_i^-)^2\), independently of which endpoint, if any, is zero. More generally suppose there is a point of modulus at most \(\delta_i\) in the interval. This follows from product \(\le\delta_i^2\) by taking a zero or the smaller absolute endpoint value. Let \(I_i\) denote the image interval under \(t\mapsto(1/t-D)^2\). If some additional exact zeros are certified outside these intervals, let \(B_0\) be their finite Blaschke product with multiplicities and \(S_0\) their cost, otherwise put \(B_0=1,\ S_0=0\). Set
\[
 \begin{split}
   \Delta_i&=\min_{v\in I_i}|B_0(v)|\,
              \prod_{j\ne i}\min_{v\in I_i,w'\in I_j}
                                      \frac{|v-w'|}{v+w'},\\
   \xi&=\sum_i\frac{\delta_i}{M_0\Delta_i},\\
   S_{\rm eff}&=\min\left(S_0+\sum_i(t_i^-)^2,\
                                   c_0^{-1}\log^+(1/\xi)\right)
 \end{split}                                                       \tag{LV7}
\]
with infinite log at zero. Indeed at the chosen points \(x_i\in I_i\) interpolate the values of \(f_\theta\) by
\[
  P(w)=\sum_i f_\theta(x_i)
        \frac{B_0(w)\prod_{j\ne i} b_{x_j}(w)}
             {B_0(x_i)\prod_{j\ne i} b_{x_j}(x_i)} .
\]
This has norm at most \(M_0\xi\). Divide \(f_\theta-P\) by \(B_0\prod_i b_{x_i}\). Its quotient has norm at most \(M_0(1+\xi)\). For \(\xi\le1\) the triangle inequality gives (LV6) with \(S_{\rm eff}\), and otherwise the original bound suffices. Thus one may use the best such lower bound at each longitude. In the exact case with overlapping intervals one may count any actual root with total credit at most its known multiplicity. In particular fractional interval credits whose sums at every point are at most one are valid even when intervals share endpoints.

The measured endpoints themselves may have two different angular positions \(\theta_i^-,\theta_i^+\). If their product at their actual positions is \(\le d_i^2\), (LV7) is valid at a target angle \(\theta\) with
\[
        \delta_i=d_i+B_\theta
             \max_\pm\operatorname{dist}_{\mathbb S^1}(\theta_i^\pm,\theta),
       \qquad B_\theta=(b+t_0)\sup_{\rm tube}|\nabla G| .
\]
In the same-sign case transfer the smaller endpoint. In the opposite-sign case either the two transferred endpoint values bracket zero, or at least one has changed sign and its new modulus is bounded by its change. This accounts explicitly for angular displacement when the two samples do not lie on a common ray.

## 3. A bounded analytic function on the angular cylinder

At the real opening \(t_*=(D+1)^{-1}\), \(x=0\), there is a fixed collar inside the fluid at all longitudes. The harmonic lift \(e^v G\) in four dimensions gives a holomorphic extension to a fixed complex neighborhood of this compact circle with uniform bounds: apply the Poisson formula on fixed real balls, taking the radius of the complex balls small enough to keep the kernel denominator away from zero. The analytic polar substitution and periodicity yield constants \(a_*>0,\ \gamma\in(0,1/4]\) such that
\[
         \theta\longmapsto f_\theta(w)\quad\text{is periodic,
         holomorphic and bounded by } M_1
\]
for \(|\Im\theta|\le3a_*\), uniformly for \(|w-1|\le\gamma\), taking \(M_1\ge3M_0\). For real angles this continuation agrees with (LV5) by the identity on the positive radial segment. The angular width here is fixed because this step is made at the interior opening.

We prove the estimate
\[
   |f_z(w)|\le M_1\exp[-c_1\mathcal B(\nu,T;S)]
         \quad\text{for }|\Im z|\le a_*/2,\quad |w-1|\le\gamma . \tag{LV8}
\]
Fix \(w\) and write \(a'=a_*\) in this argument. If the angular function is identically zero the estimate is immediate. Otherwise let
\(H(z)=\log(M_1/|f_z(w)|)\ge0\), with \(+\infty\) at its zeros. This is harmonic away from the zeros and has unit logarithmic singularities counted with multiplicity. We give the potential estimate including the case of point masses in (LV2).

On the periodic cylinder \(|\Im z|<2a'\) use the positive Green kernel with logarithmic singularity of coefficient one and zero boundary values. Explicitly, with \(g(z)=\exp(\pi(z+2ia')/(4a'))\),
\[
   \mathcal G(z,\zeta)=
     \sum_{k\in\mathbb Z}
          \log\left|
           \frac{g(z)-\overline{g(\zeta+2\pi k)}}
                {g(z)-g(\zeta+2\pi k)}
              \right| .
\]
The exponential maps the unwrapped strip into the upper half-plane. The terms are positive in the interior, vanish on its horizontal boundaries, and decay exponentially as \(|k|\to\infty\) for bounded real representatives of \(z,\zeta\), by expansion at zero and infinity. Thus the series gives the claimed kernel by periodicity and by its local logarithm. For \(|\Im\zeta|\le a'\) we have
\[
   \mathcal G(z,\zeta)\ge c_2>0\quad (|\Im z|\le a'/2),\qquad
   \mathcal G(\theta,\zeta)\le C_2+L(\theta,\Re\zeta)
                                      \quad(\theta\text{ real}).
\]
Indeed the lower bound follows from strict positivity on compact substrips and the divergent diagonal limit. For the upper bound subtract the local logarithm, and use that the planar distance to \(\zeta\) is at least the circular horizontal distance for nearest representatives.

Let \(\zeta_j\) be the finitely many zeros in \(|\Im\zeta|\le a'\) in one period, now repeated with multiplicity. The difference
\(H_0=H-\sum_j\mathcal G(\cdot,\zeta_j)\)
extends harmonically across these zeros. It is nonnegative by the minimum principle on the larger cylinder: the boundary values are nonnegative and all remaining punctures have positive divergent limits. A zero on the outer boundary has the same nonnegative lower limit there. Consequently for every \(|\Im z_*|\le a'/2\) with \(H(z_*)<\infty\),
\[
       \#\{\zeta_j\}\le H(z_*)/c_2,\qquad
        \sup_{\theta\ {\rm real}} H_0(\theta)\le C_3 H(z_*).
\]
For the second assertion apply the positive harmonic Harnack inequality on a fixed finite chain of disks in the inner cylinder, or its immediate Poisson kernel bound. The constant is independent of \(w\), the locations and number of the zeros, and the measure.

Since \(H(\theta)\ge c_0 S(\theta)\) by (LV6), and truncation of a sum of nonnegative terms is bounded by the sum of the truncations,
\[
 \begin{split}
   c_0\int\min(S,T)\,d\nu
       &\le\int\min(H,T)\,d\nu\\
       &\le C_3 H(z_*)\nu(\mathbb S^1)
           +\sum_j\int\big(C_2+\min(T(\theta),L(\theta,\Re\zeta_j))\big)
                                                       \,d\nu(\theta)\\
       &\le C_4 H(z_*)D(\nu,T).
 \end{split}
\]
The inequalities apply also at atoms which are zeros by using the stated extended values. A point with \(H(z_*)=\infty\) already has the desired bound. This proves (LV8). The logarithmic self-interaction of an angular sample in this proof is paid only up to its own cap \(T(\theta)\).

## 4. Real Cauchy data and the outgoing estimate

Near \(Y_*=(b+t_*) e_z\) the analytic Cartesian substitutions on the mirror are
\[
   t=(z_{\rm phys}^2+y^2)^{1/2}-b,\qquad
   \theta=\arctan(y/z_{\rm phys}),\qquad w=(1/t-D)^2
\]
with branches chosen at the positive real center. A fixed complex bidisk is therefore covered by (LV8). Let \(\mathcal W=\eta(U_A-U_A\circ M)\) in the unbounded common exterior and \(V_\Delta=\Re\mathcal W,\ J_\Delta=\Im\mathcal W\). The Cauchy data of \(V_\Delta\) on this mirror patch are \(0,2G\). For real points in a sufficiently small fixed ball about \(Y_*\) one has
\[
    V_\Delta(x,y,z_{\rm phys})
      =2x\operatorname{avg}_{S^2}
          G(0,y+i x\omega_1,z_{\rm phys}+i x\omega_2)\cos(x\omega_3).
\]
The coefficients after factoring \(2x\) are
\((-1)^j(\partial_y^2+\partial_{z_{\rm phys}}^2+1)^jG/(2j+1)!\)
at powers \(x^{2j}\) by the spherical moments, which gives precisely the analytic Cauchy recursion. Thus (LV8) bounds the real difference by \(C e^{-c_1\mathcal B}\) on the starting ball.

Choose a radius \(r>0\) for that ball, and an enclosing sphere of radius \(R\). Use chains from \(Y_*\) of at most \(J\) steps of length at most \(r/2\), ending within \(r/2\) of each sphere point, with all balls of radius \(4r\) in the unbounded common exterior and a bound \(M_{\rm path}\) on \(|\mathcal W|\) there. Decrease \(r\) as necessary. For a fixed accessible opening, paths and compactness of the sphere give the required finite choices. These are the path priors of the result. Orthogonal homogeneous harmonic expansion of \(e^v V_\Delta\) gives logarithmic convexity of spherical quadratic means in log radius at \(r,2r,4r\). The mean value estimate on radius \(r/2\) then bounds the supremum on the next ball by \(16e^{5r/2}\) times the geometric mean of the current small bound and \(M_{\rm path}\). After the finite chain, the supremum of \(V_\Delta,\partial_\nu V_\Delta\) on the sphere is at most \(C\exp[-c_1 2^{-J}\mathcal B]\) by the interior gradient estimate. The corresponding imaginary quantities are bounded by the path priors.

The actual incidence is invariant under \(M\), so the complex difference is outgoing with the prescribed normalization \(e^{iR}/(4\pi R)\). Taking the conserved imaginary Green flux to infinity gives
\[
     \mathcal E^2/(16\pi^2)
        =\int_{|X|=R}(V_\Delta\,\partial_\nu J_\Delta
                                 -J_\Delta\,\partial_\nu V_\Delta)\,dS .
\]
This proves (LV3), and hence (LV4) and (LV1). When the budget diverges, take the corresponding limiting bound zero. If using cutoffs in the data, apply the inequality to finite lower budgets and take the supremum. The argument has used the real Cauchy observation and the complex radiation condition on the same physical solution.

## 5. Nonuniform rings, sparse longitude sets, and finite samples

Here are several direct uses of the estimate.

**Moving rings and angular overlaps.** On a measurable set \(A_j\) of longitudes the \(j\)-th tested radius may be any measurable \(t_j(\theta)\in(0,t_0]\), with angularly dependent certified order \(m_j(\theta)\). No order of the rings as graphs is needed. If different records at the same longitude and radius do not exceed the actual multiplicity in total, (LV4) yields
\[
       \mathcal E^2\le C\exp\left[-c\sum_j
         \int_{A_j}m_j(\theta)t_j(\theta)^2\,\frac{d\theta}{2\pi}\right].
                                                                    \tag{LV9}
\]
Only nonnegative integration is used. Duplicate certifications of an identical order at one point justify that order just once. The sets \(A_j\) may change completely from ring to ring. If \(t_j(\theta)\ge c_* t_j^0\) and \(m_j(\theta)\ge m_j^0\), then the corresponding cost is at least \(c_*^2 |A_j|m_j^0(t_j^0)^2/(2\pi)\). Thus angular distortion need not be small, and the angular mass can also tend to zero.

More generally with a parametrization \((\theta,t)=(\phi(s),r(s))\) and a \(C^1\) circular projection \(\phi\), integrate \(m(s)r(s)^2|\phi'(s)|\,ds/(2\pi)\), subject to the same counting rule. This follows by ordinary change of variables on the countably many intervals of nonzero angular derivative, splitting at the period if necessary. The zero-derivative set contributes zero to this formula. A winding curve need not be given as a single graph. The orders used must be certified in the radial derivative. For instance on a smooth arc, vanishing of the function and successive normal derivatives through order \(m-1\) along the arc implies the same order in every direction by differentiating in the tangential variable in normal coordinates. At an isolated angular sample this last inference would require the missing mixed derivatives.

For weak signs one can use measurable endpoint radii at each longitude in disjoint radial bands and count \((t_i^-)^2\) as in §2. Either orientation is allowed separately for each pair. Two closed curves in the respective inner and outer parts of a band, each projecting onto the whole circle, with nonpositive values on one and nonnegative values on the other, bracket a root in every radial fiber regardless of their angular parametrizations. A product of values at unrelated angular positions with no such sign information cannot directly be counted as a radial zero. For example the scalar function \(\cos\theta\) has opposite values across an angular shift by \(\pi\) at every radius and has no radial zero at almost every angle. This is a warning about sign logic only. Formula (LV7) gives the valid angular-error alternative.

**A set of positive length, even if very short.** If \(A\) has length \(0<\delta\le2\pi\), take its normalized length measure and \(T=\infty\). For every \(\phi\) the whole-circle length of \(\{L(\cdot,\phi)>v\}\) is at most \(C e^{-v}\) for \(v>0\). Thus layer-cake integration bounds \(D(\nu,T)\) by \(C(1+\log(2\pi/\delta))\). In particular
\[
    \mathcal E^2\le C\exp\left[-\frac{c\,\operatorname{avg}_{A} S}
                                        {1+\log(2\pi/\delta)}\right].
                                                                    \tag{LV10}
\]
The same reasoning applies to any probability measure with \(\nu(B(\phi,r))\le A_0 r^\beta\) for \(0<r\le1\), \(\beta>0\). Its denominator is finite by integration of \(\min(1,C^\beta A_0 e^{-\beta v})\) on the tail, so even a length-zero support can suffice.

**Finite lists of distinct longitudes.** Suppose there are \(m\) directions \(\theta_i\) with pairwise circular distances at least \(\delta/m\), \(0<\delta\le2\pi\). Use uniform point masses and \(T=m\). The mass of \(\{L(\cdot,\phi)>v\}\) is at most \(\min(1,1/m+C e^{-v}/\delta)\) by packing on an arc. Integrate for \(0\le v\le m\), obtaining
\[
       \mathcal E^2\le C\exp\left[-\frac{c}{1+\log(2\pi/\delta)}
                 \frac1m \sum_{i=1}^{m}\min(m,S(\theta_i))\right].
                                                                    \tag{LV11}
\]
Thus \(m\) quasi-uniform angular samples each with radial cost at least \(m\) already give \(C e^{-cm}\) with fixed separation constant. This is finite in both variables when the radial tests are finite. For instance choose distinct radial samples or disjoint sign intervals at each selected longitude to supply a total at least \(m\) in that fiber by (LV6) or (LV7). The choices need not agree between fibers.

For arbitrary angular clustering, nonuniform weights and different caps in (LV2) remain available. In particular if the radial costs are infinite on \(m\) distinct longitudes, there is an estimate \(C e^{-cm}\) independent even of the angular separations. Indeed use uniform point masses with common finite cap \(T_*\) and let \(T_*\to\infty\). For each fixed finite list all except at most one point are a distance at least half the minimum separation from any \(\phi\). Hence the denominator is bounded above by \(T_*/m+C_{\rm list}\), and the numerator equals \(T_*\). Any infinite set of distinct longitudes with divergent radial costs therefore forces complete complex equality.

## 6. Addition of the real transverse budget

If in addition (TR1) holds, namely
\(\partial_t^j\partial_x V(0,0,\theta)=0\)
at the seam in \((x,t,\theta)\) coordinates for every \(j\) and all \(\theta\), let \(C_n\) be any of the running transverse constants of (TC10) in **sp16-transverse-cost**. They pay for averaged best approximation of the graph by one-variable polynomials in \(u\) with arbitrary angular coefficients. With the fixed extra low bounds of that theorem,
\[
  \boxed{\displaystyle
       \mathcal E^2\le C\exp\left[-c\left(
          \mathcal B(\nu,T;S)+\sum_{j\ge2}\frac1{j C_{2^j}^2}
                                    \right)\right].}             \tag{LV12}
\]
Take the geometric mean of (LV3) and (TC11). No independence between the two bounds is needed. In particular the first term may be taken to be \(\sum_j m_jt_j^2\) for full rings, or any of the moving and finite-list variants. The estimate also applies with the finite running costs through a given order or with the sparse cap budget of (TR3)–(TR4) in place of the series, under their respective assumptions. The constants do not depend on the sample count, orders, spacings or the chosen running values.

The mass \(\sum m_jt_j^2\) here has the same positive-radius scaling as the circular moving-pole calculation for (MV1), but (LV1) requires no assumption about the source model or the method used to enforce the readings. In particular arbitrarily close **exact** positive-radius zeros do not require separation for (LV1). An error model for nearly colliding samples must still account for the separation loss in (LV7) or supply another verified argument. A finite budget is a necessary condition when the true far fields differ, and does not by itself construct a material carrying the list. No zero of an auxiliary solution is counted unless the actual mirror reading on the physical exterior has been proved to have that zero.

## 7. Finite angular sampling without any shared ray between the radii

There is another finite version of (LV1) that permits an **independent angular grid on every radius**, even if the grids are pairwise disjoint. Radii may have distinct prescribed multiplicities. A very close radial cluster can require a larger angular grid in this version. We state the dependence explicitly.

First, if at a fixed positive radius \(t_j\) each of the derivatives through order \(m_j-1\) vanishes on an infinite set of distinct longitudes, it vanishes on the entire circle by angular analyticity inside the fluid. Those infinite sets may be different. Here we treat the finite case. Retain \(J\) distinct radii \(t_1,\ldots,t_J\le t_0\) with \(m_j\ge1\) and set
\[
  S_*=\sum_{j=1}^{J}m_j t_j^2,\qquad
  x_j=(1/t_j-D)^2,\quad
  w_j(z)=x_j\frac{1+z}{1-z},\qquad
  B_j(w)=\prod_{i\ne j}b_{x_i}(w)^{m_i}.
\]
There exist constants \(\gamma_0,r_0>0\) and \(M_2\ge M_0\) depending only on the fixed data such that
\[
      (\vartheta,z)\longmapsto f_\vartheta(w_j(z))
\]
is holomorphic and bounded by \(M_2\) on \(|\vartheta-\theta|\le 2\gamma_0 t_j,\ |z|\le r_0\) around each real \(\theta\). Indeed the real point \((b+t_j)e_\rho(\theta)\) has clearance at least \(c t_j\) by the quadratic graph. The harmonic lift and the rescaled Poisson kernel give a complex ball of radius \(c' t_j\) with uniform bound. Also
\[
   \frac{\tau(w_j(z))}{t_j}
     =\left[D t_j+(1-Dt_j)\sqrt{(1+z)/(1-z)}\right]^{-1}
     =1+O(|z|)
\]
uniformly in \(j\) for \(|z|\) small. This proves the claim by the analytic polar substitution. It uses the local small complex ball at each radius, in addition to the fixed interior cylinder of §3.

Define the computable positive numbers
\[
    A_j=\sum_{h=0}^{m_j-1}\sum_{l=0}^h
         r_0^{-l}\left|[z^{h-l}]\,\frac1{B_j(w_j(z))}\right| .    \tag{LV13}
\]
Only Taylor coefficients at zero are needed. In particular we require no zero-free disk of radius \(r_0\) for \(B_j(w_j(z))\). The constant term is nonzero by distinctness of the radii. At \(t_j\) measure the radial jets of orders \(0,\ldots,m_j-1\) on a set of distinct longitudes \(\Theta_j\), all zero. For a target longitude \(\theta\), let \(k_j(\theta)\) count the members of \(\Theta_j\) within circular distance \(\gamma_0 t_j\). Then one may use in (LV3)
\[
 \begin{split}
      \xi(\theta)&=\frac{M_2}{M_0}
                              \sum_{j=1}^J A_j 2^{-k_j(\theta)},\\
      S(\theta)&=\min\{ S_*,c_0^{-1}\log^+(1/\xi(\theta))\}.
 \end{split}                                                       \tag{LV14}
\]
In fact \(a_{jl}(\vartheta)=[z^l]f_\vartheta(w_j(z))\) is bounded by \(M_2 r_0^{-l}\) in the indicated angular disk by Cauchy. The supplied real radial jets give zeros of each \(a_{jl}\) there for \(l<m_j\) at all counted positions. Division by the angular disk Blaschke factors gives
\[
              |a_{jl}(\theta)|\le M_2 r_0^{-l} 2^{-k_j(\theta)}.
\]
The angular disk radius is \(2\gamma_0 t_j\) and the positions are at most half that radius from its center. Different sample sets for the different derivatives are permissible if they yield the same bound on the coefficients \(a_{jl}\), which are triangular linear combinations of the radial jet.

For the radial interpolation at the fixed target longitude use
\[
  P(w)=\sum_{j=1}^{J} B_j(w)
       \sum_{h=0}^{m_j-1} b_{x_j}(w)^h
        [z^h]\frac{f_\theta(w_j(z))}{B_j(w_j(z))}.
\]
All other summands vanish to order at least \(m_j\) at \(x_j\). The \(j\)-th summand gives precisely the required jet since \(b_{x_j}(w_j(z))=z\). The bound on \(a_{jl}\) and (LV13) show \(\|P\|_\infty\le M_0\xi(\theta)\). Divide \(f_\theta-P\) by the full product and argue as in (LV7). This proves (LV14).

For example, take
\[
       k_j^*=\left\lceil
           \frac{c_0 S_*+\log(2J M_2 A_j/M_0)}{\log2}
              \right\rceil .
\]
One may take \(M_2=M_0\) by increasing the common initial upper bound once. An equally spaced grid on the \(j\)-th circle with at least
\(\lceil\pi(k_j^*+1)/(\gamma_0 t_j)\rceil\) points supplies \(k_j(\theta)\ge k_j^*\) for all \(\theta\). The grid can be rotated arbitrarily and independently on each circle. Then (LV14) recovers the full \(S_*\) in (LV1) from these finite samples alone. More generally require the counts only on a positive length set and apply (LV10). For \(m_j=1\) the angular zeros can themselves be certified by disjoint weak-sign intervals **in angle** on that circle: count only intervals wholly inside the angular window, and allow the root anywhere in each interval.

An effective perturbation rule also follows. At the \(k\) counted positions for the \(j\)-th radius, suppose
\[
     |a_{jl}(\vartheta_i)|\le M_2 r_0^{-l}\delta_{ji}
                                        \qquad(0\le l<m_j).
\]
Write \(z_i=(\vartheta_i-\theta)/(2\gamma_0 t_j)\) with nearest angular representatives. In (LV14) one can replace \(2^{-k_j(\theta)}\) by
\[
 \min\left(1,\ 2^{-k_j(\theta)}+
     2\sum_i\delta_{ji}
       \prod_{i'\ne i}
            \left|\frac{1-z_i z_{i'}}{z_i-z_{i'}}\right|\right).
                                                                    \tag{LV15}
\]
Indeed repeat the interpolation proof of (LV7) with disk factors \((z-z_i)/(1-z_i z)\) for each \(a_{jl}\) in the angular disk, before doing the radial interpolation. The full product of angular factors evaluated at the center has modulus at most \(2^{-k_j(\theta)}\). The bound is the norm of the interpolant plus the error after division by all factors. For instance at multiplicity one a true zero at a displaced radius \(t_j+\Delta t_i\) on that longitude yields \(\delta_{ji}\le\sup|\nabla G|\,|\Delta t_i|/M_2\) whenever the connecting segment stays in the chart opening. Thus this finite version also covers departures from circularity when the displacement errors pay (LV15). For exact noncircular profiles with an entire angular projection, the direct counting in §5 avoids this conditioning loss.

**live-return**

# Joint physical interpolation of whole mirror circles and real jets

## 1. The two sharp summability conditions

Fix the physical model $b$, $D$, the finite initial observation prefix and any fixed supplementary finite orders in the chosen version of the sharp real return. A **list** here consists of distinct real numbers $0<s_i\le s_*$ and positive integer multiplicities $m_i$, finite or countable. We can prescribe
$$
    \partial_t^j \partial_x\Re U(0,s_i,\theta)=0
           \quad (0\le j<m_i,\ \text{all }\theta),               \tag{MC1}
$$
with the same phase one, on every circle of the list simultaneously. These are actual traces in the unbounded common fluid. The new statement concerns real observation circles outside the seam, in addition to the all-order real seam jet itself. Put
$$
       \mathscr S=\sum_i m_i s_i^2,\qquad
       I_\infty=\sum_{j\ge1}
                \frac{1}{j(\inf_{l\ge 2^j} B_l)^2}.               \tag{MC2}
$$
For a nonmatching example with the all-order real seam jet and $C_l^{\rm av}=O(B_l)$ the two sums must be finite. Conversely these two finite sums suffice, with $C_l^{\rm circ}=o(B_l)$ and the other properties of the real construction. We use the convention that $s_*$ is chosen sufficiently small **before** specifying the list, and that the physical aperture in this class contains the entire indicated interval with a margin. For each finite upper bound on $\mathscr S$ there is **one common smoothly precompact family** for all the lists obeying this bound and all the allowed budgets, with legal limits and a strictly positive far-field gap. No separation condition is imposed on the $s_i$, or on the two endpoints in an observation pair. The minimax order $\sqrt{I_N}$ in the budget assertion also holds in this version for each prescribed list, with constants independent of the list under the same upper bound.

Necessity of the second summability condition is (TC11) with the running costs: their monotonicity allows taking the tail infimum. Necessity of the first follows from the physical mirror derivative and the one-variable critical sector estimate above. Indeed, if the sum diverges, at every fixed angle there is a non-Blaschke list with multiplicities or there is interior accumulation. Both give the zero mirror derivative on an exposed patch. The true mirror argument then gives equality in all directions. It is enough that the actual circles at all sufficiently small positive distances be in the indicated aperture.

## 2. What is changed in the real physical solve

Choose $s_*$ within the positive diagonal of the inner observation tube, with all fixed margins small compared to the chosen source radius $r$. Hold that radius fixed. In the dual correction at **every** angular number use all finite linear combinations of the old odd jets, the fixed finite even block, and
$$
              \partial_t^j\partial_x|_{x=0,t=s_i}
                        \quad(0\le j<m_i).
$$
They are additional odd point tests. The enlarged odd estimate proved for the moving poles above incurs at most a fixed constant for bounded $\mathscr S$ and keeps the exponential decay in the angular number. All even low-jet arguments are unchanged, with the same finite enlargement as used in (PC11). In particular the argument with $B_-$ for (RG7) uses the sum of the responses at a point and its mirror and cancels every additional odd pole. In (RG8) replace the input functional by the indicated combination evaluated on $B$ at its own locations. Green's identity is still taken on $d=R$ enclosing all these locations. Hence (EB5) holds at once on this enlarged space with a common constant. The angular solutions are conjugate-paired as before. Division by $\sqrt\rho$ does not change the zero conditions, by the ordinary triangular product rule at each ring.

In the resulting return, the contribution $B+\mathcal P X$ obeys (MC1) in conjugated units for every $\theta$: all its Fourier coefficients satisfy these equations and differentiating is valid locally by the kernel bounds. The analytic even comparison functions also satisfy (MC1). The conditions therefore hold on the actual field since at these positions the physical fluid contains the positive diagonal, the local identity for $B$ holds and the graph is the returned root. This uses equations solved in the **entire exterior**, with the same outer radiation coupling as before. No extra amplitude is inserted on a ring. These tests stand in addition to the complex finite prefix enforced by the separate finite controls.

The compactness argument with **varying lists** deserves attention. As in §6 of the budget chapter, use the common ambient source space and (EB5) to take a closure in the local response operator norms. Each limit still has the baseline moment equations, including the fixed finite even tests and all odd jets at zero, by the same fixed-test weak convergence proof. It need not retain any particular nonconstant list. Neither the Fredholm proof nor the finite-dimensional completion at that limit uses extra list equations. All controls and open margins persist on an operator neighborhood, hence on finitely many such neighborhoods covering the closure. For a specified list choose its actual response inside the neighborhood and solve the full regular problem with **that** response. This enforces its exact additional equations and does not pass a moving individual observation through an unjustified limit. For any one fixed list the equations persist on smooth limits of those actual materials by ordinary local convergence. The uniform derivative and Taylor bounds are precisely the earlier ones since the source norm and the fixed low and even equations are the only data used in them. The uniform lower estimates use the same positive gap. This proves the joint cost and physical assertions once the analytic inequalities of the accompanying chapters are applied.

In particular, after a finite initial prefix one may impose both real endpoints of every pair in **any fixed subset** $\mathcal J$ of sufficiently large indices with $\sum_{j\in\mathcal J} j^{-2/3}<\infty$. Use
$$
 r_{jv}=(D+(2j+v)^{1/3})^{-1},\qquad
 s_{jv}=\sqrt{b^2+2b r_{jv}\cos\lambda_m+r_{jv}^2}-b ,
               \quad j=2^m(2i-1),\quad v=0,1.                  \tag{MC3}
$$
These are exactly the sampled radii and are uniformly comparable to $j^{-1/3}$ for large $j$. Merge coincident values. This also sets to zero the readings at all other longitudes of these radii. For example one can round indices of size $l^{3/2}\log^{3/2+\delta}(e+l)$, $\delta>0$, to the appropriate arithmetic progression for any one fixed direction. They are eventually strictly increasing and their required mass converges. Countably many directions can each be given such a tail by making its mass less than $2^{-m}$ after a finite start. This consequence imposes a stronger observation on each accepted index than the mere sign test. It does not pay the harmonic weight on any one of the original rays.


Use AGENTS.md to verify the above proof for the statement.