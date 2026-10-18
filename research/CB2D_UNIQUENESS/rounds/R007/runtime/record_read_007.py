from publication import *
objects=[
 ('C_SOURCE_CLASS_005','FIRST_REPORT_005.md','Full exact body read before context compaction; hash checked against frozen packet.'),
 ('C_SOURCE_CLASS_005','NONLEADING_ROUTE_CHALLENGE_005.md','Full exact body read after prior truncated attempt; no full-read claim for truncated return.'),
 ('C_001','ERRATUM_FIRST_REPORT.md','Full exact frozen body reread for final dependency/review scope.')]
rows=[]
for stage,name,scope in objects:
 p=ROOT/'results/frozen'/stage/name
 rows.append({'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,'scope':scope})
target=D/'COORDINATOR_READ_LEDGER_007.json'
assert not target.exists()
put(target,{'at_utc':now(),'reader':'outer coordinator, not an additional independent reviewer','files':rows,'MAIN005':'Original native main is presently doing its own final synthesis; no result anticipated.'})
print(json.dumps({'read_objects':len(rows)}))
