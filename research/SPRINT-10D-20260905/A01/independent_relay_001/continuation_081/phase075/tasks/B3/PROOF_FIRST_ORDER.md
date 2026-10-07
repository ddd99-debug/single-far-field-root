# Full physical common-ball splitting with unchanged nonsymmetric contacts

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE bounded support. Configured gpt-6-astra/ultra; hidden backend UNVERIFIED. This is the mature standalone AUTHOR candidate. No verifier has been called by B3. The original problem is unresolved. The higher-order draft is preserved separately and is not a dependency of this proof.

## Definitions and dependency boundary

Fix the original k>0, d in S², and p(x)=exp(ik x·d) with coefficient one. An admissible D is bounded open, has one-sided C-infinity boundary, and has connected exterior G_D=R³ minus closure D. No other topological, geometric, symmetry, or spectral assumptions are made. U_D=p+s_D is its ACTUAL sound-soft field, zero on EVERY boundary component, and only s_D is outgoing. Normalize far fields by s_D(x)=exp(ik|x|)F_D(x/|x|)/|x|+O(|x|^-2).

Put Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|). For y in G_D let

G_D(x,y)=Phi(x,y)+g_D(x,y),

where g_D is the outgoing Dirichlet solution in the ENTIRE own exterior, with boundary trace -Phi(.,y) on all components of boundary D. Define H_D(theta,y)=G_D^infinity(theta,y). The free term exp(-ik theta·y)/(4pi) is included in H_D. This Green function is an analytical response kernel; no source incidence replaces p in any physical obstacle problem below.

The proof uses classical outgoing exterior Dirichlet wellposedness, full outgoing Rellich, and interior analyticity, at their exact scope of bounded smooth obstacles with connected exterior and real k>0. Their carrying proofs were read in phase_074/SUBMITTED_PROOF_REQ2.md Appendix C (reference coercive form, all-mode outgoing operator, Fredholm inversion and far-field series) and phase_072/SUBMITTED_PROOF.md Section 1. The necessary argument is restated in Lemma 1. No historical verdict is a premise. The primary paper arXiv:1804.05062 is contextual only and supplies no imported theorem; all new calculations and the geometric/source uniqueness argument are proved below.

# Lemma 1: full exterior foundations and the nonzero plane forcing

## statement

For any admissible D, the Green response above exists uniquely. G_D(x,y)=G_D(y,x), g_D is smooth near its fluid diagonal, H_D is smooth in theta and analytic in y on G_D, and (Delta_y+k²)H_D=0. All finite local derivatives are bounded on fixed compact fluid sets. The actual total field has on any sufficiently large enclosing sphere S_T the full affine condition

(partial_r-Lambda_out)U_D=(partial_r-Lambda_out)p,                    (1)

with a nonzero right side. Outgoing fields with zero complete far field vanish in their connected true domain.

## proof

On degree-l spherical harmonics, Lambda_out has multiplier k h_l^(1)'(kT)/h_l^(1)(kT). Positive real arguments are not zeros of h_l^(1), since j_l y_l'-j_l' y_l=1/(kT)². The imaginary part of this multiplier is 1/[kT²|h_l^(1)(kT)|²]>0. Its difference from the Laplace exterior multiplier -(l+1)/T is compact from H^(1/2) to H^(-1/2); the complete finite inverse-power formula for h_l and its uniformly controlled tail give this assertion, as carried in the full cited Appendix C proof.

On X=B_T minus closure D, the form with Laplace outer multiplier and gradient energy is coercive on H¹ functions with zero inner trace: a hypothetical normalized sequence with vanishing gradient and outer trace has, by compactness, a constant limit with zero outer trace, hence zero. X is connected because any exterior path can have its excursions beyond B_T replaced by arcs in the obstacle-free sphere collar. The real-k Helmholtz form is a compact perturbation of this coercive form. Its homogeneous kernel is zero by the imaginary identity and the strict positivity of every outgoing multiplier, followed by interior unique continuation. The Fredholm alternative gives a bounded inverse. Prescribed smooth nonzero inner data are handled by a lifting supported away from S_T and this same zero-inner-trace inverse. In particular the boundary data -Phi(.,y) define g_D. No assumption excluding an interior eigenvalue of D is needed.

