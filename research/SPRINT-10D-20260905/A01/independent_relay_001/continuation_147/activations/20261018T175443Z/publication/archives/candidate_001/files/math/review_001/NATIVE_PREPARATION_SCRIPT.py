from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,os

def lp(p):
 s=str(Path(p).absolute())
 return Path('\\\\?\\'+s) if os.name=='nt' and not s.startswith('\\\\?\\') else Path(s)
A=lp(Path(__file__).resolve().parents[1]);G=A/'native/generation';M=G/'results/c147';R=G/'data/c147.refs';P=M/'review_001'
V=lp('C:/Users/dell/src/Rethlas/agents/verification');VD=V/'data/c147_20261018T175443Z_review001.refs'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=datetime.now(timezone.utc)
def load(p):return json.loads(p.read_bytes().decode('utf-8-sig'))
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
K=load(A/'RUN_CONTRACT.json');reg=load(A/'runtime/ROLE_REGISTRY.json')
assert now<datetime.fromisoformat(K['fresh_latest_start_utc'])
assert reg['native_verifications_inflight']==0 and len([r for r in reg['roles'] if r['state']=='active'])<2
assert not (A/'runtime/STOP_NOW.json').exists()
ready=load(M/'REVIEW_READY.json');assert ready['status']=='FROZEN_READY_FOR_COORDINATOR'
assert sha((P/'CHECKSUMS.sha256').read_bytes())==ready['packet_manifest_sha256']
assert not VD.exists() and not (P/'REQUEST.json').exists()
for line in (P/'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
 if not line.strip():continue
 expected,name=line.split(None,1);assert sha((P/name.strip().lstrip('*')).read_bytes())==expected
VD.mkdir(parents=True)
origins={}
for file in ('SOURCE_BINDINGS.json','C146_INHERITED_SOURCE_BINDINGS.json','C146_REVIEW004_DEPENDENCY_BINDINGS.json'):
 for row in load(R/file)['sources']:
  b=row.get('original_binding',row)
  if all(k in b for k in ('ref','path','bytes','sha256')):origins[b['sha256']]={k:b[k] for k in ('ref','path','bytes','sha256')}
rows=[]
for row in load(P/'DEPENDENCY_BINDINGS_001.json')['dependencies']:
 src=G/row['path'];raw=src.read_bytes();assert len(raw)==row['bytes'] and sha(raw)==row['sha256']
 dst=VD/row['path'];dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(raw)
 e={'original_author_path':row['path'],'actual_bytes':len(raw),'actual_sha256':sha(raw),'verification_relative_path':dst.relative_to(V).as_posix(),'actually_provided':True}
 origin=origins.get(e['actual_sha256'])
 if origin:
  name='dependencies/'+src.name;out=P/name;out.parent.mkdir(parents=True,exist_ok=True)
  if out.exists():assert out.read_bytes()==raw
  else:out.write_bytes(raw)
  e.update({'packet_path':name,'original_binding':origin})
 else:e['not_republished_by_dependency_copy']=True
 rows.append(e)
packet_files=[]
for src in sorted(P.iterdir()):
 if not src.is_file():continue
 raw=src.read_bytes();(VD/src.name).write_bytes(raw);packet_files.append({'name':src.name,'bytes':len(raw),'sha256':sha(raw)})
instructions='''# One fresh non-author native audit: C147 frozen packet001 A-E
Independently verify the complete frozen statement and proof, including all actual source/topology/PDE dependencies needed for their exact scope. Do not assume an earlier correct verdict makes a new claim true. The original proof files and complete primary paper text, PDF and formula images are actually supplied in the directory below. All original data/... and results/... references resolve relative to that provided directory; the exact mapping follows.

Check all five scopes A-E. In particular: actual017 selected roots and original R_g; plus/minus null cases and the finite hostile geometry; maximum-modulus boundary repair; the complete constant-coefficient Persson argument, factorial weights, full slice and cone matching; the explicit complex-orthogonal boost including beta=0; orientation and class of the constructed lifted sphere; all source/root gaps and actual initial homotopy inside G; fixed-target Stokes on the complete two-term Green form; finite mesh and full ambient gluing; the Q-relative-open identity; and the exact class obstruction at equality. For mixed fronts check every proposed face and the limitations of the counterexample lacking Q data. For E retain all T/G/A1 faces, the exact original F,d1, and the fixed-frequency entire test, and do not enlarge a support-method obstruction to a physical pair exclusion. Keep both original phases, original plane, all walls and all quantifiers.

Scope and contribution are distinct: a correct mechanism theorem does not close T_QN, general CB, the full-old-zero-atlas middle arrival, or a correction budget. The webpage candidate and helper inputs were author proposals, not accepted premises. Later author research is outside this frozen request. Do not take the unproved first arrow as a theorem hypothesis that proves the original task.

Do not spawn roles or nested verification/Horizon, resume a Goal, change permissions/configuration, or retry any actual approval refusal by a different entry. The current original C147 user task authorizes mathematical review and ordinary result records; no rejected memory/service action has been reauthorized. Record tool failures distinctly from mathematical errors and do not fabricate a return. Requested gpt-6-astra/ultra, actual backend attestation UNKNOWN. The other two active roles are coordinator and original author. One native request at a time; installed per-call bound 3600 seconds and activation hard end 2026-10-19T03:54:43.887Z apply. Return the installed strict structured verdict with every error/gap and its exact scope.
'''
intro='\nProvided root relative to native verification workspace: '+VD.relative_to(V).as_posix()+'\n'
index='\n# Actual complete input bytes\n'+''.join('\n- '+r['original_author_path']+' -> '+r['verification_relative_path']+'; '+str(r['actual_bytes'])+' bytes; SHA-256 '+r['actual_sha256'] for r in rows)
statement=(P/'STATEMENT_PACKET_001.md').read_text(encoding='utf-8-sig')
proof=(P/'PROOF_PACKET_001.md').read_text(encoding='utf-8-sig')
deps=(P/'DEPENDENCIES_PACKET_001.md').read_text(encoding='utf-8-sig')
atlas=(P/'PDE_FRONT_ATLAS_PACKET_001.md').read_text(encoding='utf-8-sig')
prompt=instructions+intro+index
(P/'ACTUAL_REVIEW_PROMPT.md').write_text(prompt,encoding='utf8')
req=json.dumps({'statement':statement,'proof':proof+'\n\n'+atlas+'\n\n'+deps+'\n\n'+prompt},ensure_ascii=False).encode('utf8')
(P/'REQUEST.json').write_bytes(req)
save(P/'DEPENDENCY_BINDINGS.json',{'sources':rows,'complete_supplied':True,'no_verdict_inherited':True})
save(P/'NATIVE_DEPENDENCY_PROVISION.json',{'at':now.isoformat(),'provided_root':str(VD),'native_workspace':str(V),'files':rows,'complete_packet_files':packet_files,'external_papers_local_review_only':True})
save(P/'REQUEST_BINDING.json',{'at':now.isoformat(),'request_sha256':sha(req),'request_bytes':len(req),'statement_sha256':sha((P/'STATEMENT_PACKET_001.md').read_bytes()),'proof_sha256':sha((P/'PROOF_PACKET_001.md').read_bytes()),'dependencies_sha256':sha((P/'DEPENDENCIES_PACKET_001.md').read_bytes()),'new_non_author_context':True,'requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','source_count':len(rows),'dispatch_performed':False,'later_author_notes_not_accepted':True})
save(P/'INFLIGHT_STATE.json',{'status':'PREPARED_NOT_DISPATCHED','at':now.isoformat(),'request_sha256':sha(req)})
(P/'NATIVE_PREPARATION_SCRIPT.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'status':'PREPARED_NOT_DISPATCHED','sources':len(rows),'request_bytes':len(req),'request_sha256':sha(req)}))
