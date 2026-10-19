from pathlib import Path
import json,hashlib,datetime,sys
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
tag=sys.argv[1];assert tag.replace('_','').isalnum()
rows=[]
for m in sorted((ROOT/'results/frozen').glob('*/FROZEN_MANIFEST.json')):
 meta=json.loads(m.read_text(encoding='utf-8'));bad=[]
 for x in meta['files']:
  p=m.parent/x['path']
  if not p.is_file():bad.append({'path':x['path'],'reason':'missing'});continue
  b=p.read_bytes()
  if len(b)!=x['bytes'] or hashlib.sha256(b).hexdigest()!=x['sha256']:bad.append({'path':x['path'],'reason':'byte/hash mismatch'})
 rows.append({'stage':m.parent.name,'files':len(meta['files']),'all_equal':not bad,'mismatches':bad})
prompts=[]
for p in sorted((R/'dispatches').glob('*/DISPATCH.json')):
 stage=p.parent.name;d=json.loads(p.read_text(encoding='utf-8'));raw=ROOT/'input/prompts'/f'{stage}.md';visible=p.parent/'ACTUAL_VISIBLE_PROMPT.md';b=raw.read_bytes()
 prompts.append({'stage':stage,'saved_prompt_sha256':hashlib.sha256(b).hexdigest(),'dispatch_hash_equal':hashlib.sha256(b).hexdigest()==d['prompt_sha256'],'actual_visible_exists':visible.is_file(),'actual_visible_equal':visible.is_file() and visible.read_bytes()==b,'model':d['model'],'effort':d['effort'],'backend_weights':'UNKNOWN'})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'frozen':rows,'prompts':prompts,'frozen_all_equal':all(x['all_equal'] for x in rows),'prompt_all_equal':all(x['dispatch_hash_equal'] and x['actual_visible_equal'] for x in prompts),'mathematical_acceptance':False}
dest=ROOT/'delivery'/f'{tag}_FROZEN_AND_PROMPT_AUDIT.json'
with dest.open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'tag':tag,'frozen_stages':len(rows),'prompt_stages':len(prompts),'frozen_all_equal':out['frozen_all_equal'],'prompt_all_equal':out['prompt_all_equal']}))
assert out['frozen_all_equal'] and out['prompt_all_equal']
