from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];G=A/'native/generation';M=G/'results/c143';O=M/'review_008'
V=Path('C:/Users/dell/src/Rethlas/agents/verification');D=V/'data/c143_20261016T022404Z_review008.refs'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
now=datetime.now(timezone.utc);K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
assert now<datetime.fromisoformat(K['fresh_latest_start_utc']) and not (A/'runtime/STOP_NOW.json').exists()
ready_raw=(M/'REVIEW_READY_008.json').read_bytes();ready=json.loads(ready_raw)
assert ready['packet_version']=='008' and ready['ready_for_independent_review'] and not ready['independent_acceptance']
assert json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())['native_verifications_inflight']==0
O.mkdir(exist_ok=False);D.mkdir(parents=True,exist_ok=False)
files=[]
for row in ready['files']:
 src=G/row['path'];b=src.read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256'] and src.read_bytes()==b
 dest=D/row['path'];dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
 files.append({**row,'verification_relative_path':dest.relative_to(V).as_posix(),'actually_provided':True})
(O/'AUTHOR_REVIEW_READY.json').write_bytes(ready_raw)
names=['STATEMENT_PACKET_008.md','PROOF_PACKET_008.md','DEPENDENCIES_PACKET_008.md'];texts={}
for name in names:
 b=(M/name).read_bytes();(O/name).write_bytes(b);texts[name]=b.decode('utf8')
save(O/'DEPENDENCY_PROVISION.json',{'at':now.isoformat(),'workspace':str(V),'files':files,'complete_carrying_sources_supplied':True,'author_still_researching':False,'frozen_packet_only':True})
index='\n\n# Exact supplied originals in this verifier workspace\n'
for r in files:index+='\n- '+r['role']+': `'+r['verification_relative_path']+'`; '+str(r['bytes'])+' bytes; SHA-256 '+r['sha256']+'.'
instructions=(A/'runtime/REVIEW_008_INSTRUCTIONS.md').read_text(encoding='utf8')
body=texts['PROOF_PACKET_008.md']+'\n\n'+texts['DEPENDENCIES_PACKET_008.md']+index+instructions
request={'statement':texts['STATEMENT_PACKET_008.md'],'proof':body};raw=json.dumps(request,ensure_ascii=False).encode('utf8');(O/'REQUEST.json').write_bytes(raw)
save(O/'REQUEST_BINDING.json',{'at':now.isoformat(),'packet':'008','request_bytes':len(raw),'request_sha256':sha(raw),'author_readiness_sha256':sha(ready_raw),'submitted_files':[{'path':n,'bytes':len((O/n).read_bytes()),'sha256':sha((O/n).read_bytes())}for n in names],'source_count':len(files),'requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','new_context':True,'max_native_inflight':1,'max_active_model_roles':3,'timeout_seconds':3600,'dispatch_performed':False})
save(O/'INFLIGHT_STATE.json',{'at':now.isoformat(),'status':'PREPARED_NOT_DISPATCHED','request_sha256':sha(raw)})
print(json.dumps({'packet':str(O),'request_bytes':len(raw),'request_sha256':sha(raw),'sources_provided':len(files)}))
