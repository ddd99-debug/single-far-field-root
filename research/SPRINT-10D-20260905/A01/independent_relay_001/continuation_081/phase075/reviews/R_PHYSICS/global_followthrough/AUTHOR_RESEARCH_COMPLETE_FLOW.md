# Complete field-adapted exterior flows: a physical hostile test

**AUTHOR_RESEARCH object.** This is new reviewer-originated mathematical research, separated from the nonauthor review of B4. It has not been independently checked or submitted to a native verifier. It is outside every service A--C request and does not modify the frozen request 1. RH_MODE=RETHLAS_ONLY; configured gpt-6-astra/ultra; backend UNVERIFIED.

## Exact statement

Fix the original k>0 and d in S^2. Let D be a bounded open one-sided C-infinity obstacle in R^3, with connected exterior G=R^3 minus closure(D), and let

    U(x)=exp(ik x dot d)+s(x)=a(x)+i b(x)

be its actual sound-soft total field, with its original whole-wall zero trace and outgoing scattered part s. Define, on the actual exterior only,

    X(x)=grad a(x) cross grad b(x).

Then X is a real-analytic divergence-free vector field on G and X dot grad U=0. Its zero extension to closure(D) is a bounded globally Lipschitz vector field on R^3. It therefore generates a complete flow, and G is invariant under that flow for every positive and negative real time. On G the flow is real analytic, preserves U exactly, and preserves three-dimensional volume.

There exist nonempty admissible obstacles and their actual coefficient-one-plane responses for which X is nonzero on an exterior open set. For those fields X is not affine, and does not agree with any affine vector field on any nonempty exterior open set. Such examples may be chosen from the zero-free small-obstacle family in the exact local source stated below; no regular vortex or historical verifier verdict is needed.

This is a countertest to a claim of rigidity for **all complete real-analytic, divergence-free flows on the physical exterior** preserving an actual U. It makes no assertion that the vector field extends real analytically through the physical wall or to all of R^3. Its extension through the solid is Lipschitz. It does not assert a second zero wall, a bounded global nonzero component, or an equal-data obstacle pair.

## Dependencies and exact source boundary

The regularity and scattering inputs are the carrying facts in `results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B4/CARRYING_FOUNDATIONS.md`, read in full: the actual U is real analytic in connected G and smooth up to each original physical wall, its trace is zero on the whole wall, and its scattered derivatives of every fixed finite order are O(1/r). For the present proof only orders one and two are needed. The latter derivative assertion follows directly by differentiating the separated fixed-sphere outgoing Green kernel: for each multi-index alpha with |alpha|<=2, its x derivatives are O(1/r) uniformly over the compact source sphere. The source normal derivative obeys the same bound. No continuation through D is used.

The one local existence input for a nonzero X is the following complete scoped conclusion from phase013, now read with its carrying proof rather than a verdict:

Let e be any unit vector perpendicular to d. For sufficiently small positive epsilon and tau, put

    D_(epsilon,tau)={0} union
       {x !=0 : k|x|/epsilon < 1+tau(theta dot e)(theta dot d)},
       theta=x/|x|.

These are bounded one-sided real-analytic strictly convex obstacles with connected exteriors. Their actual coefficient-one-plane fields have, in dimensionless coordinates y=kx/epsilon, normal trace f=partial_n U on the actual wall. At the highest wall point q_tau in direction d, f is nonzero and its tangential phase gradient satisfies

    Im(conj(f) grad_boundary f)(q_tau) dot e / |f(q_tau)|^2
       =epsilon*tau[-6/5+O(epsilon)+O(tau)].                 (S)

The remainder is jointly controlled for independently small positive parameters, so this scalar is nonzero after shrinking the parameter rectangle. The source also proves these responses have no zeros in their entire open exteriors, although that additional fact is not required below.

Source identifiers: paper_id=`local:phase013`; theorem_id=`S.md part 2; P.md Sections 1--3` (actual solution construction, parameter expansion, and nonzero coefficient); arXiv id=not applicable. Exact source paths are `results/c018_original/C018_NATIVE_LEAD_001/phase_013/S.md` and `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`. Their hashes are, respectively, `34669c992eb43281b94521973060e321d08831c60e9f3cc05e010ffee111a75d` and `e76610b3a2817510a1eae8ac1815497e8f1c5a0a079403b572e58d31b9d32a5a`.

