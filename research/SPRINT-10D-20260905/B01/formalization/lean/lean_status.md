# Exponential-polynomial kernel

FORMALIZATION_CLASS=KERNEL_ONLY. Status: COMPLETE for the selected kernel.
The full protected target
`RHKernel.exponentialPolynomial_not_eqOn_zero` now passes the serialized Lean
file check (proof-check-04.log, exit 0), including the neighborhood-to-entire
transition. The clean final target build and exact type/transitive axiom audit
also passed. Both mandatory independent reviews are satisfactory, with their
full reports read and reconciled. No theorem contains an admitted proof.

Scope: equation (2) in frozen C2_multipoles_v1/proof.md,
lem:exponential_algebraic_germs, including local-to-entire continuation.
The source-facing blueprint is blueprint/src/kernel.tex. It follows the source
ray proof and explicitly includes m=0, k of either sign, arbitrary complex
polynomials, and an arbitrary nonempty open subset of the complex plane.

Outside scope: the local inverse and algebraic-extension steps producing the
polynomial relation, surface geometry, and physical scattering. The first
external interface is production of equation (2) after local inversion.
Neither terminal obstacle alternative is resolved.

Source provenance: read TERMINAL_ORIGINAL.md, statement.md, proof.md,
request.json, verification.json and all 964 lines of verifier-native-log.md
from the supplied frozen directory. The actual verifier verdict is correct,
with no reported errors or gaps; this is informal verification, not Lean evidence.
The immutable reference library has no manifest; bibliography plus exact
structural dcref anchors are used, without fabricated source-popup registrations.

Model metadata: native lead meta.json reports gpt-6-astra, effort max,
subscription authentication. Provider-internal routing is not independently
observable. The mathematical-correctness and verification-integrity reviewers
ran sequentially, with at most one helper active. A separate honesty-reviewer is unavailable
within TASK_SCOPE.md's restriction to those two helper roles; its audit questions
will be included in their scopes, without claiming that role ran.

Pre-existing operational warning: workspace predates Horizon version tracking.
No environment/configuration update is authorized. Initial LSP query found the
target absent in this fresh project. Two subsequent LSP initialization attempts
timed out (reported 30 seconds each); serialized Horizon file checks are the
fallback. Native declaration search works. Graph sync needs explicit --blueprint
and --lean paths with this installed CLI; --json is unsupported for sync.

Source-to-Lean mapping (all declarations in RHKernel.lean):

| Source passage | Lean declaration |
| --- | --- |
| Lower terms after division by exp(mT) tend to zero | `polynomial_mul_exp_neg_tendsto` |
| Nonzero polynomial on the ray cannot tend to zero | `polynomial_ray_not_tendsto_zero` |
| Contradiction assuming equation (2) holds for all complex z | `exponentialPolynomial_not_forall_eq_zero` |
| The entire left side vanishes globally if it vanishes locally | `exponentialPolynomial_eq_zero_of_eqOn` |
| Selected equation (2) kernel on a nonempty complex open set | `exponentialPolynomial_not_eqOn_zero` |

The ray is encoded as a = (I*k)^(-1) = -I/k. Nonzero k supplies a != 0.
The lower-term rate is the positive real difference m-j. The proof works for
m=0 by an empty lower-term sum. No bound on polynomial degrees is assumed.

Exact mathlib hypothesis mappings:

- `tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero`: exponent is the natural
  monomial degree cast to real, rate b is strictly positive, and the filter is
  real atTop. `Real.rpow_natCast` and continuity of the real-to-complex embedding
  give each complex monomial limit; polynomial induction combines finite sums.
- `Polynomial.tendsto_norm_atTop`: coefficient field is complex, polynomial
  degree is positive, and the ray's norm tends to atTop since its nonzero
  direction has positive norm. Degree at most zero is handled separately by
  `Polynomial.eq_C_of_degree_le_zero` and uniqueness of limits.
- `AnalyticOnNhd.eval_polynomial`, `AnalyticAt.mul`, `AnalyticAt.cexp`, and
  `Finset.analyticAt_fun_sum`: every polynomial and linear exponential factor
  is analytic over complex scalars at every complex point; the index set is
  the finite set of all elements of Fin (m+1).
