from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'native/C/results/R007_C';DEST=ROOT/'reviews/erratum/C_first'
assert not DEST.exists(),'Never overwrite frozen first report'
DEST.mkdir(parents=True)
expected=(SRC/'ERRATUM_FIRST_REPORT.sha256').read_text(encoding='utf-8-sig').split()[0].lower();actual=hashlib.sha256((SRC/'ERRATUM_FIRST_REPORT.md').read_bytes()).hexdigest();assert actual==expected
files=[]
for name in ['ERRATUM_FIRST_REPORT.md','ERRATUM_FIRST_REPORT.sha256','READ_LEDGER.json']:
 b=(SRC/name).read_bytes();(DEST/name).write_bytes(b);files.append({'name':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
manifest={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reviewer_thread':'01a14f9e-2047-7451-b8de-964ca83f0832','native_stage':'C_001','first_report_precedes_new_author_response':True,'files':files,'scope':'fixed-cut algebra/domain only; no M/N2 or whole C acceptance; reviewer-added explanatory calculations have no separate independent check'}
(DEST/'FROZEN_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(manifest))
