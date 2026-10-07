# Author B bounded return: K40 equatorial exclusion candidate

A standalone candidate proof now gives Re U_R(x)<0 throughout the
punctured equatorial disk 0<k|x|<40, d·x=0, for the fixed actual
coefficient-one sphere field. This would exclude every enclosing inner
common zero wall in the task, including nonspherical/nonstarshaped ones.
It is a SOURCE_SPECIFIC_DECISION candidate, not a general CB/SC result.

The mechanism is source-specific: all high even orders have negative
real contribution on the equator, so the finite sum through l=40 is an
upper bound for the complete field. That upper bound is negative by
three complementary exact arguments:

- (0,1/10]: a dominant l=40 inequality for t^41 S40=t^40 V, with an
  exact upper endpoint below -10^59.
- [1/10,3999/100]: 1,221 outward-rational interval cells, using a
  proved ODE derivative bound on each whole cell, not sampling.
- [3999/100,40): V'>684/1000 and V(40)=0 exactly.

`STATEMENT.md` and `PROOF.md` are the precise objects. `code/` contains
the complete arithmetic/certificate and coverage-check programs.
`raw/equator_certificate_v3.jsonl` is the fresh carrying execution.
`DEPENDENCY_SCOPE.md` gives source and historical scope; the attempts
file records the failed ratio/spectral implications and midpoint repair.

The root's odd-width midpoint observation was repaired with
h=max(c-lo,hi-c). Initial V1 and V2 sources/outputs remain preserved.
`evidence/REPAIR_DIFF.json` binds the exact edits and affected outputs.
V3 output does not inherit any earlier acceptance. Every mathematical
JSONL log has byte-exact text alias(es) with a path/hash/concatenation
manifest under `archive_text/`, including preserved prior runs.

The proof is mathematical reasoning plus exact computation, not merely
a program-pass claim. Both endpoint inequalities, infinite-mode tail
sign, convergence, Cauchy normalization, ODE majorant, rounding and ray
implication are included. No source substitution or physical extension
through the old solid is made.

Actual role state: no nested agents, additional model calls, verifier,
formalization, background computations, or in-flight owned requests.
Requested model gpt-6-astra, effort ultra; backend UNKNOWN.
RH_MODE=RETHLAS_ONLY. Existing T003 memory was appended, not initialized.

First open arrow: independent nonauthor reconstruction of this exact
frozen statement/proof/code/certificate. Acceptance and root adjudication
remain outside author authority. All author-owned computations finished.
