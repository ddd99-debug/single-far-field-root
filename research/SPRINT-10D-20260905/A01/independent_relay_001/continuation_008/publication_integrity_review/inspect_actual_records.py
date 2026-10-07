"""Read-only evidence capture; writes solely beside this script, never publishes."""
from pathlib import Path
from datetime import datetime, timezone
import difflib, hashlib, json, os, subprocess

HERE = Path(__file__).resolve().parent
RELAY = HERE.parents[1]
REPO = RELAY.parents[3]
BASE = 'e480ce88094aca85bee883dffeac67926a3c9f4a'
PREFIX = 'research/SPRINT-10D-20260905/A01/independent_relay_001/'
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return p.read_text(encoding='utf-8-sig')
def obj(p): return json.loads(read(p))
def norm(s): return s.replace('\r\n','\n').replace('\r','\n').strip()
def put(name, value):
    p = HERE/name
    if p.exists(): raise RuntimeError('Evidence already exists: '+str(p))
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1',
           GIT_NO_LAZY_FETCH='1', GIT_TERMINAL_PROMPT='0')
for k in ('GIT_DIR','GIT_WORK_TREE','GIT_COMMON_DIR','GIT_INDEX_FILE',
          'GIT_OBJECT_DIRECTORY','GIT_ALTERNATE_OBJECT_DIRECTORIES','GIT_NAMESPACE'):
    env.pop(k,None)
commands = []
def git(*args, data=None):
    commands.append(list(args))
    p=subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*args],
        cwd=REPO,env=env,input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if p.returncode: raise RuntimeError(p.stderr.decode('utf-8','replace'))
    return p.stdout

start=datetime.now(timezone.utc).isoformat()
sources={
 'validator_c007.source.txt':'continuation_007/runtime/validate_continuation.py',
 'validator_c008.source.txt':'continuation_008/runtime/validate_continuation.py',
 'exporter_c007.source.txt':'.runtime/export_continuation007.py',
 'exporter_c008.initial.source.txt':'.runtime/export_continuation008.py',
 'baseline_record.snapshot.txt':'continuation_008/runtime/PUBLISHED_BASELINE.json',
 'rolling_record.snapshot.txt':'continuation_008/runtime/ROLLING_CONTROLLER_FILES.json',
 'current_export_inventory.snapshot.txt':'continuation_008/EXPORT_INVENTORY.json',
 'completed_runs.snapshot.txt':'continuation_008/runtime/COMPLETED_NATIVE_RUNS.json',
 'native_completion.snapshot.txt':'continuation_008/runtime/NATIVE_LEAD_COMPLETION_BINDING.json',
 'M45_SOURCE_ACCESS.snapshot.txt':'.runtime/verification/results/20260908T220432Z_588a8c1209c3/primary_sources/SOURCE_ACCESS.md',
}
bindings=[]
for dest,src in sources.items():
    b=(RELAY/src).read_bytes();p=HERE/'source_snapshots'/dest
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists(): raise RuntimeError('Snapshot exists: '+dest)
    p.write_bytes(b)
    bindings.append({'source':src,'snapshot':p.relative_to(HERE).as_posix(),'bytes':len(b),'sha256':sha(b)})
a=read(HERE/'source_snapshots/validator_c007.source.txt')
b=read(HERE/'source_snapshots/validator_c008.source.txt')
transformed=a.replace('c007','c008').replace('continuation_007','continuation_008').replace(
    'c5dfc72faf0fb44435bcc477a8784c32b09254fd',BASE).replace('1812','2373')
(HERE/'VALIDATOR_ADAPTATION.diff.txt').write_text(''.join(difflib.unified_diff(
    a.splitlines(True),b.splitlines(True),fromfile='c007',tofile='c008')),encoding='utf-8')
(HERE/'EXPORTER_ADAPTATION.diff.txt').write_text(''.join(difflib.unified_diff(
    read(HERE/'source_snapshots/exporter_c007.source.txt').splitlines(True),
    read(HERE/'source_snapshots/exporter_c008.initial.source.txt').splitlines(True),
    fromfile='c007 exporter',tofile='c008 initial exporter')),encoding='utf-8')

