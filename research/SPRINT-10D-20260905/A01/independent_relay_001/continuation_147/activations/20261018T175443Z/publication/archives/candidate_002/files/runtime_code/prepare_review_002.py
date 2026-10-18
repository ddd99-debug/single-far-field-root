from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,os

def lp(p):
 s=str(Path(p).absolute())
 return Path('\\\\?\\'+s) if os.name=='nt' and not s.startswith('\\\\?\\') else Path(s)
A=lp(Path(__file__).resolve().parents[1]);G=A/'native/generation';M=G/'results/c147';R=G/'data/c147.refs';P=M/'review_002'
V=lp('C:/Users/dell/src/Rethlas/agents/verification');VD=V/'data/c147_20261018T175443Z_review002.refs'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=datetime.now(timezone.utc)
def load(p):return json.loads(p.read_bytes().decode('utf-8-sig'))
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
K=load(A/'RUN_CONTRACT.json');reg=load(A/'runtime/ROLE_REGISTRY.json')
assert now<datetime.fromisoformat(K['fresh_latest_start_utc'])
assert reg['native_verifications_inflight']==0 and len([r for r in reg['roles'] if r['state']=='active'])<2
assert not (A/'runtime/STOP_NOW.json').exists()
ready=load(M/'REVIEW_READY_002.json');assert ready['status']=='FROZEN_READY_FOR_COORDINATOR_REVIEW'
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
for row in load(A/'publication/LAST_PUBLICATION.json').get('files',{}).values():
 if all(k in row for k in ('remote_commit','remote_path','bytes','sha256')):
  origins[row['sha256']]={'ref':row['remote_commit'],'path':row['remote_path'],'bytes':row['bytes'],'sha256':row['sha256']}
rows=[]
for row in load(P/'DEPENDENCY_BINDINGS_002.json')['dependencies']:
 source_path=row.get('source_path',row.get('path'));assert source_path
 src=G/source_path;raw=src.read_bytes();assert len(raw)==row['bytes'] and sha(raw)==row['sha256']
 dst=VD/source_path;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(raw)
 e={'original_author_path':source_path,'actual_bytes':len(raw),'actual_sha256':sha(raw),'verification_relative_path':dst.relative_to(V).as_posix(),'actually_provided':True}
 origin=origins.get(e['actual_sha256'])
 if origin:
  name=row.get('packet_path','dependencies/'+src.name);out=P/name;out.parent.mkdir(parents=True,exist_ok=True)
  if out.exists():assert out.read_bytes()==raw
  else:out.write_bytes(raw)
  e.update({'packet_path':name,'original_binding':origin})
 else:e['not_republished_by_dependency_copy']=True
 rows.append(e)
packet_files=[]
for src in sorted(P.iterdir()):
 if not src.is_file():continue
 raw=src.read_bytes();(VD/src.name).write_bytes(raw);packet_files.append({'name':src.name,'bytes':len(raw),'sha256':sha(raw)})
