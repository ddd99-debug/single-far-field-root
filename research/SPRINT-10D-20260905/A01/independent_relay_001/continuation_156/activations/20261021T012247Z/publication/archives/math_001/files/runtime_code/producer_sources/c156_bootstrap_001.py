from pathlib import Path, PurePosixPath
from datetime import datetime, timezone, timedelta
import base64, hashlib, importlib.util, json, re

ROOT=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
A=ROOT/'continuation_156/activations/20261021T012247Z'
T0='2026-10-21T01:22:47.952981+00:00'
assert not A.exists(), 'Existing C156 activation: reconcile, never restart'
A.mkdir(parents=True,exist_ok=False)
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
save(A/'FIRST_CONSUMPTION.json',{'activation_id':'C156_20261021T012247Z','first_local_consumption_utc':T0,'hard_end_utc':(datetime.fromisoformat(T0)+timedelta(hours=10)).isoformat(),'basis':'First actual local tool invocation for this authorization; includes all preparation; no model yet dispatched'})
I=A/'inputs';R=A/'runtime';I.mkdir();R.mkdir()
ref='ec2f68bec5f6a77d96a4e3149f8b3e8c0b0476bd'
prefix='prompts/RETHLAS_C156_RESONANT_SOURCE_DEFECT_20261021'
old=ROOT/'continuation_155/activations/20261020T201109Z/publication/archive_nonmodel_002.py'
spec=importlib.util.spec_from_file_location('c156_readonly_channel',old)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.WRITE=False;m.OP=R/'input_github_reads';m.OP.mkdir()
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
rows=[]
def directory(path):
    for item in m.api('contents/'+path+'?ref='+ref):
        if item['type']=='dir':directory(item['path']);continue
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
directory(prefix)
checks=[]
for line in (I/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip() or line.lstrip().startswith('#'):continue
    match=re.fullmatch(r'([0-9a-fA-F]{64})\s+\*?(.+)',line);assert match,line
    relative=PurePosixPath(match[2].strip())
    if str(relative).startswith(prefix+'/'):relative=relative.relative_to(prefix)
    assert not relative.is_absolute() and '..' not in relative.parts
    raw=(I/relative.as_posix()).read_bytes()
    checks.append({'path':relative.as_posix(),'expected':match[1].lower(),'actual':sha(raw),'equal':sha(raw)==match[1].lower()})
assert all(x['equal'] for x in checks)
refs=m.api('git/matching-refs/heads/author/')
matches=[x for x in refs if re.search(r'c(?:15[6-9]|1[6-9]\d|[2-9]\d\d)(?:-|/|$)',x['ref'],re.I)]
result={'at':now(),'fixed_commit':ref,'files':rows,'checks':checks,'author_C156_or_successor_refs':matches,'remote_mutations':0}
save(I/'INPUT_READBACK.json',result)
print(json.dumps({'at':now(),'activation':str(A),'T0':T0,'input_files':len(rows),'checksums':len(checks),'all_equal':True,'C156_or_successor_refs':matches,'files':[x['relative_path'] for x in rows]},ensure_ascii=False))
