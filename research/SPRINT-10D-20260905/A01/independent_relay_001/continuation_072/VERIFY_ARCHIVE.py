"""Read-only archived-byte verification. No model call or mathematical verdict."""
from pathlib import Path
import hashlib,json
A=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_bytes())
count=0
for line in (A/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1); f=(A/name).resolve()
    assert f.is_relative_to(A) and sha(f.read_bytes())==digest,name
    count+=1
bindings=load(A/'ROOT_ARCHIVE_BINDING.json')['bindings']; results=[]
foundation=load(A/'phase066/REQUEST_BINDING_PRE.json')['files']['phase039/F.md']
for row in bindings:
    S=A/'root_checks'/row['snapshot']; req=load(S/'request.json')
    statement=req['statement'].encode('utf-8'); proof=req['proof'].encode('utf-8')
    assert statement==(S/'SUBMITTED_STATEMENT.md').read_bytes()
    assert proof==(S/'SUBMITTED_PROOF.md').read_bytes()
    assert sha(statement)==row['statement_sha256'] and sha(proof)==row['proof_sha256']
    returned=(A/'phase066'/row['actual_return']).read_bytes()
    assert returned==(S/'ACTUAL_RETURN.json').read_bytes() and sha(returned)==row['actual_return_sha256']
    response=json.loads(returned); assert response['statement']==req['statement']
    assert response['verdict']==row['verdict']
    exposed=load(S/'EXPOSED_NATIVE_TEXT_BINDING.json')
    wrapper=load(A/'phase066'/exposed['actual_wrapper_file'])
    texts=[b['text'] for b in wrapper['content'] if b['type']=='text']; assert len(texts)==1
    assert json.loads(texts[0])==wrapper['structuredContent']==response
    assert texts[0].encode('utf-8')==(S/'WRAPPER_TEXTBLOCK0_EXACT.txt').read_bytes()
    suffix=proof[-foundation['bytes']:]; assert sha(suffix)==foundation['sha256']
    results.append({'request':row['native_request'],'actual_verdict':response['verdict'],'errors':len(response['verification_report']['critical_errors']),'gaps':len(response['verification_report']['gaps'])})
print(json.dumps({'archive_files_checked':count,'bound_returns':results,'complete_F_suffix_verified':True,'read_only':True,'mathematical_verification_rerun':False,'original':'UNRESOLVED'},indent=2))
