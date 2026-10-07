from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
out={'bindings':[],'scope':'Exact saved native MCP representations, not an unexposed raw HTTP byte stream.'}
for n,sn,pn in [(1,'S.md','P.md'),(2,'S2.md','P2.md')]:
 req=json.loads((p/f'req{n}.json').read_bytes())
 assert req['statement'].encode()==(p/sn).read_bytes()
 assert req['proof'].encode()==(p/pn).read_bytes()
 d={'request':f'req{n}.json','statement':sn,'proof':pn,'request_sha256':sha(p/f'req{n}.json'),'statement_sha256':sha(p/sn),'proof_sha256':sha(p/pn)}
 if (p/f'resp{n}.json').exists():
  resp=json.loads((p/f'resp{n}.json').read_bytes()); a=json.loads(resp['content'][0]['text']); b=resp['structuredContent']
  assert a==b and a['statement']==req['statement']
  d.update({'response':f'resp{n}.json','response_sha256':sha(p/f'resp{n}.json'),'verdict':a['verdict'],'errors':a['verification_report']['critical_errors'],'gaps':a['verification_report']['gaps'],'representations_equal':True})
 else: d['response_status']='pending'
 out['bindings'].append(d)
B=(p/'B.md').read_bytes()
for name in ['P.md','P2.md']: assert B in (p/name).read_bytes()
out['complete_B_in_both_proofs']=True
dep=json.loads((p/'dep.json').read_bytes()); assert sha(p.parent/'phase_009'/'N.md')==dep['source_sha256']; assert hashlib.sha256(B).hexdigest()==dep['extraction']['extracted_sha256']
out['frozen_B_source_unchanged']=True
prior=p.parent/'phase_013'; checked=0
for line in (prior/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
 if not line.strip(): continue
 expected,rel=line.split(None,1); rel=rel.strip().lstrip('*'); f=prior/rel
 assert f.is_file(),str(f)
 assert sha(f)==expected,(rel,expected,sha(f)); checked+=1
out['phase013_frozen_entries_checked']=checked
(p/'BIND.json').write_bytes(json.dumps(out,indent=2).encode()); print(json.dumps(out,indent=2))
