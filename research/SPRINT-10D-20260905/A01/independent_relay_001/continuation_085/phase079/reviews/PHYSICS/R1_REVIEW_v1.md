# C085 R1 independent physics review

RH_MODE=RETHLAS_ONLY. NONAUTHOR PHYSICS REVIEWER. HISTORY_AWARE. Required model gpt-6-astra/ultra; effective backend identity UNVERIFIED. No verifier call or canonical-state action.

## Frozen bytes and dependencies actually read

The complete frozen statement and proof were read:

- `phase_079/tasks/R1/STATEMENT_v1.md`, SHA-256 `35851d0271a2d2843bfc7dce67c0adacb2a5410386e1c0fdf3d3cbf943faf7d3`.
- `phase_079/tasks/R1/PROOF_v1.md`, SHA-256 `914b4f558fa1ce75cf6461e1aa02917a22c657fee6702a815694e1e775a18140`.

The complete C084 Part II carrying proof was read, together with its full fixed-domain foundation F and B4 foundations, in `staged_continuation/terminal_stage_20260926e/carrying_inputs/C084_PROOF.md`, SHA-256 `370428f00c154a295a1dec410c5f60f766768982c1e081c28d5fff967daae93b`. In particular C084 Lemma 5 explicitly proves the recombined pair's unbounded common exterior equals R3 minus (K_* union closure C). This identity is not inferred merely from positive separation or from an author summary.

R1 SOURCES.md and the local primary Kirsch1993 source were inspected. Section 2 definitions, the complete proof of Theorem 2.1, and its immediate remarks and Lemma 2.2 were read. No connected-obstacle theorem from that source is silently imported for all components: R1 proves its needed fixed-domain deformation result directly. The primary paper explicitly distinguishes a derivative statement from nonlinear inverse uniqueness; R1 preserves that distinction.

## Assessment and first unsupported implication

No unsupported mathematical implication was found within the exact scoped statement. The proof supports the real kernel bound 2 dim ker L + 2 <= m_j and the stated finite-parameter nonlinear consequences. No substantive repair is required for this scoped theorem.

The first unsupported implication toward the original problem is the passage from finite matching kernel and nonrobustness under common-wall changes to exclusion of an isolated same-data pair at the unchanged baseline. The frozen proof explicitly rejects that inference at line 164. It also explicitly requires nonempty C and does not cover the C-empty case through an undeclared obstacle insertion.

This review does not cover a future infinite-dimensional H5 shape-control theorem or a joint small-ball/shape repair theorem. Their uniform estimates and quantifiers require their own complete proof and bound review.

## Independent reconstruction

### 1. True rough defects, not a homogeneous compact-source enclosure

Omega_j=int K_* intersect G_j is a genuine open subset of the actual j-th fluid. Its individual field solves homogeneous Helmholtz there. At least one such set is nonempty because the different regular-open material configurations have an open strict material difference. That difference lies inside K_* and in the other obstacle's true exterior.

The proof accounts for every boundary point of Omega_j. A point on the j-th physical wall has its zero Dirichlet trace. A remaining boundary point lies on boundary K_* inside G_j. Because K_* is the filled union of the active materials, that point must be on the other active physical wall and in closure E. Equality from E and the other field's zero wall trace give zero there. The individual j-th field is smooth through this latter point because it is strictly in G_j.

Internal walls belonging only to the other obstacle are not incorrectly made into extra Dirichlet boundaries of Omega_j. They may lie inside Omega_j, where the j-th field is smooth. All hidden common-fluid portions inside K_* remain in Omega_j wherever they belong to G_j. Their actual fields are retained; no equality on them is assumed.

Zero extension is used only through the field's own active zero walls, in a neighborhood separated from C. It yields a Lipschitz representative and the distance-to-boundary bound. The cutoff proof then establishes H_0^1 on the possibly rough, multiply connected, or disconnected Omega_j. Its boundary layer has measure tending to zero by pointwise convergence inside the bounded open set; no finite perimeter or regularity of boundary Omega_j is needed. The physical surface sources are not discarded: the extension is used for a first-order regularity estimate only. The homogeneous eigen-equation is tested on the true open Omega_j.

