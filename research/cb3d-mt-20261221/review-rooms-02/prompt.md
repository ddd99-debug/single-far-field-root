Run_id: 20261221T082659Z_b722149aec6b. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$, $P=(0,0,b)$,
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

**Local periodic obstruction and its removal.** Under the same smooth complete exposed crossing-circle geometry but without presupposing any symmetric field jets, prove the necessary dimension (PC3) of the periodic equations (PC2) for full mirror far-field equality. Include general smooth angular dependence in the wall. Prove (PC9), the strict physical exclusion (PC10), and the two-parameter generic obstruction in §1 of Physical consequences. For some $b^2>23/4$ the preceding sharp real constructions using (RG10) have exactly one actual real phase line with full symmetric jets on the whole circle. They lie in the strict exclusion.

Prove also that the same sharp-budget assertions for other actual materials hold with the comparison (PC11) instead. On these actual graphs an arbitrary smooth second leading function at degree two has a unique **formal** symmetric lift to all orders. For any fixed finite list as in §2 of Removing the fifth-order obstruction, with the three original pressure entries included, the corresponding pressure tests of that lift with $p_2=\epsilon\sqrt b\cos\theta/2$ and sufficiently small positive $\epsilon$ can be attained as **actual** imaginary pressure tests along with all the other claimed properties for the real construction. The fixed finite list and fixed observation prefix precede the compact-family assertion. There is no claim of a physical full second phase to all orders for this new construction.

**Simultaneous whole-circle second physical quadrature.** Prove the further variant (BR1) for any prescribed finite integer $k\ge1$ (an order, with frequency still one). Use (PC11), replacing the optional tests at finite sets by (BR1). Keep all the original sharp-budget claims, fixed prefix, strict mismatch, exact room doublet, volume and visibility and phase-one physical real jet constraints, with the original pressure tests included. The real mirror jet is symmetric to **every** order at **every** circle point. At the same time the other actual quadrature has symmetric jets to order $k+1$ at **every** circle point, and the true difference $\Im U-\epsilon\Re U$ has a strictly positive pressure coefficient at degree $k+1$. Fix this order before any compact-family assertion. Neither simultaneous all-order symmetry of both phases nor critical regularity is asserted for this variant.

**Nonparallel version on a further actual material.** In place of (BR1), prescribe the imaginary pressure of the formal lift with (CR1) for any fixed $N\ge3$ through degree $N$ on the *entire* circle, $\epsilon=1$ in (CR1). Prove the simultaneous version in §1 of Two nonproportional physical leading coefficients, including the failure test at or by the degree specified at the end. All the sharp-budget and other real claims remain in force. These are different constructions, each in the same one-plane physical problem. There is no claim of uniformity over $N$, of critical regularity with the all-real jet, or of a decision on general CB.

**Sharp simultaneous interpolation on moving whole circles.** Keep each of the preceding sharp physical versions, fixing all its preliminary finite choices first. There is an $s_*>0$ such that for any finite or countable list of distinct $0<s_i\le s_*$ and integer multiplicities $m_i\ge1$ with $\sum_i m_i s_i^2<\infty$, one may in addition impose
$$
       \partial_t^j\partial_x\Re U(0,s_i,\theta)=0
                    \quad(0\le j<m_i,\ \text{all }\theta,\ \text{all }i).
$$
The circles are visible with positive diagonal from the seam. For the common compact-family and minimax statements take a fixed finite upper bound on the mass of the list. Within each version one family can be used for every such list and every allowed regularity budget. Both the necessity of this mass condition and its simultaneous sharpness with the budget condition are claimed. Prove also the necessary quantitative bounds and finite sampling rules in the chapter Actual mirror zeros at positive distance from the seam, in particular (LV1), (LV3), (LV12). A finite mass alone does not imply that a given wall passes those observations. The physical materials with these extra tests are still strictly nonmatching. No uniformity in the fixed prefix or in the finite secondary pressure order is claimed.

**An actual chamber triple, higher angular tests, and a finite physical obstruction.** Prove the further version in the final chamber chapters. Use the isolation and triple in (CY1), **replacing** the preceding initial receiver and two-level cluster throughout this further construction. Use the updated $b$ of (CY2) for this version. Keep the sharp budget statements, the prescribed fixed complex prefix and moving real circles of bounded mass, the nonparallel (CR1) construction through any fixed $N\ge3$, and strict mismatch. Given a separate fixed integer $L\ge1$, at the same physical geometry require an invertible low coefficient map (constant and first harmonics) of the complete chamber eigenspace and zero angular detector entries of that space at orders 2 through $L$. Thus each of the two real exterior phases agrees in all its leading transverse angular moments through mode $L$ with a chamber eigenfunction, in the sense of (CM2), and the two chamber vectors are independent. Show that the constant-normalized chamber column can also be made to have a fixed sufficiently small nonzero cosine coefficient at order $L+1$ while the other entries there vanish. This gives a physical failure independent of the separate plate test. All finite orders and the mass bound are fixed before compact-family assertions. Prove also (ME2) under its indicated assumptions. There is no claim of full data matching or of any terminal CB theorem.
. Proof:
# theorem thm:physical_moving_circles_and_chamber_moments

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

**Local periodic obstruction and its removal.** Under the same smooth complete exposed crossing-circle geometry but without presupposing any symmetric field jets, prove the necessary dimension (PC3) of the periodic equations (PC2) for full mirror far-field equality. Include general smooth angular dependence in the wall. Prove (PC9), the strict physical exclusion (PC10), and the two-parameter generic obstruction in §1 of Physical consequences. For some $b^2>23/4$ the preceding sharp real constructions using (RG10) have exactly one actual real phase line with full symmetric jets on the whole circle. They lie in the strict exclusion.

Prove also that the same sharp-budget assertions for other actual materials hold with the comparison (PC11) instead. On these actual graphs an arbitrary smooth second leading function at degree two has a unique **formal** symmetric lift to all orders. For any fixed finite list as in §2 of Removing the fifth-order obstruction, with the three original pressure entries included, the corresponding pressure tests of that lift with $p_2=\epsilon\sqrt b\cos\theta/2$ and sufficiently small positive $\epsilon$ can be attained as **actual** imaginary pressure tests along with all the other claimed properties for the real construction. The fixed finite list and fixed observation prefix precede the compact-family assertion. There is no claim of a physical full second phase to all orders for this new construction.

**Simultaneous whole-circle second physical quadrature.** Prove the further variant (BR1) for any prescribed finite integer $k\ge1$ (an order, with frequency still one). Use (PC11), replacing the optional tests at finite sets by (BR1). Keep all the original sharp-budget claims, fixed prefix, strict mismatch, exact room doublet, volume and visibility and phase-one physical real jet constraints, with the original pressure tests included. The real mirror jet is symmetric to **every** order at **every** circle point. At the same time the other actual quadrature has symmetric jets to order $k+1$ at **every** circle point, and the true difference $\Im U-\epsilon\Re U$ has a strictly positive pressure coefficient at degree $k+1$. Fix this order before any compact-family assertion. Neither simultaneous all-order symmetry of both phases nor critical regularity is asserted for this variant.

**Nonparallel version on a further actual material.** In place of (BR1), prescribe the imaginary pressure of the formal lift with (CR1) for any fixed $N\ge3$ through degree $N$ on the *entire* circle, $\epsilon=1$ in (CR1). Prove the simultaneous version in §1 of Two nonproportional physical leading coefficients, including the failure test at or by the degree specified at the end. All the sharp-budget and other real claims remain in force. These are different constructions, each in the same one-plane physical problem. There is no claim of uniformity over $N$, of critical regularity with the all-real jet, or of a decision on general CB.

**Sharp simultaneous interpolation on moving whole circles.** Keep each of the preceding sharp physical versions, fixing all its preliminary finite choices first. There is an $s_*>0$ such that for any finite or countable list of distinct $0<s_i\le s_*$ and integer multiplicities $m_i\ge1$ with $\sum_i m_i s_i^2<\infty$, one may in addition impose
$$
       \partial_t^j\partial_x\Re U(0,s_i,\theta)=0
                    \quad(0\le j<m_i,\ \text{all }\theta,\ \text{all }i).
$$
The circles are visible with positive diagonal from the seam. For the common compact-family and minimax statements take a fixed finite upper bound on the mass of the list. Within each version one family can be used for every such list and every allowed regularity budget. Both the necessity of this mass condition and its simultaneous sharpness with the budget condition are claimed. Prove also the necessary quantitative bounds and finite sampling rules in the chapter Actual mirror zeros at positive distance from the seam, in particular (LV1), (LV3), (LV12). A finite mass alone does not imply that a given wall passes those observations. The physical materials with these extra tests are still strictly nonmatching. No uniformity in the fixed prefix or in the finite secondary pressure order is claimed.

**An actual chamber triple, higher angular tests, and a finite physical obstruction.** Prove the further version in the final chamber chapters. Use the isolation and triple in (CY1), **replacing** the preceding initial receiver and two-level cluster throughout this further construction. Use the updated $b$ of (CY2) for this version. Keep the sharp budget statements, the prescribed fixed complex prefix and moving real circles of bounded mass, the nonparallel (CR1) construction through any fixed $N\ge3$, and strict mismatch. Given a separate fixed integer $L\ge1$, at the same physical geometry require an invertible low coefficient map (constant and first harmonics) of the complete chamber eigenspace and zero angular detector entries of that space at orders 2 through $L$. Thus each of the two real exterior phases agrees in all its leading transverse angular moments through mode $L$ with a chamber eigenfunction, in the sense of (CM2), and the two chamber vectors are independent. Show that the constant-normalized chamber column can also be made to have a fixed sufficiently small nonzero cosine coefficient at order $L+1$ while the other entries there vanish. This gives a physical failure independent of the separate plate test. All finite orders and the mass bound are fixed before compact-family assertions. Prove also (ME2) under its indicated assumptions. There is no claim of full data matching or of any terminal CB theorem.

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

The above proof supplies the constructions and budget estimates before any restriction using a second phase. In the periodic chapters $d$ in (PC1) and following is a wall coefficient, distinct from transverse distance in the preceding chapters. In particular $u+ia$ is the initial complex transverse coordinate. For the unperturbed real construction one uses (RG10), and for the additional realization only, (PC11). The proof of boundary nonflatness used in the next chapter is included here first.

## Boundary nonflatness
 边界非平坦性的局部证明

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


**ring-pencil**

# A fifth-order periodic compatibility equation for two actual phases

## 1. The obstruction

Put the wave number at one and use the circular coordinates (RG1), $z_{\rm phys}+iy=\rho e^{i\theta}$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. The mirror $M$ exchanges $u,a$. Let a legal wall have a whole exposed seam circle with the orthogonal intersection and tangent of **ring-pure**. Here we need **no** rotational invariance on either side. It suffices that near this circle the actual wall is $a=H(u,\theta)$ with the fluid on the increasing side and
$$
 H=\alpha u^2+\gamma u^3+h_4u^4+h_5u^5+O(u^6),
$$
all coefficients smooth periodic real functions, in the Taylor convention including factorials. We require the local positive diagonal to belong to the unbounded common exterior, as is automatic all round if it is true at one point of this transverse circle. There are no assumptions on the far geometry or the topology. In the local conclusions below even the accessibility assumption can be dropped if mirror symmetry of the full field jets is given.

Put $d=\gamma-2\alpha^2$. Define the holomorphic transverse polynomial
$$
        Z(w,\theta)=w+C w^2+D w^3+C_4 w^4,\qquad
       C=(-1+i)\alpha,\quad D=i d,\quad C_4=(1+i)c_4,              \tag{PC1}
$$
with $c_4$ chosen so that
$$
          H(\Re Z(s,\theta),\theta)-\Im Z(s,\theta)
                      =\mu(\theta)s^5+O(s^6)
                 \quad\text{for real }s .
$$
Indeed the second and third degrees agree, and $c_4$ enters the fourth discrepancy only as $-c_4$. This fixes $\mu$ with coefficient one on $h_5$. Set
$$
 E=d-\sqrt2\alpha/b-1/(4b^2),\qquad \lambda_j=(j+1)(j+3).
