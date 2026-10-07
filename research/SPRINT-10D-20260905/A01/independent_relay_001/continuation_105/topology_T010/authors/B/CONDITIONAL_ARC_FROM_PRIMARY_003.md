# Conditional finite-parameter arc from the primary rectilinearization theorem

AUTHOR_RESEARCH; CONDITIONAL ONLY. The actual analytic-section premise is not proved in this B lane. C2 alone does not satisfy it. This file is prepared for the lead/A analytic attempt; it is neither a G1 claim nor a service submission. It does not replace the honest unresolved simple-root analysis.

## Source and definitions actually checked

Edward Bierstone and Pierre D. Milman, *Semianalytic and subanalytic sets*, Publications Mathematiques de l'IHES 67 (1988), 5–42. paper_id=`doi:10.1007/BF02699126`; arXiv id: not applicable. Exact public source: https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf. The root-supplied PDF and extracted text remain LOCAL_ONLY at data/c018_topology/T010.refs/.public_local_only/ROOT_BM1988.pdf and ROOT_BM1988.txt; their hashes are in B's read binding.

Definition2.1 (printed p.10): a set in a real analytic manifold is semianalytic when locally it is a finite Boolean combination of strict analytic inequalities; equivalently it is a finite union of sets specified by finitely many analytic equalities and strict positive inequalities. This is local real analyticity, not arbitrary Ck smoothness.

Definition3.1 (printed p.16): subanalytic means that locally the set is the projection to the base manifold of a relatively compact semianalytic subset of its product with a real analytic manifold. The finite-dimensional and relative-compactness requirements matter. A semianalytic set is locally subanalytic: restrict to a smaller relatively compact coordinate ball and use a trivial auxiliary factor.

Definition5.4 (printed p.32): a quadrant in R^m is specified by a partition of coordinate indices into I0,I+,I-, requiring coordinates in those three sets to be respectively zero, strictly positive, and strictly negative. Lower-dimensional quadrants are allowed; all3^m possibilities form a finite family. A quadrant is convex, and the segment from a point of its closure to a point of the quadrant lies in that quadrant except possibly at the closure endpoint.

## Complete imported statement

**Bierstone–Milman, Theorem0.2, Rectilinearization theorem (printed p.6).** Let M be a real analytic manifold of pure dimension m and let X be a subanalytic subset of M. Given a compact subset K of M, there are finitely many real analytic maps phi_i:R^m->M and compact subsets L_i of R^m such that the union of phi_i(L_i) is a neighborhood of K in M, and for each i the set phi_i^(-1)(X) is a union of quadrants in R^m in the sense of Definition5.4.

This is the exact imported hypothesis/conclusion package used below. Theorem0.2 is rectilinearization, NOT literally a theorem titled curve selection. The curve is derived explicitly below from its compact lifts and quadrant conclusion. No version for infinite-dimensional analytic wall spaces is being invoked.

## Review of the primary proof, not just its statement

The full proof of Theorem0.2 on printed pp.32–33 was read, including its final normal-crossing step. The immediate supporting proofs of Lemma5.3 and Corollary4.9 were read, as were the uniformization proof in Theorem5.1/Proposition3.12 and the distance/complement context in Theorem3.10, Remark3.11 and Proposition3.13. This is a contextual check of the imported theorem, not a claim to have independently formalized every theorem in that paper.

Its proof works locally in Euclidean M. Proposition3.13 supplies a finite presentation X intersect U as a union of differences of closed subanalytic sets. Remark3.11 supplies subanalytic distance functions to these closed sets. By Lemma5.3 a proper surjective analytic map of the same dimension makes those continuous distance functions analytic: the proof of that lemma uniformizes their graph and projects it back to M. Corollary4.9 then gives a further proper surjective analytic map on which their product has normal crossings. The factors' zero and nonzero conditions are consequently coordinate zero/sign conditions in the resulting local charts. Components on which one factor vanishes identically have a constant zero condition and can be treated separately.

