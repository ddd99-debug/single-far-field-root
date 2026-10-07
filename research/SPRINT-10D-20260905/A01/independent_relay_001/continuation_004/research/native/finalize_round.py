"""Finalize only this lane after actual principal native reports pass.
Never edits prior rounds, canonical control files, branches, or Goal state.
"""
from pathlib import Path
import hashlib,json,shutil
from datetime import datetime,timezone

root=Path.cwd().resolve()
lane=Path(__file__).resolve().parent
assert lane==root/'results/relay001/main/continuation_004'
if (lane/'CHECKSUMS.sha256').exists():
    raise SystemExit('Round already finalized; preserve the existing archive')

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

checks=[]
for name in ['exposed_geometry_v1','global_reduction_v1']:
    p=lane/name
    report=json.loads((p/'verification.json').read_text(encoding='utf-8'))
    request=json.loads((p/'verification_request.json').read_text(encoding='utf-8'))
    vr=report['verification_report']
    if report['verdict']!='correct' or vr['critical_errors'] or vr['gaps']:
        raise SystemExit('Principal native check has not passed: '+name)
    assert request['statement']==(p/'statement.md').read_text(encoding='utf-8')
    assert request['proof']==(p/'blueprint.md').read_text(encoding='utf-8')
    assert report['statement']==request['statement']
    target=p/'blueprint_verified.md'
    if target.exists():
        assert digest(target)==digest(p/'blueprint.md')
    else:
        shutil.copyfile(p/'blueprint.md',target)
    checks.append({'candidate':name,'native_verdict':report['verdict'],
                   'critical_errors':0,'gaps':0,'proof_sha256':digest(target),
                   'report':(p/'verification.json').relative_to(root).as_posix(),
                   'evidence_scope':'author-side complete scoped native verification; no original-goal or final-nonauthor certification'})

baseline=json.loads((lane/'FROZEN_BASELINE.json').read_text(encoding='utf-8'))
changed=[]
for item in baseline['files']:
    p=root/item['path']
    if not p.is_file() or digest(p)!=item['sha256']:
        changed.append(item['path'])
if changed:
    raise SystemExit('Frozen files changed: '+json.dumps(changed))
frozen={'checked_at_utc':datetime.now(timezone.utc).isoformat(),
        'files_checked':len(baseline['files']),'changed':changed,'all_unchanged':True}
(lane/'FROZEN_CHECK.json').write_text(json.dumps(frozen,indent=2)+'\n',encoding='utf-8')
shutil.copyfile(root/'data/relay001/original.md',lane/'ORIGINAL_TARGET.md')

arrow=('The complete fixed-plane-wave boundary and radiation equations, together with the new geometric reduction, '
       'exclude a distinct admissible equal-data pair or yield an exact realization of one of its surviving geometries.')
state={'problem_id':'relay001/main','continuation':'004','terminal_verdict':'CHECKPOINT',
       'RH_MODE':'RETHLAS_ONLY','model_policy':'gpt-6-astra / ultra for every model-backed mathematical role',
       'history_visibility':'root task packet, authorized native memory and frozen results, continuation004 supplied references, fresh primary sources and helper reports',
       'original_goal':'UNRESOLVED / unchanged','original_done_when_met':False,
       'canonical_control_or_goal_mutated':False,'new_claim_evidence':checks,
       'auxiliary_unverified_candidate':{'path':'flat_crossing_candidate/verification_request.json','native_verification':'NOT_RUN','load_bearing':False},
       'first_open_arrow':arrow,'frozen_files_checked':len(baseline['files']),'frozen_files_changed':[],
       'new_output_scope':'results/relay001/main/continuation_004/ and append-only native memory',
       'installations_upgrades_or_new_dispatchers':False,'formalization_performed':False}
