"""Bind generated reports and existing native evidence; no execution/publication."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,ast
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
C8=RELAY/'continuation_008'
def digest(b): return hashlib.sha256(b).hexdigest()
def read(p): return p.read_text(encoding='utf-8-sig')
def norm(s): return s.replace('\r\n','\n').replace('\r','\n').strip()
def jread(p): return json.loads(read(p))
def row(p):
    b=p.read_bytes(); b.decode('utf-8-sig')
    return {'path':p.relative_to(RELAY).as_posix(),'bytes':len(b),'sha256':digest(b)}
def walk(x):
    yield x
    if isinstance(x,dict):
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)
    elif isinstance(x,str) and x.lstrip().startswith(('{','[')):
        try: y=json.loads(x)
        except (ValueError,TypeError): return
        yield from walk(y)

expected={
 'M42_infinite_negative_phase_isolated_column',
 'M43_localized_actual_output_representation',
 'M44_actual_first_radiation_and_reflected_countertest',
 'M45_actual_Bessel_symbols_and_reflected_bound',
 'M46_actual_contrast_and_all_first_velocities',
 'M47_entire_curved_incident_actual_agreement',
 'M48_finite_order_realization_and_entire_space_countertests',
 'M49_log_radius_inverse_and_scope',
 'N_amplitude_complete_v2','N_kernel_complete_v1'}
runs=jread(C8/'runtime/COMPLETED_NATIVE_RUNS.json')
assert len(runs)==10 and len({r['candidate'] for r in runs})==10
assert {r['candidate'] for r in runs}==expected
run_checks=[]
for r in runs:
    d=C8/'verification'/r['candidate']
    binding=jread(d/'NATIVE_RUN_BINDING.json')
    assert binding==r
    files=['NATIVE_RUN_BINDING.json','request.json','statement.md','proof.md',
           'NATIVE_PROMPT.md','verification.json','native_RESULT.md']
    req=jread(d/'request.json'); ver=jread(d/'verification.json')
    assert ver['verdict']=='correct'
    assert ver['verification_report']['critical_errors']==[]
    assert ver['verification_report']['gaps']==[]
    assert digest((d/'request.json').read_bytes())==r['request_sha256']
    assert digest((d/'NATIVE_PROMPT.md').read_bytes())==r['native_prompt_sha256']
    assert digest((d/'verification.json').read_bytes())==r['native_verdict_sha256']
    assert norm(req['statement'])==norm(read(d/'statement.md'))
    assert norm(req['proof'])==norm(read(d/'proof.md'))
    prompt=norm(read(d/'NATIVE_PROMPT.md'))
    assert norm(req['statement']) in prompt and norm(req['proof']) in prompt
    assert r['run_id'] in prompt
    assert r['model_banner']=='gpt-6-astra' and r['reasoning_effort_banner']=='ultra'
    assert r['effective_backend']=='UNVERIFIED'
    transport_check=None
    if (d/'TRANSPORT.json').exists():
        t=jread(d/'TRANSPORT.json'); files.append('TRANSPORT.json')
        assert t['state']=='FINISHED' and t['request_sha256']==r['request_sha256']
        assert not t['original_goal_completed']
        assert t['response_sha256']==digest((d/'response.raw.json').read_bytes())
        assert jread(d/'response.raw.json')==ver; files.append('response.raw.json')
        for pk,hk in [('author_source','author_source_sha256'),('statement_source','statement_source_sha256')]:
            if pk in t: assert digest((RELAY/t[pk]).read_bytes())==t[hk]
        for a in t.get('appended_files',[]):
            assert digest((RELAY/a['path']).read_bytes())==a['sha256']
        transport_check={'kind':'HTTP','state':t['state'],'finished_at_utc':t['finished_at_utc'],
                         'source_and_appended_hashes_match':True}
    else:
        assert r['candidate'].startswith('N_')
        raw=jread(d/'response.mcp.raw.json')
        extracted=jread(d/'response.extracted.json')
        assert extracted==ver
        structured=raw['structuredContent']
        verdict_keys=('verification_report','verdict','repair_hints')
        assert {k:structured[k] for k in verdict_keys}==ver
        text_payloads=[json.loads(v['text']) for v in raw['content'] if v.get('type')=='text']
        assert text_payloads and all(v==structured for v in text_payloads)
        assert raw.get('isError') is False
        files.extend(['response.mcp.raw.json','response.extracted.json'])
        transport_check={'kind':'MCP','raw_contains_exact_extracted_verdict':True,
                         'text_and_structured_payloads_equal':True,
                         'wrapper_extra_fields':['statement','endpoint'],
                         'http_transport_not_invented':True}
    run_checks.append({'candidate':r['candidate'],'run_id':r['run_id'],
                       'verdict':'correct','critical_errors':0,'gaps':0,
                       'full_request_statement_proof_prompt_match':True,
                       'transport':transport_check,'files':[row(d/f) for f in files]})

manifest=jread(C8/'RUN_MANIFEST.json')
assert manifest['native_complete_requests']==runs
assert manifest['original_goal']=='UNRESOLVED_ACTIVE'
assert not manifest['lean_theorem_build'] and not manifest['axiom_audit']
for key,p in [('health_record_sha256',C8/'runtime/HEALTH.json'),
              ('native_generation_binding_sha256',C8/'runtime/NATIVE_LEAD_COMPLETION_BINDING.json'),
              ('export_inventory_sha256',C8/'EXPORT_INVENTORY.json')]:
    assert manifest[key]==digest(p.read_bytes()),key
lead=jread(C8/'runtime/NATIVE_LEAD_COMPLETION_BINDING.json')
assert [(r['run']['state'],r['run']['exit_code']) for r in lead['runs']]==[('terminal',1),('terminal',0)]
assert not lead['original_goal_completed']

reports=['RESULT.md','RESUME.md','VERIFICATION_INDEX.md','PR_BODY.md',
 'continuation_008/RESULT.md','continuation_008/RESUME.md',
 'continuation_008/VERIFICATION_INDEX.md','continuation_008/ISSUE_REPORT.md',
 'continuation_008/RUN_MANIFEST.json']
scope_sources=['continuation_008/verification/'+n+'/'+f for n in
 ['M48_finite_order_realization_and_entire_space_countertests','M49_log_radius_inverse_and_scope']
 for f in ['statement.md','native_RESULT.md']]
scope_sources+=['continuation_008/ROOT_OUTGOING_SPACE_SCOPE.md',
                'continuation_008/ROOT_FACTORISATION_PATH_TEST.md']
snapshots=[]
for rel in reports+scope_sources:
    src=RELAY/rel; b=src.read_bytes(); b.decode('utf-8-sig')
    dst=HERE/'final_snapshots'/rel; dst.parent.mkdir(parents=True,exist_ok=True)
    assert not dst.exists(), 'Preserve existing snapshot; use a new binding version'
    dst.write_bytes(b)
    rr=row(src); rr['snapshot']=dst.relative_to(HERE).as_posix();snapshots.append(rr)

issue=read(C8/'ISSUE_REPORT.md')
assert '尚未证明得到收敛的无限阶族' in issue
assert '这不是收敛的无限阶族' not in issue
assert '尚未证明不同 N 的端点构造来自同一条收敛解析入射路径' in read(C8/'RESULT.md')
assert 'continuation008/VERIFICATION_INDEX.md' not in read(RELAY/'PR_BODY.md')
publisher=read(RELAY/'.runtime/github_continuation008.py')
title='A01 independent relay: actual obstruction and finite-order incident continuation'
assert publisher.count(title)==2
assert 'full second-order range and physical scale separation' not in publisher

result={'observed_utc':datetime.now(timezone.utc).isoformat(),
 'status':'FINAL_REPORT_SCOPE_AND_EXISTING_NATIVE_EVIDENCE_BOUND',
 'original_goal':'UNRESOLVED_ACTIVE','native_requests':run_checks,
 'native_request_count':len(run_checks),'report_snapshots':snapshots,
 'runtime_sources':[row(C8/'runtime/COMPLETED_NATIVE_RUNS.json'),
                    row(C8/'runtime/NATIVE_LEAD_COMPLETION_BINDING.json')],
 'publisher_source':row(RELAY/'.runtime/github_continuation008.py'),
 'publisher_title_occurrences':2,'raw_http_and_mcp_kept_distinct':True,
 'whole_private_native_logs_reread_or_rehashed':False,
 'new_native_or_numerical_math_run':False,'generator_or_publisher_executed':False,
 'git_index_commit_ci_status':'NOT_CHECKED_PENDING_CONTROLLER',
 'external_publication_status':'NOT_OBSERVED',
 'snapshot_scope':'Generated local report templates; Issue commit and CI placeholders intentionally remain for actual publisher.'}
dst=HERE/'FINAL_REPORT_BINDING.json'
assert not dst.exists()
dst.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'native_requests':len(run_checks),'report_and_scope_snapshots':len(snapshots),
                  'all_request_transport_response_hash_checks':True,
                  'binding_sha256':digest(dst.read_bytes()),'git_ci_checked':False}))
