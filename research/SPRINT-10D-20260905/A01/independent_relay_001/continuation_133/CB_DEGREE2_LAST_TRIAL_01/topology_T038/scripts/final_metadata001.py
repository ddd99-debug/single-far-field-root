from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

base=Path(__file__).resolve().parents[1]
def sha(p):return sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def new(name,obj):
    with (base/name).open('x',encoding='utf-8',newline='\n') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
now=datetime.now(timezone.utc).isoformat()
expected={'R1':'6603b989bec1e139267656fa7f7bf2e428a20f13e107e9c0e31e9e4e55288453','R2':'10c920406ca356b99112903ab17a1e690057eb000a0cfb1a23cf141cbe2e3a2a'}
reviews=[]
for role in ['R1','R2']:
    d=base/'reviewers'/role
    s=d/'scope_repair001'
    assert sha(s/'REPORT.md')==expected[role]
    assert (s/'BINDING.json').is_file()
    closure=base/'runtime'/('CLOSE_'+role+'_SCOPE_RETURN.json')
    ret=read(closure);ps=ret.get('result',ret.get('return',ret))['previous_status']
    assert isinstance(ps,dict) and 'completed' in ps
    files=[]
    for p in sorted(d.rglob('*')):
        if p.is_file():files.append({'path':p.relative_to(base).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
    reviews.append({'role':role,'context_is_new_nonauthor_of_this_stage':True,'scope_repair_uses_same_context':True,'initial_packet':'review_packet001','final_packet':'review_packet002','initial_report':(d/'INITIAL_REPORT.md').relative_to(base).as_posix(),'scope_report':(s/'REPORT.md').relative_to(base).as_posix(),'scope_report_sha256':expected[role],'initial_verdict_not_inherited':True,'whole_chain_read_scope':'see immutable read/exposure records; lead read both reports fully','scope_repair_supports_declared_theorem':True,'first_unsupported_arrow':'NONE','reviewer_author_repair':False,'peer_verdict_exposure_before_report':False,'completed_observed':True,'final_close_return':closure.relative_to(base).as_posix(),'bound_files':files})
new('REVIEW_BINDING.json',{'at':now,'basis':'Lead whole-proof and full-report adjudication, not automated acceptance by hashes','packet002_checksums_sha256':'3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1','packet002_statement_sha256':'ed80084818cde5ce0ae68874a3c72cf4f8d8a60196d4a3c4d8891ab20bc26e6b','packet002_proof_sha256':'68fa453773d7a9af0af20bfcbeee56f91ef87d78a99f8012fa4b7aa315549bdc','reviews':reviews,'service':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED'})
registry=read(base/'ROLE_REGISTRY_001.json')
registry['at']=now
for r in registry['roles']:
    role=r['role']
    final='runtime/CLOSE_'+role+('_SCOPE' if role.startswith('R') else '')+'_RETURN.json'
    ret=read(base/final);ps=ret.get('result',ret.get('return',ret))['previous_status']
    assert isinstance(ps,dict) and 'completed' in ps
    r['state']='COMPLETED_AND_NORMALLY_CLOSED'
    r['initial_close_return']='runtime/CLOSE_'+role+'_RETURN.json'
    r['final_close_return']=final
    r['close_return']=final
    r['supported_resumes_for_scope_repair']=1 if role.startswith('R') else 0
registry.update({'owned_pending_requests':0,'review_scope_repair_resumes':2,'actual_normal_close_calls':7,'current_open_owned_children':0,'new_children_total':5,'maximum_observed_owned_peak_including_lead':4,'goal_control_observation':'ROOT-reported paused; not independently queried/changed by lead'})
new('ROLE_REGISTRY.json',registry)
requests=[]
counts={'spawn_agent':0,'send_input':0,'resume_agent':0}
for p in sorted((base/'prompt_lineage').glob('*.json')):
    if not p.name.lower().endswith('_args.json'):continue
    rec=read(p);args=rec.get('args',rec)
    if 'RESUME_ARGS' in p.name:tool='resume_agent'
    elif 'model' in args:tool='spawn_agent'
    elif 'target' in args and 'message' in args:tool='send_input'
    else:raise AssertionError(('unclassified request',p.name))
    counts[tool]+=1
    if tool=='spawn_agent':
        assert args['model']=='gpt-6-astra' and args['reasoning_effort']=='ultra' and args['fork_context'] is False
    result_name=p.name.replace('_ARGS.json','_RETURN.json').replace('_args.json','_return.json')
    result=p.parent/result_name
    assert result.is_file(),result
    requests.append({'tool':tool,'args_path':p.relative_to(base).as_posix(),'args_sha256':sha(p),'return_path':result.relative_to(base).as_posix(),'return_sha256':sha(result),'model_requested':'gpt-6-astra','effort_requested':'ultra','scope':'explicit original role setting; no override supported on resume/send','actual_backend':'UNKNOWN'})
assert counts=={'spawn_agent':5,'send_input':15,'resume_agent':2},counts
new('REQUEST_RECORD.json',{'at':now,'visible_native_request_counts':counts,'new_contexts':5,'roles_not_backend_requests':True,'requests':requests,'native_lifecycle_records_directory':'runtime','verification_service':{'issued':0,'returned':0,'pending':0,'status':'NOT_SUBMITTED'},'memory':'NOT_INITIALIZED','global_backend_queue':'UNKNOWN','legacy34478':'UNKNOWN_UNTOUCHED'})
taskmap={'A':{'assignment':'all-root exact linear response','carrying':'review_packet002/packet001/modules/A003_RIGOROUS_LINEAR_ALL_ROOT.md','other_work':'authors/A; author-only except included packet material'},'B':{'assignment':'complete quadratic source return and competing full response audit','carrying':'review_packet002/packet001/modules/B002_COMPLETE_QUADRATIC_K.md','other_work':'B003 alternative remains author-only'},'C':{'assignment':'current-wall fixed-output gain and complete cubic/quartic payment','carrying':['review_packet002/packet001/modules/C001_FIXED_OUTPUT_GREEN_GAIN.md','review_packet002/packet001/modules/C002_COMPLETE_CUBIC_QUARTIC_GAIN.md']},'M':{'assignment':'fixed-input identification, physical assembly, scope repair and adjudication','carrying':['review_packet002/PROOF.md','review_packet002/STATEMENT.md'],'preserved_error':'initial FAMILY_FREEZE selected a different n; complete correction in INPUT_BINDING_CORRECTION_001 and immutable pre_binding_correction001'},'R1':{'assignment':'independent whole-chain initial and revised-scope reconstruction','reports':['reviewers/R1/INITIAL_REPORT.md','reviewers/R1/scope_repair001/REPORT.md']},'R2':{'assignment':'independent whole-chain initial and revised-scope reconstruction','reports':['reviewers/R2/INITIAL_REPORT.md','reviewers/R2/scope_repair001/REPORT.md']}}
new('TASK_TO_RESULT.json',{'at':now,'tasks':taskmap,'dispatch_and_revision_inventory':'REQUEST_RECORD.json','raw_visible_lineage':'prompt_lineage','actual_wait_close_returns':'runtime','no_hidden_transcripts_exported':True})
arrow='For a hypothetical distinct lawful whole-CB same-data pair, derive a contradiction from the actual complete fixed-original-plane Cauchy/source data across every relevant true-fluid component, without a restricted-family or topology-destroying reduction.'
decision={'logical_stage':'CB-DEGREE2-LAST-TRIAL-01','problem_id':'c018_topology/T038','mathematical_baseline':'9d314eaa2a617f41d75278fb2b4f30fbf5445e2f','family_freeze_sha256':'500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009','family_freeze_status':'PRESERVED_INITIAL_WRONG_TASK_INSTANCE_NOT_OVERWRITTEN','requested_old_family_identification_sha256':'fa41eef7ca212abae055f0dc35e3eceeb670cf90c7bdb31c6302bd10e1eb1acd','requested_old_instance_proof_sha256':'5eba216fcaf9843111b7c3706041216caf86eff0587300c1200a09972ea94a19','task_binding_correction':'Initial n_new differed from already specified n_old. Packet002 independently reviewed uniform estimates at n_old; no old radius/degree changed. Initial error and packet001 theorem remain preserved.','time_window':{'T0':'2026-10-10T12:52:22Z','safe_close_target':'2026-10-10T15:00:22Z','hard_end':'2026-10-10T15:52:22Z','no_reset':True},'math_status':'INFEASIBLE','math_status_scope':'original old instance n=ceil(A0/pi)+1, separately reviewed packet002','terminal_verdict':'CHECKPOINT','pi1_preserved':True,'pi2_exact_proved':False,'pi2_exact_proved_definition':'feasibility, not an exclusion','pi2_infeasibility_proved':True,'all_Z1_covered_if_exclusion':True,'geometry_unchanged':True,'geometry_unchanged_scope':'final theorem uses precisely the prior old instance; initial wrong binding not retrospectively erased','full_pde_and_incidence_preserved':True,'review1_complete_and_supports':True,'review2_complete_and_supports':True,'review_support_scope':'packet002 old-family exclusion, not feasibility or general CB/SC','fixed_family_first_unproved_arrow':'NONE identified in final independent reconstructions','first_unproved_arrow':arrow,'decision':'SWITCH_TO_UNIQUENESS','auto_dispatch':False,'cb_status':'UNRESOLVED','sc_status':'UNRESOLVED','service_status':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED','accepted_by_root_canonical':False}
new('DECISION.json',decision)
new('STATE_DELTA.json',{'at':now,'problem_id':'c018_topology/T038','terminal_verdict':'CHECKPOINT','old_pi1_preserved':True,'new_result':'all original old-family Z1 roots have Re H2<=-50/a^3; Z2 empty','new_pi2_feasible_state':False,'full_matching_or_near_root':False,'geometry_range_expanded':False,'task_binding_error_preserved_and_separately_repaired':True,'correctness':'two independent native whole-chain reviews of packet002 plus lead adjudication; no service/formal verdict','targeted_novelty':'signed all-root separation beyond read T037/A008; repair itself is corrected coverage, not new response mechanism','world_corpus_novelty':'UNKNOWN','decision':'SWITCH_TO_UNIQUENESS','first_unproved_arrow':arrow,'cb_status':'UNRESOLVED','sc_status':'UNRESOLVED','goal_changed':False,'canonical_changed':False,'git_changed':False,'auto_dispatch':False,'owned_pending_requests':0})
print(json.dumps({'created':['REVIEW_BINDING.json','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.json','DECISION.json','STATE_DELTA.json'],'visible_native_counts':counts,'roles_closed':5,'requested_old_family':'INFEASIBLE','decision':'SWITCH_TO_UNIQUENESS'},indent=2))
