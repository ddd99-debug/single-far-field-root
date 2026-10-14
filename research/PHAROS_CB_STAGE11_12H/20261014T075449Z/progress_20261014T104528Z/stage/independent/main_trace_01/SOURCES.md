# Source, exposure, and authentication ledger

Audit actor: native Pharos helper sub47. Activation 20261014T075449Z.
All mathematics is advice; no native acceptance is claimed for this audit.
No author manuscript, fact graph, global memory, worker memory, Goal,
Git state, account, model, API configuration or other project was changed.
No helper/child/worker was launched. No numerical or symbolic mathematical
computation was performed; no pharos compute job was needed. Shell tools
were used for scoped reads, source hashes, copies and audit-file checks.

## Timing and actual exposure

The initial developer clock was 2026-10-14 10:16:33 UTC; the first tool
clock returned 10:16:41 UTC. The assignment's ceiling is 4800 seconds,
with requested natural return by about 11:30 UTC, and immutable stage
ALLSTOP 17:54:49.309805 UTC. No clock or deadline was changed.

The reconstruction file was written at filesystem time
2026-10-14 10:20:11.560293756 UTC, following the 10:19:09 UTC clock read
identified in its text. It was then left unchanged. The full MAIN08--11
proof reads followed that write. Its earlier claim of a freeze immediately
after the clock refers to this writing interval, not an additional exact
timestamp measurement.

The requested statement-only firewall was NOT fully achieved. Before the
freeze I had read:

* MAIN11 lines 1--65, rather than stopping at equation (1). This exposed
  section 1's whole-form identities, uniform coercivity claim, the
  O(epsilon^(-1/2)) bound and constant Q assertion, plus the beginning of
  the next section as contained in that range.
* MAIN08 lines 1--38 and 85--116, rather than only its definitions. This
  exposed the smooth ground-state identity and fixed smooth-response
  limit. A heading/keyword search also exposed isolated proof lines.
* The user's question and its listed failure modes.
* The complete accepted a47c11bc04d476f2 graph statement and proof,
  read successively in ranges 1--180, 181--430, 431--760, 761--1080,
  1081--1435.

The frozen file itself discloses this deviation. It was not silently
rewritten into a cleaner exposure history. The permissible description
is **statement-informed, partly proof-exposed reconstruction; then full
author-exposed proof audit**. It is not blind CB reconstruction, not a
strict statement-only reconstruction, and not an independent native
verifier verdict.

## Audited author versions

All four requested current manuscripts were copied into source_snapshot
before their complete proof read. The exact copies were read in full:

| Source | Read scope | Bytes | SHA-256 |
|---|---|---:|---|
| MAIN08_COMPLETE_REGULARIZED_QUOTIENT_COST.md | All 194 lines, current corrected version | 9653 | 54d3bae1dad28dd5955ba220a2394671aabb299955ff000c5f773e338f0cbe15 |
| MAIN09_WEAK_SOURCE_AMPLITUDE_TRACE.md | All 146 lines | 6859 | e3cbc2207a69e376f6928662150448c50fad1242da4afd27e1901aed0fab746c |
| MAIN10_RESONANT_SHIFTS_KEEP_OUTER_COST.md | All 135 lines | 6365 | 563e5126b63234be8a83f106ab3aeb14799fa1e85e7ecb2fcfc640e0e3d6a8f9 |
| MAIN11_EXACT_RESONANT_TRACE_MINIMUM.md | All 185 lines | 7979 | 2e74b43243d88c535cc8add0dfd9a8426c096fcef8f22cb21380bfa13089950b |

Original locations are stages/20261014T075449Z/math-main/ relative to the
project root. A later byte comparison against the originals is recorded
in VALIDATION.txt. The old MAIN08 v01/v02 manuscripts were located but
not opened or audited. Their false regularity assertion is known from
the explicit user instruction and current MAIN08's correction section.

Additional author-source reads, all AFTER the reconstruction freeze:

| Copied source | Actual reading | Status/use |
|---|---|---|
| MAIN06_CONSERVED_CURRENT_WEIGHT.md | All 194 lines | UNVERIFIED; exact f_mu/f_a definitions and correction comparison |
| N01_STATEMENT.md | All 181 lines | UNVERIFIED; identifies the actual canonical source and response conventions |
| N01_DERIVATION.md | Lines 1--260 only | UNVERIFIED; source construction and response entrance. The rest of this 1058-line file was NOT reviewed |
| N02_DERIVATION.md | Lines 1--235, plus keyword-search matches elsewhere | UNVERIFIED; source definitions and full-mode response interface. The rest of this 774-line file was NOT reviewed |

The complete files are copied to preserve version identity; a complete
copy is not a claim of complete reading. The audit independently proves
only the minimal source entrance it needs, in AUDIT.md section 7. It does
not certify all N01 or N02 results, later source matrices, spatial adjoints,
or phase-decomposition claims. No other author's body is a predecessor.

## Accepted input authentication and native tool failures

Before assessing overlap I attempted native fact_search for
"regularized amplitude Kato trace resonant quotient energy" with project
cb-uniqueness-20261010t153933z, and fact_get(with_proof=true) for a47.
Both returned their literal "Error executing tool ..." with isError=true.
I retried both with the absolute pinned project path; both again failed.
Later I attempted a third fact_search for
"H1 amplitude measure weak trace regularization resonant minimum
pseudoinverse", and with-proof getters for 2c98 and 2ab; all failed.
The second search (absolute path) used the query
"amplitude measure positive nodal trace regularized resonance".

