from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
completion=json.loads((R/'adjudication/COMPLETION.json').read_text(encoding='utf-8'))
assert completion['exit_code']==0 and completion['final_exists']
src=ROOT/'native/generation/results/cb2d/CB2D-R001-20261016/recovery/R006_REVIEW_RECOVERY_01'
old=json.loads((ROOT/'reviews/frozen_author/AUTHOR_PACKET_MANIFEST.json').read_text(encoding='utf-8'))
for e in old['files']:assert hashlib.sha256((src/e['file']).read_bytes()).hexdigest()==e['sha256'],'Original author packet overwritten'
dest=ROOT/'reviews/final_author_response';dest.mkdir(parents=True,exist_ok=True)
assert not (dest/'RESPONSE_PACKET_MANIFEST.json').exists()
names=['SOURCE_ENDPOINT_ERRATUM.md','ADJUDICATION.md','FINAL_CLAIM_TABLE.md','NEXT_DECISION_FINAL.md','ADJUDICATION_READ_LEDGER.json']
entries=[]
for name in names:
 b=(src/name).read_bytes();(dest/name).write_bytes(b)
 entries.append({'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'native_original':str(src/name),'status':'AUTHOR_RESPONSE_NOT_RECHECKED'})
obs=json.loads((R/'adjudication/PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
manifest={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'same_original_main':obs['thread_ids'],'actual_turn':obs['actual_model_contexts'][-1]['turn_id'],'first_report_sha256':'901071163b02253b5666de031ef20f98004bf225ee715ad9ea7d93dbc4b237e9','status':'AUTHOR_RESPONSE_NOT_RECHECKED','original_frozen_author_files_unchanged':True,'files':entries}
b=(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode('utf-8');(dest/'RESPONSE_PACKET_MANIFEST.json').write_bytes(b);(R/'FINAL_AUTHOR_FREEZE_RECEIPT.json').write_bytes(b)
print(json.dumps({'files':len(entries),'at_utc':manifest['frozen_at_utc'],'status':manifest['status']}))
