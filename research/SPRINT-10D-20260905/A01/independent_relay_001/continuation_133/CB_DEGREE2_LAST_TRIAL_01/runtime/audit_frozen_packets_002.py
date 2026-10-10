from pathlib import Path
import hashlib,json,datetime
r=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
b=r/'continuation_133/CB_DEGREE2_LAST_TRIAL_01'
n=r/'continuation_097/native/generation/results/c018_topology/T038'
sha=lambda x:hashlib.sha256(x).hexdigest()
out={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verification':'byte integrity only, not mathematical acceptance','packets':[]}
for name,expected in [('review_packet001','3ff93f2136c9726e34cdfe98425619204014f3b1627ec23940df0e68527d32f3'),('review_packet002','3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1')]:
    p=n/name; raw=(p/'CHECKSUMS.sha256').read_bytes(); assert sha(raw)==expected
    entries=[]
    for line in raw.decode().splitlines():
        if not line.strip(): continue
        h,rel=line.split(maxsplit=1); rel=rel.lstrip('*')
        f=p/rel; assert f.resolve().is_relative_to(p.resolve()); data=f.read_bytes(); assert sha(data)==h,(name,rel)
        entries.append({'path':rel,'bytes':len(data),'sha256':h})
    actual={f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file()}
    assert actual=={e['path'] for e in entries}|{'CHECKSUMS.sha256'}
    out['packets'].append({'packet':name,'checksums_sha256':expected,'all_files_verified':len(actual),'entries':entries})
old=json.loads((b/'runtime/PROTECTED_NATIVE_T037_001.json').read_bytes())
for row in old['all_files_byte_bindings']:
    data=(Path(old['native_original_root'])/row['path']).read_bytes()
    assert len(data)==row['bytes'] and sha(data)==row['sha256'],row['path']
out['old_native_files_unchanged']=len(old['all_files_byte_bindings'])
out['initial_reviews_unchanged']=[]
for role,expected in [('R1','dea6a180a8a258018ddac1b99902cd03c02d7a279c9a6192a31a3af4137fc4bd'),('R2','fdea21e7b89f8e12c0e04651f79f52f61bee1715bde00ff9da9457277e04420b')]:
    p=n/'reviewers'/role; data=(p/'INITIAL_REPORT.md').read_bytes(); assert sha(data)==expected
    out['initial_reviews_unchanged'].append({'role':role,'bytes':len(data),'sha256':expected})
outpath=b/'runtime/ROOT_PACKET002_AND_PRIOR_BYTE_AUDIT.json'
assert not outpath.exists()
outpath.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'at':out['at'],'packets':[{k:v for k,v in x.items() if k!='entries'} for x in out['packets']],'old_native_files_unchanged':out['old_native_files_unchanged'],'initial_reviews_unchanged':out['initial_reviews_unchanged']},ensure_ascii=False))
