from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

base=Path(__file__).resolve().parent
names=['STATEMENT.md','PROOF.md','STATEMENT_V2.md','PROOF_V2.md','V2_DELTA.md','SYMBOLIC_CHECK_STDLIB.py','SYMBOLIC_CHECK_STDLIB.log','SYMBOLIC_CHECK_V2_STDLIB.py','SYMBOLIC_CHECK_V2_STDLIB.log']
binding={'observed_utc':datetime.now(timezone.utc).isoformat(),'role':'C092_A1','status':'AUTHOR_CANDIDATES_NO_A1_VERIFIER','files':{}}
for name in names:
    data=(base/name).read_bytes()
    binding['files'][name]={'bytes':len(data),'sha256':sha256(data).hexdigest()}
(base/'AUTHOR_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
manifest=[]
for path in sorted(base.rglob('*')):
    if path.is_file() and path.name!='CHECKSUMS.sha256':
        manifest.append(sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(base).as_posix())
(base/'CHECKSUMS.sha256').write_text('\n'.join(manifest)+'\n',encoding='utf-8')
print(json.dumps(binding,indent=2))
