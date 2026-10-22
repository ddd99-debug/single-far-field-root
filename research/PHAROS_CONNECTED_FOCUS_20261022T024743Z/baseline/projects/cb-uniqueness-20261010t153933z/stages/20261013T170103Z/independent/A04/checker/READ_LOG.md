# Honest read log — A04 checker sub42

Role: fresh native Pharos nonauthor helper; AUTHOR_EXPOSED_NONAUTHOR_RECONSTRUCTION.
Advice only. No author, main, verifier, helper/descendant or fact_submit role.
Stage: stages/20261013T170103Z in project cb-uniqueness-20261010t153933z.
Launch record: 2026-10-13T20:19:31.348429UTC. First clock tool: 20:19:42UTC.
2700-second deadline: 2026-10-13T21:04:31.348429UTC; stage allstop unchanged.
First concrete formula/check saved at 20:20:37.923UTC (filesystem timestamp).

## Source identity and access

One live mcp__pharos__fact_get call was attempted, with fact_id
49bf9327e2f93d1d, project cb-uniqueness-20261010t153933z, with_proof=true.
It returned isError=true and only `Error executing tool fact_get`.
The exact response is saved as MCP_FACT_GET_FAILURE.json. There was no retry
and no claim that this call supplied a statement or proof.

Fallback was the ACTUAL current project's fact_graph/facts/*.md, copied into
sources/predecessors. No baseline/native payload or another actor's reading
claim was used as a substitute. The fact IDs were supplied as accepted;
this checker does not create an independent native acceptance receipt.

* 49bf9327e2f93d1d.md: ALL 1007 lines, statement and complete proof.
  Initial whole-file tool output was truncated and is not credited as a full
  read. It was followed by two untruncated complete ranges, 1–520 and 521–1007.
  SHA256 0fd512fd6dd79d7e49eaa9f1a2bc82f662ee8e2751e738229d5a30153f23095a.
* 5c672a0e2a039ba2.md: ALL 884 lines, statement and complete proof,
  untruncated ranges 1–455 and 456–884. This includes the original own-fluid
  entrance, all forcing terms, finite boundary order scope, real constant
  elimination and source signs.
  SHA256 4b500b532b527c4af7141cb7c25982d77143dd7ac505c86a82feceded8671c7e.
* edce6d1507222d53.md: lines 1–260 and 292–1093 read in full. These include
  statement parts 1–3 and the COMPLETE carrying proof Sections 0–5 for the
  general own-obstacle source identity. Lines 261–291 and 1094–1796 were NOT
  read. Its special circle, equality classification, later norm/collar results
  and their predecessor are not premises of this audit.
  SHA256 ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c.
  Its external PDFs were not independently reopened; the cited accepted
  general statement is the input, not a new literature verification.

PROBLEM.md and OPERATOR.md were read at the project root. The targeted current
user assignment and control/A04_NONAUTHOR_QUESTION.md were read, as was the
current A04 author task for scope. No worker-local memory or other project
was read. The source inventory was restricted to this project.

## Initial author snapshot, copied 20:20:12UTC

PROOF.md did not yet exist at this first snapshot. The following were fully
read from the preserved sources/initial files, without truncation:

| File | SHA256 |
| --- | --- |
| STATEMENT.md | b1b862995a342b6cbedc8babf3c4ebe1eeba8726e367f54cd7f3c9aa72dc28e1 |
| FIRST_FORMULAS.md | 49332f01772b29da286fa8458afb6092d8ef6dd6d9daa8d0ba92b5dd4d206ef2 |
| HIGH_COEFFICIENTS.md | cae5878a95e933a06db5d1492552b9a24b49367faf92d7b57b2258853b76dd22 |
| COEFFICIENT_CERTIFICATE.txt | 900f03758dfec067ea07478f18f23e78d250a1f4bfad4f651903c4681e7387e6 |
| MAIN16_TWO_TERM_PERIOD_CONSUMER.md | 9641fa64d5346125321e37e0b96961bfe56386c3dda48ae2dbb1c01f3748d06b |

Main16 was exposed advice, never a predecessor or a correctness premise.
The actual consumer was reconstructed independently.

SOURCE_CURRENT_TEST.md and FULL_POLE_EXPANSION.txt were copied initially but
read fully later from byte-identical preserved versions; copying was not
counted as reading. Initial MAIN_FEEDBACK.md and READING_AND_DEPENDENCIES.md
were copied but NOT read or used. Their exact versions are in
INITIAL_SHA256SUMS.txt.

## First available full proof, copied 20:24:17.143UTC

