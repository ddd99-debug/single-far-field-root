from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
spec=[
 ('R1_002/FIRST_REPORT_002.md','de51cf82a7b7b3e317ebd51a2bd4f85a6b4c54b6cf390ac70b9159285f60191d','full immutable first report, read before freeze and confirmed unchanged at freeze'),
 ('R1_002/RECONSTRUCTION_002.md','68640f1e34749bf950a521ff0fb2fc1969db32e811a00cfe55df0e1508408810','full text in complementary lines 1-255 and 256-end, same final frozen bytes'),
 ('R1_002/REVIEW_SCOPE_002.json',None,'full exact scope JSON'),
 ('C_002/PERSONAL_DERIVATION_002.md','0baa80d1839a0dbf87c9ef6e189996172b050474c6dfe373fb002cf61e1c447a','full frozen final proof'),
 ('C_002/CROSS_CHALLENGE_002.md','b48cfe89e5a9345a32e4f928ea635bc662ec3c60f65b3c5022ad1c82d3a40cfa','full frozen author-to-author challenge; not independent acceptance'),
 ('MAIN_002/PERSONAL_DERIVATION_002.md','ca8e5ba990d4a188f197c32292f84fdfa2a1353c3f1fb4bdbc025dbbc6d3da7c','full frozen final proof, not the earlier 19684-byte draft')
]
rows=[]
for rel,expected,note in spec:
 p=ROOT/'results/frozen'/rel;b=p.read_bytes();sha=hashlib.sha256(b).hexdigest()
 if expected:assert sha==expected,rel
 rows.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha,'bytes':len(b),'reading_scope':note,'reading_itself_is_independent_acceptance':False})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'outer coordinator; original native main performs its own separate full confluence','files':rows,'author_correction_preserved':'COORDINATOR_COMPLEMENTARY_BALANCE_002_ERRATUM_001.md','R1_scope_not_expanded':True}
with (ROOT/'results/COORDINATOR_READ_LEDGER_003.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'files':len(rows),'read_version_hash_checks':True}))
