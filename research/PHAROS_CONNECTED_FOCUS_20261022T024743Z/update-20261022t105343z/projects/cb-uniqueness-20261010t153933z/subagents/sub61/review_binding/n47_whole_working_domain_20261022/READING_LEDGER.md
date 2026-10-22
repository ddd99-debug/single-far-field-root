# N47 personal reading and binding ledger

execution_backend: PHAROS. Reader: sub61. Date: 2026-10-22 UTC.
Task: HELPER_N47_WHOLE_WORKING_DOMAIN_READ.md. Advice only.

All relative paths in this ledger refer to this binding directory unless an
original project path is explicitly given. Line numbers refer to the saved
reading copies. Native statement/proof strings were extracted with `jq -j`,
without adding a terminal newline. A file with no terminal newline can have
one more displayed line than its `wc -l` count.

## Entire assigned object personally read

| Saved file | Personal reading |
|---|---|
| context/HELPER_N47_WHOLE_WORKING_DOMAIN_READ.md | Entire 11-line task |
| context/PROBLEM.md | Entire 74-line current statement, including the direction override and fixed physical problem |
| context/OPERATOR.md | Entire 339-line file; current preferences distinguished from historical instructions |
| context/GUIDANCE.md | Entire 383-line entry snapshot, including current direction, status corrections and superseded sections |
| context/20261022T101459Z.md | Entire 83-line natural N47 report |
| packet/S.md | Entire 160-line statement |
| packet/P.md | Entire 637-line proof, §§1–10 |
| packet/RESULT.md | Entire 67-line result |
| packet/SOURCE_READINGS.md | Entire 135-line author reading ledger; not credited as my reading |
| packet/SELF_AUDIT.md | Entire 51-line self-audit |
| packet/SOURCE_BINDING.json | Entire binding record, interpreted as author provenance |
| packet/EXTERNAL_REFS.json | Both entries, including the distinction between the actual Part I input and the related paper |
| GM_EVIDENCE.md | Entire evidence through its five exact component files and the personally inspected wrapper; exact reconstruction verified |

The fresh entry is 91e5f30f1a55af92, author stage11n, kind proof_attempt,
timestamp 2026-10-22T10:13:54.792494+00:00, status unverified, fact_id null.
The native evidence is 57,840 Unicode characters / 59,045 UTF-8 bytes. It is
exactly the fixed heading and five BEGIN/END-wrapped packet files, in order
S, P, RESULT, SOURCE_READINGS, SELF_AUDIT. No additional evidence block was
left unread. The fresh whole entry also equals the author's saved native
readback. The final independent native readback returned the same entry.

## Fresh accepted inputs and actual personal proof scopes

Every fact in this table was freshly obtained through native `fact_get` with
`with_proof=true`; the complete response and exact statement/proof strings
are saved in sources/. Retrieval of a full proof is not a claim to have read
all of it. These are the scopes actually read in this review.

| fact_id | Statement reading | Personal proof reading | Use in this review |
|---|---|---|---|
| be009316fe50f7a8 | Entire S | P lines 1–205, 325–555, 760–965 | Fixed complete Poisson observation, actual original load and full real Gram; full complementary inverse and same-root source cancellation; normalized complete aperture measures and the same-design exterior limit |
| 0344a2af43a272ae | Entire S | P lines 310–370 and 505–end | Smooth full imaginary conormal kernel (5.4); complete exposed conormal convergence, fixed nonzero annulus and finite-design-before-h accuracy ledger |
| 9c6765dbbdd8695f | Entire S | P lines 1–290 and 339–415 | Part I §0 fixed outgoing inverse and finite boundary regularity; §2 full Green/Poisson transpose, source normal and far-field kernel. No generic-transversality theorem is needed by N47 |
| 3079f11ab880c409 (A36) | Entire S | Entire P, §§1–9 | Weak incoming surface-source construction, jump/transpose conventions, real trace dual and actual off-root scalar. This finite-body result does not replace N47's new endpoint adjoint |
| 91c17995419db195 (N37) | Entire S | P lines 701–980: §6e, §§7–9 and the opening source-status note | Exact i/4 phase coefficient, complete observation family, fixed-body/fixed-profile sequence and its explicit cost/scope restrictions |
| edce6d1507222d53 | S lines 1–120, including all of part 1 | P lines 1–110, 238–410, 525–555 | Complete exterior source/Green conventions, material normal, FF4 coefficient k/(16π²) and retention of original incident work |
| edd0edcc980e8fcc (R35) | Entire S | P lines 295–460 and 550–615 | Actual accepted same-Y observation construction and the distinction between its retuned branch and N47's unretuned response. No independent reading of all its nonlinear calculus is claimed |

