# Full proof of the local real-wall repair obstruction

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Independent author reconstruction after reading both staged root direction notes, the complete R2 PROOF_v2, and the exact original input. Neither root notes nor author agreement are verification premises. This proves precisely LOCAL_PHASE_STATEMENT_v1.md.

## 0. Fixed physical foundations

For every original smooth obstacle the actual outgoing Dirichlet problem exists uniquely; smooth wall data give smooth one-sided fields, and the solution depends continuously on fixed smooth boundary data in local Sobolev and far-field norms. The complete fixed-obstacle variational construction was read in C084 and is reproduced for deformations in this role's PROOF_v1 Lemma 3. Briefly, truncate on a fixed sphere, use the exact outgoing spherical DtN, compare its form with the coercive real Laplace-DtN form, and apply compactness plus outgoing uniqueness. Arbitrary smooth wall data are handled by a fixed collar lifting. Tangential difference quotients in flattened ORIGINAL smooth-wall charts, followed by the equation for normal derivatives, give the required smooth regularity. No uniform family bound on the competing wall rho is needed here.

A homogeneous Helmholtz field is analytic in its actual domain; exp(kt) times the field is harmonic in one more real variable. An outgoing field outside a ball has expansion exp(ikr)f(theta)/r+O(r^-2), with the corresponding differentiated expansion. Its spherical Hankel coefficients are nonzero multiples of its far-field coefficients. Thus zero far field gives exterior zero and continuation on the true connected domain. Only scattered fields, Green fields and their outgoing corrections are called outgoing.

The full Green function of D_2 is constructed as

    G_2(x,z)=Phi(x-z)+H_2(x,z),
    Phi(y)=exp(ik|y|)/(4pi|y|),

where H_2(.,z) is the outgoing solution with WHOLE original boundary value -Phi(.-z). It includes every A_2 and C component. Its singularity is 1/(4pi|x-z|), and H_2 is jointly smooth near any compact set of exterior source/observation pairs, including the diagonal. Source derivatives are obtained by differentiating the separated smooth boundary data and applying the fixed bounded solution operator and local elliptic estimates.

Reciprocity is bilinear: G_2(x,z)=G_2(z,x). Apply Green's second identity to two Green fields in the exterior cut by a large sphere and with small source balls removed. Both values vanish on every old wall; the outer outgoing Wronskian tends zero because its leading factors cancel. The small spheres leave the two evaluations with opposite signs. This proves reciprocity. In particular z->G_2(x_0,z) is a homogeneous analytic Helmholtz field on G_2 minus {x_0}, with a genuine source singularity at x_0. These facts, together with the scaled sphere proof below, are reconstructed from exact equations, not imported via a changed Green normalization.

## Lemma 1. Strict exposed patch with nonzero actual normal derivative

Distinct smooth one-sided open obstacles have a nonempty strict open material difference in at least one direction: a difference point on the other's boundary can be displaced into its exterior half-chart while remaining in the first open material. Swap labels so D_1 intersect G_2 is nonempty. The unbounded common fluid E is then a nonempty proper relatively open subset of connected G_2. Its relative boundary in G_2 is nonempty. Choose x_* on that boundary. Since an open component of the complement of closure(D_1) union closure(D_2) has boundary in this closed union, x_* belongs to boundary(D_1) intersect G_2. It cannot lie in the interior of D_1, because it is approached from E.

Take a small smooth D_1 half-chart entirely in G_2. Its connected fluid half avoids both closed obstacles and meets E, hence lies wholly in E. Shrink to a relatively open exposed patch P with a compact smaller chart. Since a boundary point of C is also on D_2, P is on the active A_1 wall, not on C. All fixed common material remains outside this strict local chart.

The physical q_1=partial_nu1 U_1 cannot vanish on any nonempty open subpatch of boundary(D_1). If both value and normal traces were zero there, extend U_1 by zero through a smaller original smooth-wall chart. Green's identity has no value-jump or normal-source term, so this extension solves Helmholtz weakly and then analytically. Its open material-side zero forces an exterior open zero, and continuation in connected G_1 forces U_1=0. This contradicts U_1=p+O(1/r), |p|=1. Choose x_0 in P with q=q_1(x_0)!=0.

