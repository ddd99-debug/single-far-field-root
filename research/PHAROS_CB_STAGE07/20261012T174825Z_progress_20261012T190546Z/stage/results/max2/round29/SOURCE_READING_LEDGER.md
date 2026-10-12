# A29 source and execution ledger

Execution backend: PHAROS, installed package **3.1.0**, confirmed by the
actual `pip show pharos` output in this recovery. The CLI does not support
`pharos --version`; that attempted command returned usage, not a version.
No environment, model, account, Goal, or project was changed.

## Continuity and direction

The recovery TASK was fully read at round start. Its SHA256 is
`bf045780642d511523b8c993c150214c03ca8f80af1ff2917ae6c0fb1660142a`.
The stage07 packet and USER_START were already fully read in this same
worker's interrupted round28, recorded in local_memory/events.jsonl at
2026-10-12T18:10:00Z. They were not reread or presented as a new completed
round28 result. Current identity hashes were checked:

- materials/task_packet/TASK.md:
  `41c3f6befb5c631d4d65c4b8f0be567922b5ac88e44014f3a05e41a5f5488be8`.
- materials/task_packet/USER_START_INSTRUCTION.txt:
  `3f4bde6d6301333d2036b83086defd699ca54b8f6d80c92f9121f74b5a1ae27c`.

Current root expert_guidance/GUIDANCE.md was fully read; its stage07
header supersedes historical freezes. The original absolute stop remains
2026-10-12T21:48:25.925401Z. This is controlled recovery round29 only.
No automatic round30, helper, or fact_submit is authorized.

The round28 public plan ed30ee8c3c1ac3e6 was retrieved in full. The old
round28 manuscript path had no saved body. Recovery work is genuinely
saved under round29; no round28 mathematical report or proof is invented.

## Accepted mathematical carrying source

Fact **8648267cb5989c98**: fresh fact_search and fact_get of the complete
statement/interface, with the exact prior same-worker full proof read
inherited by identity. The native fact and stage pinned ACTUAL_NATIVE_FACT.md
have the same SHA256:
`be90a56688debdc108c33e6a1b053a88a7ffe80ff3b7663dcc786acf3040a856`.
Only its full exact-cosine/strict-slope/actual-lower-jet/common-E-sector
scope is used for local C(s)>0. No general CB reduction is inferred.
Its sole predecessor **24e75b775030b033** is retained at that scope; no
repeat of its finite-sum short-arc result is attempted.

Fact **ccec61f8b1a236b2**: round28 local event records a full statement and
proof read; its nested-only scope was rechecked by current search. It is
an overlap/convention guard, not a crossing predecessor. Fact
**2abf707933a28273** was fetched and its full statement read in this recovery;
its proof was not newly read, and its strict-nesting finite-codimension
result is not imported into the new crossing calculation. Further native
fact_search hits were used only to check overlap, not as unnamed premises.

## Unverified shared advice

MAIN_01_COMPACT_RELATIVE_SOURCE.md Sections 1--6 were read in full in the
recovery, including hidden-fluid cross energy and the phase-current matrix.
Observed full-file hash at the 18:28 check was
`18b9ab5a8480281e3e5bae4d4ac682dfd1b61ba20bcd75cd2ed040487fe1c8a2`.
The note is live; later additions are not claimed read. Relevant formulas
were rederived inside the single author manuscript, not cited as facts.
GM interfaces: 50b615b1ee18289a and f0b8a29f3438c3bd.

B28 finding **ea4fce3836e774ad** was retrieved. Its needed translation
interface and A2 suggestion were read; the large retrieval was truncated
inside its separate rotational rigidity proof, so no complete B28 proof
read is claimed. A selected original-file portion of Section 4 was also
read. Only the translation Cauchy data and smaller-loss target were
consumed, and Section 11 rederives both directly. No rotational rigidity
or mismatch claim is used as an accepted premise.

Round28's logged full reads of pinned MAIN01/04/05 and
BOUNDED_CONSUMER_ASSESSMENT were preserved as historical source-audit
continuity. They were not reread or promoted to facts.

## Exact external source actually used

W. Arendt, A. F. M. ter Elst, J. B. Kennedy, M. Sauter,
*The Dirichlet-to-Neumann operator via hidden compactness*,
arXiv:1305.0720v1, J. Funct. Anal. 266 (2014), 1757--1786.

The PDF and extracted text had been downloaded at 18:16:45 in the
interrupted round28. No complete prior proof read was recorded, and none
is inferred. In round29, the abstract and Sections 2--4 were actually read:
Definitions 2.1--2.2, all of Section 3, and Section 4 through Proposition
4.15, including proofs of Theorem 4.5, Proposition 4.8, Lemma 4.12 and
Theorem 4.13. The entire paper has NOT been read. The saved files were
reused; there was no repeat download or text extraction.

- downloads/1305.0720v1.pdf:
  `50e0d5d066ab6eacf0481df5f22c0aaa4fe0c8df31fffe525ce5dff9d9037a08`.
- downloads/1305.0720v1.txt:
  `9da12012dc39dc75ea417ff72e06af859344ddf37e20e1d7a6ba0b57d09de4ec`.

The current arXiv landing page lists v1 only:
https://arxiv.org/abs/1305.0720 . Manuscript Section 8 gives the complete
relevant theorem statements, expands compact ellipticity and multivalued
graphs, checks the OWN smooth-domain hypotheses, and supplies the direct
form argument. It does not apply the paper's Lipschitz hypotheses to an
uncontrolled hidden-fluid boundary. Section 13 instead proves its H_0^1
claim by distance cutoffs.

Two focused Matlas queries (DtN hidden compactness, and fixed-frequency
finite-dimensional matching fields) returned nonmatching papers. None
of those hits was used. This is not recorded as absence from the
literature. No theorem_id returned for another paper is assigned here.
Suggested future external reference key, only if a gate is later
authorized: AEKS2014, arXiv1305.0720v1, cited for Theorem 4.5,
Proposition 4.8 and Theorem 4.13, with the above primary-source grounding.

## Execution limits and deliverable identity

fact_submit calls **0**; verifier retries **0**; helpers **0**;
mathematical compute calls **0**; new accepted facts **0**.
All new math is contained in the one unverified whole manuscript.
Operational shell calls read/write permitted files, identify versions,
and check hashes; no numerical experiment was run. No Git/publication,
protected C064/canonical/control/PR91 edit, new incidence, or physical
counterpair construction was performed.

The completed mathematical manuscript hash before the final report is
`2e71c3e61e9c74a0962948f9dd123319606b976297be397441c7458cd212b13d`.
The exact final whole body is published as unverified GM
**9c4ed0230f30e0e4**. Earlier increment IDs record their actual earlier
versions rather than being silently rebound to the final hash.
