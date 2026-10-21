"""Freeze a completed C157 author package for the existing native verifier.
This preparation sends zero model requests and cannot promote a conclusion.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import hashlib,json,shutil

A=Path(__file__).resolve().parents[2]
O=A/'native/generation/results/c157'
V=A/'native/verification'
P=A/'coordinator/review_packet_001'
F=V/'data/c157_frozen_packet_001'
sha=lambda b:hashlib.sha256(b).hexdigest()
def out(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())

def main():
    assert not P.exists() and not F.exists(), 'Never overwrite a frozen packet.'
    run=[json.loads(x) for x in (O/'AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl').read_text(encoding='utf8').splitlines()]
    assert run[-1]['event']=='COMPUTATION_FINISHED'
    c=json.loads((O/'FULL_BOX_CERTIFICATE_001.json').read_bytes())
    assert Fraction(*c['advertised_strict_margin'])>0
    for n,h in c['artifact_sha256'].items():assert sha((O/n).read_bytes())==h,n
    assert c['combiner_sha256']==sha((O/'combine_full_box_001.py').read_bytes())
    # The final checksum list must include the final computation log record.
    checks=(O/'CHECKSUMS.sha256').read_text(encoding='utf8').splitlines()
    for line in checks:
        h,n=line.split('  ',1)
        q=O.parents[1]/n
        assert sha(q.read_bytes())==h,n
    assert any(x.endswith('AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl') for x in checks)
    P.mkdir(parents=True); F.mkdir(parents=True)
    rows=[]
    for p in sorted(O.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts:continue
        if p.suffix.lower() not in ('.md','.json','.jsonl','.py','.txt','.sha256'):continue
        rel=p.relative_to(O); b=p.read_bytes(); q=F/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
        rows.append({'relative_path':rel.as_posix(),'bytes':len(b),'sha256':sha(b),'original_path':str(p),'frozen_path':str(q)})
    # A lawful local copy supplies the original external theorem to the reviewer;
    # the publication helper excludes its full copyrighted text.
    ext=A/'native/generation/data/c157.refs/external'
    for name in ('scom.pdf','scom.txt','SOURCE_IDENTITY.json'):
        p=ext/name
        if p.exists():
            q=F/'external'/name;q.parent.mkdir(exist_ok=True);q.write_bytes(p.read_bytes())
    statement=(F/'STATEMENT.md').read_bytes().decode('utf8')
    proof=(F/'PROOF.md').read_bytes().decode('utf8')
    deps=(F/'DEPENDENCIES.md').read_bytes().decode('utf8')
    guide=('\n\n# Submission artifacts and review scope\n\n'
      'This is a first independent native review; no prior C157 correct verdict exists. '
      'The original full closed rho-k box, d=e1 and coefficient-one plane wave are the target. '
      'Check the physical chain, every continuous geometry/error bound, all parameter and frequency tails, '
      'the actual executed completeness certificates and their arithmetic premises. '
      'Distinguish physical nonzero response from the auxiliary finite exact PDE field and discrete samples. '
      'All author artifacts, including preserved failed and superseded audits, are frozen at '+str(F)+'. '
      'FILE_MANIFEST.json at '+str(P)+' binds their exact bytes. '
      'Use the corrected frequency-point audit003 and point certificate002, and check their relation '
      'to the same saved node data. The metadata files describe runtime/library identity only, '
      'not a formal binary/hardware proof. Inspect the stated arithmetic assumptions independently. '
      'Do not rewrite frozen input files. If executable checks are needed, copy relevant files '
      'to your own scratch directory and retain exact bindings. Necessary independent reproduction '
      'is authorized, including a complete calculation if your correctness check requires it; '
      'record its actual scope, owned process identity and completion status rather than claiming '
      'unperformed reproduction. Do not perform unrelated fitting or parameter searches. '
      'No recursive model helpers or second native request are permitted. '
      'The original external paper is locally accessible under external/ and by its cited primary URL. '
      'Do not infer correctness from hashes, code exit status or the author confidence.\n\n'
      '# Full dependency record\n\n'+deps)
    req={'statement':statement,'proof':proof+guide}
    raw=(json.dumps(req,ensure_ascii=False,indent=2)+'\n').encode()
    (P/'REQUEST.json').write_bytes(raw)
    (P/'SUBMITTED_STATEMENT.md').write_bytes(statement.encode())
    (P/'SUBMITTED_PROOF.md').write_bytes((proof+guide).encode())
    out(P/'FILE_MANIFEST.json',{'activation_id':'C157_20261021T031027Z','at':datetime.now(timezone.utc).isoformat(),'files':rows})
    out(P/'SUBMISSION_BINDING.json',{'at':datetime.now(timezone.utc).isoformat(),
      'request_sha256':sha(raw),'statement_utf8_sha256':sha(statement.encode()),
      'proof_utf8_sha256':sha((proof+guide).encode()),'author_statement_bytes_unchanged':True,
      'author_proof_prefix_bytes_unchanged':True,'appended_material':'review guide and full dependency record',
      'preparer_sha256':sha(Path(__file__).read_bytes()),'model_requests':0,
      'status':'FROZEN_NOT_DISPATCHED','author_was_not_independently_accepted':True})
    print(json.dumps({'status':'FROZEN_NOT_DISPATCHED','files':len(rows),'request_sha256':sha(raw)}))
if __name__=='__main__':main()