U_2 is defined and smooth on a FULL neighborhood of x_0 in G_2. On the D_1-fluid half it equals U_1 by Rellich on E. Taking one-sided limits yields U_2(x_0)=0 and grad U_2(x_0)=q nu_1(x_0): the tangential derivatives of U_1 vanish because its whole physical trace is zero. This evaluates only U_2 through a wall that is NOT its own. QED.

## Lemma 2. A generic ACTUAL source center has transverse phase

Put n=nu_1(x_0). Since x_0 is on boundary E and not in E, the source-variable function G_2(x_0,z) is analytic throughout E. U and its real and imaginary parts are analytic there. Thus

    B(z)=Im[U(z)G_2(x_0,z)conjugate(q)]

is a REAL-analytic scalar function on connected E. The product need not solve Helmholtz, and no such claim is made.

Let b(theta) be the outgoing far field of G_2(.,x_0). This continuous function is not identically zero. If it were, Rellich and continuation on G_2 minus {x_0} would make the Green field zero there, contradicting its singularity. Removing one point from a connected open set in R^3 preserves path connectedness: locally replace the portion of any path meeting the point by a spherical detour in a small interior ball.

There is therefore theta in S^2 with b(theta)!=0 and theta!=-d. Indeed the nonzero set of a continuous nonzero function is open and cannot be the singleton {-d}. Fix such theta, so omega=k(1+d dot theta)>0. Reciprocity and the actual plane-plus-outgoing expansion give, as r tends to infinity,

    U(r theta)G_2(x_0,r theta)conjugate(q)
      = exp(i omega r) b(theta)conjugate(q)/r+O(r^-2).       (3)

All sufficiently far r theta lie in E. If B vanished on a nonempty open subset of E, the real-analytic identity theorem would make B vanish everywhere on E. Write c=b(theta)conjugate(q)!=0 and choose an unbounded sequence r_l with exp(i omega r_l)c=i|c|. Multiplying (3) by r_l and taking imaginary parts then gives 0=|c|+O(1/r_l), a contradiction.

Thus B is not identically zero on any nonempty open subset of E. Its nonzero set is open by continuity and dense because the zero set has no interior. Any prescribed open source region contains a good center. A good center automatically satisfies U(z)!=0, but its phase and amplitude are those of the original actual field. QED.

## Lemma 3. Actual whole-ball solve and a local C^2 remainder

Fix one good z. Choose a compact observation neighborhood W of x_0 whose slightly larger neighborhood is contained in G_2 and disjoint from a closed source ball B_b(z) compactly contained in E. This is possible because z!=x_0. All a below are positive and sufficiently small compared with b and the old-wall clearance.

On the entire new sphere use the scaled density sigma_a(eta)=a q_a(z+a eta), eta in S^2. The exact candidate correction is

    V_a(x)=-a integral_S2 G_2(x,z+a eta)sigma_a(eta) dS_eta. 

Its whole-sphere zero condition is

    V_a^bdry sigma_a=U_2(z+a xi),
    (V_a^bdry sigma)(xi)=integral_S2 a G_2(z+a xi,z+a eta)sigma(eta)dS_eta. (4)

Let V_0 be the static unit-sphere layer with kernel 1/(4pi|xi-eta|). It is an isomorphism L^2(S^2)->H^1(S^2): for a spherical harmonic of degree l the harmonic potentials inside and outside are multiples of r^l and r^(-l-1), respectively. Continuity and the derivative jump -density give the trace multiplier 1/(2l+1). These multipliers are equivalent to the inverse H^1 weights. In particular V_0 1=1.

One has ||V_a^bdry-V_0||_(L2->H1)<=C a. To check this rather than presume operator convergence, write r=|xi-eta|. The free part is

    exp(ikar)/(4pi r)=1/(4pi r)+ik a/(4pi)+F_a(r),
    |F_a(r)|+|F_a'(r)|<=C_k a^2,       0<=r<=2.

These bounds follow from the integral Taylor remainder for the exponential, including r=0. First tangential derivatives of r are bounded away from the measure-zero diagonal. The regular part a H_2(z+a xi,z+a eta) and its first xi derivative have O(a) and O(a^2) bounds, respectively, on the fixed source ball. Kernel Cauchy-Schwarz/Schur estimates therefore give the claimed L^2->H^1 bound, including weak derivatives; smooth approximation handles the diagonal.

