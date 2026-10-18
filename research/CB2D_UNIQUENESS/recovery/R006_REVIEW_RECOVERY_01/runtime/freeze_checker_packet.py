from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
state=json.loads((R/'checker/COMPLETION.json').read_text(encoding='utf-8'))
assert state['exit_code']==0 and state['final_exists'],'Wait for genuine checker completion'
obs=json.loads((R/'checker/PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
assert obs['thread_ids']==['01a14f4b-bdeb-74b2-8539-d1e2cc74a864']
assert not (R/'adjudication/DISPATCH.json').exists(),'Freeze before author response'
src=ROOT/'native/checker/results';freeze=ROOT/'reviews/frozen_checker'
freeze.mkdir(parents=True,exist_ok=True)
assert not (freeze/'CHECKER_PACKET_MANIFEST.json').exists(),'Do not overwrite first report'
names=['FIRST_REPORT.md','READ_LEDGER.json','REVIEW_SCOPE.md','NEXT_DECISION.md']
dest=ROOT/'native/generation/input/frozen_checker';dest.mkdir(parents=True,exist_ok=True)
entries=[]
for name in names:
 b=(src/name).read_bytes();(freeze/name).write_bytes(b);(dest/name).write_bytes(b)
 entries.append({'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'actual_source':str(src/name)})
m={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checker_thread':obs['thread_ids'][0],'checker_turn':obs['actual_model_contexts'][-1]['turn_id'],'checker_actual_model':obs['actual_model_contexts'][-1]['model'],'checker_actual_effort':obs['actual_model_contexts'][-1]['effort'],'author_response_preceded_report':False,'historical_R006_report':False,'files':entries}
b=(json.dumps(m,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
(freeze/'CHECKER_PACKET_MANIFEST.json').write_bytes(b);(dest/'CHECKER_PACKET_MANIFEST.json').write_bytes(b)
(R/'CHECKER_FREEZE_RECEIPT.json').write_bytes(b)
print(json.dumps({'frozen_files':len(entries),'at_utc':m['frozen_at_utc'],'thread':m['checker_thread']}))
