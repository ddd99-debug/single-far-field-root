# C081 B3 — full physical common-ball countertest for nonsymmetric contacts

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE bounded support. Configured model gpt-6-astra/ultra; hidden backend UNVERIFIED. This is a complete author argument for the scoped statements below, without a verifier submission. The original alternative remains unresolved.

## Definitions and exact scope

Fix the original k>0 and d in S², and p(x)=exp(ik x·d), coefficient one. Every obstacle D below is bounded open with one-sided C-infinity boundary and connected exterior G_D. No restriction is imposed on its components, topology, symmetry, analyticity, contact shape, or size. Its actual total field is U_D=p+s_D; only s_D is outgoing. Normalize a far field by s_D(x)=exp(ik|x|)F_D(x/|x|)/|x|+O(|x|^-2).

Let Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|). For y in G_D define the outgoing Dirichlet Green function G_D(x,y)=Phi(x,y)+g_D(x,y), where g_D is the outgoing solution on the ENTIRE own exterior with boundary value -Phi(.,y) on every component of boundary D. This is an analytical response kernel, not a new physical incident field or an admissible counterpair. Define

H_D(theta,y)=G_D^infinity(theta,y),
R_D(y)=ik/(4pi)+g_D(y,y).

H includes the free term exp(-ik theta·y)/(4pi). All derivatives below in y concern actual fluid points. No cross trace is evaluated in the other obstacle's solid. A common small ball will be an actual sound-soft component added to BOTH obstacles, with their fixed prescribed plane wave unchanged.

## Lemma 1 — the complete outgoing response boundary

For an enclosing sphere S_T and any actual field U_D,

(partial_r-Lambda_out)U_D=(partial_r-Lambda_out)p,

where on each spherical harmonic of degree l, Lambda_out multiplies by k h_l^(1)'(kT)/h_l^(1)(kT). The right side is nonzero. In particular its normalized degree-zero coefficient is

sqrt(4pi) k [j_0'(kT)-h_0'(kT)j_0(kT)/h_0(kT)]
=-i sqrt(4pi)/(k T² h_0(kT)),

by j_0 y_0'-j_0' y_0=(kT)^-2. The denominator is nonzero for positive real kT. No homogeneous outgoing condition is imposed on the total field.

Outgoing exterior Dirichlet solutions exist uniquely for all smooth boundary data and depend boundedly on those data in fixed compact exterior Sobolev norms. The precise carrying argument is phase_074/SUBMITTED_PROOF_REQ2.md Appendix C, paragraphs beginning with the nonnegative reference form through the full far-field series; those proof paragraphs were read. Its hypotheses are exactly a fixed bounded smooth obstacle with connected exterior and real k>0. To explain how it covers the current nonzero inner data: choose a smooth lifting of the prescribed inner trace supported away from S_T, subtract it, and use that proof's invertible form on zero-inner-trace H¹ functions. Its compact-perturbation argument and strictly positive imaginary outgoing multipliers prove uniqueness and bounded inversion; no absence of an interior Dirichlet eigenvalue is required. This produces g_D from its smooth boundary trace -Phi(.,y). Smooth parameter dependence away from the old wall follows by differentiating that trace and applying the same fixed bounded inverse.

Reciprocity G_D(x,y)=G_D(y,x) follows from the bilinear Green identity for the two Green functions on G_D truncated at a large sphere with small balls around x,y removed. On every old wall both functions vanish. The large-sphere bilinear term tends to zero because both functions are outgoing. The two small spheres contribute their respective values with opposite signs, giving the identity. Consequently g_D is smooth near the diagonal on any compact fluid set; its arguments and all finite derivatives remain bounded there. The kernel H_D(theta,y) is real analytic in y on G_D and smooth in theta, and (Delta_y+k²)H_D=0. One can first prove this on a fluid compact set by the fixed boundary solver and reciprocity, then apply the interior Helmholtz analyticity argument. The latter follows by lifting a Helmholtz solution u to the harmonic function exp(kt)u(x) in one additional real variable.