Choose a so that ||V_0^-1(V_a^bdry-V_0)||_(L2->L2)<1/2. The Neumann series gives a genuine bounded inverse. Since U_2(z+a xi)=U(z)+O_H1(a), equation (4) has its unique exact solution

    sigma_a=U(z)+e_a,       ||e_a||_L2<=C_sigma a.            (5)

This solves the complete sphere equation; the density was not selected freely. The resulting U_2+V_a solves Helmholtz in the entire G_2 minus closure(B_a(z)), is zero on every old D_2 wall because G_2 is, is zero on the whole new sphere by (4), and has the same unit plane as incoming part. The exterior remains connected: a path through the removed ball can be detoured along a slightly larger sphere inside the original exterior. The new obstacle has disjoint smooth components and is admissible. By outgoing Dirichlet uniqueness the constructed field is the ACTUAL U_(2,a).

If density identification is desired, choose a additionally so ka<pi/2. The same layer expression inside the new ball has zero trace and solves Helmholtz; the Dirichlet Poincare inequality on the containing cube gives no nonzero field at this k. Its interior value is therefore zero. The jump of its normal derivative then identifies q_a=sigma_a/a with the actual sphere normal derivative. This deliberately small-ball argument imposes no nonresonance condition on D_2.

For each multi-index alpha with |alpha|<=2, G_2 and partial_x^alpha G_2 and their first source derivatives are uniformly bounded on W times B_b(z). From (5),

    partial_x^alpha[U_(2,a)-U_2+4pi a U(z)G_2(.,z)]
     =-a integral_S2 [partial_x^alpha G_2(x,z+a eta)-partial_x^alpha G_2(x,z)]U(z)dS
       -a integral_S2 partial_x^alpha G_2(x,z+a eta)e_a(eta)dS.

The first term is bounded by a^2 times 4pi |U(z)| times a fixed source-derivative bound. The second is bounded by a times the kernel bound times sqrt(4pi)||e_a||_2, hence also O(a^2). This proves the FULL local C^2 estimate (2). No estimate on a distant far field has been substituted for a local field estimate. All old D_2 and C responses enter through the full G_2. QED.

## Lemma 4. A fixed real normal segment loses every zero

Along x(s)=x_0+s n inside W, Taylor expansion of the genuine smooth U_2 gives U_2(x(s))=q s+O(s^2). The Green coefficient is smooth there, so Lemma 3 yields

    conjugate(q) U_(2,a)(x(s))=Q s-4pi a c+R(s,a),
    Q=|q|^2>0,  c=U(z)G_2(x_0,z)conjugate(q),
    |R(s,a)|<=K(s^2+a|s|+a^2),                             (6)

for |s|<delta_* and 0<a<a_*, where K can be enlarged to be at least one. In particular Im c=B(z)!=0.

Choose 0<delta<=min(delta_*,1,Q/(4K)) and initially a<=min(a_*,1,Q/(4K)). If the left side of (6) were zero, its real part would imply

    Q|s|<=4pi a |Re c|+K delta |s|+Ka|s|+Ka^2,
    |s|<=C_1 a,       C_1=2(4pi|Re c|+K)/Q.              (7)

Thus the rate |s|=O(a) is DERIVED from the zero equation, not assumed as a restriction on a competing graph. Taking imaginary parts and using (7) gives

    4pi a |B(z)|<=K(C_1^2+C_1+1)a^2=:K_1 a^2.

For 0<a<2pi|B(z)|/K_1 this is impossible. Shrink a_* by this positive bound and the previous geometric/operator bounds. Consequently U_(2,a) has no zero at any x_0+s n with |s|<delta for EVERY sufficiently small positive a. Negative radii, analytic extension in a through zero, or an implicit-function theorem in an infinite-dimensional space are not used. QED.

## Lemma 5. Uniform access for every small complete real graph

We now justify the exact far-field-to-moved-wall implication. Choose a smaller tubular patch of the exposed wall at x_0, and h_*>0, so the image of (y,t)->y+t nu_1(y) for y in this patch and |t|<=2h_* is in G_2 and disjoint from a fixed neighborhood of z; its positive side t>0 is in E. Shrink h_* so h_*<delta and the tube is in W. Put x_*=x_0+h_*n. Since E minus {z} is connected, take a compact path gamma in E minus {z} from x_* to a point outside a large ball containing both original obstacles and z. Continue through the obstacle-free far region to infinity. The finite path has positive distance eta from closure(D_1), closure(D_2) and z. The far continuation can be fixed away from the source ball and every bounded perturbation.

