from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
W=Path.cwd();R=W/'results/c018_topology/T035'
full=['data/c018_topology/T035.md','data/c018_topology/T035.refs/USER_TASK_ORIGINAL.md','data/c018_topology/T035.refs/INPUT_MANIFEST.json','data/c018_topology/T035.refs/SOURCE_BINDINGS.json','data/c018_topology/T035.refs/T034/ACTUAL_RESPONSE_AND_FAILURE.md','data/c018_topology/T035.refs/T034/authors/B/TRANSVERSE_ACTUAL_PHASE_TEST_008.md','data/c018_topology/T035.refs/T034/authors/C/BRACKET_ZERO_AND_TRANSVERSE_TEST_005.md','data/c018_topology/T035.refs/ROOT_INTERVAL_SCHEME_001.md','data/c018_topology/T035.refs/ROOT_HIGH_MODE_ATTACK_002.md','data/c018_topology/T035.refs/ROOT_PRIMARY_GROUNDING_004.md','.agents/skills/direct-proving/SKILL.md']
full += ['results/c018_topology/T025/review_packet005/'+n for n in ['STATEMENT_A.md','PROOF_A.md','ENDPOINT_DETAIL_A.md','DEPENDENCIES_AND_DELTA_A.md','SOURCE_BINDINGS.json']]
full += ['results/c018_topology/T035/'+n for n in ['authors/A/ANGULAR_CERTIFICATE_PROOF.md','authors/A/V002_EXTENSION_AND_RETURN.md','authors/A/INTEGRATION_ATTACK_003.md','authors/B/CARRYING_HIGH_MODE_PROOF.md','authors/C/GEOMETRY_AND_STRONG_COST_003.md','authors/C/RADIAL_NORMALIZATION_AUDIT_002.md','authors/C/CERTIFICATE002_PATH_CONSEQUENCE_006.md']]
records=[]
for name in full:
 p=W/name;records.append({'path':name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'lead_semantic_scope':'FULL','proof_truth':'not inferred from reading/hash'})
src=json.loads((W/'data/c018_topology/T035.refs/SOURCE_BINDINGS.json').read_text())
checks=[]
for e in src['full_required_sources']:
 p=W/e['staged'];checks.append({'path':e['staged'],'local_expected_sha_matches':hashlib.sha256(p.read_bytes()).hexdigest()==e['sha256'],'local_expected_bytes_match':p.stat().st_size==e['bytes'],'remote_binding':'supplied ROOT evidence; no lead Git query'})
for name in ['review_packet001','review_packet002']:
 p=R/name; b=json.loads((p/'FROZEN_BINDING.json').read_text()); mism=[]
 for f in b['files']:
  q=p/f['path']
  if q.stat().st_size!=f['bytes'] or hashlib.sha256(q.read_bytes()).hexdigest()!=f['sha256']:mism.append(f['path'])
 checks.append({'packet':name,'all_bound_files_unchanged':not mism,'mismatches':mism})
obj={'checked_utc':datetime.now(timezone.utc).isoformat(),'records':records,'local_binding_checks':checks,'literature_scope':'DLMF30.11 partial provenance read;10.49 open output truncated/not FULL; no imported external theorem','required_read_truncation_repairs':'C003 GEOMETRY reread fully after combined web/local output truncation; earlier mandatory T034 reads repaired as recorded in retained stage context','hash_is_not_semantic_audit':True}
(R/'READ_SCOPE_AND_SOURCE_BINDINGS.json').write_text(json.dumps(obj,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'full_read_records':len(records),'checks':checks},indent=2))
