from pathlib import Path
import json
lane=Path(__file__).resolve().parent
p=lane/'flat_crossing_candidate'
proof=(lane/'contact_helper'/'FLAT_CROSSING_TEST.md').read_text(encoding='utf-8')
request={'statement':(p/'statement.md').read_text(encoding='utf-8'),'proof':proof}
for name,content in [('blueprint.md',proof),('verification_request.json',json.dumps(request,ensure_ascii=False,indent=2)+'\n'),('STATUS.json',json.dumps({'native_verification':'NOT_RUN','scope':'complete auxiliary local continuation countertest','original_goal':'UNRESOLVED','reason':'Preserved complete exact input for a fresh check; not a dependency of either principal native verification'},indent=2)+'\n')]:
    out=p/name
    if out.exists():
        raise SystemExit('Existing input is frozen: '+name)
    out.write_text(content,encoding='utf-8')
print(json.dumps({'candidate_prepared':True,'proof_characters':len(proof),'native_verification':'NOT_RUN'}))
