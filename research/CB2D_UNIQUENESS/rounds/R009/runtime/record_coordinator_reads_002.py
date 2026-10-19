from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
paths=['research/CB2D_UNIQUENESS/rounds/R008/results/frozen/MAIN_002/PERSONAL_DERIVATION_002_v2.md','research/CB2D_UNIQUENESS/rounds/R007/results/frozen/C_002/C002_ACTUAL_SOURCE_ATTACK.md','research/CB2D_UNIQUENESS/rounds/R007/results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md']
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','reading_scope':'full actual visible tool output; truncated join in combined R007 display paid by separate end/beginning reads','files':[{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for p in paths for b in [(REPO/p).read_bytes()]],'status':'scope/duplication comparison, no new independent acceptance'}
p=ROOT/'results/coordinator/READ_LEDGER_002.json';p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'recorded':len(paths)}))
