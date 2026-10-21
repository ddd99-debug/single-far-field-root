"""Freeze the completed author package for one independent native request.
This preparation code never dispatches a model, changes a Goal, or edits sources.
"""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime,timezone
import argparse,hashlib,json,os,re
def lp(p):
    s=str(Path(p).absolute())
    return Path(s if s.startswith('\\\\?\\') else '\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);G=A/'native/generation'
O=G/'results/c158';R=A/'runtime';V=A/'native/verification'
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
def safe(b,name):
    assert not re.search(rb'(?:github_pat_|gh[pousr]_)[A-Za-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----',b),name
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--statement',required=True)
    ap.add_argument('--proof',required=True)
    ap.add_argument('--freeze',required=True)
    ap.add_argument('--packet',default='001')
    args=ap.parse_args()
    assert re.fullmatch(r'\d{3}',args.packet)
    pack=A/f'coordinator/review_packet_{args.packet}'
    dest=V/f'data/c158_submission_{args.packet}/generation'
    assert not pack.exists() and not dest.exists(),'Never overwrite a frozen packet'
    reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
    assert reg['native_verifications_inflight']==0
    assert all(x['state'] in ('completed','stopped','not_started') for x in reg['roles'])
    import importlib.util
    spec=importlib.util.spec_from_file_location('c158_identity',R/'process_identity_016.py')
    guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
    for role in reg['roles']:
        for q in role.get('owned_processes',[]):
            assert guard.process_time(q['pid'])!=q['creation_time_100ns']
    ledger=json.loads((O/'COVERAGE_LEDGER.json').read_bytes())
    assert ledger['author_all_leaf_certificates_complete']
    assert ledger['counts']==dict(C155_RATIO=44,C155_ENERGY=531,C157_ORIGINAL_BOX=6,C158_AUTHOR_CERTIFICATE_UNION=541)
    for k in range(11,17):
        d=json.loads((O/f'certificate_013/PHYSICAL_CERTIFICATE_018_{k}.json').read_bytes())
        assert F(*d['strict_margin'])>0
    for name in (args.statement,args.proof,args.freeze):
        assert Path(name).name==name and (O/name).is_file()
    names={p.relative_to(G).as_posix():p for p in O.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc' and not any(t.startswith('FINAL_PACKET_') for t in p.relative_to(O).parts)}
    # Same relative layout as the author workspace, including immutable inputs
    # required by original helper imports. No scratch connector/cache/credentials.
    refs=G/'data/c158.refs'
    for folder in ('dependencies','external','task','coordinator'):
        for p in (refs/folder).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':
                names[p.relative_to(G).as_posix()]=p
    for p in (G/'data/c158.md',refs/'ADDITIONAL_DEPENDENCIES_003.json'):
        assert p.is_file();names[p.relative_to(G).as_posix()]=p
    pack.mkdir();dest.mkdir(parents=True)
    rows=[]
    for rel,src in sorted(names.items()):
        b=src.read_bytes();assert src.read_bytes()==b,'Concurrent source edit: '+rel
        safe(b,rel);out=dest/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
        assert out.read_bytes()==b
        rows.append(dict(relative_path=rel,source_path=str(src),frozen_path=str(out),bytes=len(b),sha256=sha(b),
                         full_body_private_archive_allowed=not rel.startswith('data/c158.refs/external/')))
    save(pack/'FILE_MANIFEST.json',dict(at=now(),activation_id='C158_20261021T081909Z',files=rows,all_copy_bytes_equal=True,model_requests=0))
    statement=(O/args.statement).read_text(encoding='utf8')
    author_proof=(O/args.proof).read_text(encoding='utf8')
    prefix=dest.relative_to(V).as_posix()
    guide=f"""# Independent verification scope and exact local material

Verify the complete A158 statement and the complete proof below. No C158 acceptance is inherited from an author or coordinator audit. The C155 and C157 source bodies are supplied to check their actual statements, proofs, assumptions and applied scope; their old verdicts do not establish the new estimates or parameter coverage.

The exact frozen generation tree is `{prefix}/` relative to the native verification working directory. Every relative `results/c158/...` or `data/c158.refs/...` in the proof resolves inside that tree. The outside-Generation packet manifest fixes each file's original bytes. The original requested task and every revision remain available as source records. Do not confuse old pending paragraphs with the new final completion proof or discard a genuine missing hypothesis.

Read the complete supplied carrying proofs, including the continuous analytic and arithmetic appendices, all six exact physical certificates, the complete final closed coverage ledger and proof, and the C155/C157 dependency bodies actually used. Inspect the actual operation graph and exact coefficient/source input, not only certificate summary fields or hashes. The primary Spence paper is supplied locally with its actual definitions and proof. No new A158 nonzero physical margin, coverage, source inclusion or tail bound is an assumption.

Explicitly distinguish:
- exact exterior PDE/source identity and original unit incident field;
- whole-surface continuous H1 residual, spatial/frequency tails and actual rounding graph;
- observation-rectangle enclosure, full two-term Green transfer, and strictly positive actual margin;
- all original rho/k endpoints, band seams, k=20 and six signed-axis covariance;
- all shell resonances and multiplicities, pairing and trace-image distance;
- explicit IEEE/basic-sqrt/classical-dot premises versus unproved compiler/hardware or Lean attestation.

If computation is reproduced, use a new verifier-owned scratch copy preserving the generation layout. Do not overwrite frozen inputs or earlier outputs. Read-only reconstruction scripts can be inspected first; numerical producer scripts may otherwise write next to themselves. Windows extended-length paths may be required. Report exactly what is replayed; a sampled replay is not an all-node replay. No parallel or recursive model helper is authorized; this is the sole native verifier request. Any mathematical gap is a gap, even if it is costly to repair; tool failure is not evidence of a false theorem.

Below is the author's full frozen proof, unchanged after LF decoding. Additional files above are part of the submitted carrying evidence and must be read where used.

---

"""
    proof=guide+author_proof
    (pack/'SUBMITTED_STATEMENT.md').write_bytes(statement.encode())
    (pack/'AUTHOR_PROOF.md').write_bytes((O/args.proof).read_bytes())
    (pack/'SUBMITTED_PROOF.md').write_bytes(proof.encode())
    (pack/'REVIEW_SCOPE.md').write_bytes(guide.encode())
    req=dict(statement=statement,proof=proof);save(pack/'REQUEST.json',req)
    binding=dict(at=now(),activation_id='C158_20261021T081909Z',packet=args.packet,
        status='FROZEN_PENDING_ACTUAL_INDEPENDENT_REQUEST',author_statement=args.statement,author_proof=args.proof,author_freeze=args.freeze,
        author_statement_raw_sha256=sha((O/args.statement).read_bytes()),author_proof_raw_sha256=sha((O/args.proof).read_bytes()),
        statement_utf8_sha256=sha(statement.encode()),proof_utf8_sha256=sha(proof.encode()),
        request_sha256=sha((pack/'REQUEST.json').read_bytes()),manifest_sha256=sha((pack/'FILE_MANIFEST.json').read_bytes()),
        full_original_A158_scope=True,independent_verdict=None,model_requests=0,native_requests=0)
    save(pack/'SUBMISSION_BINDING.json',binding)
    print(json.dumps(dict(packet=str(pack),files=len(rows),total_bytes=sum(x['bytes'] for x in rows),
                         statement_bytes=len(statement.encode()),proof_bytes=len(proof.encode()),model_requests=0)))
if __name__=='__main__':main()

