from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

here=Path(__file__).resolve().parent
relay=here.parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
data=json.loads((here/'ACTUAL_RECORD_CHECKPOINT.json').read_text(encoding='utf-8'))
assert data['validator_equals_c007_after_only_version_commit_count_replacements']
assert data['baseline_git_blob_count']==data['baseline_record_count']==2373
assert data['baseline_record_exact_path_set'] and not data['baseline_record_mismatches']
assert data['immutable_current_worktree_files_checked']==2367
assert not data['immutable_current_worktree_mismatches']
assert len(data['rolling_snapshots'])==6 and all(x['snapshot_exact'] for x in data['rolling_snapshots'])
assert all(not x['target_mismatches'] for x in data['historical_export_inventories'])
assert len(data['current_export_rows'])==264
assert all(x['inventory_hash_matches'] and x['source_byte_exact'] for x in data['current_export_rows'])
assert len(data['current_complete_native_requests'])==6
assert all(not any(v is False for v in x.values()) for x in data['current_complete_native_requests'])
assert all(not x['mismatches'] for x in data['private_preservation'])
assert data['M45_source_access_export_exists']
bindings=json.loads((here/'SOURCE_BINDINGS.json').read_text(encoding='utf-8'))
for b in bindings:
    raw=(here/b['snapshot']).read_bytes()
    assert len(raw)==b['bytes'] and sha(raw)==b['sha256']
fixed=[]
for source in ('continuation_008/runtime/validate_continuation.py','.runtime/export_continuation008.py'):
    b=next(b for b in bindings if b['source']==source)
    raw=(relay/source).read_bytes()
    assert sha(raw)==b['sha256'],source+' changed after checkpoint'
    fixed.append({'source':source,'bytes':len(raw),'sha256':sha(raw),'still_matches_snapshot':True})
runtime={'script':'inspect_actual_records.py','script_sha256':sha((here/'inspect_actual_records.py').read_bytes()),
 'interpreter':'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe',
 'arguments':['-B','-X','utf8'],'actual_exit_code':0,'root_validator_executed':False,
 'git_commands_read_only':data['git_commands'],'fixed_sources_rechecked':fixed,
 'note':'The first saved exporter snapshot was taken after the controller repair; its initial filename does not mean pre-repair bytes.'}
rp=here/'EXECUTION_AND_FINAL_BINDING.json'
assert not rp.exists()
rp.write_text(json.dumps(runtime,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
files=[]
for p in sorted(here.rglob('*')):
    if not p.is_file() or p.name in ('FREEZE_MANIFEST.json','CHECKSUMS.sha256'):continue
    raw=p.read_bytes();raw.decode('utf-8-sig')
    files.append({'path':p.relative_to(here).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
manifest={'frozen_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/azimuthal_audit',
 'scope':'Publication script adaptation and actual checkpoint integrity, not final Git index/HEAD gate or mathematics',
 'finding':'Direct public statement/proof-to-request check restored by controller; actual six-package checkpoint matches',
 'final_gate_run':False,'git_mutations_performed':False,'native_requests_made':False,'original_goal':'UNRESOLVED','files':files}
mp=here/'FREEZE_MANIFEST.json';assert not mp.exists()
mp.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
cp=here/'CHECKSUMS.sha256';assert not cp.exists()
rows=files+[{'path':'FREEZE_MANIFEST.json','sha256':sha(mp.read_bytes())}]
cp.write_text(''.join(r['sha256']+'  '+r['path']+'\n' for r in sorted(rows,key=lambda r:r['path'])),encoding='utf-8')
print(json.dumps({'frozen_utc':manifest['frozen_utc'],'files':len(files),
 'audit_sha256':sha((here/'AUDIT.md').read_bytes()),'manifest_sha256':sha(mp.read_bytes()),
 'checksums_sha256':sha(cp.read_bytes())},ensure_ascii=False))
