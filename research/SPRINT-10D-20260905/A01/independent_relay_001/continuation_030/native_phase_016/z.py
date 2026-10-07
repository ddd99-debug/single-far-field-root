from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
root=p.parents[3]
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
old=json.loads(p.joinpath('FROZEN.json').read_text(encoding='utf-8'))
changes=[x['path'] for x in old if sha(root.joinpath(x['path']))!=x['sha256']]
req=json.loads(p.joinpath('req1.json').read_text(encoding='utf-8'))
raw=json.loads(p.joinpath('resp1.json').read_text(encoding='utf-8'))
rr=raw['structuredContent']
rt=json.loads([x['text'] for x in raw['content'] if x['type']=='text'][0])
required=['RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','RESUME.md','NET.md','ACCEPT.md','RESEARCH_MAP.md','S.md','P.md','req1.json','resp1.json','resp1_text.json','resp1_struct.json','B.md','T.md','ATTACK.md']
out={'frozen_checked':len(old),'frozen_changed':changes,'required_present':all(p.joinpath(x).is_file() for x in required),'request_statement_exact':req['statement']==p.joinpath('S.md').read_text(encoding='utf-8'),'request_proof_exact':req['proof']==p.joinpath('P.md').read_text(encoding='utf-8'),'response_statement_exact':rr['statement']==req['statement'],'response_representations_equal':rr==rt,'submitted_binding_unchanged':all(sha(p.joinpath(f))==v for f,v in json.loads(p.joinpath('BIND.json').read_text(encoding='utf-8')).items()),'verdict':rr['verdict'],'critical_errors':len(rr['verification_report']['critical_errors']),'gaps':len(rr['verification_report']['gaps']),'original_goal':'UNRESOLVED','terminal_verdict':'CHECKPOINT','formalization':'none claimed','audit_scope':'mechanical preservation and exact submission binding, not final nonauthor mathematical audit'}
assert not changes and all(out[k] for k in ['required_present','request_statement_exact','request_proof_exact','response_statement_exact','response_representations_equal','submitted_binding_unchanged'])
assert out['verdict']=='correct' and out['critical_errors']==0 and out['gaps']==0
p.joinpath('FINAL_CHECK.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
files=sorted(f for f in p.rglob('*') if f.is_file() and f.name!='CHECKSUMS.sha256')
rows=[sha(f)+'  '+f.relative_to(p).as_posix() for f in files]
p.joinpath('CHECKSUMS.sha256').write_bytes(('\n'.join(rows)+'\n').encode('utf-8'))
assert all(sha(p.joinpath(line.split('  ',1)[1]))==line.split('  ',1)[0] for line in p.joinpath('CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines())
print(json.dumps({**out,'checksummed_files':len(files),'manifest_readback':True}))