An outgoing Helmholtz field with zero full far field vanishes in its connected domain. This is the carrying complete spherical-harmonic argument in phase_072/SUBMITTED_PROOF.md Section 1, actually read: outside an enclosing sphere every outgoing radial harmonic has a nonzero far-field multiplier; all coefficients therefore vanish, and interior analyticity propagates the zero. It never propagates through a solid.

## Lemma 2 — exact small-ball system retaining the old obstacle

Let Z be a compact set inside G_D. For each z in Z and all sufficiently small a>0, set D_a(z)=D union B_a(z). This is an admissible obstacle. Indeed the closed ball has a positive fluid collar disjoint from D; paths in G_D can be diverted around that ball within its collar, so G_D minus the closed ball remains connected. All existing wall pieces remain unchanged.

Put w_a=U_{D_a(z)}-U_D on G_D minus the closed ball. It has zero trace on every OLD wall, trace -U_D on the NEW sphere, and is outgoing. Its exact representation is

w_a(x)=integral_(partial B_a(z)) G_D(x,y) sigma_a(y) dS_y.

This representation is proved, rather than guessed, by solving the following small-sphere trace equation and invoking outgoing uniqueness. Write x=z+a xi, y=z+a eta, with xi,eta on S², and sigma_a(z+a eta)=a^-1 mu_a(eta). Then

(S0+a K_a)mu_a=-U_D(z+a xi),                                           (2.1)

where

S0 mu(xi)=integral_S² mu(eta)/(4pi|xi-eta|) dOmega_eta,
K_a(xi,eta)=[exp(ika|xi-eta|)-1]/[4pi a|xi-eta|]
             +g_D(z+a xi,z+a eta).

The old-wall feedback is the full g_D term. It is neither a freely selected source nor omitted. The integral potential solves Helmholtz outside the new sphere, is zero on ALL old walls because G_D is, and is outgoing; (2.1) gives its required trace on the new sphere. Hence it is exactly w_a.

For the norm argument, use L²(S²) for mu and H¹(S²) for its trace. On degree-l spherical harmonics S0 has eigenvalue 1/(2l+1), so S0 is a bounded isomorphism L² to H¹. This multiplier follows by expanding the Newton potential in r^l inside and r^(-l-1) outside the unit sphere, matching its trace and its unit density normal jump. The H¹ weights are (1+l(l+1))^1/2, comparable to 2l+1.

The K_a kernel and its first weak tangential derivative in xi are bounded uniformly for small a and z in Z. For its free-space part this follows from exp(ika rho)=1+ika rho+O(a²rho²), 0<=rho<=2, and |grad_xi rho|<=1 almost everywhere; the apparent diagonal division has a removable limit. For its old-wall part it follows from the smooth g_D on a fixed fluid neighborhood. The bounded-kernel estimates and Cauchy-Schwarz therefore give a uniform L² to H¹ bound for K_a. Thus ||a S0^-1 K_a||_(L² to L²)<1/2 for sufficiently small a. The Neumann inverse in (2.1) exists with a uniform bound. This supplies both the exact potential and a controlled remainder. It is not a finite-multipole equality.

## Lemma 3 — expansion through the first three powers

Abbreviate U=U_D(z), H=H_D(theta,z), R=R_D(z). All gradient products below are bilinear, without complex conjugation. Uniformly on a fixed fluid compact Z, in C(S²_theta) and hence in L²(S²_theta),

F_{D_a(z)}-F_D
=-4pi a U H+16pi² a² R U H
 +a³[(-4pi k²/3-64pi³R²)U H-4pi grad U_D(z)·grad_z H_D(theta,z)]
 +O(a⁴).                                                            (3.1)

The error constant depends on this fixed actual obstacle, k, and the chosen fluid compact set, and is finite. It is not asserted uniform over unrestricted obstacles or near a wall.

### Proof

