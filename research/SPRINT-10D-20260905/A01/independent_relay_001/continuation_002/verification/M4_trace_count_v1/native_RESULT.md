# Verification result

Terminal verdict: PROVED

Native verification verdict: correct

Run_id: 20260908T131601Z_c0fd589f1c5b

RH_MODE: AUDIT_RH

Allowed history: the user-supplied standalone statement and proof, local verifier instructions and the three required skills. Earlier author results, controller reports, chat summaries and unrelated retrieval results were not proof premises.

## Theorem and hypotheses

For the fixed real k>0, real d in S^2 and coefficient-one incident plane wave, let F be a nonempty equal-full-complex-far-field family of distinct bounded open sound-soft obstacles with smooth one-sided boundaries and connected individual exteriors. Disconnected obstacles and boundaries, and the empty obstacle when admitted, are allowed. If the actual continuous zero extensions W_D have finite complex span dimension n, then n>=1 and |F|<=3^(n-1). The affine-cover refinement in the supplied statement is included in this verification.

The function space is pointwise continuous H^1_loc, with no global H^1 requirement.

## Verification and dependencies

Every item was checked in textual order. AUDIT_DETAILS.json contains 17 sequential records with the small deductions, assumption use, exact normal conventions and edge cases.

1. Distributional zero-Cauchy-data gluing, the harmonic lift exp(kt), and connected-exterior continuation prove the local Cauchy lemma and local nonvanishing of normal derivatives.
2. Connected exteriors and regular openness give a separating boundary patch for distinct obstacles.
3. A finite basis forces every candidate boundary into the finite basis-boundary union: otherwise the zero extension would be analytic across an obstacle patch and vanish on an exterior open set.
4. The finite-frontier argument extracts a regular coincident sheet from any prescribed covered smooth open patch. It needs no tame-intersection or finite-cell assumption.
5. Physical traces satisfy Jw=0 and J p_+ p_-=0 pointwise, using the same oriented normal on both sides.
6. Rellich and the unit incident coefficient put physical coefficient vectors in sum a_i=1, of affine dimension n-1.
7. The induction for arbitrary families of split affine products covers their common zero set with at most 3^(n-1) affine subspaces, each satisfying every constraint identically.
8. On a piece with two physical endpoints, the coefficient-line identities give A w_E=0 and A^2 B=0 on a patch with A nonzero. Thus both Cauchy traces of U_E vanish, contradicting its incident asymptotic. The intermediate line is not assumed physical.
9. Distinct regular-open obstacles force D minus closure(E), or the reverse, to contain a nonempty open set. Unique continuation then gives injectivity of zero extensions. This justifies the final obstacle count.

The radial-incidence auxiliary example was checked exactly: F'(a)=-1/a, F'(b)=1/b, and the outer cubic trace product is t(1-t)/b^3. Its incidence change is explicitly auxiliary. The 3^m grid proves sharpness only for the unrestricted algebra lemma.

Two independent bounded helpers were explicitly configured as gpt-6-astra / ultra. Their local geometry and algebra reconstructions agreed with the independently checked deductions. Agreement was not used as a substitute for proof.

## Reference audit

The standard local regularity inputs were checked against [Leon Simon's PDE lectures](https://math.stanford.edu/~lms/lecs-on-pde.pdf). Outgoing expansion and Rellich agree with [Colton, equation (2-7) and Theorem 3.1](https://library.slmath.org/books/Book47/files/colton.pdf), applied first outside a ball.

The Stefanov–Uhlmann note was searched by the native arXiv theorem tool first. All three returned results were unrelated and were rejected as matches. Web fallback identified the [author manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf). Its local theorem assumes enclosing obstacles whose shell volume is less than omega_N*k^(-N). That theorem is prior-art context only, not a finite-span premise here.

## Errors, gaps and scope

Critical errors: none.

Gaps: none.

First unsupported or false line in this scoped proof: none.

Exactly one first open arrow toward the original target: original physical equal-data hypotheses => finite-dimensional span of the continuous physical zero extensions.

This result does not establish that arrow, global uniqueness, a distinct physical equal-data pair, either original alternative A/B, physical optimality, novelty, or final project-level nonauthor certification. No canonical claim status is promoted.

## Reproducibility and artifacts

Read the supplied statement and proof in prompt.md, then the sequential records in AUDIT_DETAILS.json, the native memory channels under ../../memory/20260908T131601Z_c0fd589f1c5b, and DEPENDENCY_GRAPH.mmd. Recompute the two coefficient-of-t expressions and the elementary radial derivative directly.

The proof is symbolic. No numerical certificate, runtime installation, external paid model call, Lean build, branch change, canonical-state edit, publication action or Goal change was performed. Existing runtime-managed prompt.md and log.md are preserved. CHECKSUMS.sha256 covers the immutable report artifacts and supplied prompt; the actively appended runtime log is excluded.

verification.json is written by the native write_verification_output tool after strict schema validation. STATE_DELTA.json describes this isolated report and proposes no canonical changes.

