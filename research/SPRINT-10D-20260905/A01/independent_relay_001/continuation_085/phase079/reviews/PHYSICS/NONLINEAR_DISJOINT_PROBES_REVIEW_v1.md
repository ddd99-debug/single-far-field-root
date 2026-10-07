# Nonlinear disjoint-probe budget: independent physics review

RH_MODE=RETHLAS_ONLY. NONAUTHOR PHYSICS REVIEWER. HISTORY_AWARE. Required gpt-6-astra/ultra; effective backend identity UNVERIFIED. No verifier service, child agent, Git, Goal, configuration, or canonical-state action.

## Exact reviewed object and exposure

Read in full: `phase_079/tasks/R3/FOLLOWTHROUGH_NONLINEAR_DISJOINT_PROBES.md`, SHA-256 `f93f1b660dde786fa0fb927d7e5558b0a26e8aa8916cd843851a16781c4f3f8f`. This file contains the complete selected statement, both insertion patterns, the proof, the finite-probe nonrepair corollary, and its stated limits.

The exact carrying proofs already read in full and independently reconstructed in this review context are R1 PROOF_v1.md, SHA-256 `914b4f558fa1ce75cf6461e1aa02917a22c657fee6702a815694e1e775a18140`, and staged C084_PROOF.md, SHA-256 `370428f00c154a295a1dec410c5f60f766768982c1e081c28d5fff967daae93b`, particularly complete Part II and complete B4/fixed-domain foundations. Their actual proofs, not their verdicts, support the background geometry and PDE facts. No R4 follow-through proof was read or used; the lead's report of author agreement is not an argument in this review.

## Assessment

No unsupported mathematical implication was found within the selected nonlinear capacity theorem or its fixed-envelope finite-probe corollary. Both cumulative and separate insertion arguments are supported. No substantive repair is requested before the separate independent verification gate.

This is a stronger scope than an O(radius) control-cost obstruction: it allows arbitrary finite nonlinear common-material changes inside a fixed safe envelope. It still does not prove original uniqueness or construct a first equal-data pair. It does not exclude common repairs extending outside that envelope, nor changes of the active A_j.

## 1. Safe envelope and genuine comparison domains

The initial reduced pair supplies connected E_0=R3 minus (K union closure C_0) and connected individual G_(j,0). Positive separation permits a complete tubular collar of every C_0 boundary component disjoint from K. For a sufficiently small positive delta, an increasing normal-coordinate map f with f(0)=delta and f(r)=r outside the collar exists: a small multiple of a fixed cutoff added to r keeps f' positive. It sends the material-side interval r<0 to r<delta and therefore sends C_0 to an outward enlargement containing closure C_0 in its interior. The ambient map is the identity near K.

Consequently the images of the original open domains are exactly E^delta and G_j^delta. Their connectedness is proved by a diffeomorphism of the actual baseline domains, not assumed from the word envelope. Multiple components or nontrivial topology cause no problem at sufficiently small collar width. The empty-C_0 case works with the empty envelope and identity map.

All finitely many closed probe balls have positive clearance from K, the closed envelope, and one another. Removing them successively preserves path connectedness in either E^delta or G_j^delta: a slightly larger full spherical collar remains inside the current open set, and an intersecting path can be detoured along that sphere. One may begin with a polygonal path in the open set, avoiding any concern about infinitely many repeated crossings. Thus Q and T_j are connected and contain the far exterior.

Because every actual C_n lies inside the envelope and each inserted probe belongs to the same finite collection, T_j lies inside every actual j-th exterior, while Q lies inside every actual common exterior. Q is connected and unbounded, so it belongs to the unbounded common component of each stage. Rellich plus continuation therefore gives equality of the two stage-n physical fields on Q. This uses only equality within each stage. The data may vary arbitrarily between stages, as the statement allows.

There is a fixed neighborhood of K containing no envelope or probe material. Every boundary point of K has complement-of-K points approaching it in that neighborhood, and those points lie in Q. This justifies the exact boundary access used later. Connectedness of individual G_j^delta alone would not give that access to pairwise equality; connectedness of the safe common E^delta is separately established and is essential.

## 2. A single fixed rough eigenspace contains every stage

For fixed j, Omega_j=int K intersect (R3 minus closure A_j) is unchanged with n. It is a true subset of the j-th fluid near K for every configuration; no new common material or probe meets it. At least one Omega_j is nonempty by the strict open material difference between the fixed regular-open A_1 and A_2.

