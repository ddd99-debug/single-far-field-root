# Sources, read scope, and authorization

Worker stage11a; execution_backend: PHAROS; 2026-10-21.

## Accepted mathematical inputs actually used

* **daf802c55518691c** — fetched natively with proof in this round.
  Read the complete statement and complete proof, in overlapping
  bounded portions after the initial combined return was truncated.
  Used the actual incoming total-conormal/reproduction formulas,
  two-ball estimates, fixed \(W,D_k,M_k\), all-angle regularization
  rates, center-phase multipliers, integrated Bessel weights, and
  the complete fixed-wall frequency-continuity proof. Its underlying
  combined-potential difference estimates are used to obtain the
  local Lipschitz bounds explicitly explained in PROOF.md §1.
* **2abf707933a28273** — fetched natively with proof in this round.
  Read the complete statement and proof §§1–8. Used the normalized
  two-obstacle factorization, unitarity, injectivity/dense range of
  \(T_k\), smoothing and distributional extension, and
  \(Q_k=I+\) compact self-adjoint. The later source addenda were not
  reread in full in this round; no new theorem from those addenda is
  imported beyond the accepted statements and the daf802 proof.
* **80586ba8c9e84cbe** — complete statement obtained through native
  fact_search and read as a same-pair scope constraint. Its proof
  was not reread. It is not a premise in the new matrix derivation.
  Its conditional affine source and full time-reversal correction
  prevent interpreting this attempt as an atomic rank-one claim.

Native fact_search was used before the new subgoal. The relevant
regularization hit was the already accepted daf802 fact; unrelated
hits were not used. Native gm_search checked the current spectral
and regularization context and the daf802 verification summary.
The latter was used only as status awareness, not as a proof source.

## Steering and advice read

Read TASK.md and the current PROBLEM.md, expert_guidance/GUIDANCE.md,
materials/parallel-expansion-20261021/START_HERE.md,
materials/history-preservation-20261021/README.zh-CN.md and
USER_CONTEXT.md. Read the launch and Rethlas-history START_HERE
documents required by GUIDANCE. Their older staffing provisions
are superseded as specified by the current guidance; this worker
does not start actors.

Read the entire control/launch-20261021/
NEGATIVE_SPECTRAL_PROJECTION_INTERFACE.md. It is sub59 advice,
not an accepted premise. PROOF.md §10 audits its (2)–(10)
independently. In particular its proposed physical crossing
formula (8) remains unproved in this candidate.

No pending source-frame P file or another worker's private memory
was read. No P claim is a premise. The source-frame issue is
mentioned only conditionally and its pending gate belongs to main.
The earlier local NONLOCAL_SOURCE_SCHUR round was recalled through
this worker's own local-memory tail, without restarting that route.

The R019 historical certificate is retained at the scope stated
in the history packet and TASK. The full R019 manuscript and its
original review chain were not reread or re-reviewed here, and
no new correctness judgment about them is made. Their same-source
mechanism is not contradicted or silently removed.

## Skills and mathematical method

Read query-memory, obtain-immediate-conclusions, direct-proving,
propose-subgoal-decomposition-plans, and construct-counterexamples
skill instructions. Applied memory recall and the first two direct
approaches recorded in plan finding 04a1a22d8325c8cf. The logical
stress test was restricted by TASK to exact same-operator formulas;
no abstract counterexample sequence or new physical construction
was made. No counterexample to the leakage statement was found.
The plan skill supplied organizational guidance only; no additional
mathematical branch or delegated worker was created.

All finite-rank identities are derived directly. No new external
paper, literature theorem, or black-box perturbation result is
used. Liaw–Treil is mentioned only in the supplied advice; its
paper was not read or cited as a premise here. No Davis–Kahan,
LP14, ACH19 or phase-count conclusion is imported. The new
external_refs list is empty.

## Execution and gate boundaries

TASK expressly withholds fact_submit authorization and reserves
the active gate for main. There were no fact_submit calls, new
facts, subagents, mathematical computations, radius/mode/donor
searches, physical counterpairs, or external messages.

File reads/writes used the workspace shell tools. Mathematical
reasoning was written by hand; JavaScript text transformations
only assembled tool calls and repaired Markdown math delimiters.
There was no pharos compute job and no bare mathematical script.
A read-only attempt to query the installed version with
pharos --version returned exit code 2 and the CLI usage error
"the following arguments are required: cmd"; it returned no version.
The installed version is therefore not asserted or guessed.
Execution_backend is PHAROS, and the actual native gm/fact calls
and the recorded CLI response are the execution evidence.

Only this worker's result directory, local memory, and its required
project worker_report directory are written, besides native GM
publication. ROUTES, GUIDANCE, Goal, the fact graph, historical
objects, other workers' data and external applications are unchanged.

The full result remains AUTHOR_UNVERIFIED. A later independent
native gate, if main selects one, would be needed before any new
claim is used as an accepted predecessor.
