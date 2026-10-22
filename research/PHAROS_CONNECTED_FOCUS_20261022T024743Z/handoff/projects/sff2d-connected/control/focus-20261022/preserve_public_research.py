"""Administrative preservation inventory; reads public research only, no mathematics."""
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path('/home/ddd/src/Pharos/runtime/projects/sff2d-connected')
OUT = ROOT / 'control/focus-20261022'

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def item(path):
    p = ROOT / path
    return {'path': path, 'sha256': sha(p), 'bytes': p.stat().st_size} if p.is_file() else {'path': path, 'missing': True}

def write(name, obj):
    p = OUT / name
    tmp = p.with_suffix(p.suffix + '.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(p)

facts = []
for path in sorted((ROOT / 'fact_graph/facts').glob('*.md')):
    raw = path.read_text()
    statement = raw.split('## statement\n', 1)[1].split('\n## proof', 1)[0].rstrip()
    facts.append({**item(str(path.relative_to(ROOT))), 'fact_id': path.stem, 'statement': statement})
write('ACCEPTED_FACTS.json', {'source': 'unchanged native fact_graph/facts', 'count': len(facts), 'facts': facts})

units = [
    {'unit': 'C1 complete three-edge inverse and corrected residual', 'status': 'NATIVE_ACCEPTED',
     'fact_id': '105d0fab9fdbe98a', 'source_id': '16ea0165e0864746',
     'scope': 'Uniform outgoing/incoming supported-energy-dual O(R) inverse and full residual response only; actual tip response and original pair remain open.',
     'paths': ['worker_report/max2/20261022T030452Z.md',
               'workers/max2/drafts/C1_full_inverse_native_gate_20261022/actual_submission.json',
               'workers/max2/drafts/C1_full_inverse_native_gate_20261022/native_binding.json',
               'verifier/runs/20261022T025341Z_06e3f4a6b668/verification.json',
               'literature/notes/complete_three_edge_inverse_whole_audit.md']},
    {'unit': 'U2 whole actual original-plane source winding', 'status': 'NATIVE_ACCEPTED',
     'fact_id': 'ca99ee9ea5928740', 'source_id': 'f0fc68cf261654c0',
     'scope': 'Full complementary wall margin, actual rectangle degree, endpoint winding changes; no second obstacle or equal far fields.',
     'paths': ['worker_report/max4/20261022T023908Z.md',
               'workers/max4/drafts/U2_whole_actual_winding_fact_submit_20261022.json',
               'verifier/runs/20261022T022144Z_d67e3162eab9/verification.json']},
    {'unit': 'C2 exact forward-ray source reduction and failed shortcuts', 'status': 'AUTHOR_PARTIAL_UNVERIFIED',
     'source_id': '6a6751b9446c2dbf',
     'scope': 'Exact full Green-ray representation only. Q=o(1) or a controlled full leading response is not proved; norm cutoff and universal receiving-edge nonstationarity fail. Round2 will be appended at natural end.',
     'paths': ['worker_report/xhigh3/20261022T023642Z.md', 'workers/xhigh3/drafts/C2_actual_tip_forward_source.md']},
    {'unit': 'C2 round2 compensated collar draft at human interruption', 'status': 'UNVERIFIED_INTERRUPTED_BY_HUMAN_RESOURCE_DECISION',
     'scope': '583-line author draft landed before native stop. Claims a compensated near-node/short-panel bound with eps_R(W)=W^(3/2)/R+W^(-1/2)+R^(-1/2)sqrtlogR using native9b/105d; entire macroscopic response remains OPEN. No full main review, independent audit, GM proof publication, native submission or completed round2 timestamped worker report. No new work is authorized by this index.',
     'paths': ['workers/xhigh3/drafts/C2_mesoscopic_collar_elimination.md',
               'control/focus-20261022/C2_INTERRUPTED/C2_mesoscopic_collar_elimination.md',
               'control/focus-20261022/C2_INTERRUPTED/raw_before_stop.log',
               'control/focus-20261022/C2_INTERRUPTED/raw_final.log',
               'control/focus-20261022/C2_INTERRUPTED/TASK_AT_INTERRUPTION.md',
               'control/focus-20261022/C2_INTERRUPTED/RECOVERY.md']},
    {'unit': 'C3 complete local boundary-lift/window package', 'status': 'AUTHOR_UNVERIFIED_WITH_WHOLE_ADVICE',
     'source_id': 'ee2a9b115a64ba63',
     'scope': 'Whole audit found no carrying gap within stated local scope; two wording corrections remain unapplied. No macro-time/all-return inverse or original pair.',
     'paths': ['worker_report/xhigh/20261022T015750Z.md',
               'workers/xhigh/drafts/C3_seam_lift/author_theorem.md',
               'workers/xhigh/drafts/C3_seam_lift/author_audit.md',
               'workers/xhigh/drafts/C3_seam_lift/source_binding.json',
               'literature/notes/complete_seam_lift_whole_audit.md']},
    {'unit': 'U1 full local real dimension for exact fixed-epsilon family', 'status': 'AUTHOR_UNVERIFIED_WITH_WHOLE_ADVICE',
     'source_id': 'fc4c9048756fd307',
     'scope': 'All finite orders plus reviewed R001 ordinary-wall flat exclusion, exact Vekua family only. Two wording corrections remain unapplied. No general pair entrance or uniqueness.',
     'paths': ['worker_report/xhigh2/20261022T021445Z.md',
               'workers/xhigh2/drafts/U1_dimension/theorem.md',
               'workers/xhigh2/drafts/U1_dimension/self_audit.md',
               'workers/xhigh2/drafts/U1_dimension/binding.json',
               'literature/notes/complete_local_dimension_whole_audit.md']},
    {'unit': 'U3 complete global replan and actual-source failures', 'status': 'ADVICE_NO_NEW_PROBE',
     'scope': '198-line complete global review returns zero evidence-backed new probes; all actual-source/global gaps retained. No new research authorized.',
     'paths': ['literature/notes/uniqueness_global_replan_20261022.md',
               'literature/notes/plane_specific_free_boundary_transfer.md']},
    {'unit': 'Rethlas original audited high-confidence baseline', 'status': 'HISTORICAL_REVIEWED_NOT_RELABELLED_NATIVE',
     'scope': 'All49 fixed Git/blob/SHA inputs and original review provenance preserved; C093-C095 local analytic inverse, same-plane finite realization and joint degree are positive mechanisms, not planar counterexamples. R001-R017 retained.',
     'paths': ['materials/history-preservation-20261021/README.zh-CN.md',
               'materials/history-preservation-20261021/USER_CONTEXT.md',
               'literature/notes/c093_c095_positive_interfaces.md',
               'literature/notes/planar_positive_history_coverage.md']}
]
for u in units:
    u['artifacts'] = [item(p) for p in u.pop('paths')]
reports = [item(str(p.relative_to(ROOT))) for p in sorted((ROOT / 'worker_report').glob('*/*.md'))]
verdicts = [item(str(p.relative_to(ROOT))) for p in sorted((ROOT / 'verifier/runs').glob('*/verification.json'))]
for v in verdicts:
    data = json.loads((ROOT / v['path']).read_text())
    v['verdict'] = data.get('verdict', data.get('verification', {}).get('verdict'))
write('RESULTS_AND_CANDIDATES.json', {'as_of_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'accepted_fact_ids': [f['fact_id'] for f in facts], 'whole_units': units,
      'all_completed_worker_reports': reports, 'all_native_verdicts_including_failures': verdicts,
      'principle': 'No promotion from no-gap advice; no candidate re-gate or history reproof. Nothing deleted.'})

paths = set()
for dirname in ['materials', 'literature', 'worker_report', 'tasks', 'expert_guidance',
                'fact_graph', 'global_memory', 'checkpoints', 'human_report', 'computation', 'control']:
    paths.update(p for p in (ROOT / dirname).rglob('*') if p.is_file())
paths.update(p for p in ROOT.glob('*.md') if p.is_file())
for actor in (ROOT / 'workers').iterdir():
    if actor.is_dir():
        for name in ['drafts', 'downloads']:
            paths.update(p for p in (actor / name).rglob('*') if p.is_file())
        if (actor / 'TASK.md').is_file():
            paths.add(actor / 'TASK.md')
for actor in (ROOT / 'subagents').iterdir():
    if actor.is_dir():
        paths.update(p for p in (actor / 'literature').rglob('*') if p.is_file())
paths.update(p for p in (ROOT / 'verifier/runs').glob('*/*') if p.is_file())
records, unstable = [], []
for p in sorted(paths):
    rel = str(p.relative_to(ROOT))
    if rel.startswith('control/focus-20261022/protocol/') or rel in {'control/focus-20261022/PUBLIC_RESEARCH_MANIFEST.json', 'control/focus-20261022/DRAIN_READY.json'}:
        continue
    if any(part in {'.codex-home', '.git', '__pycache__', 'private', 'memory'} for part in p.relative_to(ROOT).parts):
        continue
    before = p.stat()
    rec = item(rel)
    after = p.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        unstable.append(rel)
    records.append(rec)
write('PUBLIC_RESEARCH_MANIFEST.json', {'created_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'scope': 'Own-project public mathematics/source/audit/history; excludes credentials and actor-private runtime. All local files, including excluded runtime, remain untouched. This is an inventory, not a claim of remote upload.',
      'files': records, 'unstable_sources': unstable, 'count': len(records),
      'bytes': sum(r['bytes'] for r in records)})
print(json.dumps({'facts': len(facts), 'whole_units': len(units), 'worker_reports': len(reports),
                  'native_verdicts': len(verdicts), 'public_files': len(records), 'unstable': unstable}, ensure_ascii=False))