Expand K_a=K0+a K1+O(a²) as an operator L² to H¹. The remainder bound follows from the same explicit bounded-kernel derivative estimate in Lemma 2. The kernels are

K0(xi,eta)=R,
K1(xi,eta)=-k²|xi-eta|/(8pi)
           +xi·grad_x g_D(z,z)+eta·grad_y g_D(z,z).

Taylor expansion of the smooth U_D and the uniformly bounded inverse gives

mu_a=mu0+a mu1+a² mu2+O_(L²)(a³),
mu0=-U,
mu1=-3 xi·grad U_D(z)+4pi R U,
S0 mu2=-(1/2)xi_i xi_j partial_ij U_D(z)-K0 mu1-K1 mu0.               (3.2)

Here and below repeated Cartesian indices are summed. The first two equations use S0 1=1 and S0 xi_i=xi_i/3. Integrate the last equation. Self-adjointness and S0 1=1 imply integral S0 mu2=integral mu2. The needed exact spherical identities are

integral xi_i=0,
integral xi_i xi_j=(4pi/3)delta_ij,
integral_eta |xi-eta|=16pi/3.

For the last identity rotate xi to a pole and integrate 2pi integral_(-1)^1 sqrt(2-2t)dt. Thus

integral mu0=-4pi U,
integral mu1=16pi² R U,
integral xi mu1=-4pi grad U_D(z),
integral mu2=-2pi k² U-64pi³R²U.                                    (3.3)

In the last line the second-order incident Taylor term contributes +(2pi/3)k²U, using Delta U_D=-k²U. The free-distance part of -K1 mu0 contributes -(8pi/3)k²U. The two g_D gradient terms have zero integral by oddness. The -K0 mu1 term is -64pi³R²U. These signs are retained for the hostile check below.

The exact outgoing far-field identity from Lemma 2 is

F_{D_a(z)}(theta)-F_D(theta)=a integral H_D(theta,z+a eta)mu_a(eta)dOmega.

Expand H to second order and insert (3.3). The Hessian term contributes
-(2pi/3) U Delta_z H=+(2pi/3)k² U H.
Combining it with integral mu2 gives the coefficient -4pi k²/3 in (3.1). The first derivative term is -4pi grad U_D·grad H_D. Taylor remainders and the L² density remainder are O(a⁴) after the outer factor a, uniformly in theta. This proves (3.1) with every outgoing mode retained.

## Lemma 4 — a common component does not cancel the distinct old-wall feedback

Let D1,D2 have the SAME original full complex far field, and let E be their unbounded common exterior. Then U1=U2=:U on E, with equal derivatives there. For any compact Z inside E, adding the same B_a(z) to both obstacles gives

Delta F_a=-4pi a U Delta H
 +16pi² a² U(R1H1-R2H2)
 +a³[(-4pi k²/3)U Delta H-64pi³U(R1²H1-R2²H2)
       -4pi grad U·grad Delta H]+O(a⁴),                             (4.1)

where Delta H=H1-H2 and every quantity on the right is evaluated at the true fluid point z. Both actual newly solved fields retain the nonzero affine sphere forcing from Lemma 1. Their differences, and the Green kernels outside their source points, have the appropriate homogeneous outgoing sphere condition. These distinct facts are not conflated.

If Delta H(.,z)=0 in the complete observation-angle space, then R1(z)=R2(z). Indeed outgoing Rellich implies G1(x,z)=G2(x,z) for x in E minus {z}. The common Phi singularity cancels in their difference; taking x to z proves g1(z,z)=g2(z,z). Consequently both first and second powers in (4.1) vanish at such a center, and the sharpened formula is

Delta F_a=-4pi a³ grad U(z)·grad_z Delta H(.,z)+O(a⁴).                (4.2)

This is a necessary cancellation, not an assumption that the gradient term is nonzero. A center may remain undetected by these three orders. Such a zero cannot be declared equality for any finite a.

## Lemma 5 — distinct obstacles have different Green far fields on an open dense set of fluid centers

