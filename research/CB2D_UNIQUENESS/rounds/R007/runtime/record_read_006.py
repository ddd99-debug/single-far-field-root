from publication import *
rows=[]
for stage,name,scope in [('C_SINGULAR_004','FIRST_REPORT_004.md','Full exact body read; frozen hash matches read original'),('C_SINGULAR_004','NONLEADING_ROUTE_CHALLENGE_004.md','Full exact body read; frozen hash matches read original'),('MAIN_004','PERSONAL_DERIVATION_004.md','Full working body read in consecutive/overlapping ranges, then exact saved working-to-final diff read, including all final additions'),('MAIN_004','CONFLUENCE_003.md','Full final body read'),('B_SOURCE_CLASS_003','B003_ACTUAL_SOURCE_CLASS_TEST.md','Full exact final frozen body read again after author added final algebraic elimination qualification')]:
 p=ROOT/'results/frozen'/stage/name
 rows.append({'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'scope':scope})
put(D/'COORDINATOR_READ_LEDGER_006.json',{'at_utc':now(),'reader':'outer coordinator, not a fresh independent reviewer','files':rows,'verdict':'Reading and synthesis evidence only; C005 actual new scoped review remains pending.'})
print(json.dumps({'read_objects':len(rows)}))
