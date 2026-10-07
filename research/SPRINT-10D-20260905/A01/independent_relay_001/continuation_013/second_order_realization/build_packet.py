"""Assemble complete author support and exact original statement once."""
from pathlib import Path
import hashlib,json,datetime
root=Path.cwd().resolve(); pid='relay001/continuation_013_second_order'
out=root/'results'/pid; refs=root/'data'/f'{pid}.refs'
targets=[out/n for n in ['PROOF.md','blueprint.md','PACKET_ASSEMBLY.json']]
if any(p.exists() for p in targets): raise FileExistsError('Preserve assembled packet')
parts=[]; sources=[]
def add(p,label,fence=None):
    raw=p.read_bytes(); txt=raw.decode('utf-8-sig').replace('\r\n','\n')
    sources.append({'path':str(p.relative_to(root)).replace('\\','/'),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)})
    parts.append('\n\n---\n\n# '+label+'\n\n')
    parts.append(('```'+fence+'\n'+txt.rstrip()+'\n```\n') if fence is not None else txt.rstrip()+'\n')
parts.append('# Complete second-order author proof and support\n\n'
             'problem_id=relay001/continuation_013_second_order; RH_MODE=RETHLAS_ONLY.\n'
             'Requested gpt-6-astra / ultra; effective backend UNVERIFIED.\n'
             'Controller/root owns fresh verification. No native verifier was run here.\n'
             'Read the ENTIRE STATEMENT.md with this entire support and proof.\n'
             'The final combined scoped theorem is at the end; original A/B remains open.\n'
             'Retained support is reproduced verbatim with normalized line endings;\n'
             'support-stage open-arrow descriptions are superseded by the final new scope.\n')
add(refs/'c006/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md','Support A: complete retained first-order construction')
add(refs/'c006/FAR_FIELD_TOPOLOGY_ADDENDUM.md','Support B: complete retained first-order topology argument')
add(out/'resonance/PROOF.md','Support C: complete fresh bounded resonance derivation')
add(refs/'c006/certify_complex_dipole.py','Support D1: exact retained finite-certificate source','python')
add(out/'fresh_first_order_certificate_replay.json','Support D2: actual new complete first-order replay output','json')
add(out/'certify_side_operator.py','Support E1: new side-operator finite certificate source','python')
add(out/'SIDE_OPERATOR_REPLAY.json','Support E2: complete new side inverse row enclosures','json')
add(out/'probe_second_order.py','Support F1: finite full-polynomial load source','python')
add(out/'certify_second_order_load.py','Support F2: final entire-load certificate source','python')
add(out/'FULL_LOAD_FINAL.json','Support F3: entire-load coefficient and tail certificate data','json')
add(out/'FINAL_ARITHMETIC_REVIEW.json','Support F4: actual final arithmetic replay and source binding','json')
add(out/'CORE_PROOF.md','New complete proof: all-mode reduction, entire-load bounds and opposing evidence')
proof=''.join(parts)
targets[0].write_bytes(proof.encode('utf-8'))
input_path=root/'data'/f'{pid}.md'
input_text=input_path.read_text(encoding='utf-8-sig')
statement=input_text.split('# A fixed-incidence inverse obstacle problem',1)[1].split('## Independent research protocol',1)[0]
statement='# A fixed-incidence inverse obstacle problem'+statement.rstrip()
suffix='\n\n# theorem original_fixed_plane_target (unresolved)\n\n## statement\n\n'+statement+'\n\n## proof\n\n'
suffix+='No proof of alternative A or B is available. The supporting scoped theorem\n'
suffix+='above does not establish a physical single-plane pair or unrestricted uniqueness.\n'
suffix+='The first unresolved arrow in this research mechanism is whether the actual\n'
suffix+='complete central trace sequence is rapidly decreasing, or has a proved\n'
suffix+='infinite subsequence violating that condition. Nonlinear persistence and\n'
suffix+='continuation to epsilon=1 would still be required after a successful jet.\n'
targets[1].write_bytes((proof+suffix).encode('utf-8'))
readback=targets[1].read_text(encoding='utf-8').split('# theorem original_fixed_plane_target (unresolved)\n\n## statement\n\n',1)[1].split('\n\n## proof',1)[0]
assert readback==statement
meta={'assembled_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'problem_id':pid,
      'proof_sources':sources,'proof_bytes':targets[0].stat().st_size,
      'input_sha256':hashlib.sha256(input_path.read_bytes()).hexdigest(),
      'exact_original_statement_text_match':readback==statement,
      'line_endings':'Normalized to LF in assembly; authoritative input bytes untouched',
      'native_verification_run':False,'original_target_proved':False}
targets[2].write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'proof_bytes':meta['proof_bytes'],'support_sources':len(sources),'exact_original_statement_text_match':True},indent=2))