head=git('rev-parse','--verify','HEAD^{commit}').decode().strip()
raw=git('ls-tree','-r','-z','--full-tree',BASE)
entries={}
for row in raw.split(b'\0'):
    if not row: continue
    header,path=row.split(b'\t',1);mode,kind,oid=header.decode().split();name=path.decode('utf-8')
    if name.startswith(PREFIX): entries[name[len(PREFIX):]]={'mode':mode,'kind':kind,'oid':oid}
ids=sorted({e['oid'] for e in entries.values()})
batch=git('cat-file','--batch',data=('\n'.join(ids)+'\n').encode())
blobs={};pos=0
for expected in ids:
    end=batch.index(b'\n',pos);oid,kind,size=batch[pos:end].decode().split();size=int(size)
    assert oid==expected and kind=='blob'
    value=batch[end+1:end+1+size]
    assert hashlib.sha1(b'blob '+str(size).encode()+b'\0'+value).hexdigest()==oid
    assert batch[end+1+size:end+2+size]==b'\n'
    blobs[oid]=value;pos=end+2+size
assert pos==len(batch)
basebytes={p:blobs[e['oid']] for p,e in entries.items()}
record=obj(HERE/'source_snapshots/baseline_record.snapshot.txt')
frozen={r['path']:r['sha256'] for r in record['files']}
rolling=set(obj(HERE/'source_snapshots/rolling_record.snapshot.txt')['allowed_modified_existing_files'])
immutable_mismatches=[];record_mismatches=[];snapshots=[]
for p,data in basebytes.items():
    if frozen.get(p)!=sha(data):record_mismatches.append(p)
    if p not in rolling and (not (RELAY/p).is_file() or (RELAY/p).read_bytes()!=data):
        immutable_mismatches.append(p)
for p in sorted(rolling):
    q=RELAY/'continuation_008/baseline_controller'/p
    snapshots.append({'path':p,'bytes':len(basebytes[p]),'sha256':sha(basebytes[p]),
                      'snapshot_exact':q.read_bytes()==basebytes[p]})

# Historical inventories are checked against actual baseline Git blobs.
historical=[]
for p,data in basebytes.items():
    if p.rsplit('/',1)[-1]!='EXPORT_INVENTORY.json':continue
    inventory=json.loads(data.decode('utf-8-sig'));parent=p.rpartition('/')[0]
    bad=[];seen=set()
    for row in inventory['files']:
        target=(parent+'/' if parent else '')+row['export']
        if target in seen or target not in basebytes or sha(basebytes[target])!=row['sha256']:bad.append(target)
        seen.add(target)
    historical.append({'inventory':p,'sha256':sha(data),'rows':len(inventory['files']),'target_mismatches':bad})

# Current selected exports are checked byte for byte against their real sources.
inventory=obj(HERE/'source_snapshots/current_export_inventory.snapshot.txt')
export_rows=[]
for row in inventory['files']:
    src=RELAY/row['source_relative_to_relay'];dst=RELAY/'continuation_008'/row['export']
    sb=src.read_bytes();db=dst.read_bytes()
    export_rows.append({'export':row['export'],'sha256':sha(db),'bytes':len(db),
        'inventory_hash_matches':sha(db)==row['sha256'],'source_byte_exact':sb==db})

