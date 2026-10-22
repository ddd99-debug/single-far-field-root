# Stage11n round15 — accepted whole one-body capacity N gate

Timestamp: 20261021T171010Z (UTC). Execution backend: PHAROS.
Assignment: N_ONE_BODY_CAPACITY_NESTED_GATE.
Original argument: **stage11a round13**. Gate preparation and submission:
stage11n round15.

**Native result: ACCEPTED, fact `0ba9435267191a4a`.**
The actual native verdict is **correct**, with **0 critical errors and 0 gaps**.
Exactly one complete fact_submit was made. The sole reserved verification slot
is explicitly **released**; the call returned terminally at 2026-10-21
17:08:36 UTC. This bounded assignment is complete.

## Accepted mathematical scope

Fix k>0 and d in S² before choosing obstacles, and p(x)=exp(ik d·x) with
coefficient exactly one. Fix one nonempty bounded smooth admissible reference
A0 with connected complete exterior G0 and closure(A0) contained in B_R.
Assume the actual U0[p] is nowhere zero at every point of the WHOLE G0 and
lambda2(A0)>k², counting full Dirichlet multiplicity.

The accepted fact gives epsilon(A0,k,d,R)>0 such that every legal CB D with
closure(D) contained in B_R and
cap_N(closure(D triangle A0))<epsilon has no legal CB competitor B with the
same complete complex original-p FF4 data and either closure(D) compactly
contained in B or closure(B) compactly contained in D. B has no initial size,
geometry, topology, curvature, wall-gap or near-reference bound.

The threshold is qualitative. No moving U_D nonvanishing, moving-wall
pointwise lower bound, arbitrary-load norm convergence, shape map, capacity
power law or extra reference assumption is introduced. This establishes only
the stated local N exclusion. It does not establish X exclusion, full
capacity-stable singleton fibers, general N, or general CB/SC uniqueness.

## What the proof preserves

The whole proof was self-audited before submission and then accepted as one
unit. It uses no native predecessors; the full applicable domain/scattering
arguments are integrated. Its one named external logical input is CHHMB2021
Lemma 2.5, with Definitions and form conventions checked in the primary text.

For the larger competitor, the actual fixed-p response bound on an outer collar
first pays a uniform outgoing tail and confines every hypothetical B before a
common enclosing ball is used. The complete unscaled shell restriction has
its exact first gradient and energy identities. Sobolev gives a fixed positive
support-volume scale. Capacity-controlled missing reference volume and fixed
U0 sublevel measure give positive original-amplitude mass. The strong actual
H1 field limit passes the FULL restriction gradient. The local quotient w/U0
on connected G0 has zero weak gradient and compact support, forcing w=0 and
contradicting the mass bound. All shell components and hidden fluid are kept.

For the smaller competitor, the proof separately preserves the INTERNAL
second-eigenvalue gap of D by two-eigenfunction compactness and min–max.
The real and imaginary parts of the same actual U_B on the complete shell
are independent and force lambda2(D)<=k². No response estimate or
near-reference hypothesis for B occurs. Full multiplicities remain present.

The native verification report explicitly accepted both directions, the
free outer trace, fixed original load, nonvanishing hypothesis as stated,
uniform confinement, material errors and full-gradient limit. It found the
historical attributions to supply no unproved logical premise.

## Exact source and revision record

The original project-root packet is
`results/launch-20261021/N_ONE_BODY_CAPACITY_NESTED/`.
I read its full STATEMENT (99 lines), PROOF (572 lines), RESULT, SOURCE_SCOPE,
EXTERNAL_REFS, PUBLICATION, and stage11a's 20261021T164032Z report.
Native gm_get of author finding b2abe1b92690cc23 returned the integrated
39,415-character evidence, containing the complete original S/P/source note.
A final native readback confirmed that entire entry is unchanged.

Original S SHA256:
`4703fb46c91981c925222d132715e29fad913363ad8be044c656b9a1b42e3a74`.
Original P SHA256:
`1c916609edf8d83c3baac199334d3a4225ee9bce514d659236fc81bfc6754276`.
All six original author-file hashes were checked again after the gate and
remain unchanged. Unchanged copies are preserved in the new gate's original/.

The revised S/P add notation and source clarification and remove obsolete
workflow labels. They retain the mathematical assumptions, thresholds,
competitor quantifiers and both proof directions. Exact S/P/source/reference
diffs are saved. The original argument remains credited to stage11a.
The native fact metadata's author stage11n denotes this submitter;
its proof explicitly records the original author.

I read the complete independent review and the complete
C043_POSITIVE_CAPACITY_LIMIT_INTERFACE card. The current independent review
bytes already incorporate the card's 16:53 update; its earlier reading
boundary is not treated as evidence that the historical mechanism was unpaid.
That advice is not a fact or predecessor.

