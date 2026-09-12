from pathlib import Path
import json,hashlib
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
s2=(p/'S2.md').read_text(encoding='utf-8').replace('A.md','A2.md')
s3=(p/'S3.md').read_text(encoding='utf-8')
statement='# Repaired complete submission and executed coupled counterattack\n\nThis new request repairs the exact two findings in resp2; req2/proof2/resp2 and A.md remain unchanged. The complete selected statement is the conjunction of the following two scoped statements. The formal compatibility assertion for the particular LOG family is proved in supplied C.md; it is not assumed for arbitrary higher quadratics. No prior verdict is a premise.\n\n'+s2+'\n\n'+s3
names=['F.md','G.md','C.md','core.py','core.json','alln.py','alln.json','A2.md','proof3.md']
parts=[];manifest=[]
for name in names:
 raw=(p/name).read_bytes();s=raw.decode('utf-8')
 manifest.append({'path':name,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)})
 parts.append('\n\n<!-- COMPLETE SUPPLIED FILE: '+name+' -->\n\n'+(s if name.endswith('.md') else '```'+('python' if name.endswith('.py') else 'json')+'\n'+s+'\n```'))
proof=''.join(parts)
(p/'S4.md').write_text(statement,encoding='utf-8')
(p/'proof4.md').write_text(proof,encoding='utf-8')
(p/'req4.json').write_text(json.dumps({'statement':statement,'proof':proof},ensure_ascii=False,indent=2),encoding='utf-8')
(p/'closure4.json').write_text(json.dumps({'files':manifest,'repaired_rejection':'resp2.json','proof_sha256':hashlib.sha256(proof.encode()).hexdigest(),'req3_status':'prepared standalone draft only, never sent; its complete selected theorem/proof is included in this actual joint req4'},indent=2),encoding='utf-8')
print(json.dumps({'proof_bytes':len(proof.encode()),'request_bytes':(p/'req4.json').stat().st_size,'files':names}))
