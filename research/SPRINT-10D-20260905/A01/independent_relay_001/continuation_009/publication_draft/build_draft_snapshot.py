"""Read source evidence and bind four drafts; no native/Git/network execution."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

out=Path(__file__).resolve().parent
c9=out.parent
records={}
def bind(rel):
    p=c9/rel
    b=p.read_bytes()
    records[rel]={'bytes':len(b),'sha256':sha256(b).hexdigest()}
    return b
def read_json(rel):
    return json.loads(bind(rel).decode('utf-8-sig'))

completed=read_json('runtime/COMPLETED_NATIVE_RUNS.json')
assert len(completed)==4
assert {x['candidate'].split('_')[0] for x in completed}=={'M50','M51','M52','M53'}
for x in completed:
    name=x['candidate']
    assert (x['verdict'],x['critical_errors'],x['gaps'])==('correct',0,0)
    trans=read_json(f'verification/{name}/TRANSPORT.json')
    assert trans['state']=='FINISHED'
    response=read_json(f'verification/{name}/response.raw.json')
    assert response['verdict']=='correct'
    assert response['verification_report']['critical_errors']==[]
    assert response['verification_report']['gaps']==[]
    assert sha256((c9/f'verification/{name}/response.raw.json').read_bytes()).hexdigest()==trans['response_sha256']
    bind(f'verification/{name}/NATIVE_RUN_BINDING.json')
    bind(f'verification/{name}/statement.md')

pending={}
for name in [
    'M54_actual_curvature_and_entire_countertests',
    'M55_single_flat_family_spectral_repair_and_global_Cauchy_interface',
    'M56_analytic_annular_realization_of_actual_tangent',
]:
    trans=read_json(f'verification/{name}/TRANSPORT.json')
    r=f'verification/{name}/RESUMED_TRANSPORT.json'
    resumed=read_json(r) if (c9/r).exists() else None
    pending[name]={
        'draft_status':'PENDING',
        'observed_original_transport_state':trans['state'],
        'original_request_sha256':trans['request_sha256'],
        'observed_resumed_transport':resumed,
        'http_response_present_at_snapshot':(c9/f'verification/{name}/response.raw.json').exists(),
        'comment':'No final mathematical verdict read or inferred for this draft. Root must inspect any later complete receipt and create new final text.',
    }
    bind(trans['statement_source'].removeprefix('continuation_009/'))

source_paths=[
    'runtime/NATIVE_LEAD_COMPLETION_BINDING.json',
    'runtime/CONTROLLER_POST_INTERRUPT_ASSEMBLY.json',
    'runtime/health/HEALTH_SUMMARY.md',
    'research/native/first_pass/RESULT.md',
    'research/native/second_pass/RESULT.md',
    'research/native/third_pass/RESULT.md',
    'analytic_escape_comparison/COMPARISON.md',
    'm52_m53_receipt_review/RECEIPT_REVIEW.md',
    'borel_actual_instance/STATEMENT.md',
    'borel_actual_instance/PROOF.md',
    'borel_actual_instance/FREEZE_MANIFEST.json',
    'entire_countertests_packet/STATEMENT.md',
    'local_spectral_realization/STATEMENT.md',
]
for path in source_paths: bind(path)
drafts={}
for name in ['RESULT_DRAFT.md','ISSUE_REPORT_DRAFT.md','PR_BODY_DRAFT.md','SCOPE_MATRIX.md']:
    b=(out/name).read_bytes()
    text=b.decode('utf-8')
    assert 'PENDING' in text
    assert '\ufffd' not in text
    # Consistent pipe counts in each actual Markdown table, independently of prose.
    count=None
    for line in text.splitlines():
        if line.startswith('|'):
            n=line.count('|')
            if count is None:count=n
            assert n==count, (name,line)
        else: count=None
    drafts[name]={'bytes':len(b),'sha256':sha256(b).hexdigest()}
snapshot={
    'observed_at_utc':datetime.now(timezone.utc).isoformat(),
    'status':'DRAFT_ONLY_NOT_FINAL_PUBLICATION',
    'contract_revision':'A_INDEPENDENT_RELAY_V1_20260908',
    'device':'A','visible_model_configuration':'gpt-6-astra/ultra',
    'effective_backend':'UNVERIFIED','completed_count':4,
    'completed':completed,'pending':pending,
    'generation_runs':json.loads((c9/'runtime/NATIVE_LEAD_COMPLETION_BINDING.json').read_text(encoding='utf-8')),
    'controller_post_interrupt':json.loads((c9/'runtime/CONTROLLER_POST_INTERRUPT_ASSEMBLY.json').read_text(encoding='utf-8')),
    'sources':records,'drafts':drafts,
    'new_native_runs':'NOT_RUN','new_mathematical_replay':'NOT_RUN',
    'git_index_HEAD_CI_or_remote_validation':'NOT_RUN_BY_THIS_TASK',
    'old_scientific_writes':False,'rolling_report_writes':False,
    'original_goal':'UNRESOLVED_ACTIVE',
    'not_a_final_manifest':True,
}
target=out/'DRAFT_SOURCE_SNAPSHOT.json'
assert not target.exists()
target.write_text(json.dumps(snapshot,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'completed_response_bindings_pass':True,'draft_files':4,
                  'source_files':len(records),'pending':pending,
                  'snapshot_sha256':sha256(target.read_bytes()).hexdigest()},indent=2))
