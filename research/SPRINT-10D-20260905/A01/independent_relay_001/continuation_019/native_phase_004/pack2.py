from pathlib import Path
import json,hashlib
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
names=['F.md','G.md','core.py','core.json','alln.py','alln.json','A.md']
parts=[];manifest=[]
for name in names:
 raw=(p/name).read_bytes();s=raw.decode('utf-8')
 manifest.append({'path':name,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)})
 parts.append('\n\n<!-- COMPLETE SUPPLIED FILE: '+name+' -->\n\n'+(s if name.endswith('.md') else '```'+('python' if name.endswith('.py') else 'json')+'\n'+s+'\n```'))
proof=''.join(parts)
statement=(p/'S2.md').read_text(encoding='utf-8')
req={'statement':statement,'proof':proof}
(p/'proof2.md').write_text(proof,encoding='utf-8')
(p/'req2.json').write_text(json.dumps(req,ensure_ascii=False,indent=2),encoding='utf-8')
(p/'closure2.json').write_text(json.dumps({'files':manifest,'finite_rows':'alln_rows.json retained; all 2047 interval checks are executed by complete supplied alln.py and the minimum/count summary is in complete supplied alln.json','proof_sha256':hashlib.sha256(proof.encode()).hexdigest()},indent=2),encoding='utf-8')
print(json.dumps({'request_bytes':(p/'req2.json').stat().st_size,'proof_bytes':len(proof.encode()),'files':names}))