Smooth fluid-parameter dependence of g_D follows by differentiating these smooth boundary data and using the fixed bounded inverse and local elliptic estimates. Bilinear Green identity on the exterior with small spheres about x,y removed gives G_D(x,y)=G_D(y,x): old-wall terms vanish; the outer bilinear term tends to zero because both functions are outgoing; the small spheres give the two point values. This also shows that g_D is smooth near the diagonal in a compact fluid region. For each fixed receiver, reciprocity makes the source variable satisfy Helmholtz away from its pole; the identical Phi singularity has been separated. The far-field coefficient H_D then solves homogeneous Helmholtz in the source variable. It is analytic there, either by the fixed-sphere representation or by harmonic lifting exp(kt)u(x). The same fixed-sphere representation gives all asserted angular and fluid derivative bounds.

For clarity, (1) applies to U_D-p as an outgoing field, never to U_D alone. Its degree-zero right-hand coefficient, for Y_00=1/sqrt(4pi) on a sphere centered at the world origin, is

sqrt(4pi)k[j_0'(kT)-h_0'(kT)j_0(kT)/h_0(kT)]
=-i sqrt(4pi)/(kT²h_0(kT)) !=0.

Thus the prescribed coefficient-one plane is retained explicitly. Finally every outgoing radial harmonic has a nonzero far-field multiplier. A zero full far field forces every outgoing harmonic coefficient to vanish outside S_T; interior analyticity propagates this only in the connected true domain. This proves the stated Rellich implication.

# Lemma 2: complete actual small-ball response with controlled remainder

## statement

Let Z be a compact subset of G_D. There exist a_0>0 and C<infinity such that for all z in Z and 0<a<a_0, D_a(z)=D union B_a(z) is admissible and its ACTUAL fixed-plane far field obeys

||F_(D_a(z))-F_D+4pi a U_D(z)H_D(.,z)||_(L²(S²)) <= C a².           (2)

All old boundaries and their full feedback are retained. Constants depend on the fixed actual obstacle, k, and the fluid compact set, not on a. No finite-angle, finite-mode, or approximate equality is used as an endpoint.

## proof

Choose a fixed fluid neighborhood of Z at positive distance from closure D. For small a the new sphere has a fluid collar disjoint from D. Removing its closed ball from G_D preserves path connectivity: any portion of a path meeting the ball can be replaced by an arc in this collar, which is connected in R³. The new boundary is the disjoint union of smooth old boundaries and a sphere, so D_a is admissible.

Set w_a=U_(D_a)-U_D on G_D minus closure B_a(z). It has zero trace on every old wall, trace -U_D on the new sphere, and is outgoing. We construct it using the FULL old-wall Green function, not free-space Phi alone:

w_a(x)=integral_(partial B_a(z)) G_D(x,y)sigma_a(y)dS_y.             (3)

Let xi,eta be unit vectors and set sigma_a(z+a eta)=a^-1 mu_a(eta). The exact new-sphere trace equation is

(S0+a K_a)mu_a=-U_D(z+a xi),                                       (4)

S0 mu(xi)=integral_S² mu(eta)/(4pi|xi-eta|)dOmega_eta,
K_a(xi,eta)=[exp(ika|xi-eta|)-1]/[4pi a|xi-eta|]
             +g_D(z+a xi,z+a eta).

The g_D term is precisely the old obstacle's full response, including hidden boundary branches and all components. It has not been prescribed freely or deleted.

Use L²(S²) for mu and H¹(S²) for the trace. On degree-l spherical harmonics S0 has eigenvalue 1/(2l+1). This follows by writing its Newton potential as r^l inside and r^(-l-1) outside the unit sphere, matching trace and the density's normal jump. As (1+l(l+1))^1/2 is comparable to 2l+1, S0 is a bounded isomorphism L² to H¹, with inverse denoted J.

K_a is uniformly bounded L² to H¹ for small a, uniformly for z in Z. Indeed its kernel and its first weak tangential derivative in xi are uniformly bounded. In the free-space term expand exp(ika rho)=1+ika rho+O(a²rho²), 0<=rho<=2, and use |grad_xi rho|<=1 almost everywhere. The diagonal limit is removable. In the old-wall term use Lemma 1's bounds for g_D on the fixed fluid neighborhood. Bounded-kernel estimates and Cauchy-Schwarz give the stated operator norm bound. Let M bound ||J K_a||_(L² to L²). Choose a_0 also so a_0 M<=1/2. Then I+a J K_a is invertible by a norm-convergent Neumann series, with norm at most two. Equation (4) therefore has its exact solution.

The potential (3) solves Helmholtz away from the new sphere, is outgoing, and is zero on every old wall because G_D is. The continuous single-layer trace equals (4); hence its trace on the sphere is -U_D. Uniqueness from Lemma 1 identifies it with the ACTUAL w_a. This establishes the representation without assuming the unknown correction.

