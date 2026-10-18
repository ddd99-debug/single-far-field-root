from pathlib import Path
import json,hashlib,datetime,difflib
R=Path(__file__).resolve().parents[1];G=R/'native/generation';D=R/'delivery/native_main_handoff_004'
assert (R/'runtime/dispatches/MAIN_004/COMPLETION.json').is_file()
assert not D.exists();D.mkdir(parents=True)
rows=[]
for p in sorted((G/'runtime').glob('*004*.json')):
 b=p.read_bytes();json.loads(b);(D/p.name).write_bytes(b)
 rows.append({'source':p.relative_to(G).as_posix(),'archived_name':p.name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(D/'INTERFACE_RETURN_MANIFEST.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Exact saved public native memory/hash-check/search/handoff JSON returns of completed MAIN004. No private model reasoning. API text transport is not a claim of original proof file byte preservation.','files':rows},indent=2)+'\n',encoding='utf-8')
src=R/'native/B/input/inbox/MAIN004_WORKING_SNAPSHOT';dst=R/'input/working_snapshots/MAIN004_FOR_B003'
assert not dst.exists();dst.mkdir(parents=True)
for p in src.iterdir():
 assert p.is_file();(dst/p.name).write_bytes(p.read_bytes())
old=(dst/'PERSONAL_DERIVATION_004.md').read_bytes();new=(R/'results/frozen/MAIN_004/PERSONAL_DERIVATION_004.md').read_bytes()
delta=''.join(difflib.unified_diff(old.decode('utf-8').splitlines(keepends=True),new.decode('utf-8').splitlines(keepends=True),fromfile='exact B003 working input',tofile='final frozen MAIN004'))
(dst/'TO_FINAL.patch').write_text(delta,encoding='utf-8')
(dst/'FINAL_COMPARISON_BINDING.json').write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'working_sha256':hashlib.sha256(old).hexdigest(),'working_bytes':len(old),'final_sha256':hashlib.sha256(new).hexdigest(),'final_bytes':len(new),'diff_sha256':hashlib.sha256((dst/'TO_FINAL.patch').read_bytes()).hexdigest(),'B003_original_input_not_replaced':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'public_interface_returns':len(rows),'working_snapshot_bytes':len(old),'final_body_bytes':len(new)}))
