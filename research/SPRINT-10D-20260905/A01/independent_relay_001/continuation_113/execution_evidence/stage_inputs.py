"""Reuse exact old aliases; stage only C112 increment and the authorized C113 input."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, subprocess
A = Path(__file__).resolve().parents[1]
R = A.parent
OLD = R / 'continuation_112'
REPO = R.parents[3]
G = R / 'continuation_097/native/generation'
P = G / 'results/c018_topology/T018'
BASE = 'eac923c9d14d15485c5b3537ae128502d3cd7ca2'
sha = lambda b: hashlib.sha256(b).hexdigest()
def new(path, raw):
    if path.exists():
        assert path.read_bytes() == raw, str(path)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
def git(*args):
    return subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*args], cwd=REPO, capture_output=True, check=True).stdout
entries = json.loads((OLD / 'INPUT_MANIFEST.json').read_bytes())['entries']
for row in entries:
    raw = (G / row['staged_path']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256']
    row['reuse_status'] = 'EXACT_EXISTING_ALIAS; targeted proof reuse, never verdict-as-premise'
names = ['RESULT.md','RESUME.md','REVIEW_COVERAGE.md','ROOT_ADJUDICATION.json']
names += [f.relative_to(OLD).as_posix() for f in sorted((OLD/'topology_T017/authors').rglob('*.md'))]
names += [f.relative_to(OLD).as_posix() for f in sorted((OLD/'topology_T017/lead').rglob('*.md'))]
names += [f.relative_to(OLD).as_posix() for f in sorted((OLD/'topology_T017/audit001/packet001').rglob('*')) if f.is_file()]
names += ['topology_T017/BASELINE_AND_ACTUAL_STATE.md','topology_T017/CORE_AND_RESIDUAL_CLASS.md','topology_T017/PROTECTION_LEDGER.md','topology_T017/ROOT_FINITE_CORE_SCOPE_NOTE_001.md']
for rel in names:
    source = OLD / rel
    raw = source.read_bytes()
    rp = source.relative_to(REPO).as_posix()
    assert raw == git('show', BASE + ':' + rp), rp
    destination = 'inputs/c113/C112/' + rel
    new(G / destination, raw)
    entries.append({'source_commit':BASE, 'source_repo_path':rp, 'staged_path':destination,
                    'blob_oid':git('rev-parse', BASE+':'+rp).decode().strip(),
                    'bytes':len(raw), 'sha256':sha(raw), 'reuse_status':'EXACT_C112_INCREMENT; scoped assertions only'})
for rel in ('LOCAL_POST_ARCHIVE_RECEIPT.json','RESUME_POST_ARCHIVE.md'):
    raw = (OLD / rel).read_bytes()
    destination = 'inputs/c113/C112_POST_ARCHIVE_LOCAL/' + rel
    new(G / destination, raw)
    entries.append({'source_commit':'LOCAL_POST_ARCHIVE_RECEIPT_NOT_IN_FROZEN_COMMIT',
                    'source_local_path':str(OLD/rel), 'staged_path':destination,
                    'bytes':len(raw), 'sha256':sha(raw), 'reuse_status':'ACTUAL_OPERATIONAL_RECEIPT; not a mathematical premise'})
manifest = {'schema':'c113-exact-inputs-v1','baseline':BASE,'entries':entries,'corpus_rebuilt':False,
            'index_reused':'inputs/c107 exact frozen indices and existing corpus aliases',
            'acceptance_inherited':False,'current_center_authority':'C110 packet002 repair007; C112 A003/A004 qualifications retained'}
raw = (json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode()
new(A/'INPUT_MANIFEST.json',raw)
new(G/'INPUT_MANIFEST_C113.json',raw)
prompt = (A/'NATIVE_STAGE_PROMPT.md').read_bytes()
new(G/'BOUNDARY_C113.json',(A/'BOUNDARY.json').read_bytes())
new(G/'data/c018_topology/T018/refs/USER_TASK.md',(A/'USER_TASK.md').read_bytes())
new(G/'data/c018_topology/T018.md',prompt)
new(P/'INPUT_BOUNDARY.json',(json.dumps({'T0':'2026-10-05T04:33:00Z','baseline':BASE,
    'same_goal_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','input_manifest_sha256':sha(raw),
    'new_native_context_created':False,'automatic_C114':False},indent=2)+'\n').encode())
new(A/'runtime/INPUT_SETUP_RECEIPT.json',(json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),
    'new_c112_aliases':len(names),'new_local_operation_receipts':2,'reused_inputs':len(entries)-len(names)-2,
    'all_bytes_bound':True,'prior_files_modified':False,'corpus_rebuilt':False},indent=2)+'\n').encode())
print(json.dumps({'native_problem':'c018_topology/T018','inputs':len(entries),'new_c112_aliases':len(names),'all_bytes_bound':True}))