Since S0 1=1, let mu0=-U_D(z)1. Subtract its equation from (4). Taylor's theorem on the fixed fluid neighborhood gives

||U_D(z+a .)-U_D(z)||_(H¹(S²)) <= C_U a.

Thus

||mu_a-mu0||_2
 <=2a[||J|| C_U+M sqrt(4pi)|U_D(z)|].                              (5)

The expression on the right is bounded uniformly for z in Z. In particular ||mu_a||_2 is uniformly bounded. The exact far-field counterpart of (3) is

F_(D_a)-F_D=a integral_S² H_D(theta,z+a eta)mu_a(eta)dOmega_eta.      (6)

Smooth dependence of H_D implies that the integral operator whose kernel is H_D(theta,z+a eta)-H_D(theta,z) has L²_eta to L²_theta norm bounded by C_H a. Insert mu0 in the constant kernel part of (6): its integral is -4pi U_D(z)H_D(theta,z). The difference is bounded by (5), C_H a, and the bounded mu_a norm, followed by the outer factor a. This is (2) with a finite uniform C. It is an exact norm estimate on the complete far field.

# Lemma 3: distinct solids force different Green far fields on an open dense center set

## statement

Let D1!=D2 be arbitrary admissible obstacles and E the unbounded component of G_D1 intersect G_D2. Then

Z_H={z in E: ||H_D1(.,z)-H_D2(.,z)||_2>0}

is open and dense in E. This statement does not assume equality of the original fixed-plane data.

## proof

Continuity gives openness. Suppose the difference Delta H vanishes for all z in a nonempty open O contained in E. For each z in O, outgoing Rellich gives G1(x,z)=G2(x,z) for x in E minus {z}. For fixed x in E the difference as a function of z is analytic throughout E: reciprocity gives Helmholtz off the pole and the identical Phi singularities cancel at z=x. It vanishes on O with at most one point omitted. Analytic continuation in the CONNECTED E yields equality for every z in E. Thus G1=G2 on E times E away from the diagonal.

We need a true exposed wall patch even when the common exterior has hidden bounded components. Distinct smooth one-sided open sets have, after relabeling, a nonempty open portion of D1 in G2. Choose a point q in this portion and a far point in E. Connected G2 contains a path between them. A finite compact path has positive distance from closure D2. Smoothly perturb it within G2 to cross the smooth boundary of D1 transversely. At its first crossing into D1 from the far point, let x0 be the crossing point. The preceding path lies in G1 intersect G2 and connects to infinity, hence lies in E. A sufficiently small ball around x0 avoids closure D2; its smooth exterior half-ball of D1 is connected and meets that path, so is contained in E. Therefore x0 belongs to boundary D1 and to the TRUE fluid G2, with an entire D1 exterior half-neighborhood in E. This proves the access fact rather than assuming a path in a rotational sweep or deleting a hidden component.

Let nu1 point from D1 into its exterior and take z_t=x0+t nu1, t>0 small. Then z_t is in E. Equality of the Green functions followed by continuity to the first wall yields

0=G1(x0,z_t)=G2(x0,z_t)
=exp(ikt)/(4pi t)+g2(x0,z_t).

The last term remains bounded as t decreases to zero: x0 lies in the INTERIOR of G2, so Lemma 1 makes g2 regular at (x0,x0). The singular 1/(4pi t) term cannot be cancelled by a bounded term. Contradiction. Thus Delta H cannot vanish on an open set of centers, which proves density of Z_H.

# Lemma 4: exact exceptional-source hostile test

## statement

At a true common-fluid center z, if Delta H(.,z)=0 for all observation directions, then

g1(z,z)=g2(z,z),
R1(z)=R2(z), where R_j(z)=ik/(4pi)+g_j(z,z).                         (7)

This is a conditional exact statement. Existence of such a center for a distinct hypothetical equal-data pair is NOT asserted.

## proof

Rellich gives G1(x,z)=G2(x,z) for x in E minus {z}. Their identical Phi singularities cancel. Let x tend to z through actual common fluid; the regular parts tend to their diagonal values, giving (7). In particular one cannot claim that a different diagonal self-interaction automatically restores the first-order detection when Delta H vanishes. This is the exact obstruction to an overstrong pointwise version of the splitting theorem.

# Main scoped theorem: common-ball splitting preserves every original contact germ

## statement

Suppose D1,D2 are DISTINCT admissible obstacles with equal full complex far fields for the original fixed k,d and coefficient-one plane wave. Let E be the unbounded common exterior, and let U=U_D1=U_D2 there. Then

