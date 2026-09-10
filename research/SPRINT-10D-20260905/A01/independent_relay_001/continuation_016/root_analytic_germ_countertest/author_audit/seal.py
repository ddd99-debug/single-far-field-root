from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
bind=json.loads((D/'SOURCE_BINDING.json').read_bytes())
assert Path(bind['source_path']).read_bytes()==(D/'SOURCE_PROOF.md').read_bytes()
assert H((D/'SOURCE_PROOF.md').read_bytes())==bind['sha256']
assert json.loads((D/'EXACT_OUTPUT.json').read_bytes())['source_sha256']==H((D/'exact_checks.py').read_bytes())
def wb(p,b):
 with p.open('xb')as f:f.write(b)
def jb(o):return(json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode()
wb(D/'ACTUAL_RECEIPT.json',jb({'full_source_read_tool':'1ecb4a','source_snapshot_tool':'ead9a5',
 'exact_diagnostic_tool':'36658f','exact_diagnostic_exit_code':0,'mathematical_verdict':'AUTHOR cross-check: no error found within exact stated hypotheses; not fresh verification',
 'source_unchanged':True,'source_sha256':bind['sha256'],'exact_output_sha256':H((D/'EXACT_OUTPUT.json').read_bytes())}))
files=[{'path':p.relative_to(D).as_posix(),'bytes':p.stat().st_size,'sha256':H(p.read_bytes())}for p in sorted(D.rglob('*'))if p.is_file()]
wb(D/'MANIFEST.json',jb({'files':files,'scope':'All earlier private review files; no self-reference.'}))
lines=[r['sha256']+'  '+r['path']for r in files]+[H((D/'MANIFEST.json').read_bytes())+'  MANIFEST.json']
wb(D/'CHECKSUMS.sha256',('\n'.join(sorted(lines))+'\n').encode())
for line in lines:
 h,n=line.split('  ',1);assert H((D/n).read_bytes())==h
print(json.dumps({'status':'PRIVATE_AUTHOR_REVIEW_SEALED','review_sha256':H((D/'AUTHOR_REVIEW.md').read_bytes()),
 'source_sha256':bind['sha256'],'exact_output_sha256':H((D/'EXACT_OUTPUT.json').read_bytes()),
 'manifest_sha256':H((D/'MANIFEST.json').read_bytes()),'checksums_sha256':H((D/'CHECKSUMS.sha256').read_bytes())},indent=2))

