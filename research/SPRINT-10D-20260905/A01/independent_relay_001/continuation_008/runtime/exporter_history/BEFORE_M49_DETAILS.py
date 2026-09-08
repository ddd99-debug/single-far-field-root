from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,shutil

relay=Path(__file__).resolve().parent.parent
out=relay/'continuation_008'
native=relay/'.runtime/generation/results/relay001/main/continuation_008'
vr=relay/'.runtime/verification/results'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:p.read_text(encoding='utf-8-sig')
norm=lambda s:s.replace('\r\n','\n').replace('\r','\n').strip()

def put(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

inventory=[]
def cp(src,dst):
    src.read_bytes().decode('utf-8-sig')
    assert dst.resolve().is_relative_to(out.resolve())
    dst.parent.mkdir(parents=True,exist_ok=True)
    if dst.exists():assert dst.read_bytes()==src.read_bytes(),f'Frozen export differs: {dst}'
    else:shutil.copyfile(src,dst)
    inventory.append({'source_relative_to_relay':src.relative_to(relay).as_posix(),'export':dst.relative_to(out).as_posix(),'sha256':sha(dst)})

# Native MCP tool outputs remain identified as MCP outputs, not HTTP bytes.
native_destinations={}
for reqpath in sorted(native.rglob('verification_request.json')):
    src=reqpath.parent
    rawpath=src/'verification_raw.json'
    if not rawpath.exists():continue
    raw=json.loads(read(rawpath))
    if not isinstance(raw.get('structuredContent'),dict):continue
    response=raw['structuredContent']
    if 'verification_report' not in response:continue
    req=json.loads(read(reqpath))
    assert response['statement']==req['statement']
    if (src/'verification.json').exists():assert response==json.loads(read(src/'verification.json'))
    destname='N_'+src.name
    assert destname not in native_destinations
    native_destinations[destname]=src
    dest=out/'verification'/destname
    proofpath=src/'blueprint.md'
    if not proofpath.exists():proofpath=src/'blueprint_verified.md'
    assert req=={'statement':read(src/'statement.md'),'proof':read(proofpath)}
    for source,target in [(reqpath,'request.json'),(src/'statement.md','statement.md'),(proofpath,'proof.md'),(rawpath,'response.mcp.raw.json')]:cp(source,dest/target)
    extracted={k:response[k] for k in ['verification_report','verdict','repair_hints']}
    ep=dest/'response.extracted.json'
    if ep.exists():assert json.loads(read(ep))==extracted
    else:put(ep,extracted)

top_names={'prompt.md','verification.json','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CHECKSUMS.sha256','audit_snapshot.json','reference_search_arxiv.json','analytic_transfer_audit.md','carrying_dependencies_audit.md','arxiv_reference_searches.json','check_replay_and_sources.py','ordered_verification_checks.json','REPLAY_COMPARISON.json','REPLAY_MANIFEST.json','replay_supplied_checks.py','finalize_artifacts.py','finalize_replay_bindings.py','inspect_primary_poppler.py','inspect_primary.py','replay_v3.py','seal_artifacts.py','artifact_check.json','replay_certificate.py'}
top_names.update({'SEQUENTIAL_AUDIT.md','REFERENCE_AUDIT.json','OUTPUT_VALIDATION.json','INDEPENDENT_AUDITS.json','STATEMENT_AUDIT.json'})
top_names.update({'audit_records.json','auxiliary_transfer_audit.md','carrying_audit.md','carrying_auxiliary_audit.md','kernel_audit.md','source_check.py'})
top_names.update({'STATEMENT_CHECKS_SNAPSHOT.json','REFERENCE_CHECKS_SNAPSHOT.json','FAILED_CHECKS_SNAPSHOT.json','VERIFICATION_REPORTS_SNAPSHOT.json','EVENTS_SNAPSHOT.json','EVENTS_FINAL_SNAPSHOT.json','FINALIZATION.json','finalize_run.py','REPLAY_REMAINING.json','replay_remaining.py','read_primary.py','read_primary_poppler.py'})
top_names.update({'archive_checks.json','archive_checks.py','reference_audit.json'})
top_names.update({'statement_checks.json','reference_checks.json','artifact_validation.json','validate_artifacts.py','validate_artifacts_v1.py'})
detail_prefixes={
    'M42_infinite_negative_phase_isolated_column':[],
    'M43_localized_actual_output_representation':['replay'],
    'M44_actual_first_radiation_and_reflected_countertest':['audit_records','dependency_audit','kernel_transfer_audit','v3_replay'],
    'N_amplitude_complete_v2':['replay'],
    'M45_actual_Bessel_symbols_and_reflected_bound':['carrying_replay','kernel_replay'],
    'M46_actual_contrast_and_all_first_velocities':['angular_audit','physical_carrying_audit','replay_remaining'],
    'M47_entire_curved_incident_actual_agreement':['first_order_audit','physical_audit'],
    'M48_finite_order_realization_and_entire_space_countertests':['seed_audit','function_space_audit'],
}
completed=[]
for dest in sorted((out/'verification').iterdir()):
    if not dest.is_dir() or not (dest/'request.json').exists():continue
    responsefile=dest/'response.raw.json'
    if not responsefile.exists():responsefile=dest/'response.extracted.json'
    if not responsefile.exists():continue
    req=json.loads(read(dest/'request.json'))
    for key in ['statement','proof']:
        assert norm(req[key])==norm(read(dest/(key+'.md'))),(dest.name,key,'public text/request mismatch')
    matches=[]
    for rd in vr.iterdir():
        if not (rd/'prompt.md').exists() or not (rd/'verification.json').exists():continue
        prompt=read(rd/'prompt.md')
        if 'Statement:' not in prompt or 'Proof:' not in prompt:continue
        st=norm(prompt.split('Statement:',1)[1].split('Proof:',1)[0])
        proof=norm(prompt.split('Proof:',1)[1].rsplit('Use AGENTS.md to verify the above proof for the statement.',1)[0])
        if st.startswith(norm(req['statement'])) and st[len(norm(req['statement'])):].strip() in ('','.') and proof==norm(req['proof']):matches.append(rd)
    assert len(matches)==1,(dest.name,[p.name for p in matches])
    rd=matches[0]
    if dest.name=='M45_actual_Bessel_symbols_and_reflected_bound':
        cp(rd/'primary_sources/SOURCE_ACCESS.md',dest/'native_SOURCE_ACCESS.md')
    if dest.name=='M46_actual_contrast_and_all_first_velocities':
        cp(rd/'primary_sources/source_binding.json',dest/'native_PRIMARY_SOURCE_BINDING.json')
    if dest.name=='M47_entire_curved_incident_actual_agreement':
        for name in ['statement_checks.jsonl','reference_checks.jsonl','failed_checks.jsonl','verification_reports.jsonl']:
            cp(rd/'memory_snapshot'/name,dest/'native_checks'/name)
    if dest.name=='M48_finite_order_realization_and_entire_space_countertests':
        for name in ['artifact_validation_v1.log','artifact_validation.log']:
            cp(rd/name,dest/('native_'+name+'.txt'))
    for src in sorted(rd.iterdir()):
        if src.is_file() and src.name in top_names:
            target='NATIVE_PROMPT.md' if src.name=='prompt.md' else 'verification.json' if src.name=='verification.json' else 'native_'+src.name
            cp(src,dest/target)
    for src in sorted(rd.rglob('*')):
        if not src.is_file():continue
        rel=src.relative_to(rd)
        if len(rel.parts)<2 or rel.parts[0] not in detail_prefixes.get(dest.name,[]):continue
        if any(x in rel.parts for x in ('downloads','primary_sources','__pycache__')):continue
        if src.name=='log.md' or src.suffix not in ('.md','.json','.jsonl','.mmd','.py','.sha256','.log'):continue
        alias={'replay':'r','dependency_audit':'d','kernel_transfer_audit':'k','audit_records':'a','v3_replay':'v','carrying_replay':'c','kernel_replay':'k','angular_audit':'a','physical_carrying_audit':'p','replay_remaining':'r','first_order_audit':'f','physical_audit':'p','seed_audit':'s','function_space_audit':'f'}[rel.parts[0]]
        erel=Path(alias)/Path(*rel.parts[1:])
        if src.suffix=='.log':erel=Path(str(erel)+'.txt')
        cp(src,dest/'native_details'/erel)
    private_log=rd/'log.md'
    banner=read(private_log)[:6000]
    session=re.search(r'session id:\s*([0-9a-f-]{36})',banner,re.I)
    assert session and 'gpt-6-astra' in banner and 'ultra' in banner
    verdict=json.loads(read(rd/'verification.json'))
    assert verdict==json.loads(read(responsefile))
    binding={'candidate':dest.name,'run_id':rd.name,'native_session_id':session.group(1),'model_banner':'gpt-6-astra','reasoning_effort_banner':'ultra','effective_backend':'UNVERIFIED','request_sha256':sha(dest/'request.json'),'native_prompt_sha256':sha(dest/'NATIVE_PROMPT.md'),'native_verdict_sha256':sha(dest/'verification.json'),'native_private_log_sha256':sha(private_log),'native_private_log_bytes':private_log.stat().st_size,'saved_response_equals_native_json':True,'exact_request_statement_proof_prompt_binding':True,'normalization':'CRLF/CR to LF and outer whitespace, plus native Statement protocol period','verdict':verdict['verdict'],'critical_errors':len(verdict['verification_report']['critical_errors']),'gaps':len(verdict['verification_report']['gaps']),'scope':'Complete exact submitted statement only; original Goal unresolved; not canonical promotion or final project nonauthor certification'}
    bp=dest/'NATIVE_RUN_BINDING.json'
    if bp.exists():assert json.loads(read(bp))==binding
    else:put(bp,binding)
    completed.append(binding)

states=[]
for stem in ['continuation_008','continuation_008_recovery']:
    sp=relay/f'.runtime/generation/logs/relay001/main/{stem}_status.json'
    if sp.exists():states.append(json.loads(read(sp)))
if states and states[-1].get('state')=='terminal':
    for src in sorted(native.rglob('*')):
        rel=src.relative_to(native)
        if not src.is_file() or any(x in rel.parts for x in ('downloads','candidates','__pycache__')):continue
        if src.suffix not in ('.md','.json','.mmd','.py','.sha256','.txt'):continue
        if src.suffix=='.txt' and rel.as_posix()!='sphere_probe_error.txt':continue
        cp(src,out/'research/native'/rel)
    baseline=json.loads(read(native/'FROZEN_BASELINE.json'))
    for rel,h in baseline['files'].items():assert sha(relay/'.runtime/generation'/rel)==h,rel
    checks={'prior_native_files':len(baseline['files']),'all_prior_match':True}
    recovery=native/'recovery_001/RECOVERY_FROZEN_BASELINE.json'
    if recovery.exists():
        rb=json.loads(read(recovery))
        for rel,h in rb['files'].items():assert sha(relay/'.runtime/generation'/rel)==h,rel
        checks['recovery_baseline_file_sha256']=sha(recovery)
        checks['recovery_entry_files_checked']=len(rb['files'])
        checks['all_recovery_entry_files_match']=True
    logs=[]
    for state in states:
        lp=relay/'.runtime/generation'/state['log']
        logs.append({'run':state,'private_log_sha256':sha(lp),'private_log_bytes':lp.stat().st_size})
    put(out/'runtime/NATIVE_LEAD_COMPLETION_BINDING.json',{'runs':logs,'freeze_checks':checks,'original_goal_completed':False})

# Selected local author stdout is copied through an immutable private source.
for source in sorted(out.rglob('*.log')):
    rel=source.relative_to(out)
    priv=relay/'.runtime/author_logs/continuation_008'/rel
    priv.parent.mkdir(parents=True,exist_ok=True)
    if priv.exists():assert priv.read_bytes()==source.read_bytes(),str(source)
    else:shutil.copyfile(source,priv)
    cp(priv,out/'raw_log_exports'/Path(str(rel)+'.txt'))
put(out/'runtime/COMPLETED_NATIVE_RUNS.json',completed)
put(out/'EXPORT_INVENTORY.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),'full_private_session_logs_exported':False,'full_private_session_memory_exported':False,'selected_structured_audit_evidence_exported':True,'literature_fulltext_exported':False,'own_selected_author_stdout_exported_as_exact_text':True,'files':inventory})
print(json.dumps({'complete_exports':[r['candidate'] for r in completed],'native_lead_states':[s['state'] for s in states],'exported_files':len(inventory)}))
