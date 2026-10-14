# Reading, exposure and identity ledger

Checker sub48; activation 20261014T075449Z; execution backend PHAROS.
This is a bounded helper audit, not a new main/Goal or native verifier turn.
All paths below are relative to the stage root unless prefixed `project:`.
Hashes are recorded verbatim in INPUT_HASHES.sha256. That checksum file is
checked from the stage root, not from this subdirectory.

## Sequence and firewall

1. Read the original project PROBLEM.md, operator preferences / current-stage
   identity, current MAIN_INSTRUCTIONS and fixed current TASK physical scope.
2. Read ONLY the separate ENDPOINT_STATEMENT.md as endpoint mathematics,
   together with the four explicitly allowed accepted inputs and binding
   metadata. Native overlap/get failures occurred during this phase.
3. Wrote the complete independent reconstruction and prospective failures.
   Freeze time: 2026-10-14T10:45:58Z. File mtime confirms
   2026-10-14T10:45:58.050838488Z. Frozen SHA-256:
   ae79a8698bab76c59fd354eb2d2558dc208bad7d88737ae6cb7154c397c46b80.
4. Only then copied/opened the author endpoint proof. The snapshot mtime is
   2026-10-14T10:46:07.686986994Z. Read all 815 lines in the exact ranges below.
5. Read the complete associated source ledger and permitted accepted-input
   provenance ledgers; independently regenerated F4 in written algebra.
   Checked the 13151e terminal receipt, verifier report and full-byte binding.
6. Wrote the whole audit, result, gap/clarification list and this ledger only
   inside independent/B_endpoint_01/. No author manuscript was changed.

The pre-freeze endpoint-proof firewall was maintained. The standalone
statement itself gives a detailed roadmap; therefore the correct label is
**statement-informed independent reconstruction**, not OS isolation or
ignorance of the proposed mechanism. After step 4 this checker is exposed
to the author proof and does not call that later comparison blind.

The permitted accepted zero-arc proof 13151e was read before freeze, as
explicitly authorized. It is not the endpoint theorem. No B04 content,
other endpoint checker report, main endpoint note or private worker memory
was opened. The original generic OPERATOR.md included unrelated historical
operator mathematics; its combined output was truncated and is not claimed
as a full current mathematical source reading. This incidental exposure
contained no endpoint author proof. Initial filename discovery listed
historical same-project stage paths; those historical manuscripts were
not opened. No other project or C064 source was read.

## Exact semantic reading ranges

| Object | Exact displayed ranges | Phase / completeness |
| --- | --- | --- |
| project:PROBLEM.md | Entire cat output | Before freeze; complete fixed physical target |
| project:OPERATOR.md | Combined cat output, truncated | Before freeze; preferences/current identity purpose only; not a full semantic read of its historical notes |
| project:LIVE_STAGE.json | Entire JSON in combined output | Before freeze; complete identity and timing |
| control/MAIN_INSTRUCTIONS.md | 1–44 | Before freeze; complete |
| materials/task_packet/TASK.md | 1–137 | Before freeze; complete |
| authors/B/round02/ENDPOINT_STATEMENT.md | 1–148 | Before freeze; complete; later exact snapshot |
| baseline/ENTRY_FACT_BINDINGS.json | 1–511 | Before freeze; complete binding metadata |
| control/MAIN_FACT_BINDING_13151E.json | Entire numbered output | Before freeze; complete |
| control/MAIN_FACT_BINDING_13151E_SOURCE_PACKAGING.json | 1–16 | Before freeze; complete |
| source_snapshot/e134fee5ad2d6fa8_SP.md | 1–646 | Before freeze; complete S/P including its source appendix |
| source_snapshot/2c98210dc59fde04_SP.md | Initial 1–440 combined output partly truncated; then 320–650 and 650–863 | Before freeze; all 1–863 recovered/read |
| source_snapshot/352e15c5acb74e86_SP.md | Initial 1–440 combined output partly truncated at beginning; then 1–165, 440–660, 660–874 | Before freeze; all 1–874 recovered/read, including the initial displayed 166–440 |
| source_snapshot/13151e527ea18cb0_SP.md | 1–350, 350–720, 721–1089 | Before freeze; complete |
| source_snapshot/ENDPOINT_TRANSFER.md | 1–360, 361–620, 621–815 | After freeze; complete |
| authors/B/round02/SOURCE_READINGS.md | 1–139 | After freeze; complete source ledger |
| authors/B/round03/INHERITED_SOURCE_READINGS.md | 1–132 | After freeze; complete accepted-input provenance ledger |
| authors/B/round03/SOURCE_READINGS.md | 1–131 | After freeze; complete accepted-input provenance ledger |
| project:fact_graph/facts/13151e527ea18cb0.md | 1–24 shown for front matter | After freeze; mathematical S/P already read completely via authenticated native extraction |
| authors/B/round03/NATIVE_TERMINAL_RESPONSE.json | Entire 16-line JSON | After freeze; complete receipt |
| project:verifier/runs/20261014T095612Z_34400cd4fb43/verification.json | Entire 9-line JSON | After freeze; complete accepted-input verdict/report |

