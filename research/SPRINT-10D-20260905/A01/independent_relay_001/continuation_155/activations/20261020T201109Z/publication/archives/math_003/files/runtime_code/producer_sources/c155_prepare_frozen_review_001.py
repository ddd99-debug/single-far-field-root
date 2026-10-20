from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,shutil
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
O=A/'native/generation/results/c155';C=O/'packet_001';P=O/'review_001'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
assert not P.exists()
checks=[]
for line in (C/'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
 m=re.fullmatch(r'([a-f0-9]{64})\s+\*?(.+)',line)
 assert m,line
 q=C/m[2];b=q.read_bytes();assert sha(b)==m[1],m[2]
 checks.append({'path':m[2],'bytes':len(b),'sha256':m[1]})
P.mkdir()
statement=(C/'STATEMENT.md').read_text(encoding='utf8')
proof=(C/'PROOF.md').read_text(encoding='utf8')
code=(C/'scripts/rotation_rationals.cjs').read_text(encoding='utf8')
cert=(C/'ROTATION_RATIONAL_CERTIFICATE.json').read_text(encoding='utf8')
appendix='\n\n# Exact author arithmetic material supplied to this review\n\nThis code and its recorded output only check the stated rational inequalities; they do not independently prove the analytic or physical theorem. They are supplied as complete author dependencies.\n\n```javascript\n'+code+'\n```\n\nRecorded output:\n```json\n'+cert+'\n```\n'
(P/'STATEMENT.md').write_text(statement,encoding='utf8',newline='\n')
(P/'PROOF.md').write_text(proof+appendix,encoding='utf8',newline='\n')
(P/'EXACT_ARITHMETIC_APPENDIX.md').write_text(appendix,encoding='utf8',newline='\n')
for name in ('DEPENDENCIES.md','SCOPE.md','FIRST_UNPROVED.md','SOURCE_BINDINGS.json'):
 shutil.copyfile(C/name,P/name)
shutil.copyfile(C/'FREEZE.json',P/'AUTHOR_FREEZE.json')
shutil.copyfile(C/'CHECKSUMS.sha256',P/'AUTHOR_CHECKSUMS.sha256')
save(P/'AUTHOR_INPUT_NORMALIZATION.json',{'at':datetime.now(timezone.utc).isoformat(),'author_packet':'packet_001','checked_objects':checks,'proof_raw_bytes':len((C/'PROOF.md').read_bytes()),'proof_raw_sha256':sha((C/'PROOF.md').read_bytes()),'proof_normalized_LF_sha256':sha(proof.encode()),'raw_equals_normalized_LF':(C/'PROOF.md').read_bytes()==proof.encode(),'normalized_whole_author_proof_is_verbatim_prefix':(P/'PROOF.md').read_bytes().startswith(proof.encode()),'added_content':'Exact author arithmetic source and recorded output only; no coordinator followthrough theorem added.'})
save(P/'DEPENDENCY_BINDINGS.json',{'at':datetime.now(timezone.utc).isoformat(),'sources':[],'carrying_bodies_fully_embedded_in_proof':True,'historical_body':'Complete C154 proof is embedded in unchanged author proof; original origin recorded by author SOURCE_BINDINGS.','external_classical_statements':'Precise used statements and reconstruction supplied in PROOF/DEPENDENCIES; no external full-paper redistribution required.','not_submitted':'Coordinator cross-chord followthrough, boundary endpoint note, parked angular calibration and subsequent author research are outside the four-claim acceptance.'})
save(P/'REQUEST.json',{'at':datetime.now(timezone.utc).isoformat(),'role':'fresh_non_author_native_verifier','statement_file':'STATEMENT.md','proof_file':'PROOF.md','instruction':'Independently reconstruct all four frozen claims and all carrying bodies. Do not presume correctness or error. Check the exact complex chord bound, Schatten holomorphy, determinant invariance, physical transpose, full harmonic row, infinite tails, actual two-term Green bridge, dual correlation, endpoints and full-eigenspace pairing. General remaining W/DC and CB are not claimed.','requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','max_native_inflight':1,'authors_are_not_final_reviewers':True,'dispatch_status':'NOT_DISPATCHED'})
request={'statement':(P/'STATEMENT.md').read_text(encoding='utf8'),'proof':(P/'PROOF.md').read_text(encoding='utf8')}
save(P/'NATIVE_REQUEST.json',request)
save(P/'WIRE_BODY_BINDING.json',{'native_interface_fields':['statement','proof'],'statement_utf8_sha256':sha(request['statement'].encode()),'proof_utf8_sha256':sha(request['proof'].encode()),'saved_statement_raw_sha256':sha((P/'STATEMENT.md').read_bytes()),'saved_proof_raw_sha256':sha((P/'PROOF.md').read_bytes()),'decoded_proof_byte_equal_to_saved':request['proof'].encode()==(P/'PROOF.md').read_bytes(),'actual_built_native_prompt_not_yet_observed':True})
rows=[{'path':p.name,'bytes':len(p.read_bytes()),'sha256':sha(p.read_bytes())} for p in sorted(P.iterdir()) if p.is_file()]
save(P/'FROZEN_MANIFEST.json',{'at':datetime.now(timezone.utc).isoformat(),'files':rows,'self_hash_excluded':True,'model_dispatched':False})
print(json.dumps({'review_packet':str(P),'proof_bytes':len((P/'PROOF.md').read_bytes()),'proof_sha256':sha((P/'PROOF.md').read_bytes()),'native_dispatched':False}))
