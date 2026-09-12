from pathlib import Path
import hashlib,json
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
out=[]
for name in ['phase_003','phase_002_complex_dipole']:
 d=p.parent/name;rows=[]
 for line in (d/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
  if not line.strip():continue
  expected,rel=line.split('  ',1);f=d/rel
  actual=hashlib.sha256(f.read_bytes()).hexdigest()
  rows.append({'path':rel,'expected':expected,'actual':actual,'same':expected==actual})
 out.append({'phase':name,'checked':len(rows),'all_unchanged':all(x['same'] for x in rows),'files':rows})
(p/'oldcheck.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps([{k:v for k,v in x.items() if k!='files'} for x in out],indent=2))
assert all(x['all_unchanged'] for x in out)