sources/proof_first_available/PROOF.md had 518 lines / 22,428 bytes.
SHA256 7ea9c04cb9db0d4734b5e0446f22b9aaf410311d34395fd66d6cafeefe3da425.
It was actually read in FULL in ranges 1–290 and 291–518. Its availability
was not treated as a read. SOURCE_CURRENT_TEST.md was read in full in the
same reading operation. Its hash was unchanged from the initial snapshot:
42929f8503fe6fd8da4df83444aed50e38150bd4364f3313c4453da5ebeea37a.

FULL_POLE_EXPANSION.txt (both lines, 12,123 bytes) was subsequently read in
full. SHA256 410079523bcde30b5ca47c2f9f47819741da684eb3a05598391eb07c1ea413cf.
This entire expanded polynomial was independently reconstructed from the
accepted recurrence and compared exactly, not adopted from the author's
computer output. The first-available manifest binds every preserved file.

## Later frozen author version, copied 20:30:40.517UTC

PROOF.md changed to 530 lines / 22,944 bytes, SHA256
f04c5079b2ffa9ac7a360553776e1b92834e1a178dc1305949d77938fb4b5014.
The COMPLETE diff against the already fully read 518-line proof was read.
It adds exactly (i) the signed divided-difference formula and (ii) the caution
that odd-parameter residue tags are algebraic and must remain distinct.
The rest is byte-identical. Both additions were checked. Thus the mathematical
content of the entire 530-line version was read via full prior body plus
complete verified diff; it was not silently assumed unchanged.

The following whole package was preserved and inspected:

* WHOLE_PROOF.md, 699 lines / 48,416 bytes, SHA256
  19d474ac32cd75b97c6facdb4db48d817e942d96c95f6899d0b46c543ff2c386.
* FROZEN_OBJECT.json, SHA256
  e0ece1010932ce3a96c53d1a856843f5d174379d5fb6eea825ac57c42fb77bbd.

The WHOLE proof was read by its complete already-read source components
plus its actual wrapper and boundary text. This is verified content identity,
not the author's claim of assembly: extracted WHOLE lines 15–544, 550–568,
574–575 and 581–696 were independently hashed and matched, respectively,
the full current PROOF, coefficient certificate, full pole expansion and
source companion hashes above. All intervening wrapper/boundary text was
read. No mathematical appendix is unread in this frozen version.

Actual JSON readback with jq found:

* statement string SHA256 b1b862995a342b6cbedc8babf3c4ebe1eeba8726e367f54cd7f3c9aa72dc28e1,
  exactly the standalone STATEMENT.md;
* proof string SHA256 e3754b4dab8d69da9577323ac2a601ca2304f392f670875c49f2d99ae48b0193;
  adding jq's one LF yields the WHOLE_PROOF.md hash above;
* predecessors 49bf9327e2f93d1d and edce6d1507222d53, external_refs empty,
  source_id e33004c7d0ad5dd8. This is author payload metadata, NOT acceptance.

FIRST_GAP_AND_REVIEW.md and COMPUTATION_AND_READBACK.md in this snapshot
were read in full as context, not as evidence that another actor's checks
were correct. MAIN_FEEDBACK.md and READING_AND_DEPENDENCIES.md in this
snapshot remain unread and unused; all their versions are preserved in
FROZEN_2030_SHA256SUMS.txt. STATEMENT, FIRST_FORMULAS, HIGH_COEFFICIENTS,
certificate, full pole and source companion had unchanged content.

At 20:36:36UTC the live author STATEMENT, PROOF, WHOLE_PROOF and source
companion hashes still matched this snapshot. The audit binds these exact
versions; future author edits do not become read by implication.

## Independent algebra and its limits

The exposed author script computation/stage11a_round04_highcoeff.py was
read fully (the 1–260 read covered the entire file) but was NOT run/imported
as the independent check. The checker wrote its own normalized epsilon=1/n
recurrence, including complete operators and wall sums. That run and a
separate finite pole recurrence were executed ONLY through native
`pharos compute`, DEFAULT, with CPU120s/RAM1GiB caps per script.

Three actual invocations occurred: one successful high-coefficient run;
one pole run with a header-parser error after its algebra; one corrected
successful pole run. The failed script/log are preserved and no output from
that failure is credited as a completed check. No physical samples or finite-n
samples, geometry construction, root/radius/donor search were made.

The exact results are supporting algebra checks. Written finite recurrences,
truncation proof, complete groupings, Green identity, source factors and the
actual consumer are in the reconstruction files. This is neither a claim that
finite numerical tests prove an identity nor a native verifier decision.
No statement was submitted; no Goal/model/account/Git change, new helper,
descendant, external publication or follow-on task was made.

Final version check at 2026-10-13T20:42:52UTC: all three candidate snapshot
manifests and the computation manifest passed SHA256 readback. Live author
STATEMENT, PROOF, WHOLE_PROOF and SOURCE_CURRENT_TEST still matched the
reviewed hashes. This is the last candidate-version observation in this task.