For the final chart-cover step, compactness over the original compact K gives finitely many such charts and compact pieces covering a neighborhood. Coordinates can be chosen on symmetric cubes. Composing each chart with the coordinatewise real analytic diffeomorphism R->(-epsilon,epsilon), x->epsilon x/sqrt(1+x^2), gives maps on R^m preserving all coordinate signs and zeros. Smaller closed cubes have compact inverse images, providing the L_i. Thus the proof really supplies the compact-lift property and full quadrants used in the following argument. Neither properness of an arbitrary infinite-dimensional solution map nor a curve-selection assertion for a merely continuous set is inserted.

The extra hypothesis relevant to C105 is precise: d must be genuinely real analytic on a neighborhood of an accumulation point in three-dimensional finite parameter space. If only C2 regularity of c_sec, hence C1 regularity of d, is known, the definition of semianalytic used in this proof is not applicable to its zero set. The theorem then supplies no arc for this task. The native search's generic arc references are not additional dependencies; no secondhand theorem statement was substituted for this primary proof.

# lemma B-arc: finite-dimensional zero arc, conditional on actual analytic d

## statement

Assume the actual selected C095 control coefficients c_sec(t,u,chi) are real analytic on a neighborhood of a limit point a0=(0,u*,chi*) of their positive-t zero set, with c_sec(0,u,chi)=0 there. Assume the actual positive-t zeros from the old full section accumulate at a0. Then there are epsilon>0 and a real analytic parameter arc

    gamma:(-epsilon,epsilon)->R^3,
    gamma(s)=(t(s),u(s),chi(s)), gamma(0)=a0,

such that for0<s<epsilon, t(s)>0 and c_sec(gamma(s))=0. After decreasing epsilon,

    t(s)=a_m s^m+O(s^(m+1)), a_m>0, m>=1 finite,
    t'(s)>0.

No assertion m=1, simple seed root, or C1 parameter graph at t=0 is made.

## hypotheses and dependencies

The source of c_sec is the EXACT old augmented physical section, not C104's response core or an arbitrary map with similar endpoint signs. The old source, both complete zero walls, real control coefficients, all angular modes and actual outgoing field are retained. Its analytic upgrade is a new premise to be proved by lead/A. The old uniform expansion and small-positive-t existence supply accumulation as explained below. The sole imported external theorem is the fully stated BM1988 Theorem0.2 above, paper_id doi:10.1007/BF02699126, theorem_id Theorem0.2, arXiv id not applicable.

## proof

Analytic divisibility by the coordinate t gives the actual analytic normalized map

    d(t,lambda)=c_sec(t,lambda)/t for t!=0,
    d(0,lambda)=partial_t c_sec(0,lambda)
              =C_seed(u)(cos chi,sin chi)^T.

To check divisibility, expand the convergent finite-parameter power series for c_sec; its coefficient of t^0 vanishes identically by c_sec(0,lambda)=0. Removing one power of t preserves convergence on a smaller neighborhood. Equivalently, d=integral_0^1 partial_t c_sec(st,lambda)ds there. This uses an ACTUAL analytic neighborhood; it cannot be deduced from shrinking finite-step disks and a C2 real limit alone.

Choose an open three-dimensional coordinate neighborhood M of a0, using an ordinary real lift of chi near chi*. Restrict it inside the known small-input domain. The set

    Z={theta in M : d1(theta)=d2(theta)=0, t(theta)>0}

is semianalytic by Definition2.1, hence subanalytic by Definition3.1. Apply Theorem0.2 to X=Z and K={a0}. Let theta_n in Z tend to a0. For large n, theta_n belongs to the neighborhood covered by the compact images phi_i(L_i), so choose y_n in some L_i with phi_i(y_n)=theta_n. Finiteness permits a subsequence with one fixed i. Compactness of L_i permits a further subsequence y_n->y0 in L_i, and continuity gives phi_i(y0)=a0.

Since y_n is in phi_i^(-1)(Z), it lies in a quadrant. There are finitely many quadrants, so a subsequence lies in one fixed Q. Thus y0 is in closure(Q). Choose one point y1 of that subsequence, so y1 is in Q. Define

    gamma(s)=phi_i(y0+s(y1-y0)).

