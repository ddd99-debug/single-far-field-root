from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z')
N=A/'native/generation'; O=N/'results/c156'; R=A/'runtime'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
assert json.loads((R/'controller/MAIN_LAST_RETURN.json').read_bytes())['turn']['status']=='completed'
assert (R/'controller/PROCESS_EXIT.json').is_file()
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight']==0 and all(r['state']!='active' for r in reg['roles'])
checks=[]
for line in (O/'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
 if not line.strip():continue
 h,p=line.split('  ',1); f=N/p; raw=f.read_bytes();assert sha(raw)==h,p
 checks.append({'path':p,'bytes':len(raw),'sha256':h})
assembly=json.loads((O/'FROZEN_ASSEMBLY.json').read_bytes())
for r in assembly['embedded_bodies']:
 raw=(N/r['container']).read_bytes()[r['offset']:r['offset']+r['bytes']]
 assert sha(raw)==r['sha256'] and raw==(N/r['path']).read_bytes(),r['path']
P=O/'review_001';P.mkdir(exist_ok=False)
names=['STATEMENT.md','PROOF.md','DEPENDENCIES.md','SCOPE.md','FIRST_UNPROVED.md',
       'PHYSICAL_EQUIVALENCE.md','BLOCK_AND_FORCING.md','DEFECT_CONSTRUCTION.md',
       'FOLLOWTHROUGH_RADIATION_DUAL.md','CALIBRATION.md','FROZEN_ASSEMBLY.json',
       'STATE_DELTA.json','NONZERO_CERTIFICATE.md','NONZERO_CERTIFICATE_FOLLOWTHROUGH.md']
for name in names:(P/name).write_bytes((O/name).read_bytes())
for relative in ('scripts/exact_checks.js','scripts/exact_checks.py','logs/exact_checks.log','logs/python_attempt.md'):
 p=P/relative;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((O/relative).read_bytes())
(P/'AUTHOR_CHECKSUMS.sha256').write_bytes((O/'CHECKSUMS.sha256').read_bytes())
request={'statement':(P/'STATEMENT.md').read_bytes().decode('utf8'),'proof':(P/'PROOF.md').read_bytes().decode('utf8')}
save(P/'NATIVE_REQUEST.json',request)
meta={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C156_20261021T012247Z',
      'native_consumed_fields':['statement','proof'],'author_thread':'01a15c11-aebf-7f32-a031-febafdbf106f',
      'reviewer_must_be_distinct':True,'author_completed':True,
      'actual_target':'S1-S5 scoped mechanism CHECKPOINT; A156 is NOT asserted',
      'accepted_if_correct':['S1 physical equivalence/injectivity with full original experiment (preparation)',
       'S2 full Hankel normalization, finite candidate and preserved volume forcing (preparation)',
       'S3 exact radiation matrix kernel/range limitation including singular C, and candidate-specific identities',
       'S4 full-wall series and complete tail only under rho Rmax<r_*; no lower bound or physical exclusion',
       'S5 exact same-candidate spherical calibration only'],
      'not_accepted':['A156','new quartic physical exclusion','nonzero quartic residual','all homothetic uniqueness',
       'general T_QN or CB','new Xi interval or middle reach','complex J construction','Lean formalization'],
      'new_mathematical_mechanism_scope':'Specified compressed radiation annihilator fails; remaining same-candidate residual unproved',
      'complete_dependencies_in_proof':True,'old_C152_C155_not_reaccepted_as_new_C156':True,
      'coordinator_review_is_not_independent_verification':True,
      'source_checks':checks,
      'raw_request_fields':{k:{'bytes':len(v.encode()),'sha256':sha(v.encode()),'CRLF_count':v.count('\r\n'),
         'file_raw_byte_equal':v.encode()==(P/(k.upper()+'.md')).read_bytes()} for k,v in request.items()}}
save(P/'REQUEST.json',meta)
fixed=json.loads((N/'data/c156.refs/FIXED_SOURCE_MAP.json').read_bytes())
deps=[r for r in fixed if r['id'] in ('c152_proof','c155_statement','c155_dependencies','c155_proof')]
save(P/'DEPENDENCY_BINDINGS.json',{'complete_original_bodies_embedded':True,'objects':deps,'embedding_map':'FROZEN_ASSEMBLY.json'})
files=[]
for p in sorted(P.rglob('*')):
 if p.is_file():raw=p.read_bytes();files.append({'path':p.relative_to(P).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
save(P/'FROZEN_MANIFEST.json',{'at':meta['at'],'files':files,'actual_native_dispatch':'NOT_YET','no_self_hash':True})
print(json.dumps({'packet':str(P),'files':len(files),'proof_bytes':len(request['proof'].encode()),'fields':meta['raw_request_fields'],'model_dispatched':False}))
