"""Read only the human-authorized immutable GitHub task via existing auth."""
from pathlib import Path
from datetime import datetime,timezone
import base64,hashlib,importlib.util,json,urllib.request

H=Path(__file__).resolve().parent
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
COMMIT='3038d490001286b22a79a3d24d6a7ea027fddedd'
PREFIX='prompts/web_tasks/CB_POST_7H_01/'
spec=importlib.util.spec_from_file_location('existing_connected_github',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
p.OP=H;p.WRITE=False
pr,_=p.api('pulls/91')
assert pr['head']['repo']['full_name']=='ddd99-debug/single-far-field-root'
assert pr['head']['repo']['private'] is True
headers={'Authorization':'Bearer '+p.CREDENTIAL,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'}
rows=[]
for leaf in ('TASK.md','MANIFEST.json'):
    path=PREFIX+leaf
    url='https://api.github.com/repos/ddd99-debug/single-far-field-root/contents/'+path+'?ref='+COMMIT
    before=datetime.now(timezone.utc).isoformat()
    with urllib.request.urlopen(urllib.request.Request(url,headers=headers,method='GET'),timeout=60) as response:
        assert response.status==200
        result=json.loads(response.read())
    assert result['type']=='file' and result['path']==path and result['encoding']=='base64'
    raw=base64.b64decode(result['content'])
    oid=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    assert result['sha']==oid and result['size']==len(raw)
    dest=H/leaf
    assert not dest.exists()
    dest.write_bytes(raw)
    rows.append({'repository_path':path,'local_filename':leaf,'immutable_commit':COMMIT,'bytes':len(raw),'git_blob_sha1':oid,'sha256':hashlib.sha256(raw).hexdigest(),'byte_exact':True,'http_status':200,'read_started_utc':before,'read_finished_utc':datetime.now(timezone.utc).isoformat()})
receipt={'source':'Existing connected repository GitHub credential, GET only; no account or configuration change.','repository':'ddd99-debug/single-far-field-root','private_repository':True,'task_commit':COMMIT,'PR91_head_observed':pr['head']['sha'],'files':rows,'checkout_reset_merge_or_fetch':False,'remote_write':False,'credentials_or_private_transcripts_exported':False,'new_Goal_or_math_request':False}
(H/'INPUT_READ_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