For arbitrary distinct admissible D1,D2, define E as above. The set

{z in E: ||H1(.,z)-H2(.,z)||_(L²(S²))>0}

is open and dense in E.

### Proof

Continuity makes the set open. Suppose Delta H is zero for every z in a nonempty open O contained in E. For each such z, Rellich makes G1(x,z)=G2(x,z) on E away from z. For a fixed x in E, their difference as a function of z is analytic on E: at z=x the identical Phi singularities cancel, and elsewhere this follows from reciprocity and the homogeneous Helmholtz equation. It vanishes on O with at most one point removed, hence throughout E. Thus G1=G2 on E times E away from the diagonal.

There exists an exposed smooth patch of one obstacle in the true fluid of the other when D1!=D2. Here is the access argument, needed to retain hidden branches. Distinct one-sided smooth open sets have an open portion of one solid outside the other's closure. Take a point there and a path to infinity in the connected exterior of the other obstacle. The first exit from the first solid toward the path component reaching infinity can be chosen transverse to its smooth boundary, avoiding the other closed obstacle. Equivalently take a path from a sufficiently far point to that solid and use its first boundary hit. At the hit x0 a full small ball avoids the other obstacle, and the smooth exterior half-ball of the hit wall connects along the path to E. Hence that half-ball belongs to E. This uses only the individual exterior's actual connectivity, not connectedness of the full common exterior or deletion of a common component.

Relabel so x0 is in boundary D1 and in G2. Let nu1 be D1's outward unit normal and z_t=x0+t nu1 for sufficiently small t>0. These points lie in E. By continuity up to the first wall and Green equality,

0=G1(x0,z_t)=G2(x0,z_t)
=exp(ikt)/(4pi t)+g2(x0,z_t).

The final g2 term remains bounded as t goes to zero because x0 is an interior fluid point of G2 and g2 is regular at its own diagonal. The displayed equality is impossible. Thus Delta H cannot vanish on an open set of centers. The complement of its nonzero set has empty interior, proving density.

The same argument shows why deleting the old-wall response and keeping only free-space Phi would erase the detecting term: Phi is identical for both obstacles, whereas the full g1-g2 cannot vanish on every exterior source/receiver pair for distinct solids.

## Main scoped theorem — physical splitting with all nonsymmetric contact germs preserved

Suppose D1,D2 are distinct admissible obstacles with equal original full complex far fields for the fixed k,d and coefficient-one p. No symmetry, rotational invariance, prescribed contact-angle family, or deformation path is assumed. Let E be their unbounded common exterior. Then

Z_good={z in E: U(z)!=0 and ||Delta H(.,z)||_2>0}

is open and dense in E. For every z in Z_good there are a_z>0 and c_z>0 such that for every 0<a<a_z the actual obstacles

D1 union B_a(z),  D2 union B_a(z)

remain distinct and admissible, retain exactly the same original two-wall contact germs and every original boundary component, and satisfy

||F_(D1 union B_a(z))-F_(D2 union B_a(z))||_2
 >=2pi a |U(z)| ||Delta H(.,z)||_2 >0.                              (T)

Every physical solve uses the original plane wave and full outgoing scattered field. No auxiliary incidence is substituted in (T). The source Green functions are only the exact response kernels used to calculate these physical additions.

### Proof

U is analytic on E and is not identically zero: in the far exterior U=p+O(1/r) and |p|=1. Thus its nonzero set is open dense. Intersect it with the open dense set from Lemma 5. For a good fixed center the first term of (4.1) has L² norm 4pi a |U(z)| ||Delta H||_2. The remaining terms are bounded by C_z a² for small a. Choose a_z also small enough that C_z a <=2pi |U(z)| ||Delta H||_2. The reverse triangle inequality proves (T). The admissibility and unchanged-wall assertions follow from Lemma 2 and positive separation of the ball from both closed obstacles. All original contacts, including genuinely nonsymmetric contact curves or sheets and hidden boundary branches, are preserved literally, because no old point is moved or removed. Distinctness remains because the ball is disjoint from both old closures and hence cannot fill their old difference.

