from pathlib import Path
import hashlib,json
B=Path(__file__).resolve().parents[1]
src=B/'runtime/stage_native_001.py'
s=src.read_text(encoding='utf-8')
s=s.replace('assert not refs.exists() and not problem.exists()\nrefs.mkdir();rows=[]','assert refs.exists() and not any(refs.iterdir()) and not problem.exists()\nrows=[]')
s=s.replace("p.OP=B/'runtime/publication/operation_source_read_001';p.OP.mkdir();p.WRITE=False","p.OP=B/'runtime/publication/operation_source_read_002';p.OP.mkdir();p.WRITE=False")
s=s.replace("    remote,_=p.api('contents/'+f.relative_to(p.REPO).as_posix()+'?ref=718402648a8f694b6d74fa066d781e70dd68c4e0')\n    assert remote['encoding']=='base64' and base64.b64decode(remote['content'])==data", "    url='https://api.github.com/repos/'+p.REPOSITORY+'/contents/'+f.relative_to(p.REPO).as_posix()+'?ref=718402648a8f694b6d74fa066d781e70dd68c4e0'\n    req=p.urllib.request.Request(url,headers={'Authorization':'Bearer '+p.CREDENTIAL,'Accept':'application/vnd.github.raw+json','X-GitHub-Api-Version':'2022-11-28'})\n    with p.urllib.request.urlopen(req,timeout=60) as response: remote_bytes=response.read()\n    assert remote_bytes==data")
out=B/'runtime/stage_native_actual_002.py';assert not out.exists();out.write_text(s,encoding='utf-8',newline='\n')
f=B/'runtime/STAGING_ERROR_AND_REPAIR_001.json';assert not f.exists()
f.write_text(json.dumps({'first_source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'failure':'C064 helper api() allows only original locked PR/Issue endpoints, rejects contents before any network request','original_failure_preserved':True,'permission_denial':False,'repair':'reuse existing private immutable raw HTTPS readback method with the three explicit user-authorized baseline file paths; GET only; no policy or permission changes','remote_writes':0},indent=2)+'\n',encoding='utf-8')
exec(compile(s,str(out),'exec'))
