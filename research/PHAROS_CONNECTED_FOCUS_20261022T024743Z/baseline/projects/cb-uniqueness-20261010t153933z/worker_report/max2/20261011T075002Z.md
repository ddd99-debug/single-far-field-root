# max2 round8 — complete fifth-wall lemma accepted

Timestamp: 2026-10-11T07:50:02Z.
Project: cb-uniqueness-20261010t153933z.
Stage: 20261011T061631Z, unchanged existing Goal.
Execution backend: PHAROS. Controlled native round 8.

## Outcome and release to MAIN

The ENTIRE coherent round7 formal/local candidate is now accepted as
**fact_id 9186596065d1c965**, “Exact fifth-wall coupling and a conditional
obstruction to compact angular synthesis.” The first and only native
fact_submit call succeeded. The receipt has accepted=true, a nonempty
fact_id and no write_error. Native verdict: correct, critical_errors=[],
gaps=[], repair_hints="". Graph write, fact_get(with_proof=true), exact
content comparison, metadata comparison, and complete trace binding all
passed. No mathematical repair or resubmission was needed.

**MAIN: the sole native submission turn is RELEASED with this completed
report. No fact_submit is in flight.** No helper was launched. This worker
round ends naturally; no automatic next round, stage, or additional
analytic-majorant/forced-kernel probe is started. The current eight-hour
stage remains active under MAIN; this intermediate acceptance does not
pause or complete the general Goal.

General N/X/CB/SC remain **OPEN**. This is one verified intermediate lemma,
not a general uniqueness bridge, formalization, fresh nonauthor
reconstruction, or expert final review. The six baseline facts were not
changed.

## Mathematical work completed

The accepted fact contains all five assertions, with no elementary
subfacts split off:

1. The exact leading third-angle resonance and coefficients through
   degree n+3 for the formal circular Helmholtz problem.
2. The first direct fifth-wall contribution at degree n+4, with both wall
   values and no premature assignment of the degree n+3 coefficient B.
3. The complete degree n+6 equation for B, including explicit all-n
   background F_0, both angles, arbitrary complex leading phase mixtures,
   the sixth-wall zero contribution, seventh-wall terms, every zero
   Fourier denominator, the homogeneous B kernel and new C(theta)H_(n+6).
4. The n=3, b=3/80 diagnostic: for g_1=0 and g_2=epsilon cos(theta), the
   coefficients B_(+/-2) have the stated nonzero multiplier of
   A_(+/-1), so they cannot both vanish; +/-2 lie outside S_b.
5. The compact-space obstruction, CONDITIONAL on infinitely many
   compatible full formal jets with distinct least degrees for the
   fixed walls. Its actual-germ version additionally assumes smooth
   one-sided jets and all full-circle slices in one closed M on a
   uniform smaller fluid sector.

Neither the arithmetic spectrum nor finite recursion constructs the
infinite family in assertion 5. No normal convergence, physical germ
construction, general smooth-X propagation, or source realization is
claimed. RESTRICTION_TEST.md was not submitted or used as an unstated
premise.

The author audit explicitly checked the n=3 negative harmonic-index
convention as a polynomial product, both eta signs, both phase mixtures
including zeros of A, the all-n simplification for Z and F_0, degree
bookkeeping at n+5 and n+6, kernel retention, frequency coincidences, and
every hypothesis of the compact-space implication. The actual-germ
passage uses directional Taylor limits within fluid and finite
polynomial interpolation, not analytic continuation through material.

## Canonical preservation and submitted revision

Canonical round7 files remain byte-for-byte unchanged:

- STATEMENT.md:
  a045144e7c58b48ddab4cb95e011ecbb0057850377e692fbcb94d636546c7351.
- PROOF.md:
  f2779c4e5e4076657394b90336fa1984c55abc0a06247d6d7d3c528dfa4c2e5c.
- CANDIDATE_PAYLOAD.json:
  14e617db729f401cf45d486b66f5fd850fd27b5996ee0392637da216bb3032e0.

The separately named submitted versions remove obsolete status wrappers,
clarify notation and existing hypotheses, and expand existing proof
steps without changing theorem scope. The complete exact old/new revision
record and unified diffs are preserved.

TASK's suggested sixth-wall c_i conflict was not present in these actual
hashed files: both canonical statement and proof already use h_i for
the sixth-order wall coefficient. The submission retains h_i and
explicitly distinguishes it from resonance c_j. A real Fourier notation
collision was removed: g_hat_q now names Fourier coefficients of
g=g_2-g_1, so g_hat_1=epsilon/2 cannot be confused with the zero wall
function g_1. Signed frequency mu in {m,-m} is distinguished from the
positive leading frequency m. The background is factored algebraically
by A, rather than divided pointwise at possible zeros.