$$
Primes below mean angular derivatives. For $j=2,6,10,\ldots$ let $\mathcal N_j$ be the real space of smooth periodic solutions of
$$
 -2E p''+2(j+1)E'p'
 +\{(j+1)E''-2b^2 d-E/2+
                \lambda_j(2(\alpha')^2+4 b^2\mu)\}p=0 .           \tag{PC2}
$$

**Necessary dimension.** If the two complete complex far fields agree, or even if the full complex reflection jets agree on the whole circle, then
$$
                            \sum_j\dim_\mathbb R\mathcal N_j\ge2.
                                                                    \tag{PC3}
$$
This is a condition on the first five graph coefficients alone. If $E$ is nowhere zero, one can use the periodic self-adjoint equations
$$
    -z''-V z+\lambda_j W z=0,\qquad
        V=\tfrac14+b^2d/E,\quad
        W=\frac{(E')^2}{4 E^2}+\frac{(\alpha')^2+2b^2\mu}{E}.
                                                                    \tag{PC4}
$$
Indeed $p=|E|^{(j+1)/2}z$ in (PC2) gives (PC4). The same periodic conditions apply to the value and first derivative. No division by $E$ is made in (PC2).

For example, if the first operator in (PC4), with $\lambda_2=15$, is nonnegative and $W\ge0$ with $W\not\equiv0$, equality is impossible. A nonnegative first operator with a kernel has a positive ground state of multiplicity one. This follows by replacing a real minimizer by its absolute value, using the weak equation and ordinary differential equation uniqueness to rule out a zero, and using orthogonality to exclude a second minimizer. For larger $j$ the form is strictly positive on every nonzero vector in the original kernel and cannot have a null vector. This exclusion persists under small changes in the coefficients when $W$ is bounded below by a positive constant and the second periodic level of the first operator and the lowest level for $j=6$ remain positive. No nonnegativity at the new lowest level for $j=2$ is needed for this persistence.

## 2. How a physical phase enters the equation

Consider one nonzero real quadrature of the total field, multiplied by $\sqrt\rho$. Work with its transverse Taylor polynomials along the whole circle, from the own-fluid side. For the moment assume these jets are mirror symmetric. The conjugated equation is
$$
         (\partial_u^2+\partial_a^2+1+
                          \rho^{-2}(\partial_\theta^2+1/4))Y=0.
$$
Let $j$ be its least transverse degree nonzero as a coefficient function. Such a degree exists by boundary nonflatness as recalled below. The constant term vanishes by the wall. The leading term is harmonic and vanishes at $a=0$, so is $p(\theta)\Im(u+ia)^j$. Symmetry forces $j=2\bmod 4$, including when the coefficient vanishes at some points. Angular differentiation of all lower zero terms is legitimate.

In the transverse variables use $u+ia=Z(w,\theta)$, $w=s+i y_*$; this local coordinate $y_*$ is not the physical $y$. Since $Z(i\bar w)=i\overline{Z(w)}$, the change commutes with reflection and preserves the leading coefficient. The true wall is $y_*=\mu s^5+O(s^6)$ by the implicit function theorem. Multiplying the transformed equation by $|Z_w|^2$ gives exactly
$$
 \Delta_w \widetilde Y+|Z_w|^2\widetilde Y
      +|Z_w|^2\rho^{-2}(\mathfrak D^2+1/4)\widetilde Y=0,\qquad
 \mathfrak D=\partial_\theta-Q\partial_w-\bar Q\partial_{\bar w},
               \quad Q=Z_\theta/Z_w .                            \tag{PC5}
$$
Indeed the transverse Laplacian transforms conformally, and the angular derivative at fixed original physical $u,a$ uses exactly this inverse differential. This retains the three-dimensional metric, including mixed derivatives of a nonrotational wall.

Write $P_j=\Im w^j$. The order $j+1$ term is symmetric harmonic with zero real-axis trace, hence zero. At degree $j+2$ there is just a radial multiple of $P_j$:
$$
       -\frac{|w|^2 P_j}{4(j+1)}
                      \{p+(p''+p/4)/b^2\}.
$$
It solves the equation in that order, satisfies the still zero trace, and there is no homogeneous symmetric harmonic freedom with zero trace at this degree. Degree $j+3$ does not enter the order $j+4$ equation since the operator after $\Delta_w$ does not decrease transverse degrees. Only an order-$j+4$ real-axis trace $-j\mu p\,s^{j+4}$ can now cancel the evaluation of the leading term on the displaced wall. The free harmonic symmetric addition at that order has zero real-axis trace. We therefore compute the trace of one symmetric particular solution.

## 3. Calculation including the transverse change in the angular derivative

Write $\rho=b+L Z+\bar L\bar Z$, $L=(1-i)/(2\sqrt2)$. With $R_{11}$ a real coefficient, the expansions needed in (PC5) are
$$
\begin{split}
 Q &= C'w^2+Q_3 w^3+O_4,\qquad Q_3=D'-2CC',\\
 b^2|Z_w|^2\rho^{-2}
   &=1+A_1 w+\bar A_1\bar w+3i E(w^2-\bar w^2)
                            +R_{11}w\bar w+O_3,\quad A_1=2C-2L/b .
\end{split}                                                       \tag{PC6}
$$
For the pure $w^2$ coefficient use $3D-6CL/b+3L^2/b^2$. In $|Z_w|^2$ the corresponding coefficient is $3i d$. From the definitions,
$$
 Q_3+A_1 C'=iE',\qquad Q_3'+A_1 C''=i(E''+4(\alpha')^2),
                 \qquad (C')^2=-2i(\alpha')^2 .                   \tag{PC7}
$$
In particular differentiating the first equation without the extra product term would change the pencil.

Use $p w^j$ and take the imaginary part at the end, all physical operators being real. At transverse increment one, $\mathfrak D^2$ contributes $-j(2C'p'+C''p)w^{j+1}$. At increment two the coefficient of $w^{j+2}$ is
$$
             -j(2Q_3p'+Q_3'p)
                              +j(j+1)(C')^2p
$$
The last term follows by applying $-C'w^2\partial_w$ twice. The increment-one term also multiplies $A_1w+\bar A_1\bar w$ in (PC6). The part with $\bar A_1$ has real coefficient because $\bar A_1 C'$ and $\bar A_1 C''$ are real.

For the non-Laplace part of (PC5) in degree $j+2$, the only contributions that can have nonzero imaginary trace after the particular inversion are therefore
$$
          i\left(M_0-\frac{j}{b^2}M_1\right)w^{j+2}
                         -iM_0 w^j\bar w^2,
\quad
 \begin{cases}
 M_0=3d p+3E(p''+p/4)/b^2,\\
 M_1=2E'p'+(E''+2(j+3)(\alpha')^2)p.
 \end{cases}                                                     \tag{PC8}
$$
Here the degree-$j+2$ field itself contributes only a radial term with real coefficient. Use the inverse on monomials taking $w^l\bar w^k$ to $w^{l+1}\bar w^{k+1}/[4(l+1)(k+1)]$. This inverse commutes with the transverse mirror, as one verifies by exchanging exponents and the factors of $i$. Thus after the minus sign for the equation and taking imaginary part, the trace coefficient of our symmetric particular solution is
$$
        -\frac{M_0-j M_1/b^2}{4(j+3)}+\frac{M_0}{12(j+1)} .
$$
Adding $j\mu p$ and multiplying by $4b^2(j+1)(j+3)/j$ gives exactly (PC2).

## 4. Filtration of the actual two-dimensional phase space

For a plane-wave total, no nontrivial real linear combination of its two real components vanishes on an open subset of the own exterior, by continuation and its nonzero incident sinusoid on a ray at infinity. The two-dimensional real space of these combinations is denoted by $\mathcal P_{\rm real}$. No nonzero member has flat full jet at a single smooth wall point by the boundary nonflatness argument included below. In particular a member whose transverse jets vanish as functions through every order would be zero, by differentiation of those identities along the seam and the same nonflatness. Membership in the decreasing subspaces of $\mathcal P_{\rm real}$ whose orders are at least $j$ therefore eventually drops to zero. Indeed a nested sequence of subspaces of a finite-dimensional space with trivial intersection has this property. The quotient at an order where dimension drops injects by its leading coefficient into $\mathcal N_j$, by §§2–3. Summing the dimensions proves (PC3). This accounts for linear combinations whose first nontrivial order is strictly higher than that of either original quadrature. The same argument gives the following useful refinement: the vector space of all constant-phase combinations having mirror-symmetric jets has dimension at most the displayed sum, capped by two.

If the far fields are equal, the outgoing real and imaginary differences vanish in the unbounded common exterior. At each point of the circle that exterior contains the interior of a transverse cone. Smoothness to the wall gives equality of the full jets there by taking limits in the identical physical functions, with no continuation through the wall. This proves that (PC3) indeed tests the physical match.

**pencil-ring**

# Physical consequences of the periodic equations

## 1. A generic obstruction allowing sign changes

Hold every graph coefficient except $\gamma,h_5$ fixed, add a small constant to $\gamma$, and then add a small constant to $h_5$. Except for a measure-zero set of first choices, and **at most countably many** second choices for each good first choice, no nonzero real phase can have symmetric full jets on the seam. This statement is local in smooth wall topology. The changes can use any fixed cutoff equal to one around the circle, with support in a tube where the graph is valid. Arbitrarily small such changes preserve legality by a smooth ambient diffeomorphism, preserve the crossing and keep a fixed path out from the open diagonal beyond the cutoff. For good first choices, $E$ has either no zeros or only finitely many simple zeros, by the regular value theorem and Sard's theorem on a circle.

Write the second change as $\xi$. It adds exactly $4b^2\lambda_j\xi$ to the braces in (PC2), changing nothing else in that equation. When $E$ has no zeros, (PC4) immediately gives the countability for each $j$. Functions for different parameters are orthogonal with positive weight $1/|E|$ by periodic integration by parts, and the weighted space is separable.

Suppose $E(\theta_0)=0$ and $E'(\theta_0)=e\ne0$. Write $p_l$ for Taylor coefficients in $s=\theta-\theta_0$. For each $1\le l\le j+2$, at order $l-1$ the multiplier on $p_l$ is
$$
                   2 e l(j+2-l).
$$
All remaining terms involve earlier coefficients. Only the term $4b^2\lambda_j\xi p_{l-1}$ depends explicitly on $\xi$. Thus for $l\le j+1$, $p_l$ is $p_0$ times a polynomial of degree exactly $l$ with nonzero leading coefficient. At $l=j+2$ the necessary consistency relation is $p_0$ times a polynomial of exact degree $j+2$ equal to zero. Except at finitely many parameter values the smooth solution vanishes to order at least $j+2$ there. Exclude these finitely many values at each of the finitely many zeros. Then $z=p/|E|^{(j+1)/2}$ and $z'$ are $O(|s|^{(j+3)/2})$ and $O(|s|^{(j+1)/2})$, respectively. On each component of $E\ne0$ the same orthogonality argument as above applies in $L^2(d\theta/|E|)$ since the boundary Wronskian vanishes. Any nonzero smooth solution is nonzero on at least one such interval. Taking the countable union proves the claim.

There is a more targeted restriction when one symmetric phase with $j=2$ has coefficient $p$ nowhere zero. Assume $E$ has no zeros or only simple zeros. A second independent leading coefficient at the same degree must satisfy
$$
             \int_0^{2\pi} E^3 p^{-2}\,d\theta=0.                \tag{PC9}
$$
Indeed on each nonsingular interval the Wronskian is a constant times $E^3$ by (PC2). Smoothness through a simple zero identifies both constants by the third derivative. The derivative of the ratio of the two coefficients is therefore a single constant times $E^3/p^2$. This constant must be nonzero for independence. Periodicity gives (PC9). Thus in particular a phase with positive leading coefficient and $E$ of strict sign forces any further independent symmetric quadrature, after real subtraction, to first appear at degree at least six. Its equation at that degree must still be tested.

## 2. Strict separation for the actual all-order real constructions

One can choose the radius $b$ of the sharp-budget constructions above with $b^2>23/4$. To see this, in the initial receiver with unit circle take $h=-0.95$ except for a sufficiently small interval around zero, where one switches smoothly in the logarithm to the required $r=(1-v)^{-1}$. Off the interval,
$$
          \log\rho=v-0.95 v^2+\tfrac12\log(1-v^2)
                                  \le v-1.45v^2<\log(1.2)
$$
and near zero the same strict bound holds by smallness. It also holds for the reflected material, hence the room, and persists for the small pole bump separating the full cluster before scaling. In the meridian form in azimuth one, put $s=\rho^2/(1.2)^2$ and $\phi=\rho(1-s)(1-s/3)$. On $0<\rho<1.2$,
$$
 -\frac{(\partial_\rho^2+\rho^{-1}\partial_\rho-\rho^{-2})\phi}{\phi}
     =\frac{32/3-8s}{(1.2)^2(1-s)(1-s/3)}
                                    \ge\frac{32}{3(1.2)^2}>\frac{23}{4}.
$$
For compactly supported meridian tests away from the axis, divide the test by $\phi$ and integrate by parts with measure $\rho\,d\rho\,dx$. The remaining weighted gradient form is nonnegative. The azimuth-one core in **receiver** proves the same lower bound for the level used in scaling. The square of $b$ is precisely that level. Later corrections keep this chosen radius.

For (RG10) write $\nu_0=1+1/(4b^2)$. The terms through degree four of $T/\sqrt b$ are
$$
        (t^2-x^2)/2-\nu_0 x^2t^2/4+\nu_0 x^4/12.
$$
At $x=t=u/\sqrt2$ the quartic term is $-\nu_0 u^4/24$. Thus (RG9),(RG15) give
$$
     \alpha=0,\qquad d=\gamma=\nu_0/24,\qquad
               E=(1-23/(4b^2))/24>0.
$$
The real symmetric jet has constant $p=\sqrt b/2$ at $j=2$. Consequently (PC4) forces $15 W=V$ pointwise, with $V=1/4+b^2d/E>0$ constant. The $j=2$ operator is $-\partial_\theta^2$, and the $j\ge6$ operators are strictly positive. Therefore **the space of actual phases having full symmetric jets at every point of the circle is precisely the line of the real phase**. This proof ignores the distant exposed test, the topology of the room, all incident-to-plate estimates, all regularity budgets beyond smoothness, and even the higher wall coefficients. A second actual phase fails at a finite transverse degree somewhere on the circle.

In fact the following open condition on the local coefficients alone suffices:
$$
  E\ne0,\quad \inf W>0,\quad
  \inf(63W-V)>0,\quad \inf(15W-V)>-1.                             \tag{PC10}
$$
Here $E$ is nowhere zero. The mean-zero subspace has positive first form by the periodic Poincaré inequality. For all $j\ge6$ the whole form is positive. Hence (PC3) fails. This applies in a relative $C^5$ neighborhood of the actual examples, including walls there with nonconstant angular coefficients and without any symmetric phase prescribed. Actual legal nonrotational strips are obtained for example by adding a small $\cos(\theta)u^5$ term with cutoff, or a smooth nonanalytic angular coefficient of small norm times that same cutoff power. One can keep the **full doublet** by solving the three spectral equations through the same independent controls, by regularity of the full spectral matrix at the central configuration and persistence under small motions and finite realization. The controls are separated from this tube. For such last perturbations preservation of the observation equations is not asserted.

A $C^\infty$ compact family of legal configurations satisfying (PC10), with the exposed opening as above, has a positive minimum of the far-field difference norm. This is ordinary exterior Dirichlet continuity and compactness. In particular (TC11), on the part having a real symmetric jet, forces the cumulative critical sum to be bounded uniformly there even if the far point test is removed. Without any compactness, an individual such configuration cannot have the infinite critical sum and real symmetric jet together. This follows directly from (TC11) and the nonzero far-field difference.


**pencil-bypass**

# Removing the fifth-order obstruction in the true critical-budget problem

## 1. Vanishing principal coefficient

Keep the **same** legal receiver, angular coordinates, one incident plane and root mechanism. The one deliberate change to (RG10) is
$$
  T(0,t)/\sqrt b=t^2/2+(d_0-\nu_0/24)t^4,\qquad
           d_0=1/(4b^2),\quad \nu_0=1+1/(4b^2).                  \tag{PC11}
$$
This $d_0$ is a coefficient, not transverse distance. The added fourth-order harmonic term is proportional to $\Re(t+ix)^4$, which at $x=t=u/\sqrt2$ is $-u^4$. Thus $\alpha=0,\ d=d_0,\ E=0$. For the analytic root sheet of $T$ the already proved necessity for its symmetric nonzero jet $j=2$ gives $\mu=d_0/30$. The comparison is only local. The computation also applies to any smooth graph agreeing with this sheet through degree five.

On **every** such graph, with arbitrary higher coefficients, the formal transverse solution space of the conjugated equation with full mirror symmetry and zero Dirichlet trace is freely parametrized by its arbitrary smooth angular function $p_2(\theta)$. This is a statement about formal jets with smooth coefficients. Indeed at $j=2$ (PC2) vanishes identically and at all subsequent resonant orders the same operator is multiplication by
$$
              2 b^2 d_0(\lambda_j/15-1)>0,\qquad j=6,10,\ldots.
                                                                    \tag{PC12}
$$
For clarity, solve the equation in transverse homogeneous terms. Invert the Laplacian on monomials as in §3 of the periodic calculation, obtaining a symmetric particular part from the previous terms. The symmetric harmonic freedom is one real coefficient function at each degree. Its evaluation on the real axis at leading order is onto except at degrees $2\bmod4$, when the harmonic is the multiple of $P_j$ and its trace is zero. For instance the symmetric harmonic with angular origin on the diagonal is $\Re(e^{-i j\pi/4}w^j)$ and has trace coefficient $\cos(j\pi/4)$. The constant and linear degrees vanish. At each resonance retain a free harmonic coefficient, and solve the next three ordinary trace equations. At the next resonance $j+4$, the change in its compatibility when varying the saved coefficient at $j$ is exactly the nonzero scalar multiple of (PC2) calculated in (PC5)–(PC8), by taking differences. For $j=2$ there is no inhomogeneous remainder, since the whole problem is linear and starts there. Thereafter (PC12) determines the saved coefficient uniquely. This induction proves the statement, including the case $p_2=0$. In particular any finite number of output coefficients is a smooth differential expression of finite order in the graph and $p_2$.

## 2. Realization of the real part

In (RG3) allow $\partial_t^l$ for $0\le l\le L$ in place of $0\le l\le4$, for any fixed integer $L\ge6$. Every proof of (RG4)–(RG9) and of their arbitrary-budget versions remains valid. In (RG5) take $L+2$ or more interior derivatives, in (RG6) use the same finitely many polynomials through $L$, and take the maximum of the finitely many constants. The separation disk in (RG7) and the exponential rate in $|n|$ can still be chosen independently of the high odd order. This changes only finite powers and constants in the budget proof. The root estimate is now $H-h_0=O(u^L)$ because the field perturbation is $O(d^{L+1})$, while the divided field in (RG14) still has derivative $\sqrt b$ in the unknown. Its order for all fixed angular derivatives is the same. The modified analytic collar has the same tangent and admits the same transverse restoration of the exact room matrix. Every regularity, mixed-domain and compactness argument of the sharp real construction uses only this leading behavior, evenness of $T$, the local analytic root, and the finitely enlarged moment estimate. Therefore these other actual materials keep the sharp budget conclusions and admit the stated free formal second phase on their **actual** walls. In particular the strict obstruction (PC10) can be bypassed while preserving the all-order real construction.

A finite number of arbitrary imaginary pressure jet tests at finitely many seam points can already be imposed in this statement. Here are the details to avoid mistaking a formal solution for a physical one. For example, replace (RG20) by the differences between the pressure of $G$ and that of the formal lift with $p_2=\epsilon\sqrt b\cos\theta/2$, at any finite list of distinct point and derivative indices $(\theta_i,\partial_\theta^v\partial_u^l)$ including the three in (RG20). The phase of the actual real rows stays one. Convert the formal jet to physical pressure by dividing the field by $\sqrt\rho$ and taking the true normal. At zero parameter the target is zero. For off-solution trials use the higher graph coefficients of the trial and the comparison coefficients through five to evaluate this formal target. Work in $C^{s,1/2}$ in place of $C^{8,1/2}$ for a fixed sufficiently large $s$ to cover all resulting derivatives with two spare derivatives. The real returned map is smoothing into any fixed such space. At the auxiliary center the derivative of the new target in the graph is zero. The same cap approximation now prescribes arbitrary finite pressure lists since polynomials in $u$ with real trigonometric polynomial coefficients interpolate them. For instance the individual angular jets are interpolated by products vanishing to sufficient order at the other points times powers of the shifted sine, using the resulting triangular jet matrices. Use analytic local Cauchy data as in **ring-density**. The finite-completion and regular-zero proofs thus apply unchanged, including for sufficiently small fixed $\epsilon>0$. At a solved graph, equality of pressure jets through any fixed order, taking the full list through that order, implies agreement of the corresponding field jets through one order higher, by the wall Dirichlet condition and the noncharacteristic equation for successive normal derivatives. Thus this variant actually tests linearly independent leading phases at finitely many chosen points (use at least two different cosine values), without claiming full-circle equality for the imaginary component. The full-circle real phase and sharp budget conclusions remain simultaneous with these tests.

In the following chapters (RG10) is used with the change (PC11) at the same analytic receiver. References to the full doublet and the finite controls are to the proofs included above. The low-jet number M of the additional construction can always be taken larger than k+1. Local dummy variables and the label k in (BR1)–(BR17) are independent of earlier uses.

**bridge-seam**

# Second physical quadrature on the entire seam under the sharp real budget

## 1. Scope and local degrees of freedom

We give a simultaneous construction. Fix **any** integer $k\ge1$ here denoting an order, keeping the model frequency one. Use (PC11) and the complete sharp-budget conclusions of the real construction, with any fixed finite prefix. Replace its three scalar imaginary tests by the following entire-circle conditions on the same body:
$$
  W=\Im U-\epsilon\Re U,\qquad
  D^\ell W|_\Gamma=0\quad(0\le\ell\le k+1),\qquad
             q_W(u,\theta)=c(\theta)u^{k+1}+O(u^{k+2}),
                   \qquad \inf c>0.                              \tag{BR1}
$$
Here $D^\ell$ denotes all spatial derivatives of that order, $\epsilon>0$ is fixed and small, and the normal is into the fluid. In particular both actual phases have all mirror jets through degree $k+1$ on the **whole** circle, with real mirror jets through every order. The coefficient of the imaginary pressure at degree one is $\epsilon$ in the transverse arclength coordinate. The constant $\epsilon$ and the actual compact-family parameters can depend on the fixed integer and the prefix. We do not obtain uniform compactness as this integer grows. We retain the independent mismatch. In fact (PC12) rules out full symmetric jets of $W$, as its quadratic coefficient is zero and it is not flat.

All passages below keep a **single** scalar real projected field $F=\Re U$ and the auxiliary domains of (RG17)–(RG22). On the enclosing sphere use the real linear coordinates $(F,W)$ of $(1+i\epsilon)F+iW$. These differ from the original pair by a fixed invertible transformation and at $\epsilon=0$ are exactly the original pair. At a solved geometry there is exactly the same physical incident $e^{iz}$. We first work with $\epsilon=0$, and use openness for the prescribed small final change. The auxiliary center for the $W$ field on the fixed actual collar $a=h_0(u)$ is the local real analytic Dirichlet solution $W_0$ of Helmholtz with fluidward normal derivative $u^{k+1}$ there. It exists by analytic Cauchy theory, is axisymmetric, and vanishes to transverse order $k+2$. The last assertion follows by the noncharacteristic equation with its boundary data. The $F$ center remains $T/\sqrt\rho$. There is no amplitude approximation to an incident field in (BR1).

Let $q$ be an integer at least $4k+40$ and use (RG3) through a fixed degree $M>10(q+k+10)$ in place of four. The finite increase in moment rows is justified in the previous chapter. We now add to the conjugated real field **free even solutions**, at every sufficiently high angular frequency. Write $Q_n=|n|/b$, $N_n=1+|n|$. The $k+1$ profiles per frequency will be proved in the symbol chapter. We list the properties needed first. They are exact solutions $J_{n,i}$ of (RG1), even in $x$, with all transverse jets through $M$ zero. Take $J_{-n,i}=J_{n,i}$ real. For $a\ge0$ in a small fixed box they satisfy
$$
    |\partial^j J_{n,i}|\le C_j N_n^{j-1}
                       \exp\{Q_n(.80|u|-.6 a)\}.                \tag{BR2}
$$
They have the same estimate near $a=O(u^2)$ with exponent $.81Q_n |u|$ on shrinking the box. The functions are analytic, with cost $e^{C Q_n r}$ for continuation to a complex neighborhood of radius $r$ within a sufficiently small transverse box. For this last local estimate one may also use the first-order system for the radial factor with the derivative divided by $Q_n$, and the two explicit exponentials in $x$. Derivatives of any prescribed fixed order have the indicated polynomial cost.

Take $\tau>0$ sufficiently small. It is a Fourier weight, unrelated to the sampling map. Set
$$
 D_0=1.145\, b\tau,\qquad D_1=1.17\, b\tau,\qquad
 D_2=1.19\, b\tau.
$$
The analytic collar, clearance from all prescribed observations and full auxiliary retreat $\chi=1$ are chosen before $\tau$. Choose $\chi_0$ in (RG17) equal to one through $|u|\le D_1$ with support in $|u|<D_2$. For
$$
 \|c\|_{\mathcal C}=\sum_{|n|\ge n_0,\,i}
      e^{\tau |n|}N_n^q |c_{n,i}|<\infty,\qquad
 c_{-n,i}=\overline{c_{n,i}},\qquad
 J=\sum_{n,i} c_{n,i}J_{n,i}e^{in\theta},                        \tag{BR3}
$$
insert $\chi_0 J$ into the numerator of (RG17) in addition to $\chi_0\mathcal P X$. The name $c$ in the norm denotes control coefficients, not the output function in (BR1). On the support of this datum all unweighted fixed smooth norms are bounded, with exponentially small high-frequency tails since $.81\cdot1.19<1$. There is a common complex neighborhood of the seam with analytic control for $J$. No source is added on either open fluid.

## 2. A real input with an angular margin

Use as input $B$ an $H^1$ homogeneous solution of (RG1) in the conjugated sense in the box
$$
       |u|<D_0,\qquad h_-(u)<a<D_0,\qquad \theta\in\mathbb S^1,
$$
with zero lower trace. Use the real closed subspace with this norm. The **output** is
$$
            B'=\sqrt\rho F-T-\mathcal P X-J.                    \tag{BR4}
$$
It solves the corresponding equation with zero lower trace on the larger box with $D_1$ in place of $D_0$. This includes responses to the $W$ form sources below, since those enter the $F$ equation only through the coupled outer boundary condition. The map into the input space from a bounded local solution on the larger box is compact by boundary regularity. Crucially the input itself has **better** exponential angular decay on a small full tube than (BR3). For some $R_1>0$ independent of the mode,
$$
      \|(B)_n\|_{L^2(d<R_1)}\le C e^{-1.055\tau |n|}
                              \|B\|_{H^1(\text{box})}.           \tag{BR5}
$$
Here $d^2=a^2+u^2$ and extension at the bottom is understood.

Indeed for large $|n|$ the zeroth-order coefficient of $-L_n$ is at least $.99^2 Q_n^2$. On the sides and top of the box reduced to $1.13 b\tau$, fixed interior and lower-boundary Sobolev estimates for the Fourier equation bound values by a polynomial in $N_n$ times the original norm. This uses no regularity at the edges of the original box. Compare both real coordinates and both signs with that bound times
$$
      \sum_{\pm}\exp[-.98 Q_n(1.13 b\tau\pm u)]
           +\exp[-.98 Q_n(1.13 b\tau-a)] .
$$
This positive supersolution suffices on all faces. On a sufficiently small inner half-tube it gives a bound with exponent strictly larger than $1.055\tau$, allowing fixed polynomial losses. Apply the fixed analytic lower-boundary extension estimate of (RG18) to the single three-dimensional harmonic mode (including its angular factor and undoing the conjugation for Helmholtz). The extension is equivariant by uniqueness. This proves (BR5), including the bounded modes after increasing $C$.

Apply the sharp real response of (RG8) or the common-choice version of (EB9) to this extension, with the radii now chosen inside $R_1$. Denote the resulting local function $\mathcal P X$ by $J^0 B$, and use it in (BR4) and in the boundary datum. In particular (BR5) and the modewise bounds there show that in the observed smaller half-tube, every fixed derivative has Fourier coefficient bounded by
$$
       C_j e^{-1.04 \tau|n|}\|B\|.                              \tag{BR6}
$$
The assertion follows also for the limit operators in the compact-cover argument, by taking limits mode by mode on homogeneous inputs. We need the following version for analytic composition in the transverse variable. At real $u\ne0$ with $|u|$ small, $|a-h_0(u)|<c_0 u^2$ is allowed for a sufficiently small fixed $c_0$, even for **complex** $a$. In a complex ball of radius $c_0 u^2$ about the center $(u,h_0(u))$, the estimates (BR6) for $J^0B$ hold for any fixed number of spatial derivatives with exponent $1.03\tau$. Here and below shrink these balls by fixed factors if taking more derivatives. To verify it, the real point has distance at least $c(u^2+d(Y)^2)$ from every source point $Y$ in (RG2). This follows from the quadratic separation in **ring-wall** and the triangle inequality when $d(Y)$ is much smaller than $|u|$. The complex free kernel on the ball is bounded through each fixed derivative by a fixed power of $1/d(Y)$, with the analytic correction estimated as there. Integrate using the uniform baseline weight bound on the sources, applying this argument to one Fourier input at a time. For $B$ itself use the extension on the tiny full tube and the analytic interior estimates, or the analytic boundary estimates on compact subcharts. Outside that tube but away from zero the fixed real homogeneous bounds on $J^0B$ suffice for the outer unweighted root. With a variable budget the uniform fixed-order source bounds used here follow by absorbing the fixed power in the weight as in the proof of (EB8).

There is one further issue: the inner full tube and the radius used in the moment argument can be **much smaller** than $b\tau$. We retain angular control up to $|u|\le1.12 b\tau$ on the lower wall. On this larger interval near $a=h_0+O(u^2)$ the same complex composition bounds for the source follow by the same argument, since the source radius is chosen tiny. For $B$ on this interval, use the preceding supersolution **without** replacing $u$ by its maximum. On shrinking $\tau$ if necessary, the exponent
$$
    .98(1.13\,\tau-|u|/b)
$$
is strictly larger, with fixed margin proportional to $\tau$, than
$$
       s(u,0)=(\tau-.92|u|/b)_+,\qquad |u|\le1.12 b\tau .
$$
The top term has the same margin for $a=O(u^2)$. On the range near the end where the weight is zero, use a reduced positive margin. Compactness of the closed interval in the original box, the real homogeneous estimates on a fixed small neighborhood of each such point and analytic regularity give the same margin, slightly reduced, on small complex neighborhoods. The lower analytic boundary may be used in taking these neighborhoods. In particular the allowed complex radii $c_0u^2$ can be decreased once and for all. This reasoning uses analytic estimates for the three-dimensional equation on the angular circle (or on local angular patches), with the exponentially small real bound already available. Equivariance returns the claimed single Fourier estimate. All these assertions concern observations on the side where the free real correction has been defined. No extension through its sources is used.

**bridge-root**

# The free root in an angular norm

## 1. The inner solution operator

In $|u|\le1.12 b\tau$ let $h=h_{\rm in}$ be the displacement from $h_0$ solving
$$
      (T+B+J^0B+J)(u,h_0(u)+h,\theta)=0.                          \tag{BR7}
$$
At zero use the root selected by division as in (RG14). Put $m=k+5$. Use the norm
$$
  \|h\|_{\mathcal D}=\sum_n N_n^q\!
      \max_{0\le j\le m}\sup_u
        e^{|n|s(u,0)} N_n^{-j}|\partial_u^j h_n(u)|.             \tag{BR8}
$$
Use its closed subspace with derivatives through $m$, including the value, zero at $u=0$. The small root is a smooth function into this space of $B$ and the coefficients (BR3). It has all transverse derivatives below $M$ zero at $u=0$ and arbitrarily high unweighted smooth bounds on small input balls, depending on the fixed order.

Write $Z=B+J^0 B+J$ and
$$
    S(u,h)=T(u,h_0+h)/h,\qquad
        h=-Z(u,h_0+h,\theta)/S(u,h).
$$
The divided function $S$ is analytic and $S(u,0)=\sqrt b\,u+O(u^2)$. Fix $c_0$ smaller if needed, so $|S|\ge c|u|$ on the smaller complex balls at distance scale $u^2$. Let $A_{l,n}(u)$ be the coefficient of $h^l$ on the right before convolution. For $u\ne0$, $0\le j\le m$,
$$
 e^{s(u,0)|n|}|\partial_u^j A_{l,n}(u)|
 \le C^{l+1} a_n\,
    (N_n+|u|^{-1})^j |u|^{-2l}
                    \min(1,(N_n |u|)^{m+4}),\qquad
        \sum_n N_n^q a_n\le C(\|B\|+\|c\|_{\mathcal C}).         \tag{BR9}
$$
For $J_n$ use (BR2), dividing by $|u|$. For $N_n|u|\ge1$ the $N_n^{-1}$ prefactor pays this division and the angular weight is paid with slack, even on complex $h$ disks of radius $c_0 u^2$. For $N_n|u|\le1$, use Taylor's formula with the first $M$ derivatives zero, and the fixed-order estimates on a complex transverse ball of radius comparable to $1/N_n$ for the individual solution. This gains the indicated power even after division. For $Z-J$, all derivatives through $M$ vanish at the circle by the moment choice. In the $c_0u^2$ complex neighborhoods its fixed derivatives also have the powers from Taylor at zero: integrate along the parabolic path at fixed $(a-h_0(u))/u^2$ using the uniform complex bounds of the preceding chapter. The Taylor coefficients at the vertex are the differentiated integrals by dominated convergence, valid also on these paths. Thus the ordinary powers $|u|^{M+1-j}$ for the fixed lower derivatives are available there by applying the one-variable Taylor formula to each differentiated function along that path. Away from the vertex use the angular margins there. Now apply Cauchy estimation in $h$ with radius a fixed multiple of $u^2$, treating $u$ derivatives at **fixed** $h$ first. For $S^{-1}$ these derivatives cost $C_j |u|^{-1-j}$ by analytic differentiation and the lower bound.

For $f$ in the indicated subspace with summands $N_n^q f_n^\#$ in (BR8), each input derivative satisfies
$$
 e^{s(u,0)|n|}|f_n^{(j)}(u)|
 \le f_n^\# N_n^j\min(1,(N_n|u|)^{m-j}),\quad j\le m ,
$$
by Taylor integration along the radius of increasing weight toward zero. Apply this to $\partial_u^j(A_l f^1\cdots f^l)$ by the product rule. Give the output factor $N_{\rm out}^{q-j}$ to a largest frequency $N_*$ among all $l+1$ inputs, including that of $A_l$, at cost $(l+1)^q$. Pair each $|u|^{-2}$ with one of the $f$ factors except that, if a largest frequency is a function $f$, pair its factor with $A_l$ instead. For every paired $f$ and $i\le m$ use
$$
  |u|^{-2}N^i\min(1,(N|u|)^{m-i})
       \le N^2 N_*^i
                \max(1,(N_*|u|)^{-\max(0,i+2-m)}).
$$
This follows by splitting at $N_*|u|=1$ and $N|u|=1$. The analogous estimate for $A_l$, when paired, has no inverse factor by (BR9). When unpaired it supplies at least $\min(1,(N_*|u|)^4)$ after differentiation. When a function is unpaired it supplies $\min(1,(N_*|u|)^{m-i})$ and so pays any deficit from a paired function of high derivative. The product uses at most $N_*^j$ besides the paired $N^2$ factors. This proves the summable bound by convolution, with constants at most exponential in $l+1$. All derivatives of the products through order $m$ are zero at the origin, by the extra powers in (BR9) for each fixed frequency tuple and dominated convergence. The power series is smooth in the Banach space and is a contraction on a small ball. This is the unique small divided root since $h/u^2$ is small by (BR8). Unweighted higher smooth bounds and vanishing through $M-1$ follow from the physical division proof and (BR6), (BR2) with the fixed strict unweighted margin. The map is also smooth into every fixed unweighted smooth norm. Its $B$ derivative at zero is compact into (BR8), by the angular margins and the next fixed derivative bound.

## 2. Joining inner and outer displacement equations

Write $A_0=a-h_0(u)$ for the fixed bottom-normal **coordinate**, without normalizing it to arclength. We will use
$$
      d_*=(u^2+A_0^2)^{1/2},\qquad
      s(u,A_0)=(\tau-.92d_*/b)_+ .
$$
In particular $s(u,0)=0$ for $|u|\ge1.09b\tau$. Let $\zeta=1$ for $|u|\le1.095 b\tau$ and zero for $|u|\ge1.11 b\tau$, a smooth cutoff. Use a trial displacement
$$
          h=\zeta h_{\rm in}+(1-\zeta)h_{\rm out}.
$$
The independent outer variable is in a fixed $C^{q+m+12,1/2}$ space supported on the closed displaced strip of (RG11), including its ends. Only the part away from zero matters. To define its output, take the actual simple zero of $\sqrt\rho F$ near the old wall on $|u|\ge1.09 b\tau$, subtract $h_0$, and extend the displacement by cutting off to zero between $1.09$ and $1.095$ in these units. Use coefficient one wherever $1-\zeta\ne0$. The taper and support arguments for (RG19) work also here because $J$ is cut off where $\chi=1$, and the simple roots lie in the real domain. At a solution $B=B'$ the roots agree in the transition by (BR4). Compactness into the outer space follows from smooth real-side estimates on this fixed portion. Independent unweighted trial changes $h_{\rm out}$ need not have any analytic estimates. They are used only where the weight is zero. Extend the graph shift in the $a$ direction by multiplying by a fixed smooth cutoff of $A_0$ equal to one near zero, supported within the available analytic chart. This is the pullback for the true $W$ equation. No pullback of the real domain is made.

**bridge-field**

# The weighted physical trial equation

## 1. Definition and multiplication

Use a rectangular chart $\mathcal D_*$ in $(u,A_0)$ containing all shifted supports, with $A_0\ge0$ and extra clearance from the other three faces. Use a larger such chart for the unshifted solves. The bottom is analytic and rotational on both charts. These sizes are fixed before taking $\tau$ small. In particular all faces except the true bottom are at distance much greater than $b\tau$ from the seam. For the $W$ field use physical units in the definition, equivalently conjugated units by multiplication by the smooth axisymmetric $\sqrt\rho$. Put $K=k+1$, $\delta_n=N_n^{-1}$ and $D_n=d_*+\delta_n$. For a mode function $f$ of the two real variables set
$$
 |f|_{n,Y}=\sum_{j=0}^K\delta_n^j
        \|\partial^j f\|_{\infty,B(Y,c\delta_n)}
    +\delta_n^{K+1/2}[\partial^K f]_{1/2,B(Y,c\delta_n)},\qquad
 \|f\|_{\mathcal L}
  =\sum_n N_n^{q-1}\sup_{Y\in\mathcal D_*}
         e^{s(Y)|n|}D_n(Y)^{-K}|f_n|_{n,Y}.                       \tag{BR10}
$$
Here $B$ is intersected with the rectangle and $c>0$ is fixed and small. Fixed changes in $c$ are harmless by a finite covering and the Lipschitz and comparability properties of $s,D_n$. Write $\mathcal Y$ for the space with norm given by (BR10) on the tuple
$$
            (N_n V_n,\partial_u V_n,\partial_{A_0} V_n).
$$
Require zero bottom trace. Also require the transverse jets through degree $K$ to satisfy the homogeneous unperturbed equation through degree $K-2$ on the seam. This last condition, mode by mode, involves no interior equation off the seam. Denote by $\mathcal Y_0$ its closed subspace of zero jets through $K$. These are real Banach spaces with conjugate-paired Fourier coefficients, by completeness of each Hölder space and absolute summation. Their norms include the ordinary $H^1$ norm needed for all local form calculations. The trial variable $V$ for $W$ is in $\mathcal Y_0$, with center $W_0$.

The fluxes and lower terms of the form source $K_h V$ in the $W$ equation of (RG22), using $V$ in place of the returned field, belong to $\mathcal L$ with smooth dependence and bound
$$
     C\big(\|h_{\rm in}\|_{\mathcal D}
                    +\|h_{\rm out}\|_{C^{q+m+12,1/2}}\big)
                                      \|V\|_{\mathcal Y}.         \tag{BR11}
$$
We give details since ordinary finite-order inverses in a geometric norm alone do not imply this. The pulled-back difference coefficients are analytic functions of the shift and its first derivatives with smooth axisymmetric factors. The coefficients vanish at zero shift. This follows from the analytic dependence of the cylindrical metric, density and transformation matrices in $a$ and the gradient, with the fixed cutoffs evaluated before the shift. Each shift derivative has summable bounds with weight $e^{s|n|}N_n^{q-1}$ and local scaled derivatives through $K+1$. This follows from (BR8), $s(u,A_0)\le s(u,0)$, and ordinary Fourier integration by parts for the complementary cutoff piece. Each fixed coefficient of the Taylor series in these variables has scaled norms bounded exponentially in the degree, by Cauchy estimates on the metric and the fixed number of derivatives. These estimates apply to fluxes, where one derivative of $V$ may be angular, and to undifferentiated terms.

For a component $g$ of the field tuple, define $g_n^\#$ by removing $N_n^{q-1}$ from that term in (BR10). At $d_*\le\delta_n$ direct integration along the segment from the seam gives, for $0\le j\le K$,
$$
  e^{s|n|}|\partial^j g_n|\le C g_n^\# d_*^{K-j}.                 \tag{BR12}
$$
Indeed the jets below $K$ vanish, the weight increases toward zero, and the $K$th derivatives there are bounded by (BR10). The same estimates with the usual scaled powers hold on radius-scale balls of a fixed comparable size. Consider a product of any number of shift factors and this component, at a tuple of frequencies whose largest $N$ is $N_*$. First take scaled derivatives at radius $1/N_*$. Then the field factor has bound
$$
             C g_n^\# e^{-s|n|}(d_*+1/N_*)^K.
$$
For $d_*+\delta_*\ge\delta_n/4$, $\delta_*=1/N_*$, use the original scaled bound, and otherwise use (BR12), together with the Hölder estimate for the highest derivatives in the definition. The other factors have the same individual bounds as before without this power. On a ball of size $c/N_{\rm out}$ each point therefore has the desired weight and the required power $D_{\rm out}^K$ up to a factor $C(j+c)^K$ for $j$ input factors. Indeed $\sum|n_i|\ge |n_{\rm out}|$ at that point and $\delta_*\le j\delta_{\rm out}$. This extra polynomial in $j$ can be absorbed in the exponential bounds in $j$. To pass to the larger scaled derivative norm costs at most $C(1+N_*/N_{\rm out})^{K+1}$, by the smaller-ball estimates for nearby differences and the sup bounds for larger differences. Since $N_{\rm out}$ is at most the number of factors times $N_*$, this cost multiplied by $N_{\rm out}^{q-1}$ is bounded by $N_*^{q-1}$ times at most an exponential in the number of factors. The individual frequency sequences are summable with that highest weight. The product rule costs at most another exponential. This proves (BR11) by convolution and the convergent power series, including Fréchet derivatives. The coefficients vanish to sufficiently high order at the seam by the fixed low real jets, so the difference source has zero jets through degree $K-2$ there also off a solution.

## 2. Actual inverse and the angular speed

For sources in (BR11) the unshifted coupled inverse, restricted to the $W$ working chart, maps the form data into $\mathcal Y$ boundedly. Any homogeneous background on a larger chart with zero trace there maps compactly from its local $H^1$ norm to $\mathcal Y$, as long as it is a solution there. Here the word homogeneous refers only to the $W$ equation on the chart. All other regions of the actual geometry and the other component of the coupled equation enter via local $H^1$ bounds on the larger chart.

Here is the modewise estimate. The unshifted chart is rotational. In the physical transverse coordinates $(u,a)$ conjugate as in (RG1). The large-mode equation has positive potential at least $.99^2 Q_n^2$ in the minus sign convention. The chart can be chosen small enough to give this margin and to distort lengths by a factor at most $1.005$ in passing to $(u,A_0)$. Extend the form source by zero beyond its support in the larger chart, with the same local norms up to a constant. Solve the local zero Dirichlet problem on an intermediate rectangle in that chart (in physical coordinates a curvilinear rectangle), with a fixed clearance from the working chart except at the true bottom. The lower terms introduced by conjugation and coordinate changes are smooth bounded multiples of fluxes or the given scalar form terms, and angular divergence costs at most $|n|$. For large modes the zero Dirichlet inverse exists by coercivity.

For clarity, center at a point $Y$ of the working chart and use the multiplier
$$
              \varphi(X)=\exp[-.955 Q_n |X-Y|],
$$
where distance is physical transverse distance. Test the negative-Laplacian equation for a mode $v$ with $\varphi^2\bar v$ and take real parts. The gradient term is $\|\nabla(\varphi v)\|_2^2-\|v\nabla\varphi\|_2^2$. Since $.955<.99$, absorption and Cauchy give
$$
 \|\varphi\nabla v\|_2+N_n\|\varphi v\|_2
             \le C\|\varphi\,(\text{form coefficients})_n\|_2.
                                                                    \tag{BR13}
$$
On the right the coefficients mean the given fluxes and scalar terms prior to divergence. In particular a factor $|n|$ from the angular divergence is already paid by the mass norm on the left. The weighted square-integral on the right, after taking a square root, is bounded by
$$
        C \delta_n e^{-s(Y)|n|} D_n(Y)^K f_n^\# ,
$$
using the summands of (BR10) for the data. Indeed the exponential loss from $s$ is at most $.92\cdot1.005\, Q_n|X-Y|$, the ratio of powers is bounded by $C(1+N_n|X-Y|)^K$, and the integration is two-dimensional. Scale to a ball of radius comparable to $\delta_n$ about $Y$. The resulting local $L^2$ bound for $N_n v$ and the scaled $C^{K,1/2}$ bound on the fluxes yield the scaled $C^{K,1/2}$ bound on $(N_n v,\nabla v)$ there by ordinary interior or smooth Dirichlet estimates. In scaled coordinates the coefficients and the potential divided by $N_n^2$ have uniformly bounded fixed derivatives. The bottom estimates apply with zero trace. This proves (BR10) for this local particular solution.

The difference from the actual inverse is homogeneous on the intermediate chart with zero bottom data. Its local $H^1$ norm is controlled by the unshifted physical inverse bound and (BR13) with the unweighted multiplier one. Its restriction gains an exponential $e^{-c|n|}$ with a fixed $c>\tau$ by comparison from the other faces, since those faces can be held at fixed distance when $\tau$ is taken small. More explicitly, shrink the intermediate chart slightly first, bound the mode on its artificial faces by a polynomial in $N_n$ times the local norm by homogeneous interior and bottom estimates, and compare with the sum of exponential barriers from the two vertical sides and top. The vertical sides are at fixed $u$, and the top can be taken at fixed $a$ with the same clearance. The physical transverse Laplacian and positive potential give these barriers as in (BR5). Fixed derivatives on a smaller chart cost only polynomial factors. This proves the compact assertion for the homogeneous part by summing the tails and using the next derivatives on the finite modes. The bounded modes omitted from the local particular argument obey the required ordinary elliptic estimates directly, using the actual larger-chart norm. The argument also applies to differences between two unshifted solution operators with identical local form data. In that case there is only a homogeneous part. It is thus sufficient to know convergence with first parameter derivatives in the supported-data to local $H^1$ norm in the finite illumination step. This verifies the gain for the actual coupled operator, without any uniform inverse bound outside the working regions.

## 3. The jet quotient

Use $\partial_{A_0}$ for the transverse derivative on the bottom. On $\mathcal Y$ the map
$$
     \mathcal D_j V=\partial_u^j\partial_{A_0}V|_{u=A_0=0},
       \quad 0\le j\le k,\qquad
     \sum_n e^{\tau|n|}N_n^{q+k-j}|(\mathcal D_j V)_n|<\infty     \tag{BR14}
$$
is bounded into the displayed spaces by (BR10) at the seam. Its kernel is $\mathcal Y_0$ by the homogeneous jet recursion. It has a bounded right inverse. For each mode take the Taylor polynomial through $K$ determined by zero bottom values, the indicated mixed derivatives and the equation. Multiply it by a cutoff equal to one near zero supported in $d_*\le c\delta_n$. In variables scaled by $\delta_n$, prescribing the $j$th derivative costs a field factor $\delta_n^{j+1}$, and the remaining jet coefficients in scaled variables have bounded recursion constants since the scaled potential is bounded in fixed smooth orders. This gives exactly the norm in (BR14). The same assertion holds in conjugated coordinates or using unit pressure, as the change of finite rows is triangular with nonzero diagonal and lower rows have successively stronger weights. This establishes an actual Banach quotient for the residual, not a prescription of Cauchy data for the unknown physical solution.

**edge-phase-symbol**

# Exact even probes and the finite second-phase symbol on a circular collar

This chapter proves the high angular mode statements needed for (BR1)–(BR3) of **bridge-seam**. All operators here are local to a fixed circular collar. The use of the coupled outer problem, the low angular modes and their finite completion are separate.

## 1. Coordinates and the local assertion

Use frequency one, $\rho=b+t>0$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. The mirror interchanges $a,u$. For the Fourier coefficient $n$ after multiplication of the physical field by $\sqrt\rho$, put $Q=|n|/b$. The exact equation is
$$
  (\partial_a^2+\partial_u^2-\mathcal V_n)Y=0,\qquad
  \mathcal V_n(t)=\frac{n^2-1/4}{(b+t)^2}-1 .
 \tag{PS1}
$$
Only sufficiently large $|n|$ are used. Let the reference wall be $a=h_0(u)$ from (RG10) with (PC11), with fluid on the increasing $a$ side, and let $\nu$ point into that fluid. The physical fields $F_0=T/\sqrt\rho,W_0$ are axisymmetric and vanish on the wall with pressures
$$
   q_F=\partial_\nu F_0=u+O(u^2),\qquad
   q_W=\partial_\nu W_0=u^{k+1},\qquad k\ge1.
 \tag{PS2}
$$
The first formula follows from the quadratic term $\sqrt b\,au$ of $T$ and $h_0=O(u^3)$. The field $W_0$ is the local analytic Cauchy solution in **bridge-seam**. If the second physical component is $pF_0+W_0$ with constant real $p$, take its pressure difference with $p$ times the first. Both the interior equation and this subtraction are exact.

For any fixed integer $M\ge k+1$ there are $k+1$ real mode profiles $J_{n,i}$, $0\le i\le k$, solving (PS1), even in $x$, with $J_{-n,i}=J_{n,i}$. They have **all** transverse derivatives through degree $M$ zero at the origin and satisfy (BR2) on a sufficiently small fixed box. The profiles can be used as first-field increments $J_{n,i}e^{in\theta}/\sqrt\rho$. Move the wall by the induced first-field zero displacement near $u=0$, smoothly cut off on a slightly larger strip. Let $\dot q_{W,n,i}$ denote the coefficient of the linearized second pressure at fixed graph coordinates $u,\theta$ in the local Dirichlet problem specified in §4. With a choice of these profiles one has
$$
 -\sqrt b\, Q^{k-j}\partial_u^j\dot q_{W,n,i}(0)
           =\delta_{ji}+O(Q^{-1}),\qquad 0\le i,j\le k .
 \tag{PS3}
$$
One may impose equality to the identity matrix for this local Dirichlet map by a further bounded change of columns. We use ordinary derivatives in (PS3). Taylor coefficients instead amount to dividing row $j$ by $j!$. Every calculation for $e^{in\theta}$ is coefficientwise, with real cosine and sine obtained by conjugate pairing. We may raise $M$ at the start so that $M\ge k+1$.

## 2. Exact separated solutions

Choose $\beta$ in a nonempty open subinterval of $(.68,.69)$ and put
$$
  \alpha=\sqrt{1-\beta^2},\qquad
  \xi=(\alpha-\beta)/\sqrt2,\qquad \zeta=(\alpha+\beta)/\sqrt2 .
$$
Thus $.68<\beta<\alpha<.74$, $\xi^2+\zeta^2=1$, and $\zeta$ varies over an interval. All estimates can be made uniform on the closure of this parameter interval. Use the functions
$$
  J_{n,\beta}(x,t)=Q^{-1}\cosh(\xi Qx)\,Z_{n,\zeta}(t),\qquad
  Z''=Q^2g(t) Z,\quad Z(0)=1,\qquad
  g(t)=\frac{b^2}{(b+t)^2}-\xi^2-
          Q^{-2}\left(1+\frac1{4(b+t)^2}\right).
 \tag{PS4}
$$
These satisfy (PS1) exactly since the two transverse coordinate systems are orthonormal. They are even in $x$. We select the decreasing radial solution and give estimates for both signs of $t$.

On a fixed sufficiently small interval $[-d_0,d_0]$, for all sufficiently large $Q$, $g$ is positive and $|\sqrt g-\zeta|<.005$. Solve
$$
     \ell'=Q(\ell^2-g),\qquad \ell(d_0)=\sqrt{g(d_0)}
$$
backwards. The interval between the minimum and maximum of $\sqrt g$ on this strip is invariant in backward time by the signs of the vector field at its endpoints. Thus $\ell$ exists on the whole interval, is bounded above and separated from zero. The formula
$$
  \ell(t)-\sqrt{g(t)}
   =\int_t^{d_0}
       \exp\left(-Q\int_t^s (\ell(v)+\sqrt{g(v)})\,dv\right)
                        (\sqrt g)'(s)\,ds
$$
gives $\ell(t)=\sqrt{g(t)}+O(1/Q)$ and in particular $|\ell(t)-\zeta|\le C(|t|+Q^{-1})$. Take $Z(t)=\exp(-Q\int_0^t \ell)$. This proves (PS4), positivity and the estimate $Z(t)\le\exp(-Q\zeta t+.005 Q|t|)$. For every fixed $j$,
$$
             |Z^{(j)}(t)|\le C_j Q^j Z(t)
$$
by the first derivative formula and differentiation of (PS4) with uniformly bounded derivatives of $g$.

The exponential factors in these bounds, apart from the error $.005 Q |t|$, are precisely
$$
                e^{-Q(\beta u+\alpha a)},\qquad
                e^{-Q(\alpha u+\beta a)} .
$$
For any prescribed fixed derivative order $j$, including angular derivatives of the full mode, this proves
$$
 |\partial^j J_{n,\beta}|\le C_j Q^{j-1}
  \begin{cases}
      \exp(Q(.75|u|-.67a)) & a\ge0,\\
      \exp(.75 Q(|u|+|a|)) & a<0 .
  \end{cases}                                                     \tag{PS5}
$$
Here and below $\partial^j$ on a mode includes multiplication by the corresponding powers of $in$ when angular derivatives are used. In particular (BR2) holds, also for $a\ge-C_0u^2$ after shrinking the box for each fixed $C_0$. Along $a=O(u^2)$ one may bound the exponential by $\exp(.81Q|u|)$. For complex increments of size $r'$ sufficiently small about any real point of a smaller box the first-order system for $(Z,Z'/Q)$ has analytic matrix of norm at most $C Q$. Along a straight segment the system therefore costs at most a factor $\exp(C Q r')$ times the initial vector norm. The explicit exponentials in $x$ and the angular factor give the same additional cost. This proves the claimed analytic control on fixed smaller neighborhoods. Only finitely many of the real profiles will be combined and the coefficients will be bounded uniformly in $n$.

In the scaled variables $v=Q u$, $A=Q a$ we have on each compact set, in every fixed smooth order,
$$
 Q J_{n,\beta}(a=A/Q,u=v/Q)=
         \mathcal J_\beta(v,A)+O(Q^{-1}),\qquad
 \mathcal J_\beta(v,A)=
           \tfrac12(e^{-\beta v-\alpha A}+e^{-\alpha v-\beta A}).
 \tag{PS6}
$$
Indeed $Z(y/Q)$ solves the scaled second-order equation with coefficient $g(y/Q)=\zeta^2+O(Q^{-1})$ in all fixed smooth orders on compact $y$ intervals. Its initial derivative is $-\ell(0)=-\zeta+O(Q^{-1})$. Integration of the first-order difference equation and differentiation of the scalar equation give the stated convergence. In particular the normalized low rows are
$$
  L_{Q,j}(\beta)=Q^{1-j}\partial_t^j J_{n,\beta}(0,0)
      =(-\zeta)^j+O(Q^{-1}),\qquad 0\le j\le M .
 \tag{PS7}
$$

## 3. A symbol rank unaffected by finitely many even rows

For the flat equation $\partial_A^2+\partial_v^2-1$ the solution with value $e^{-s v}$ at $A=0$, decreasing in $A$, is $e^{-s v-\sqrt{1-s^2}A}$ for $|s|<1$. On polynomial multiples of these exponentials define $\sqrt{1-\partial_v^2}$ as the negative $A$ derivative of this extension at zero, differentiating in $s$ for the polynomial factors. This convention specifies the positive square root even though the data may grow exponentially along one real half-line. In §4 the actual fixed-strip solution converges to this very extension. Put
$$
 R_j(\beta)=
   \left.\partial_v^j\sqrt{1-\partial_v^2}
                  [v^k\mathcal J_\beta(v,0)]\right|_{v=0},
                 \qquad 0\le j\le k .
$$
The formula $v^k e^{-s v}=(-\partial_s)^k e^{-s v}$ yields
$$
 R_j(\beta)=\frac{(-1)^k}{2}\big[ F_j(\beta)+F_j(\alpha)\big],
 \qquad
 F_j(s)=\frac{d^k}{ds^k}\big[(-s)^j\sqrt{1-s^2}\big].
 \tag{PS8}
$$
The differentiations in each summand are taken **before** substituting the indicated slopes.

We claim that the $M+k+2$ real functions
$$
             1,(-\zeta),\ldots,(-\zeta)^M,\ R_0,\ldots,R_k
 \tag{PS9}
$$
are linearly independent on the chosen interval. A dependence gives polynomials $P,D$ of degrees at most $k,M$ respectively with
$$
   F_P(\beta)+F_P(\alpha)=D((\alpha+\beta)/\sqrt2),
 \qquad
   F_P(s)=\frac{d^k}{ds^k}\big[P(s)\sqrt{1-s^2}\big] .
 \tag{PS10}
$$
On the positive arc write $\sqrt{1-\beta^2}=\alpha$ and $\sqrt{1-\alpha^2}=\beta$. The first summand is a rational function of $(\alpha,\beta)$ whose denominator divides $\alpha^{2k-1}$, the second one with denominator dividing $\beta^{2k-1}$. This follows by differentiating the first factor using $d\alpha/d\beta=-\beta/\alpha$, and interchanging the letters for the other summand. Multiplying (PS10) by $(\alpha\beta)^{2k-1}$ gives a polynomial identity along an open arc of the circle $\alpha^2+\beta^2=1$. Its trigonometric parametrization is real analytic and gives that identity on the entire real circle. When undoing the multiplication away from the axes the square-root coordinates are now signed.

At each of $\beta_0=1,-1$, approaching along $\alpha>0$, the second summand in (PS10) is bounded since its only possible denominator is a power of $\beta$. The right-hand side is bounded too. If $P$ is nonzero and has multiplicity $m$ at $\beta_0$, its product with the positive square root is a nonzero constant times $|\beta-\beta_0|^{m+1/2}$ times an analytic function equal to one at that endpoint. Its $k$-th derivative has a nonzero leading coefficient of order $|\beta-\beta_0|^{m+1/2-k}$, because the $k$ falling factors from $m+1/2$ are all nonzero. Boundedness forces $m\ge k$. At both endpoints this requires degree at least $2k>k$. Hence $P=0$. Then $D=0$ since $\zeta$ ranges in an interval. This proves the claim.

Choose $m_*=M+k+2$ distinct parameters $\beta_l$ so that the matrix with rows (PS9) and columns at those points is invertible. Such a choice exists because the evaluation vectors span the whole real space by independence. Replace the low rows by $L_{Q,j}$ from (PS7) and keep the last $k+1$ rows $R_j$. The resulting matrix is invertible with bounded inverse for sufficiently large $|n|$. For column $i$ choose coefficients $c_{n,i,l}$ by applying that inverse to the vector $(0,e_i)$, where the first block has length $M+1$. Set
$$
       J_{n,i}=\sum_l c_{n,i,l}J_{n,\beta_l},\qquad
       c_{n,i,l}=c_{i,l}+O(Q^{-1}),
       \qquad \mathcal J_i=\sum_l c_{i,l}\mathcal J_{\beta_l}.
 \tag{PS11}
$$
The coefficient limits come from the inverse of the original evaluation matrix. The low rows of $J_{n,i}$ vanish **exactly**. By evenness all odd $x$ derivatives at $x=0$ vanish, and the even ones there are obtained from powers of $\mathcal V_n-\partial_t^2$ on the $x=0$ trace. Thus all transverse jets through $M$ vanish, also after multiplication by the angular factor or by $1/\sqrt\rho$. The limiting matrix is
$$
   \left.\partial_v^j\sqrt{1-\partial_v^2}
                      [v^k\mathcal J_i(v,0)]\right|_{v=0}
                   =\delta_{ji},\qquad 0\le j,i\le k .
 \tag{PS12}
$$
The cost of the finite coefficient selection may depend on $b,k,M$. No conditioning as these fixed orders vary is claimed.

## 4. Normalization of the actual local shape row

For a single profile $J=J_{n,i}$ suppress the angular factor. Use a smooth cutoff $\chi$ in $u$ equal to one near zero with compact support in $|u|<L_0$, for a fixed small $L_0>0$. Write
$$
    \gamma_0(u)=\sqrt{1+h_0'(u)^2},\qquad
    \nu=(e_a-h_0'e_u)/\gamma_0 .
$$
The two meridional directions $e_a,e_u$ are orthonormal physical directions and the angular direction is orthogonal to them. The actual normal speed $h_\nu$ and the displacement at fixed $u,\theta$ in the $a$ coordinate are respectively
$$
 h_\nu=-\chi\,\frac{J(h_0(u),u)}{\sqrt\rho\,q_F(u)},\qquad
 h_a=\gamma_0 h_\nu.
 \tag{PS13}
$$
Indeed $\partial_a F_0=q_F/\gamma_0$ on the wall, and the first-field increment is $J/\sqrt\rho$ where $\chi=1$. The division is smooth because $q_F/u$ is nonzero near zero and the trace of $J$ vanishes through degree $M$. In particular $h_a=O(u^M)$ at fixed $n$. It also has the uniform bounds
$$
           |\partial_u^j h_a|+|\partial_u^j h_\nu|
                       \le C_j Q^j e^{.81Q|u|}
 \tag{PS14}
$$
in a smaller fixed strip containing the cutoff. Use the formula $f(u)/u=\int_0^1 f'(\tau u)\,d\tau$ for the trace vanishing at zero, with (PS5) and $h_0=O(u^3)$. Shrink the original strip so the exponent in (PS5) along the graph is at most $.78Q|u|$. Angular differentiations add only powers of $|n|$. In (PS13) and below arguments $(a,u)$ of $J$ mean the orthonormal substitution of these coordinates into $(x,t)$.

To specify the local problem, take
$$
            \Omega_{L_0}=\{|u|<L_0,\ h_0(u)<a<L_0\}.
$$
The proof is unchanged with a fixed positive top height different from $L_0$, or with $a<h_0(u)+L_0$ at the top, after shrinking the box. Use one angular mode on $\Omega_{L_0}\times S^1$. The shape variation $W'$ is the Eulerian variation. Differentiating the zero trace on the moving graph gives $W'=-h_a\partial_a W_0=-h_\nu q_W$ there. Therefore the conjugated variation $Y=\sqrt\rho\, W'$ is the solution of (PS1) with
$$
  Y(h_0(u),u)=\chi(u) J(h_0(u),u)\frac{q_W(u)}{q_F(u)},\qquad
                  Y=0\quad\text{on the other sides}.
 \tag{PS15}
$$
One literal realization of this variation uses the unperturbed values $W_0$ on the artificial sides and zero on the displaced bottom, with real cosine or sine displacement. The local tube has a coercive Dirichlet problem for $-\Delta-1$ by the transverse Poincaré inequality on a sufficiently small strip. A smooth extension of the bottom displacement, cut off short of the other sides, pulls the problem back to a fixed coercive form with differentiable coefficients. Differentiating that inverse gives the material derivative, and subtracting the displacement applied to $\nabla W_0$ yields the Eulerian derivative, homogeneous on interior compact sets with the stated boundary values. Local boundary regularity justifies pressure derivatives near the center. Equivalently the linear response is defined by (PS15) without a separate nonlinear local family.

At fixed graph coordinates, variation of the physical pressure gives
$$
        \dot q_{W,n,i}
         =\partial_\nu W'+h_a\,\nu\cdot D^2W_0\,e_a
                         +\dot\nu\cdot\nabla W_0 .
 \tag{PS16}
$$
The last term vanishes since $\dot\nu\perp\nu$ and $\nabla W_0=q_W\nu$. This includes the angular derivative of the displacement in the normal. The middle term has zero $u$ derivatives through $k$ by (PS13) and $M\ge k+1$. The conversion $\partial_\nu W'=\rho^{-1/2}\partial_\nu Y+Y\partial_\nu(\rho^{-1/2})$ has its last term vanishing to those same orders by (PS15). In particular one must use the true normal derivative of $Y$ and the factor $\rho^{-1/2}$ in recovering (PS3).

## 5. The limit of the curved-strip Dirichlet problem

Let
$$
 \begin{split}
   A&=Qa,\qquad v=Qu,\qquad H_Q(v)=Qh_0(v/Q),\\
   U_Q(A,v)&=Q^{k+1}Y(A/Q,v/Q),\\
   m_Q(A,v)&=\frac{b^2}{\rho^2}
                  -Q^{-2}\left(1+\frac1{4\rho^2}\right),
              \qquad \rho=b+(A+v)/(\sqrt2 Q).
 \end{split}
$$
Then $(-\partial_A^2-\partial_v^2+m_Q)U_Q=0$ exactly in $|v|<Q L_0$, $H_Q(v)<A<Q L_0$. Choose the box sufficiently small and then $Q$ sufficiently large that
$$
        m_Q\ge .95,\qquad |m_Q-1|\le C(1+|A|+|v|)/Q,
    \qquad |H_Q(v)|\le .01|v|,\quad |H_Q(v)|\le C v^2/Q .
 \tag{PS17}
$$
For this $i$ define the explicit entire solution of the flat limiting equation
$$
  U_\infty(A,v)=
    \frac12\sum_l c_{i,l}
      \left(\left.(-\partial_s)^k e^{-s v-\sqrt{1-s^2}A}
                                      \right|_{s=\beta_l}
           +\left.(-\partial_s)^k e^{-s v-\sqrt{1-s^2}A}
                                      \right|_{s=\alpha_l}\right).
 \tag{PS18}
$$
This solution has bottom value $v^k\mathcal J_i(v,0)$ and negative bottom derivative given by (PS12) at the listed orders. It has a polynomial times exponential bound, for each fixed derivative,
$$
   |\partial^j U_\infty(A,v)|
       \le C_j(1+|A|+|v|)^k
             \exp\big(.75|v|-.67\max(A,0)+.75\max(-A,0)\big).
 \tag{PS19}
$$
For $A\ge H_Q(v)$ the negative-$A$ contribution can thus be absorbed by a small increase of the coefficient of $|v|$. Equations (PS17) and (PS19) give
$$
            |(m_Q-1)U_\infty|\le C Q^{-1} e^{.83|v|}.
 \tag{PS20}
$$

We verify a bottom error bound on the **entire growing interval**. On $A=H_Q(v)$ we have
$$
     |QJ_{n,i}(H_Q(v)/Q,v/Q)-\mathcal J_i(v,0)|
            \le C Q^{-1}(1+|v|)^2 e^{.79|v|}.
 \tag{PS21}
$$
Indeed in (PS4) the difference between $\log Z(t)$ and $-Q\zeta t$ is bounded by $C(Q t^2+|t|)$, using the estimate on $\ell(t)-\zeta$ in §2. At this point $|t|\le C|v|/Q$. For real exponents $p_1,p_2$ use $|e^{p_1}-e^{p_2}|\le |p_1-p_2|\max(e^{p_1},e^{p_2})$ on each of the two branches. Their exponentials are bounded by $e^{.78|v|}$ by (PS5), (PS17). Moving the limiting expression from $A=H_Q(v)$ to $A=0$ costs at most $C |H_Q(v)| e^{.78|v|}$. Finally use the coefficient error in (PS11). This proves (PS21). All these errors are $O(Q^{-1})$ in every fixed smooth order on compact $v$ intervals, by (PS6) and smoothness of the scaled graph.

Since $q_W/q_F=u^k(1+O(u))$, the scaled bottom value in (PS15) equals
$$
       \chi(v/Q)\,[QJ_{n,i}(H_Q(v)/Q,v/Q)]\,v^k(1+O(|v|/Q)).
$$
The error from $1-\chi(v/Q)$ on the limiting term is supported on $|v|\ge cQ$ and bounded by $C Q^{-1}e^{.83|v|}$ by (PS19). Applying (PS21) and using (PS19) to move $U_\infty$ from $A=0$ to $A=H_Q(v)$ now proves
$$
       |U_Q-U_\infty|\le C Q^{-1}e^{.83|v|}
                      \qquad\text{on the bottom}.
$$
The same bound holds on the two sides by $|v|=Q L_0$ and on the top by its positive height of order $Q$ and (PS19). The bottom error has all fixed smooth norms $O(Q^{-1})$ on compact $v$ intervals.

By (PS20), the operator $-\partial_A^2-\partial_v^2+m_Q$ applied to the difference has absolute value bounded by $C Q^{-1}e^{.83|v|}$. A sufficiently large multiple of $Q^{-1}\cosh(.87v)$ is a supersolution for both signs, since $.95-.87^2>0$. The weak maximum principle gives in the whole scaled domain
$$
             |U_Q-U_\infty|\le C Q^{-1}\cosh(.87v).
 \tag{PS22}
$$
On fixed compact portions, including the bottom after the substitution $A=H_Q(v)+A_*$, the difference is $O(Q^{-1})$ in all fixed smooth orders. Indeed all coefficients and flattening maps are uniformly smooth there, the right-hand side of the difference equation has the same local derivative bounds by (PS17) and the explicit formula for $m_Q$, and the bottom errors have the bounds above. Apply local interior and Dirichlet boundary regularity on nested fixed compact portions. Since $H_Q=O(Q^{-1})$ there in every fixed smooth norm, the flattened limit is exactly (PS18). This argument justifies the branch selection in (PS8) for the true local equation including the variable radial potential and the two signs of $u$.

At the boundary, the unit-normal derivative in scaled coordinates is
$$
 \partial_{\nu_Q}U_Q
      =\frac{\partial_A U_Q-H_Q'(v)\partial_v U_Q}
                          {\sqrt{1+H_Q'(v)^2}}\Big|_{A=H_Q(v)}.
$$
By (PS22) and its local smooth version this is $\partial_A U_\infty(0,v)+O(Q^{-1})$ near zero in $C^k$.
From (PS16), using physical units and the fixed graph parameters,
$$
 Q^{k-j}\partial_u^j\dot q_{W,n,i}(0)
   =\left.\partial_v^j\big[\rho(H_Q(v)/Q,v/Q)^{-1/2}
                                    \partial_{\nu_Q}U_Q\big]\right|_{v=0}
   =b^{-1/2}\partial_v^j\partial_A U_\infty(0,0)+O(Q^{-1}).
$$
Here $\rho$ in the middle expression is evaluated on the physical graph at $u=v/Q$ and differs from $b$ by $O(Q^{-1})$ in $C^k$ on a fixed interval. The power $Q^{k-j}$ comes from $Y=Q^{-k-1}U_Q$, one normal derivative and $j$ tangential differentiations. By (PS12), (PS18) the last leading coefficient is $-b^{-1/2}\delta_{ji}$. This proves (PS3). The matrix in (PS3) is invertible for all sufficiently high modes. Its inverse is the identity plus $O(Q^{-1})$, so multiplying the profiles by this inverse leaves all exact vanishing conditions, reality, evenness, and uniform estimates intact.

## 6. Fixed artificial boundaries and locality

Here is the scope of the local insensitivity to artificial sides. In the scaled strip used above, suppose a difference solves the homogeneous equation and has zero bottom data on $|v|<c_* Q$ for some fixed $c_*>0$. Allow other bottom data and data on the sides and top bounded by $C Q^p e^{.81|v|}$, $p$ fixed. On every fixed compact portion near the origin the resulting response, including fixed derivatives up to the bottom, is $O(e^{-cQ})$ for some $c>0$. Indeed one can use as a supersolution for both signs the positive function
$$
             C' Q^p e^{-\delta Q}
                     \left(\cosh(.88 v)+e^{.15 A}\cosh(.82v)\right)
$$
for sufficiently small fixed $\delta>0$. The two summands are supersolutions by (PS17), since $.88^2<.95$ and $.15^2+.82^2<.95$. The first dominates the stated data wherever $|v|\ge \min(c_*,L_0) Q$, the second at a top with $A$ bounded below by a positive multiple of $Q$. The local derivative bounds follow as for (PS22). This covers changes in fixed cutoffs on the true wall outside the inner strip. It also covers remote trace changes with the stated bound. No bound on the response of an arbitrary global radiating geometry is built into this local result. That bound and any coupling to other angular frequencies must be supplied in the full return.

**bridge-return**

# Closing the augmented physical equations

## 1. Equations using independent trials

At zero change of coordinates $\epsilon=0$ work with the unshifted pair $(F,W)$ and its real-linear actual coupled inverse on $G_-,G_0$. Until realization we use the same local-background convention as (RG22). Given
$$
                (B,h_{\rm out},c,V)
          \in\mathcal B\times\mathcal O\times\mathcal C
                                      \times\mathcal Y_0,         \tag{BR15}
$$
where $\mathcal B,\mathcal O$ are the box and outer graph spaces described above, compute $h$ and the lifted trace (RG17) with numerator $T+\chi_0(J^0 B+J)$. Add the response of the supported form source $K_h V$ on the second component as in (RG22), **without** replacing $V$ by the computed field on the right. Use the output real field for (BR4) and the outer roots to obtain $B',h_{\rm out}'$. The output $V'$ is the resulting second field on the working chart in pulled coordinates. Set
$$
        (B-B',h_{\rm out}-h_{\rm out}', V-V')=0
                     \ \text{in }\mathcal B\times\mathcal O\times\mathcal Y,
                                                                    \tag{BR16}
$$
together with the exact three entries of the full isolated spectral matrix and both components of each fixed endpoint derivative, as before. There is no additional (RG20). The finite geometric and illumination variables of the earlier construction are allowed. At a solution the form source uses the computed field, giving precisely the pulled second equation. The two simple-root problems and divided root agree by (BR4). Where $J$ is not cut off the total real field is indeed $T+B+J^0 B+J$ in conjugated units. The returned graph lies on or above $h_-$, by the order at zero and the same compact-part and taper argument as for (RG19). Thus after undoing the second pullback and restricting the real component there are no auxiliary sources or boundaries in the actual exterior. The zero bottom jets of $V$ give (BR1) through degree $k+1$ on returning to physical coordinates. In (BR7), the low jets and all real mirror identities follow from (RG9), (BR2) and evenness of $T$.

These maps are continuously differentiable on small balls of the spaces indicated. For real outputs use the fixed trace lifting and (BR4), and for the second use (BR10)–(BR13). On the whole working chart the unshifted second field, except for the response to its own interior form source, is homogeneous with zero trace on the analytic bottom. This includes the contribution from the first trace. Its $\mathcal Y$ bounds therefore require only the local $H^1$ estimates already proved. The unperturbed jet relations on the seam hold for $V'$ by the last assertion of §1 of the weighted trial argument. All finite entries use the same separated pullbacks and the independent room projection of the earlier proof.

Use the local centers given in §1 of **Second physical quadrature**, together with zero local backgrounds in the observation balls and near the three spectral controls. The central shape and its spectral restoration are as in (PC11). This gives an exact auxiliary zero at $B=h_{\rm out}=c=0$, $V=W_0$. Working patches for the second component are taken small enough for this fixed Cauchy solution, before choosing any supports and $\tau$. We now prove the Fredholm and finite-completion properties at this zero.

## 2. The high-frequency block, including the actual inverse

The $B',h_{\rm out}'$ derivatives are compact into their indicated spaces by the larger-box estimate, unweighted higher bounds on the simple-root data and the real smoothing argument. The derivative of $V'$ in $V$ at the center vanishes since $K_0=0$. After splitting the quotient by (BR14), the $\mathcal Y_0$ component of $V-V'$ has identity in $V$. Thus modulo compact terms and bounded triangular operations the only block left to check maps $c$ to the quotient (BR14). In this reduction even a bounded noncompact block from $B,h_{\rm out}$ to the quotient would be harmless since those variables have their own identity blocks. Take the derivative at fixed $B,h_{\rm out},V$.

For a single free mode in (BR3) its inner shape column at the center is
$$
            \dot h=-\zeta(u)\,J_n(u,h_0)/T_a(u,h_0)              \tag{BR17}
$$
with angular factor and column index suppressed. The outer variable is unchanged. The numerator vanishes through $M$ and $T_a/u$ is nonzero. This is the exact direction. The real trace input contributes to the second component only through a homogeneous solution on the larger patch. The form source in the second component uses $W_0$. Subtract $\dot h\,\partial_a W_0$ with the chosen pullback cutoff from the resulting material derivative to get the local Eulerian derivative. Differentiating the change of variables, or subtracting the equation for the pullback of the unchanged local $W_0$, shows that this derivative is homogeneous in the chart with boundary data $-\dot h\,\partial_a W_0(u,h_0)$. The subtracted term does not affect any of (BR14) by its vanishing order.

Use the auxiliary zero-side-and-top Dirichlet solution for these data on an intermediate rotational chart to compute the high block. This use of a separated mode is legitimate because the difference between this solution and the actual Eulerian derivative is homogeneous with zero bottom throughout that chart, so has compact image in (BR14) by §2 of the weighted trial argument. The input norm controls all the local $H^1$ norms involved by the unweighted exponential margin in (BR2)–(BR3), the actual local inverse estimates and the local Dirichlet inverse with the high positive potential. This includes all mode mixing from the nonrotational parts of the true boundary. The simple auxiliary Dirichlet comparison needs only the high modes. With the pressure normalization of the symbol calculation, the difference between $\partial_{A_0}$ and unit normal is a triangular row change as in (BR14).

By the symbol chapter, the $j$th quotient entry for a unit free mode, divided by $Q_n^{j-k}$, tends to an invertible matrix of constants as $|n|\to\infty$ when the $k+1$ rows are taken together. The common factor of powers is precisely the one needed because
$$
        N_n^{q+k-j}Q_n^{j-k}\asymp N_n^q .
$$
The rows and controls have the identical exponential weight. Increasing $n_0$ gives an isomorphism on the high modes, with only finitely many missing quotient entries. Conjugate frequencies are always paired. This proves Fredholmness, with no loss of exponential weight on repeating the nonlinear solve.

## 3. Rank completion and the physical return

Consider a functional annihilating the derivative including all real cap plane columns at the auxiliary center. The $V$ column gives an identity into $\mathcal Y_0$ and zero elsewhere. Thus the $\mathcal Y$ functional factors through (BR14). The pressure coordinates of the quotient and the finite endpoint readings can be independently approximated by columns leaving the real working chart increment zero in the limit. For the pressure take any list of trigonometric polynomials in (BR14) and solve the homogeneous analytic Cauchy problem with polynomial transverse pressure on the bottom. Use the physical partial derivative $\partial_{A_0}$ for the data and zero Dirichlet trace, multiplying through by any analytic normal factors if needed. This gives legitimate local solutions on a fixed enlarged patch independent of the maximal angular number.

To check the last uniform-domain detail, at one angular number write the equation in $(u,A_0)$ as a first-order system in $A_0$ for $(N_n w,\partial_u w,\partial_{A_0}w)$. Its right side has the form $C_1(u,A_0)\partial_u+C_{0,n}(u,A_0)$ applied to that vector. One obtains it by differentiating the first two components, then using the equation with nonzero normal principal coefficient to determine the third. On fixed small complex disks the coefficients are analytic with bounds $C,C N_n$, respectively. Iterate the integral equation along the straight $A_0$ segment. For the term with $l$ integrations divide the available $u$-radius loss into $l$ equal parts. Its bound on a smaller disk is at most $[C|A_0|(l+N_n)]^l/l!$ times the initial norm, by Cauchy and simplex volume. This sums on fixed small widths by $l!\ge(l/e)^l$ and splitting the two powers. The initial tangential component is consistent and stays so by the system. This proves the fixed chart assertion.

Apply the real mixed approximation in **ring-density** on the larger patches, taking zero real increment on the strip and independent target increments in the observation balls. Convergence on smaller patches is sufficient for convergence in (BR14) by the homogeneous exponential margin and for convergence of the real, simple-root and observation derivatives by the usual estimates. The $c,B,h_{\rm out}$ variables are fixed in such a column. Thus the quotient functional and the endpoint part vanish by density of the finite Fourier sums in the weighted $\ell^1$ spaces. Spectral controls, leaving zero increments at the center on the chart, eliminate the spectral part.

For the remaining functional vary $h_{\rm out}$ and $B$. The physical real increment from the changed *second* form source is homogeneous with zero real trace on the entire real working strip. Its contribution to $B'$ and the outer roots can be approximated by real cap increments there. Varying $h_{\rm out}$ thus eliminates the outer functional by the identity block. On varying $B$ there is also a real trace change, but the actual real increment minus $J^0\dot B$ in conjugated units is homogeneous with zero bottom trace on the enlarged box of (BR4). Only this box matters now. The cap approximation with the larger-box margin gives convergence of the resulting $B'$ increment in $\mathcal B$, leaving the identity in $B$ again. This proves surjectivity with finitely many plane columns, by Fredholmness. Take finite kernel normalizations as in **ring-density**, now around (BR15) with $V=W_0$.

Approximate the auxiliary centers and realize the selected columns with finite physical illumination, thickening and connections exactly as in (RG22) and **cost16-plate**. To justify the same regular-zero passage in these stronger norms, note the following facts.

* For the unshifted backgrounds only the homogeneous errors on the two larger charts are used. Approximation to any needed local accuracy gives small $\mathcal B$ and $\mathcal Y$ errors by (BR4) and (BR13). The fixed finite spectral parameters are handled on the preselected ball by the same separated control-support perturbation. The new center $W_0$ is zero near those supports in the local-background prescription.
* The nonhomogeneous trial sources are **identical** in local coordinates for all realizations. Their supported form norms, including one parameter derivative, are bounded by (BR11) and the real trace estimates. The differences of their responses are homogeneous on the fixed analytic charts with zero bottom data. The local operator convergence in (RG22) gives the stronger norms, including first derivatives, by the homogeneous estimates already proved. The outer simple equations need only the fixed high real estimates. All geometry pullbacks, including the room contours, require only finite smooth bounds on the graphs. The remaining finite entries and the separate exposed test use precisely the separated estimates of the preceding real proof.
* Consequently the preconditioned derivatives and center errors are within the open contraction margins on a fixed small ball. Choose this ball also to keep the leading normal derivative coefficient in (BR1) within $1/2$ of its center value. The $\mathcal Y$ norm at $d_*=0$ controls the derivative of that order by absolutely summable Fourier series. Thus we may take the strict bound $c(\theta)>1/2$. After obtaining the regular zero, the small transformation to $(F,W)$ for $\epsilon>0$ preserves these estimates by continuity. For a fixed apparatus this is ordinary real-linear perturbation of the coupling at the outer boundary. Local differences with identical sources again solve homogeneous equations, so continuity holds in the same norms. No change in the actual incident wave is made.

The actual wall is smooth since the real datum is smooth for every input by (BR2)–(BR6), the real side has a fixed smooth boundary there, and the returned roots are smooth. Thus the restrictions used for the trial on the second component have yielded a genuine smooth solution by ordinary boundary regularity. This proves (BR1) and all the claimed physical constraints for one fixed profile of the real response.

## 4. Sharp budget and uniform realization

All profiles of the enlarged budget argument can be used with the same inner box $\mathcal B$, the same free mode space (BR3), and the same $\mathcal Y_0$. The analytic $J$ in (BR7) changes only the analytic term in the (RG16) and (EB7) estimates. In the box inputs, $B$ also has the fixed analytic extension at the seam. Thus the very same Taylor error and cost bounds apply. For completeness we verify why the compact-cover argument of (EB9) remains valid with (BR8).

Use the operator closure of §6 of **edge-dual-budget** for the map $J^0$ on the smaller homogeneous inputs obtained by extension. All limit operators retain (BR6) and the complex-neighborhood estimates, by the same weak source representation. They remain mode-preserving because each original operator is. In the norm of (BR9) for the contribution from $J^0B$ the tails in angular frequency are uniformly small, even after taking operator norms in the box input. This follows from (BR5) and the strict angular margin. For convergence in that norm it suffices to treat a fixed $l$ and finitely many modes, since the contraction series and its derivatives have geometric majorants on smaller balls. For $u$ close to zero use the strictly higher vanishing power proved after (BR9), applied to **differences**, for which the low moment terms cancel identically. Thus one gets convergence there by first shrinking the interval. On the remaining compact region the finitely many real derivatives defining the coefficient converge in operator norm by §6. This proves continuity of the root and its first derivatives in (BR8). It gives continuity of (BR16) with first derivatives, using only fixed unweighted orders for all the other uses of the varying response. In particular (BR11) and the local inverse bounds do not require convergence of minimal source projections.

Every member of this compact closure has the same regular finite-completion proof. Keep the auxiliary apparatus fixed on each implicit neighborhood as in (EB9), take a finite subcover including the open $\epsilon$ parameter about zero, and then choose one sufficiently small $\epsilon>0$. Uniformity of the sharp costs and the smooth compactness and strict mismatch conclusions now follow from **ring-close** and the unweighted higher derivative bounds of (BR7) and the outer equation. Here the order $k$ in (BR1) and the finite prefix are fixed throughout. At no step was the second equation reduced to that of a freely prescribed pressure on the physical body.

For the following nonparallel version the preceding chapters are used with the explicit changes in (CR1)–(CR2). The chapter **cost18-symbol** proves the whole additional symbol calculation including all needed Airy algebra. (AR4)–(AR5) and (AR9) are references to the local equation and Airy expansion rederived there. The rows (OS15) are taken on pulled-back conjugated fields in the fixed reference coordinates. The angular number and order letters of that chapter are local.

**cost18-symbol**

# Finite pressure rows in the presence of the whole real return

Use the circular construction with the choice $\alpha_{\rm wall}=0,\ d=1/(4b^2),\ E=0,\ \mu=d/30$ of (PC1)–(PC2). Here $d$ in (PC2) is the cubic graph parameter. The letters $\alpha,\beta$ below are slopes of individual phase functions. This chapter gives the finite high-frequency matrix on **genuine mirror-even auxiliary solutions**. The weighted estimates transferring a sufficiently long local expansion to the actual return are a separate step. All pressure derivatives to be fixed are finite in transverse order, on the entire circle. This calculation does not identify a physical second phase to infinite order.

## 1. Pressure ratio and the angle

Let $T$ be the new analytic comparison with $T(0,t)/\sqrt b=t^2/2+(d-\nu_0/24)t^4$, $\nu_0=1+1/(4b^2)$ and zero $x$ derivative. Its graph is $a=d u^3+O(u^4)$ because $\Re(t+ix)^4=-u^4$ on $a=0$. Use the formal lift of the second phase with conjugated leading term $\sqrt b\,p(\theta)au$,
$$
               p(\theta)=\epsilon\cos\theta,\qquad\epsilon\ne0.   \tag{OS1}
$$
The absence of an obstruction at degree six and the later scalar inverses are the constant lower-coefficient case of (PC2). For each fixed $N$ the formal pressure jet through order $N$ uses only finitely many wall coefficients. Indeed to fix the homogeneous terms through $N+1$ one uses the trace equations through $N+5$, since a free harmonic coefficient at degree $j$ is fixed at $j+4$. Keep the actual real return and variations fixed to a sufficiently higher order by including more even low tests in (RG3). The reference is rotational so all these second-phase pressure targets have the single factor $p(\theta)$. They are attainable as local comparison data by analytic zero-trace Cauchy solutions with pressure equal to a polynomial with these jets. The Cauchy solution then has the required field jets by the equation.

The ratio on the wall, using unit normal pressures or corresponding transverse derivatives of the two conjugated fields, is
$$
         r(u,\theta)=p(\theta)-\frac{p''(\theta)}{12b^2}u^2+O(u^3).
                                                                    \tag{OS2}
$$
For amplitude $P$ the terms of degree two and four divided by $\sqrt b$ are
$$
       P au,\qquad
       -d P\Re(u+ia)^4-\frac{(a^2+u^2)au}{12}
                         (\nu_0 P+b^{-2}P'').
$$
Degree three vanishes by the unchanged tangent and vanishing quadratic graph term. Differentiate in $a$, substitute $a=d u^3+O(u^4)$ and divide by the case $P=1$. The factors from the normal and $\rho^{-1/2}$ cancel by zero trace. The physical real pressure itself begins $u-u^2/(2\sqrt2 b)$. Thus prescribing just $u\cos\theta$ and one last power generally fails at low order. Use the actual formal pressure coefficients instead. One may increase $N$ to at least three for smaller objectives.

Reflection in $y$ cannot force oddness of a fixed real projection since it preserves the nonzero incident sinusoid. For a body invariant under $z\mapsto2z_0-z$, oddness of a real projection would require $\Re(\eta e^{iz_0})=0$ by the far asymptotic. The even part of the total has incident $e^{iz_0}\cos(z-z_0)$, outgoing correction and zero wall trace. Its correction times $\eta$ would be purely imaginary, hence zero by outgoing flux and Rellich. The entire wall cannot lie in the nodal planes of that cosine. If an oblique angular reflection produces two independent plane directions, keep the two phases at arbitrary prescribed values on a line going to infinity to rule out cancellation as well. The symbol below uses no division by $p$ or by its real derivative.

## 2. Actual separated controls

Use the isothermal meridian coordinates (AR4)–(AR5) for the new reference. In $\rho+i x=g(U-iA)$ let $g$ be analytic continuation of the arclength parametrization in the metric of length divided by $\rho$ on the reference curve. Take $g(0)=b,\ g'(0)=b(1+i)/\sqrt2$. The conjugated equation for $Y=\sqrt\rho\,\mathcal U$ is
$$
     (\partial_A^2+\partial_U^2+v(A,U)\partial_\theta^2+w(A,U))Y=0,
       \qquad v=|g'|^2/\rho^2,\qquad w=|g'|^2(1+1/(4\rho^2)).
$$
Here $v(0,U)=1$ and $c=v_A(0,0)=-\sqrt2$ since the curvature at the seam is zero. The ratio in these coordinates is $p+O(U^2)$. No global rotational symmetry of the actual material is assumed.

Put $h=1/n$ for angular number $n>0$. Use slopes $\alpha,\beta>0$ with $\alpha^2+\beta^2=1$ in a small open subarc of $\alpha>\beta$ as close to the diagonal as desired. Write $\zeta=(\alpha+\beta)/\sqrt2$, $\xi=(\alpha-\beta)/\sqrt2$. Take exact real solutions
$$
 \begin{split}
   J_n(x,t)&=2\cosh(\xi x/(hb)) Z_n(t),\qquad Z_n(0)=1,\\
   h^2 Z_n''&=\left((b+t)^{-2}-\xi^2/b^2
                  -h^2(1+1/(4(b+t)^2))\right) Z_n .             \tag{OS3}
 \end{split}
$$
Then $J_ne^{in\theta}$ is conjugated Helmholtz and exactly mirror even. On a fixed small tube there is a smooth expansion through every fixed order
$$
 Z_n(t)=e^{-\phi(t)/h}\left(a_0(t)+ha_1(t)+\cdots\right),
       \qquad \phi(t)=\int_0^t\sqrt{(b+s)^{-2}-\xi^2/b^2}\,ds ,
$$
with $a_0(0)=1$ and the other $a_i(0)=0$. For existence use $s=\phi(t)$ and the substitution $D=(\phi')^{1/2} Z_n$ giving $D_{ss}=(h^{-2}+q_*(s))D$. Extend the smooth $q_*$ past the upper end with compact support. Before normalization the solution $D=e^{-s/h}a$ is given by
$$
      a(s)=1+\frac h2\int_s^\infty(1-e^{-2(v'-s)/h})
                                       q_*(v')a(v')\,dv' .
$$
This is a contraction in every fixed smooth order at small $h$, differentiating in the $v'-s$ representation. Iteration and Taylor expansion of the exponential convolution with integral remainder give the claimed expansion. The jets at zero of its coefficients are rational functions of $\xi,\zeta$ regular when $\zeta\ne0$. Indeed the transport recursion from (OS3) divides only by $2\phi'(0)$ when successively computing derivatives at zero.

Each branch in (OS3) has factor $e^{-S/h}$ with $S=\phi(t)\mp \xi x/b$. On the first branch put $\beta(U)=S_U(U,0),\ \alpha(U)=S_A(U,0)$. At zero these are $\beta,\alpha$, interchanged on the other branch. Since $S_A^2+S_U^2=v$,
$$
 \alpha(U)=\alpha+\frac{c}{2\sigma}U+O((|\alpha|+|U|)^2),\qquad
 \beta(U)=\sigma+O((|\alpha|+|U|)^2)                              \tag{OS4}
$$
near $\alpha=0,\ \beta=\sigma$ for $\sigma=1,-1$. Indeed differentiate the phase equation in $A$ and use $S_{UA}(U,0)=\alpha'(U)$. The $S_{AA}$ jet stays finite. These expansions at $\beta=-1$ refer only to rational continuation of finite symbol coefficients. The physical controls only use the original positive subarc.

Require a linear combination of the $J_n$ to have zero transverse jet through a chosen degree $D_*$. It suffices to kill $(h\partial_t)^l J_n(0,0)$ for $0\le l\le D_*$ by evenness and the equation. These rows are regular at both points in (OS4) and have leading columns $2(-\zeta/b)^l$. A fixed list of $D_*+1$ distinct $\zeta$ thus gives a uniformly invertible moment matrix. Exact zeros will be imposed below.

## 3. Shape derivative and its local expansion

Suppose the real root is used explicitly near the seam with an independent homogeneous input as in (EB9). Add $J$ to its real defining field inside that chart, including it in the real auxiliary data where the zero-trace analytic remainder is formed. At fixed homogeneous input an incremental $J$ gives the displacement in $A$
$$
       \dot H=-J/P_F,\qquad P_F=\partial_A Y_{\rm root}
                         \quad\text{on the graph}.
$$
Here $J$ is evaluated on the graph, and $P_F$ has a simple zero at $U=0$. The Eulerian variation of the imaginary field consequently has Dirichlet datum $rJ$ with $r=(\partial_A Y_G)/P_F$. With $D_*$ large the terms converting the Eulerian pressure derivative to a material derivative vanish through every order tested, since $\dot H$ vanishes through $D_*-1$. The controls act only on the real field and on this geometry locally. This calculation uses the genuine imaginary pressure of the trial solve. To use (OS2) **at all trial inputs**, the actual trial pressure must obey the assigned low constraints there, or one needs an equivalent elimination of the mismatch terms. A final-point identity alone does not suffice.

Use rows
$$
    \mathscr D^e(1-\mathscr D^2)^q(-h\partial_A)\dot Y_G
      \ \text{at }U=A=0,\qquad
    \mathscr D=-h\partial_U,\quad
    e=0,1,\quad 0\le q\le q_e=\lfloor(N-e)/2\rfloor .            \tag{OS5}
$$
They are invertible triangular combinations of the normalized pressure rows through $N$. Use of $\partial_A Y_G$ instead of physical normal pressure means multiplication by a nonvanishing known smooth factor in the pressure coordinates **before** forming (OS5). In a Fourier output at number $m$ its own $1/|m|$ can replace $h$ as described below.

First use the fixed Taylor coefficients of the reference wall and of the assigned pressure ratio to any required finite order. After this step we specify the accuracy needed of all remainders. For angular input $n$ and output $n+\ell$, write $r_\ell$ for the coefficient of ratio frequency $\ell$, with $r_\ell(U)=p_\ell+O(U^2)$. Treat each exponential branch separately. Write $j(U,h)$ for its boundary trace, with $j(0;h)=1$. Put $y=A/h$. Factoring out $j$, the operator for this mode after multiplication by $h^2$ is
$$
 \partial_y^2-(1-\mathscr D_j^2)-
                (v(hy,U)-1)-(2\ell h+\ell^2h^2)v(hy,U)
                        +h^2w(hy,U),\quad
  \mathscr D_j=j^{-1}\mathscr D j=\beta(U)-h\partial_U+O(h).
                                                                    \tag{OS6}
$$
The last $O(h)$ is a multiplication series with smooth coefficients. The boundary value after division is $r_\ell$. The decaying formal solution in $y$ is obtained recursively at each order in $h$ as $e^{-\alpha(U)y}$ times a polynomial in $y$. At order zero this has amplitude $r_\ell$. At every later order solve the inhomogeneous equation with zero boundary value by the inverse of $\partial_y^2-\alpha(U)^2$ in this class. Equivalently solve $P''-2\alpha(U)P'=Q$, $P(0)=0$, on polynomials. It is a finite triangular operation dividing only by powers of $\alpha(U)$. At $U=0$ all coefficients needed in (OS5) are rational in $\alpha,\beta$ for a finite ratio jet independent of slopes. On the other branch the divisors are powers of $\beta$, so there is no pole at either point of (OS4).

Subtract the local answer for the boundary coefficient $p_\ell$ with shift **zero**, keeping the output row convention fixed. This is exactly $p_\ell$ times the original branch, relabelled with the output angular frequency, in the local expansion. Indeed the original branch has that trace and its actual expansion in $A=hy$ has the same decaying polynomial form, so the order-by-order uniqueness applies. These terms make zero contribution on summation of the exact zero-jet control, also for the unexpanded reference branch. This subtraction leaves the effects of the shift and the nonconstant part of $r_\ell$.

## 4. Leading Laurent terms after the branch conjugation

Set the weights of $h,\alpha,U,y$ equal to $3,1,1,-1$, respectively. Negative powers of $\alpha(U)$ are allowed. A rigorous interpretation is to replace $\alpha,U,h,y$ by $\delta\alpha,\delta U,\delta^3h,y/\delta$, take $\beta$ on the branch at $\sigma$, and expand in $\delta$ coefficientwise at each order of $h$. This is performed with $\alpha\ne0$ and $U$ close to zero, so the leading coefficient of $\alpha(U)$ is
$$
             t_*=\alpha+\frac{c}{2\sigma}U\ne0.
$$
The rational Laurent calculations at $U=0$ follow by differentiation and setting $U=0$. We use $t_*$ solely as a formal coordinate in this computation.

By (OS4), $1-\mathscr D_j^2$ has weight at least two and its term of weight two is
$$
                  Z=t_*^2+ch\partial_{t_*}.
$$
In fact $1-\beta(U)^2=\alpha(U)^2$, and $2h\beta(U)\partial_U$ gives $ch\partial_{t_*}$. The remaining terms have strictly higher weight. The weight-two part of (OS6) is therefore
$$
             \mathscr L=\partial_y^2-Z-ch y .                    \tag{OS7}
$$
The only weight-three term of the difference between shifted and unshifted operators is $-2\ell h$. The inverse in the polynomial recursion loses precisely two units in the lower bound on weight. This follows directly by the rescaling above of $\partial_y^2-\alpha(U)^2$ and the polynomial solution, whose limit after scaling uses $t_*$ in place of $\alpha(U)$. In particular the unshifted solution starts at weight zero. After the subtraction of §3 the solution has weight at least one, since the nonconstant boundary term starts at two. Its weight-one term is the response to the single constant shift $2\ell h$ applied to the leading unshifted solution. These statements can also be proved inductively in the order of $h$. The leading inverse uses the weight-two operator at $h=0$, and in the equations for later orders the only other weight-two terms are the two terms linear in $h$ of (OS7). In the subtracted problem, the common operator corrections of weight at least three applied to a weight-one difference do not contribute at weight three. Each induction step is triangular in the order of $h$.

Let $\mathcal F_\lambda$ be the boundary operator $-\partial_y$ on the decaying formal solution of $(\mathscr L-\lambda)Y=0$. Its precise interpretation is proved in §5. A normal derivative in (OS5) adds one to weight. Each factor $1-\mathscr D_j^2$ adds at least two, and $\mathscr D_j$ has leading value $\sigma$. Thus the row difference has weight at least
$$
                             w_q=2q+2,
$$
and its complete term of this weight is
$$
  2\ell p_\ell\, h\,\sigma^e
      \left[ Z^q\partial_\lambda\mathcal F_\lambda|_{\lambda=0}
                         \,1\right]_{t_*=\alpha}.                 \tag{OS8}
$$
Replacing $h$ in the **output rows** by $1/(n+\ell)$ modifies $\mathscr D_j$ and $-h\partial_A$ by relative factors $1+O(h)$, so the new terms of $1-\mathscr D_j^2$ have weight at least three. Hence (OS8) is unchanged. In particular it is the angular derivative of the leading pressure ratio which selects these rows. The order-two radial correction in (OS2) contributes at least weight three before applying the $q$ row factors.

## 5. Exact algebra of the leading operator

Put $\delta_*=ch$. The Poisson solution for (OS7) with added $\lambda$ is a differential-operator series in $h$ applied to the boundary datum. Its coefficients are $e^{-\sqrt{t_*^2+\lambda}\,y}$ times polynomials in $y$ with coefficients finite-order differential operators in $t_*$, by the polynomial recursion. Take the square root equal to $t_*$ at $\lambda=0$. Translation in $y$ by $y_0$ replaces $\lambda$ by $\lambda+\delta_* y_0$ and the translated solution is again in the same formal class after expansion. Consequently the solution obeys $\partial_y Y=-\mathcal F_{\lambda+\delta_* y}Y$. Differentiate once and evaluate at zero for arbitrary boundary data to get
$$
     \delta_*\partial_\lambda\mathcal F_\lambda
                  =\mathcal F_\lambda^2-Z-\lambda .              \tag{OS9}
$$
This determines the full series uniquely from its leading coefficient $\sqrt{t_*^2+\lambda}$. Indeed the anticommutator with this nonzero multiplier is invertible on differential operators of each fixed finite order. In decreasing derivative order the diagonal is twice that multiplier. All calculations are local where $t_*\ne0$.

The same anticommutator recursion gives the unique square root $L_\lambda$ of $Z+\lambda$ with that leading term. Its derivative is $\tfrac12 L_\lambda^{-1}$ by differentiating the square equation and applying uniqueness. Thus scalar Laurent substitution in $L_\lambda$ gives
$$
 \mathcal F_\lambda=\mathcal A(Z+\lambda),\qquad
 \mathcal A(s^2)=s+\sum_{m\ge1} a_m\delta_*^m s^{1-3m},
 \qquad \delta_*\,\mathcal A'(\tau)=\mathcal A(\tau)^2-\tau .    \tag{OS10}
$$
This is the scalar Airy expansion of (AR9). The operators being differentiated in the substitution commute with $L_\lambda$. Hence (OS9) proves (OS10) without any choice of a spectral calculus. Also
$$
                      \mathcal A(Z)\,1=t_* ,                     \tag{OS11}
$$
because $e^{-t_* y}$ with boundary one solves (OS7) exactly. In particular treating the branch trace as a constant plane carrier without its variation in $U$ would give the wrong leading operator.

### The negative Laurent coefficients needed

At $\lambda=0$ the operator $L=L_\lambda|_{\lambda=0}$ has weight one, by the square equation and its uniqueness. For every integer $j$, including negative $j$,
$$
        L^j1=t_*^j+\sum_{m\ge1}h^m a_{jm}t_*^{j-3m}.
$$
Indeed the series coefficients are homogeneous by scaling $t_*,h$ with weights one and three, starting with multiplication by $t_*^j$. Thus specialization at $h=1$ is legitimate as a formal Laurent series at $t_*=\infty$. The map from scalar Laurent series bounded above in powers of $s$ to series in $t_*$,
$$
                   s^j\longmapsto (L^j1)|_{h=1},
$$
preserves the highest nonzero power and is injective by triangularity. Products of commuting scalar substitutions agree with the corresponding operator products, before applying the operators to $1$. We need no assertion that evaluation on $1$ is multiplicative.

For $Q\ge0$ the matrix
$$
  \left([t_*^{-r}]\,( Z^q\mathcal A'(Z)1)|_{h=1}
             \right)_{0\le q\le Q,\ 1\le r\le Q+1}                \tag{OS12}
$$
is invertible. Suppose a polynomial $B_1$ of degree at most $Q$ gives a linear dependence. Then $(B_1(Z)\mathcal A'(Z)1)|_{h=1}$ equals a polynomial in $t_*$ of degree at most $2Q-1$ plus $O(t_*^{-Q-2})$. Its polynomial part is exactly
$$
            (P_0(Z)1+P_1(Z)\mathcal A(Z)1)|_{h=1}
$$
for polynomials $P_0,P_1$ of degrees at most $Q-1$, interpreted as zero for $Q=0$. Indeed $Z^l1$ and $Z^l t_*$ are polynomials with distinct leading degrees $2l$ and $2l+1$, and (OS11) applies. The scalar triangularity therefore gives, at $h=1$ and $\tau=s^2$,
$$
          B_1(\tau)\mathcal A'(\tau)-P_1(\tau)\mathcal A(\tau)
                      -P_0(\tau)=O(s^{-Q-2}) .                    \tag{OS13}
$$
The Airy coefficient lemma (AR2) rules this out unless $B_1=0$.

Here are details of that last lemma in the needed form. Write $\mathcal A_\pm$ for the substitutions $\pm s$. The scalar recursion has $a_1=1/4$ and
$$
      2a_m=\frac{4-3m}{2}a_{m-1}-\sum_{i=1}^{m-1}a_i a_{m-i}.
$$
The alternating signs give $|a_m|\ge(3m-4)|a_{m-1}|/4$. Thus neither branch satisfies a nontrivial quadratic or linear equation over $\mathbb C(\tau)$, since a quadratic radical at infinity has a convergent Puiseux series. If $B_1\ne0$, use the scalar formal equations $cy'=-\mathcal A_\pm y$, $c^2 y''=\tau y$. Form the quadratic expression
$$
 \mathcal Q[y]= B_1(cy')^2+cP_1\,y(cy')-(\tau B_1+cP_0)y^2 .
$$
Its values divided by $y^2$ on each branch are $c$ times the left side of (OS13) for that branch, by (OS10). In particular they are nonzero and $O(s^{-Q-2})$. The polarized mixed value divided by $y_+y_-$ differs from their mean by $-B_1(\mathcal A_+-\mathcal A_-)^2/2$, so is nonzero and $O(s^{2Q+2})$. These statements use only formal differentiation of a symbol $y$ with the specified logarithmic derivative.

The coefficient rows of $\mathcal Q,c\partial_\tau\mathcal Q,(c\partial_\tau)^2\mathcal Q$ in $y^2,y(cy'),(cy')^2$ have polynomial determinant $\Delta$. Evaluating them in the two pure columns and one mixed column as above multiplies $\Delta$ by a nonzero constant times $(\mathcal A_+-\mathcal A_-)^3$. In each evaluated column each step down applies $c\partial_\tau-\mathcal A_i-\mathcal A_j$, at worst increasing the upper degree by one. The evaluated determinant is $O(s^{-2Q-4+2Q+2+3})=O(s)$, so $\Delta=O(s^{-2})$ and $\Delta=0$. But dividing the columns by their nonzero first entries and the next two rows respectively by $s,s^2$ gives a leading Vandermonde with parameters $-2,2,0$, because formal differentiation lowers the degree by at least two. This contradiction proves (OS12).

## 6. Finite slope interpolation and the exact powers of frequency

Fix $N\ge3$ and put
$$
                    d_N=\lfloor N/2\rfloor+1 .
$$
For each $e'=0,1$ and $1\le r\le q_{e'}+1$ use the functional on rational functions on the slope circle
$$
    \mathscr L_{e',r}(f)=
            \tfrac12\sum_{\sigma=\pm1}\sigma^{e'}
             [\alpha^{-r}]_{\beta=\sigma\sqrt{1-\alpha^2}} f .
                                                                    \tag{OS14}
$$
There are $N+1$ columns. Fix expansion depth $J_0\ge d_N+2$ or any greater depth required in the application. Work on the finite span of the rational coefficient functions through that depth of the row differences in §3, the moment rows through $D_*$ of §2, and any fixed finite extra terms of the same local expansion. One may include each coefficient of a polynomial in $\ell$ or a finite boundary jet separately. There is no need to select different slopes for different values of these constants. Each $\mathscr L_{e',r}$ on this span is a real linear combination of evaluations on the allowed open subarc. Indeed an element vanishing on that subarc is identically zero as a rational function by the rational parametrization of the circle, so the evaluations span the finite dual. Complex coefficients are handled by complexification. Add slopes as needed for the Vandermonde matrix of §2. For fixed $r,e'$ the resulting combination kills every moment coefficient through $J_0$, by regularity at (OS4). Correct the residual moments **exactly** with the Vandermonde inverse. The coefficients change by $O(h^{J_0+1})$ in the unscaled sum. All slopes are then fixed and there is a common positive margin below one for both physical slopes.

Use the following normalizations, with $D_*=M$ and $N=k$ if the conventions of (BR2)–(BR3) are used. Write $\mathscr J_{e',r,n}$ for the unscaled combination of the actual $J_n$ of (OS3) prescribed by (OS14), including the exact moment correction. Take
$$
 \begin{split}
   J_{n,(e',r)}&=h^{\,1+(d_N-r)/3}\,\mathscr J_{e',r,n},\\
   \text{output }(e,q)&=h^{-(2q+2+d_N)/3}\,
       \mathscr D^e(1-\mathscr D^2)^q(-\partial_A)\dot Y_G(0,0).
 \end{split}                                                       \tag{OS15}
$$
The output here uses the full $-\partial_A$ instead of $-h\partial_A$ because the column has the leading factor $h$. Its remaining row gain is at most $h^{-d_N}$, since $2q+2\le 2d_N$, and every remaining column factor $h^{(d_N-r)/3}$ is bounded. When the output uses its own frequency, the extra ratio of input and output scales for a fixed shift is $1+O(h)$. For a term $h^m\alpha^{-r}$ at a pole of the unscaled calculation the weight inequality is $3m-r\ge2q+2$. Thus the power left over after (OS15) is
$$
                         m-(r+2q+2)/3\ge0.
$$
Every equality term occurs by depth $d_N$, since $r\le d_N$. The worst combined loss is at most $h^{-d_N}$. Since the other branch is regular at (OS4), the surviving constant matrix from (OS8) in these rows and columns is
$$
                      2\ell p_\ell\,
                  \mathbf1_{e=e'}\,\mathcal M_{q,r},
       \qquad \mathcal M_{q,r}
           =[t_*^{-r}]\,(Z^q\mathcal A'(Z)1)|_{h=1}.             \tag{OS16}
$$
The two diagonal blocks of $\mathcal M$ have sizes $q_e+1$ and are invertible by (OS12). All higher weight contributions at a fixed finite depth have at least $h^{1/3}$ left over. The symbol has been computed at actual positive slopes using (OS14) only as finite linear algebra. No glancing or growing waves need be physical inputs. In particular replacing the exact branch conjugation by a constant exponential in $U$ at all orders would miss (OS11) and would not establish (OS16).

## 7. Angular Fredholm property and the accuracy required

For (OS1) the two sidebands in (OS16) have $\ell=1,-1$ and scalar coefficients $\epsilon,-\epsilon$. For negative high input numbers the formulas are conjugated. Take the same angular weight $e^{s_0|n|}\langle n\rangle^m$, $s_0>0$, on the input coefficients of (OS15) and on the resulting row coordinates **after** their indicated multipliers. Here $\langle n\rangle=(1+n^2)^{1/2}$. For the principal finite-band calculation one may use weighted $\ell^1$ or $\ell^2$. On the positive half-line of high frequencies conjugation by this weight gives, modulo a compact operator and the invertible finite blocks in (OS16), the operator
$$
    \epsilon(e^{s_0}S-e^{-s_0}S^*)
       =\epsilon e^{s_0}(I-e^{-2s_0}(S^*)^2)S ,                  \tag{OS17}
$$
where $S$ is the unilateral forward shift and $S^*$ the backward shift. The second factor in parentheses is invertible by geometric series. The polynomial weight ratios for the two shifts tend to one. The negative half-line is determined by reality. This proves Fredholmness of this principal block in real coordinates with finite defect. There is no lower bound on the real function $|p'(\theta)|$ here. Omitting the exponential weight would invalidate (OS17). The bound may depend on $s_0$ and $\epsilon$.

For clarity the deduction for an actual linearization uses the following conditions. Keep the graph and real field jets fixed sufficiently far beyond the needed local expansions, and impose the true assigned low imaginary pressure in the trial solve where the derivative is taken. Use the explicit root shape variation of §3. For the assigned polynomial part of the ratio, only finitely many Taylor terms are needed. In fact terms $U^N$ and higher in the ratio are harmless at the symbolic level since at any fixed positive physical slope the local expansion of their response in the normalized rows (OS5) starts at $h^N$. This follows by using $U=h v'$ in the local Poisson recursion, or by counting one $h$ for each tangential derivative before evaluation at zero. The $U^i$ coefficient, $2\le i<N$, is fixed by the assigned pressure through $N$, with the same two angular harmonics as $p$. These terms obey the strict weight inequality of §4. For a fixed axisymmetric reference the local terms needed through depth $J_0$ involve only jets to bounded order. For example the recursion at step $j$ uses at most $2j$ tangential derivatives of lower data cumulatively, and at most $j$ normal Taylor steps in the coefficients. The additional $N$ row derivatives are finite. One may first choose the depth, then fix all graph and real field jets through a larger finite order, increasing the moment depth $D_*$ accordingly.

The profiles in (OS15) satisfy the size conditions of (BR2). Indeed on a fixed small real box the positive slopes $\alpha,\beta$ can both be kept between $.64$ and $.78$. In physical coordinates at zero the two components of the phase gradient in $(a,u)$ are $(\alpha/b,\beta/b)$, or the interchanged pair. By continuity use lower bound $.6/b$ in $a$ and upper bound $.80/b$ in $u$. All exact finite-size profile coefficients are bounded before the prefactor $h^{1+(d_N-r)/3}$. Equation (OS3) and its expansion give the fixed-order derivative bounds, including the extra factor $h$ in the profiles. On a complex ball of radius $r_*$ about a real point the first-order system for $(Z_n,hZ_n')$ has coefficients bounded by $C/h$ before integration. This and the explicit exponential in $x$ give a further continuation factor at most $C\exp(Cr_*/h)$.

For the remaining terms in a variable trial geometry one must bound errors in the same exponentially weighted output space. An error compact after (OS15) suffices. In particular a norm-small tail estimate $o(h^{d_N})$ before the combined losses suffices for bounded frequency shifts. More generally a compact error estimate must include the transfer between different input and output frequencies and the exact powers there. Merely proving an $O(h^N)$ bound at each fixed input mode without the weighted summability needed by the chosen Banach spaces would not suffice. This applies in particular to the unknown higher terms of $r$ and to cutoff and global responses. If the weighted local expansion has this accuracy, the complete angular block is Fredholm by (OS16)–(OS17), with the remaining finite defect to be handled by local approximation. No claim of a nonlinear calibration follows from a finite symbolic matrix alone.

## 8. Local error at the fixed analytic comparison

This paragraph concerns the center of the derivative with the exact analytic comparisons of §1 and explains the passage to (OS16) by (BR10)–(BR13) there. Take $k=N$, $M=D_*$, $\tau=s_0$. Write $q_{\rm B}$ for the polynomial weight exponent of (BR3) to distinguish it from the row number $q$. The imaginary background in the nonparallel case is a true local solution $G_*$ at the reference with its assigned analytic pressure. It has exactly the harmonics $\ell=\pm1$. The real comparison is $T/\sqrt\rho$. The center uses the unshifted wall. In the second equation the Eulerian derivative with respect to shape is obtained by subtracting the material term $\dot h\,\partial_a G_*$ with the chosen pullback cutoff in the chart of (BR7). Indeed differentiate the change-of-variables identity against interior tests, using the local equation for $G_*$. Thus the derivative solves the homogeneous physical equation on a fixed chart. Its conjugated bottom value is $rJ$ in the inner band, multiplied by the graph cutoff to join to zero variation outside. At the seam the material term makes no contribution to the rows. Other influences through the coupled sphere give homogeneous fields with zero bottom data here, covered by the homogeneous gain of (BR13).

For each positive slope in the finite list and each $\ell=\pm1$, take the formal solution of (OS6) through $J_0=4N+20$ or a larger depth, with boundary value the analytic function $r_\ell(U)$ and with the original factor $j(U,h)$ restored **exactly**. Multiply by the tangential cutoff of (BR7) on the bottom, extended constantly in $A$ on the reference chart, and by a fixed normal cutoff one near $A=0$. The tangential cutoff uses the bottom $u$ as a function of $U$ and is supported in $|u|\le1.11b\tau$. Thus this finite Poisson approximation has exactly the prescribed boundary value. On both branches the normal slope stays above $.6$ and the absolute tangential slope below $.80$ on the small band by choice of slopes and strip. Coefficients of the polynomial expansion and their fixed derivatives are bounded there since the slopes are in a compact positive arc.

For a unit input in a single column in (BR3), restore the factor of (OS15). The residual under the **unscaled** conjugated equation is bounded in each required fixed scaled smooth norm by
$$
 C N_n^{-q_{\rm B}} h^{J_0+(d_N-r)/3}
     \exp\{-\tau n+.80 n |U|-.5n A\}.                            \tag{OS18}
$$
In regions of differentiated cutoff use instead an exponentially small bound after applying the weight of (BR10). To check (OS18), (OS6) has a remainder of order $h^{J_0+1}$ after removing the exponential factors and a fixed polynomial bound in $A/h$. Taylor remainders in $A$ of the smooth coefficients obey that bound with further fixed powers of $A/h$. This follows by direct substitution, expanding $h j_U/j$ to that depth by §2. The polynomial is absorbed by reducing the normal exponent. Multiplication by $h^{-2}$ for the operator and by the column factor gives (OS18). On a physical ball of radius comparable with $1/N_n$ a derivative costs at most $C N_n$ and the same estimate follows in the scaled Hölder norm using one further derivative.

In the small chart $d_*/b$ of (BR10) and $\sqrt{U^2+A^2}$ have ratio between $.995$ and $1.005$ by linearization at zero. The weight $e^{s|n+\ell|}$ pays the entire exponential in (OS18), with strict surplus proportional to $n(|U|+A)$ where $s>0$. For $s=0$ the fixed tangential support and $.80\cdot1.12<1$ again give absolute exponential gain. Derivative supports of the cutoffs are at fixed positive distance from the seam. Thus the near-seam residual is small in (BR10) even with its factor $D_n^{-K}\le C h^{-N-1}$, and other errors are exponentially small. The scaled estimates are unaffected by the smooth coordinate change and conjugation. These are scalar form sources.

Subtract the approximation, using the zero-bottom estimate (BR13) on the residual with the homogeneous remainder on the larger chart. The bounded-domain $H^1$ cost of the actual derivative is controlled by the ordinary separated-source inverse of the fixed mixed system, using the smooth unweighted data. In fact the unweighted inputs of both the real trace and the displacement, even with any fixed number of derivatives, decrease exponentially by (BR2)–(BR3). The homogeneous remainder contributes a compact operator after the row normalizations, since (BR13) gives a strictly larger angular margin at the seam. The local particular response to (OS18) has small high-frequency tail in the required norm. More explicitly (BR10) applied to that source costs at most $C h^{J_0-N}$ on a normalized column. The seam traces of its response are bounded with weights $e^{\tau |m|} N_m^{q_{\rm B}+N-j}$ for the $j$th pressure derivative by the estimate at the seam. This dominates the output norm in (OS15) since $d_N\le N$. The trace estimate here uses only the derivative norm at the seam and does not require a homogeneous jet for the residual. These estimates sum in the weighted $\ell^1$ norm by the triangle inequality. The approximating normal derivatives themselves have the expansions of §§3–6 with their exact factors at the seam, so (OS16) is the principal matrix for the true linearization at this center.

For noncentral trials the mapping estimates for the nonlinear equations on the chosen angular spaces are needed separately. In particular one should not assert that all trial fields with nonzero prescribed jets have the strong vanishing factor in (BR10). A proof that the noncentral remainder has the stronger norm suffices, together with continuous differentiability of the residual and the center derivative proved here.

**cross-return**

# Two nonproportional physical leading coefficients with the sharp real cost

## 1. A second variant on an entire closed seam

The next version removes the constant leading pressure ratio in (BR1). Use **unrotated** coordinates $(F,G)=(\Re U,\Im U)$ throughout. Let $N\ge3$ be any fixed finite order. Fix a nonzero $\epsilon$, for example one. On the physical wall prescribe the true imaginary pressure through transverse degree $N$ on the entire circle to be that of the formal lift for
$$
                     p_2=\epsilon\sqrt b\cos\theta/2.             \tag{CR1}
$$
We prove this prescription in addition to the sharp real return, strict mismatch and other features, **in place of** (BR1), on a new material. In particular the reflection jets of both actual components are symmetric through degree $N+1$ everywhere on the circle, the real ones still through every order. The angular functions of the two leading terms are linearly independent over the reals. Every nonzero real combination therefore first occurs at transverse order two along the whole circle, meaning the coefficient function is not identically zero. It may have individual zeros. We do not require the imaginary phase to be symmetric at higher orders. The size of the physical apparatus and all neighborhoods in this argument may depend on $N$ and on the selected finite prefix. None of this gives a physical match.

Take $k=N$, $K=N+1$, and enlarge $q,M$ of (BR3) as necessary, for example $q\ge20(N+10)$, $M\ge100(q+N+10)$. Keep all the true low real coefficients fixed through $M$ and the graph through $M-1$. Thus the targets (CR1) through the stated order use only the fixed rotational comparison graph, by the order-four recursion of (PC12). They are independent of every unknown coefficient. For $G_*$ on the central chart use the exact analytic Dirichlet solution with the analytic polynomial pressure having these jets, in the chart coordinates of the physical bottom. Increase the number of prescribed terms of the polynomial at the center if desired without changing the physical tests. This local center has only the angular numbers $\pm1$. The reference $F$ solution and the two-domain interpretation are exactly as before. The new high-mode columns and rows are (OS15), and the Fourier exponential weight is $\tau$ in (BR3), with polynomial exponent $q$ there now denoted $q_{\rm B}$ to distinguish row numbers. Use paired cosine and sine through complex Fourier coefficients. The choice of analytic comparison charts and of the tiny transverse moment radius can be made after fixing these orders. All center patches needed for approximation fit on larger analytic collar charts by construction.

## 2. A residual space adapted to the row transformations

Use (BR10) with the **same derivative depth** $K$ everywhere. Denote the weighted spaces by $\mathcal L^{[l]}$, $\mathcal Y^{[l]}$ when $D_n^{-K}$ in the norm is replaced by $D_n^{-l}$, $l=1,K$. Keep the homogeneous jet conventions and zero-trace conditions in $\mathcal Y^{[l]}$. Use $\mathcal Y^{[1]}_0$ for the subspace of zero jets through $K$. In (BR15) use $V\in G_*+\mathcal Y^{[1]}_0$. Do not impose higher-order vanishing on the whole shifted trial.

For the last component of the output residual (BR16) take $\mathcal Y^{[1]}$ with an additional norm on its quotient jets. For each large $|m|$ conjugate by $\sqrt\rho$, change to the fixed reference coordinates of (OS5), and use the row expressions of (OS15) on that field with $h=1/|m|$. Require these $N+1$ numbers in $\ell^1(e^{\tau|m|}N_m^{q_{\rm B}})$, with the sum norm added. On the remaining finite modes use ordinary pressure coordinates. Call this graph-norm space $\mathcal Z$. The row map is well-defined on jets by the homogeneous recursion: in particular, the normal pressure on this reference boundary changes by a nonvanishing analytic multiplier and analytic reparametrization before applying the rows. Since only finitely many derivatives are involved, at each frequency these changes and their inverses are uniformly bounded on scaled jet lists. A scaled jet of order $j$ on the normal derivative means its ordinary derivative times $N_m^{-j}$.

This is a Banach space since individual jets are continuous at each frequency. There is a continuous inclusion $\mathcal Y^{[K]}\to\mathcal Z$, since (BR14) gives exponent $q_{\rm B}+N$ on scaled pressure jets, whereas every extra multiplier after scaling in (OS15) costs at most $N_m^{d_N}$ with $d_N\le N$. Conversely the quotient of $\mathcal Z$ by $\mathcal Y^{[1]}_0$ is the entire additional row space. Indeed the polynomials $t^e(1-t^2)^j$, $2j+e\le N$, are a fixed basis through degree $N$. Undo their row matrix and the extra powers in (OS15). The resulting scaled jets are bounded by a constant times the given row vector, and can be lifted as in (BR14) now using $D_n^{-1}$, at cost $N_n^{q_{\rm B}}e^{\tau|n|}$ on those scaled jets. The same argument shows the lift is bounded into $\mathcal Z$. Thus this quotient has a bounded right inverse. In particular a remainder in the **stronger** norm $\mathcal Y^{[K]}$ suffices for the nonlinear problem at every trial, even though the principal linear image belongs only to $\mathcal Z$.

## 3. Nonlinear gain without freezing the unknown pressure

In (BR8) increase $m$ to $3K+10$ and use the same proof through this depth. Write $h_c$ for exactly the linear free-column displacement (BR17), including its cutoff, and $\widetilde h=h-h_c$. Thus $\widetilde h$ includes the real input response, the outer variable and **all** nonlinear terms. On the full working chart, using the same cutoff extension of the shifts, we claim the following estimates for smooth maps of small inputs.

* The displacement and first derivative factors for $h$ have summable $N_n^{q_{\rm B}-1}$ scaled bounds with the weight $e^{s|n|}$ as in the proof of (BR11). Any product of at least two such factors, or a single factor from $\widetilde h$, has these bounds with an additional power $D_n^{-(K-1)}$ in the norm. The scaled bounds here include the $K$ derivatives and scaled Hölder difference of (BR10).
* Using $K_h$ for the unshifted minus shifted form as before, one has
$$
 K_h V=K_0'[h_c]G_*+\mathcal R,\qquad
            \mathcal R\ \text{has form data in }\mathcal L^{[K]}.
                                                                    \tag{CR2}
$$
The first term has data in $\mathcal L^{[1]}$. All bounds hold in continuously differentiable map norms on small balls. In (CR2) the remainder need not be quadratic in the real homogeneous input and outer variable.

Here are product details. In every tuple use $N_*=\max_i N_{n_i}$ and $\delta_*=1/N_*$. At radius $c\delta_*$, any shift factor other than the one carrying the largest frequency can be given the small factor $(d_*+\delta_*)^{K-1}$ by spending at most $C N_{n_i}^{K-1}$ of its polynomial weight. Indeed its derivatives at the small scale have, by the increased $m$ and Taylor as in (BR9), at least $K-1$ powers of $\min(1,N_{n_i}|u|)$ left for this estimate, through $K+1$ scaled derivatives on that ball. Use $|u|\le d_*$ at the center and enlarge it by $C\delta_*$ on the ball. The outer shift is supported at fixed positive distance from zero and has the fixed spare derivatives for the unweighted Fourier sum. The factor can also be taken for the **nonlinear** terms of the root estimate (BR9) before taking a first shift derivative. In fact for $l\ge1$ there are $l+1$ input frequencies, and at least one paired nonlargest input after pairing the $|u|^{-2l}$ factors. Through the needed $K+2$ derivatives the bound on that paired input has at least $K-1$ unused powers even after the division by $u^2$ and the differentiations. More explicitly for $0\le i\le K+2$ the bound on a paired function is
$$
 |u|^{-2}N^i\min(1,(N|u|)^{m-i})
       \le N^{i+2}\min(1,(N|u|)^{K-1}),
$$
and (BR9) gives the same bound for a paired coefficient after distributing the other inverse powers. The extra polynomial cost $N^{K-1}$ together with $N^2$ is available on the nonlargest input. For the linear term from $B+J^0B$ alone, the strict exponential margin and the fixed higher-order vanishing after the division give this improvement directly. More precisely its derivatives before the division through any required fixed order $j$ are bounded near zero by $C |u|^{M+1-j}$ times a summable exponential majorant from (BR5)–(BR6). This proves the first assertion by the same convolution as after (BR9). Passing from radius $c\delta_*$ to the output scale in each product costs at most the polynomial ratio already absorbed in (BR11), using $d_*+\delta_*\le j D_{\rm out}$ on a term with $j\ge1$ inputs, since $N_{\rm out}\le jN_*$. On an output ball around $Y$ the right side is at most $(j+c)D_{\rm out}(Y)$ with the distance term evaluated inside the ball on the left. This extra factor to the fixed power $K$ costs at most another exponential in $j$.

The gradient of $G_*$ vanishes at the seam, and has finitely many Fourier numbers with analytic coefficients. Its field tuple thus supplies one further power $d_*+\delta_*$ in the same estimate, including scaled derivatives. This proves the required bounds for the terms involving $G_*$ by the analytic expansion of the coefficients. It remains to consider a product of one or more shift factors with a field-tuple component of $V-G_*$. At its own frequency $n$ the component has the estimates of (BR10) with exponent one only. If $N_n=N_*$ the component supplies one power of $d_*+\delta_*$ and a nonlargest shift can supply $K-1$. Otherwise the component itself supplies **all** $K$ powers at cost $C N_n^{K-1}$ out of its own spare polynomial weight. Indeed at $d_*+\delta_*\ge\delta_n/4$ this follows from $D_n\le 5(d_*+\delta_*)$ and $N_n(d_*+\delta_*)\ge1/4$. At smaller radii, (BR12) holds for the component with the additional factor $C N_n^{K-1}$, since its $K$th derivative is bounded by that multiple of the original weighted summand there and the lower jets vanish. The same argument for the scaled Hölder term uses $\delta_*\le\delta_n$. Thus (BR11) with these powers proves (CR2). All extra powers are taken **before** reallocating the output frequency weight. Equivalently, for each nonlargest input the summable sequence remains the full original weighted sequence, because the factor needed in the estimate never exceeds its original polynomial weight. The estimates are multilinear on the stated subspaces and exponential at worst in the number of factors, proving the derivative assertions as well.

## 4. Fredholm derivative and physical completion

Use the residual of (BR16) with last target $\mathcal Z$. It is continuously differentiable. In detail, the strong remainder in (CR2) is mapped to $\mathcal Y^{[K]}$ by (BR13). For the linear term first use (BR13) with exponent one, proved identically. Its rows satisfy the additional norm by (OS15)–(OS18), including the compact correction from the actual global inverse. That calculation concerns the linear term **at the center** precisely because the only such term in (CR2) is already linear in $c$ with fixed comparison data. At a different setting of the separated geometry variables the change of its local inverse has zero bottom trace and solves the homogeneous equation on the larger patch. It is bounded into the stronger norm, with the same statement for first derivatives. All other unshifted data and the real lift also contribute only homogeneous fields there. The jet conditions for membership use the very high vanishing of the real shift. The fixed coordinate changes in (OS5) are needed only at the unshifted reference, for a residual in reference coordinates. At a zero the actual wall agrees through the prescribed order and the pullback is the identity to that order, so the final data in (CR1) are physical.

At the auxiliary zero the compactness of the real outputs and the identity block in the trial variation reduce the remaining operator to the quotient block as in §2 of **bridge-return**. This block is Fredholm by (OS16)–(OS18) and (BR13). In particular (OS17) is applied with $\tau>0$ fixed, not by a limit in the strip width. The row normalizations on finitely many low modes impose no restrictions on the unweighted approximation. In the annihilator proof the quotient functional again vanishes because any finite list of Fourier polynomials in the new coordinates can be obtained by prescribing just finitely many modes of the actual pressure derivatives. The Cauchy chart proof after (BR17) applies verbatim to the finite targets. The $V$ column at the center has vanishing form effect, and the remaining spectral, outer and box arguments of that proof require no vanishing of the comparison on the working strip. In particular possible form increments from the second component are approximated in the **real** chart with zero real trace, after the second quotient functional has been eliminated. This completes the derivative with finitely many columns and kernel normalizations.

For realization on the fixed ball use the same unshifted operator and true restricted responses as for (BR1). The only new weakly weighted linear term is identical in the local forms in each approximation, so differences of the resulting responses have exponentially controlled homogeneous norms. In particular the stronger quotient converges with one derivative without an assumption of uniform high norms away from the fixed charts. The estimates of (CR2) and the box and free-root bounds were in Banach norms, so the regular-zero argument persists by choosing the same open margins as there. We retain the same exact remote and spectral requirements. The energy equation is solved in both components in the physical fluid with no added right side once (BR16) holds. No change of phase coordinates is needed in this version. The compact-cover proof is identical with $m$ enlarged and $\mathcal Z$ as the target since the high linear term is independent of the budget response and the other terms use (CR2) with the stronger vanishing and the strict $B$ margin. For the continuity of the improved root terms in this argument, repeat the finite-mode and fixed-$l$ convergence after (BR17) with the extra power $D_n^{-(K-1)}$ in §3 above. Higher real vanishing and the exponential margin in the homogeneous-input contribution leave arbitrarily small errors near the vertex and in the high-frequency tail. All individual derivative bounds have the same reserve. This proves the variant claimed in §1.

One can also force a discrepancy from the formal lift specifically at the **next** transverse degree $N+2$ for the imaginary phase while preserving the stated finite tests. In the comparison $G_*$ use one further term of the pressure polynomial equal to the coefficient required by the formal lift through order $N+1$ **plus one**. The resulting additional possible angular number zero at order $N+1$ contributes $O(U^N)$ in the ratio. Its scaled contribution in (OS5) is $O(h^N)$ before row losses, as in §7 of **cost18-symbol**. More directly for this extra mode use $U^N$ in the smooth analytic ratio times the branch in (OS6). In the recursion for its polynomial solution each tangential derivative costs at least one power of $h$. The rows also put one such factor on each derivative. Thus at $U=0$ the expansion starts at $h^N$ or higher, and the error argument (OS18) is unchanged. Since $d_N<N$ it contributes compactly, also for this one new frequency shift. It changes no principal or Fredholm conclusions. Choose the contraction margins to retain a difference greater than $1/2$ everywhere in that next pressure coefficient, using the field norm and the high fixed graph jets. If $N+2\not\equiv2\bmod4$, the resulting degree-$N+2$ field discrepancy is a nonzero harmonic polynomial with zero leading real-axis trace, hence cannot be symmetric. If $N+2\equiv2\bmod4$, it is itself symmetric and the failed compatibility necessarily occurs **by** $N+6$ from (PC12). In this latter case the nonzero next-pressure discrepancy alone does not imply failure at degree $N+2$.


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

In the resulting return, the contribution $B+\mathcal P X$ obeys (MC1) in conjugated units for every $\theta$: all its Fourier coefficients satisfy these equations and differentiating is valid locally by the kernel bounds. Any real analytic even comparison and any added free even function $J$ also satisfy (MC1). The conditions therefore hold on the actual field since at these positions the physical fluid contains the positive diagonal, the local identity for $B$ holds and the graph is the returned root. This uses equations solved in the **entire exterior**, with the same outer radiation coupling as before. No extra amplitude is inserted on a ring. These tests stand in addition to the complex finite prefix enforced by the separate finite controls.

The compactness argument with **varying lists** deserves attention. As in §6 of the budget chapter, use the common ambient source space and (EB5) to take a closure in the local response operator norms. Each limit still has the baseline moment equations, including the fixed finite even tests and all odd jets at zero, by the same fixed-test weak convergence proof. It need not retain any particular nonconstant list. Neither the Fredholm proof nor the finite-dimensional completion at that limit uses extra list equations. All controls and open margins persist on an operator neighborhood, hence on finitely many such neighborhoods covering the closure. For a specified list choose its actual response inside the neighborhood and solve the full regular problem with **that** response. This enforces its exact additional equations and does not pass a moving individual observation through an unjustified limit. For any one fixed list the equations persist on smooth limits of those actual materials by ordinary local convergence. The uniform derivative and Taylor bounds are precisely the earlier ones since the source norm and the fixed low and even equations are the only data used in them. The uniform lower estimates use the same positive gap. This proves the joint cost and physical assertions once the analytic inequalities of the accompanying chapters are applied.

In particular, after a finite initial prefix one may impose both real endpoints of every pair in **any fixed subset** $\mathcal J$ of sufficiently large indices with $\sum_{j\in\mathcal J} j^{-2/3}<\infty$. Use
$$
 r_{jv}=(D+(2j+v)^{1/3})^{-1},\qquad
 s_{jv}=\sqrt{b^2+2b r_{jv}\cos\lambda_m+r_{jv}^2}-b ,
               \quad j=2^m(2i-1),\quad v=0,1.                  \tag{MC3}
$$
These are exactly the sampled radii and are uniformly comparable to $j^{-1/3}$ for large $j$. Merge coincident values. This also sets to zero the readings at all other longitudes of these radii. For example one can round indices of size $l^{3/2}\log^{3/2+\delta}(e+l)$, $\delta>0$, to the appropriate arithmetic progression for any one fixed direction. They are eventually strictly increasing and their required mass converges. Countably many directions can each be given such a tail by making its mass less than $2^{-m}$ after a finite start. This consequence imposes a stronger observation on each accepted index than the mere sign test. It does not pay the harmonic weight on any one of the original rays.

For the triple version the cylinder length is local to **sp16-cylinder** and the angular order $L$ is local to the subsequent chapters. The angular label $L$ is unrelated to the far distances of the illumination proof. We use a mass-orthonormal frame for the spectral matrix, and the weak low-moment normalization only for the angular entries, changing frame by the invertible matrix of the first three Fourier coordinates. Equivalently in the latter frame one must use energy minus mass, not energy minus the identity. The order and labelling of the chamber requirements are in **room-rank**.

**sp16-cylinder**

# A circular receiver with the full zero and first angular triple

## 1. Target and the exactly tuned comparison cylinder

Write \(M(x,y,z)=(-x,y,z)\), \(z+i y=\rho e^{i\theta}\), and \(Q=MA\setminus\overline A\). The model frequency is one. We construct a smooth rotational solid \(A\), with legal connected interior, boundary and own exterior, for which the whole Dirichlet eigenspace of \(Q\) at one is
\[
            f_0(s,\rho),\qquad
            f_1(s,\rho)\cos\theta,\qquad
            f_1(s,\rho)\sin\theta,\qquad s=-x\ \text{in }Q .     \tag{CY1}
\]
The zero angular member is the second level in angular order zero. The first angular pair is at the ground level of order one. The rest of the full spectrum is separated. We obtain an exact analytic wall collar of (PC11) near the sole crossing circle \(\{x=0,\rho=b\}\), a positive meridian sign for each factor near the circle, opposite pole signs for the zero angular normal derivative, and six independent smooth shape columns for the full symmetric matrix. The crossing circle and the analytic collar receive no motion in the calibration of this receiver.

Let \(j_0,j_1\) be the first positive zeros of the ordinary Bessel functions \(J_0,J_1\), respectively. Put
\[
       R^2=\frac{4j_1^2-j_0^2}{3},\qquad
       L^2=\pi^2\frac{4j_1^2-j_0^2}{j_1^2-j_0^2},
                   \qquad b=R .                                 \tag{CY2}
\]
Here \(L\) denotes cylinder length, independent of any angular cutoff or distance to illumination plates. In particular \(L/4<\pi\). For elementary bounds, \(j_0<5/2\) follows by evaluating the \(J_0\) series at \(5/2\). The partial sum through \((25/16)^4/(4!)^2\) is a negative upper bound by decreasing alternating terms in the tail. For \(0<z\le3,\ v=z^2/4\), the series for \(2J_1(z)/z\) is bounded below by \(1-v/2+v^2/12-v^3/144\), decreasing and positive on \([0,9/4]\). Thus \(j_1>3\), implying both \(L/4<\pi\) and \(b^2>23/4\).

On \(Q_0=\{0<s<L,\ \rho<R\}\) the two numbers
\[
             j_0^2/R^2+4\pi^2/L^2,\qquad
             j_1^2/R^2+\pi^2/L^2
\]
equal one. The corresponding meridian factors, with positive normalization constants, are
\[
      f_0^0=c_0\sin(2\pi s/L)J_0(j_0\rho/R),\qquad
      f_1^0=c_1\sin(\pi s/L)J_1(j_1\rho/R).                     \tag{CY3}
\]
Choose the real three functions in (CY1) orthonormal in ordinary volume. Separation uses the exact three-dimensional energy. In angular order \(m\ge0\) the meridian form is, up to the angular normalization,
\[
  \int\big(|f_s|^2+|f_\rho|^2+m^2\rho^{-2}|f|^2\big)\rho\,d\rho\,ds,
                \qquad \|f\|^2=\int |f|^2\rho\,d\rho\,ds.        \tag{CY4}
\]
Use the subspaces of \(H^1_0\) of the solid domain. In particular zero order does not impose a Dirichlet boundary at the axis. On the product cylinder expand first in the sine basis in \(s\). The radial eigenfunction solves Bessel's equation and regularity at the axis excludes the singular solution, also the logarithmic one at \(m=0\). The radial Dirichlet levels thus use the successive positive Bessel zeros. Nonzero radial solutions satisfying regularity are unique up to scale, and an endpoint zero is simple by ordinary differential equation uniqueness.

The second positive zero of \(J_0\) exceeds \(j_1\). Indeed \(J_0'=-J_1\) and \((zJ_0')'=-zJ_0\) show there is no such critical point up to \(j_0\), whereas Rolle's theorem gives one before the second zero. Thus in order zero the first axial mode with first radial zero is the only level below one, and the second axial mode with that radial zero is simple at one. In order one the first axial and radial modes give the only meridian level at one. For all \(m\ge1\) the common form core away from the axis follows by a cutoff at \(\rho\in[\delta,2\delta]\). The gradient error is bounded by a constant times the integral of \(|f|^2/\rho\) on this band, tending to zero. Thus in \(m\ge2\) the ground energy exceeds the order-one ground energy by at least \((m^2-1)/R^2\). These facts prove that the full isolated cluster at one is precisely three-dimensional, with just one lower eigenvalue counted with real multiplicity.

## 2. A smooth one-sided receiver with fixed analytic collar

Put \(t=\rho-b,\ a=(t-x)/\sqrt2,\ u=(t+x)/\sqrt2\). For the prescribed (PC11) sheet write \(d_0=1/(4b^2)\), \(\nu_0=1+1/(4b^2)\). Use the analytic local solution
\[
    (\partial_x^2+\partial_t^2+1+1/[4(b+t)^2])T=0,\qquad
    T(0,t)/\sqrt b=t^2/2+(d_0-\nu_0/24)t^4,\quad T_x(0,t)=0 .
\]
This is the noncharacteristic analytic Cauchy problem, with the even solution in \(x\). Its quadratic term divided by \(\sqrt b\) is \(au\), the cubic is zero, and on \(a=0\) the quartic is \(-d_0u^4\). For the last calculation the two contributions are
\(\nu_0(-x^2t^2/4+x^4/12)\) and \((d_0-\nu_0/24)\Re(t+i x)^4\). Divide \(T(uv,u)\) in \((a,u)\) coordinates by \(\sqrt b\,u^2\) and solve for \(v\) near zero, using the derivative one there. The chosen sheet is
\[
           a=h_0(u),\qquad h_0(u)=d_0u^3+O(u^4).
\]
Since \(x=(u-h_0(u))/\sqrt2\), this sheet has an analytic description \(\rho=b+f(x)\) with \(f(x)=x+O(x^3)\) and \(f'>0\) close to zero. In particular \(f\) is fixed by \(b\) before the smoothing parameter below.

We give a meridian construction with small \(\delta>0\). Take a smooth cutoff \(0\le\chi\le1\) equal to one on \([0,1]\), positive before 2 and zero on \([2,\infty)\). For \(0\le y\le b\) set
\[
       g_\delta(y)=\int_0^y \chi(v/\delta)
                       \frac{d}{dv}[-f^{-1}(-v)]\,dv ,
            \qquad d_\delta=g_\delta(2\delta).
\]
The integrand is defined as zero beyond the cutoff. Then \(g_\delta\) is strictly increasing through \(0<y<2\delta\), constant \(d_\delta\) afterwards, and equals \(-f^{-1}(-y)\) for \(0\le y\le\delta\). We have \(d_\delta/\delta\to\int_0^2\chi<2\). Take the entire negative face to be
\[
            x=-g_\delta(b-\rho),\qquad 0\le\rho\le b .
\]
The pole is on a smooth disk. On the positive side use
\[
          \rho=b+\chi(x/\delta)f(x),\qquad 0\le x\le L-\delta ,
\]
again interpreting the correction as zero beyond its support. This radius is at least \(b\) there. Make the transition from \((x,\rho)=(L-\delta,b)\) to \((L,b-\delta)\) by the following smooth bend. Choose a smooth increasing angle \(\psi:[0,1]\to[0,\pi/2]\), flat to its endpoint values, with \(\psi(1-v)=\pi/2-\psi(v)\). Integrate the tangent \((\cos\psi,-\sin\psi)\) times the constant \(\delta/\int_0^1\cos\psi\). Both required displacements have length \(\delta\) by the symmetry, and the flatness gives smooth joins to the constant-radius part and to the closing disk \(x=L,\ 0\le\rho\le b-\delta\).

Rotate this simple meridian boundary about the \(x\) axis and let \(A_\delta\) be its bounded interior. Its negative and positive descriptions join as the **same analytic graph** \(\rho=b+f(x)\) near zero. The two disks are smooth also at the poles. Every nonempty interior section perpendicular to \(x\) is a disk with the axis inside. The solid is ball-like with a compact connected smooth embedded boundary and connected exterior. Locally the fluid is \(a>h_0(u)\). At \(x>0\) wherever the reflected negative face is present, it has radius strictly below \(b\) and the positive face has radius at least \(b\). At \(x<0\) the reversed ordering holds. The only intersection of boundaries is therefore \(x=0,\rho=b\), transverse and orthogonal. The positive radial diagonal belongs to the unbounded common exterior around the whole circle. The union of the two solids with their boundaries is a solid with disk sections and one Lipschitz edge, its boundary a topological sphere. In particular the common exterior is connected.

The room \(Q_\delta=MA_\delta\setminus\overline{A_\delta}\) lies in \(s=-x>0\). At \(0<s<d_\delta\) it has an annular section with inner radius \(b-g_\delta^{-1}(s)\) and outer radius at least \(b\). At \(s=d_\delta\) the closed planar face is excluded. For \(s>d_\delta\) the section is the disk of the positive protrusion reflected to this side. To see that the open meridian is connected, in an annular section move to a radius strictly below \(b\) but above the inner face, then increase \(s\) past \(d_\delta\) along that radius. The inner radius only decreases during this step. The room is Lipschitz, smooth away from the crossing circle, with two smooth axis poles. A fixed smaller collar of its rim is given by the desired exact two sheets for each final \(\delta\). In that collar the signs to first order are \(a>0,\ u<0\) in \(Q_\delta\).

Every compact subset of \(Q_0\) lies in \(Q_\delta\) for small \(\delta\). All \(Q_\delta\) lie in an \(O(\delta)\) neighborhood of \(\overline{Q_0}\). In particular \(|A_\delta\triangle MA_\delta|\to 2\pi b^2 L\). These limits will be used only for the room spectrum. No convergence of a physical exterior to the scattering problem of a degenerate plate is invoked.

## 3. Six independent motions on the far cap

All the following first motions can be supported near the positive cap \(x=L\), away from its pole and its outer edge, and act by reflection on the outer boundary of the chamber. On the cylinder end \(s=L\) the outward derivatives of (CY3) and its two partners form the vector
\[
      D(\rho,\theta)=
       \big(A(\rho),B(\rho)\cos\theta,B(\rho)\sin\theta\big)^t ,
 \qquad
   A=\frac{2\pi c_0}{L}J_0(j_0\rho/b),\quad
   B=-\frac{\pi c_1}{L}J_1(j_1\rho/b).                            \tag{CY5}
\]
The symbols \(A,B\) in this formula are scalar cap slopes. The first is positive on \(0<\rho<b\), the second strictly negative. Their ratio \(B/A\) is real analytic and nonconstant on every open subinterval, since it is nonzero inside and tends to zero at the pole.

For smooth normal speed \(\varphi\) with compact support on this open cap, the derivative of the whole real symmetric energy matrix at the unit cluster in a transported mass-orthonormal frame is
\[
                          -\int\varphi\,DD^t\,dS .                \tag{CY6}
\]
To verify the formula, pull back energy and mass under a deformation with velocity \(X\). Subtract the derivative of the mass since the eigenvalue equals one. The remaining volume integrand on two eigenfunctions \(v,w\) is
\[
   (\operatorname{div}X)(\nabla v\cdot\nabla w-vw)
                 -\nabla v\cdot(DX+DX^t)\nabla w .
\]
Terms differentiating the frame cancel by the original eigen-equations and differentiated normalization. The displayed integrand is the divergence of
\[
       X(\nabla v\cdot\nabla w-vw)
           -(X\cdot\nabla v)\nabla w-(X\cdot\nabla w)\nabla v .
\]
Only the smooth cap enters the flux. Both functions have pure normal gradients there and the result is \(-\varphi\,\partial_\nu v\,\partial_\nu w\). This calculation holds on the nonsmooth cylinder and later on the room since the motion is confined to a smooth patch. The transported frame is justified in §4.

Choose two smooth nonnegative radial annular bumps \(\varphi_1,\varphi_2\) concentrated about different values of \((B/A)^2\) in a fixed compact interior annulus. Their two columns in the diagonal coordinates \((00,11=22)\) are the negatives of
\[
     \left(2\pi\int\varphi_i A^2 \rho\,d\rho,\
                       \pi\int\varphi_i B^2 \rho\,d\rho\right).
\]
They are independent for sufficiently narrow fixed supports. These are the two axial parameters for calibrating the two meridian levels. They allow \(R,L\) and the circle to remain fixed, with no rescaling of the prescribed (PC11) wall. Add four speeds of angular orders one and two, taking a nonzero smooth nonnegative radial bump times each of \(\cos\theta,\sin\theta,\cos2\theta,\sin2\theta\). Their independent entries are \(01,02,11-22,12\) by Fourier orthogonality and the nonvanishing integrals against \(AB\) or \(B^2\). The full six real columns are therefore an isomorphism onto \(\operatorname{Sym}(3,\mathbb R)\).

There are also six **localized** columns on arbitrarily small disks if desired. On any open annular patch the matrices \(DD^t\) span the full space. If a symmetric matrix annihilates them, for fixed interior \(\rho\) evaluate the resulting trigonometric polynomial on an interval of angles. Its order-one and order-two terms force the two mixed entries, the off-diagonal first-mode entry and the difference of the two first-mode diagonal entries to vanish. The remaining constant gives a relation between \(A^2\) and \(B^2\), forcing both coefficients zero. Choose six distinct points with independent matrices and smooth unit-integral bumps in sufficiently small disjoint neighborhoods. Either basis of controls can leave a smaller closed polar disk free for the attachment and separated patches for any other finite construction.

Use genuine ambient diffeomorphisms depending smoothly on the six parameters \(\alpha\). In positive coordinates one can take the map
\[
 (x,y,z)\longmapsto
      (x+\chi_L(x)\textstyle\sum_i\alpha_i\varphi_i(y,z),y,z)
\]
with \(\chi_L=1\) near \(L\), supported in a fixed small slab about \(L\) entirely in \(x>3L/4\). The azimuthal functions and their cutoff factors have support in the selected annuli. On a small parameter box this map is invertible by monotonicity in \(x\). Reflect it to get the chamber deformation \(D_\alpha\) in \(s>3L/4\). It is the identity elsewhere. The moving room is exactly \(D_\alpha Q_\delta\) because the original positive-side motion is separated from the reflected solid and its reflected motion is separated from the own negative face. The signs of the cap speeds in the chamber are as in (CY6). The maps are independent of \(\delta\) for all sufficiently small \(\delta\). Apply both maps on their disjoint supports for the paired geometry. The same intersection, ordering, topology and access therefore hold after the motions.

## 4. Uniform differentiable spectral convergence and exact calibration

We include the parameter argument since simple continuity of separate test quotients would not calibrate the full matrix. In a fixed enclosing ball let \(V_\delta=H^1_0(Q_\delta)\) with zero extension. A weak \(H^1_0\) limit of such functions with \(\delta\to0\) is supported on \(\overline{Q_0}\) by the inclusions of §2, hence belongs to \(V_0\) by the Lipschitz trace characterization. Conversely tests in \(C^\infty_c(Q_0)\) belong to \(V_\delta\) for small \(\delta\), and these are dense in \(V_0\). In particular the missing thin negative disk does not leave an internal trace condition in the open limiting cylinder.

On each fixed \(V_\delta\) use the pulled energy and mass
\[
  a_\alpha(v,w)=\int J_\alpha
       ((\mathrm d D_\alpha)^{-t}\nabla v)\cdot((\mathrm d D_\alpha)^{-t}\nabla w),
       \qquad m_\alpha(v,w)=\int J_\alpha vw .
\]
Here the gradient multiplier means the inverse transpose of the Jacobian matrix of the map \(D_\alpha\), and \(J_\alpha>0\) denotes its Jacobian determinant. All integrations can use the enclosing ball after extension. These coefficients and their parameter derivatives are uniformly continuous in the parameters in \(L^\infty\), and \(a_\alpha+m_\alpha\) is uniformly coercive. For clarity denote the shifted resolvent on the fixed ambient \(L^2\) space by
\[
  \mathcal K_{\delta,\alpha} f=J_\alpha^{1/2}v,\qquad
     (a_\alpha+m_\alpha)(v,\phi)=\int J_\alpha^{1/2}f\phi
                                   \quad(\phi\in V_\delta).       \tag{CY7}
\]
It is compact self-adjoint, with positive eigenvalues \((1+\lambda)^{-1}\) exactly for the Dirichlet spectrum of \(D_\alpha Q_\delta\), counting multiplicity. Parameters at zero change the geometry by the indicated speeds. At fixed \(\delta\) the resolvent is smooth by bounded coercive inversion.

For \(\delta\to0\) the convergence of (CY7) and its first parameter derivatives to their cylinder counterparts is uniform in operator norm on a smaller closed box. Indeed take any sequence \(\alpha_i\to\alpha\) and \(L^2\) inputs \(f_i\rightharpoonup f\) with bounded norms. Coercivity bounds the solutions in \(H^1_0\) of the enclosing ball. Subsequence weak limits are in \(V_0\), and strong \(L^2\) convergence follows by compactness. The weak limit solves the limiting equation by the compact tests described above. Testing by the solution itself gives convergence of the energies, since the right sides converge in this pairing by weak-strong convergence. Uniform convergence of the coefficients and coercivity yield strong \(H^1_0\) convergence. Each differentiated equation has forcing
\[
       \int (\partial_{\alpha_j}J_\alpha^{1/2})f\phi
              -(\partial_{\alpha_j}a_\alpha+
                            \partial_{\alpha_j}m_\alpha)(v,\phi)
\]
at the corresponding parameters and inputs. The form-derivative terms converge strongly in the ambient dual by the just proved energy convergence. The first terms converge there by the compact embedding \(L^2\to H^{-1}\). The same testing argument gives strong convergence of the differentiated solutions. The output multipliers in (CY7) and their derivatives cause no difficulty. Applying the two convergence statements also to the fixed cylinder with the same weak input sequence proves the claimed operator norm assertions by contradiction on varying unit inputs and compactness of the parameter box.

Take a fixed small contour about \(1/2\) separating its triple cluster from the remaining spectrum of \(\mathcal K_{0,0}\), including zero. By the spectral gap and shrinkage of the parameter box, the same contour works for (CY7) with rank exactly three and a fixed separation from the rest. The Riesz projections and their first derivatives converge uniformly by the resolvent identity. Project the three functions of (CY3) with their angular factors and normalize by the inverse positive square root of the resulting Gram matrix in the ambient \(L^2\) space. The compression of (CY7) in this frame is positive definite. Its inverse minus \(I\) is the full three-dimensional energy matrix \(\mathcal A_\delta(\alpha)\). The transported physical frame is obtained by dividing by \(J_\alpha^{1/2}\) and undoing the pullback. The frames and energy matrices converge in the required \(C^1\) sense. In particular the latter converge with first derivatives in finite matrix norm. For fixed domains the frame derivatives needed for (CY6) can also be taken in the energy space. Insert one factor of (CY7) on the contour using the resolvent identity and the fact that the contour excludes zero.

First use just the two radial parameters \(\lambda=(\alpha_1,\alpha_2)\). The pullback and projection now commute with rotations and reflection in the meridian. Thus in the chosen basis
\[
       \mathcal A_\delta(\lambda,0)
          =\operatorname{diag}(\lambda_{0,\delta}(\lambda),
                       \lambda_{1,\delta}(\lambda),
                       \lambda_{1,\delta}(\lambda)).
\]
In fact the projected zero-order vector remains rotationally invariant and the first-order plane carries the same real two-dimensional representation. The Gram normalization preserves these subspaces and the two meridian factors of that plane coincide. At \(\delta=0,\lambda=0\) the two entries are one and their joint derivative is invertible by §3. By the uniform \(C^1\) convergence there exist \(\lambda_\delta\to0\) with both entries **exactly** one. Explicitly subtract the fixed inverse cylinder derivative times the two errors from \(\lambda\). On a sufficiently small fixed ball the derivative of this iteration has norm below \(1/2\) for all small \(\delta\) and its value at zero tends to zero. It maps that ball into itself and has a fixed point. All six derivatives at the resulting center retain full rank by (CY6) and convergence. The same reasoning for the localized basis gives full rank on separated disks. At the final wall one may replace every ambient speed by its true normal component since only that component appears in the shape derivative.

The full spectrum still has exactly one eigenvalue below this cluster, of angular order zero, and a gap above the cluster. For example apply the same contour proof to the single lower level of the limit, which retains its angular order by the rotational projection. No other levels enter from the remaining spectrum by norm convergence. This identifies the two indices claimed in (CY1), and in particular puts every \(|m|\ge2\) strictly above one. Fix a sufficiently small positive \(\delta\) after the sign checks below. We call this calibrated central body \(A\).

## 5. Signs in the whole inner strip and on the two pole patches

Retain the orientations in (CY3) when projecting and normalizing. In a fixed band about \(s=L/4\) the chamber and the cylinder agree for all sufficiently small \(\delta\). The two levels are exactly one after the axial calibration, and the three normalized functions converge in \(L^2\) there to the cylinder functions by §4. The equation for their differences, with zero Dirichlet condition on the fixed lateral wall, gives convergence in every fixed \(C^k\) on a smaller closed band. This follows by interior and smooth Dirichlet boundary estimates on a finite cover, followed by Sobolev embedding. At the axis these are ordinary Cartesian interior estimates. At the section \(s=L/4\) the limiting zero-order factor is positive in the open disk and has simple negative outward slope on its rim. The first-order factor is positive for \(0<\rho<b\) and has simple zeros at the two ends. Apply the convergence of the functions and their first derivatives on a fixed radial segment, taking \(\theta=0\) for the cosine mode. Using the common endpoint zeros gives, with a fixed \(c>0\),
\[
      f_0(L/4,\rho)\ge c(b-\rho),\qquad
      f_1(L/4,\rho)\ge c\rho(b-\rho)\qquad(0\le\rho\le b).
\]

On \(Q\cap\{0<s<L/4\}\) the negative part of \(f_0\) belongs to \(H^1_0\), since the cut trace is nonnegative and all other boundary traces are zero. The cut domain is Lipschitz. Testing the equation by the negative part gives equality of its squared gradient and squared \(L^2\) norms. On extending by zero into the slab \(0<s<L/4\), one-dimensional Dirichlet Poincaré in \(s\) makes the first at least \((4\pi/L)^2>1\) times the second. Thus \(f_0\ge0\) in the strip. Connectedness of the strip, the section sign and the strong minimum principle applied to \(\Delta f_0=-f_0\le0\) give strict positivity throughout the open strip, including all its interior axis points. This also gives a strictly negative outer normal derivative at the inner pole \(s=d_\delta,\rho=0\) by Hopf.

At the outer pole \(s=L,\rho=0\) the geometry is unchanged on a fixed neighborhood since the axial controls avoid the pole. The same smooth boundary convergence gives a strictly positive outer derivative of \(f_0\) there, using \(2\pi c_0/L\) in the limit. One can also check smooth convergence at the inner pole after translation by \(d_\delta\) in \(s\). A fixed small flat half-neighborhood of that pole is an exact translate from the cylinder, with \(L^2\) convergence of the translated functions by the strong ambient convergence and continuity of translation.

In angular order one the meridian ground factor can be taken positive off the axis in the entire chamber. Indeed the absolute value preserves (CY4) and minimizes the same form, and on \(\rho>0\) the strong positivity principle applied on interior patches gives positivity on the connected meridian. Simplicity there also follows from the single meridian level in §4. The orientation is the one already chosen at \(L/4\). To locate the axis behavior put \(w=f_1/\rho\) and treat \(\rho\) as radial distance in four transverse variables. Then
\[
                w_{ss}+w_{\rho\rho}+3\rho^{-1}w_\rho+w=0 .
\]
This lift extends smoothly at the interior axis and at both pole disks. Indeed the cosine eigenfunction on the line \(\theta=0,\pi\) is a smooth odd function of the signed transverse coordinate across zero, including up to the flat polar boundaries. Its quotient by that coordinate is smooth even, giving a smooth radial lift by Taylor expansion to every finite order. The displayed equation holds at the axis by continuity. The lifted function is nonnegative, positive in the interior by the strong minimum principle, and has strictly negative outward derivative at the two poles by Hopf in five dimensions.

Write \(d_{i,\mathrm{in}}\) and \(d_{i,\mathrm{out}}\) for chamber normal derivatives of \(f_i\) on the planar disks centered at the inner and outer poles, with no angular factors. These local slope symbols are independent of the cubic coefficient of §2. We have
\[
\begin{array}{ll}
 d_{0,\mathrm{in}}=-a_{\mathrm{in}}+O(\rho^2),
     &d_{0,\mathrm{out}}=a_{\mathrm{out}}+O(\rho^2),\\
 d_{1,\mathrm{in}}=-b_{\mathrm{in}}\rho+O(\rho^3),
     &d_{1,\mathrm{out}}=-b_{\mathrm{out}}\rho+O(\rho^3),
\end{array}
 \qquad a_{\mathrm{in}},a_{\mathrm{out}},b_{\mathrm{in}},b_{\mathrm{out}}>0 .
                                                                    \tag{CY8}
\]
The remainders use ordinary smooth rotational parity for \(f_0,w\). In particular the two order-zero pole signs are opposite and the two lifted order-one signs coincide. This supplies the signs required by (RM3) in **room-rank**. The passage from interior positivity to a nonzero corner coefficient is a separate corner comparison. None of the pole or strip arguments supposes a smooth chamber eigenfunction up to the edge.

## 6. Use with finite plates, connections and simultaneous chamber controls

The signs and separated factors just proved concern the exactly tuned **rotational center**. We record why it may be used in the receiver steps of **illumination**, **receiver**, **cost16-plate** and **ring-density**.

* Fix the small positive \(\delta\) first. The two smooth pole disks contain open annuli for the controls of §3 or the additional rows of **room-rank**. Choose their supports separated from the poles themselves. An arbitrary chamber speed there is realized by a physical wall speed on the corresponding side, with a sign reversal for the inner disk, since the chamber outward normal there points into \(A\). The material and mirror motions are paired by reflection. On such compact supports the opposite wall has strictly positive separation and the speed is unrestricted in a small parameter neighborhood. Use a fixed ambient extension in each side and its reflected extension on the other side. The paired map preserves the ordering and acts on the whole room. For polar supports on both sides choose thin, disjoint ambient neighborhoods, possible since \(d_\delta>0\). The size of the parameter neighborhood may depend on the final receiver.
* At the rim there is a full uniform strip on which the physical trace chart agrees with the analytic graph of §2. Working tubes and supports of any small local deformations can be chosen inside it after fixing \(\delta\). The chart is disjoint from both pole regions. Formula (MP13) of **cost16-plate** applies verbatim to this \(h_0\), with \(M\) exchanging \(a,u\). In particular the forward paired motion of the two sheets can be used directly in the room forms. The ray \(x=0,\rho>b\) at every angle lies in the unbounded common exterior. On the central receiver the exterior off thin closed working neighborhoods stays connected as required for approximation in **ring-density**. Indeed one may push paths in each thin boundary band outward past its thickness within a slightly wider tubular band. A continuous increasing change in the normal distance, equal to the identity away from that larger band and raising distances above the removed thickness over its footprint, does this simultaneously over the circle. Points already outside the removed smaller band can be joined to their pushed positions along the normal, taking the removed bands to be closed subgraphs of thickness over their footprints. Use the same operation on the separated control patches. Small disjoint interior observation balls at positive distance from these patches can be bypassed by detours in disjoint collars. This argument works separately in each small perturbed central exterior. Thus the use of any fixed finite number of such control patches requires no global radial graph.
* The positive cap has a smaller unused polar disk on which the wall is \(x=L\), with the entire forward half-ray from the pole clear. Place the finite plate array in the open positive \(x\) cap of **illumination**. At sufficiently large distance the plates, whose sizes are of order the square root of that distance, all lie beyond \(x>2L\), disjoint from the bounded central receiver and its mirror. One may choose the distance after fixing all central neighborhoods. The trunk exits through the unused positive disk. Route the tree entirely in \(x>3L/4\), outside the receiver except for its attachment, with the branching and detours far beyond the central region. The complement of finitely many disjoint plate disks there is path connected by detours around their rims. Smooth arcs can be made disjoint by perturbing them in dimension three and entering the faces at regular disks away from designated centers. Use disjoint rounded hubs for the branches. All protected sets on the central receiver and the selected exposed reflected observations remain clear. At fixed large distance thicken the disks to smooth slabs containing them and the arcs to tubes, rounding each join in a shrinking neighborhood. The appendages lie inside neighborhoods of the fixed plates and tree shrinking to zero width, with no undesired contacts. The construction can retain the whole central solid. In particular each tube joins previously distinct ball-like pieces along boundary disks, which keeps a ball-like material with a smooth single boundary. Add the tree and its reflection to the original union. The two additions are disjoint and attached only at the prescribed disks, so the union retains an embedded sphere boundary, locally Lipschitz also at the old edge. Its exterior is connected. The chamber acquires the reflected connected appendages at its outer face, and the only crossing is still the original circle.

Here is the precise stability of the spectrum in that operation. At fixed finite plate positions let the positive width tend to zero. Use a fixed ball containing this whole configuration. Every weak limit of the zero-extended chamber form domains is supported on the closure of the central chamber together with the reflected plates and tree. The added sets have volume zero. Thus the limit belongs to the original \(H^1_0(Q)\) by its Lipschitz boundary, and interior compact tests from \(Q\) remain admissible. Small control maps on the central patches can be fixed independently of width. Small plate translations likewise use fixed smooth ambient maps equal to translation near each plate and extended over the approaching arcs by cutoff, with their reflections on the other side. They can be supported away from the center. Under these pullbacks exactly the proof of (CY7) gives norm convergence with first derivatives on fixed small finite parameter boxes, with a limiting three-level matrix independent of the plate displacements. In particular the whole six-row control remains invertible. With just these rows imposed one can restore the **entire** unit triple at positive width by small cap parameters, using the fixed-inverse contraction of §4. If further equations are imposed simultaneously it is their joint derivative that must be inverted. The six-row result supplies the required spectral block. It asserts no independence for unrelated rows.

The chamber limit here removes the plates because the limiting chamber has no open volume around them. The scattering calculation in the exterior uses the separate screen limit of **receiver** and **cost16-plate**, retaining Dirichlet traces on the plates. None of the chamber estimates replaces that exterior calculation. All finite placements, thicknesses and calibration radii may depend on the chosen finite tests.

For motions supported away from the strip, one more stability property is useful. If the chamber is unchanged on \(0<s<L/4+\epsilon_0\) for some fixed \(\epsilon_0>0\), and the whole unit triple is restored, the three transported basis functions \(\widetilde\Phi_i\) converge to the central \(\Phi_i\) in \(C^1\) on the cut as the motions and added widths tend to zero. This follows from the ambient convergence and the same local estimates as in §5. Since their differences vanish on the rim of that disk,
\[
             |\widetilde\Phi_i-\Phi_i|\le o(1)\,f_0
                      \qquad\text{on }s=L/4 .
\]
Apply the slab argument to \(o(1) f_0\pm(\widetilde\Phi_i-\Phi_i)\) with the same small upper bound as coefficient. The inequality holds throughout \(0<s<L/4\). In particular the first column stays positive there for these changes. Motions that also alter the seam strip require the separate corner estimates. In a nonrotational final geometry the continued frame need not have separated angular factors. These results establish the central geometry and spectrum for the physical construction, without an assertion that the true exterior fields restrict to chamber eigenfunctions.

**cost20-room**

# Differentiable corner moments of a complete chamber cluster

## 1. The assertion and the sign

Work in physical coordinates \(x,\rho,\theta\), with \(\rho>0\) near the circle \(\rho=b>0,\ x=0\). Put
\[
   a=(\rho-b-x)/\sqrt2,\qquad u=(\rho-b+x)/\sqrt2 .
\]
The chamber near the circle is
\[
    a>H(u,\theta),\qquad u<H(a,\theta),\qquad
    H(0,\theta)=H_u(0,\theta)=0.                                  \tag{CM1}
\]
Use real Dirichlet functions and extend by complex linearity when taking Fourier coefficients. The sign convention in this chapter is that **the positive quadrant product is \(-au\) to leading order**. For each fixed smooth periodic function \(h\) we define a linear moment \(C_h\) on local finite-energy solutions with zero trace on the two faces. On a solution with a smooth expansion it satisfies
\[
       f=p(\theta)(-au)+O((|a|+|u|)^3)
       \quad\Longrightarrow\quad
       C_h(f)=\int_0^{2\pi} p(\theta)h(\theta)\,d\theta .             \tag{CM2}
\]
For example a fluid total starting with \(au\) gives coefficient \(-1\) here. The moment is continuous in the local energy norm for homogeneous Helmholtz solutions. It applies also to any finite column of such functions satisfying \(-\Delta\mathbf f=\Lambda\mathbf f\) with a constant bounded real matrix \(\Lambda\), including a frame in an isolated spectral cluster whose levels may split. The columns are written as a single vector. No assertion that a nonsmooth edge eigenfunction has a pointwise Taylor expansion is needed.

For any finite list of \(h\), these moments in a moving cluster frame are \(C^1\) under small graph changes in a fixed \(C^r\) norm, \(r\ge2\), preserving (CM1), and under the smooth separated controls. This includes convergence with first derivatives under the thin attachments described below. Near a fixed rotational prototype the detector on a separated angular mode has strictly positive scalar coefficient if the real meridian factor is positive in the interior near the rim. The results concern the chamber itself, without any identification of the eigenspace with the physical scattering fields.

## 2. A fixed quadrant and the local form

Use \(A,V>0\), \(d^2=A^2+V^2\), \(A=d\cos\phi,\ V=d\sin\phi,\ 0<\phi<\pi/2\). For a fixed reference graph \(H_*\), take
\[
      A=a-H_*(u,\theta),\qquad V=H_*(a,\theta)-u.
\]
For moving graphs keep this chart as a reference and compose its inverse with the following forward displacement in \(a,u\). Write \(\delta H=H-H_*\) and
\(\psi(v,\theta)=v-H_*(H_*(v,\theta),\theta)\), with inverse in the first argument. Add
\[
 \left(\zeta(A)\delta H(\psi^{-1}(-V,\theta),\theta),\
       \zeta(V)\delta H(\psi^{-1}( A,\theta),\theta)\right),        \tag{CM3}
\]
keeping \(\theta\) unchanged. Here \(\zeta=1\) near zero. Indeed on \(A=0\) one has \(-V=\psi(u,\theta)\) and the second displacement is zero. The analogous statement holds on \(V=0\). Take a small fixed tube, allowing the cutoffs and the graph supports room inside the larger chart. The assertion about the detector is local, so a further restriction to a smaller tube where \(\zeta=1\) is harmless. For graph changes supported inside the chart these cutoffs give ambient maps by extension by zero. The same formula without the cutoff suffices locally for any changes obeying (CM1).

The maps are diffeomorphisms for small \(C^1\) changes. Their transverse part has \(a=A+O(d^2),\ u=-V+O(d^2)\) and its derivative is the signed coordinate derivative plus \(O(d)\), including the angular columns. The displacement and its first spatial derivatives have bounds \(O(d^2),O(d)\) also for a unit parameter derivative. These bounds need only a common \(C^2\) bound on graphs and unit variations. In particular the moving chart does not differentiate the inverse of an unknown graph with respect to its parameters.

Set \(\mathbf Y=\sqrt\rho\,\mathbf f\) expressed in the resulting coordinates, and write \(J>0\) for the absolute volume Jacobian from \(A,V,\theta\) to \(a,u,\theta\). In measure \(dA\,dV\,d\theta\) the local equation is
\[
 \begin{split}
    -\operatorname{div}((B_0+E)\nabla\mathbf Y)&=C\mathbf Y,\qquad
              B_0=\operatorname{diag}(1,1,b^{-2}),\\
    |E|&\le C_*d,\qquad
    C=J\big(\Lambda+(4\rho^2)^{-1} I\big).
 \end{split}                                                       \tag{CM4}
\]
Indeed conjugating by the square root of the cylindrical radius gives unit transverse coefficients, angular coefficient \(\rho^{-2}\), and the added potential \(1/(4\rho^2)\). Transform the divergence form by the chart, including \(J\) in the coefficients. The matrix \(B_0\) acts on each component. The entries of \(E,C\) depend smoothly on the first derivative of the chart, its values and the spectral matrix. In a \(C^1\) frame with bounded \(\Lambda,\dot\Lambda\) their parameter derivatives satisfy \(|\dot E|\le C_*d,\ |\dot C|\le C_*\).

The local argument will allow an arbitrary bounded matrix \(C\) and arbitrary coupled principal perturbation \(E=O(d)\), even without symmetry. In particular for a directional derivative the pair \((\mathbf Y,\dot{\mathbf Y})\) solves (CM4) with the lower triangular block coefficients
\[
      \begin{pmatrix}E&0\\ \dot E&E\end{pmatrix},\qquad
      \begin{pmatrix}C&0\\ \dot C&C\end{pmatrix}.                  \tag{CM5}
\]
Both components have zero side traces. Thus one estimate controls the full derivative, including the term where differentiation hits the principal coefficient.

## 3. Sharp transverse energy and the detector

For the vector system let
\[
    I(r)=\int_{d<r}\nabla\mathbf Y\cdot B_0\nabla\mathbf Y
\]
with the components summed. The angular interval in the transverse plane has Dirichlet Poincaré constant \(1/2\) in norm. In particular
\(\|\mathbf Y\|_{L^2(d=r)}\le(r/2)\|r^{-1}\partial_\phi\mathbf Y\|_{L^2(d=r)}\)
for almost every \(r\), and \(\|\mathbf Y\|_{L^2(d<r)}\le(r/2)\sqrt{I(r)}\). Use \(\mathbf Y\) times radial cutoffs to test (CM4). For almost every small \(r\),
\[
 \begin{split}
  (1-C_*r-C_*r^2)I(r)
     &\le \int_{d=r}\mathbf Y\cdot\partial_d\mathbf Y
         +C_*r\|\mathbf Y\|_{L^2(d=r)}\|\nabla\mathbf Y\|_{L^2(d=r)}\\
     &\le (r/4+C_*r^2) I'(r).
 \end{split}
\]
The two distinct transverse terms in the energy give the coefficient \(1/4\) by the arithmetic-geometric mean inequality. Only the norm of the nonsymmetric error is used. Increasing \(C_*\) as needed gives \(I'\ge(4/r-C_*)I\), hence for a small fixed \(R\)
\[
     I(r)\le e^{C_*R}(r/R)^4 I(R),\qquad
     \|\mathbf Y\|_{L^2(d<r)}\le C_R r^3\sqrt{I(R)}
                       \quad(0<r<R).                               \tag{CM6}
\]
There is no trace evaluation on the edge in this energy argument.

Choose \(\chi=1\) near zero supported in \(d<R\). Put
\[
 \begin{split}
   D&=\chi(d)d^{-2}\sin(2\phi)h(\theta),\qquad
   \Delta_0=\partial_A^2+\partial_V^2+b^{-2}\partial_\theta^2,\\
   \mathbf L_h&=\int_{0<d<R}
      [\,\mathbf Y\Delta_0 D+D\,C\mathbf Y
                         -(E\nabla\mathbf Y)\cdot\nabla D\,],\\
   C_h(\mathbf f)&=\frac{2}{\pi\sqrt b}\,\mathbf L_h .             \tag{CM7}
 \end{split}
\]
The scalar derivative \(\nabla D\) contracts the flux index in each output component. The derivatives of \(D\) are taken classically **away** from \(d=0\). The transverse Laplacian is zero near zero. On \(r<d<2r\) there, \(\|D\|_2+\|\Delta_0D\|_2=O(r^{-1})\) and \(\|\nabla D\|_2=O(r^{-2})\). By (CM6) the first two terms cost \(O(r^2)\sqrt{I(R)}\) and the last costs \(O(r)\sqrt{I(R)}\) in absolute integral. The removed tail \(d<r\) is bounded by \(C_R r\sqrt{I(R)}\). This gives continuity in the local energy norm. The same proof for (CM5) bounds the tails in the differentiated functional.

For an intrinsic interpretation write
\[
      \mathbf M(r)=\int_0^{2\pi}\!\!\int_0^{\pi/2}
          \mathbf Y(r,\phi,\theta)\sin(2\phi)h(\theta)\,d\phi\,d\theta.
\]
The integral defining \(\mathbf L_h\) cut off at \(d>r\) equals
\[
  \int_{d=r}
        [D\partial_d\mathbf Y-\mathbf Y\partial_d D
                       +D(E\nabla\mathbf Y)\cdot e_d]
        = r^{-1}\mathbf M'(r)+2r^{-2}\mathbf M(r)+\mathbf B(r).
\]
This follows by testing with \(D\) on \(d>r\) and moving the constant principal part once more onto \(D\). Both side traces vanish and the inner outward normal is \(-e_d\). Radial cutoff approximation gives the formula for almost every \(r\). By Cauchy–Schwarz on the annulus and (CM6),
\(\int_r^{2r}|\mathbf B(t)|\,dt\le C_R r^2\sqrt{I(R)}\).
It follows that \((r^2\mathbf M)'=r^3(\mathbf L_h+\mathbf e(r))\) with the same annular integral bound on \(\mathbf e\). The integration constant at zero is zero by square integrability. Integration over the dyadic annuli gives
\[
      r^{-2}\mathbf M(r)=\mathbf L_h/4+O(r)\sqrt{I(R)} .             \tag{CM8}
\]
In particular (CM2) follows since \(AV=d^2\sin(2\phi)/2\) and \(\int_0^{\pi/2}\sin^2(2\phi)\,d\phi=\pi/4\).

Formula (CM8) gives independence of the cutoff. It also gives independence of the indicated quadrant charts, which fix \(\theta\) and differ transversely by \(O(d^2)\) with derivative difference \(O(d)\). To see this for weak solutions, average \(r^{-2}\mathbf M(r)\) in \(r\) over \([s,2s]\) with a smooth kernel of mass one scaled to that interval. In the chart volume measure the resulting test has size \(O(s^{-4})\) and spatial gradient \(O(s^{-5})\). Under a transition the change, including the Jacobian, is \(O(s^{-3})\) on an annulus of comparable size. By (CM6) the integrated change is \(O(s)\sqrt{I(R)}\). This also proves that the moment of a weak solution depends only on the function, even if several bounded systems are available to represent it. Its linearity follows from the limit in (CM8).

For a \(C^1\) frame in the local \(H^1\) norm the integrals cut off at positive radius in (CM7) are \(C^1\). Their derivatives are precisely the second components of the truncated formula with (CM5). Hence uniform convergence in \(C^1\) follows from the two tail estimates. In particular one can compute the derivative from the limit of the moments of the material derivative in the same quadrant coordinates. No differentiation of an independently chosen corner expansion is involved.

## 4. Full cluster frames, separated controls and attachments

Here are the global hypotheses and the details giving the \(C^1\) frame just used. Start with a bounded Lipschitz chamber \(Q_0\) with (CM1). Nearby central controls are carried by common ambient diffeomorphisms \(T_z\) of an enclosing ball \(\mathcal B\), equal to the identity near its boundary. Use (CM3) in the edge tube. Include any finite smooth controls away from it, for instance the reflected controls and the controls at the attachment sites. For the attachment limit the finite array and \(\mathcal B\) are fixed. Reference chambers \(Q_\eta\) at positive thickness converge to \(Q_0\) in the following elementary sense.

* Compact subsets of \(Q_0\) are eventually inside \(Q_\eta\).
* The chambers eventually lie in every neighborhood of \(\overline{Q_0}\) together with a fixed compact set of volume zero.

They are unchanged at the edge in reference coordinates. These conditions hold for a finite collection of shrinking plates and connecting tubes with the prescribed end contacts. Use the same ambient maps on the chambers at each thickness. It is enough that the first spatial derivatives of the maps and of their unit parameter variations form precompact families in the uniform norm, with uniform bounds on the inverse derivative. This holds on a small bounded \(C^r\) graph ball for \(r\ge2\) by (CM3) and for smooth controls on a fixed small finite-dimensional box. Parameter dependence in \(C^1\) spatial norm is continuously differentiable. All sizes for this comparison can depend on the fixed array.

Write \(m_z,a_z\) for pulled-back mass and the coercive energy of \(-\Delta+1\) on \(\mathcal B\). The mass coefficient is \(|\det DT_z|\) and the gradient coefficient is that density times \((DT_z)^{-1}(DT_z)^{-\mathsf T}\). Restrict the forms to the zero extension \(X_\eta\) of \(H^1_0(Q_\eta)\) in \(H^1_0(\mathcal B)\). Solve
\[
    a_z(R_{\eta,z}f,v)=m_z(f,v)\quad (v\in X_\eta),
           \qquad R_{\eta,z}f\in X_\eta .
\]
Then
\[
    R_{\eta,z}\longrightarrow R_{0,z}
       \quad\text{in }L^2(\mathcal B)\longrightarrow H^1_0(\mathcal B)
       \text{ operator norm, with first parameter derivatives}.    \tag{CM9}
\]
Indeed take any sequence of unit inputs converging weakly in \(L^2\) after a subsequence and take converging coefficient subsequences. Uniform coercivity gives weak \(H^1\) and strong \(L^2\) subsequential convergence of the solutions. The limit is supported in \(\overline{Q_0}\) up to a null set, hence in \(X_0\) by the Lipschitz boundary. Test against compactly supported smooth functions in \(Q_0\) to identify it. Testing on the solutions themselves gives convergence of energies, hence strong \(H^1\) convergence by the uniform coercivity and coefficient convergence. The same limit holds for the corresponding \(X_0\) solves. This proves the undifferentiated norm convergence by contradiction. At fixed thickness the derivative solves the same coercive system with right side
\[
       \dot m_z(f,\cdot)-\dot a_z(R_{\eta,z}f,\cdot).
\]
For arbitrary unit directions use also converging derivative-coefficient subsequences. The right side now converges strongly in \(H^{-1}(\mathcal B)\), by compactness of \(L^2\hookrightarrow H^{-1}\) for the mass term and strong \(H^1\) convergence for the other term. The preceding argument for the solutions and their energies proves the derivative assertion, uniformly in the directions and controls.

Isolate a finite full positive cluster of the compact resolvent \(R_{0,0}\) by a contour omitting zero. This operator is self-adjoint in \(m_0\) and the nonzero spectrum precisely corresponds to the chamber eigenvalues by \(\mu=(1+\lambda)^{-1}\). Use small controls and (CM9) to keep the contour in the resolvent set with bounded inverse. The Riesz projections converge with one derivative in the same norms as (CM9). For the range estimate use
\[
      (\xi I-R)^{-1}=\xi^{-1}I+\xi^{-1}R(\xi I-R)^{-1}
\]
and the zero contour integral of the first summand. Project fixed independent seeds for the original range and normalize the Gram matrix in \(m_z\) by its positive inverse square root. This gives a real orthonormal frame converging with one derivative in \(H^1_0(\mathcal B)\). In this frame the matrix \(\Lambda\) is the gradient energy matrix, and converges with one derivative by the form convergence. In physical coordinates the equation is the full vector equation used above, whether the spectral matrix is scalar or not.

On the common edge tube the frame pulled back by \(T_z\) is already in the required material coordinates, up to the fixed reference map and the smooth multiplier \(\sqrt{\rho\circ T_z}\). Consequently (CM5)–(CM7) apply with uniform bounds. At any positive truncation radius, (CM9) gives convergence with first derivatives of the moment matrices. The uniform \(O(r)\) tail estimate for the moment and its derivative removes that truncation. This proves the asserted \(C^1\) convergence on the entire parameter neighborhood, in particular for graph directions, before spectral calibration. Any invertible low-moment matrix can subsequently be used to change frame by ordinary finite-dimensional inversion. The spectral equations can be imposed by the symmetric energy matrix minus the target scalar times the mass matrix in **any** such frame. Equivalently keep the preceding orthonormal frame for the spectral equations alone. The operator matrix in an arbitrary low-moment frame need not be symmetric in the Euclidean inner product. At a repeated target level the differential of the energy-minus-level-times-mass matrix merely undergoes congruence under a moving change of frame, since the matrix itself vanishes there.

For fixed thickness and a smooth dependence of the ambient maps on the parameters with the same spatial bounds for each finite order of parameter derivatives, the finite entries are smooth in the parameters as well. Differentiate the coercive form and the contour formula to each fixed order. Stack the derivatives of the local solution up to that order as in (CM5). The additional principal blocks are still \(O(d)\), the lower blocks bounded, and the same truncated-integral argument applies. Only the one-derivative result is needed in the thickness limit.

The same comparison on a fixed chamber works if a central collar is replaced on a shrinking interval by a new graph with the same zero value and tangent at the circle. With an ordinary scaled cutoff the graph difference is \(O(u^2)\), its first derivative is \(O(|u|)\), and its second derivatives are uniformly bounded when the two fixed profiles have bounded second derivatives. There is \(C^1\) convergence even if the second derivatives do not converge. In (CM3) use the original reference throughout. In particular for variations in fixed separated controls or in a common additive graph variable, the maps and their first parameter derivatives converge in the spatial \(C^1\) norm. The form argument on a fixed space and the uniform bounds in (CM6) give the same moment comparison. No derivative in the shrinking width is claimed.

## 5. Sign for a separated factor, including local solutions

At a fixed smooth rotational edge let \(f=f_m(a,u)e^{im\theta}\) be a local finite-energy solution, with real meridian factor and zero side traces. For its weak coefficient (CM8) gives a scalar \(p_m\) multiplying \(e^{im\theta}\), obtained by using the test \(e^{-im\theta}/(2\pi)\). This coefficient is continuous in the local energy norm for each fixed \(m\). Real sine and cosine factors use the same scalar convention. If \(f_m>0\) inside the chamber in a neighborhood of the rim, then
\[
                                  p_m>0 .                          \tag{CM10}
\]
Only local positivity is needed, including for an excited level. The claim applies to \(m=0,1\) and to each higher fixed order.

Indeed in the reference quadrant the positive factor \(y=\sqrt\rho\, f_m\) solves
\[
     \mathcal L y=0,\qquad
     \mathcal L=\operatorname{div}((I+E_2)\nabla)+c_2,\qquad
     |E_2|\le C_* d,\quad |\nabla E_2|+|c_2|\le C_* .
\]
The angular term has become part of the bounded potential, since \(\rho\) stays away from zero. Use the barrier
\[
    Z=AV+C_1d^3g(\phi),\qquad
    g(\phi)=\frac{1-\cos(3\phi)+\sin(3\phi)}9 .
\]
Here \(g(0)=g(\pi/2)=0,\ g''+9g=1,\ |g|\le C\sin(2\phi)\). Uniformly to the sides one has \(\mathcal L(AV)=O(d)\), \(\mathcal L(d^3g)=d+O(d^2)\). Choose \(C_1\) large and then a sufficiently small radius. The barrier is comparable with \(AV\) there and \(\mathcal L Z\ge0\), also weakly at the vertex by its bounded first derivatives tending to zero. On the outer arc \(y\ge c_1 Z\) with \(c_1>0\), using positivity and the Hopf boundary lemma at the endpoints, which are smooth face points of the original problem. For a bounded potential the lemma applies by moving its positive part to the right, since \(y\ge0\). Test the inequality for \(y-c_1 Z\) with its negative part and absorb the bounded potential by Poincaré on the small sector. This gives \(y\ge c_1 Z\) throughout. The positive lower bound in (CM8) proves (CM10).


**room-rank**

# Matching all the first angular moments of the actual chamber coefficient

## 1. The extra physical test

Here we remove a restriction in the sharp-budget construction, not just in its local pressure equations. At the original rotational azimuth-one doublet, a smooth chamber eigenfunction with constant nonzero coefficient of $-au$ at the rim is impossible, since every eigenfunction has angular mean zero. Now use the rotational **three**-dimensional eigenspace of the cylindrical receiver chapter. Take any fixed integer $L\ge1$. We require simultaneously

* the **entire** three-level cluster at exactly one, isolated from the rest of the real spectrum,
* vanishing of angular moments of the corner coefficient for modes $2,\ldots,L$ on the entire eigenspace,
* an invertible map of this eigenspace onto the three coefficients in orders zero and one.

The coefficient for nonsmooth eigenfunctions means the weak detector of the companion proof. We use the sign convention that the local leading term is $-au$ times the coefficient, with $a>0$, $u<0$ to first order in the chamber. Thus for the leading functions $1,\cos\theta$ of the **actual exterior** construction (CR1) with $\epsilon=1$, there are two linearly independent **actual chamber eigenfunctions** whose weak ledgers of coefficients agree through mode $L$ with those of the corresponding two physical components, including the minus sign. This does not identify those eigenfunctions with the restrictions of the physical components, even if some extra modes happen to agree.

At the rotational center use the basis of a meridian factor $f_0$ and the two first harmonics with common meridian factor $f_1$, with $f_1$ positive inside and $f_0$ positive in a band containing the seam. The chamber coefficient of each factor is nonzero by the positivity result for the detector. Higher angular moments vanish at the center. Follow the full spectral subspace with a real smoothly varying basis via projection and the mass matrix. Express the first two requirements as equations in the six independent real symmetric matrix entries and the $3(2L-2)$ real upper angular coefficients. We prove that their derivative onto this whole list is surjective by deformations supported away from the seam near the **two distinct axis poles**. Motions at the outer pole correspond to the reflected positive part of the material. At the inner pole they correspond to its own negative face with the opposite orientation. Supports can be taken in small annular patches, avoiding both poles themselves. There is an unused attachment disk. The finite requirements are enforced at the final geometry, including the positive thickness of all connectors.

## 2. High angular output from a pole perturbation

For a smooth chamber outward normal speed $h$ supported on these patches, a derivative of a basis vector, taken at fixed spatial points, has trace $-h\partial_\nu f$ and volume forcing in the original three-dimensional eigenspace, by differentiating its equation with the matrix acting on the basis. This follows from the analytic form inverse for the isolated projection, then ordinary interior and smooth-patch regularity. Near the rim the coordinates do not move. Its Fourier coefficient of any order $l$ with $|l|\ge2$ therefore solves the homogeneous interior equation, with that Fourier coefficient of the trace. The Dirichlet bottom in this sector is strictly greater than one by meridian angular energy. Basis derivative normalizations with values in the original eigenspace have zero output here.

For $l\ge2$ let $S_l$ denote the linear density on either control patch such that the weak leading coefficient of the meridional solution of order $l$ with trace $g$ equals
$$
                   \int g\,S_l\,\rho\, ds,                       \tag{RM1}
$$
where $ds$ is meridian arclength. The same density is used for either sign of the harmonic. The needed property at **each** of the two poles is
$$
              S_l(\rho)=\rho^l(c_{l,\pm}+O(\rho^2)),
                                  \qquad c_{l,\pm}>0.            \tag{RM2}
$$
We prove it without assuming regularity of a singular adjoint right up to the edge.

Lift by dividing the meridian solution by $\rho^l$ and taking $\rho$ to be the radial coordinate in $2l+2$ variables in addition to $x$. In that lifted domain the equation is ordinary $(-\Delta-1)w=0$ and the trace becomes $g/\rho^l$. The first Dirichlet level in this domain is above one. Indeed its first eigenfunction is simple positive and rotation-invariant, and the radial form is exactly the order-$l$ meridian form under this change, up to the fixed sphere area. The form identity follows on smooth compactly supported functions off the axis by integration by parts and extends by density. Near the axis the lifted dimension transverse to the axis is at least six, and in the meridian angular sector the angular energy controls the cutoff error. The lifted wall is smooth at its poles since the meridian profile is smooth in $\rho^2$ there.

Let $P(X,Y)$ be the interior Poisson kernel in this lifted domain with pole $Y$ on either smooth patch. Only its values near the rim will be used. They are positive inside, depend smoothly on $Y$ also in the local energy norm near the rim, and have zero trace there. Here is a justification. For an arbitrary $L^2$ right-hand side supported in a fixed larger rim neighborhood, take the zero Dirichlet inverse. It has all smooth estimates near either pole by elliptic regularity and separation, with bounds controlled by the right-hand-side norm. The negative outer normal derivative at $Y$ therefore represents an $L^2$ function of $X$ in that neighborhood, smoothly depending on $Y$ with the same assertion after any number of tangential differentiations. It represents the Poisson operator by Green's identity. Quotients of smooth approximate boundary densities, or integration of this kernel against an approximate identity for evaluation and its derivatives, give the homogeneous equation, zero trace and local energy bounds on a smaller rim neighborhood by the boundary Caccioppoli estimate. More explicitly, average the kernel there against smooth test densities at the pole approaching the point value or its tangential derivatives. The resulting local solutions converge in $L^2$ by the norm-smooth dependence just proved, hence in $H^1$ on the smaller neighborhood, with zero true wall trace. For a nonzero nonnegative interior test supported near the rim the inverse is positive by the level bound, maximum principle and connectedness. Its negative outer derivative is strictly positive by Hopf, giving nonnegativity and nontriviality of the kernel, hence strict positivity at interior points there.

Average this kernel in the lifted angular variables of $X$, multiply by $\rho_X^l$ and apply the meridian corner detector of order $l$. This is continuous in the local energy norm on these solutions by the local rim estimate, and strictly positive by the corner comparison. It gives a smooth positive rotation-invariant function of $Y$ on the lifted pole patch, hence a smooth function of $\rho_Y^2$ there. Integrating the trace $g/\rho_Y^l$ against the lifted measure $\text{const}\cdot\rho_Y^{2l+1}ds$ proves (RM1)–(RM2). This proof applies to any fixed finite set of frequencies. No uniform growth assertion in $l$ is used.

## 3. The full matrix of first variations

Write $d_0=\partial_\nu f_0$, $d_1=\partial_\nu f_1$ for the meridional normal derivatives here. In this chapter $d_0$ is not the cubic coefficient. Near each pole
$$
 d_0=a_\pm+O(\rho^2),\qquad
 d_1=b_\pm\rho+O(\rho^3),\qquad
         a_+a_-<0,\qquad b_+,b_-<0.                              \tag{RM3}
$$
The first assertion and signs follow from the separated second axial cylinder mode and smooth convergence on the two pole patches. The sign of the lifted first harmonic derivative follows by the five-dimensional Hopf argument in **receiver**.

Take the paired complex angular basis of orders $0,+1,-1$ for the purpose of the following rank check. For input frequency $m$ in $h$, a product with the basis mode $j$ contributes to output mode $m+j$. In (RM1) its density as a functional of $h_m$ is thus $-d_{|j|} S_{|m+j|}$ whenever $2\le |m+j|\le L$. There is no conjugation in this multiplication of functions. The volume form in (RM1) uses the same $\rho\,ds$ as the spectral derivative. For the spectral matrix use the full symmetric bilinear form, equivalently its six independent polarizations in this paired basis. The input modes for those entries have magnitudes $0,1,2$, with the densities, up to nonzero constants,
$$
        (d_0^2,d_1^2),\qquad d_0d_1,\qquad d_1^2
$$
respectively. These are exactly two real and two paired complex constraints. The factor $\rho\,ds$ is suppressed in the following list. Missing upper-angular rows beyond $L$ are simply deleted.

* At $m=0$ only $d_0^2,d_1^2$ occur. They are independent by their pole orders.
* At $m=1$ the possible densities are $d_0d_1,d_1S_2$. They have orders one and three.
* At $m=2$ they are $d_1^2,d_0 S_2,d_1 S_3$. The first two have order two, but their leading coefficients have different sign patterns at the two poles. The third has order four. This proves independence.
* For $m\ge3$ they are $d_1 S_{m-1},d_0 S_m,d_1 S_{m+1}$. Again the first two have order $m$ with different sign patterns, and the third has order $m+2$.

Each retained subset is independent on the union of the two punctured polar neighborhoods by (RM2)–(RM3). Pair negative input frequencies by reality. For positive $m$ the listed rows represent independent complex coordinates: a high output of order $l\ge2$ can only use a positive input $l-j$, and its conjugate gives the corresponding negative output on the opposite basis member. Thus no additional linear identification of the rows is needed. Fourier testing of a real annihilator now makes it vanish in each block. Already smooth real motions on the open annuli span the full finite target by finite-dimensional duality. Fix finitely many such motions with an invertible square derivative. One may take small disks of support rather than entire annuli by a partition of unity and selection of independent columns. In particular they avoid a smaller closed polar disk for the trunk. There is no singular limit of an actual deformation at a pole.

The same calculation allows imposing, as extra genuine tests, any given finite band with one more unprescribed output available. Use the rank argument through $L+1$ and move the target of one mode at $L+1$ a small fixed amount while retaining the equations through $L$. More explicitly normalize the chamber basis by its order-zero and first harmonic coefficient matrix, which stays invertible. Require the **constant-normalized** column to have prescribed nonzero cosine moment at $L+1$ and keep the other new entries zero. The variation of the normalization multiplies only zero high coefficients at the center, so it preserves the rank. Then the entry gives an independent mismatch at a designated first untested harmonic, even with the full eigenspace at one. A positive lower bound for this discrepancy can be kept within each fixed finite problem. It is not asserted uniform in $L$.

**room-return**

# Simultaneous physical realization of the chamber and mirror tests

We connect the enlarged finite requirements to the sharp real return and the nonparallel version for the second quadrature. In this chapter fix a finite chamber order $L\ge1$ and a finite pressure order $N\ge3$ independently. Take the axial cylinder perturbation with its three-level cluster and (PC11) collar, including the reflection and attachment margins in the cylinder chapter. The circle radius is the one selected there. The earlier choice $b^2>23/4$ used to produce (PC10) is **not** used. The definition (PC11) works at this new $b$ and makes the angular principal coefficient vanish exactly.

At the central configuration use the three-level matrix and the upper angular detector entries of **room-rank** in place of the old three spectral coordinates. Use the complete three-dimensional real spectral subspace also for off-solution parameters and normalize by its weak coefficient matrix at orders zero and one. There are $6+3(2L-2)$ real equations, or the same expression with $L+1$ for the designed later failure. Include the full set of independent motions chosen in that chapter. These motions on the two faces of the room are ordinary legal deformations of the single material wall, because those two pole neighborhoods correspond to disjoint patches of its own boundary. Reflection converts the positive side and a reversal of the boundary normal converts the appropriate sign. Leave fixed a smaller disk on the protruding cap pointing into $x>0$ with the clear outward path. Use that disk only for the attachment. The two sheet intersection, one connected chamber, connected common exterior and the common observation clearance are stable under the sufficiently small central perturbations, by the same simultaneous pullback as in the two-level return.

We specify why no new infinite-dimensional density argument is needed. Fix the real return, the trial spaces (BR15) with the (CR1)–(CR2) modifications, and (if desired) the moving mirror circles before solving the equations. At the auxiliary center the real and imaginary backgrounds are the analytic local fields already prescribed, can be set to zero near **all** the new finite control supports, and can independently be set to zero in the observation balls. These are data on separated working sets only. The equations (BR16) and all the finite zero-target equations are exactly satisfied, with the center eigenbasis normalization from **room-rank**. The derivative at this center has the same high-frequency Fredholm block. The finite angular chamber rows are bounded smooth finite-dimensional additions by the detector estimates and the high fixed unweighted graph bounds. In the cokernel argument, plane columns still hold the trial wall fixed, hence all new chamber entries fixed. The derivative in $V$ still has only its identity entry. The field quotient and observation functional vanish first, by mixed approximation. The independent wall motions then annihilate the entire enlarged chamber functional by the rank calculation. Their unshifted background increments vanish because the fields there are zero and the other trial inputs are at their center. Nothing requires approximating a chamber eigenfunction by plane waves. The remaining pair of real equations is treated as after (BR17). Comparing the larger patches for the cap approximation uses the same geometric removal of finitely many disjoint thin wall neighborhoods, now allowed at either pole. For real return alone this argument also works directly in the variables of (EB9).

The resulting regular augmented equation uses the **fixed finite** number of motions just selected. Approximate the auxiliary backgrounds in the larger separated patches to the required precision, including the complete set where pullback differences for the finite motions are supported. The same supported form inverse argument then holds throughout the small parameter ball in value and derivative. Use the finite reflecting apparatus, its connections and positive thicknesses at fixed dimensions as in the real return. For the three-level chamber derivatives we need convergence of **all** retained angular entries at the selected central shapes, including their changes with trial variables. This is the role of the uniform corner estimates of the accompanying chapter. Unshifted convergence of the finite spectral projection with the fixed cluster dimension and a contour follows exactly as for (MP13)–(MP14), now with the isolated triple, by zero extension and disappearance of the thin appendages in volume. The room graphs near the circle are unaffected by the remote connections. All trial variations giving local graph changes are bounded into high fixed smooth norms by (BR7), (BR17) and the outer-space choice. On the fixed central ball they and their first derivatives are precompact in the lower graph orders used in the corner estimates. Thus the new finite entries converge in the same $C^1$ sense as the old spectral matrix. Where an apparatus parameter also moves a thin part, the normalized spectral frame and detector argument apply to the pullback, with the motion separated from the central tube. This prevents treating an eigenfunction in a degenerate subspace as a smooth scalar eigenbranch.

The regular-zero theorem now gives all the original mirror, real budget, nonparallel finite second-phase and new chamber requirements **on a single actual material**. For a nonzero discarded angular coefficient use openness in the finite target as in **room-rank**. The compact-cover proof works for the enlarged equation, with $L,N$ and the prefix fixed, since each closure point has the finite completion just proved. The prescribed positive small entry at $L+1$ can be selected after this finite cover by taking the minimum available positive target radius. The complex endpoint constraints, positive symmetric difference, strict exposed failure and the full zero conditions at moving circles of finite mass are all retained. There is no condition that the two actual fields be continued into one another. In particular nothing in this proof identifies a restriction to the chamber from its smooth leading trace alone.

If equality did hold here, then the real restriction in the chamber would be an eigenfunction at one with coefficient $-1$ and all upper harmonics zero. It would have to be the negative of the unique constant-normalized column because the first three coefficients on the whole eigenspace form an invertible matrix. Its nonzero entry at $L+1$ is therefore a separate, strictly physical contradiction when this option is chosen. It uses no remote reading, growth constraint, assumption on the remaining pressure, or continuation through the chamber. Even without this option the remote test still fails. Neither option supplies a uniform compact family over increasing numbers of chamber tests.

**room-readout**

# From an actual chamber discrepancy to a finite exterior obstruction

We give an independent physical test for the enlarged calibration. It uses neither the terminal plate nor the auxiliary wall.

## 1. Discrepancy

Let $Q=MA\setminus\bar A$ be a bounded Lipschitz room with the two faces in the preceding construction. Assume that the outer face on $\partial MA$ is adjacent to the unbounded common exterior $E$ and the full exterior boundary of $A\cup MA$ is a compact Lipschitz boundary of $E$. Our transverse configuration with connected common exterior has this property. Assume the true real phase $f=\Re(\eta U_A)$ has zero value and gradient on the full seam, with quadratic term $p(\theta)(-au)$. This is the case for the real returned solution with $p=-1$. Denote by $\mathcal H$ the whole real Dirichlet eigenspace of the chamber at one, possibly zero. Other Dirichlet eigenvalues have distance at least $g>0$ from one. Take any fixed finite list of smooth real weights $h_i$ for (CM7). Define
$$
 \Delta_*=\min\left(1,\ \operatorname{dist}_{\mathbb R^l}
      \left( \left(\int p h_i\right)_{i=1}^l,\
                              \{(C_{h_i}(\varphi))_i:\varphi\in\mathcal H\}
                 \right)\right).                                 \tag{ME1}
$$
No choice of eigenbasis enters this definition. Let $\mathcal E=\|F_A-F_A\circ M\|_2$. There are constants $C,P>0$ such that if $\Delta_*>0$,
$$
   \big\|\Pi_{\le\lceil C\Delta_*^{-P}\rceil}
                         (F_A-F_A\circ M)\big\|_2
                        \ge \exp(-C\Delta_*^{-P}),                \tag{ME2}
$$
where $\Pi$ denotes spherical harmonic projection. In particular by (LV3) and, in the presence of the real symmetric seam jet, (LV12), the corresponding successful budgets are bounded by $C(1+\Delta_*^{-P})$.

Use fixed bounds on size, the chamber trace extension and Lipschitz charts, the local $C^2$ quadrant coordinates with positive radius and $b$ bounded above and away from zero, $g^{-1}$ and the weights and their first two derivatives. Use common exterior Lipschitz charts, common path clearance and finite path-length bounds to an exterior sphere from the interior tops of these charts. Use bounds for the totals in $C^1$ on their own closed fluids in the working ball containing those paths and the enclosing spheres below, and $C^3$ for the expansion at the rim. For a single configuration such choices are finite. They are uniform on a compact smooth family with the stated fixed transversality, topology, openings and gap margins. No lower bound on a far-field sample appears here.

## 2. Recovering a small outer-face trace from far-field data

Put $Z=U_A-U_A\circ M$ in $E$. For $r\ge R$ with $R$ fixed large, its outgoing spherical coefficients are $a_{lm} h_l^{(1)}(r)$ for orthonormal angular harmonics, by separation and radiation. In the chosen normalization $\sum |a_{lm}|^2=\mathcal E^2/(16\pi^2)$. On each fixed compact interval of positive radii, uniformly for large $l$,
$$
        |h_l^{(1)}(r)|\asymp (2l-1)!!\,r^{-l-1}.
$$
Indeed insert the explicit expression
$$
 h_l^{(1)}(r)=\frac{(-i)^{l+1}e^{ir}}{r}
     \sum_{j=0}^l\frac{i^j(l+j)!}{j!(l-j)!(2r)^j}.
$$
It follows by the radial recurrence from the orders zero and one. After division by the last summand the term $j=l-i'$ tends to $(-ir)^{i'}/i'!$ with modulus bounded by $r^{i'}/i'!$, using the product of $(l-j')/(2l-j')\le1/2$. Uniform summation gives the nonzero limit $e^{-ir}$. In particular $\|Z(R,\cdot)\|_2\le C$ yields
$$
 \|(I-\Pi_{\le m})(F_A-F_A\circ M)\|_2\le C e^{-c m\log(e+m)}.    \tag{ME3}
$$
For $2R\le r\le3R$, the ratio of the outgoing factors at $r,R$ is $O(2^{-l})$. Splitting at $m$ and using the addition formula with Cauchy–Schwarz gives
$$
        \sup_{2R\le r\le3R}|Z|
              \le C e^{C m\log(e+m)}\mathcal E+C e^{-cm}.       \tag{ME4}
$$
Finitely many low orders are harmless since there are no zeros on the positive real axis by the Wronskian. For $0<\mathcal E\ll1$ set $T=\log(1/\mathcal E)$ and take $m=\lfloor\sqrt T\rfloor$. The right side is $O(e^{-c\sqrt T})$.

To approach any point of the outer face use an interior vertical path in an exterior Lipschitz chart. Its clearance at height $s$ from the graph is at least $c s$ on the reduced chart. Start with the fixed paths from the outer annulus to the tops of those charts, allowing finitely many additional balls across the reduced caps. Use ball radii $c' s$ on the vertical part so that even four times the radius is inside $E$. Take a step at most half the ball radius with the next ball no larger. Stopping at height $\delta$ takes at most $C+C\log(1/\delta)$ steps by geometric decrease. The three-ball and interior mean-value argument on the four-dimensional harmonic lift used for (LV3) applies separately to each coordinate of $Z$. At each step it bounds the next supremum by a constant times the square root of the current one using the common upper bound. The repeated constants stay bounded by the geometric series of powers. Thus at height $\delta$ the estimate is $C\exp[-c\delta^p\sqrt T]$ for some fixed $p>0$. The uniform gradient bound costs $C\delta$ to pass to the face. There $U_A=Z$. With $\delta=T^{-1/(4p)}$ the entire trace of $f$ on the chamber boundary is $O(\delta)$ in supremum, since it vanishes on the other face. For $\mathcal E=0$ it vanishes by Rellich directly.

## 3. Resolvent and extraction

The trace has bounded $H^1$ norm on the Lipschitz boundary: it is smooth on the faces with bounded first derivatives and is continuous with the same zero value on their common rim. Interpolation in local charts gives an $H^{1/2}$ norm at most $C\delta^{1/2}$. Lift it to a function $v$ of $H^1(Q)$ of this size. The zero-trace function $f-v$ has weak Dirichlet residual for $-\Delta-1$ bounded by $C\delta^{1/2}$ in $H^{-1}$. By the spectral gap, its projection $\varphi$ onto $\mathcal H$ satisfies
$$
            \|f-\varphi\|_{H^1(Q)}\le C\delta^{1/2}.
$$
Indeed outside this cluster the ratios $(1+\lambda)/|\lambda-1|$ are bounded, giving the asserted inverse in the Dirichlet eigenbasis. Also $\|\varphi\|_{H^1}\le C$.

Average (CM8) on $s<d<2s$ against a smooth radial weight of integral one rescaled from $(1,2)$. For $f$ itself the Taylor formula gives the corresponding coefficient with error $O(s)$. For $\varphi$ use (CM8), with error $O(s)$ by its energy bound. The averaging test has $L^2$ norm at most $C s^{-3}$ in the three-dimensional tube, since its size is $O(s^{-4})$ and the volume is $O(s^2)$. Therefore
$$
          \Delta_*\le C(s+s^{-3}\delta^{1/2}) .
$$
Take $s=\delta^{1/8}$ for sufficiently small $\delta$. This proves $\Delta_*\le C T^{-1/(32p)}$. In the zero case the restriction is an eigenfunction with exactly its own coefficients, so $\Delta_*=0$. Inverting the bound and applying (ME3) with a sufficiently large multiple of a power of $\Delta_*^{-1}$ proves (ME2), enlarging constants for bounded $T$. This reasoning needs no smooth expansion of an arbitrary member of the eigenspace.

For the design with a nonzero first discarded moment, include the three normalizing low tests and that discarded test. In these coordinates the chamber coefficient map on the normalized columns is $(v_1,v_2,v_3,\xi v_1)$ with a chosen $\xi\ne0$. The physical real vector is $(-1,0,0,0)$ with the same Fourier normalization. Thus (ME1) equals $|\xi|/\sqrt{1+\xi^2}$. In the variant with other high entries chosen zero this supplies one explicit obstruction independent of the separate test at the distant reflector.


Use AGENTS.md to verify the above proof for the statement.