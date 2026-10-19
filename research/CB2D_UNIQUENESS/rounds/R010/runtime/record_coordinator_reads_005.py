from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];F=ROOT/'results/frozen/MAIN_003';N=ROOT/'native/generation/results/R010_MAIN'
names=['PERSONAL_CONFLUENCE_003.md','SCOPED_ADJUDICATION_003.md','CASE_COVERAGE_003.md','DECISION_003.md','RESULT_003.md','KEY_FORMULA_003.md','DEPENDENCIES_003.md']
rows=[]
for name in names:
 b=(F/name).read_bytes();assert b==(N/name).read_bytes()
 rows.append({'path':'results/frozen/MAIN_003/'+name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'reading':'full body read from native final-version file in actual Get-Content output; exact bytes matched completed-stage immutable freeze','native_source_last_write_utc':datetime.datetime.fromtimestamp((N/name).stat().st_mtime,datetime.timezone.utc).isoformat()})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','files':rows,'main003_math_observation':'Cross-checked eta linear annihilation, full modulus-square body forcing, source signs and intersection-support pairing; new MAIN003 formulas remain author-level, not a second independent review','outer_adjudication':'Agree with scoped acceptance of A001 section 9 only and bounded CHECKPOINT decision','reading_caveats':['MAIN003 local V formula uses chi=1 neighborhood; global object is chi Z0','RESULT003 hash was supplied by coordinator dispatch, not the user original wording'],'old_history_rewritten':False}
with (ROOT/'results/coordinator/READ_LEDGER_005.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_read_documents':len(rows),'frozen_native_bytes_equal':True}))