At any boundary point of Omega_j on its own A_j wall, the actual stage-n total field has its genuine whole zero trace. At a remaining point on boundary K inside the j-th fluid, the point must be on the other active wall. If it were outside both active closures, an open common-fluid neighborhood would put it either in an interior hidden pocket or outside K, contradicting boundary membership. If it were inside the other active material, it would lie in int K. The Q sequence then transfers the other field's zero physical trace to the j-th field, which is smooth through that point in its own actual exterior.

This proves zero value on the whole rough boundary of Omega_j for each individual field. It does not impose zero values on internal walls of the other obstacle that lie inside the j-th fluid; those are interior points of Omega_j when applicable. Hidden common-fluid components retain their individual stage fields, without an equality assumption there.

Zero extension is only through the field's own fixed active zero walls. Local smooth physical-wall regularity gives a Lipschitz extension near K. The distance cutoff argument then gives H_0^1(Omega_j) without requiring finite perimeter, smoothness, a trace theorem, or an integration formula on the rough boundary. The restriction is homogeneous inside its actual fluid, so it satisfies the weak Dirichlet eigen-equation.

The surface sources of the physical zero extension remain present; the argument never declares that zero extension globally homogeneous. Its role is only to prove the first-order boundary-distance estimate. Finite-dimensionality of the rough-domain eigenspace follows from the compact cube embedding of H_0^1 and the eigenvalue energy identity. The complex dimension of its complexification is its real dimension m_j, as used in the count.

The real and imaginary directions supplied by the baseline total field are independent because the incident traveling plane and its conjugate cannot be proportional modulo O(1/r). Thus m_j>=2 for any nonempty defect; the floor(m_j/2) used in the corollary is at least one. This conclusion does not require nonempty common material C_0.

## 3. Exact ball nonresonance, with the right field on both sides

The radius condition ka<pi is sufficient for the full Dirichlet uniqueness statement inside a ball. The proof's radial identity is correct: for w(r,theta)=r v(z+r theta),

    integral_0^a r^2|partial_r v|^2 dr
       = integral_0^a |partial_r w|^2 dr - [|w|^2/r]_0^a.

For compactly supported smooth v, the endpoint term vanishes, w(0)=w(a)=0, and the one-dimensional interval Poincare inequality gives pi^2/a^2. Integrating in angle and keeping nonnegative angular derivatives proves the ball inequality. Density extends it to H_0^1. For the smooth field V with whole zero sphere trace, Green's identity and strict ka<pi force V=0 in the ball.

The hypothesis that V already solves homogeneous Helmholtz in a neighborhood of the closed ball is then used to extend that zero to an outside annulus by analyticity. This is not an outgoing uniqueness assertion, and V need not have a specified radiation condition. It is a local homogeneous-field argument applied to a complete ball with its complete zero boundary.

The resonant-endpoint test in the candidate is correct: at ka=pi, sin(k|x-z|)/|x-z|, with the removable center value k, is a nonzero smooth homogeneous field with zero sphere trace. Thus the strict radius condition cannot be omitted from this proof. This diagnostic is not a physical counterpair.

## 4. Cumulative pattern: the earlier-field continuation is legitimate

Take a complex linear relation among all stage restrictions and their conjugates. Every summand is a homogeneous field on the same connected safe T_j, which contains the nonempty open Omega_j and every full outside probe collar. Therefore the relation continues on T_j.

Choose the largest inserted index n with a nonzero coefficient pair. All remaining nonzero fields have indices l<n, so their configurations contain only earlier probe balls. Every earlier physical field is already defined and homogeneous on an open neighborhood of the entire closed P_n: its active material lies in K, its common material lies in the distant envelope, and its earlier probe closures are disjoint from P_n. A finite sum of these earlier fields and their conjugates is therefore a legitimate homogeneous V_n through P_n.

On the entire outside annulus, the continued relation identifies this V_n with

    F_n=alpha_n U_(j,n)+beta_n conjugate(U_(j,n)).

The current physical field has zero Dirichlet value on the entire sound-soft probe boundary, and so does its conjugate. Passing to the sphere from the outside gives zero trace for V_n on the whole sphere. Interior nonresonance then makes V_n zero inside and, because V_n already solves across the boundary, on the outside annulus too. Thus F_n vanishes on a genuine open part of the actual stage-n exterior.

