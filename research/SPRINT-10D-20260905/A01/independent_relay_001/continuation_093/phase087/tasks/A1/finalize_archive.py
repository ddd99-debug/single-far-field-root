"""Write final author status and checksums, only inside this A1 folder."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

p=Path(__file__).resolve().parent
now=datetime.now(timezone.utc).isoformat()
binding=json.loads((p/'FINAL_BINDING.json').read_text(encoding='utf-8'))
for n,h in binding['files'].items():
    assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h
status={
 'actual_utc':now,'role':'C093_A1','RH_MODE':'RETHLAS_ONLY',
 'model_requested':'gpt-6-astra/ultra','effective_backend':'UNKNOWN',
 'author_state':'returned_for_independent_review','verdict':'CHECKPOINT',
 'original_problem':'c018_original/C018_NATIVE_LEAD_001','original_status':'UNRESOLVED',
 'terminal_axis':'DIAGNOSTIC','evidence':'AUTHOR_PROOF_PENDING_INDEPENDENT_REVIEW',
 'verifier_calls':0,'descendants':0,'numerical_scattering_solves':0,
 'first_open_arrow':'Complete common affine exterior Cauchy data for the original unit plane implies exclusion or realization of a distinct one-active-component replacement, retaining hidden fluid, full resonance and common physical background.',
 'final_binding':binding['files'],
 'limits':['No original equal-data counterpair','No full-class uniqueness proof','Common background geometry is unchanged in diagnostic example, but its normal density may differ','No independent review or native fresh verdict yet','Assigned C080 final REQ4 lacks G001-G004; no missing carrying claim was invented']}
(p/'STATUS.json').write_text(json.dumps(status,indent=2)+'\n',encoding='utf-8')
delta={'verdict':'CHECKPOINT','canonical_edits':False,'original_promotion':False,
 'proposed_author_claims':[{'id':'C093_A1_LOCAL_FLUX_SIGN_FAILURE','scope':'actual unmatched geometry','status':'AUTHOR_PROOF'},
 {'id':'C093_A1_CONNECTED_ZERO_TENSOR','scope':'connected actual addition with exact six-tensor zero and unequal full farfields','status':'AUTHOR_PROOF_PENDING_REVIEW'}],
 'first_open_arrow':status['first_open_arrow'],'actual_utc':now}
(p/'STATE_DELTA.json').write_text(json.dumps(delta,indent=2)+'\n',encoding='utf-8')
receipt={'recorded_utc':now,'actual_execution_timestamps':'Not separately captured for the two short exact check calls; their successful tool results and produced JSON were observed.',
 'interpreter':'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe',
 'runs':[{'script':n,'exit_code':0,'actual_output':json.loads((p/o).read_text(encoding='utf-8'))} for n,o in [('sphere_moment_check.py','SPHERE_MOMENT_CHECK.json'),('tensor_rank_check.py','TENSOR_RANK_CHECK.json')]],
 'assembly':'assemble_final.py completed successfully; a trailing rg no-match check returned1, not a Python/build failure.'}
(p/'EXECUTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
result=f'''# C093 A1 result

Terminal verdict: CHECKPOINT.

Actual author handoff time: {now}. RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra/ultra; effective backend UNKNOWN. Original problem remains UNRESOLVED.

The strongest new author candidate is an exact physical counterattack against replacing complete Cauchy data by the local plane-derivative flux tensor. For the unchanged original unit plane there exist legal D1=C and D2=C union A, where A is one connected finite smooth material component, such that its complete symmetric flux tensor is exactly zero for every real test direction, while the complete complex far fields differ. The proof retains every satellite/background interaction, all spherical modes, the true joining-tube walls and the affine incident forcing. It uses an actual finite positive-thickness geometry, not a singular limiting object.

The candidate is in FINAL_STATEMENT.md and the genuinely standalone FINAL_PROOF.md. They include full outgoing uniqueness, all-degree radial and Sobolev bounds, the exact small-sphere trace and remainder, partial Dirichlet recovery, both Mosco conditions, a uniform full outgoing inverse and the final Brouwer root. Earlier versions and intermediate attempts are preserved. Exact Fraction computations passed126 moment checks and the rank-six determinant64/9 check.

This is DIAGNOSTIC, not an original equal-data theorem or counterpair. The background GEOMETRY is retained, but its actual density is deliberately allowed to differ in the unmatched example. The new packet has no independent nonauthor or native verifier result. No fresh service was called by A1.

Exactly one first open original arrow: {status['first_open_arrow']}

The universal componentwise-positivity bridge failed by an actual physical counterattack. The stronger full-tensor replacement also fails in the connected physical class if this author proof survives independent audit. The lead requested the standalone packet and author return to open a nonauthor slot; this bounded author task is now handed back. No automatic next stage, canonical write, Git/Goal action, descendant, installation or numerical scattering solve occurred.
'''
(p/'RESULT.md').write_text(result,encoding='utf-8')
lines=[]
for f in sorted(p.rglob('*')):
    if f.is_file() and f.name!='CHECKSUMS.sha256':
        lines.append(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(p).as_posix())
(p/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'actual_utc':now,'verdict':'CHECKPOINT','files_hashed':len(lines),'final_binding':binding['files']}))
