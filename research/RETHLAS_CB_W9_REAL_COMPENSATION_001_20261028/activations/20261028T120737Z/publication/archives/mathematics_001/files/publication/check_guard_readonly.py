from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json
A=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('w9_owned_publisher',A/'publication/archive_w9_001.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p)
p.ch.OP=A/'publication/prepublication_readonly_http';p.ch.OP.mkdir(exist_ok=True);p.ch.WRITE=False
start=json.loads((A/'runtime/START_GUARD.json').read_bytes())
local=p.repo_local();main=p.remote_ref('main')['object']['sha'];pr=p.ch.api('pulls/91')['head']['sha'];own=p.remote_ref(p.BRANCH)
assert local==start['local'],'Local original branch or index changed; do not reset'
assert main==start['main'] and pr==start['pr91'],'Protected remote ref changed; investigate without reset'
assert own is None,'W9 owned branch already exists; inspect before a first publication'
r={'at':datetime.now(timezone.utc).isoformat(),'mode':'READ_ONLY','local':local,'main':main,'pr91':pr,'own_branch':p.BRANCH,'own_branch_absent':True,'protected_refs_unchanged':True,'no_checkout_reset_or_ref_mutation':True}
(A/'runtime/PREPUBLICATION_GUARD_READONLY.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(r))
