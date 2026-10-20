from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
R=A/'runtime';O=A/'native/generation/results/c155';sha=lambda b:hashlib.sha256(b).hexdigest();now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
spec=importlib.util.spec_from_file_location('c155_owned_observation',R/'finish_c155_controls_001.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
owned=[{**p,'role':r['role']}for r in reg['roles']for p in r.get('owned_processes',[])]
for n in ('NATIVE_REVIEW_LAUNCH_001.json','NATIVE_REVIEW_LAUNCH_002.json'):
 owned.append({**json.loads((R/n).read_bytes()),'role':n})
observed=[{**mod.observe(p),'role':p['role']}for p in owned]
assert all(v['status'] in {'EXITED','NOT_PRESENT','IDENTITY_REUSED_NOT_OWNED'}for v in observed)
save(R/'FINAL_ROLE_AUDIT.json',{'at':now(),'activation_id':reg['activation_id'],'native_inflight':0,'all_owned_model_processes_terminal':True,'observations':observed,'local_effective_models':'gpt-6-astra / ultra / priority, per actual final argv and config probes','provider_internal_requests_and_attestation':'UNKNOWN','roles_were_sequential':'root+author, then root+fresh verifier 001, then root+fresh verifier 002','old_goal_mutated':False})
checked=[]
for dirname in ('review_001','review_002'):
 p=O/dirname
 for row in json.loads((p/'FROZEN_MANIFEST.json').read_bytes())['files']:
  b=(p/row['path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
 checked.append({'packet':dirname,'frozen_manifest_sha256':sha((p/'FROZEN_MANIFEST.json').read_bytes()),'actual_verdict':json.loads((p/'ACTUAL_RESPONSE.json').read_bytes())['verdict'],'all_frozen_inputs_unchanged':True})
for line in (O/'packet_001/CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
 if not line.strip() or line.startswith('#'):continue
 h,n=line.split('  ',1);assert sha((O/'packet_001'/n).read_bytes())==h
input_count=0
for line in (A/'inputs/CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
 if not line.strip() or line.startswith('#'):continue
 h,n=line.split(None,1);n=n.lstrip('*');assert sha((A/'inputs'/n).read_bytes())==h;input_count+=1
save(R/'FINAL_INPUT_AND_BINDING_AUDIT.json',{'at':now(),'fixed_task_commit':'945a205ec4ab64550aad039c73606ec3c5b47e93','fixed_checksum_entries_rechecked':input_count,'author_packet_001_unchanged':True,'native_inputs':checked,'only_one_concentrated_repair':True,'source_bytes_are_not_math_acceptance':True})
prod=R/'producer_sources';files=[]
for p in sorted(Path('G:/').glob('c155_*.py')):
 target=prod/p.name
 if target.exists():assert target.read_bytes()==p.read_bytes(),p.name
 else:target.write_bytes(p.read_bytes())
 files.append({'source_name':p.name,'sha256':sha(p.read_bytes()),'source_byte_equal':True})
save(R/'PRODUCER_SOURCES_BINDING.json',{'at':now(),'files':files,'prepared_is_not_executed':True,'actual_execution_is_in_tool_and_runtime_receipts':True})
archive=A/'publication/archive_nonmodel_002.py';s=archive.read_text(encoding='utf8')
s=s.replace("'COORDINATOR_RECONSTRUCTION.json','PROOF_DIFF.patch'","'COORDINATOR_RECONSTRUCTION.json','DISPLAY_CONSTANTS.json','PROOF_DIFF.patch'")
archive.write_text(s,encoding='utf8',newline='\n')
save(R/'watchdog/ARCHIVER_IDENTITY_006.json',{'at':now(),'path':'publication/archive_nonmodel_002.py','sha256':sha(archive.read_bytes()),'only_allowlisted_public_math_runtime_artifacts':True,'permission_or_authentication_behavior_changed':False,'no_snapshot_created_before_this_revision':not (A/'publication/LAST_PUBLICATION.json').exists()})
print(json.dumps({'input_count':input_count,'frozen_inputs_unchanged':True,'owned_models_terminal':True,'producer_sources':len(files)}))
