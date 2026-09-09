from pathlib import Path
import hashlib,json,datetime
relay=Path(r'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001')
out=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
record=json.loads((out/'INPUT_BINDING.json').read_text(encoding='utf-8'))
for row in record['inputs']:assert sha(relay/row['source'])==row['sha256'],row['source']
mechanical=json.loads((out/'MECHANICAL_BINDING.json').read_text(encoding='utf-8'))
for row in mechanical['resume_inputs']:assert sha(relay/row['source'])==row['sha256'],row['source']
target=out/'FREEZE_MANIFEST.json';assert not target.exists()
files=[{'path':p.relative_to(out).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(out.rglob('*')) if p.is_file() and p!=target]
target.write_text(json.dumps({'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'PHASE4 final document scope and M73 receipt review, not original-goal completion or Git/CI/publication approval','self_excluded':target.name,'files':files},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(files),'review_sha256':sha(out/'FINAL_SCOPE_REVIEW.md'),'manifest_sha256':sha(target),'all_current_inputs_still_bound':True}))
