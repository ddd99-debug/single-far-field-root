from pathlib import Path
import json
A=Path(__file__).resolve().parents[1];P=A/'publication'
old=json.loads((P/'PUBLISH_SELECTION.json').read_bytes());items={x['logical']:x for x in old['files']}
def add(p,logical):
 if p.is_file():items[logical]={'source':p.relative_to(A).as_posix(),'logical':logical}
for p in (A/'prompts').glob('*.md'):add(p,'prompts/'+p.name)
for name in ['ADDITIONAL_DEPENDENCIES_003.json','COVERAGE_LOGIC_AUDIT_005.json','PHYSICAL_CLOSURE_006.md','SPATIAL_INTERPOLATION_007.md','NODE_ERROR_SHARPENING_008.md','NODE_ERROR_CHECK_009.json','CHECKPOINT_010.md','audit_coverage_004.py','audit_coverage_005.py','check_node_error_009.py']:
 add(A/'coordinator'/name,'coordinator/'+name)
for name in ['restore_required_helpers_003.py']:
 add(A/'runtime'/name,'runtime/'+name)
for p in (A/'runtime/controller002').glob('COMMAND_*'):
 if p.suffix=='.json':add(p,'runtime/controller002/'+p.name)
for name in ['LIVE_STATUS.json','LATEST_QUOTA.json']:
 add(A/'runtime/controller002'/name,'runtime/controller002/'+name)
add(A/'runtime/ROLE_REGISTRY.json','runtime/ROLE_REGISTRY.json')
O=A/'native/generation/results/c158'
for name in ['COVERAGE_LEDGER_001.json','COVERAGE_PROOF_001.md','FAILURES_001.md','REDUCTION_AND_TRANSFER_001.md','INPUT_BINDINGS_001.json']:
 add(O/name,'math/'+name)
for sub in ['checks_001','fit_001','fit_002','families_003','families_004','certificate_005','certificate_006']:
 for p in (O/sub).glob('*'):
  if p.is_file() and p.name not in ['SURFACE_RUN.jsonl','POINT_RUN.jsonl']:
   add(p,'math/'+sub+'/'+p.name)
# Complete point log is immutable now; the surface log is still live and excluded.
add(O/'certificate_006/POINT_RUN.jsonl','math/certificate_006/POINT_RUN.jsonl')
for p in (O/'scripts').glob('*.py'):
 if p.name not in ['fit_families_008.py','prepare_families_008.py']:
  add(p,'math/scripts/'+p.name)
add(P/'prepare_selection_010.py','publication/prepare_selection_010.py')
sel={'mathematical_status':'CHECKPOINT_ACTIVE: author-side reduction, failed/repaired source families, finite observation certificate; full physical H1 certificate and A158 acceptance unpaid','files':list(items.values())}
(P/'PUBLISH_SELECTION.json').write_bytes((json.dumps(sel,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'logical_files':len(items),'full_A158':'UNRESOLVED','native_acceptance':False}))