This does not extend U_(j,n) freely through its own solid. It constructs only the necessary extension of the specified combination F_n by an explicitly defined earlier-field sum. No normal trace is fabricated or glued: equality on an open outside annulus identifies all derivatives there, and analyticity of the already existing V_n gives its outside zero after the interior argument.

The actual stage-n exterior is connected by hypothesis. Continuation gives F_n=0 throughout that true exterior. Its asymptotic form is alpha_n p+beta_n conjugate p+O(1/r). Taking x=c d+R e, e perpendicular to d, and sending R to infinity gives alpha_n exp(ikc)+beta_n exp(-ikc)=0 for every real c. The two sample phases c=0 and c=pi/(2k) force both coefficients zero. This contradicts their selection. Repeating eliminates every inserted stage; the same plane argument eliminates the baseline pair.

The current total field is never treated as outgoing. Only its scattered remainder is O(1/r), which is all the phase argument requires. The proof does not assume identical far fields across different stages.

## 5. Separate pattern and dimension conclusion

For the separate pattern, every stage other than n has either no probe or its own disjoint probe. Its field is therefore genuinely homogeneous through closed P_n. The same argument uses the sum of all other fields instead of earlier ones, removes any selected nonzero inserted coefficient pair, and finally removes the baseline pair.

Pairwise disjoint closed balls are necessary for this domain argument. Merely distinct centers or partially overlapping probes would not guarantee that the other actual fields exist through closed P_n. The frozen statement has the required stronger hypothesis.

Both patterns therefore give 2(N+1) complex-linearly independent vectors in the single m_j-dimensional complex eigenspace. The bound 2(N+1)<=m_j follows for each nonempty Omega_j separately, and hence with the minimum multiplicity if both are available. No control derivative, shape chart, quantitative cost bound, or finite-mode truncation enters this nonlinear count.

## 6. Fixed finite-probe nonrepair corollary

Let M=floor(m_j/2). A nonempty open subset of E^delta contains M pairwise closure-disjoint balls of sufficiently small positive radii with ka_l<pi. The corollary concerns any prescribed collection meeting these conditions, not a limiting or sampled construction.

If every one of these M balls admitted some exact matched pair with a legal common configuration C'_l confined to the same envelope, finite choice would give M separate insertion stages together with the original baseline. Their different repaired common obstacles and their different far fields across l are explicitly permitted. The separate-pattern bound would give 2(M+1)<=m_j, contradicting M=floor(m_j/2).

Hence at least one of the prescribed finite balls has no admissible exact common-material repair anywhere inside that fixed envelope. This is a quantifier-correct nonlinear conclusion: the unsuccessful index can depend on the baseline and chosen balls and need not be found constructively by the dimension proof. No norm or size restriction on the allowed envelope-contained repairs is introduced.

The corollary does not identify a finite exceptional set of all centers or all radii. Overlapping probe choices cannot be combined under the present proof. It also does not assert that a failed repair remains failed if the common material is allowed outside the envelope or if the active A_j can move.

## Scope, repair history, and first open arrow

No mathematical repair is requested. The candidate already preserves the essential conditions: safe common-exterior connectivity, fixed active geometry, complete physical probe walls, strict nonresonance, and physically defined other-field extensions. The original R1/R2/lead reviews and their rejected stronger inferences remain preserved.

The first open original arrow is exclusion or exact realization of an original one-active equal-data pair with its arbitrary retained background. Finite nonlinear probe capacity and existence of a finite test admitting no envelope-contained common repair do not exclude the unchanged baseline. The original problem imposes no robustness under these background tests.

## Evidence and reproducibility

This review is entirely analytic. Recompute the frozen hash; verify the collar diffeomorphism and connected Q/T_j; check each rough-boundary case; write a putative complex relation; eliminate a unique nonresonant sphere using only actual other fields; then check the plane phases and finite-choice corollary. Native theorem search was executed for the nonlinear capacity claim; its returned phaseless/operator and elasticity items do not establish this theorem and none was imported. The actual output is retained as NONLINEAR_DISJOINT_PROBES_SEARCH_RAW.json and in native memory.

Recommendation: the exact complete scoped theorem and its necessary full carrying proofs are suitable for the separate independent verification gate. This recommendation is not a verifier-service result or a promotion of original uniqueness.

Terminal verdict: CHECKPOINT