Compactness follows by zero extension of H_0^1 into a fixed cube. A normalized eigenspace family has bounded H1 norm because ||grad v||_2^2=k^2||v||_2^2. Fourier-tail compactness therefore excludes infinite orthonormal families. This proves m_j is finite even without a smooth defect boundary.

### 2. The common wall loading is actual and cannot vanish on an open patch

The C084 geometry supplies a common fluid collar of C contained in E. Thus the identical obstacle-to-fluid normal on the same physical C wall gives a common q=partial_nu U_j. This is not a cancellation on oppositely oriented or inaccessible active walls.

If q vanished on a nonempty open subpatch, zero Dirichlet and Neumann traces would allow zero extension across that smooth original wall with no distributional source. The resulting homogeneous weak Helmholtz solution is analytic and zero on the material side, so the actual exterior field vanishes by continuation. This contradicts the fixed plane-wave term at infinity. Consequently q's nonzero set is dense; multiplication by q is injective on continuous scalar wall controls. The proof permits nontrivial closed zero sets and uses no pointwise global lower bound on |q|.

### 3. Genuine finite deformations and the actual incident wave

The compactly supported extension fields V_a equal h_a nu_C on the chosen common patch and vanish near K_* and the outer sphere. For small real t, T_t=I+sum t_a V_a is a global smooth diffeomorphism. The Lipschitz lower bound proves injectivity and contraction solves surjectivity. It fixes A_j and transports the entire C, preserving all components and exterior connectedness. Therefore the construction remains in the original smooth geometric class for every permitted finite real parameter.

The fixed-domain form uses the exact pullback coefficient J_t B_t^-1 B_t^-T and the exact outgoing sphere DtN. The outer right side (partial_r-T_out)p is independent of t because the deformation is the identity near the sphere. Thus the physical incident field remains the original coefficient-one traveling plane. No freely chosen effective illumination or boundary loading is substituted for the direct scattering problem.

The t=0 form is an invertible compact perturbation of a coercive form. The spherical DtN's positive imaginary multipliers establish uniqueness of the homogeneous outgoing problem without any interior eigenfrequency assumption. Analytic matrix inversion in L-infinity and the bounded inverse at t=0 yield a convergent operator Neumann series on a definite small parameter ball. The outer far-field operator is bounded from the fixed H1 solution space into the full complex L2 sphere data.

The inverse derivative identities provide a finite uniform second derivative bound on a smaller closed finite-dimensional parameter ball. Applying the Banach-valued integral Taylor formula gives the literal norm remainder M|t|^2/2. This is a proof of an actual nonlinear remainder, not a formal directional differentiation. The constants may depend on the chosen finite chart and original geometry; no class-wide or infinite-control stability is implied.

The Eulerian derivative is the material derivative minus V_h.grad U_j. Since the material trace remains zero and the physical total field's tangential gradient vanishes, its boundary value is -h q on the moved common patch and zero on every other wall. It solves the original constant-coefficient equation in G_j and is outgoing. Thus z_j[h] is the actual derivative with all old-wall feedback, not a separately adjustable outgoing field.

### 4. The 2r+2 dimension count

Take any finite real independent family h_1,...,h_r in ker L. Equality of their full derivative far fields gives equality on E, so the true-defect restriction lemma puts v_a=z_j[h_a]|Omega_j in the complexified Dirichlet eigenspace E_j^C.

To test complex independence, suppose sum c_a v_a=0. Its outgoing field vanishes on nonempty Omega_j, then on the entire connected G_j. The common-wall trace is -q sum c_a h_a. Dense nonvanishing of q implies sum c_a h_a=0. Since the h_a are real-valued and real-independent, separate real and imaginary parts to obtain all c_a=0. The complex outgoing restriction space therefore has dimension r.

If an outgoing combination equals the conjugate of another outgoing combination on Omega_j, continuation gives that identity on G_j. At infinity the same field satisfies both outgoing and incoming radiation conditions. Subtracting their leading conditions makes it o(1/r), so its outgoing far field is zero and it vanishes. This proves V intersect conjugate(V)={0}; the two spaces contribute 2r independent complex eigenvectors. It does not assert that outgoing fields may be conjugated while remaining outgoing.