runs=[]
for binding in obj(HERE/'source_snapshots/completed_runs.snapshot.txt'):
    d=RELAY/'continuation_008/verification'/binding['candidate']
    rd=RELAY/'.runtime/verification/results'/binding['run_id']
    req=obj(d/'request.json');prompt=read(rd/'prompt.md')
    st=norm(prompt.split('Statement:',1)[1].split('Proof:',1)[0])
    pr=norm(prompt.split('Proof:',1)[1].rsplit('Use AGENTS.md to verify the above proof for the statement.',1)[0])
    vf=d/'response.raw.json'
    if not vf.exists():vf=d/'response.extracted.json'
    runs.append({'candidate':binding['candidate'],'run_id':binding['run_id'],
        'public_statement_matches_request':norm(read(d/'statement.md'))==norm(req['statement']),
        'public_proof_matches_request':norm(read(d/'proof.md'))==norm(req['proof']),
        'prompt_statement_matches':st in (norm(req['statement']),norm(req['statement'])+'.',norm(req['statement'])+'\n.'),
        'prompt_proof_matches':pr==norm(req['proof']),
        'response_matches_native':obj(vf)==obj(rd/'verification.json'),
        'request_hash_matches_binding':sha((d/'request.json').read_bytes())==binding['request_sha256'],
        'native_prompt_hash_matches_binding':sha((rd/'prompt.md').read_bytes())==binding['native_prompt_sha256'],
        'verdict_hash_matches_binding':sha((rd/'verification.json').read_bytes())==binding['native_verdict_sha256'],
        'private_log_hash_matches_binding':sha((rd/'log.md').read_bytes())==binding['native_private_log_sha256'],
        'public_binding_matches_completed_record':obj(d/'NATIVE_RUN_BINDING.json')==binding,
        'verdict':obj(rd/'verification.json')['verdict']})

private_preservation=[]
for rel in ('.runtime/generation/results/relay001/main/continuation_008/FROZEN_BASELINE.json',
            '.runtime/generation/results/relay001/main/continuation_008/recovery_001/RECOVERY_FROZEN_BASELINE.json'):
    p=RELAY/rel;r=obj(p)
    failures=[name for name,h in r['files'].items() if sha((RELAY/'.runtime/generation'/name).read_bytes())!=h]
    private_preservation.append({'record':rel,'sha256':sha(p.read_bytes()),'rows':len(r['files']),'mismatches':failures})
endhead=git('rev-parse','--verify','HEAD^{commit}').decode().strip()
result={'observed_start_utc':start,'observed_end_utc':datetime.now(timezone.utc).isoformat(),
 'scope':'Read-only checkpoint: actual pinned Git baseline plus local export/source bindings; not final index/commit/CI gate',
 'head_before':head,'head_after':endhead,'baseline_commit':BASE,
 'validator_equals_c007_after_only_version_commit_count_replacements':transformed==b,
 'baseline_git_blob_count':len(entries),'baseline_record_count':len(record['files']),
 'baseline_record_exact_path_set':set(frozen)==set(entries),'baseline_record_mismatches':record_mismatches,
 'immutable_current_worktree_files_checked':len(entries)-len(rolling),'immutable_current_worktree_mismatches':immutable_mismatches,
 'rolling_exception_count':len(rolling),'rolling_snapshots':snapshots,
 'historical_export_inventories':historical,'current_export_observed_utc':inventory['observed_utc'],
 'current_export_rows':export_rows,'current_complete_native_requests':runs,'private_preservation':private_preservation,
 'M45_source_access_export_exists':(RELAY/'continuation_008/verification/M45_actual_Bessel_symbols_and_reflected_bound/native_SOURCE_ACCESS.md').exists(),
 'git_commands':commands,'git_mutations_performed':False,'root_final_gate_executed':False}
put('ACTUAL_RECORD_CHECKPOINT.json',result)
put('SOURCE_BINDINGS.json',bindings)
print(json.dumps({k:result[k] for k in ['observed_end_utc','head_before','head_after',
 'validator_equals_c007_after_only_version_commit_count_replacements','baseline_git_blob_count',
 'immutable_current_worktree_mismatches','M45_source_access_export_exists']},ensure_ascii=False))
print(json.dumps({'historical_inventory_rows':sum(x['rows'] for x in historical),'current_export_rows':len(export_rows),
 'current_request_rows':len(runs),'any_export_mismatch':any(not(r['inventory_hash_matches'] and r['source_byte_exact']) for r in export_rows),
 'bad_request_checks':[{k:v for k,v in r.items() if v is False} for r in runs]},ensure_ascii=False))