- `AnalyticOnNhd.eq_of_eventuallyEq`: both functions are analytic on all of
  complex space, which is preconnected; nonemptiness supplies z0 in U, and
  openness supplies U in the neighborhood filter of z0. The source EqOn
  hypothesis gives the required eventual equality with the zero function.
- `tendsto_finsetSum`: a finite sum over Fin m, with rate m-j positive by
  j.isLt cast to the reals. The m=0 sum is empty.

Evidence directory:
`.archon-horizon/runs/0001/sessions/0002-horizon-c2-exponential-polynomial-kernel/`.

- `final-target-build.log`: `horizon check RHKernel --timeout 600 --json`,
  actual command `lake build RHKernel`, exit 0, newly built RHKernel artifact
  using the existing pinned dependency caches. The project .lake/build directory
  was absent before this build; no cold Mathlib rebuild is claimed.
- `final-types-axioms.log`: `horizon check --lean KernelAxioms.lean --timeout
  180 --json`, exit 0; exact types of all five declarations and their transitive
  axioms: only `propext`, `Classical.choice`, `Quot.sound`.
- `kernel-evidence.json`: checked Lean source hashes at commit 1cebc73, native
  lead metadata, and matching hashes for all nine frozen reference payloads
  registered by VERIFICATION_GATE.json.
- `proof-check-01.log` and `proof-check-03.log` retain the initial API-name
  and rewrite-direction failures; both were repaired. No broken proof remains.
  Check stderr sometimes reports an active resource slot while the final JSON
  records wait_seconds=0; the actual final outputs and exit codes are preserved.

Independent mathematical review: the full `mathematical-review.md` report is
satisfactory, with no blocker, major or minor defect. It confirms all explicit
hypotheses, m=0, either sign of k, the actual producer chain, and the full
neighborhood-to-entire transition. Its N1 boundary note is reconciled by the
KERNEL_ONLY scope above; N2 is discharged by the subsequent verification-integrity
review below. No source correction was requested. Its role descriptor fixes
gpt-6-astra / max; separate per-helper provider routing was not observable.

The five blueprint nodes carry checked Lean completion markers after the clean
build, axiom audit and mathematical review. A separate honesty-reviewer was
skipped under the two-role TASK_SCOPE restriction; the mathematical report
contains the explicit nonvacuity, hypothesis-deletion and producer-use audit.

Independent verification review: the full `verification-review.md` report is
satisfactory, with no blocker, major or minor defect. It confirms the clean
project target build, exact protected signature, every source hash and dependency
pin, all five graph attachments, and the substantive local producer chain.
It independently reran the existing `KernelAxioms.lean` audit against the current
compiled artifact from the Lean project directory: exit 0, identical exact types
and standard axiom sets, no source edit or rebuild. Evidence is in
`verification-review-types-axioms.log` and `verification-review-evidence.json`.
RHKernel.olean SHA-256 before and after that audit:
`2a81941b68256f1ca6ef3a8d097a0d60ef85235e54c8697f16cc759e7ff45791`.

All verification notes are reconciled without changing the proof: N1's timing
discrepancy remains documented in I-0002; N2's LSP returns are preserved verbatim
in `lsp-tool-results.json` as lead-copied live tool outputs, because the native
transcript omitted the original MCP events; N3 limits cleanliness to the project
target using pinned caches; N4 retains the kernel-only boundary; N5's initial
reviewer cwd failure was corrected and preserved in
`verification-review-cwd-attempt.log`. The reviewer also recorded that the
installed inbox CLI rejects the skill-documented --agent option. No uncorrected
Lean check failure remains, and no further build was requested.

Epistemic checkpoint: claim class `proved producer`. Frontier before/after:
the local equation (2) contradiction was unformalized; its entire-continuation
and ray-contradiction obligations are now proved. The principal theorem consumes
both producers; the intended next source consumer is the still-informal
algebraic-germ lemma. No work remains inside this selected target. The first
external interface remains construction of the local polynomial relation with
nonzero final coefficient via local inversion and algebraic-extension
transitivity. All five blueprint nodes are checked, and the native dependency
cone has no open or stale node. Provider-internal routing remains unverified.
