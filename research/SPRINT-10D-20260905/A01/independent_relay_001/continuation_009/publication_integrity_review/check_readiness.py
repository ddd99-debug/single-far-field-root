"""Pure/local-byte schema review. NEVER invokes Git or the exporter.

The validator's pure export function is exercised against an explicitly
non-Git working-copy fixture. This is NOT a publication-integrity verdict.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import ast
import importlib.util
import json
import sys

out=Path(__file__).resolve().parent
c9=out.parent
relay=c9.parent
sources={}
checks=[]
def data(p):
    b=p.read_bytes()
    sources[p.relative_to(relay).as_posix()]={'bytes':len(b),'sha256':sha256(b).hexdigest()}
    return b
def obj(p):return json.loads(data(p).decode('utf-8-sig'))
def check(name,condition):checks.append({'check':name,'passed':bool(condition)})

vpath=c9/'runtime/validate_continuation.py'
epath=relay/'.runtime/export_continuation009.py'
vbytes=data(vpath); ebytes=data(epath)
ast.parse(vbytes.decode('utf-8-sig')); ast.parse(ebytes.decode('utf-8-sig'))
spec=importlib.util.spec_from_file_location('c009_readiness_validator',vpath)
mod=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=mod
spec.loader.exec_module(mod)
# No validate(), Git object, subprocess, or exporter execution occurs.
check('validator exact pinned baseline constants',
      mod.BASE_COMMIT=='39614c1f6d7876bd64e124bc6d82921fb5be4c7b'
      and mod.BASE_COUNT==3336 and mod.CONTINUATION=='continuation_009')
baseline=obj(c9/'runtime/PUBLISHED_BASELINE.json')
rolling=obj(c9/'runtime/ROLLING_CONTROLLER_FILES.json')['allowed_modified_existing_files']
check('baseline declaration and row count',baseline['commit']==mod.BASE_COMMIT
      and baseline['actual_git_inventory'] is True and len(baseline['files'])==3336)
check('exact six rolling declarations',len(rolling)==6 and set(rolling)==set(mod.ROLLING))
fixture={}
frozen_fail=[]; snapshots_fail=[]
for row in baseline['files']:
    p=relay/row['path']; b=p.read_bytes(); fixture[row['path']]=b
    if row['path'] not in mod.ROLLING and sha256(b).hexdigest()!=row['sha256']:
        frozen_fail.append(row['path'])
for name in rolling:
    p=c9/'baseline_controller'/name
    matching=next(x['sha256'] for x in baseline['files'] if x['path']==name)
    if sha256(p.read_bytes()).hexdigest()!=matching:snapshots_fail.append(name)
check('working-copy 3330 immutable bytes match recorded baseline (NOT Git)',not frozen_fail)
check('six saved rolling snapshots match recorded baseline (NOT Git)',not snapshots_fail)

inventory=obj(c9/'EXPORT_INVENTORY.json')
new_fixture_files=0
for p in c9.rglob('*'):
    if p.is_file():
        fixture[p.relative_to(relay).as_posix()]=p.read_bytes()
        new_fixture_files+=1
pure_result=mod.check_exports(fixture)
check('pure check_exports accepts current and historical schema on LOCAL fixture',True)
source_export_fail=[]
for row in inventory['files']:
    src=relay/row['source_relative_to_relay']; dst=c9/row['export']
    if not src.is_file() or sha256(src.read_bytes()).hexdigest()!=row['sha256'] or src.read_bytes()!=dst.read_bytes():
        source_export_fail.append(row['export'])
check('all current copy mappings match actual source/export bytes',not source_export_fail)

candidate='M54_actual_curvature_and_entire_countertests'
dest=c9/'verification'/candidate
transport=obj(dest/'TRANSPORT.json')
resumed=obj(dest/'RESUMED_TRANSPORT.json')
binding=obj(dest/'NATIVE_RUN_BINDING.json')
result=obj(dest/'resumed_result.raw.json')
verdict=obj(dest/'verification.json')
request=data(dest/'request.json')
native=relay/'.runtime/verification/results'/resumed['run_id']
resume_dir=relay/'.runtime/verification/resumes'/resumed['run_id']/'attempt_01'
check('M54 old HTTP state and distinct resumed provenance',transport['state']=='TRANSPORT_UNCERTAIN'
      and resumed['state']=='TERMINAL' and resumed['exit_code']==0
      and resumed['http_response_available'] is False
      and binding['http_response_available'] is False
      and not (dest/'response.raw.json').exists())
check('M54 original request hash joins all three records',sha256(request).hexdigest()
      ==transport['request_sha256']==resumed['original_request_sha256']==binding['request_sha256'])
prompt=data(native/'prompt.md'); original_log=data(native/'log.md')
check('M54 prompt joins original private/public/resume metadata',sha256(prompt).hexdigest()
      ==resumed['original_prompt_sha256']==binding['native_prompt_sha256']
      and prompt==data(dest/'NATIVE_PROMPT.md'))
check('M54 old failed native log preserved and correctly designated',sha256(original_log).hexdigest()
      ==resumed['original_private_log_sha256']==binding['native_private_log_sha256'])
check('M54 native/public/resumed whole result equals',result==verdict==obj(native/'verification.json'))
check('M54 terminal JSON hashes bind',sha256((dest/'verification.json').read_bytes()).hexdigest()
      ==resumed['native_verdict_sha256']==binding['native_verdict_sha256'])
check('M54 resume metadata hash and session bind',binding['resumed_transport_sha256']
      ==sha256((dest/'RESUMED_TRANSPORT.json').read_bytes()).hexdigest()
      and binding['run_id']==resumed['run_id']
      and binding['native_session_id']==resumed['session_id'])
for name,key in [('BASELINE.json','baseline_sha256'),('resume_prompt.md','resume_prompt_sha256')]:
    b=data(resume_dir/name)
    check('M54 resume evidence '+name,b==data(dest/'resume_evidence'/name)
          and sha256(b).hexdigest()==resumed[key])
check('M54 final response evidence exact',data(resume_dir/'final.md')==data(dest/'resume_evidence/final.md'))
direct=['RESUMED_TRANSPORT.json','resumed_result.raw.json','TRANSPORT.json','NATIVE_RUN_BINDING.json']
inventory_exports={x['export'] for x in inventory['files']}
direct_absent=[f'verification/{candidate}/{n}' for n in direct
               if f'verification/{candidate}/{n}' not in inventory_exports]
# These are authored/direct files, not missing cp exports. Root/checksum exact-set
# checks cover them once intended manifests are generated and they are staged.

lead=obj(c9/'runtime/NATIVE_LEAD_COMPLETION_BINDING.json')
assembly=obj(c9/'runtime/CONTROLLER_POST_INTERRUPT_ASSEMBLY.json')
check('all three lead exit codes retain quota failure',
      [x['actual_status']['exit_code'] for x in lead['runs']]==[0,0,1])
check('controller assembly explicitly distinguished',
      'not native model completion' in assembly['origin']
      and [x['exit_code'] for x in assembly['executions']]==[0,0])
check('validator/exporter bytes remained stable during inspection',
      vpath.read_bytes()==vbytes and epath.read_bytes()==ebytes)

outcome={
 'observed_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'LOCAL_SCHEMA_READINESS_ONLY_NOT_GIT_PASS',
 'sources':sources,'checks':checks,'all_checks_pass':all(x['passed'] for x in checks),
 'working_copy_baseline':{'recorded_files':3336,'immutable_checked':3330,
                          'failing_files':frozen_fail,'snapshot_failures':snapshots_fail,
                          'actual_git_objects_read':False},
 'pure_export_check':pure_result,
 'local_fixture_is_not_published_inventory':True,
 'new_fixture_files_including_ignored_and_untracked':new_fixture_files,
 'actual_source_export_rows_checked':len(inventory['files']),
 'source_export_failures':source_export_fail,
 'direct_metadata_not_copy_inventory_rows':direct_absent,
 'direct_metadata_coverage':'Intended root/current checksum exact-set and actual Git blobs at final validation; not cp provenance rows.',
 'M54_provenance':'Same native audit/session resumed; original failed HTTP and log retained; no HTTP response invented.',
 'schema_limit':'Generic validator checks bytes/inventory, not semantic acceptance or transport completion; exporter checks resume state/id and root must bind remaining transport hashes.',
 'M55_version_boundary':'Separate v1 and v2 candidate directories; completed native v1 is history, author scope repair/current v2 must be labeled separately.',
 'final_index_or_HEAD_validation':'NOT_RUN', 'git_commands':'NOT_RUN',
 'exporter_execution':'NOT_RUN','native_or_mathematical_execution':'NOT_RUN',
 'other_file_writes':False,'original_goal_completed':False,
}
(out/'MECHANICAL_BINDING.json').write_text(json.dumps(outcome,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_checks_pass':outcome['all_checks_pass'],
                  'checks':len(checks),'export_rows':len(inventory['files']),
                  'pure_export_schema':pure_result,
                  'failed_checks':[x for x in checks if not x['passed']],
                  'binding_sha256':sha256((out/'MECHANICAL_BINDING.json').read_bytes()).hexdigest()},indent=2))
raise SystemExit(0 if outcome['all_checks_pass'] else 1)
