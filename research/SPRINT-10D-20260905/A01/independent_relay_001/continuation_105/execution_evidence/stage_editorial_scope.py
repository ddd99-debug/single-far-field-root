from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess
A=Path(__file__).resolve().parents[1];R=A.parent;REPO=R.parents[3]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
source=R.relative_to(REPO).as_posix()+'/continuation_095/phase089/manuscript/appendices/editorial_scope.tex'
commit='d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5';base='724f7f4d465281220a0c88c1a54769d794265854'
raw=subprocess.run(['git','show',commit+':'+source],cwd=REPO,capture_output=True,check=True).stdout
assert subprocess.run(['git','show',base+':'+source],cwd=REPO,capture_output=True,check=True).stdout==raw
assert (REPO/source).read_bytes()==raw
dest=G/'inputs/c105/C095_v003/manuscript/appendices/editorial_scope.tex';assert not dest.exists()
dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
rec={'observed_utc':datetime.now(timezone.utc).isoformat(),'initial_manifest_preserved':True,
 'entries':[{'source_commit':commit,'same_bytes_at_baseline':base,'source_repo_path':source,
 'staged_path':dest.relative_to(G).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}]}
for path in [A/'INPUT_MANIFEST_SUPPLEMENT_001.json',G/'INPUT_MANIFEST_C105_SUPPLEMENT_001.json']:
    assert not path.exists();path.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
msg='Exact missing editorial_scope.tex is now staged under inputs/c105/C095_v003/manuscript/appendices/editorial_scope.tex. Read INPUT_MANIFEST_C105_SUPPLEMENT_001.json for frozen C095/base byte binding. Original manifest preserved. Continue actual derivations.'
control=A/'runtime/native_execution_001/control/STEER001_INPUT.json';assert not control.exists()
control.write_text(json.dumps({'method':'turn/steer','params':{'threadId':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',
 'expectedTurnId':'01a10231-53ad-71b0-8713-cec6adc807c3','input':[{'type':'text','text':msg}]}},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(rec,ensure_ascii=False))
