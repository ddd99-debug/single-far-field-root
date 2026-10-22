# max2 round 34 — natural terminal report

Completed at 2026-10-13 04:25:36 UTC. This supersedes the explicitly nonterminal
checkpoint at worker_report/max2/20261013041804Z.md.

## Outcome

The one authorized whole native submission returned **accepted=false,
verdict=wrong**. There is **one critical error and zero listed gaps**.
**No fact_id was returned and no fact was written.** There is no owned
verifier call in flight. The max2/34 review allocation is released;
the main-owned control/SOLE_REVIEW_SLOT.json was not edited.

The error is an omitted hypothesis in the abstract monodromy statement.
Periodic coefficients give W(L)=M W(0)M^T, not a fixed point for every
solution. To conclude W(0)=M W(0)M^T one must also assume the solution
Y (or W itself) is periodic. The submitted proof Section 8 already uses
"actual periodic Y", but the statement did not impose that hypothesis
on its arbitrary amplitude.

The native counterexample is A''-A'=0, A(s)=1+i exp(s). Its coefficients
are real and constant, hence periodic for every L>0, but
Im(conjugate(A)A')=exp(s) and
W(s)=exp(s)[[0,1],[-1,0]]. Thus W(L)=exp(L)W(0)!=W(0).
This prevents acceptance of the complete statement as submitted.

The verifier's summary reports that the finite-boundary-order,
source-rank/current, sublevel, collar, curve, conditional-kernel,
orthogonal, and local-construction arguments check out. This is
feedback within a **wrong verdict**, not partial acceptance or a
fact-graph correctness source.

## Work completed

The complete frozen B2 theorem was reconstructed in one coherent body:
every physical phase has finite boundary order; all original wall
points have real-rank-two tangential source jets; the first mixed
homogeneous current polynomial is explicit; compactness and the
elementary divided-difference estimate supply field-dependent
whole-wall bounds; current is carried into the actual fluid collar;
all mixed curve coefficients and forcing are retained; the source
filtration has an explicitly conditional periodic-kernel consumer;
the old orthogonal whole-loop calculation retains the later actual
physical phase.

The full Appendix A weighted frequency proof was scrutinized and
carried internally, including the moving-center comparisons, positive
Rellich boundary sign, dyadic product, and harmonic lift. The broader
wall lemma was not falsely cited as the statement of f240adcc527d81d1.
The complete C055 local construction and both source distributions
were reproduced after reading its original Sections 7-11. It remains
a local diagnostic, not a bounded physical pair or new construction search.

Accepted predecessors used: edce6d1507222d53 for actual smoothness and
complete compact-source representation, and e134fee5ad2d6fa8 for its exact
orthogonal/nowhere-zero-twist two-phase statement. ccec61f8b1a236b2
overlap was acknowledged. Full actual reading levels and author/R2
exposure are recorded in SOURCE_LEDGER.md. No blind-review claim,
new external black-box premise, descendant, or mathematical computation
was used.

## Exact repair, saved but not submitted

The sole statement edit is now in
REPAIRED_STATEMENT_NOT_SUBMITTED.md and the complete
REPAIRED_PAYLOAD_NOT_SUBMITTED.json:

"If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve."

The proof, predecessors and external_refs are unchanged. The repaired
full package has NOT been submitted or verified. Original submitted
files remain frozen. Preparing the explicit verifier-requested
correction was a repair of this body, not postterminal extra research.

## Evidence and exact bindings

All files below are under
stages/20261013T030350Z/results/max2/round34/.

- Original whole proof-attempt: **5135aacd7f60973e**; exact full
  statement/proof evidence read back through gm_get.
- Automatic native verification finding: **18fe699139303c1b**;
  verdict wrong, fact_id null, one critical error, gaps empty,
  write_error null in the recorded finding.
- Complete repaired, unsubmitted proof-attempt: **8a99b5608d9aa921**;
  exact full corrected evidence read back through gm_get.
- Pending-state finding **c43f65eb438d70a8** is superseded by this
  natural terminal report and the terminal release record.

Frozen submitted payload SHA256:
dd4fbde3d1a1f9ea6a631b997a5e1f457ae9701175421a30db4cda40ad7f77e1.
STATEMENT.md SHA256:
5b214e7049c4ac069cc40c81011a0f408db126b10b9c659738525f93d28afad8.
PROOF.md SHA256:
ae962f7cdd67a96403aa4ec4d577b01d11a10abbe373fe174a90b29269d4391b.
Repaired full payload SHA256:
47050fd26e4d797e2c5b6d1ee0e1f48eef43d47adc52bbac5f9adf261444278c.

NATIVE_TERMINAL.json preserves the actual returned native response.
NATIVE_VERIFICATION.json equals the verdict document from this own
verifier run. Their summary, critical_errors, gaps, verdict and hints
were compared exactly. The native response has no write_error field;
the global-memory verification records write_error=null. This was a
rejection, not an accepted-but-write-failed outcome. No accepted-node
graph binding can be supplied because there is no new fact.

The WHOLE verifier log was copied byte-for-byte to VERIFY_LOG_WHOLE.md:
417287 bytes, SHA256
f0ceafbd2f2f06527c979c12d2cafd2259549ea73d129dc0c1fee2420dead6d8.
Both entire submitted canonical S and P occur in that complete log.
Original log:
verifier/runs/20261013T041356Z_551179f75956/log.md.
Only its heading and final verdict were read for this binding;
preserving all log bytes is not represented as reading every internal
verifier trace.

FINAL_BINDINGS.json records these comparisons, both unchanged
predecessor graph hashes, and immutable artifact hashes. Native
input S/P fields equal their known graph fields after removing exactly
one graph-separator LF. The submitted canonical S/P remove only
two trailing characters from STATEMENT.md and one from PROOF.md;
no internal trimming occurred. The original full GM evidence equals
the canonical S/P assembly exactly.

## Route assessment and next step

**Route worth continuing: yes**, for a later authorized whole review
of this precise corrected package. The native rejection identifies
a bounded missing hypothesis, now explicitly repaired without changing
the carrying proof. No native acceptance is inferred until a new review
actually accepts it.

As a route to general uniqueness the status remains uncertain/open:
the original pair has not been shown to force complete source-rank or
current collapse at any wall point, or to imply a total periodic-kernel
dimension at most one. No source-budget upper inequality or actual
boundary-control-kernel phase locking was proved.

Recommended next action: the main agent reads this natural report and
the exact corrected monodromy paragraph, then decides whether to
authorize another whole-payload native review. TASK.md permits only one
call in this round and explicitly forbids retry/secondcall without
a later main decision; the allocation is exhausted. No automatic round
35, next stage, new submission, or further research is started.

Calls: **1**. Retries: **0**. New facts: **0**. Descendants: **0**.
Mathematical computation calls: **0**. General N/X/CB/SC: **OPEN**.
The root-owned review slot is released by this terminal report; no
control file was modified.

