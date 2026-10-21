"""Append an honest C158 author checkpoint; refresh navigation, never Goals/control."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime, timezone
import json, hashlib, sys
ROOT = Path(chr(92) * 2 + '?' + chr(92) + str(Path(__file__).resolve().parents[3]))
O = ROOT / 'results/c158'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def load(p):
    return json.loads(p.read_text(encoding='utf8'))

def save(n, v):
    p = O / n
    assert not p.exists()
    p.write_text(v if isinstance(v, str) else json.dumps(v, indent=2) + '\n', encoding='utf8')

def main(revision):
    assert revision.isdigit()
    ledger = load(O / 'COVERAGE_LEDGER.json')
    at = datetime.now(timezone.utc).isoformat()
    physical = [p.relative_to(O).as_posix() for p in sorted((O / 'certificate_013').glob('PHYSICAL_CERTIFICATE_018_*.json'))]
    progress = []
    for k in range(11, 17):
        path = O / f'certificate_013/SURFACE_RUN_{k}.jsonl'
        count = len(path.read_text(encoding='utf8').splitlines()) - 1 if path.exists() else 0
        progress.append(dict(family=k, patches=count, required=256, complete=(O / f'certificate_013/SURFACE_NODES_{k}.json').exists()))
    counts = ledger['counts']
    unpaid = counts.get('UNCOVERED', 0)
    first = 'Every unpaid original leaf -> complete continuous H1 and a strictly positive full physical observation margin' if unpaid else 'Frozen full author package -> root-managed independent native review'
    state = dict(verdict='CHECKPOINT', activation='C158_20261021T081909Z', at=at, RH_MODE='RETHLAS_ONLY', HISTORY_VISIBILITY='V2_FULL_HISTORY', counts=counts, coverage_status_counts=ledger.get('coverage_status_counts'), first_open_arrow=first, physical_certificates_completed=1 + len(physical), six_band_physical_certificates=physical, full_rho_observation_certificates_completed=6, surface_progress=progress, independent_acceptance=False, Goal_mutations=0, control_mutations=0, model_children=0, verifier_calls=0, completed=['Exact all-scale reduction and full-Green transfer', 'Exact1122 closed-leaf ledger with541 original new responsibilities', 'First complete partial physical certificate006/008', 'Six exact-PDE dyadic frequency families with changed centre15 sources', 'All six new analytic and orbit-summed arithmetic audits', 'All six full-rho continuous observations', 'Exact unchanged input-node/DCT-entry audit021', 'Full actual pairing, complete resonance trace-image distance and signed-axis closure'], limitations=['No independent C158 acceptance', 'Numerical implementation premises remain explicit', 'No untested cell excluded'])
    save(f'STATE_DELTA_{revision}.json', state)
    (O / 'STATE_DELTA.json').write_text(json.dumps(state, indent=2) + '\n', encoding='utf8')
    resume = (O / 'RESUME_017.md').read_text(encoding='utf8') + f'\n## Current snapshot {revision}\n\nAt {at}, counts are {counts}. New full-band physical certificates: {len(physical)} of6.\nSurface progress: {progress}.\n\nNODE_INPUT_PROOF_021.md and the successful NODE_INPUT_AUDIT_021.json\nexplicitly pay the SAME point/surface nodes and DCT-entry allowances.\nAssembly018 checks their actual producer hashes. Failure020 is preserved\nas a provenance path ValueError after its mathematical checks.\n\nCurrent first open arrow: {first}.\n'
    save(f'RESUME_{revision}.md', resume)
    (O / 'RESUME.md').write_text(resume, encoding='utf8')
    result = f'# C158 author checkpoint, revision{revision}\n\nCHECKPOINT\n\nThe complete original target remains fixed. There are {unpaid} unpaid original\nleaves at this snapshot. The first partial physical certificate006/008 has\nstrict margin>.57808 on its stated scope. Six new full-rho observation\ncertificates and their exact source/analytic/arithmetic audits are complete;\n{len(physical)} of the six full-band physical assemblies have completed.\n\nFirst open arrow: {first}.\n\nThe proof bodies, actual residuals and hashes are indexed in RESULTS_INDEX.json.\nCurrent continuous derivations are006/017, node audit021, and physical\nclosure019; DEPENDENCIES_022.md records exact imported scopes. Partial band\nintersections are recorded without promoting incompletely covered leaves.\nExplicit IEEE/basic-sqrt/dot-product premises remain. No independent\nacceptance, Goal mutation or publication is claimed. Reproduce computations\nusing the recorded owned commands in fresh C158 result paths.\n'
    save(f'RESULT_{revision}.md', result)
    (O / 'RESULT.md').write_text(result, encoding='utf8')
    graph = 'flowchart TD\n C155[C155 full carried proof] --> RED[All-scale reduction and energy exclusions]\n C157[C157 original closed box only] --> LEDGER[1122 exact closed leaves]\n RED --> LEDGER\n INPUT[Six new exact dyadic families] --> GEO[Two source geometries and analytic tails]\n INPUT --> ROUND[New grouped arithmetic and node audits]\n INPUT --> NODES[Full surface production]\n GEO --> H1[Continuous H1 assembly]\n ROUND --> H1\n NODES --> H1\n INPUT --> POINT[Six completed full-rho continuous observations]\n H1 --> PHYS[Strict full-Green physical margins]\n POINT --> PHYS\n PHYS --> UNION[Exact closed-band intersections and unions]\n UNION --> LEDGER\n LEDGER --> FULL[Original all-scale e1 theorem]\n FULL --> AXES[Six signed axes and complete physical pairing]\n AXES --> REVIEW[Root-managed independent review]\n'
    save(f'DEPENDENCY_GRAPH_{revision}.mmd', graph)
    (O / 'DEPENDENCY_GRAPH.mmd').write_text(graph, encoding='utf8')
    original = (ROOT / 'data/c158.md').read_text(encoding='utf8')
    blueprint = f'# C158 working blueprint, revision{revision}\n\nCHECKPOINT. The complete proof dependencies and continuous certificate\nderivations are in DEPENDENCIES_022.md, REDUCTION_AND_TRANSFER_001.md,\nCONTINUOUS_CERTIFICATE_PROOF_006.md and017, NODE_INPUT_PROOF_021.md,\nPHYSICAL_CLOSURE_019.md and the current exact coverage ledger.\n\nThe original task statement is preserved verbatim below. Its historical\nsetup language does not supersede the current sole-author/root-managed\nrole separation. No verifier or Goal action is taken by this author.\n\n# Main target\n\n## statement\n\n' + original + f'\n## proof\n\nFirst open arrow: {first}.\nThe current coverage counts are {counts}. No full independent acceptance is claimed.\n'
    save(f'blueprint_{revision}.md', blueprint)
    (O / 'blueprint.md').write_text(blueprint, encoding='utf8')
    (O / 'DEPENDENCIES.md').write_bytes((O / 'DEPENDENCIES_022.md').read_bytes())
    pointers = {'RESUME.md', 'STATE_DELTA.json', 'RESULT.md', 'COVERAGE_LEDGER.json', 'DEPENDENCY_GRAPH.mmd', 'blueprint.md', 'DEPENDENCIES.md', 'PROOF.md', 'COVERAGE_PROOF.md', 'RESULTS_INDEX.json', 'CHECKSUMS.sha256', 'OWNED_COMPUTATIONS.json', 'OWNERSHIP_REGISTRY.lock'}
    records = []
    checks = []
    for p in sorted(O.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts:
            continue
        rel = p.relative_to(O).as_posix()
        dynamic = p.name in pointers
        if p.suffix == '.log' and ('surfaces_lane_' in p.name or f'refresh_state_{revision}' in p.name):
            dynamic = True
        if p.name.startswith('SURFACE_RUN_') and (not p.with_name(p.name.replace('SURFACE_RUN_', 'SURFACE_NODES_').replace('.jsonl', '.json')).exists()):
            dynamic = True
        raw = p.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        records.append(dict(path=rel, bytes=len(raw), sha256_at_snapshot=digest, dynamic=dynamic))
        if not dynamic:
            checks.append(digest + '  ' + rel)
    index = dict(status='CHECKPOINT', revision=revision, at=at, artifacts=records, dynamic_note='Only completed immutable artifacts are in the checksum snapshot; running logs and current navigation can change')
    save(f'RESULTS_INDEX_{revision}.json', index)
    (O / 'RESULTS_INDEX.json').write_text(json.dumps(index, indent=2) + '\n', encoding='utf8')
    save(f'CHECKSUMS_{revision}.sha256', '\n'.join(checks) + '\n')
    (O / 'CHECKSUMS.sha256').write_text('\n'.join(checks) + '\n', encoding='utf8')
    print(json.dumps(dict(revision=revision, counts=counts, surface_progress=progress, artifacts=len(records))), flush=True)
if __name__ == '__main__':
    main(sys.argv[1])
