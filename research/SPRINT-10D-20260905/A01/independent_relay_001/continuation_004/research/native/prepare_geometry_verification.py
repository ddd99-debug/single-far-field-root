from pathlib import Path
import json
lane=Path(__file__).resolve().parent
p=lane/'exposed_geometry_v1'
request={key:(p/name).read_text(encoding='utf-8') for key,name in [('statement','statement.md'),('proof','blueprint.md')]}
out=p/'verification_request.json'
if out.exists():
    raise SystemExit('Request already frozen; do not overwrite')
out.write_text(json.dumps(request,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(request,ensure_ascii=False))
