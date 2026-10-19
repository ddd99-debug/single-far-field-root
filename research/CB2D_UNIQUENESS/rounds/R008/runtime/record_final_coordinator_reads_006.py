from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
expected={
'FINAL_MATHEMATICAL_ADJUDICATION_005.md':'26509b7171fd23bb4576f38b70a68723c39bbc928439c3c9e276f2f022bbd20f',
'RESULT_005.md':'0a1a9dc17f30156864b7199f55f38de225136aee54489edb3c9da0d75c47a14c',
'DEPENDENCIES_005.md':'9414c432968fc8fe1819432e84d4997b623adfd45eca29477b5b9b902412a5b3',
'DEPENDENCY_GRAPH_005.mmd':'3a56e1133b3345905587c0351608bdb3673da9ad8fabb14f9ca12417cdf8a883',
'FINAL_CLAIM_LEDGER_005.json':'c60e5ed51dec59cb81713b20fa9425f98dd0cbd9b8ba8bdee5e23f4e210b79bb',
'STATE_DELTA_005.json':'47d0cff38874cf474aff9fbda585f7d2cc37a7acbc3467d14a6a6b5d0d11015b'}
rows=[]
for name,digest in expected.items():
 p=ROOT/'results/frozen/MAIN_005'/name;b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==digest,name
 rows.append({'path':p.relative_to(ROOT).as_posix(),'sha256':digest,'bytes':len(b),'coverage':'complete text','actual_read_evidence':'Outer Get-Content raw tool outputs 2026-10-19 approximately 03:58-04:02Z; hash bound before final native completion, exact frozen bytes compared now','hash_match_is_not_independent_math_review':True})
out=ROOT/'results/coordinator/READ_LEDGER_006.json';assert not out.exists()
out.write_text(json.dumps({'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'outer original coordinator','full_reads':rows,'conclusion':'Bounded checkpoint consistent with main exact scope; no new M/N2/X2 claim or reviewer repair accepted by implication','no_retroactive_historical_read':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'all_same_bytes':True}))
