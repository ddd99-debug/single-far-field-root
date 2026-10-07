"""Build the lane-only checkpoint, preserve original statement, hash stable files."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PID='relay001/continuation_016_signed_transform'
TASK=ROOT/'data'/f'{PID}.md'
LOG=ROOT/'logs'/PID
REF=ROOT/'data'/f'{PID}.refs'
def put_new_or_same(path,text):
    data=text.encode('utf-8')
    if path.exists():
        if path.read_bytes()!=data:raise FileExistsError(f'Preserve before replacing: {path}')
    else:path.write_bytes(data)
original=TASK.read_text(encoding='utf-8').split('## Native A signed-transform continuation',1)[0].strip()
put_new_or_same(HERE/'ORIGINAL_TARGET.md',original+'\n')
proof=(HERE/'PROOF.md').read_text(encoding='utf-8')
blueprint=proof.rstrip()+'\n\n# Target theorem: the original complete problem (unproved)\n\n## statement\n\n'+original+'\n\n## proof\n\nNo proof of alternative A or construction for alternative B has been obtained.\nThe preceding author results concern the complete signed auxiliary source.\nThe first open arrow is PROOF.md (35); even its resolution would not decide\nthe original alternatives. This document is an unverified CHECKPOINT.\n'
put_new_or_same(HERE/'blueprint.md',blueprint)
state={
 'contract_revision':'A_INDEPENDENT_RELAY_V1_20260908',
 'problem_id':PID,'RH_MODE':'RETHLAS_ONLY','device':'A','verdict':'CHECKPOINT',
 'required_model':'gpt-6-astra','required_reasoning_effort':'ultra','effective_backend':'UNVERIFIED',
 'allowed_history':'Original complete target, saved independent memory assessment, matching staged references, then public primary retrieval.',
 'canonical_authority':False,'canonical_files_modified':False,'git_operations':False,'goal_operations':False,
 'helper_calls':0,'verifier_calls':0,'verification_json':None,'verified_blueprint':None,
 'original_alternative_A':'UNRESOLVED','original_alternative_B':'UNRESOLVED',
 'actual_QTAIL':'UNRESOLVED','actual_structural_cancellation':'UNRESOLVED',
 'author_results':[
   {'id':'ST-L1-L2','scope':'Actual entire odd-sector transform, both products and every internal Legendre shell.','status':'AUTHOR_DERIVATION_NOT_INDEPENDENTLY_VERIFIED'},
   {'id':'ST-L3','scope':'Exact radial divided-difference operator, absolute convergence and type contraction.','status':'AUTHOR_DERIVATION_NOT_INDEPENDENTLY_VERIFIED'},
   {'id':'ST-T5','scope':'Exact central/overflow decomposition; infinite overflow order at most 1/3.','status':'AUTHOR_DERIVATION_NOT_INDEPENDENTLY_VERIFIED'},
   {'id':'ST-P6','scope':'Uniform matched individual amplitude with all internal shells and complete radial operator.','status':'AUTHOR_DERIVATION_NOT_INDEPENDENTLY_VERIFIED'}],
 'first_open_arrow':{
   'id':'ST-35','statement':'Prove limsup over even n of |2 n! sum_{m=2}^{n+2} (-1)^m M_n(m)|^(1/n)>0, using exact infinite amplitudes (25).',
   'location':'PROOF.md equation (35)',
   'conditional_consequence':'Excludes QTAIL only for this selected auxiliary route; does not resolve original alternatives.'},
 'done_when':{'original_complete_verified_blueprint':False,'scoped_checkpoint_packet':True},
 'failure_classification':'Missing lower-bound evidence, not a refutation of actual QTAIL.',
 'finite_diagnostics_are_premises':False,
 'fresh_exact_checks':['block_02_certificate.json','radial_head_check.json','transform_checks.json','reduction_checks.json'],
 'original_target_sha256':hashlib.sha256((original+'\n').encode()).hexdigest(),
 'task_sha256':hashlib.sha256(TASK.read_bytes()).hexdigest(),
 'publication_or_merge_performed':False,
 'write_boundaries':['results/'+PID,'memory/'+PID,'logs/'+PID,'data/'+PID+'.refs']}
put_new_or_same(HERE/'STATE_DELTA.json',json.dumps(state,indent=2)+'\n')
paths={TASK,ROOT/'AGENTS.md'}
for base in (HERE,LOG,REF):
    paths.update(p for p in base.rglob('*') if p.is_file() and p.name not in ('CHECKSUMS.sha256','packet_check.json'))
rows=[]
for path in sorted(paths,key=lambda p:p.relative_to(ROOT).as_posix()):
    assert path.resolve().is_relative_to(ROOT.resolve())
    rows.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(ROOT).as_posix())
put_new_or_same(HERE/'CHECKSUMS.sha256','\n'.join(rows)+'\n')
print(json.dumps({'verdict':'CHECKPOINT','hashed_files':len(rows),'blueprint':str((HERE/'blueprint.md').relative_to(ROOT)),
                  'original_target_sha256':state['original_target_sha256']},indent=2))
