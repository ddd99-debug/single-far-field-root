from pathlib import Path
import hashlib,json,datetime
R=Path(__file__).resolve().parents[1]
src=R/'native/C/results/R007_C';dst=R/'reviews/challenge/C_first_002'
assert not dst.exists();dst.mkdir(parents=True)
names=['CHALLENGE_FIRST_REPORT_002.md','CHALLENGE_FIRST_REPORT_002.sha256'];rows=[]
for name in names:
    b=(src/name).read_bytes();(dst/name).write_bytes(b)
    rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
assert rows[0]['sha256']==(dst/names[1]).read_text().split()[0]
(dst/'FROZEN_MANIFEST.json').write_text(json.dumps({'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'C','stage':'C_002','stage_continues_with_distinct_author_attack':True,'new_author_response_or_R1_report_supplied':False,'files':rows,'scope':'Independent nonleading challenge of frozen A_001/B_001/MAIN_001; no review of C own C001 or own added proof; not M/N2/full validation'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(rows))