(lane/'STATE_DELTA.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

result=f'''# Continuation 004 result

CHECKPOINT

The original unrestricted fixed-plane-wave uniqueness or exact physical counterexample remains unresolved. The complete original input is preserved verbatim in [ORIGINAL_TARGET.md](ORIGINAL_TARGET.md). No original theorem was narrowed, no original counterexample was asserted, and no global blueprint_verified.md was produced.

## New mathematical results

1. **Exposed boundary rigidity.** For an actual original physical equal-data pair, an exposed tangency forces identical obstacle germs and normals, including infinitely flat C∞ departures. An exposed shared patch propagates through the whole connected boundary component. Every exposed transverse intersection belongs to one of finitely many closed smooth curves, each at a constant rational angle; its denominator is bounded by a finite boundary vanishing-order bound depending only on the reference physical obstacle. This is [the complete geometry proof](exposed_geometry_v1/blueprint_verified.md), with its [actual native report](exposed_geometry_v1/verification.json).
2. **A global reduction and a physical obstruction to rounding.** If the pair has no exposed crossings, filling bounded pockets of the union gives a smooth admissible nested equal-data pair. Any smooth equal-data common upper obstacle of a crossing pair must strictly enclose entire crossed boundary components; attached local rounding cannot work. Every strict nested pair supplies a complete additional smooth zero-boundary component separated from the smaller obstacle, possibly enclosing its material. The full chain is in [the reduction proof](global_reduction_v1/blueprint_verified.md), with its [actual native report](global_reduction_v1/verification.json).
3. **Exact tests of the remaining gap.** A complete auxiliary complex Helmholtz field has an orthogonal closed critical crossing circle and phase winding one, with exact rational series checks. It fails the original incident/outgoing requirement and gives no physical pair. A further independently reconstructed flat-sector construction defeats analytic continuation from matching convergent boundary jets; its [complete candidate input](flat_crossing_candidate/verification_request.json) is preserved with native status NOT_RUN and is not a premise of either accepted result.

Both principal fresh native reports returned `correct`, with zero critical errors and zero gaps. Their exact statement/proof requests, full raw tool responses, unchanged structured responses, and byte-identical verified copies are preserved in the two folders. These are author-side scoped checks, not final nonauthor certification and not proof of the original target.

## Actual attempts and failure distinction

[RESEARCH_ATTEMPTS.md](RESEARCH_ATTEMPTS.md) and the three helper reports preserve the direct and independent attempts. The filled union at a transverse crossing is physically correct but not C1, so its asserted original admissibility would be false. Agreement on bounded overlap chambers needed for intersection gluing is missing evidence; no original physical counterexample to that implication is asserted. The local examples refute only local PDE/continuation shortcuts.

## First open arrow

{arrow}

The surviving configurations are complete separated zero-boundary components and replacement through closed rational-angle crossing curves. Neither class has been excluded or physically realized here.

## Preservation and reproducibility

RH_MODE=RETHLAS_ONLY; authorized history only; all mathematical roles use the existing gpt-6-astra / ultra policy. One bounded helper was reused sequentially. Native memory was initialized, searched and appended; nontrivial claims used native theorem search, primary source reading and fresh verification. No installation, upgrade, external paid API, branch/control/Goal operation or external-workspace read was used. The verifier exposes no timeout argument; the requested 3600-second parameter could not be passed, as recorded in [EXECUTION_LOG.md](EXECUTION_LOG.md).

All {len(baseline['files'])} prior frozen relay files match their captured SHA256 hashes; see [FROZEN_CHECK.json](FROZEN_CHECK.json). New outputs stay in this lane, apart from authorized append-only native memory. Source proofs, exact rational code and real logs are included; [CHECKSUMS.sha256](CHECKSUMS.sha256) covers this archive. [RESUME.md](RESUME.md) gives the continuation entry point.
'''
(lane/'RESULT.md').write_text(result,encoding='utf-8')

resume=f'''# Resume relay001/main after continuation 004

Original goal: UNRESOLVED. Terminal lane verdict: CHECKPOINT. RH_MODE=RETHLAS_ONLY. Continue the existing Astra/ultra policy, workspace-only reads, installed tools only, no B/GitHub/control/Goal changes. This lane and all earlier lanes are now preserved; a future continuation must use its newly authorized output path. Native memory remains problem_id=relay001/main.

Read RESULT.md, RESEARCH_ATTEMPTS.md, and STATE_DELTA.json first. The exact original input is ORIGINAL_TARGET.md. The current source packet was data/relay001/main.refs/continuation004/ and was read fully; its supplied physical vortex, countability, rotational and stable-zero-domain results are scoped, not a resolution.

## New load-bearing material

- exposed_geometry_v1/: full statement, exact native request, complete proof, byte-identical verified copy, raw response and structured correct report. Key innovation: quotient composition on any open departure set forces a squared tangent factor in the finite harmonic jet, excluding exposed tangential splitting even when flat. Compact boundary finite-order bounds plus reflection quantize transverse angles. Exposed coincidence propagates to whole components, and transverse curves are compact and finite.
- global_reduction_v1/: same complete evidence set. No exposed crossings gives an original-class nested pair by filling the union. Crossings leave corners, and any smooth equal-data common upper bound must strictly swallow crossed components. A nested pair yields a complete separated zero component; do not assume its filled interior avoids existing obstacle material. The entire prerequisite proof was included in this fresh check.
- bessel_loop_test.py, bessel_loop_test.json, bessel_execution_raw.json: exact rational series sign proof for the auxiliary closed critical loop model; no numerical scattering claim.
- contact_helper/CONTACT_REPORT.md and CROSSING_ESCAPE_ATTEMPT.md: independent contact derivation, stronger upper/lower common-bound obstruction, bounded-overlap gluing gate, exact sphere/plane local no-rounding model. Only the portions incorporated in principal native inputs are covered by those checks.
- flat_crossing_candidate/: complete normalized statement, blueprint and exact request for a possible future fresh native check; STATUS.json says NOT_RUN. Independent helper proof is contact_helper/FLAT_CROSSING_TEST.md. On a sector, Im(zeta²+exp(-exp(iπ/8)/sqrt(zeta))) times exp(ikz) gives smooth nonanalytic orthogonal sheets and identical convergent Taylor jets but no PDE-preserving extension. Auxiliary local model only; not used in the principal results.

## One first open arrow

{arrow}

Do not repeat phase/multiplicity or scalar source/operator weakening tests as if they settled this arrow. Do not round a union corner while retaining crossed old patches: the new full physical component argument excludes that operation. Do not glue fields through bounded overlap components on Rellich equality at infinity alone. Do not assume matching smooth jets, even convergent ones, imply analytic extension. Future effort needs a global use of the actual plane-wave and outgoing condition or an exact physical construction.

No global candidate was assembled. Two complete principal scoped candidates passed fresh native verification; no rejected principal candidate arose this round. The flat-sector input was prepared but not submitted. One console GBK encoding failure after the exact request was already written is preserved in EXECUTION_LOG.md and the original preparation source. No failure or report was hidden.

Frozen check: {len(baseline['files'])} prior files unchanged. CHECKSUMS.sha256 covers all current-lane files except itself. Do not rerun capture_baseline.py or overwrite any exact request/report. finalize_round.py refuses to rerun a finalized archive.
'''
(lane/'RESUME.md').write_text(resume,encoding='utf-8')
(lane/'VERIFICATION_INDEX.json').write_text(json.dumps({'principal_checks':checks,'flat_candidate_native_status':'NOT_RUN'},indent=2)+'\n',encoding='utf-8')

files=sorted(p for p in lane.rglob('*') if p.is_file() and p!=lane/'CHECKSUMS.sha256')
manifest=''.join(digest(p)+'  '+p.relative_to(lane).as_posix()+'\n' for p in files)
(lane/'CHECKSUMS.sha256').write_text(manifest,encoding='utf-8')
print(json.dumps({'terminal_verdict':'CHECKPOINT','principal_native_checks':2,'frozen_files_unchanged':len(baseline['files']),'manifest_files':len(files),'original_goal':'UNRESOLVED'}))