Applicability was checked in the source: its inverse solves the complete exterior Dirichlet problem using all spherical modes; the displayed finite harmonic calculation computes a derivative of that full solution. It does not replace the solution by finitely many multipoles. Rotating e_z to d and setting y=kx/epsilon changes exp(i epsilon y dot d) exactly into the original exp(ik x dot d), retaining coefficient one. Rank of the two real gradients is preserved under this invertible scaling/rotation. The source's nonzero phase coefficient, not its backward-current conclusion, is the only part used for nontriviality here.

## Proof

### 1. Exact differential identities on the true exterior

Both a and b are real analytic in G. Thus X is real analytic there. Scalar triple products give

    X dot grad a=0,   X dot grad b=0,

so X dot grad U=0 identically. The ordinary vector identity for smooth fields gives

    div(grad a cross grad b)
       =grad b dot curl(grad a)-grad a dot curl(grad b)=0.

These identities concern the actual field in its own exterior, with no surrogate boundary data.

### 2. Whole physical-wall zero and bounded first derivatives

At every physical-wall point, the tangential derivatives of both a and b vanish because each has the constant trace zero. Their gradients are consequently multiples of the same unit normal. Their cross product is zero. Therefore X extends continuously to the entire physical wall with value zero, including every original boundary component.

The smooth one-sided wall regularity supplies bounded derivatives of U up to order two on each compact collar. Since the physical wall is compact, a finite chart cover gives bounds for X and DX on a full fixed wall neighborhood. Away from that neighborhood and inside a fixed enclosing ball, interior smoothness gives the remaining bounds.

At infinity write the plane real and imaginary parts as cos(k x dot d) and sin(k x dot d). Their gradients are the collinear vectors

    -k sin(k x dot d)d,   k cos(k x dot d)d.

Their cross product is zero. Since grad s=O(1/r), expanding the cross product gives X=O(1/r). Furthermore grad U and its second derivatives are bounded at infinity, so DX is bounded there. In fact DX=O(1/r), since differentiating the identically zero plane-plane cross product leaves only terms containing a first or second scattered derivative. We only need boundedness. Thus

    sup_G |X| < infinity,   sup_G |DX| < infinity.             (1)

### 3. The zero extension is globally Lipschitz

Define B(x)=X(x) for x in G and B(x)=0 for x in closure(D). It is continuous, including at every wall point by the previous step. For each component B_i and every compactly supported smooth test function psi, integration by parts on the exterior, using compact support to eliminate the outer boundary, gives

    integral B_i partial_j psi = -integral_G (partial_j X_i) psi.

There is no interface term, because the trace of X_i is zero. The integration may be performed in the smooth wall charts and an interior partition of unity; it does not require any artificial boundary or continuation through the solid. Consequently

    partial_j B_i = 1_G partial_j X_i

as weak derivatives. Equation (1) gives B in W^{1,infinity}(R^3), with B itself bounded. Mollifying B on all of R^3 produces functions with a common Lipschitz constant; they converge locally uniformly to the continuous representative B. Passing to the limit along a line segment proves a global Lipschitz bound for B.

Only this first-order extension is used. No assertion that B or U obeys a homogeneous Helmholtz equation across the physical wall is made; original normal surface sources are not removed.

### 4. Complete flow and invariance of the physical exterior

The autonomous ODE

    dx/dt=B(x)

has a unique solution for all real time from every x in R^3. Here is the needed global ODE argument: global Lipschitz continuity yields the usual Picard contraction on uniformly short time intervals; boundedness of B gives |x(t)-x(0)|<=M|t|. Repeating the local construction cannot cause finite-time escape, and uniqueness gives the flow law and inverse at time -t.

Every point of closure(D) is an equilibrium because B=0 there. A trajectory starting in G cannot hit the physical wall at any finite time. If it reached y on the wall at time T, uniqueness for the complete initial-value problem through y at time T would make it the constant trajectory y for all time, contrary to its starting in G. A trajectory cannot enter D without first meeting its boundary. The same argument applies in negative time. Hence the complete flow restricts to G for every t in R.

