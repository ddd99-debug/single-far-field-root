from pathlib import Path, PurePosixPath
from datetime import datetime, timezone
import base64, hashlib, importlib.util, json, re

A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
I=A/'inputs';R=A/'runtime'
I.mkdir(exist_ok=False);R.mkdir(exist_ok=False)
ref='945a205ec4ab64550aad039c73606ec3c5b47e93'
prefix='prompts/RETHLAS_C155_CORRELATED_MOMENTS_20261021'
old=A.parents[2]/'continuation_154/activations/20261020T180002Z/publication/archive_nonmodel_002.py'
spec=importlib.util.spec_from_file_location('c155_readonly_channel',old)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.WRITE=False;m.OP=R/'input_github_reads';m.OP.mkdir()
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
rows=[]
def get_directory(path):
    for item in m.api('contents/'+path+'?ref='+ref):
        if item['type']=='dir':get_directory(item['path']);continue
        assert item['type']=='file'
        relative=PurePosixPath(item['path']).relative_to(prefix)
        assert '..' not in relative.parts
        content=m.api('git/blobs/'+item['sha'])
        raw=base64.b64decode(content['content'])
        blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        assert blob==item['sha']
        local=I/relative.as_posix();local.parent.mkdir(parents=True,exist_ok=True)
        assert not local.exists();local.write_bytes(raw)
        rows.append({'path':item['path'],'relative_path':relative.as_posix(),'commit':ref,'bytes':len(raw),'sha256':sha(raw),'git_blob_sha1':blob})
get_directory(prefix)
checks=[]
for line in (I/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip() or line.lstrip().startswith('#'):continue
    match=re.fullmatch(r'([0-9a-fA-F]{64})\s+\*?(.+)',line);assert match,line
    name=match[2].strip()
    relative=PurePosixPath(name)
    if name.startswith(prefix+'/'):relative=relative.relative_to(prefix)
    assert not relative.is_absolute() and '..' not in relative.parts
    raw=(I/relative.as_posix()).read_bytes()
    checks.append({'path':relative.as_posix(),'expected':match[1].lower(),'actual':sha(raw),'equal':sha(raw)==match[1].lower()})
assert all(x['equal'] for x in checks)
refs=m.api('git/matching-refs/heads/author/')
matches=[x for x in refs if re.search(r'c(?:15[5-9]|1[6-9]\d|[2-9]\d\d)(?:-|/|$)',x['ref'],re.I)]
result={'at':now(),'fixed_commit':ref,'files':rows,'checks':checks,'author_C155_or_successor_refs':matches,'remote_mutations':0}
(I/'INPUT_READBACK.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'at':now(),'input_files':len(rows),'checksums':len(checks),'all_equal':True,'C155_or_successor_refs':matches,'files':[x['relative_path'] for x in rows]},ensure_ascii=False))
