from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
paths=['research/CB2D_UNIQUENESS/rounds/R004/results/lanes/B/MIXED_ACTION_FULL_SOURCE_001.md','research/CB2D_UNIQUENESS/rounds/R004/results/lanes/R004_C_ADVERSARIAL_SOURCE/C_MIXED_ACTION_CHECK_004.md']
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','scope':'Full visible-text reads, for comparison against the new closed-current attack; no new independent acceptance or old full dependency audit.','files':[{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for p in paths for b in [(REPO/p).read_bytes()]]}
(ROOT/'results/coordinator/READ_LEDGER_004.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'full_reads':len(paths)}))
