# Actual reading and tool ledger

Worker stage11n; execution_backend PHAROS; controlled round01.
First actual clock read: 2026-10-13 17:25:27 UTC.
Inherited stage T0: 2026-10-13T17:01:03.796838Z.
Inherited all-model stop: 2026-10-14T05:01:03.796838Z.
The first formula was initially written at 2026-10-13 17:35:13 UTC
(filesystem mtime before its completion addendum), within the requested
45-minute window. No clock, Goal, account, model, or stage was changed.

## Assignment and fixed packet

All four stage task_packet files were read in full. Output which was
truncated by an aggregate tool response was reread in smaller portions.

| File | SHA-256 | Read depth/status |
|---|---|---|
| worker TASK.md | 50f16a8bb4a459343596186b106b4e7a6990e2c0e7ec2b7e12efb4ef8780fe02 | complete assignment |
| task_packet/TASK.md | 1fa081379214d4563730cc482b06445a50127954f5e32b6776d7f19b68d2a999 | complete stage instruction |
| task_packet/MATH_TARGETS.md | 64a5eb21994aff89e614385b388067a1690b862f197618b48587c4e04014d2a8 | complete; N endpoint reconstructed internally |
| task_packet/SOURCES.md | 2fc763df911ec6eccfee5291feb20603c54af141a4209c00b91d23c036e4a08a | complete provenance and source status |
| task_packet/USER_START_INSTRUCTION.md | 970391faa9d9e28b6775659b3407e1ad286959a4412689a68b7cd5a9825c735e | complete original stage authorization |

SOURCE_INDEX.json was used for exact source identity. The old names
RESEARCH_REVIEW.md, SOURCE_MAP.json, materials/INDEX.md and
materials/INPUT_MANIFEST.json named in the inherited assignment were
not present in the supplied stage package or own worker directory;
no reading of those absent files is claimed. The supplied fixed
SOURCE_INDEX and source11/source12 provided the actual navigation.
AUTHOR_FOLLOWUP_N.md was absent on the initial check, subsequently
read in full, and rechecked at safe calculation boundaries. Its only
current direction at 17:51:10 UTC is the initial main source-reading
follow-up: complete same-e transfer, every m, normalized incoming
weights, no extra worker or submission.

## Mathematical source cone actually read

| Source | Fixed version | SHA-256 | Depth and authority |
|---|---|---|---|
| source11 FOUNDATIONS | cb3d24a12ba770941f11dcb6dbf1c13a84d0815f | 61b37bc7ab1a2ab005cb481a03968850359c892662d846c9c4f0dda7ca6e8f19 | complete navigation; not a fact |
| source12 COVERAGE | same fixed commit | 1e20015c520cb733572a406361eb66c6c6f378b8d3ef5182ecf825bfec02cb42 | complete historical coverage; not inherited reading credit |
| source14 N37 PROOF | a04bac7f1089b04db26615b25d0355a0743fa2b5 | adfd49b8a4ab6cc30945aead153770e6f794e6b01e8f981e59766aa67a0d2041 | all 831 lines, in three portions; AUTHOR_UNVERIFIED |
| source15 exact germ | 951a1ddf61c636f3f07cbeea3ba279670844c6c9 | 8fac8d55de6d66db0e8c9b4320de5f8e3fe69f950308f7b2942fbc9329690f3f | complete; AUTHOR_UNVERIFIED |
| source16 resonance/range | same fixed commit | a792b4395fe011bde3defbd25f8d1c35def3962e88026001f8bb5cb6038c2b49 | complete; AUTHOR_UNVERIFIED |
| baseline/native ccec61f8b1a236b2 JSON | accepted native fact_id | 58f478372d0d42c9ad968f43a51b3447c649213d4142518f4605d88023296227 | complete S/P; 1291 extracted lines |
| baseline/native 9777c4cd61c4e2fd JSON | accepted native fact_id | d0c5b49ca9bd9e0db44648a95b35062223618d7c09315bdf0f97018d0557e45a | complete S/P; 1086 extracted lines |

The initial ccec read was too large for one tool result, so the middle
and remaining sections were read in bounded line ranges. No missing
passage is being credited as read merely because it was fetched.

Current live fact_get(with_proof=true) readbacks succeeded after removing
the explicit project argument. The worker's automatic binding is to
cb-uniqueness-20261010t153933z. Canonical JSON comparisons of the full
live result objects with the authorized baseline are identical for
BOTH facts (cmp exit 0). Thus the baseline S/P reads are also reads of
the actual live S/P bytes. Predecessors: ccec has none; 9777 has ccec.

## Memory and literature retrieval

- Initial gm_search/fact_search/fact_get calls with an explicit project
  argument returned tool errors. They were not mathematical rejections.
- Automatic worker-bound gm_search/fact_search/fact_get/gm_add calls work.
  Native searches preceded the corresponding subgoal drafting.
- gm_get 8dc27445931c473b: complete evidence read, including the earlier
  all-four-wall flux and raw-Hankel failure, and its smooth-density-only
  logical countertest. This is awareness, not a premise.
- Other gm/fact search hits were scope summaries. In particular the
  cap-growth fact d3f5f9ce49d040a2 was recognized as related prior work,
  but its proof was not read or used. No claim of a new cap theorem.
- The withdrawn-source warning in expert_guidance/GUIDANCE.md was
  checked by targeted search. Old stage controls in that file are
  superseded by the fully read Stage11 packet. No withdrawn Liu result
  was adopted.
- search_arxiv_theorems was actually called for the spherical addition
  theorem. Its three returned matches did not supply the carrying
  formula; none was used. The search was not represented as an outage.
- The search-math-results fallback read NIST DLMF, current version 1.2.8,
  release 2026-09-15. Exact sections/formulas and their use are recorded
  in DEPENDENCIES.md. Definitions and neighboring derivation notes were
  read; no claim to have reread Watson's book proofs is made.

## Execution evidence and review limits

The installed `pharos` CLI was invoked. `pharos --version` is unsupported
by this installation and returned the parser's missing-command error;
`pharos doctor --help` confirmed the supported diagnostic interface.
An installed release number is **UNKNOWN** from the exposed CLI evidence;
none is fabricated. Native MCP calls, their accepted-fact readbacks,
and the gm publication receipts are actual PHAROS execution evidence.

Skills applied: query-memory, obtain-immediate-conclusions, direct-proving,
search-math-results, and construct-counterexamples. The last was restricted
to minimal logical tests of intermediate estimates, not a physical
counterpair or a new construction program.

No mathematical computation was run: every harmonic tail and estimate
in DERIVATION.md is a written all-degree calculation. Shell commands
were limited to file reads/writes, hashes, JSON comparison and CLI help.
No bare Python, numerical truncation, root search, helper, subagent,
external automation, or fact_submit call occurred.

No independent/non-author review occurred. The author checked the
material/shell signs, FF4 constants, all-m normalization, h_l denominator,
volume defect and both enclosing-sphere terms. These are author checks,
not verifier acceptance or a formal proof.
