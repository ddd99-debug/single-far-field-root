from pathlib import Path
import json,hashlib,shutil,datetime
r=Path(__file__).resolve().parents[1]
done=json.loads((r/'runtime/dispatches/R_004/COMPLETION.json').read_text(encoding='utf-8'))
assert done['exit_code']==0 and done['final_exists']
src=r/'results/frozen/MAIN_003';dst=r/'native/R/input/inbox/MAIN_003'
assert src.is_dir() and not dst.exists();shutil.copytree(src,dst)
support=r/'native/R/input/inbox/REVIEW_ADDENDUM_005';assert not support.exists();support.mkdir(parents=True)
for name in ['R_004_REFERENCE_SUPPLY.json','FIXED_HISTORY_MANIFEST.json']:
 shutil.copyfile(r/'runtime'/name,support/name)
files=[{'path':p.relative_to(r/'native/R').as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for d in [dst,support] for p in sorted(d.rglob('*')) if p.is_file()]
prompt=r/'input/prompts/R_005.md'
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':files,'prompt_sha256':hashlib.sha256(prompt.read_bytes()).hexdigest(),'review_scope':'Late geometry sources and new MAIN003 only; no retroactive R004 read/acceptance'}
(r/'runtime/R_005_INPUT_DELIVERY.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(files),'prompt_sha256':out['prompt_sha256']}))
