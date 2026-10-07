from pathlib import Path
import hashlib,json
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_007'
index=json.loads((lane/'VERIFICATION_INDEX.json').read_text(encoding='utf-8'))
accepted=[r['packet'] for r in index['accepted_packets']]
assert accepted==['scale_identity_v1','physical_variations_v1']
frozen=json.loads((lane/'FROZEN_CHECK.json').read_text(encoding='utf-8'))
assert frozen['prior_file_count']==535 and not frozen['changed_or_missing']
arrow='Exclude, or exactly realize, an isolated original physical same-data pair compatible with the proved scale, rotation and boundary-moment constraints.'
state={'problem_id':'relay001/main','continuation':'007','terminal_verdict':'CHECKPOINT','RH_MODE':'RETHLAS_ONLY','model_policy':'gpt-6-astra / ultra','effective_backend_mapping':'UNVERIFIED','history_visibility':'same history-aware independent A native lead; one sequentially reused bounded helper; exposure records preserved','original_goal_resolved':False,'original_target_modified':False,'native_accepted_packets':index['accepted_packets'],'prepared_not_separately_run':['stress_identity_v1','rotation_helper/v1','rotation_helper/v2 (complete proof embedded in physical_variations_v1)'],'auxiliary_diagnostic':'stress_helper/CURVED_CIRCULATING_FORCE_COUNTERTEST_v1.md; author-side exact diagnostic, not an original pair or a carrying premise','first_open_arrow':arrow,'prior_files_checked':535,'prior_files_changed':0,'git_github_control_goal_or_B_mutations':False,'output_root':'results/relay001/main/continuation_007/'}
state['prepared_not_separately_run']=['stress_identity_v1/blueprint.md','rotation_helper/blueprint.md','rotation_helper/blueprint_v2.md (complete proof embedded in physical_variations_v1)']
(lane/'STATE_DELTA.json').write_text(json.dumps(state,indent=2)+'\n',encoding='utf-8')
(lane/'DEPENDENCY_GRAPH.mmd').write_text('''flowchart TD
  Target[Original fixed k,d coefficient-one plane problem] --> Phys[Actual smooth Dirichlet scattering]
  Phys --> Param[Full analytic parameter and outgoing proofs]
  Phys --> E[Unbounded common exterior and fixed rough bounded region]
  Param --> Mass[Separate exterior Green identities: L_F A = 2kQ]
  Phys --> Stress[Conjugated and unconjugated plane stress moments]
  Mass --> Scale[Exact fixed-frequency common scaling]
  Stress --> Pressure[Arbitrary-contact relative pressure = 2k²Q]
  E --> H10[Distance cutoff and Dirichlet weak equations]
  H10 --> Simple[All-pair nonzero first frequency derivative]
  Simple --> ScaleAll[All-pair first-order common-dilation separation]
  H10 --> Jets[Independent plane jets and cube projection]
  Jets --> Rot[Finite common-rotation order]
  Jets --> Events[Finite matching frequency-direction event count]
  Events --> Similarity[Exact local common-similarity classification]
  Scale --> V1[Fresh native scale packet correct0/0]
  Pressure --> V2[Fresh complete physical variations packet correct0/0]
  ScaleAll --> V2
  Rot --> V2
  Similarity --> V2
  V1 --> Open[Isolated original physical pair still unexcluded]
  V2 --> Open
  Aux[Preserved auxiliary stress countertest] -. no proof premise .-> Diagnostic[Full plane force law rejects its regime]
''',encoding='utf-8')
result='''# Continuation007 result

Terminal verdict: CHECKPOINT

The original unrestricted fixed-plane uniqueness or exact distinct physical same-data pair remains unresolved. New research is confined to this continuation; all 535 captured prior files are unchanged.

## New exact original-class results

1. Every hypothetical distinct same-data pair separates to FIRST ORDER when both obstacles are uniformly dilated at the originally prescribed k,d. This includes arbitrary crossings, contacts and pockets, and does not require nesting or a sign for the relative field intensity. The proof excludes a Dirichlet generalized-eigenfunction chain on a fixed bounded zero-trace region.
2. For any common rotation axis not parallel to d, the first nonzero response has order at most floor(M/2), where M is the explicit enclosing-cube Dirichlet count at k². A multiplicity bound also controls distinct matching frequency-direction events in any bounded frequency range. Consequently, near the identity, common similarities preserve equality exactly when their scale is1 and their rotation fixes d; translations are unrestricted. This classifies local persistence and does not exclude the original isolated coincidence.
3. Exact plane-specific boundary pressure and complex normal-derivative moments, together with the all-pair identity L_F(A)=2kQ, connect field intensity, full far-field derivatives and common geometric scaling. For a proper nested pair Q is strictly positive and yields explicit lower bounds. A separate smooth-domain argument covers rough differences without adding geometric hypotheses.

Complete new proofs are in [physical_variations_v1/blueprint_verified.md](physical_variations_v1/blueprint_verified.md). The independently submitted earlier mass/scale proof is in [scale_identity_v1/blueprint_verified.md](scale_identity_v1/blueprint_verified.md).

## Verification and failed attempts

Both fresh native8093 packets returned correct with zero critical errors and zero gaps. Exact complete requests, entire raw responses, unchanged structured reports and byte-identical verified copies are preserved. The combined packet includes every carrying source proof in full; COMPLETE_PACKET_AUDIT.json checks their embeddings and hashes. These are scoped author-side checks, not final nonauthor certification or original-goal verification.

The silent-source-to-incoming-regularity implication did not close. Translation stress transfers through a zero shell and supplies no contradiction. An auxiliary curved circulating field was preserved solely as an attempted falsification of a weaker stress bridge; its full plane-force mismatch is explicit. It is not a selected finite-mode construction route, a physical plane-wave pair, or a dependency of the accepted proofs. Exact rational algebra code and raw output remain available. The prepared stress and helper versions are preserved without invented standalone verifier verdicts.

## First open arrow

ARROW

Finite-order isolation and a nonzero derivative do not imply that a coincidence is absent. No global original-target blueprint_verified.md or exact original pair has been produced. Previous results, source packets, rejected paths, targets and certificates remain frozen; no control, Git/GitHub, B, runtime or Goal state was changed.

## Reproducibility

Run audit_complete_packets_v2.py scale_identity_v1 physical_variations_v1 with the existing authorized Python for exact request/report/embedding checks. The earlier audit script and its actual schema-mismatch failure are preserved in audit_complete_packets.py and packet_audit_raw.json; the successful replacement audit did not modify a submitted proof. Run freeze_audit.py verify for the prior-file audit; run neither old-continuation script nor an installer. CHECKSUMS.sha256 inventories this continuation. RESEARCH_ATTEMPTS.md, SOURCES.md, EXECUTION_LOG.md and native memory preserve the derivations, exposure and execution record.
'''.replace('ARROW',arrow)
(lane/'RESULT.md').write_text(result,encoding='utf-8')
resume='''# Resume continuation007

Terminal verdict: CHECKPOINT

Same independently initialized history-aware A native lead. RH_MODE=RETHLAS_ONLY. Every model role retained gpt-6-astra/ultra policy; effective backend mapping remains UNVERIFIED. The parent reused one bounded helper sequentially, with no descendants. This completed continuation is frozen for later work.

Read RESULT.md, RESEARCH_ATTEMPTS.md, SOURCES.md and the COMPLETE accepted physical_variations_v1 proof. The current authorization was data/relay001/continuation_007.md; immutable target remains data/relay001/original.md. Original full uniqueness or an exact same-plane physical pair is unresolved. Do not edit earlier files or canonical control/Goal/GitHub/B.

Fresh native correct0/0 packets: scale_identity_v1 and physical_variations_v1. The latter includes full scale/stress and expanded helper proofs, not previous verdicts as premises. Prepared stress_identity_v1 and helper rotation versions were not separately sent to the service. Complete requests and real unchanged outputs are preserved. The auxiliary adjacent-mode stress test is an author-side diagnostic only, not a selected finite-mode route or a carrying premise.

The strongest new step is ALL-PAIR first-order common-dilation separation. The bounded region A=G_D minus closure(E) handles pockets and crossings; if both field and frequency-derivative differences matched, U and dot U would form an impossible self-adjoint Dirichlet Jordan chain there. This removes the earlier need for positive relative mass Q. The new rotation-jet proof gives order<=floor(M/2), counts matching events below any frequency cap, and classifies local common similarities: only scale1, rotations fixing d and arbitrary translations preserve a hypothetical coincidence. These are conditional local-isolation results, not a full uniqueness proof.

Do not restore the silent-source incoming-regularity implication, infer uniqueness from transversality, impose positivity on a general signed Q, or substitute auxiliary Herglotz incidence for the coefficient-one plane. Do not duplicate the controller's complete second-order complex-dipole Borel/output-degree attack.

First open arrow: ARROW

535 prior files were checked unchanged. The final manifest and verification index identify the exact frozen artifacts. Native memory contains the direct attempts, countertests, branch changes and unchanged actual verifier reports under problem_id=relay001/main.
'''.replace('ARROW',arrow)
(lane/'RESUME.md').write_text(resume,encoding='utf-8')
print(json.dumps({'terminal_verdict':'CHECKPOINT','accepted_packets':accepted,'prior_files_unchanged':535,'original_goal_resolved':False}))