The map is real analytic for s near0. For0<s<=1, a coordinate required to vanish is zero, and a required positive or negative coordinate has that strict sign, since the same coordinate of y0 has the corresponding weak sign and that of y1 the strict sign. Thus the segment lies in Q, gamma(s) lies in Z, and gamma(0)=a0. This is the complete arc construction; the lift y0 need not be the origin or belong to Q.

The analytic t component is zero at0 and positive for all sufficiently small s>0. It is therefore not identically zero. Its first nonzero Taylor coefficient has some finite order m>=1 and is positive. Differentiating its convergent series gives t'(s)=m a_m s^(m-1)+O(s^m)>0 for sufficiently small positive s. The inverse parameter s(t) exists for0<t<t(epsilon0), but need not be differentiable at0. This proves the lemma.

## Actual accumulation and cylinder boundary

The old full section gives zeros for every sufficiently small positive t. Choose t_n down to0 and associated lambda_n in the compact cylinder I times S1. A subsequence converges to lambda*. Dividing the UNIFORM expansion c_sec=t C_seed e+O(t^2) by t at these actual zeros gives C_seed(u*)e(chi*)=0. Because both endpoint matrices are invertible, u* cannot be .08 or .09. Hence u* is interior and chi* admits a local real lift. This produces precisely the finite-parameter accumulation used above. No old differentiable selection is assumed, and no analyticity of d is inferred from the expansion.

# lemma B-arc-recovery: full recovery and finite local budget, conditional

## statement

In addition to B-arc, assume the ACTUAL recovery maps for the two physical wall embeddings, modulus, source center and field are analytic in finite parameters into fixed positive-width/strong-norm spaces on the same neighborhood. In particular let Gamma(t,lambda) denote the pair of physical embeddings together with Q and the recovered real center z, in a fixed Banach norm controlling C3 wall geometry. Assume Gamma(0,lambda)=Gamma_seed is the same pair of spheres, qbar and zero center for all lambda. Then the recovered zero-control arc has finite local physical length. More strongly, its geometry as a function of increasing t is C1 at0 and has a bounded physical speed there, even if m>1. Source parameters and the complete outgoing field have finite total variation locally, although their t derivatives may be unbounded near0.

## proof and actual budget

Composition with gamma gives analytic Gamma(s). More precisely, the analytic seed identity implies

    Gamma(t,lambda)-Gamma_seed=t Xi(t,lambda)

