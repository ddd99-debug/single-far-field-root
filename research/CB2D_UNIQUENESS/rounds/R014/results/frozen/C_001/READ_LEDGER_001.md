# R014 C — actual source and read ledger

Scope: current independent C context only. FULL means the indicated local
document was actually read in full. Reading a report in full does not mean
reading its referenced proof. PARTIAL identifies the exact supplied/read
portion. SUMMARY describes the nature of a document, not an upgraded
proof-reading claim. Hashing and line counting are metadata checks only.

All filesystem paths below are relative to the isolated current workspace.
No parent, home, global skill, other author, or external workspace file was
read. No P draft was received. All new writes are in results/R014_C/.

## Task and local skills

| Source | Actual read | SHA256 |
|---|---|---|
| input/USER_REQUEST.md | FULL, 61 lines | 8e3f23fa4fdd460b8672a7a77a2b88a1b5c7a2783381ce53d3d44f08d1aed281 |
| input/TASK.md | FULL, 155 lines | b8d1d300c0ada2d395be748838eb74bc6409a799985cb0f42e2135a28530f176 |
| input/MATHEMATICAL_TARGETS.md | FULL, 121 lines; interfaces treated as unaccepted probes | 3c00c831316a48397fa571836a089fbdbf8b3ce6efe785ddafb6ade5ea18eb0b |
| input/SOURCE_MAP.json | FULL, 103 lines; its earlier-context read labels were not inherited | a186dbb85adc311efe910b60f94faa10b3673f59cd32d1ed9594c23744562bff |
| input/PROJECT_BINDING.json | FULL, 16 lines; supplied receipt only, no Git/Goal lookup | 5c6b1a69692121507b37fbf21d75712f03c80bd5e5f00b0e4c00a880d60ab38e |
| input/RUN_CLOCK.json | FULL, 13 lines | b481940ae69d478a67a496b29d38e618f859136717ffb1585720d6f8d1435cd3 |
| input/HEALTH_COMPLETION_001.json | FULL, 63 lines; supplied unavailable-verifier/version receipt, not a new service check | 493ff509a366a5d86d5eb99a1abff0266bedf61eb62875dc4d2642208d47d1f2 |
| input/ENVIRONMENT_READONLY.json | FULL, 62 lines; supplied drift/status receipt, no service/config change | f21271e4637bb23a82c0ef4a56c1afb8ceb3e44f17d527642cdf055419e7ec0a |
| data/cb2d/CB2D-R001-20261016.md | FULL, 60 lines; old direction superseded only by current authorization | 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 |
| .agents/skills/obtain-immediate-conclusions/SKILL.md | FULL, 63 lines; persistence clauses overridden by current user contract | 3c5faa7b9bbd3caf842b11610380d0834542e8f251dfc01f0f515cce789a6b32 |
| .agents/skills/construct-counterexamples/SKILL.md | FULL, 80 lines; no prohibited memory/search invocation | d2ee4da4d4b9fcc66133e661f58eee8ab37da4df93d61eafa38abd80b13141d2 |

input/MANIFEST.json, INPUT_BINDING.json and EXACT_INPUTS.json were listed
by filename but not opened. Their contents are not asserted.

## Supplied mathematical references

All paths in this table are under
`data/cb2d/CB2D-R001-20261016.refs/`.

