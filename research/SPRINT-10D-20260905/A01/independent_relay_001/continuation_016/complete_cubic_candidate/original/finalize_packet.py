"""Assemble the unverified author blueprint and bind the immutable math packet.

No verifier invocation, mathematical status promotion, or external-path reads.
Memory is intentionally excluded from mathematical checksums because it is an
append-only operational record. Run after finishing all proof/log mutations.
"""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import sys
sys.dont_write_bytecode = True

HERE=Path(__file__).resolve().parent
BASE=HERE.parents[2]
PID='relay001/continuation_016_quadratic_continue'
LOG=BASE/'logs'/PID
REF=BASE/'data/relay001/continuation_016_quadratic_continue.refs'
INPUT=BASE/'data/relay001/continuation_016_quadratic_continue.md'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def relative(p):
    # This assertion also protects every output inventory against outside paths.
    return p.resolve().relative_to(BASE.resolve()).as_posix()

def main():
    assert BASE==Path.cwd().resolve()
    original=INPUT.read_text(encoding='utf-8')
    target=original.split('## Actual native nonlinear continuation',1)[0]
    target=target.split('\n',1)[1].strip()
    proof_files=['PROOF.md','GEOMETRY.md','FOURTH_ORDER.md']
    front=('# Native author proof blueprint and unresolved original target\n\n'
           'Terminal verdict: CHECKPOINT. The scoped proofs below are submitted\n'
           'for the controller\'s separate verification. The original alternatives\n'
           'are not resolved, and this file is not a verified full proof.\n\n'
           f'Original input SHA256: `{sha(INPUT)}`.\n\n')
    body='\n\n---\n\n'.join((HERE/f).read_text(encoding='utf-8').strip() for f in proof_files)
    end=('\n\n---\n\n# Original target theorem (unresolved)\n\n## statement\n\n'
         +target+'\n\n## proof\n\n'
         'No complete proof of alternative A or construction for alternative B\n'
         'has been established. The preceding results concern selected infinite\n'
         'wall jets on explicit incident interpolations retaining the prescribed\n'
         'endpoint; they do not establish an exact nonzero-parameter zero-wall\n'
         'family or reach that endpoint. The one active first open arrow is\n'
         'QTAIL4 for the actual fourth scalar source on fixed I3, as stated in\n'
         'FOURTH_ORDER.md. Independent controller verification is pending.\n')
    (HERE/'blueprint.md').write_text(front+body+end,encoding='utf-8')
    assert not (HERE/'blueprint_verified.md').exists()
    saved=(HERE/'blueprint.md').read_text(encoding='utf-8')
    recovered=saved.rsplit('# Original target theorem (unresolved)',1)[1].split('## statement\n\n',1)[1].split('\n\n## proof',1)[0]
    assert recovered==target
    state=json.loads((HERE/'STATE_DELTA.json').read_text(encoding='utf-8'))
    assert state['terminal_verdict']=='CHECKPOINT'
    assert not state['original_alternative_A_resolved'] and not state['original_alternative_B_resolved']
    certificate_rows=[]
    for mode in ['02','13','24','35']:
        cert=json.loads((LOG/f'block_{mode}_certificate.json').read_text(encoding='utf-8'))
        assert cert['source_sha256']==sha(HERE/'certify_blocks.py')
        scale=int(cert['arithmetic_scale'])
        exact_bound=Fraction(int(cert['computed_inverse_bound_numerator']),scale)
        assert exact_bound<Fraction(cert['sharper_inverse_bound_rational'])
        assert (LOG/f'block_{mode}_stderr.txt').stat().st_size==0
        assert cert['finite_head_degrees']==[int(mode[0])+2,129]
        rational_tail=Fraction(*map(int,cert['tail_exact_rational']))
        assert rational_tail<Fraction(1,10**100)
        certificate_rows.append({'block':mode,'source_sha256':cert['source_sha256'],
            'sharp_bound':cert['sharper_inverse_bound_rational'],
            'principal_head':cert['finite_head_degrees']})
    assert (LOG/'quadratic_diagnostics_stderr.txt').stat().st_size==0
    diagnostics=json.loads((LOG/'quadratic_diagnostics.json').read_text(encoding='utf-8'))
    assert [r['N_first'] for r in diagnostics]==[40,60]
    assert all(r['status']=='DIAGNOSTIC_ONLY_NOT_CERTIFIED_NUMERIC' for r in diagnostics)
    source_manifest={'input':{'path':relative(INPUT),'sha256':sha(INPUT)},
        'native_contract':{'path':'AGENTS.md','sha256':sha(BASE/'AGENTS.md')},
        'matching_reference_files':[{'path':relative(p),'sha256':sha(p)} for p in sorted(REF.rglob('*')) if p.is_file()],
        'proof_files':[{'path':relative(HERE/f),'sha256':sha(HERE/f)} for f in proof_files],
        'scope':'Byte binding is not independent mathematical verification.'}
    (HERE/'SOURCE_MANIFEST.json').write_text(json.dumps(source_manifest,indent=2)+'\n',encoding='utf-8')
    validation={'packet_validation_only':True,'original_target_text_exact':True,
        'original_input_sha256':sha(INPUT),'no_verified_blueprint':True,
        'no_verifier_called_by_lane':True,'terminal_verdict':'CHECKPOINT',
        'certificate_source_hashes_and_exact_bounds_checked':certificate_rows,
        'diagnostics_runs':[40,60],
        'memory_excluded_from_immutable_math_checksums':True,
        'first_open_arrow':state['first_open_arrow']}
    (LOG/'packet_validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf-8')
    paths=[INPUT,BASE/'AGENTS.md']
    for root in [HERE,LOG,REF]:
        paths.extend(p for p in root.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
    paths=sorted(set(paths),key=relative)
    lines=[sha(p)+'  '+relative(p) for p in paths]
    checksum=HERE/'CHECKSUMS.sha256'
    checksum.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    for line in checksum.read_text(encoding='utf-8').splitlines():
        expected,name=line.split('  ',1)
        p=BASE/name
        relative(p)
        assert sha(p)==expected
    print(json.dumps({'packet':relative(HERE),'files_bound':len(paths),
        'checksum_sha256':sha(checksum),'original_target_exact':True,
        'terminal_verdict':'CHECKPOINT','first_open_arrow':state['first_open_arrow']},indent=2))

if __name__=='__main__': main()
