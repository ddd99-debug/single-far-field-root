from pathlib import Path
import json
lane=Path(__file__).resolve().parent
p=lane/'global_reduction_v1'
pre=(lane/'exposed_geometry_v1'/'blueprint.md').read_text(encoding='utf-8')
ext=(p/'proof_extension.md').read_text(encoding='utf-8')
proof='# Complete prerequisite proof, followed by the new reduction\n\n'+pre+'\n\n# New global reduction proof\n\n'+ext
request={'statement':(p/'statement.md').read_text(encoding='utf-8'),'proof':proof}
for name,content in [('blueprint.md',proof),('verification_request.json',json.dumps(request,ensure_ascii=False,indent=2)+'\n')]:
    out=p/name
    if out.exists():
        raise SystemExit('Existing input is frozen: '+name)
    out.write_text(content,encoding='utf-8')
print(json.dumps(request,ensure_ascii=True))
