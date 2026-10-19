from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
assert json.loads((ROOT/'runtime/dispatches/MAIN_005/COMPLETION.json').read_text())['final_exists']
source=ROOT/'native/generation/runtime';dest=ROOT/'results/coordinator/MAIN005_NATIVE_PERSISTENCE';assert not dest.exists();dest.mkdir()
rows=[]
for name in ['MEMORY_ADJUDICATION_REQUEST_005.json','MEMORY_ADJUDICATION_RETURN_005.json','MEMORY_INIT_RETURN_005.json','MEMORY_QUERY_RETURN_005.json','INPUT_HASH_CHECK_005.json','METADATA_BUILD_RETURN_005.json','OPERATIONS_NOTE_005.json','STATUS_005.json','build_main_005_metadata.ps1']:
 p=source/name;assert p.is_file();b=p.read_bytes();(dest/name).write_bytes(b)
 rows.append({'name':name,'source':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
rejected=json.loads((dest/'MEMORY_ADJUDICATION_RETURN_005.json').read_text())
assert rejected['isError'] is True
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Exact existing visible native tool request/returns and QA artifacts; archiving is not retrying or bypassing rejected memory append','append_success':False,'rejection_reason':'Automatic approval review failed: Selected model is at capacity','retry_or_alternate_model_or_direct_memory_write':False,'files':rows}
(dest/'ARCHIVE_MANIFEST.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'memory_append_success':False,'archived_exact_return':True}))
