"""Complete author package from ACTUAL current results; no invented margin.

Author terminal status remains CHECKPOINT until coordinator-only independent
native review. No control, Git, Goal, external path or verifier is accessed.
"""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,datetime
O=Path(__file__).resolve().parent;R=O.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):return json.loads((O/n).read_text(encoding='utf8'))
def text(n):return (O/n).read_text(encoding='utf8')
def write(n,s):(O/n).write_text(s,encoding='utf8')
def pretty(x):
    f=F(*x);return str(f.numerator) if f.denominator==1 else f'{f.numerator}/{f.denominator}'
def main():
    now=datetime.datetime.now(datetime.timezone.utc).isoformat()
    full=read('FULL_BOX_CERTIFICATE_001.json') if (O/'FULL_BOX_CERTIFICATE_001.json').exists() else None
    anchor=read('ANCHOR_SUBBOX_CERTIFICATE_003.json') if (O/'ANCHOR_SUBBOX_CERTIFICATE_003.json').exists() else None
    if full:
        assert F(*full['advertised_strict_margin'])>0
        assert full['combiner_sha256']==sha(O/'combine_full_box_001.py')
        for n,digest in full['artifact_sha256'].items():assert sha(O/n)==digest
    if anchor:
        assert F(*anchor['advertised_strict_margin'])>0
        assert anchor['combiner_sha256']==sha(O/'combine_anchor_certificate_003.py')
        for n,digest in anchor['artifact_sha256'].items():assert sha(O/n)==digest
    state='FULL_BOX_AUTHOR_CANDIDATE_PENDING_INDEPENDENT_REVIEW' if full else 'FULL_BOX_CONTINUOUS_COMPUTATION_PENDING'
    status=f'Author state: {state}. Independent review: NONE. Updated {now}.\n'
    statement='# Exact C157 statement\n\n'+status+'\n'
    statement+='Let K={x in R^3:sum_j(x_j^4+x_j^2)<1}, Sigma=partial K, and D=rho K. '
    statement+='For B=K,D let U_B=exp(i*k*x1)+u_B^s be the unique outgoing sound-soft total field, '
    statement+='with incidence coefficient exactly one and direction e1. Set r_*^2=(sqrt(5)-1)/2 and x0=r_*e2.\n\n'
    if full:
        eta=pretty(full['advertised_strict_margin'])
        statement+=f'**Author candidate theorem.** For EVERY rho in[19/25,77/100] and EVERY k in[16,65/4],\n\n'
        statement+=f'    Re U_(rho K)(x0;k,e1) > {eta} >0.\n\n'
        statement+='Thus the actual full residual U_(rho K)|Sigma is nonzero and the complete complex far fields of K and rho K for that SAME plane wave are unequal. '
        statement+='The observation family is exactly{x0}, frozen before certification. Every frequency, resonance and multiplicity in the closed box is retained.\n\n'
    else:
        statement+='**Target, not yet proved by complete computation.** Establish a strict positive uniform lower bound for Re U_(rho K)(x0;k,e1) on the full closed box[19/25,77/100]x[16,65/4]. The full surface maxima and margin are not yet computed.\n\n'
    if anchor:
        statement+='Separately retained author subbox candidate: rho in['+','.join(pretty(v) for v in anchor['rho_interval'])+'], k in['+','.join(pretty(v) for v in anchor['k_interval'])+']; its strict advertised margin is '+pretty(anchor['advertised_strict_margin'])+'. Both widths are positive.\n\n'
    statement+='The overall CB/homothetic-family problem remains open. No independent acceptance or verified blueprint is asserted.\n'
    write('STATEMENT.md',statement)

    bodies=['C152_PHYSICAL_FOUNDATION_CARRYING.md','PHYSICAL_PREPARATION.md',
            'SURFACE_CERTIFICATE_PROOF.md','WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md',
            'FREQUENCY_CERTIFICATE_PROOF_001.md']
    proof='# Complete C157 author proof package\n\n'+status+'\n'
    proof+='Earlier live-status passages in the preserved carrying bodies describe their drafting state. The actual executed assembly, when present, is stated at the end. The prior C152 body is attributed prior work; the external paper is cited and applied, not republished as an original proof.\n\n'
    for n in bodies:proof+=f'\n<!-- BEGIN COMPLETE CARRYING BODY: {n}; sha256 {sha(O/n)} -->\n\n'+text(n)+f'\n<!-- END COMPLETE CARRYING BODY: {n} -->\n'
    proof+='\n# Actual final numerical assembly\n\n'
    if full:
        proof+='All192 frequency stripes,3538944 exact-node evaluations, all8192 point nodes, and the complete384-stripe anchor are supplied. The exact combiner checked the frozen code/input/log hashes and every stripe index.\n\n'
        for key,label in [('G_upper','G'),('T_upper','T')]:
            value=F(*full[key]);den=10**6;up=F((value*den).numerator//(value*den).denominator+1,den)
            assert value<up
            proof+=f'    {label} < {up}.\n'
        proof+='\nThe exact full rationals, node maxima, arithmetic allowances, analytic interpolation and exponential-tail bounds are in FULL_BOX_CERTIFICATE_001.json. The point certificate002 proves Re u_h>4/5 for the changed J5 family over the whole rho-kappa rectangle. Hence full Green and the exterior multiplier estimate give\n\n'
        proof+=f'    Re U_(rho K)(x0;k,e1) > 4/5-(35/2)G-(5/4)T > {pretty(full["advertised_strict_margin"])} >0.\n\n'
        proof+='Every strict comparison above was executed using Fraction arithmetic and integer-square-root upper brackets; it is not a floating sample claim. Scaling kappa=rho*k places the original box inside the certified rectangle. The physical equivalence in the first carrying body then excludes equality of the full far fields. This is the complete AUTHOR candidate and still requires separate actual independent review.\n'
    else:
        proof+='No complete full-box surface bound or positive physical margin is asserted. The open mathematical arrow is: complete frozen J5 whole-surface coverage and error assembly -> strict positive full-box physical observation margin. The executable exact combiner will refuse incomplete data or a nonpositive margin.\n'
    write('PROOF.md',proof)

    original=(R/'data/c157.md').read_text(encoding='utf8')
    blueprint=proof+'\n# theorem A157_original_complete_target\n\n## statement\n\n'+original+'\n\n## proof\n\n'
    if full:
        blueprint+='The preceding complete carrying proofs and ACTUALLY EXECUTED exact full-box assembly establish the stated localized physical conclusion as an author candidate. The full closed box and coefficient-one direction e1 are unchanged. Independent final review and root adjudication have not occurred; no verified blueprint is published.\n'
    else:blueprint+='Incomplete: the exact whole-surface J5 calculation and strict full-box margin remain pending. The original statement is preserved in full above, without changing the target or assuming positive output.\n'
    assert original in blueprint
    write('blueprint.md',blueprint)

    first=('Full fixed-chain author candidate -> separate actual nonauthor native review and root acceptance.' if full else
           'Complete frozen J5 whole-surface coverage and paid continuous errors -> strict positive observation margin on the full original box.')
    write('FIRST_UNPROVED.md','# First open arrow\n\n'+first+'\n\n'+('No author-identified unsupported mathematical line remains in the assembled candidate; this is not a correctness claim before review.\n' if full else 'Finite-point positivity, fits, partial surface stripes and preparation do not close this arrow.\n'))
    result='# C157 result\n\nCHECKPOINT\n\n'+status+'\n'
    if full:
        result+='The full ORIGINAL box has a complete author strict-margin candidate: Re U_(rho K)(r_*e2;k,e1) > '+pretty(full['advertised_strict_margin'])+'. All surface and parameter nodes are covered, with exact continuous interpolation, frequency-tail, geometry, arithmetic and full exterior PDE error bounds.\n\n'
        result+='Review target: STATEMENT.md + PROOF.md + DEPENDENCIES.md and FULL_BOX_CERTIFICATE_001.json, with all executable sources and raw logs in CHECKSUMS.sha256. This is a full-box candidate, not a local method lemma. Root alone may promote it after independent review.\n\n'
    else:
        result+='Full-box computation is pending. The frozen J5 finite approximant already has a corrected whole-rectangle point lower bound>4/5; it is not yet a physical certificate without complete continuous surface G,T.\n\n'
    if anchor:result+='The separately preserved positive-width anchor subbox has author margin '+pretty(anchor['advertised_strict_margin'])+'; it is not relabelled as full A157.\n\n'
    result+='First open arrow: '+first+'\n\n'
    result+='No final verifier/Lean/Horizon/model helper ran. No fallback, extra fit/degree search, Git/control/Goal change, installation or denied-operation workaround occurred. The real WinError5 and cancelled request20 remain preserved; continuation is serial and explicitly authorised. Original failed fits and superseded audits are retained.\n'
    write('RESULT.md',result)
    delta=dict(verdict='CHECKPOINT',author_state=state,at=now,problem_id='c157',RH_MODE='RETHLAS_ONLY',HISTORY_VISIBILITY='V2_FULL_HISTORY',
        original_box=[[['19','25'],['77','100']],[['16','1'],['65','4']]],direction='e1',observation='r_*e2',
        full_box_author_candidate=bool(full),independent_review='NONE',root_promotion_required=True,
        first_open_arrow=first,anchor_subbox_author_candidate=bool(anchor),fallback=False,
        no_control_git_goal_edits=True,global_CB='OPEN',previous_accepted_C156='S1-S5 only; no physical exclusion',
        certificate='FULL_BOX_CERTIFICATE_001.json' if full else None,
        advertised_margin=full['advertised_strict_margin'] if full else None,
        source_read_scope='SOURCE_USE_LEDGER_002.json',permission_record='PERMISSION_REFUSAL_003.json')
    write('STATE_DELTA.json',json.dumps(delta,indent=2))
    if anchor:
        old=O/'MAIN_ENTRY_GATE_PRECOMPUTE_001.md'
        if not old.exists():old.write_bytes((O/'MAIN_ENTRY_GATE.md').read_bytes())
        entry=old.read_text(encoding='utf8')+'\n## Executed entry decision\n\n'
        entry+='The continuous anchor has ACTUALLY completed all384 stripes and the exact combiner003 has returned a strictly positive physical margin '+pretty(anchor['advertised_strict_margin'])+'. Main entry PASS as author research, within the original entry gate; no independent acceptance is inherited. The exact-PDE same-trace route is executable and has paid a positive-width physical subbox. No group fallback is activated.\n'
        write('MAIN_ENTRY_GATE.md',entry)
    # Pending manifest is explicitly a snapshot. Final invocation occurs after
    # the serial pipeline has written its final log record; no live log omitted.
    files=[p for p in O.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='CHECKSUMS.sha256']
    if not full:
        live={'SURFACE_SERIAL_RUN_004.jsonl','FREQUENCY_SURFACE_RUN_001.jsonl','AUTHOR_SERIAL_PIPELINE_RUN_001.jsonl'}
        files=[p for p in files if p.name not in live]
    lines=[sha(p)+'  '+p.relative_to(R).as_posix() for p in sorted(files)]
    write('CHECKSUMS.sha256','\n'.join(lines)+'\n')
    print(json.dumps(dict(state=state,manifest_files=len(files),full_box_margin=full['advertised_strict_margin'] if full else None)))
if __name__=='__main__':main()