The source note records the exact original C043 phase032 commit, paths and
actual review run:
`5afeef3da02a27edf671e3b35f90083fd504ec03`,
`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase032/native_phase_032/{S.md,P.md,resp1.json}`,
and
`phase032/verification/req1/results/20260917T144309Z_bab5151a406b/`
under that same C043 prefix.
The original correct, zero-gap conditional theorem is a high-confidence
historical baseline. Its unnormalized mass, binary masks, full-gradient
limit, distinct nonzero sources and no-bounded-nonzero-component consumer
are credited, not claimed as inventions here. This round read the full card;
it did not reread the underlying entire original S/P/review or replay it.

The actual increment is nonmonotone capacity perturbation to a smooth
positive-volume reference, the correct material/form-domain limits and
neighborhood uniformity, plus the smaller-competitor spectral branch.
C029's original nonzero-plus-second-spectrum criterion, two-real-directions
argument and nonball/nonanalytic reference class remain credited.
The C029 scope card §3 (lines81–123) was read in full; no new original
C029 certificate/review reading or computation is claimed.

CHHMB2021's saved published text lines252–489 was read, including Definitions
and the full proof of Lemma2.5; an aggregate truncation was supplemented.
The exact Matlas query returned unrelated theorems. Official arXiv v2 and
publisher fallback checked the cited lemma and metadata. All actual retrieval
receipts are saved. Daners's withdrawn proposition is not used. Gintides's
full text was not obtained; no theorem or priority claim is inferred from its
abstract. The initial large native-run-log display was truncated; the complete
log was copied unchanged, and the terminal verification.json was read in full.

## Native request, receipt and bindings

New prepared finding: **4d5cc07997a1335f**, explicitly attributed to stage11a.
Its 43,037-character complete S/P/source evidence was read back exactly.
Original author finding: **b2abe1b92690cc23**, unchanged.
Automatic native verification entry: **f0d31aba93261e1a**, retrieved in full.
Accepted fact: **0ba9435267191a4a**.
Predecessors: **[]**. External references: **CHHMB2021 only**.
No glossary entry was introduced. e069ec44db95bf21 was read only for contextual
N/X scope; 5b96de983e82c56b is not used.

Native run: `20261021T170251Z_c53eac78d798`.
Actual verify_log:
`verifier/runs/20261021T170251Z_c53eac78d798/log.md`.
Call started 17:02:51 UTC; terminal receipt captured 17:08:36 UTC.
The real receipt says accepted=true and supplies the fact_id above; the actual
verification.json says correct, critical_errors=[], gaps=[], repair_hints="".
The native verifier log identifies Codex v0.153.4. No Pharos package-version
number is invented.

Native fact_get(with_proof=true) returned the same statement and proof as the
request after removing exactly ONE terminal LF from each request string.
Predecessors and glossary match exactly. The external_refs in the native fact
file match the submitted structured metadata semantically, including every
field. The readback, raw fact, exact native receipt, actual run log, verdict,
timing and hash bindings are saved.

| Gate artifact | SHA256 |
|---|---|
| STATEMENT.md | `c53eac78d79889f1efce0ac8ba56bae210d51c3f66d03d403e76a23314c7e51a` |
| PROOF.md | `845d74a60c6f29d73f1fc3f79aadea838a0a7bef5a88753528618c3089822cbe` |
| SOURCE_SCOPE.md | `c30e4ae9c33102a013ad4deb78f3f4d58eb70914349e710f43ce56861327a8b1` |
| NATIVE_REQUEST.json | `90c5a598029068282eebdff0eaf0685d3ad9b6ca4f42c78213273d72637dd1a1` |
| NATIVE_RECEIPT.json | `8bd13626ab7acd1bbbd92215cd607b8ada5a70e593e4fb66c2ed361fe39a05d5` |
| verification.json | `b1c9061d85cc91059f37e71ef511875cfb05e690e86b57afdd6535555151fe91` |
| FACT_NATIVE.md | `4c1af325949654219345fbaae1b1c6bec4a4c39e5a71119cc4bfe5824395a450` |

All other bound artifact hashes are in ARTIFACT_HASHES.txt.

## Deliverables and recommendation

The new result area is
`workers/stage11n/results/launch-20261021/N_ONE_BODY_CAPACITY_NESTED_GATE/`.
It includes the original packet, full revised S/P, source evidence and ledger,
self-audit, exact diffs, prepared-finding request/receipt/readback, full native
request/receipt/run/verdict, native fact readback and final bindings.
The graph fact is the correctness deliverable; these files preserve provenance.

Route worth continuing: **yes**, in the accepted local scope.
Main can now cite fact 0ba9435267191a4a for this one-body capacity N exclusion.
The first missing general step is establishing applicable reference inputs
and neighborhood coverage for arbitrary original obstacles; X remains a
separate open route with its existing worker. Neither the accepted N/X
exhaustion nor this local theorem removes those gaps. Any next theorem is a
separate main assignment.

Execution counts: one whole fact_submit, one accepted new fact, one prepared
proof_attempt plus the automatic verification outcome; no fragments or second
gate. No helper/Goal, mathematical computation, old certificate replay,
physical geometry/counterexample construction, extra measurement, private
sibling-memory read, model/account change, shared-control edit, manual
fact/GM edit or outward publication occurred.

**The sole verification reservation is released.** This completes the assigned
whole gate at its natural boundary. No automatic subsequent theorem is begun.
