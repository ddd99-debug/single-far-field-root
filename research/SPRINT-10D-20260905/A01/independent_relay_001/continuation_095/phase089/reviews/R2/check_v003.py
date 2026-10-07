from pathlib import Path
import hashlib,json,datetime,os,difflib,subprocess,re
W=Path.cwd().resolve()
if os.name=='nt':W=Path('\\\\?\\'+str(W))
O=W/'staged_continuation/continuation_095/phase089'
R=O/'reviews/R2'
F2=O/'review_freeze/v002';F3=O/'review_freeze/v003'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
utc=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
b2=json.loads((F2/'INPUT_BINDING.json').read_text());b3=json.loads((F3/'INPUT_BINDING.json').read_text())
assert sha(F3/'INPUT_BINDING.json')=='20144d64239dc834626406eeb0eb9977fa35330e8ef22a63c23ad244df3cba64'
old={x['path']:x for x in b2['files']};new={x['path']:x for x in b3['files']}
records=[]
for name,v in new.items():
 p=F3/name;actual=sha(p)
 assert actual==v['sha256'] and p.stat().st_size==v['bytes']
 records.append({'path':name,'sha256':actual,'bytes':p.stat().st_size})
changed=[n for n in new if n in old and new[n]['sha256']!=old[n]['sha256']]
added=[n for n in new if n not in old];removed=[n for n in old if n not in new]
diffs=[]
for name in changed:
 if name.endswith(('.tex','.md','.diff','.json','.csv')) and not name.startswith('manuscript/') and name not in ['SOURCE_MAP_EVIDENCE.json','HISTORICAL_HEADING_MAP.md']:
  a=(F2/name).read_text(encoding='utf-8-sig').splitlines(True);b=(F3/name).read_text(encoding='utf-8-sig').splitlines(True)
  diffs.append(''.join(difflib.unified_diff(a,b,fromfile='v002/'+name,tofile='v003/'+name)))
(R/'V003_COMPLETE_TEXT_DIFF.txt').write_text('\n'.join(diffs),encoding='utf-8')
result={'utc':utc(),'binding_sha256':sha(F3/'INPUT_BINDING.json'),'file_count':len(records),'all_hashes_match':True,'files':records,'changed':changed,'added':added,'removed':removed,'diff_sha256':sha(R/'V003_COMPLETE_TEXT_DIFF.txt')}
(R/'V003_HASH_AND_DELTA.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='files'},indent=2))
print('\n'.join(diffs))
