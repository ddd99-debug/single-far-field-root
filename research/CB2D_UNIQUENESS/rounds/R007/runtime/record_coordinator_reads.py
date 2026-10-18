from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
paths=[
'PROBLEM.md',
'recovery/R006_REVIEW_RECOVERY_01/delivery/REPORT.md',
'recovery/R006_REVIEW_RECOVERY_01/reviews/final_author_response/FINAL_CLAIM_TABLE.md',
'recovery/R006_REVIEW_RECOVERY_01/reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md',
'rounds/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md',
'rounds/R002/results/lanes/I/INTERFACE_CHECK.md',
'rounds/R003/results/math/M_MIXED_COLLAR_004.md',
'rounds/R005/results/PROOF.md',
'rounds/R005/results/DEPENDENCIES.md',
'rounds/R005/results/lanes/B/M007_ACTUAL_INCOMING_RANGE.md',
'rounds/R005/results/lanes/B/M008_TIME_REVERSAL_AND_SOURCE_TESTS.md',
'rounds/R005/results/lanes/B/M009_TEMPERED_EXTENSION_AND_FLUX.md',
'rounds/R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md',
'rounds/R006/results/lanes/B/B001_ACTUAL_CONTINUATION_AND_OVAL_SCREEN.md']
rows=[]
for p in paths:
 f=REPO/'research/CB2D_UNIQUENESS'/p;b=f.read_bytes();rows.append({'path':f.relative_to(REPO).as_posix(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'read_scope':'FULL in actual R007 exec tool outputs','use':'coordinator scope/novelty and original-source screening; not independent theorem acceptance'})
out=ROOT/'delivery/COORDINATOR_READ_LEDGER_001.json';out.parent.mkdir(exist_ok=True);out.write_text(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator; distinct from original native main','entries':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(rows))
