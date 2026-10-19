from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
sources={
 'results/frozen/MAIN_004/PERSONAL_SYNTHESIS_004.md':('58be4c98b6ccc10c9b0a0f2e8201e03cc4c5c6b29cc81da933fc5d5e8ff34066','full prior segment of this same outer conversation before 03:43Z'),
 'results/frozen/MAIN_004/CURRENT_MATHEMATICAL_DECISION_004.md':('11ce129cf157462094d3df0dadcb548eed44bb9a83d04df0ed33ee1495b642cc','full prior segment before 03:43Z'),
 'results/frozen/MAIN_004/RESULT_004.md':('084d610d7762cc4224e193c5a8c88cdcc36255be552e83ce1f757987d01f6003','full current Get-Content output after 03:45Z'),
 'results/frozen/MAIN_004/DEPENDENCIES_004.md':('7b3c4c220ed40436d15cfab4fe932d445c4c7207174b15788cf1a6f6b2784776','full current Get-Content output after 03:45Z'),
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/FIRST_REPORT_002.md':('a1ba2014bde2f08f702e260c6dd563bc4330ba45b64d9f1b7e8e205d56002e13','full prior segment; full current reread'),
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/INDEPENDENT_RECONSTRUCTION_002.md':('4106d4f766e283d0b554751a0c502571f9e651c38967964d608c9d9e537cf9d0','full prior segment before 03:43Z'),
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/REVIEW_SCOPE_002.md':('faa072e518bbf84a052abb42cb4f5a7ab940ba5b565f731140d34ece8f7d06b2','full prior segment before 03:43Z'),
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/BINDING_002.json':('63ff39796bc2da0493d0f086e6f9b636e096c222a6006917892cabfdefcdca43','full prior segment before 03:43Z'),
 'results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/DELIVERY_INDEX_002.md':('1594bec08da6287168905ca947436d8f56deaf91c4ae39b195fa703a86e851b4','full current Get-Content output after 03:45Z'),
 'results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/FIRST_REPORT_002.md':('49f545ff0b1249347d1717a5d156852af88dff77ce975d41e5c438beb863564b','full prior segment before 03:43Z'),
 'results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/REVIEW_SCOPE_002.md':('f95897b91353e0d1d2174efb205090e2ef4da064ac9932b91e86d7f58bf1b6f4','full prior segment before 03:43Z'),
 'results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/RECONSTRUCTION_002_A.md':('4c7405fad79f303fd53da30bddee49d4ed85d3d1af5e74a31edffb0538025cf0','full prior segment before 03:43Z'),
 'results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/RECONSTRUCTION_002_B.md':('53d83c57a84045d0ac6e43b50c95df5e1999006088a0927f29d92727a696a184','full prior segment before 03:43Z'),
 'results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/RECONSTRUCTION_002_C.md':('a9eaa1c2b088c84f33b9bf6f9504833a68d646f925793f27b77bd52ab7e6ddfa','full prior segment before 03:43Z'),
 'results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/INDEPENDENT_RECONSTRUCTION_002.md':('20f9f65b49193b21c610a1402279f443ce3e6fa0b88bb9ea3056f6f7c0943cac','full current Get-Content index after 03:45Z'),
}
rows=[]
for rel,(expected,evidence) in sources.items():
 p=ROOT/rel;b=p.read_bytes();sha=hashlib.sha256(b).hexdigest();assert sha==expected,(rel,sha,expected)
 rows.append({'path':rel,'bytes':len(b),'sha256':sha,'coverage':'full file','read_evidence':evidence,'hash_check_is_not_new_read':True})
out=ROOT/'results/coordinator/READ_LEDGER_005.json';assert not out.exists()
out.write_text(json.dumps({'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'outer original coordinator','source_of_prior_read_evidence':'same conversation actual full-read tool outputs preserved across context compaction; no reconstructed past read date','full_read_files':rows,'not_a_new_independent_mathematical_review':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'all_hashes_match':True}))