instructions="# One fresh non-author native audit: C147 frozen packet002 N1-N5\nIndependently verify the exact new statement and complete proof, with all actual earlier proofs supplied. Do not infer a new claim from any old correct label. This is one new context, separate from both author and review001. Review001 A-E are supplied as exact full dependencies, not re-submitted as new results; their applicability must be checked. The original C146 coordinator review004-B proof and all actually used source proofs are supplied. Do not mix it with the different C146 author packet004.\n\nCheck N1-N5 in full: arbitrary smooth D and its parallel wall (including arbitrary genus), whole-source gaps and the exact first fixed-wall incidence, both Green terms and signs, nonzero plane charge, precontact versus endpoint/postcontact topology, the actual initial source3-chain and finite detour, zero-class versus full-germ identity, exact cap boundary and root labels, loss of compact positive source clearance, original G repair. For the finite patches verify a complete compact family, all directions/edges/corners and the entire eta neighborhood, no hidden shrinking of original G or old d1. Check Helper005's complete box, deeper end and half-side examples, actual A0 source-cut inequalities, and what is not excluded about A1 and old leaves. Check the actual Q residual and prescribed-target distances. For N4 verify full original F/d1 projection, fixed-leaf width quantifiers, and holomorphic-disc mean inequality without assuming a smooth stratum. For N5 pay the entire G/T/real-exterior/original-A1 source history, positive margins, overlap identities, real projections of the actual F, and finite counts. Check the short regular-value proof used for the seam. No original material or hidden-fluid face can be deleted.\n\nCorrectness is separate from terminal contribution: this submission expressly does not prove a new useful same-Q middle patch outside the complete old zero atlas, an actual arrival correction, an original-pair exclusion, T_QN or general CB. The unchecked larger-A1 target inequality, live section14, and Helper006's meromorphic diagnostic are OUTSIDE the request. Do not accept them by implication. The actual source-class path N5 is off Q and must not be assigned zero labels. Retain arbitrary fixed kappa, original unit plane, both actual full sharp phases and all quantifiers.\n\nDo not spawn roles or nested verification/Horizon, resume any Goal, change permissions/configuration or retry any actual refusal. Native memory/search were refused and have not been reauthorized; no memory initialization is claimed. The original C147 authorization covers ordinary mathematical result files. The installed report helper was observed to trigger memory initialization. Do not invoke it to repeat that denied action. The ordinary mathematical result record may be written in the required structured format to the native designated result path, preserving the refusal and without emulating or claiming memory initialization. If that ordinary write itself is refused, stop and report the actual tool error. Tool errors and mathematical rejections are distinct. Requested gpt-6-astra/ultra; backend identity UNKNOWN. Root plus original author plus this verifier is at most three roles. One verification at a time, unchanged 3600-second per-call bound and original hard end 2026-10-19T03:54:43.887Z. Return the installed strict JSON with every error/gap and exact scope.\n"
intro='\nProvided root relative to native verification workspace: '+VD.relative_to(V).as_posix()+'\n'
index='\n# Actual complete input bytes\n'+''.join('\n- '+r['original_author_path']+' -> '+r['verification_relative_path']+'; '+str(r['actual_bytes'])+' bytes; SHA-256 '+r['actual_sha256'] for r in rows)
statement=(P/'STATEMENT_PACKET_002.md').read_text(encoding='utf-8-sig')
proof=(P/'PROOF_PACKET_002.md').read_text(encoding='utf-8-sig')
deps=(P/'DEPENDENCIES_PACKET_002.md').read_text(encoding='utf-8-sig')
atlas=(P/'PDE_FRONT_ATLAS_PACKET_002.md').read_text(encoding='utf-8-sig') if (P/'PDE_FRONT_ATLAS_PACKET_002.md').exists() else ''
prompt=instructions+intro+index
(P/'ACTUAL_REVIEW_PROMPT.md').write_text(prompt,encoding='utf8')
req=json.dumps({'statement':statement,'proof':proof+'\n\n'+atlas+'\n\n'+deps+'\n\n'+prompt},ensure_ascii=False).encode('utf8')
(P/'REQUEST.json').write_bytes(req)
save(P/'DEPENDENCY_BINDINGS.json',{'sources':rows,'complete_supplied':True,'no_verdict_inherited':True})
save(P/'NATIVE_DEPENDENCY_PROVISION.json',{'at':now.isoformat(),'provided_root':str(VD),'native_workspace':str(V),'files':rows,'complete_packet_files':packet_files,'external_papers_local_review_only':True})
save(P/'REQUEST_BINDING.json',{'at':now.isoformat(),'request_sha256':sha(req),'request_bytes':len(req),'statement_sha256':sha((P/'STATEMENT_PACKET_002.md').read_bytes()),'proof_sha256':sha((P/'PROOF_PACKET_002.md').read_bytes()),'dependencies_sha256':sha((P/'DEPENDENCIES_PACKET_002.md').read_bytes()),'new_non_author_context':True,'requested_model':'gpt-6-astra','requested_effort':'ultra','backend_attestation':'UNKNOWN','source_count':len(rows),'dispatch_performed':False,'later_author_notes_not_accepted':True})
save(P/'INFLIGHT_STATE.json',{'status':'PREPARED_NOT_DISPATCHED','at':now.isoformat(),'request_sha256':sha(req)})
(P/'NATIVE_PREPARATION_SCRIPT.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'status':'PREPARED_NOT_DISPATCHED','sources':len(rows),'request_bytes':len(req),'request_sha256':sha(req)}))