The physical restriction u=U_j|Omega_j and conjugate u each lie in the same complex eigenspace. Suppose alpha u+beta conjugate u+v+conjugate w=0. Continue on G_j. Every derivative and scattered term is O(1/r), while the two incident terms are alpha exp(ik x.d)+beta exp(-ik x.d). Along x=cd+Re with e perpendicular to d, send R to infinity for each fixed real c. This yields alpha exp(ikc)+beta exp(-ikc)=0 for every c. Values c=0 and c=pi/(2k) force alpha=beta=0, after which the outgoing/incoming argument eliminates v and w.

Thus E_j^C contains the direct sum V plus conjugate V plus span{u,conjugate u}, of dimension 2r+2. Its complex dimension equals m_j, the real eigenmultiplicity, because the coefficients and the eigen-equation are real. This gives exactly 2r+2<=m_j. In particular r=0 gives m_j>=2, and arbitrary finite independent kernel families imply the claimed finite-dimensional real kernel bound. Infinite rank follows from algebraic rank-nullity on arbitrary finite-dimensional bump-function spans.

The extra two dimensions genuinely use the unchanged traveling plane. They would not follow for a real standing-wave incidence. Complex linear combinations appear only in a proof inside a linear field space; every actual shape velocity and shape parameter remains real.

### 5. Finite nonlinear conclusions and their limits

For h outside the kernel, the actual Taylor expansion gives ||F_h(t)||>=|t|||Lh||-M_h t^2/2. The stated small-radius choice supplies a positive lower bound for every sufficiently small nonzero real t. It neither assumes a path of matching obstacles exists nor treats a derivative as an exact finite perturbation without controlling the error.

For an N-dimensional real chart, the derivative rank is N-r where r is the chart's intersection with the kernel. Bounded real functionals on its finite-dimensional range give a submersion to R^(N-r). The zero set of those projected equations is a containing manifold for exact matches, which is all the statement claims. It does not declare the nonlinear full-data zero set itself a manifold.

When r=0, compactness of the finite-dimensional unit sphere gives a positive smallest singular value; the quadratic remainder produces the local isolation estimate. Finite charts avoiding the finite kernel can be chosen in every dimension. If m_j=2 or 3 the full real kernel is zero, so all the stated finite-chart conclusions follow. These are conditional statements at a hypothetical actual pair, not manufactured examples of such pairs.

## Hostile tests and obligations for any extension

- Original-obstacle interior resonances do not invalidate the variational exterior inverse; no first-kind density inverse is assumed.
- The rough eigenspace is on Omega_j, a true fluid domain with whole zero boundary, not on a smooth artificial enclosure containing wall sources.
- Hidden pockets remain inside the restriction geometry; their two fields need not agree.
- Full Cauchy and source terms at old physical walls remain; h q is the genuine shape derivative loading with fixed normal orientation.
- The original total field is never declared outgoing. Its incident term is exactly what supplies two additional independent directions.
- Infinite rank and finite kernel do not imply a uniform coercive lower bound on an infinite-dimensional control space or a closed range. The proof uses finite-dimensional singular values only.
- Any future H5 control completion must justify a bounded derivative map, weak-limit passage for bounded controls, and a uniform joint sphere/shape remainder. H5 regularity alone does not give C-infinity obstacle boundaries; actual controls used for original-admissible perturbed geometries must remain smooth, even if bounded or completed in H5 for analysis.

## Reproducibility and terminal scope

The review is analytic. No numerical experiment, statistical consensus, prior accepted verdict, or hidden formal axiom is a premise. The actual native theorem search for the new dimension claim returned no applicable theorem and is saved as R1_SEARCH_RAW.json. Reproduce by matching the frozen hashes, checking every defect boundary case, the weak H_0^1 cutoff, the fixed-domain inverse and Banach Taylor estimate, then the three independent subspaces in the 2r+2 count.

Recommendation: the exact scoped statement and proof may proceed to the separate independent verification gate. Original status remains UNRESOLVED.

Terminal verdict: CHECKPOINT