Totals: **three failed searches, four failed with-proof getters**.
Individual call timestamps were not separately captured. No successful
fresh native S/P read, fresh native acceptance, or service repair is claimed.

Authorized fallback was used. For each accepted input:

1. Read its entry in this activation's baseline/ENTRY_FACT_BINDINGS.json.
2. Hash the actual current fact_graph/facts/<ID>.md.
3. Extract the saved baseline/native/<ID>.json structuredContent.result
   statement and proof with jq -j, and hash those exact strings.
4. Check all three hashes against the entry binding. All matched.

The copied ENTRY_FACT_BINDINGS contains the complete original evidence.
The current graph files are byte-identical to the accepted entry versions;
the saved native proof fields used here are complete. The unrelated f366
reader-truncation exception is not invoked or used.

| Fact ID | Current graph bytes | Current graph SHA-256 | Actual read |
|---|---:|---|---|
| a47c11bc04d476f2 | 71969 | dd585bebd88eba2ed7e2dd36d94a4a0451bf63e5f20aec331d227f070e38413a | Full graph S/P, all 1435 lines |
| 2abf707933a28273 | 53797 | b301304a70d34d31f63097850e86c98e9d32a23e50a8f33eabb2f2ced17c13ba | Complete statement lines 10--184; proof analytic addendum lines 719--947; heading/keyword navigation. Other proof sections not newly read |
| 2c98210dc59fde04 | 45207 | 60ab6762456a3b3a2242c3d5804d74dcaa866a502fbd3d5e8759244601886bf3 | Lines 1--145, including all one-obstacle hypotheses and clauses 1--3; proof section 6 lines 526--587. Later geometric clauses not used |

Exact saved-native S/P hashes matched:

| Fact ID | Statement SHA-256 | Proof SHA-256 |
|---|---|---|
| a47c11bc04d476f2 | 6beff29119b604c49c981e7d91820666e806af89aadc49b182d0a4b59a364281 | 8058e772ebb75f31148d6361936af865f6dd353a547ee3d593a67a086876a831 |
| 2abf707933a28273 | a86f8bd5cf922d08756d704bdc60b96856c58708f000feb6067fc42cf2d24b5b | a44b1c92cf446ea3819d1cdc600f14a389de7ae7512d0aab4dc5acf91835e450 |
| 2c98210dc59fde04 | bbfe5dfc580a3fc59dc27bb6221b978bd2573cc0fcfa34bf87bcb24e48d2f83e | 50255e3837b9f993d8fb4cb04008104bd69b92b7c59fb30ff0cb0bef3cf0778a |

This distinguishes authentication of complete stored fields from the
precise portions actually read. Accepted hypotheses and the exact clauses
used are checked in AUDIT.md section 1. Upstream accepted IDs appearing
inside a47 are retained as its predecessors, not newly imported at a
wider scope. Neither e1a's special divisor theorem nor its old narrow
regulator asymptotics is substituted for the full amplitude law.

## Overlap and progress context

After failed native search, scoped rg searches were made over this
project's fact_graph/facts for the regulator, pseudoinverse, weak trace
and quotient terminology. They returned a47 and ordinary trace-framework
matches in 2ab/ccec/f8, not a located accepted copy of MAIN11's exact
minimum. This is a limited lexical check, not an exhaustive novelty claim.
The author's saved MAIN08_FACT_SEARCH.json was also inspected after the
freeze as navigation; its long output was truncated and was not a proof
input or a substitute for my failed search. It identifies a47 and the
narrower e1a comparison already recognized in the current manuscript.

For the requested progress assessment I read the current N route entries
and the N portion of COMPARE_02H.md, with surrounding visible context.
The route board was updated by main during this check; the copied
ROUTES_CONTEXT.md is the then-current 10:20 UTC entry. Its author/accepted
status distinctions are respected. The specific N assessment is compared
with the source/real-return obstruction recorded there; no general
literature novelty survey is claimed or needed for this bounded audit.

The skill read and applied is
/home/ddd/src/Pharos/agents/skills/main/math/assessing-genuine-mathematical-progress/SKILL.md.
The user's explicit no-children/no-workers/advice-only restrictions take
precedence over its default delegation or route-record-writing workflow.
The progress judgment is placed only in this requested audit directory.

Other required context read: project PROBLEM.md, OPERATOR.md, current
MAIN_INSTRUCTIONS.md, exact stage materials/task_packet/TASK.md, and the
current prefix of expert_guidance/GUIDANCE.md. Some historical context
was visible in the required OPERATOR/GUIDANCE reads; it is not used as
current mathematical evidence or authorization. No other project, C064,
private worker memory or protected archive was inspected.

## Artifact index

* RECONSTRUCTION_FROZEN.md — unchanged pre-remaining-proof reconstruction,
  including its contemporaneous exposure disclosure.
* AUDIT.md — full statement/hypothesis audit, complete checkable argument,
  source entrance, exact pseudoinverse, gap list and progress assessment.
* GAPS.md — short operational and mathematical gap index.
* SOURCES.md — this reading/authentication ledger.
* RESULT.json — machine-readable scoped outcome and completion marker.
* source_snapshot/ — exact copies identified above, including partial-read
  auxiliary sources and authenticated accepted inputs.
* SOURCE_SHA256SUMS — hashes of every copied source.
* VALIDATION.txt — final equality/binding/checksum checks.
* CHECKSUMS.sha256 — final hashes of audit artifacts and copied sources,
  excluding itself and the subsequently written validation transcript.

No onward native review, submission or continuation is part of this helper
return. The checker slot is released by natural return, not by this file.