Z_good={z in E: U(z)!=0 and ||Delta H(.,z)||_2>0}

is open and dense in E. For every z in Z_good there is a_z>0 such that for EVERY 0<a<a_z the two ACTUAL obstacles D1 union B_a(z) and D2 union B_a(z) are distinct and admissible and satisfy

||F_(D1 union B_a(z))-F_(D2 union B_a(z))||_2
 >=2pi a |U(z)| ||Delta H(.,z)||_2 >0.                              (8)

Every original boundary component, contact curve, contact sheet, and contact germ is unchanged literally. In particular the theorem applies to genuinely nonsymmetric contacts without a C3/rotational restriction, special angle, spectral multiplicity condition, or assumed shape path. All physical fields use the original p and only their scattered fields are outgoing. The theorem is a global physical material countertest, not uniqueness of the unmodified pair.

## proof

Equality of original far fields and Rellich give U_D1=U_D2 only in E initially; no equality in a hidden common component is asserted. U is analytic on E and is not identically zero, because in the far exterior U=p+O(1/r) and |p|=1. Its nonzero set is therefore open dense. Lemma 3 gives the other open dense set, so their intersection Z_good is open dense.

Fix a good z and a small compact fluid neighborhood Z around it in E. Apply Lemma 2 separately to the two complete own-exterior problems, with their separate g_j and separate density equations. The fixed-plane incident fields agree, and the original fields agree at z. Thus

F_(D1 union B_a(z))-F_(D2 union B_a(z))
=-4pi a U(z)Delta H(.,z)+r_a,
||r_a||_2 <= C_pair a²,                                            (9)

where C_pair is the sum of the two finite remainder bounds. No old-wall term is cancelled merely because the new component is the same. In particular replacing both G_j by Phi would illegally remove the detecting term Delta H.

Choose a_z also small enough that C_pair a_z <=2pi |U(z)| ||Delta H(.,z)||_2; if C_pair=0 this last restriction is unnecessary. The reverse triangle inequality applied to (9) gives (8). Lemma 2 gives connected exteriors and smooth boundaries. The common ball is disjoint from both old closures, so it cannot fill their old difference: the new obstacles are distinct. Because nothing in either old obstacle is moved or removed, all original local contact geometry is retained, including all its derivatives and any nonsymmetric whole contact collar. The two new responses include every hidden branch through their respective G_j. This completes the scoped proof.

## Scope limitation and exactly one first open arrow

The result rules out the claim that unchanged complete contact compatibility makes equality invariant under all sufficiently small common exterior components. It says that IF an unmodified distinct equal-data pair existed, generic center locations would split its data after this actual material addition. The original target does not demand such stability. Therefore the implication from (8) to uniqueness of the UNMODIFIED pair is invalid and is not used.

FIRST OPEN ARROW: the original entire nonsymmetric two-wall conditions for an unmodified pair imply a contradiction (or yield one exact admissible equal-data pair). Neither outcome is supplied by material splitting.

## Reproduction and actual-source exposure

The operator proof of (2) is analytical and uses the complete sphere equation; no numerical residual is a premise. Optional higher-order algebra and its exact empty-background sphere check are preserved in PROOF_WITH_THIRD_ORDER_V1_PRESERVED.md, check_sphere_series.py, EXACT_SPHERE_CHECK.json, and EXACT_SPHERE_CHECK.log. They are NOT dependencies of this mature proof. The check uses only Python Fraction arithmetic and confirms -a+i a²+(2/3-d·theta)a³ at k=1 from exact soft-sphere partial waves. It is not a simulated nonsymmetric pair or a certificate for the original theorem.

Original input and COMMON_INPUT were read first, and INITIAL_JUDGMENT.md was saved before historical proof reading. Actual historical reads and failed phase inference are listed in RESULT.md and preserved in the earlier full draft. No sibling current draft was read. The native theorem search was used for both nontrivial search intents. arXiv:1804.05062v1 by Heping Dong, Deyue Zhang and Yukun Guo, Section 3.1 equations (4)-(7), was downloaded, extracted, and read. Its setting is 2D phaseless reference-ball inversion with coupled old/new wall densities; it supplies context only. No theorem from it is imported into the above proof. paper_id=arXiv:1804.05062; theorem_id=none used; arXiv id=1804.05062.

No independent verifier acceptance, original uniqueness, or original counterpair is claimed. No descendant, model launch, Git, Goal, service change, installation, or runtime substitution was performed.