This is a proof of completeness on the actual exterior; it is not an inference merely from a local flow box or a rank-two patch. No trajectory through the solid is used to compare physical fields.

### 5. Analyticity, preservation of U, and volume

On G the generator B=X is real analytic. The standard analytic-dependence argument for ODEs is local: extend the coefficients holomorphically on a small complex neighborhood, perform the same Picard iteration on a sufficiently short complex time disk, and use uniform convergence of the holomorphic iterates. It gives a real-analytic local flow in time and initial position. Each fixed finite real trajectory segment is compactly contained in G; finitely many such local flow maps cover it. Composition therefore proves analyticity of the complete flow on G at every finite time. The Lipschitz extension is not claimed analytic across the wall.

Along any exterior trajectory,

    dU(x(t))/dt = X(x(t)) dot grad U(x(t))=0.

Thus U is preserved exactly for all positive and negative times. The spatial derivative of the flow obeys the usual variational equation. Jacobi's determinant identity gives

    d(det D Phi_t)/dt=(div X)(Phi_t) det D Phi_t=0,
    det D Phi_0=1.

Hence det D Phi_t=1. Each Phi_t is a diffeomorphism of G with inverse Phi_-t, so it preserves volume.

### 6. An actual nonzero patch from the supplied boundary-phase theorem

Choose epsilon,tau small and positive so that (S) is nonzero. In dimensionless normal coordinates near q_tau, write n for signed distance into the exterior and s for a smooth wall coordinate in the tangent direction e at q_tau. Smoothness and the whole zero trace give the actual collar expansion

    U(n,s)=n f(s)+O(n^2),
    partial_n U=f(s)+O(n),
    partial_s U=n partial_s f(s)+O(n^2).

The remainders have the indicated differentiability by the same smooth collar regularity. Therefore

    Im(conj(partial_n U) partial_s U)
       =n Im(conj(f) partial_s f)+O(n^2).                    (2)

At q_tau the coefficient on the right is nonzero by (S) and f!=0. For all sufficiently small n>0, (2) is nonzero. But its left side is the determinant of the two-by-two matrix of derivatives of (a,b) in the (n,s) directions. Thus the full gradients grad a and grad b are linearly independent there. Their cross product X is nonzero, and continuity makes it nonzero on an actual exterior open patch. The physical scaling and rotation discussed above preserve this rank.

This uses a boundary-normal phase gradient of a zero-free actual field, rather than an imported vortex certificate. A zero of U is not needed.

### 7. The nonzero example is not affine, even as an exterior germ

Suppose X agreed with an affine vector field A x+c on any nonempty open subset of connected G. The components of their difference are real analytic, so the identity theorem would give equality throughout G. Along every sufficiently far ray r theta, the established decay gives

    |r A theta+c|=O(1/r).

Dividing by r and taking the limit gives A theta=0 for every unit theta, so A=0. Taking the limit without division then gives c=0. This contradicts the actual nonzero patch from Step 6. Consequently X is not affine and has no affine germ on any exterior open set.

The polynomial P(z)=z therefore supplies an exact full-germ annihilator under a complete, non-affine, real-analytic, divergence-free exterior flow, for an actual original physical field.

## Scope, first missing physical implication, and reproduction

The construction is field dependent. It does not show that the nonlinear flow commutes with the Helmholtz operator on arbitrary functions, preserves the full Dirichlet eigenspace, or is a Euclidean symmetry. It provides no new zero boundary. In particular, the actual nonzero example used here has a zero-free exterior according to its carrying source, so this mechanism does not itself produce a bounded global nonzero component.

The first missing original implication remains obtaining two distinct admissible whole physical zero walls with exact equal full data, or excluding all such walls. Completeness of this field-preserving flow does not supply that implication.

Reproduction is analytic: check the wall trace and kernel derivative bounds in the identified B4 foundations, the exact nonzero boundary-phase statement and its all-mode derivation in phase013 S/P, and Steps 1--7 above. No computational residual, new external theorem search, new runtime, model session, or native verification verdict is a premise. This object is awaiting a separate nonauthor check and carries no original-target promotion.
