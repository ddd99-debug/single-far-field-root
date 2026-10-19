from pathlib import Path
import json,hashlib,datetime,subprocess
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
rows=[]
read=[
'research/CB2D_UNIQUENESS/PROBLEM.md',
'research/CB2D_UNIQUENESS/rounds/R009/TASK.md',
'research/CB2D_UNIQUENESS/rounds/R009/MATH_AND_SOURCES.md',
'research/CB2D_UNIQUENESS/rounds/R009/MANIFEST.json',
'research/CB2D_UNIQUENESS/rounds/R008/REPORT.md',
'research/CB2D_UNIQUENESS/rounds/R008/PROOF_INVENTORY.md',
'research/CB2D_UNIQUENESS/rounds/R008/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md',
'research/CB2D_UNIQUENESS/rounds/R008/results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json',
'research/CB2D_UNIQUENESS/rounds/R008/results/frozen/MAIN_001/PERSONAL_DERIVATION_001_v2.md',
'research/CB2D_UNIQUENESS/rounds/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md',
'research/CB2D_UNIQUENESS/rounds/R008/results/frozen/C_001/DIRECT_N2X2_001.md']
for p in read:
 b=(REPO/p).read_bytes();rows.append({'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'reading':'full visible tool output in current R009 startup; hash verification is separate from mathematical acceptance'})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root; original native main records its own actual readings separately','files':rows,'not_claimed':'No new audit of all prior premises; no inference from summary or status alone'}
p=ROOT/'results/coordinator/READ_LEDGER_001.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'recorded':len(rows)}))
