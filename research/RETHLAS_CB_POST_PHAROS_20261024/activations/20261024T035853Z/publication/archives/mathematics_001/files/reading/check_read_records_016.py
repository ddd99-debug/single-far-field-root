from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1];R=A/'reading'
U={u['sha256']:u for u in json.loads((R/'UNIQUE_CONTENT_INITIAL.json').read_text(encoding='utf8'))}
rr=[json.loads(l)for l in (R/'READ_RECEIPTS.jsonl').read_text(encoding='utf8').splitlines()if l]
verified=[]
for r in rr:
 u=U[r['sha256']];h=r['sha256']
 candidates=[A/'native'/role/'input/public_corpus'/(h+u['ext'])for role in ['reader_A','reader_B']]
 candidates.append(Path(r'\\wsl.localhost\Ubuntu-24.04\home\ddd\src\Pharos\runtime\ops\pause-upload-20261023T163013Z\restored-paused-20261023t163013z')/u['representative'])
 p=next(p for p in candidates if p.is_file());b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h and len(b)==r['bytes'];n=len(b.decode('utf8').splitlines(keepends=True))
 ints=sorted(r['coverage']['intervals']);end=0
 for l,e in ints:assert 1<=l<=end+1 and l<=e<=n;end=max(end,e)
 assert end==n and r['coverage']['eof_reached']and r['coverage']['complete']
 s=A/r['summary_path'];assert hashlib.sha256(s.read_bytes()).hexdigest()==r['summary_sha256']
 verified.append({'sha256':h,'actual_source_lines':n,'recorded_end_line':end,'summary_sha256':r['summary_sha256'],'structural_validation':True})
manifest=[json.loads(l)for l in(R/'READ_MANIFEST.jsonl').read_text(encoding='utf8').splitlines()if l]
assert len(manifest)==38161 and len({v['logical_path']for v in manifest})==38161
known={r['sha256']for r in rr}
assert all((v['status']=='FULL_READ')==(v['sha256']in known)for v in manifest)
out={'at':datetime.now(timezone.utc).isoformat(),'structural_checks_pass':True,'full_read_complete':False,'proof_validation':False,'semantic_reading_not_proved_by_script':True,'verified_receipts':verified,'logical_paths':len(manifest)}
(R/'READ_RECORD_STRUCTURE_CHECK.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps({'structural_checks_pass':True,'receipts':len(verified),'logical_paths':len(manifest),'full_read_complete':False}))
