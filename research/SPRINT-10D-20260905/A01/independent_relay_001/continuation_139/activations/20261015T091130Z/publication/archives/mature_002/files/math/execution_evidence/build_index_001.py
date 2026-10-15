from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util,shutil
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c139';sha=lambda b:hashlib.sha256(b).hexdigest()
s=importlib.util.spec_from_file_location('archive_index_policy',A/'publication/archive_nonmodel_001.py');arc=importlib.util.module_from_spec(s);s.loader.exec_module(arc)
for n in ['ACTUAL_INCREMENT.json','REPOSITORY_GUARD_BEFORE.json']:
 shutil.copyfile(A/'runtime'/n,M/n)
P=M/'execution_evidence';P.mkdir(exist_ok=True)
for n in ['verify_packet_001.py','bind_verifier_001.py','save_public_evidence_001.py','build_index_001.py']:
 shutil.copyfile(A/'runtime'/n,P/n)
shutil.copyfile(A/'publication/archive_nonmodel_001.py',P/'archive_nonmodel_001.py')
rows=[]
for p in sorted(M.rglob('*')):
 if p.is_file() and p.name not in ('RESULT_INDEX.md','RESULT_INDEX.json') and arc.allowed_math(p.relative_to(M)):
  b=p.read_bytes();rows.append({'path':p.relative_to(M).as_posix(),'bytes':len(b),'sha256':sha(b),'git_blob_sha1':arc.blob(b)})
response=M/'review_001/ACTUAL_RESPONSE.json';status=json.loads(response.read_bytes()).get('verdict') if response.exists() else 'PENDING_NO_ACTUAL_RETURN'
index={'generated_at':datetime.now(timezone.utc).isoformat(),'task':'C139','native_verdict_observed':status,'scope':'B_all only: sphere reference versus arbitrary stated smooth CB competitor','files':rows,'file_count':len(rows),'omitted_original_source_copies':'See SOURCE_CHECK_001.json and DEPENDENCY_SOURCE_INDEX.json fixed commit/path/hash mappings; full sources also occur in exact bound review request. No private transcript exported.','manifest_and_index_self_hash_excluded':True,'general_N':'UNRESOLVED','general_X':'UNRESOLVED','general_CB':'UNRESOLVED'}
(M/'RESULT_INDEX.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
head='# C139 complete object index\n\nNative review status observed when this index was built: **'+status+'**. This index is generated from existing bytes and does not adjudicate mathematics.\n\n'
head+='- [Exact statement](STATEMENT.md)\n- [Complete proof](PROOF.md)\n- [Precise dependencies](DEPENDENCIES.md) and [fixed source links/hashes](DEPENDENCY_SOURCE_INDEX.json)\n- [Scope comparison](SCOPE_DELTA.md)\n- [Actual review request binding](review_001/REQUEST_BINDING.json), [full original request](review_001/REQUEST.json), [native identity binding](review_001/NATIVE_REQUEST_BINDING.json)\n'
if response.exists():head+='- [Actual independent response](review_001/ACTUAL_RESPONSE.json) and [return binding](review_001/RESPONSE_BINDING.json)\n'
if (M/'FINAL_RESULT.md').exists():head+='- [Final mathematical result](FINAL_RESULT.md)\n'
head+='- [Future interface assessment only](NEXT_DECISION.md)\n- [Bounded literature comparison](LITERATURE_BOUNDARY_COORDINATOR.md)\n- [Input and actual dispatch mapping](TASK_RESULT_MAP.json)\n- [Full byte/hash inventory](RESULT_INDEX.json)\n\n'
head+='The original author freeze and its pending labels remain unchanged. Any later acceptance is bound separately; it does not rewrite the old C138 scope. General N/X/CB uniqueness is unresolved. No C140 is authorized.\n\n| Object | Bytes | SHA-256 |\n|---|---:|---|\n'
head+=''.join('| ['+r['path']+']('+r['path']+') | '+str(r['bytes'])+' | `'+r['sha256']+'` |\n' for r in rows)
(M/'RESULT_INDEX.md').write_text(head,encoding='utf8')
print(json.dumps({'indexed_files':len(rows),'actual_native_verdict':status,'index_sha256':sha((M/'RESULT_INDEX.json').read_bytes())}))
