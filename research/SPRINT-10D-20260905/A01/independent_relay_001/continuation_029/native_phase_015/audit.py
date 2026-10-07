from pathlib import Path,PurePosixPath
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
root=p.parents[3]
def sha(b):return hashlib.sha256(b).hexdigest()
def load(n):return json.loads((p/n).read_text(encoding='utf-8'))
rows=[]
for n,sn,pn in [('1','S.md','P.md'),('3','S3.md','P3.md'),('4','S4.md','P4.md'),('5','S5.md','P5.md')]:
 req=load('req'+n+'.json');resp=load('resp'+n+'.json')
 blocks=[c['text'] for c in resp['content'] if c.get('type')=='text']
 assert len(blocks)==1,n
 inner=json.loads(blocks[0]);assert inner==resp['structuredContent'],n
 assert req['statement']==(p/sn).read_text(encoding='utf-8')==inner['statement'],n
 assert req['proof']==(p/pn).read_text(encoding='utf-8'),n
 row={'request':'req'+n+'.json','statement':sn,'proof':pn,'response':'resp'+n+'.json','verdict':inner['verdict'],'critical_errors':len(inner['verification_report']['critical_errors']),'gaps':len(inner['verification_report']['gaps']),'both_response_representations_identical':True,'exact_statement_and_proof_match':True}
 row['sha256']={x:sha((p/x).read_bytes()) for x in [row['request'],sn,pn,row['response']]}
 rows.append(row)
(p/'BIND.json').write_bytes(json.dumps(rows,ensure_ascii=False,indent=2).encode('utf-8'))
old=load('FROZEN.json');checked=[]
for r in old:
 rel=PurePosixPath(r['path']);assert not rel.is_absolute() and '..' not in rel.parts
 b=(root/Path(*rel.parts)).read_bytes();h=sha(b)
 assert h==r['sha256'],r['path']
 checked.append({'path':r['path'],'sha256':h,'unchanged':True})
q={'scope':'Exact original problem and full inventoried phase014 packet; no assertion of baseline hashes for uninventoried earlier phases. No writes to earlier phases were performed.','frozen_files_checked':len(checked),'all_unchanged':True,'files':checked,'actual_native_requests':['req1.json','req3.json','req4.json','req5.json'],'never_submitted':['req2.json','req2b.json'],'bindings':'BIND.json','original_goal':'UNRESOLVED','terminal_verdict':'CHECKPOINT'}
(p/'AUDIT.json').write_bytes(json.dumps(q,ensure_ascii=False,indent=2).encode('utf-8'))
print(json.dumps({'bound_requests':len(rows),'frozen_unchanged':len(checked),'all_actual_verdicts':[r['verdict'] for r in rows]}))
