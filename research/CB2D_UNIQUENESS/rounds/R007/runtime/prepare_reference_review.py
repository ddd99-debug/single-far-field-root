from pathlib import Path
import hashlib,json,datetime,shutil
ROOT=Path(__file__).resolve().parents[1]
F=ROOT/'reviews/reference/frozen_v1';G=ROOT/'native/R1'
assert not F.exists();F.mkdir(parents=True)
name='A002_FULL_SOURCE_REFERENCE_TRANSPORT.md';b=(ROOT/'native/A/results/R007_A'/name).read_bytes()
assert b'## 7. Reproducibility' in b and b'**Terminal verdict: CHECKPOINT.**' in b
(F/name).write_bytes(b)
manifest={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'author':'A','stage':'A_002','author_may_be_finishing_packaging':True,'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'review_scope':'complete original-source reference continuation, additive splitting, two-wall entire transition and precise local/global limits; no full M candidate'}
(F/'FROZEN_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
shutil.copytree(F,G/'input/frozen_reference_v1')
shutil.copytree(ROOT/'results/frozen/B_001',G/'input/inbox/B_001')
prompt='''# CB2D-R007 independent reconstruction of a new mature source theorem

Resume the same nonauthor R1 session and original problem cb2d/CB2D-R001-20261016. Read AGENTS.md and input/RUN_CLOCK.json, initialize/read native memory, and append the actual new review. Your completed contact review is immutable; write new *_002 files. Do not read outside this workspace or spawn a model, alter Goals/services, publish Git, or call whole-problem verification. The unchanged HARD_END is 2026-10-18T21:21:40.818543Z; soft handoff 2026-10-18T16:45:00Z is not a minimum duration. Use the authorized gpt-6-astra/ultra. This is a limited mature source-object review, not one of the two full-chain reviews required for any later complete M/N2 candidate.

Before reading, verify input/frozen_reference_v1/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md against its frozen manifest. The exact version is bound there and not whatever the author later changes. Read it in full. The full B001 proof it compares is in input/inbox/B_001. Your old A001 review does not automatically accept A002, whose proof is source-specific and does not assume graph extension. No C challenge or new author response has been supplied; save FIRST_REPORT_002.md and SHA256 before reading any such response. Preserve this first report even if later repairs are needed.

Independently reconstruct, adversarially:
1. Full original N2b internal identity U_f^ii=0 and the fixed-cut w jump. Does the chosen u->P lift truly have zero characteristic trace at bar(a*) uniformly on compact interior z sets, with all E/J/log, density and actual period terms kept? Check the limit of the Goursat formula, integration by parts, continuous endpoint and z derivatives without assuming analytic geometry or density.
2. The claimed entire-in-z extension of U_f^ie, for BOTH physical phases and every prescribed finite path/lift in the other exterior coordinate. Check its stated growth, monodromy and joint holomorphy; distinguish pathwise uniformity from global sheet or endpoint bounds.
3. The additive splitting U_f^ee=X_f+Y_f. Reconstruct the entire other-coordinate boundary trace of Y, verify exact matching and the smooth-boundary Morera argument. Track fixed-cut shifts, separate coordinate turns, and the actual physical starting lift. No entire incident term or reference term may vanish without proof.
4. The original unit-plane asymptotics and claimed constant linear independence. Verify they use the original full compact source estimate, not a divergent interior-mode exchange or an auxiliary illumination.
5. For two actual walls, verify period cancellation and the entire Helmholtz transition K_f from the cross-domain Cauchy construction. Does the argument really extend only the DIFFERENCE of reference fields? Check uniform bounds on the contour, domain overlaps, all phases, actual cuts, and the nonzero existing B_f example against an unjustified zero conclusion.
6. Recompute the full moving-endpoint system (4.5)-(4.7), the two distinct rank determinants, and all degenerate cases. Test whether any statement actually forces graph continuation or excludes original angular mixed mass. The target is an accurate theorem/scope verdict, not an extra determinant condition.

Read the exact bearing historical bodies in full, or explicitly hash-reuse those already fully read in this same review session, and maintain READ_LEDGER_002.json. At minimum pay the unchanged N2b, full product source/growth, and any prior symbol/phase or measure interface actually used. Preserve original p, actual q_-/q_+, both phases and full walls, all resonances, sheet numbers/endpoints and hidden fluid. Do not strengthen R005 C's prior scoped audit. The inherited witness uses the same actual source/S/original mu; local continuation cannot silently replace that measure or surface.

Save results/R007_R1/FIRST_REPORT_002.md, FIRST_REPORT_002.sha256, FIRST_REPORT_FREEZE_002.json, REVIEW_SCOPE_002.md, RESULT_002.md, READ_LEDGER_002.json, STATE_DELTA_002.json, DEPENDENCY_GRAPH_002.mmd and CHECKSUMS_002.sha256. Give the exact first unsupported line if any. If the frozen local/source theorem passes, report only its scoped AUDIT_FINDING_ONLY; no complete M/N2/CB2D is claimed by the author. Any genuinely new repair proof you supply is reviewer-authored and not independently accepted by your own review. Return a checkpoint; do not end the overall round.
'''
p=ROOT/'input/prompts/R1_REFERENCE_002.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
(ROOT/'runtime/REFERENCE_REVIEW_PREPARATION.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'existing_nonauthor_role':'R1','new_author_memory_or_response_supplied':False,'frozen':manifest,'max_concurrency':4},indent=2)+'\n',encoding='utf-8')
print(json.dumps(manifest))
