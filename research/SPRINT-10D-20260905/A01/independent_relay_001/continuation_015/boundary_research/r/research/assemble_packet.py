"""Assemble this lane's author checkpoint and freeze it without touching prior work."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

root = Path(__file__).resolve().parents[4]
out = root / 'results/relay001/continuation_015_boundary'
logs = root / 'logs/relay001/continuation_015_boundary'
refs = root / 'data/relay001/continuation_015_boundary.refs'
input_path = root / 'data/relay001/continuation_015_boundary.md'
input_text = input_path.read_text(encoding='utf-8-sig')
original = input_text.split('## Independent research protocol',1)[0].strip()
root_proof = (out/'research/ROOT_DERIVATIONS.md').read_text(encoding='utf-8')
stress = (out/'helper_stress/PROOF.md').read_text(encoding='utf-8')
# Put the stress definitions/lemmas before root derivations which use their identities.
proof = ('# Author checkpoint: global stress and physical spatial continuation\n\n'
         'This file is incomplete for the original terminal problem. No verifier acceptance is claimed.\n\n'
         '# Part I: complete stress calculation\n\n' + stress
         + '\n\n# Part II: physical spatial tests and global traction recovery\n\n' + root_proof
         + '\n\n# theorem thm:original-target-unresolved\n\n## statement\n\n'
         + original + '\n\n## proof\n\n'
         + 'No complete proof of alternative A and no exact construction for alternative B has been established. '
         'The precise first open arrow is equal original full complex far fields ⇒ equality of '
         'B_D(τ,ω) for every τ>0 and ω∈S². The global traction-family proposition proves the sufficiency '
         'of that conclusion, but (R9) retains an uncontrolled signed bulk difference. '
         'All preceding exact results are scoped author derivations and do not close this arrow.\n')
(out/'PROOF.md').write_text(proof,encoding='utf-8')
(out/'blueprint.md').write_text(proof,encoding='utf-8')
assert (out/'PROOF.md').read_text(encoding='utf-8').split('## statement\n\n')[-1].split('\n\n## proof')[0] == original
assert not (out/'blueprint_verified.md').exists(), 'Unexpected verified artifact: do not overwrite or delete it'
now = datetime.now(timezone.utc).isoformat()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
open_arrow = ('Equal full complex far fields for the prescribed k,d and coefficient-one plane wave '
              'imply equality of B_D(tau,omega) for all tau>0 and omega in S^2.')
verification = {
    'problem_id':'relay001/continuation_015_boundary',
    'verifier_request_issued':False, 'verifier_output':None,
    'reason':'No complete original-terminal candidate; current task input reserves full new candidates for the separate root-controller verifier and prohibits duplicate native requests.',
    'author_helper_checks':['helper_stress/PROOF.md','helper_stress/addendum_TRACTION_RECOVERY.md'],
    'author_helper_checks_are_final_independent_acceptance':False,
    'blueprint_verified_created':False,
    'timestamp_utc':now,
}
(out/'VERIFICATION_STATUS.json').write_text(json.dumps(verification,indent=2),encoding='utf-8')
delta = {
    'problem_id':'relay001/continuation_015_boundary','RH_MODE':'RETHLAS_ONLY',
    'terminal_verdict':'CHECKPOINT','original_alternative_A_established':False,
    'original_alternative_B_established':False,'done_when_met':False,
    'first_open_arrow':open_arrow,'canonical_control_edits':[],
    'claim_promotions':[], 'source_input_sha256':sha(input_path),
    'scoped_author_results':[
        'Global injectivity of complete exponential traction family in the original obstacle class',
        'Exact physical force and full-class weighted bulk remainder',
        'Physical-ball counterexamples to linear support indicators and singularity-locus recovery'],
    'verification':verification,'timestamp_utc':now,
}
(out/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2),encoding='utf-8')
provenance = {
    'problem_id':delta['problem_id'],'contract_revision':'A_INDEPENDENT_RELAY_V1_20260908',
    'DEVICE':'A','RH_MODE':'RETHLAS_ONLY',
    'required_role_model':'gpt-6-astra','required_reasoning_effort':'ultra',
    'effective_backend_identity':'UNVERIFIED',
    'helper_count':1,'helper_role':'subgoal-prover (fixed role configuration gpt-6-astra / ultra)',
    'helper_history':'Full current task context; no private history beyond selected refs',
    'preliminary_judgment_memory':'memory/relay001/continuation_015_boundary/big_decisions.jsonl',
    'input':str(input_path.relative_to(root)),'input_sha256':sha(input_path),
    'selected_refs':{p.name:sha(p) for p in refs.glob('*.md')},
    'interpreter_used':'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe',
    'root_third_party_packages_used':[],
    'runtime_or_package_changes':False,'B_touched':False,'Git_touched':False,
    'Goal_touched':False,'control_touched':False,'old_task_files_modified':False,
    'public_downloads_and_failures_log':str((logs/'source_retrieval.json').relative_to(root)),
    'mathematical_verification_run':False,'formalization_run':False,
    'timestamp_utc':now,
}
(out/'PROVENANCE.json').write_text(json.dumps(provenance,indent=2),encoding='utf-8')
freeze = out/'freeze/author_checkpoint_v1'
freeze.mkdir(parents=True,exist_ok=False)
names = ['STATEMENT.md','PROOF.md','blueprint.md','RESULT.md','RESUME.md','SOURCES.md',
         'STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','VERIFICATION_STATUS.json','PROVENANCE.json']
for name in names:
    shutil.copyfile(out/name,freeze/name)
freeze_meta = {
    'freeze_kind':'author checkpoint after permitted selected-reference comparison; not a blind pre-reveal proof',
    'original_terminal_candidate_complete':False,
    'source_list':'SOURCES.md', 'actual_verifier_output':None,
    'files':{name:sha(freeze/name) for name in names},'timestamp_utc':now,
}
(freeze/'FREEZE.json').write_text(json.dumps(freeze_meta,indent=2),encoding='utf-8')
frozen_files=sorted(p for p in freeze.rglob('*') if p.is_file())
(freeze/'CHECKSUMS.sha256').write_text(''.join(f'{sha(p)}  {p.relative_to(root).as_posix()}\n' for p in frozen_files),encoding='utf-8')
print(json.dumps({'proof_bytes':(out/'PROOF.md').stat().st_size,
                  'original_statement_exact':True,'freeze':str(freeze.relative_to(root)),
                  'terminal_verdict':'CHECKPOINT','verifier_output':None},indent=2))
