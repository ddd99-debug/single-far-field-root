from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
old=json.loads((p.parent/'phase_008'/'old.json').read_bytes())
bad=[n for n,h in old.items() if not (p.parent/n).is_file() or sha(p.parent/n)!=h]
reports={}
for phase in ['phase_008','phase_009','phase_010']:
 q=p.parent/phase;lines=(q/'CHECKSUMS.sha256').read_text().splitlines();changes=[]
 for line in lines:
  h,n=line.split('  ',1)
  if not (q/n).is_file() or sha(q/n)!=h:changes.append(n)
 reports[phase]={'checked':len(lines),'changes':changes}
reqs={}
for num,S,P in [(1,'S.md','P.md'),(2,'S2.md','P2.md')]:
 req=json.loads((p/f'req{num}.json').read_bytes())
 assert req['statement'].encode()==(p/S).read_bytes() and req['proof'].encode()==(p/P).read_bytes()
 reqs[str(num)]={'statement_bytes':(p/S).stat().st_size,'proof_bytes':(p/P).stat().st_size,'statement_sha256':sha(p/S),'proof_sha256':sha(p/P),'request_sha256':sha(p/f'req{num}.json')}
 if (p/f'resp{num}.json').exists():
  resp=json.loads((p/f'resp{num}.json').read_bytes());reps=[resp['structuredContent']]+[json.loads(c['text']) for c in resp['content'] if c.get('type')=='text']
  assert len(reps)==2 and all(r['statement']==req['statement'] for r in reps)
  assert reps[0]==reps[1]
  reqs[str(num)]['actual_verdict']=reps[0]['verdict'];reqs[str(num)]['critical_errors']=len(reps[0]['verification_report']['critical_errors']);reqs[str(num)]['gaps']=len(reps[0]['verification_report']['gaps']);reqs[str(num)]['response_representations']=2
assert not bad and all(not v['changes'] for v in reports.values())
data={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'earlier_phase002_through007_checked':len(old),'earlier_changes':bad,'frozen_manifests':reports,'requests':reqs,'original_goal':'UNRESOLVED','exact_response_scope':'Complete native tool values and both supplied representations; no inaccessible raw HTTP byte assertion.','backend_identity':'UNVERIFIED'}
(p/'INTEGRITY.json').write_bytes(json.dumps(data,indent=2).encode())
print(json.dumps(data,indent=2))
