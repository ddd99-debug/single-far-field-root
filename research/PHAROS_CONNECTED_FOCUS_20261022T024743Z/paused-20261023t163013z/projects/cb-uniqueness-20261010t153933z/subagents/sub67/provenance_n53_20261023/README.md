**N53 whole-advice provenance — sub67 — 2026-10-23 UTC**

This directory preserves the documentary evidence for the bounded review
in `activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/N53_DIPOLE_CORRECTION_WHOLE_ADVICE.md`.
It is advice provenance, not a new fact store or native gate.

`packet/` is an unchanged copy of
`workers/stage11n/results/real_residual_closure_20261022/round53_dipole_correction/`.
Its 16-entry CHECKSUMS.sha256 passed on the source before review. Final
checks are in COMPARISON_CHECKS.txt. The frozen source files were never
edited.

Fresh successful native calls in the existing pinned project scope:

- `fact_get(fact_id="affc6ad13adab66d", with_proof=true)`;
- `fact_get(fact_id="be009316fe50f7a8", with_proof=true)`;
- `gm_get(entry_id="27fa4f2f60a2263d")`.

The initial calls that supplied a project-name argument returned generic
tool errors. Omitting that argument used the already pinned reader scope
and succeeded. No service restart or infrastructure mutation was made.

`affc.fact_get.json`, `be009.fact_get.json` and `N53.gm_get.json` contain
the decoded native objects, serialized as readable JSON. They are not
claimed to preserve transport-envelope whitespace. Their mathematical
string fields are preserved exactly. The four top-level S/P markdown
files were extracted with `jq -j`, as was `GM_EVIDENCE.native.md` from
`.entry.evidence`. NATIVE_CAPTURE.sha256 binds those eight artifacts.

Native GM status was `unverified`, kind `proof_attempt`, fact_id `null`,
timestamp `2026-10-23T05:56:30.531343+00:00`. The evidence contains 83,030
characters. The two accepted facts were returned through fact_get;
historical AUTHOR headings inside their text were not changed.

**Exact serialization comparison.** Every packet source body is the
corresponding exact native string plus one LF byte. GM_EVIDENCE.md has
the same one-LF addition relative to the exact native evidence string.
The commands `jq -r .statement`, `jq -r .proof`, and
`jq -r .entry.evidence`, piped to `cmp`, all pass against their packet
files. A raw `jq -j` extract is one byte shorter in each case, with an
identical prefix. No other normalization is used or needed.

| Body | Exact native UTF-8 bytes | Packet UTF-8 bytes |
|---|---:|---:|
| affc statement | 15785 | 15786 |
| affc proof | 47195 | 47196 |
| be009 statement | 7800 | 7801 |
| be009 proof | 52608 | 52609 |
| N53 evidence | 84770 | 84771 |

The complete evidence's six embedded file blocks match the packet files
without any normalization:

| Embedded file | Inclusive GM_EVIDENCE.md body lines |
|---|---|
| S.md | 8–208 |
| P.md | 212–1229 |
| SELECTION_LEDGER.md | 1233–1383 |
| RESULT.md | 1387–1453 |
| SELF_AUDIT.md | 1457–1601 |
| SOURCE_READINGS.md | 1605–1684 |

The six-line introductory wrapper and all BEGIN/END markers were also
read. Thus content was reviewed in full without printing a second copy
of the already completely read S/P and ledgers. REPORT.md matches
`worker_report/stage11n/20261023T055645Z.md` exactly.

**Reading scope.** Full packet S/P, selection ledger, result, self-audit,
source readings, report, evidence content, publication/binding/state/
dependency files and manifest; full affc S/P and be009 S/P. Fresh native
metadata and the exact comparisons above were included. No recursive
ancestor or external-literature re-audit is claimed.

Context-only reads: original PROBLEM; current OPERATOR opening;
N53's full activation assignment; current ROUTES entries concerning
N53/N52/R41 and the source-control frontier; GUIDANCE's current opening;
N52 whole advice opening and progress passages; MOUTH_QUOTIENT_PROBE_ADVICE
lines 1–25 and 67–143; STRUCTURED_REENTRY_ALTERNATIVE_ADVICE lines 110–180
and 224–255; the earlier sub67 finite-bridge report opening. Some broader
context reads were truncated by the output budget and are not represented
as whole-file reads. All carrying N53 and accepted-source body reads were
completed, including rereading the affc statement section omitted by an
initial truncated combined output.

No N52 packet mutation or fresh N52 manifest audit was performed. Its
17-entry preservation claim remains the N53 author's record, not an
additional check claimed by this review. No Goal, actor, verifier,
computation, fact/global-memory write or outward action was undertaken.
Shell work was documentary reading, copying, hashing and comparison.