The source_snapshot paths in the table are inside this audit directory.
The extracted S/P texts are exact `.structuredContent.result.statement`
followed by `.proof`, decoded with jq and one output LF per field.
For 13151e these recover the separately frozen round03 S/P exactly.

I also read the deployment skill
`/home/ddd/src/Pharos/agents/skills/main/math/assessing-genuine-mathematical-progress/SKILL.md`
in full. Its progress criteria are applied to the audited endpoint object.
Its broader route-board and delegation workflow is superseded here by the
explicit single-checker, no-children and independent-directory-only scope.
No additional worker/helper was launched to apply the skill.

## Retrieval calls and overlap limitation

Attempted once, with project NAME (never absolute path):

    fact_search(project="cb-uniqueness-20261010t153933z",
      query="endpoint zero twist source rank conormal phase orthogonal",limit=8)

Result: `Error executing tool fact_search` with isError=true.

Attempted one with_proof=true fact_get for each of:
e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86,
13151e527ea18cb0, using the same project NAME.
Every call returned `Error executing tool fact_get` with isError=true.
No alternate convention, absolute selector, install, model/account change,
service restart or repeated failing retrieval was attempted.

The initial jq field probe incorrectly selected top-level statement/proof
and returned two nulls. Inspecting JSON keys located structuredContent.result;
subsequent extraction used that path. This was a local read-only JSON
shape correction, not another failed native call or an incomplete proof
silently treated as complete.

Fallbacks used exactly as authorized:

- baseline/native/e134fee5ad2d6fa8.json
- baseline/native/2c98210dc59fde04.json
- baseline/native/352e15c5acb74e86.json
- control/MAIN_NATIVE_GET_13151E.json

The first three decoded S/P hashes equal the corresponding entry in
ENTRY_FACT_BINDINGS.json, and the CURRENT actual graph hashes also match.
The endpoint result is absent from the scopes of those four reviewed input
statements. However, the failed native search is a real limitation:
no exhaustive fresh graph search or world-novelty conclusion is claimed.

## Accepted-source authentication

For 13151e, actual current files match every listed binding hash:
round03 STATEMENT, PROOF, NATIVE_REQUEST, NATIVE_TERMINAL_RESPONSE,
current fact graph file, verification.json, full verifier log, and full
MAIN_SOURCE_GET_C503.json. Data-only jq/cmp checks show:

- request S and P equal the frozen files byte for byte;
- native S/P plus exactly one terminal LF equal those files;
- the FULL S and P strings occur in the current graph and full verifier log;
- the FULL source evidence is exactly S + one separator LF + P;
- source ID and request source ID both equal c5035046c0a724be;
- request and native predecessor lists agree with the graph's three IDs;
- external_refs is empty;
- receipt accepted=true with the exact ID, no write_error;
- verifier verdict correct, errors/gaps empty.

The source awareness entry itself still has kind proof_attempt, status
unverified and null fact_id. This is disclosed historical metadata; the
separate native receipt and graph bind the accepted fact. No metadata was
edited to manufacture acceptance.

The full 355,060-byte verifier log was hashed and checked for complete
payload containment, NOT semantically read line by line. The same distinction
applies to raw source JSON used for byte equality. Mathematical reading was
of the exact recovered full S/P, with the range record above. No unseen
log argument or previous checker opinion is a mathematical premise.

## Action and scope record

Mathematical verification was written reasoning. No computation job, inline
mathematical script, numerical probe, symbolic engine, heavy tier or existing
computation rerun occurred. SHA-256, jq, cmp, file copying and text writing
were only provenance/data handling. No physical geometry, counterpair,
root/radius/donor construction, added observation or source prescription.

No fact_submit, workers/helpers/children, model/service installation,
Git/publishing, account/model/API configuration or Goal change occurred.
All generated files are confined to this audit directory. The endpoint
statement and proof were rehashed after the audit to confirm unchanged
versions. The frozen reconstruction checksum was rechecked successfully.