| Source | Actual read and use | SHA256 |
|---|---|---|
| R013_REPORT.md | FULL, 118 lines; SUMMARY/report of historical finite fiber and open scope, not full finite proof | ad8cdb2fe9f47bab2532ba0fabbb555fea55377789146fdf8b1aadc665bd6a9a |
| R013_REVIEW_SCOPE.md | FULL, 40 lines; historical scope only | 385b8bc1f377e031798f22a05ad8727aae83877901e703c3846c4a42d0a5cdac |
| R013_MAIN002.md | PARTIAL: lines 361–490, comprising all sections 8 and 9; section 9 conditional physical endpoint and annular remainder fully read; section headings indexed. Sections 2–7 full finite proof NOT read or used | 7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56 |
| C023_STATEMENT.md | FULL, 9 lines; 3D statement for dedup only, no C023 proof read | 1759072e9a60f69cd9ad0dd0d63c1e6845ed497216eb9dde106c11955726c19b |
| C093_RESULT.md | FULL, 49 lines; SUMMARY/report, not the 2,034-line carrying proof | 5d006fced9f156aa71f9994c87e7d1a04c8b8334e15f8ee447b9d2be5a6f2383 |
| C095_METHOD_MODULES_EXCERPT.md | FULL local excerpt, 483 lines, 60,819 bytes; PARTIAL relative to complete old proof; source ranges 1–30 and 1594–2044 | 76a0bda8bde4725d6d2d986560a06f68f2d1f1eea154559ffdc221cb1a745c13 |
| C095_EXCERPT_BINDING.json | FULL, 27 lines; local excerpt hash and bytes match | 02007aa6c8229e9db4351a26c59c2ea9c5c1549965b1437caee2d89f97f021cb |

The supplied C095 binding identifies the complete source as
`d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5`,
`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_095/phase089/revision/CORRECTED_PROOF_MINIMAL.md`,
2,044 lines, 243,835 bytes, full-source hash
`cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff`.
That full-source hash is a PROVIDED locator, not a locally recomputed hash
or a full-proof reading. The omitted central inverse is not load-bearing
here, so no missing submodule has been assumed.

R001_FULL_SOURCE.md and R001_ERRATA.md were listed but not opened.
The C095 classical degree citation and other historical paper references
were read only as part of the excerpt; their source papers were not fetched,
and their results are not used to assert a planar root.
The Stefanov–Uhlmann sandwich statement was read only in MAIN002 section 8;
its primary PDF was not fetched or imported to exclude any candidate here.

## Primary web reading in this context

Only NIST DLMF was used for current mathematical facts. Search results on
other domains, and the initial draft1 DLMF search hit, were not carrying
sources. No theorem-search MCP, alternative endpoint or model service was
called.

| Primary source | Exact material read | Use |
|---|---|---|
| [DLMF 10.2](https://dlmf.nist.gov/10.2) | Bessel ODE, J series, definitions/branches, real-axis outgoing asymptotic; 10.2.1, .2, .5 | Definitions and direct series derivations |
| [DLMF 10.5](https://dlmf.nist.gov/10.5) | Wronskians, especially 10.5.2–.3 | Actual q, nonzero H, positive outgoing flux |
| [DLMF 10.8](https://dlmf.nist.gov/10.8) | Complete integer Y series 10.8.1 and Y0 series 10.8.2 with conditions | Full large-order and small-radius estimates |
| [DLMF 10.19(i)](https://dlmf.nist.gov/10.19#i) | Conditions and formulas 10.19.1–.2 | Cross-check of independently estimated large-order tail |
| [DLMF 10.9.30](https://dlmf.nist.gov/10.9#E30) | Complete Nicholson identity and domain | Cross-check; required nu=0 identity proved in draft section 7 |
| [DLMF 10.32.9](https://dlmf.nist.gov/10.32#E9) | Complete positive K integral and domain | Cross-check of the kernel defined and differentiated in section 7 |

For these sources paper_id=NIST-DLMF, theorem_id=formula number,
arXiv_id=not applicable. No entire unrelated DLMF chapter is represented
as read. No external research paper was downloaded or used as an
unread carrying theorem.

## Preservation and operational notes

Old memory/search rejection and missing-persistence facts are retained as
given in the task. Current counts of calls to memory_init, memory_append,
memory_search, branch_update and search_arxiv_theorems are all zero.
No direct memory store edits occurred.

The early filename listing reported that results/R014_C did not yet exist;
the subsequent authorized patch created it. A metadata-only PowerShell
line-count/hash command had a parser error before executing and was corrected.
Neither is a mathematical failure or a permission/service bypass.
No mathematical numerical computation, optimizer or verification service
was run. All mathematical identities in the draft were derived analytically.
