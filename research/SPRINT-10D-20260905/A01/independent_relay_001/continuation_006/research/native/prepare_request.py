from pathlib import Path
import json, hashlib, sys
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_006'
folder=lane/sys.argv[1]
assert folder.resolve().is_relative_to(lane)
dest=folder/'verification_request.json'
if dest.exists(): raise RuntimeError('Immutable request already exists')
request={k:(folder/n).read_text(encoding='utf-8') for k,n in [('statement','statement.md'),('proof','blueprint.md')]}
dest.write_text(json.dumps(request,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'request_path':dest.relative_to(root).as_posix(),'statement_chars':len(request['statement']),'proof_chars':len(request['proof']),'proof_sha256':hashlib.sha256((folder/'blueprint.md').read_bytes()).hexdigest()}))