in the SAME fixed strong Banach norm, by the same convergent-series divisibility argument. Put Psi(s)=Xi(gamma(s)). It is analytic and bounded with its first derivative on a smaller arc disk. For positive s,

    dGamma/dt=Psi(s)+[t(s)/t'(s)]Psi'(s).             (A1)

Write t(s)=s^m a(s), with a(0)=a_m>0. Shrink s0 so that a_m/2<=a(s)<=3a_m/2 and |s a'(s)|<=m a_m/4 for0<=s<=s0. Then

    t'(s)>=m a_m s^(m-1)/4,
    0<=t(s)/t'(s)<=6s/m.                           (A2)

Thus (A1) tends to Psi(0) as s decreases to0, and the derivative at t=0 also equals Psi(0) directly from the quotient Gamma-Gamma_seed=t Psi(s(t)). The derivative is continuous there.

For an explicit conditional norm budget, take a complex arc radius R>0 on which ||Psi||<=M. This radius is supplied by the assumed actual analytic recovery and the constructed finite analytic arc, not by a presumed common radius for the old real iteration. Choose s0<=R/2, decreasing it further for A2. The Banach-valued Cauchy estimate gives ||Psi'||<=2M/R on0<=s<=s0, so

    ||dGamma/dt|| <=M(1+12s0/(mR))<=7M,
    integral_(t0)^(t1)||dGamma/dt||dt<=7M(t1-t0).    (A3)

No assumption of an integrable velocity is being substituted for its proof: A3 follows from analytic divisibility and finite-order t(s). Without using divisibility, ordinary analytic composition already gives the weaker finite-length identity integral||Gamma_t||dt=integral||Gamma_s||ds.

The physical normal speeds are h_i=partial_t X_i dot nu_i on the two actual walls, so the corresponding fixed C2/L2 speeds are bounded by the strong embedding bound and the true normal/Jacobian norm constants. The real center z is included in Gamma and satisfies the same estimate. If it is recovered from the actual barycenter, its analyticity follows from its actual moment/volume quotient after the embedding map is known analytic and the volume stays bounded away from zero. It is not an independently free source direction.

Choose one fixed angular width below the assumed recovery width and below every H-log(1/Q) on the smaller parameter neighborhood. This gives a fixed positive analytic margin, rather than a cumulative width loss along the arc. The initial strict radii, gap b-a, embedding and source-interior margins persist by the actual C3 embedding bound and the O(t) displacement. Concretely the displacement norm is at most Mt, so one may take t smaller than the fixed embedding-margin radius divided by M (with the fixed norm-to-geometry constant included). Radial conversion then gives positive radii, separation, and a smooth radial diffeomorphism to each ball. The full exteriors remain connected. If using centered coordinates, also require the resulting radius/center bound to keep the singular center -z inside A. All these are shrinkings within the existing small-input section, not a new protected region.

For the parameters lambda(s), analyticity gives bounded lambda_s on a compact smaller interval, whence

    integral_0^tau |lambda_t|dt=integral_0^s0 |lambda_s|ds<infinity.

An O(s) parameter change is generally O(t^(1/m)); it is not upgraded to a C1 parameter graph at0. The same argument gives finite variation of the actual outgoing Cauchy data/field in each stipulated fixed recovery norm. The field's seed w0(lambda) varies with lambda, so it does NOT satisfy the same constant-seed divisibility as Gamma; its t derivative need not be bounded.

At each real arc parameter, the original selected equation is the whole identity

    (1-t)q0(lambda)+t p+c_sec,1 Q1(lambda)+c_sec,2 Q2(lambda)+w=0

on both complete walls, with w the genuine outgoing field on the entire A exterior. On this arc c_sec=0 EXACTLY, since t>0 and d=0. The weighted constant row, actual controls, real normals, changing modulus, all high modes and both old/new walls have therefore been recovered by the SAME complete section, not solved again by a finite parameter theorem. In centered variables the actual synchronized transform gives q_z=e^(-iz)q0(y+ze3), both walls translated by -ze3, and total field multiplied by e^(-iz); the coefficient-one plane direction p remains unchanged. Only its affine coefficient t is still less than one. Restoring x=Oy/k restores the original fixed k,d.

The inverse t(s) parametrizes all sufficiently small positive t in (0,t(s0)). This gives a local zero-control family under the analytic premise; it does not enlarge the old section's known coverage. It also does not prove motion to t=1/2 or1. A finite local step is an actual change of the entire recovered solution, but G2 requires an additional previously unproved state region or estimate; reparametrizing this old region is insufficient.

## Scope, first unproved line, and evidence boundary

The conditional arc and budget arguments above are complete under their displayed hypotheses. The first unproved line for applying them in C105 is: the ACTUAL d is real analytic in a genuine finite-parameter neighborhood, with the stipulated complete strong-norm physical recovery. This B record does not promote the lead's PAIRED_COMPLEX_FLUX_TEST_002 or A's investigation to that conclusion. A C2 limit on shrinking finite-step disks remains insufficient. The common complex neighborhood established in B's seed matrix proof concerns only C_seed(u), not d(t,u,chi).

If lead/A establish the analytic premise, the elementary arc argument bypasses the unresolved simple root, preserves any ramification m>1, and supplies the stated local budget. Its relation to C102's previously proposed arc option is completion of an existing conditional route, not a newly discovered global mechanism. CB and SC remain unresolved, with no original-plane endpoint. No service, reviewer, Goal, Git or account action was made by B.

Reproduction: read BM1988 Definitions2.1,3.1,5.4, the full Theorem0.2 statement and its printed pp.32–33 proof from the bound local source; verify the finite compact-lift/subsequence/segment construction line by line. Then check the actual analytic premise against the complete section proof supplied by the regularity authors, and apply the displayed power-series divisibility and Cauchy bounds. Source text and PDF stay LOCAL_ONLY; no unique private candidate was submitted to public retrieval.