Submitted payload SHA256:
3208dafc06757ed8ff423cb7db4ebe1a864b0103c9d703bea58ab39f397d4c9c.

Submitted statement SHA256:
a4b7fb37b4be2dbd4c6872132fa9bf0494fa3fd0e0e69f9a80a396b21dc6558e.

Submitted proof SHA256:
84670b559bb99be8d40a0dd541cd95bff17130cfe5d2b16a579da3eecddb0a2b.

## Exact acceptance and runtime binding

Evidence directory:
stages/20261011T061631Z/results/max2/round8_verify/.

The full machine binding is ACCEPTANCE_BINDING_v1.json. It records:

- Actual verifier run: 20261011T074112Z_a4b7fb37b4be.
- Actual session: 01a129e8-a27c-7e60-81b5-c72c5a33774a.
- Actual native command uses gpt-6-astra, reasoning max; log reports
  OpenAI Codex v0.155.0. No model/configuration was changed.
- Actual run start: 2026-10-11T07:41:12.885166+00:00.
- Observed completed log mtime: 2026-10-11T07:47:23.306Z.
- Complete verifier log saved byte-for-byte, 48,884 bytes, SHA256
  779e0e6a74a875cefbb66938f5a14b655e1f7cceea95fc204c2f85991280ea26.
- Complete verdict JSON saved byte-for-byte, SHA256
  f66bf1e99b0f680f4d15e9f4d916ca3a47ca19fe8d0a20fd9e676f580765d074.
- Graph node copied byte-for-byte, SHA256
  fbce79929bf4670b64817f0f1fe117bd2f068d084234497d07d2e607d8a71d4e.

Both exact unnormalized submitted texts occur in the actual verifier
prompt in the complete log. The graph readback differs only by removing
one terminal LF from the statement and two terminal LFs from the proof.
No other whitespace or content differs. Predecessors=[], external_refs=[]
and glossary_introduces={} match submission and graph metadata exactly.

The raw accepted tool response, complete fact_get response, graph node,
readback statement/proof, complete log, full verdict, copy hashes,
payload/manifest, exact revisions and before/after searches are all saved.
Acceptance is based on the actual receipt plus graph write/readback, not
on positive prose or a log tail.

## Dependencies, memory, and operational accounting

fact_search was performed before submission; nearby existing fact
9f9202935386ed39 was retrieved with proof. The existing X facts do not
state this fifth-wall theorem. None is a predecessor here. The finite
recurrence, conjugation, harmonic algebra, arithmetic spacing and
compact-operator argument are proved internally. C075/C076 remain
provenance, with no historical verdict promoted to a native dependency.
No external theorem is imported as a black box.

Published evidence:

- Round7 complete candidate: finding 2d0b025826d2e050, linked as source_id.
- Start of exclusive turn: direction 4404fb196c801929.
- Auto-logged actual correct verification: finding 8bcf63c4ad303f64,
  fact_id 9186596065d1c965.
- This native report and the final global-memory release direction.

TASK was reread at handoff and is unchanged. Current GUIDANCE,
LIVE_STAGE.json, fixed PROBLEM.md, stage task packet and four companions
were read. Two initial guesses for LIVE_STAGE under expert_guidance
were missing-path reads; the actual project LIVE_STAGE.json was read.
There were no failed fact_submit calls, service errors, approval errors,
write errors, mathematical rejections, or post-submission repairs.

No mathematical computation was needed or run in round8. The small Node
scripts perform only text preparation, byte comparison and evidence
hashing. No helper, new actor other than the authorized native verifier,
new Goal, new stage, Git operation, outward message, protected physical
construction or private-worker read was initiated.

## Route assessment and recommended next step

Route worth continuing: **yes**, as a separately assigned investigation
of analytic majorants or forced resonant kernels. The now verified
equation identifies the actual coupling a subsequent argument must
control. The conditional compact-space limitation prevents treating a
fixed compact perturbation of the original Fourier space as automatic
when infinitely many full channels are present.

The first unpaid step remains a degree-uniform bound or elimination
mechanism for ACTUAL compatible germs, sufficient to place open-fluid
slices in a fixed controlled space and continue a relation to the
prescribed source. Infinite-channel existence, convergence and global
propagation remain separate questions. MAIN may select the next
within-stage probe; this verification task does not start it.

The stage reserve 2026-10-11T14:18:05.888300Z and absolute stop
2026-10-11T14:21:05.888300Z remain unchanged. No clock or budget reset.