This theorem forbids an open set of centers at which a distinct equal-data pair remains equal after all sufficiently small common-ball additions. It does NOT say that an isolated unmodified pair is impossible. The logical arrow from material instability to unmodified uniqueness is invalid and is not used.

## Hostile tests, failure boundary, and reproducibility

1. The first attempted phase route was rejected after reading phase_068/ATTACK.md Section 1. Its exact local helicoid field has independent real/imaginary components despite real leading phase. It is old diagnostic evidence, not a physical candidate or a new discovery. No finite contact-angle or finite-jet theorem is re-proved here.
2. A naive common-ball cancellation would replace both G_j by Phi and infer Delta F_a=0 from U1=U2. Equation (4.1) shows the missing full old-wall feedback. Lemma 5 proves this omission cannot be valid for all fluid centers of a distinct pair.
3. A naive second-order rescue at a center with Delta H=0 is also false: Lemma 4 proves Delta R=0 there. Equation (4.2) preserves this cancellation and names the next actual coefficient.
4. With the empty background, the exact soft-sphere partial waves give, at k=1 and center zero, f(a,theta)=-a+i a²+a³(2/3-d·theta)+O(a⁴). Substitution of R=i/(4pi), H=exp(-i theta·z)/(4pi), U=exp(i d·z) in (3.1) gives exactly the same coefficients. check_sphere_series.py verifies these rational-complex coefficients from the exact l=0 and l=1 formulas with Python's Fraction arithmetic. Higher modes start at a^5 in this particular check. The computation validates signs and constants, not the original theorem or a nonsymmetric numerical pair.
5. Directly run the installed interpreter on check_sphere_series.py. The exact raw result is EXACT_SPHERE_CHECK.json and the console transcript is EXACT_SPHERE_CHECK.log. No package installation is needed.

First open arrow for the original task: derive a contradiction for the UNMODIFIED physical pair from its entire nonsymmetric two-wall constraints. The present test proves that invisible equality cannot survive generic common-ball additions; the original problem does not require that stability. There is no verified admissible counterpair and no original-class uniqueness claim.

## Actual exposure and source boundary

Read original data/c018_original/C018_NATIVE_LEAD_001.md and phase_075/COMMON_INPUT.md, then wrote INITIAL_JUDGMENT.md before prior proof reading. Subsequently read phase_068/GENERAL_CONTACT_FOLLOWTHROUGH.md, phase_068/ATTACK.md first section, phase_068/SUBMITTED_STATEMENT_REQ2.md, phase_069/GENERAL_RECURRENCE.md, phase_070/P_CORE.md inspected portions, phase_071/SUBMITTED_STATEMENT.md, phase_072/SUBMITTED_STATEMENT.md, and the cited proof portions of phase_072 and phase_074. No current sibling draft was read. Most historical statements were scope checks; only the full outgoing/exterior inverse arguments explicitly cited above carry dependencies.

Actual native theorem searches and web searches were made. The downloaded primary source arXiv:1804.05062, A reference ball based iterative algorithm for imaging acoustic obstacle from phaseless far-field data, Section 3.1 equations (4)-(7), was extracted with installed pdftotext and read. Its precise setting is 2D phaseless data with an added reference ball; the two coupled wall integral equations retain both wall densities. It supplies contextual confirmation that a common physical component changes all wall responses. It does NOT assert the present 3D third-order expansion or this global splitting theorem, and no theorem from it is used as a black box. paper_id=arXiv:1804.05062; theorem_id=none used; arXiv id=1804.05062. The actual proof of (3.1) and (T) is above.

Extraction attempts using unavailable pymupdf and pypdf failed; both failures are preserved in TOOL_FAILURES.md. The already installed pdftotext succeeded. No runtime was installed, replaced, or upgraded. No verifier call, descendant, model launch, Git, Goal, or service modification occurred.