A complete real normal graph on boundary(A_1), with rho=0 on boundary C, is implemented by a tubular ambient diffeomorphism. Here is a uniform construction. The compact full original wall has a positive tubular radius tau. In normal coordinates (y,t), put

    T_rho(y+t nu_1(y))=y+[t+chi(t)rho(y)]nu_1(y),

where chi is smooth, equals one for |t| small and zero near the edge of the tube; outside the tube T_rho is identity. For sufficiently small ||rho||_C1, this is a global C-infinity diffeomorphism: its derivative is uniformly close to identity in finitely many smooth charts; t->t+chi(t)rho(y) is strictly increasing; and each normal fiber is mapped onto itself with identity ends. Equivalently its globally defined displacement has Lipschitz norm below one, which gives injectivity and a contraction inverse. It is identity near C because rho vanishes on those separated complete components. Every component, topology and connected exterior is preserved.

Choose epsilon>0 small enough that ||rho||_C1<epsilon implies:

1. |rho(x_0)|<min(delta,h_*/2), and the normal displacement stays in the chi=1 region of the selected patch;
2. the global displacement ||T_rho-Id||_infinity is below eta/3, so gamma remains outside D_(1,rho), and below a fixed fraction of dist(z,closure D_1), so a sufficiently small fixed source ball remains in its exterior;
3. the local normal-coordinate fluid side of the graph is exactly t>rho(y) for the chosen patch and all t between rho(y) and h_*.

Choose the ball-radius bound additionally below eta/3 and below a fixed fraction of its distances from the patch tube and both old obstacles. Then for every such rho and a, the open segment

    x_0+t n,       rho(x_0)<t<=h_*,

lies in the TRUE fluids of BOTH D_(1,rho) union B_a(z) and D_2 union B_a(z), avoids the ball, and connects to gamma. Gamma remains in both fluids by its positive clearance and the displacement bound. Thus the entire segment belongs to their UNBOUNDED common exterior. This proves uniform access without assigning any old hidden pocket to that component.

The ball is disjoint from both deformed obstacles with a positive collar. Each full exterior stays connected after removing it by the ball-detour argument in Lemma 3. Smoothness and one-sidedness of every boundary component are preserved. If an explicit difference witness is required, a small closed ball in the negative half of the strict exposed chart lies inside A_1 and G_2. Reduce epsilon so that a smaller such ball remains inside A_(1,rho), and keep the added ball outside the chart. This gives D_(1,rho,a)!=D_(2,a) independently of the later data argument.

Suppose their full complex far fields were equal. Rellich and continuation give equality of their actual total fields in the unbounded perturbed common exterior just constructed. On the open segment take the limit t down to rho(x_0). The first field tends to zero by its ACTUAL whole sound-soft boundary condition. The second is smooth at x_0+rho(x_0)n because the entire tube lies in its true exterior. Therefore

    U_(2,a)(x_0+rho(x_0)n)=0.

Its argument lies on the zero-free segment of Lemma 4, a contradiction. This uses no field expansion for the moving first obstacle and therefore no uniform C^2 or higher bound on rho is needed beyond its being individually C-infinity and uniformly C^1-small. QED.

## Main scoped theorem and precise endpoint

Lemmas 1-2 supply the strict physical patch and the open dense good centers. Lemma 3 supplies the actual full local expansion. Lemmas 4-5 exclude every allowed whole-wall real graph repair, with unchanged C and the common actual inserted ball. Thus LOCAL_PHASE_STATEMENT_v1 is proved as an author candidate.

The result allows arbitrary source region O in the original E, but the chosen z is fixed and the positive constants depend on it and the actual geometry. The argument does not move D_2 except by the ball, does not control a moving center approaching B=0, and supplies no assertion about a remote wall, topology change or two-member infinite-dimensional repair. At a=0 the original hypothetical equality remains. The FIRST OPEN ORIGINAL ARROW is still exclusion or construction of an isolated actual same-data pair.

Reproducibility: read the fixed Green conventions, check (3)'s nonzero radial phase, solve the exact unit-sphere equation (4), verify the local differentiated remainder in Lemma 3, then apply the explicit inequalities (6)-(7) and the fixed-path geometry. Every evaluation occurs in its field's true domain. No numerical residual, freely prescribed density or historical verdict is a premise.
