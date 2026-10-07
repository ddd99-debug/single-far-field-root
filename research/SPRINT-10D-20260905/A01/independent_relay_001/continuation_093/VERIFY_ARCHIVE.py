"""Offline exact-byte evidence verification. Not a mathematical acceptance tool."""
from pathlib import Path
import hashlib,json
A=Path(__file__).resolve().parent;P=A/'phase087'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda name:json.loads((P/name).read_bytes())
count=0
for line in (A/'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines():
 digest,name=line.split('  ',1);target=(A/name).resolve()
 assert target.is_relative_to(A.resolve()),name
 assert sha(target.read_bytes())==digest,name
 count+=1
b=load('RETURN_BINDING_REQ1.json')
for name,row in b['files'].items():
 raw=(P/name).read_bytes();assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],name
r=load('req1.json');s=load('resp1_structured.json');w=load('resp1_wrapper.json')
assert r['statement']==(P/'SUBMITTED_STATEMENT_REQ1.md').read_text(encoding='utf8')==s['statement']
assert r['proof']==(P/'SUBMITTED_PROOF_REQ1.md').read_text(encoding='utf8')
assert s==load('resp1_text.txt')==w['structuredContent'] and w['isError'] is False
assert w['content'][0]['text'].encode('utf8')==(P/'resp1_text.txt').read_bytes()
assert s['verdict']=='correct' and not s['verification_report']['critical_errors'] and not s['verification_report']['gaps']
for alias,exact in [('STATEMENT.md','SUBMITTED_STATEMENT_REQ1.md'),('PROOF.md','SUBMITTED_PROOF_REQ1.md')]:
 assert (P/'candidate_001'/alias).read_bytes()==(P/exact).read_bytes()==(P/alias).read_bytes()
old=(P/'references/native_phase021_scope/P.md').read_bytes()
assert len(old)==181220 and sha(old)=='85e5591f9e6dd05cbd3b95ae2fccb6b1a2d93f7df4d6d3f7c81643f2718d7960'
assert old in (P/'SUBMITTED_PROOF_REQ1.md').read_bytes()
bridge=json.loads((A/'REVIEW_TO_SUBMISSION_BRIDGE.json').read_bytes())
for row in bridge['complete_main_reviews'].values():
 assert sha((A/row['review']).read_bytes())==row['review_sha256']
 for name,digest in bridge['frozen_main_inputs'].items():assert sha((P/name).read_bytes())==digest
print(json.dumps({'files_byte_verified':count,'request_statement_proof_and_actual_return':'EXACT_MATCH','full_original_B_fresh':'correct0/0','two_full_reviews':'EXACT_BOUND','mathematical_proof_rechecked':False,'original_status':'UNRESOLVED candidate checkpoint','formalization':'NOT_FORMALIZED'},indent=2))