The native responses confirm these fact IDs even when their frozen mathematical
strings still contain AUTHOR_UNVERIFIED headers. In particular R35 is now
accepted as edd0edcc980e8fcc. N47's unchanged historical R35 wording is not the
current status of that predecessor, and is not a mathematical premise needed
for N47's independent norm comparison.

No reading credit is borrowed from old sub61 sessions, the author, main, or
another helper. No full fresh reading of N46, R2B33, R16, R17, N41, or the
Rethlas library is claimed. N46/R2B33's mathematical uses were checked in the
entire new N47 proof, where they are reconstructed internally. Prior accepted
and historical results keep their precise scopes; old rejections are unchanged.

## Exact primary analytic input personally read

Costabel–Dauge–Nicaise, *Corner Singularities and Analytic Regularity for
Linear Elliptic Systems, Part I: Smooth domains*. Read the existing primary
text copied from workers/stage11n/downloads/CoDaNi_Analytic_Part_I.txt:

- Lines 1–70: title, authors and nature of the Part I source.
- Lines 4380–4435: Definition 2.2.31 and the boundary covering condition.
- Lines 4710–4840: local H² estimate (2.47), nested estimate (2.48) and its proof.
- Lines 5300–5625: Propositions 2.6.6–2.6.7, Remark 2.6.8, and the entire
  Theorem 2.7.1 and proof through (2.71), including (2.68).

The relevant printed pages are 87–88, 94–95 and 103–107. The primary text,
not a search snippet or the author ledger, supplied the actual estimate and
its dependence on the local H² constant, inverse normal coefficient, analytic
modulus and fixed chart radius. The saved PDF is bound for provenance; this
review read its existing text extraction, not newly rendered PDF pages.

PDF SHA-256: 768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c.
Text SHA-256: 6fabd500ec077fde65bed97205d8ce69dd20e081b5bbc8f5fcdb7bf9ccd6088e.

A fresh web open of the author's named PDF URL timed out. No fresh web
retrieval or arXiv-version verification is claimed. The existing primary
source was fully available at the exact required sections. The related
arXiv:1002.1772 paper is not substituted for that input and was not reread.

## Transport and final preservation checks

Direct gm_get calls failed because the session MCP project binding was absent;
the absolute project selector is also not a supported selector format. The
first CLI recovery call without a project binding failed. A call from the
helper home was refused by the CLI's directory rule. Read-only recovery used
the native `pharos mcp-call` from this project's root with an explicit
PHAROS_PROJECT_DIR for this same project. No role/model/account configuration
was changed, and no verifier or additional research actor was started.

GM_FRESH.json was obtained at approximately 10:21:54 UTC. The seven accepted
facts were retrieved at 10:22:14–10:23:44 UTC. GM_FINAL_READBACK.json preserves
the final fresh readback. The complete entry, status and evidence remained
unchanged. Every live S/P/RESULT/SOURCE_READINGS/SELF_AUDIT file and the live
natural report were compared byte-for-byte to the saved reading copies after
reading; all comparisons passed. BINDING.json and SOURCE_SHA256SUMS record
the artifact checks. Hashing/JSON extraction are document binding, not a
mathematical computation or verifier verdict.

Only this review and its binding artifacts were written. No candidate repair,
new lemma, N48 derivation, gate, mathematical computation, new actor, private
worker-memory access, strategy/fact edit, upload, external message, Goal/model/
account/2D mutation, or automatic successor was undertaken.
