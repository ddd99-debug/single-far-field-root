# C157 independent verification

Terminal verdict: **CERTIFIED_NUMERIC**

Verification JSON verdict: `correct`.

## Theorem and hypotheses

For the exact quartic K, every rho in [19/25,77/100] and k in [16,65/4],
the original coefficient-one plane wave in direction e1 satisfies
Re U_(rho K)(r_*e2;k,e1)>701/1000. The closed endpoints and all resonances
are included. The retained smaller box also satisfies its 469/1000 margin.

## Dependencies and proof

The attributed physical foundation gives existence, all-mode uniqueness,
scaling and trace/far-field equivalence. The primary Spence et al. source
matches the applied multiplier/coercivity definitions and assumptions.
Exact quartic charts, source separation, one-coordinate complex analysis,
Chebyshev interpolation, exponential tails and arithmetic allowances pay
continuous physical H1 boundary errors for the exact finite-source field.
The exterior multiplier estimate and both Green terms pay its entire
physical error. The whole-rectangle point certificate then gives the
strict response margin. See SEQUENTIAL_REVIEW.md (30 items,124 checks),
reference_review.json and DEPENDENCY_GRAPH.mmd.

## Exact computation evidence

The independent full rational assembly is in independent_assembly.json.
Its margin is approximately0.7015273436984076, strictly above0.701.
The displayed weaker G,T bounds alone give the exact lower bound0.7015175.
The separately reconstructed anchor subbox margin is approximately0.4699123899548974.
All131 frozen manifest entries match, as do60 separately checked
certificate dependency hashes. Hash identity is not the mathematical argument.

Six exact audit/analytic/Lebesgue scripts were rerun in scratch and their
JSON fields match. Exact interval reconstruction of the anchor point and
the geometric constants is in independent_constants.json. Its anchor
interval is contained in the supplied anchor certificate.

All8192 point nodes were reevaluated; saved DCT coefficients match exactly.
The first full18432-node frequency stripe was reevaluated; its largest
batch difference is below7e-15. All192 frequency and384 anchor stripe
records and their coverage were checked. The other surface nodes were
not independently reevaluated. These sample/replay comparisons are
cross-checks; the rigorous bound uses the continuous and arithmetic proofs.
Owned process IDs and completion events are in replay_events.jsonl,
point_stripe_replay.jsonl and independent_constants.json.

## Arithmetic and scope limitations

Acceptance retains the submitted numerical premises: binary64 round-to-nearest
basic arithmetic and correctly rounded square root, gradual underflow,
no overflow, and classical real dot products with arbitrary association.
The proofs include additive underflow and allow fused operations in the
dot-product bounds. Runtime identity is not a formal binary or hardware proof.
No model helpers, formalization, root-state modification or unrelated
parameter search occurred. Superseded audits and failed partial runs were
reviewed as history, not accepted as active certificate dependencies.

Required arXiv retrieval was attempted and blocked by connector policy.
Fallback web search located primary copies; direct PDF retrieval timed out.
The supplied, manifest-bound primary PDF/text supplied the exact statements.
Memory/output connector approval was unavailable; the repository's local
memory_init, memory_append, validate_verification_output and
write_verification_output implementations performed persistence in this workspace.

## First unsupported implication

None within the stated local theorem under the declared arithmetic premises.
The broader CB/homothetic-family problem and root adjudication remain outside
this audit's conclusion.

## Reproduction

Run review_c157.py with the verification virtualenv to check the frozen
manifest. Run replay_c157.py with that virtualenv; it launches the designated
bundled numerical Python on scratch copies and records every owned child PID.
Run point_and_stripe_c157.py and independent_constants_c157.py using the
bundled numerical Python with OPENBLAS_NUM_THREADS=1 and
PYTHONDONTWRITEBYTECODE=1. They write only review-owned outputs.
No frozen inputs are rewritten. The complete original surface reproduction
requires the reviewed original drivers and their declared historical metadata
paths; this audit instead independently reconstructed their exact assembly.
The verification.json is schema-validated and written using the required local
write_verification_output function. CHECKSUMS.sha256 binds the static audit files.
