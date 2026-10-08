"""Read-only current/old evidence checks; writes only new ROOT receipts.
Hashes are byte integrity, not mathematical acceptance or semantic reading.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json, re
from types import SimpleNamespace

B=Path(__file__).resolve().parents[1]
G=B.parents[1]/'continuation_097/native/generation'
N=G/'results/c018_topology/T034'
load=lambda f:json.loads(f.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def need(condition,message):
    if not condition: raise AssertionError(message)
def save(name,value):
    path=B/'runtime'/name
    need(not path.exists(),'Never overwrite prior receipt: '+str(path))
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
spec=importlib.util.spec_from_file_location('stage_privacy',B/'runtime/publication/cb_post_7h_01_contract.py')
privacy=importlib.util.module_from_spec(spec);spec.loader.exec_module(privacy)
ready=load(N/'FINAL_READY.json')
need(ready['logical_stage']=='CB-POST-7H-01','Wrong native stage')
need(ready['safe_to_pause'] is True and ready['owned_roles_pending']==0,'Own native roles pending')
files={f.relative_to(N).as_posix():f for f in N.rglob('*') if f.is_file()}
declared=[]
for line in (N/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    if not line.strip(): continue
    match=re.fullmatch(r'([0-9a-f]{64})  (.+)',line)
    need(bool(match),'Invalid checksum line')
    digest,name=match.groups()
    f=(N/name).resolve()
    need(f.is_relative_to(N.resolve()) and f.is_file(),'Out of native checksum scope')
    raw=f.read_bytes();need(sha(raw)==digest,'Current native source changed: '+name)
    declared.append(name)
need(len(declared)==ready['files_verified'],'Checksum count mismatch')
need(set(files)==set(declared)|{'CHECKSUMS.sha256','FINAL_READY.json'},'Unsealed native file')
binds={'CHECKSUMS.sha256':'checksums_sha256','RESULT.md':'result_sha256',
       'ACTUAL_RESPONSE_AND_FAILURE.md':'failure_object_sha256','ROLE_REGISTRY.json':'roles_sha256',
       'SOURCE_BINDING.json':'source_binding_sha256','LOCAL_ONLY_INVENTORY_001.json':'local_only_inventory_sha256'}
for name,key in binds.items():
    need(sha((N/name).read_bytes())==ready[key],'Ready binding mismatch: '+name)
for rec in load(N/'REQUEST_RECORD.json')['records']:
    for kind in ('args','return'):
        need(sha((N/rec[kind+'_path']).read_bytes())==rec[kind+'_sha256'],'Request binding mismatch')
closed=[]
for role in 'ABC':
    close=load(N/f'prompt_lineage/{role}_close001_return.json')
    need('completed' in close['previous_status'],'Role not normally closed after completion')
    closed.append(role)
source_bindings=[]
for rec in load(N/'SOURCE_BINDING.json')['files']:
    f=(G/rec['path']).resolve()
    need(f.is_relative_to(G.resolve()),'Source binding outside original native tree')
    raw=f.read_bytes()
    need(len(raw)==rec['bytes'] and sha(raw)==rec['sha256'],'Input source binding mismatch')
    source_bindings.append(rec)
selected=[]
local_only=[]
for name,f in sorted(files.items()):
    raw=f.read_bytes();raw.decode('utf-8')
    need(b'\0' not in raw and len(raw)<=1000000,'Not bounded UTF-8 evidence')
    if name=='authors/B/FINAL_SCOPE_ADDENDUM_009.json':
        need(sha(raw)=='3494f72ed26ca90bfd7291dd325f3f655372fecc207885da211e1107969c6ae1','Exclusion source changed')
        local_only.append({'path':name,'bytes':len(raw),'sha256':sha(raw),
            'reason':'Existing privacy guard excludes this metadata file; preserve original locally, archive only explicitly labelled safe projection.'})
        continue
    privacy.privacy_guard(SimpleNamespace(need=need),f,raw)
    selected.append({'path':name,'bytes':len(raw),'sha256':sha(raw)})
old=load(B/'runtime/PROTECTED_BASELINE_FILES.json')
P=Path(old['protected_native_root'])
need(sha((P/'FINAL_READY.json').read_bytes())==old['FINAL_READY_sha256'],'Old Ready changed')
need(sha((P/'CHECKSUMS.sha256').read_bytes())==old['CHECKSUMS_sha256'],'Old checksum source changed')
for row in old['files']:
    raw=(P/row['path']).read_bytes()
    need(len(raw)==row['bytes'] and sha(raw)==row['sha256'],'Old evidence changed: '+row['path'])
save('ROOT_PROTECTED_RECHECK_001.json',{'at':now(),'baseline':old['baseline_commit'],
    'native_files_checked':len(old['files']),'all_preserved':True,'old_ready_preserved':True,
    'scope':'Exact previously frozen T033 checksum corpus; not a whole-repository semantic review'})
goal=load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
exit_rec=load(B/'runtime/same_goal_close_001/PROCESS_EXIT.json')
need(goal['Goal_status']=='paused' and goal['old_Goal_unchanged_paused'],'Missing actual supported pause')
need(exit_rec['exit_code']==0,'Goal-only client has not normally exited')
save('ROOT_CURRENT_INTEGRITY_001.json',{'at':now(),'native_final_stage':ready['logical_stage'],
    'final_ready_sha256':sha((N/'FINAL_READY.json').read_bytes()),
    'native_files':len(files),'checksum_entries_verified':len(declared),'all_native_bytes_bound':True,
    'request_pairs_verified':len(load(N/'REQUEST_RECORD.json')['records']),
    'authors_normally_closed':closed,'support_client_exited':True,'same_Goal_paused_readback':goal,
    'source_bindings_verified':source_bindings,'selected_native_files':selected,'native_local_only_files':local_only,
    'privacy_check_scope':'Bounded current-task UTF-8 evidence and explicit field/file exclusions; no raw private history or account export',
    'semantic_acceptance':'AUTHOR_RESEARCH_NOT_INDEPENDENTLY_REVIEWED','canonical_write':False})
print(json.dumps({'at':now(),'native_files':len(files),'checksum_entries':len(declared),
    'protected_old_files':len(old['files']),'authors_closed':closed,'Goal_paused':True}))
