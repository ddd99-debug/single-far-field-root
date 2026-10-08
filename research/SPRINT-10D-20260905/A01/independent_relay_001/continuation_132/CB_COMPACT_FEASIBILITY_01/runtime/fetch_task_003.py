"""Read immutable task bytes via the existing authenticated private GitHub channel."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json, urllib.request
REPO=Path('G:/RH_A01_20260908_001/publication')
R=REPO/'research/SPRINT-10D-20260905/A01/independent_relay_001'
B=Path(__file__).resolve().parents[1]
I=B/'input'
COMMIT='c278c986df24c757239f2679a9c84283c96a594b'
BASE='4c91b836ce3a5308da2066da9ff28c4045c95fd3'
PREFIX='prompts/web_tasks/CB_COMPACT_FEASIBILITY_01/'
spec=importlib.util.spec_from_file_location('existing_private_readonly_channel',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
op=B/'runtime/operation_input_read_003'
assert not op.exists()
op.mkdir(parents=True)
p.OP=op;p.WRITE=False
pr_metadata,_=p.api('pulls/91')
p.check_pr(pr_metadata,'609bc2a1521f1570cff4396a03b8b1db42061381')
assert pr_metadata['head']['repo']['private'] is True
assert not (I/'TASK.md').exists() and not (I/'MANIFEST.json').exists()
I.mkdir(parents=True,exist_ok=True)
rows=[]
for name in ('TASK.md','MANIFEST.json'):
 path=PREFIX+name
 url='https://api.github.com/repos/ddd99-debug/single-far-field-root/contents/'+path+'?ref='+COMMIT
 req=urllib.request.Request(url,headers={'Authorization':'Bearer '+p.CREDENTIAL,'Accept':'application/vnd.github.raw+json','X-GitHub-Api-Version':'2022-11-28'})
 with urllib.request.urlopen(req,timeout=60) as response:
  raw=response.read();status=response.status;request_id=response.headers.get('X-GitHub-Request-Id')
 raw.decode('utf-8')
 (I/name).write_bytes(raw)
 rows.append({'path':path,'local_path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'http_status':status,'request_id':request_id,'immutable_ref':COMMIT})
receipt={'at':datetime.now(timezone.utc).isoformat(),'repository':'ddd99-debug/single-far-field-root','task_commit':COMMIT,'mathematical_baseline':BASE,'exact_raw_files':rows,'credential_or_full_private_transcript_exported':False,'checkout_reset_merge_or_fetch':False,'automatic_retry':False}
(I/'RAW_READ_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
