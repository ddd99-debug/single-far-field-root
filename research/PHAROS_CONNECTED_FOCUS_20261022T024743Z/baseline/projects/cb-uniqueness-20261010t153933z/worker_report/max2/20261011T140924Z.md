# max2 natural report — round16 transport recovery, invocation17

Written 2026-10-11 14:09:24 UTC. Project cb-uniqueness-20261010t153933z,
stage20261011T061631Z. This is the mandatory natural report for the
controlled recovery of the SAME round16 assignment.

## Work completed and native result

The whole original X16 packet is ACCEPTED as fact **652aba28e912217b**,
with direct predecessors **9186596065d1c965** and **c3b12ad171482057**.
The original invocation made exactly one fact_submit call. This recovery
made zero. There was no retry, second verifier, helper or new candidate.
No call is in flight and the old release marker is consumed.

TASK records a real stream-disconnected API error at13:54UTC,
requestd090fef4-a287-4993-88a7-d8343c5c47f9, before round16 wrote its
natural report. MAIN had already inspected the actual error and native
acceptance. This report is written during recovery; it does not backdate
or invent a natural completion for the interrupted invocation. The
invocation label17 is reported honestly and the round16 evidence is
preserved. No subsequent automatic round or stage is launched.

The actual FACT_SUBMIT_RESPONSE_NATIVE.json was read: accepted=true,
fact_id652aba28e912217b, no write_error. MAIN's binding gives verdict
correct, no critical errors and no gaps. Native run and session:
20261011T133644Z_fd42d244b739;
01a12b2e-1dde-74d2-b835-05bcd459aa51.

A fresh fact_get retrieved the entire fact. Its complete statement and
proof strings were compared against the on-disk original request:
each matches after exactly ONE terminal LF is removed. Predecessors
and glossary match; the request has external_refs=[] and glossary={}.
The canonical/request payload SHA256 remains
d4ab6fcd22d83d3c2cc68be621249cb5e036c5c333ba6a3e469f40d1cd16ff7b.
The full saved verifier log has245901 bytes and SHA256
ec226f1b94be0c5372deca2db4898fa9ae90f2c755151273fbc7decab346d58c.
Frozen statement/proof/author-audit/Schur-file hashes were rechecked.
The complete-log size/hash check does not imply that this recovery
newly read every line of its prose.

## What the accepted fact establishes

The accepted packet proves analytic first-wall synthesis with fixed
losses, both pure-coordinate maps, full residual/source covariance,
the first nontrivial cubic cancellation, exact forced three-character
Schur equivalence, the joint Euler/angular indicial family, preservation
of all existing canonical origins and both signs of later kernels, and
an all-order obstruction to the stated quadratic raw-row majorant.
It also proves the precise equivalence between the remaining complete
column estimate and uniform analytic reconstruction.

The raw-row obstruction concerns the full operator on its cone spaces.
It is not a lower bound for a compatible canonical column and proves
no individual-column divergence. Accepted statement(21), the uniform
norm of Hchar(I-K)^(-1)e_(q,sigma), remains OPEN. General N/X/CB/SC
also remain OPEN. No physical scattering field or new counterpair was
constructed.

## Same-route mathematical continuation, explicitly unverified

The three post-freeze parameter/Bessel/logarithmic manuscripts remain
OUTSIDE652aba28e912217b. This recovery read them and developed the same
logarithmic question in:

stages/20261011T061631Z/results/max2/round16/POST_FREEZE_LOGARITHMIC_RECOVERY_AUDIT.md.

This is an author audit, not a submission or a second verification.
Its full derivation is published as finding **b309dbf69e0688b0**.
The existing logarithmic finding is06e29034ad90014b; the parameter
and Bessel findings are0e9642a146ad7fc0 and39d593b668dabfaa.
The native verification finding for the accepted packet isc4213dbcfe7959c0.

For the exact accepted E, let P retain resonant transverse degrees, Q=I-P,
U=(QEQ)^(-1)Q, Hchar=P-UEP, Gamma=P-PEU and Sigma=PEHchar.
The audit re-derives the formal logarithmic reconstruction W0 and
Z=I-exp(Lbar_0), and obtains the full identities

    W0=Hchar A+U W0 Z,  Sigma A=V Z,
    A=P W0, V=Gamma W0.

They follow from h=Hchar P h+UEh and E W0=W0 Z, without deleting
any source. Agreement of W0 and Hchar A is justified on compatible
solutions; discarding the residual term on arbitrary data is unproved.
For complete forcing, the resonant Schur coordinate also contains
P W a_perp, with BOTH nonresonant logarithmic source components retained.

The audit also separates bounded left Bessel preprocessing from
conjugacy: Esharp=H_B E gives Msharp=I-H_B+H_B M, not an automatic
H_B M H_B^(-1) identity. The pure-composition logarithm is a formal
derivation, but the actual M=C_beta+J has a full multiplicativity defect
involving J and angular derivatives that has not been shown to vanish; no
analytic estimate for that defect or the full logarithmic generator
was obtained. No concrete algebraic error was identified in the
earlier supplements by this author audit. All remain unverified.

The exact outstanding bound is on the COMPLETE signed column,
equivalently W0(I-Klog)^(-1)e within the unverified audit. It must
be uniform in all existing admissible origins, both signs and finite
cutoffs, with one fixed positive output radius and the stated weighted
input norm. Signed paths are summed before the norm. Separate-factor
bounds would suffice but are stronger than the needed assertion;
failure of such a stronger majorant is not canonical divergence.

There is no further unpaid field-synthesis step after this full h
bound: accepted first-wall S and inverse Phi estimates control the
entire field and both original pure outputs with fixed losses.
The unresolved part includes the nonresonant reconstruction inside h.

## Files, reading and scope

RESULT.md and STATE_DELTA.json now record acceptance and recovery.
Their old pending contents were preserved verbatim in
RESULT_PRE_TRANSPORT_RECOVERY.md and
STATE_DELTA_PRE_TRANSPORT_RECOVERY.json. FACT_BINDING_RECOVERY.json
records the fresh independent string comparison. The immutable freeze
manifest, request, receipt and frozen mathematical files were retained.

READING_AND_SCOPE.md has a recovery section distinguishing full reads,
retrieval-only material, exact administrative comparisons and two
unsuccessful initial binding paths. The full accepted statement and
relevant PartG proof were read; no new full cognitive reading of the
entire104484-character accepted proof is claimed. The recovery audit
was fully read back, with two wording clarifications made during audit.
The private local notes/events carry the continuation.

There were zero mathematical computation calls, helpers, new modes,
new seeds, external theorem imports, Git/outward actions or new goals.
N/max15's interior nodal-flux assignment was not duplicated.

## Route assessment and recommendation

Route worth continuing: **yes**, for the same complete signed canonical
norm question. The logarithmic approach's analytic payoff is uncertain.
The uniform quadratic raw-row route is refuted within its printed scope.

The next useful step is a cutoff-independent analytic bound for the
whole signed column, or an actual compatible-column obstruction, while
retaining the residual identities and both source characters. A new
formal rearrangement or an isolated low-strip estimate alone would not
pay the remaining norm. This controlled recovery completes its assigned
binding/audit/report work with no further submission or automatic round.
