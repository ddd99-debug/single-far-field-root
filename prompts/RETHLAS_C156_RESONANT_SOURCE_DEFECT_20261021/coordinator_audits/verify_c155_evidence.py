"""Recheck exactly 43 already fetched immutable C155 objects, offline.

Usage: python verify_c155_evidence.py [directory-containing-records-and-files]
Writes EVIDENCE_BINDINGS.json. This is a bounded byte/record audit, not a new
native mathematical verdict, a complete archive audit or backend attestation.
"""
from pathlib import Path
from datetime import datetime
import difflib
import hashlib
import json
import posixpath
import re
import sys

P = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
REPO = 'ddd99-debug/single-far-field-root'
MATH = '4f5904bbf2b6b9560318c792d22aa3e862c2aa7a'
TERMINAL = '75ab0698ed08649028871ff52dc631122a967397'
RUN = '20261020T210505Z_7bec539f6614'
OLD_RUN = '20261020T205751Z_0013affa6dd8'

def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def js(name): return json.loads((P/name).read_bytes())

checks = []
def check(name, ok, detail=None):
    checks.append(dict(check=name, passed=bool(ok), detail=detail))
    if not ok:
        raise AssertionError((name, detail))

md = set('proof index final_result first_unproved followthrough resonance_notes research statement dependencies repair native_report cross_chord adjoint_test joint_focus angular_parked dual_attempts scaling_test original_proof operational_correction actual_prompt closeout_correction'.split())
ext = {x: '.md' for x in md}
ext['proof_diff'] = '.patch'
objects = []
raw = {}
fetch_files = ('initial_sources.json', 'followup_sources.json', 'detail_sources.json')
for filename, expected_count in zip(fetch_files, (4,18,21)):
    records = js(filename)
    check('fetch_record_count_'+filename, len(records)==expected_count)
    for row in records:
        check('fetch_fulfilled', row['status']=='fulfilled')
        x = row['value']; inp=x['input']; result=x['result']; label=inp['label']
        sc=result['structuredContent']
        check('successful_utf8_'+label, not result.get('isError', False) and sc['encoding']=='utf-8')
        b=sc['content'].encode('utf-8'); raw[label]=b
        check('api_blob_'+label, blob(b)==sc['sha'])
        check('materialized_bytes_'+label, (P/(label+ext.get(label,'.json'))).read_bytes()==b)
        objects.append(dict(label=label, commit=inp['ref'], path=inp['path'], url=f"https://github.com/{REPO}/blob/{inp['ref']}/{inp['path']}", bytes=len(b), sha256=sha(b), git_blob_sha1=blob(b), api_git_blob_sha1=sc['sha'], fetch_record_file=filename))
check('43_unique_objects', len(objects)==43 and len({(x['commit'],x['path']) for x in objects})==43)
check('37_math_6_terminal', sum(x['commit']==MATH for x in objects)==37 and sum(x['commit']==TERMINAL for x in objects)==6)

index_obj=next(x for x in objects if x['label']=='index')
index={}
for m in re.finditer(r'^- \[(.*?)\]\((.*?)\) — (\d+) bytes; SHA-256 `([0-9a-f]{64})`',raw['index'].decode(),re.M):
    label,url,length,checksum=m.groups()
    if url.startswith(f'https://github.com/{REPO}/blob/'):
        commit,path=url.split('/blob/',1)[1].split('/',1)
    elif not url.startswith('http'):
        commit=TERMINAL
        path=posixpath.normpath(posixpath.join(posixpath.dirname(index_obj['path']),url))
    else:
        continue
    check('index_unique_path', (commit,path) not in index)
    index[(commit,path)]=(int(length),checksum)
for x in objects:
    if x['label']=='index':
        x['index_match']='Not applicable: index does not self-hash'
        continue
    pair=index.get((x['commit'],x['path']))
    check('index_'+x['label'], pair==(x['bytes'],x['sha256']),pair)
    x['index_match']=True

old=js('prior_readback.json'); op=js('operational.json')
check('historical_349_paths', len(old['files'])==349 and old['head']==MATH and old['remote_all_bytes_equal'] is True)
check('historical_all_exact', all(x['exact'] is True for x in old['files']))
check('readback_receipt_hash', sha(raw['prior_readback'])==op['math_readback_sha256'])
oldmap={x['remote_path']:x for x in old['files']}
check('349_unique_historical_paths', len(oldmap)==349)
for x in objects:
    if x['commit']!=MATH: continue
    y=oldmap.get(x['path'])
    check('historical_readback_'+x['label'], y is not None and y['remote_commit']==MATH and all(y[k]==x[k] for k in ('bytes','sha256','git_blob_sha1')))

acc=js('acceptance.json'); req=js('request.json'); native=js('native.json')
wrong=js('wrong.json'); wacc=js('wrong_acceptance.json')
check('actual_correct', native['verdict']=='correct' and not native['verification_report']['critical_errors'] and not native['verification_report']['gaps'])
check('actual_wrong_retained', wrong['verdict']=='wrong' and len(wrong['verification_report']['critical_errors'])==1 and len(wrong['verification_report']['gaps'])==1)
check('request_fields', set(req)=={'statement','proof'})
for key,label in [('statement','statement'),('complete_proof','proof'),('request','request'),('actual_return','native')]:
    check('acceptance_binding_'+key, acc[key]['bytes']==len(raw[label]) and acc[key]['sha256']==sha(raw[label]))
for key,label in [('complete_proof','original_proof'),('actual_return','wrong')]:
    check('wrong_acceptance_binding_'+key, wacc[key]['bytes']==len(raw[label]) and wacc[key]['sha256']==sha(raw[label]))
check('distinct_verdict_scopes', wacc['native_run_id']==OLD_RUN and wacc['verdict']=='wrong' and wacc['evidence_level']=='NATIVE_REJECTION' and acc['verdict']=='correct' and acc['evidence_level']=='RETHLAS_VERIFIED_NONFORMAL')
for field in ('statement','proof'):
    check('decoded_request_bytes_'+field, req[field].encode()==raw[field])
check('response_CRLF_only', raw['response']==raw['native']+b'\r\n' and js('response.json')==native)
ret=js('return_binding.json'); pb=js('prompt_binding.json'); start=js('native_start.json')
reportbind=js('native_report_binding.json')
for x,label in [(acc,'acceptance'),(ret,'return'),(pb,'prompt'),(start,'start'),(reportbind,'report'),(op,'operational')]:
    check('native_run_'+label, x['native_run_id']==RUN)
check('return_request_hash', ret['request_sha256']==sha(raw['request'])==start['request_sha256'])
check('return_native_hash', ret['native_verification_sha256']==sha(raw['native']))
check('actual_native_not_HTTP', ret['actual_native_return'] is True and ret['HTTP_used'] is False and ret['semantic_match'] is True)
expected=(f'Run_id: {RUN}. Statement: '+req['statement']+'. Proof:\n'+req['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode()
actual=raw['actual_prompt']; norm=actual.replace(b'\r\n',b'\n')
check('expected_prompt_exact_binding', len(expected)==pb['expected_stdin_utf8_bytes'] and sha(expected)==pb['expected_stdin_utf8_sha256'])
check('actual_prompt_exact_binding', len(actual)==pb['saved_actual_prompt_bytes'] and sha(actual)==pb['saved_actual_prompt_sha256'])
check('prompt_exact_CRLF_conversion', expected!=actual and expected.replace(b'\n',b'\r\n')==actual and expected==norm)
check('prompt_2421_newlines', len(actual)-len(expected)==2421 and actual.count(b'\r\n')==2421 and actual.count(b'\r')==2421)
check('prompt_flags_accurate', pb['raw_byte_equal'] is False and pb['normalized_equal'] is True)
check('implementation_hash_records', pb['native_builder_implementation_sha256']==start['implementation_sha256'])

repair=js('repair_binding.json')
check('one_repair_preserves_rejection', repair['concentrated_repair_number']==1 and repair['old_run']==OLD_RUN and repair['rejection_preserved'] is True)
for field,label in [('old_return_sha256','wrong'),('old_proof_sha256','original_proof'),('new_proof_sha256','proof'),('new_statement_sha256','statement')]:
    check('repair_'+field, repair[field]==sha(raw[label]))
check('old_statement_record_binding', repair['old_statement_sha256']==wacc['statement']['sha256'])
patch=''.join(difflib.unified_diff(raw['original_proof'].decode().splitlines(keepends=True),raw['proof'].decode().splitlines(keepends=True),fromfile='review_001/PROOF.md',tofile='review_002/PROOF.md')).encode()
check('exact_original_to_revision_diff', patch==raw['proof_diff'])

manifest=js('frozen_manifest.json'); fm={x['path']:x for x in manifest['files']}
check('14_frozen_manifest_entries', len(fm)==14 and manifest['model_dispatched'] is False)
frozen_pairs=[('STATEMENT.md','statement'),('PROOF.md','proof'),('DEPENDENCIES.md','dependencies'),('NATIVE_REQUEST.json','request'),('PROOF_DIFF.patch','proof_diff'),('REPAIR.md','repair'),('REPAIR_BINDING.json','repair_binding')]
for path,label in frozen_pairs:
    check('frozen_manifest_'+label, fm[path]['bytes']==len(raw[label]) and fm[path]['sha256']==sha(raw[label]))
check('author_request_record_binding', start['author_request_sha256']==fm['REQUEST.json']['sha256'])
check('accepted_scope_same_as_terminal', acc['accepted_if_correct']==op['accepted_scope'] and acc['not_accepted']==op['not_accepted'])
check('four_frozen_scopes', len(acc['accepted_if_correct'])==4)
check('formal_none', acc['HORIZON_LEAN_VERIFIED'] is False and op['formalization']=='NONE')
check('acceptance_hash_terminal', sha(raw['acceptance'])==op['acceptance_sha256'])
bm={x['packet_path']:x for x in reportbind['records']}
check('16_native_report_binding_entries', len(bm)==16)
bn=bm['native_report/verification.json']
check('native_report_return_copy', bn['bytes']==len(raw['native']) and bn['sha256']==sha(raw['native']) and bn['copy_byte_equal'] is True)
check('namespace_run_match', reportbind['actual_namespace'].endswith('memory\\'+RUN))

cap=js('final_capability.json'); role=js('role_audit.json'); cb=js('capability_binding.json')
def config_vector(argv):
    return [(x,argv[i+1]) for i,x in enumerate(argv[:-1]) if x in ('--config','-c','--disable')]
check('probe_uses_whole_vector', config_vector(cap['final_native_argv'])==config_vector(cap['read_only_probe_argv']) and cap['same_complete_config_vector'] is True)
check('controlled_features', cap['features']=={'multi_agent':False,'multi_agent_v2':False} and cap['agents_enabled'] is False)
check('configured_model_effort_tier', cap['model']=='gpt-6-astra' and cap['effort']=='ultra' and cap['service_tier']=='priority')
check('activation_local_MCP', all('continuation_155/activations/20261020T201109Z/native/verification' in s for s in cap['mcp_args']) and 'continuation_155/activations/20261020T201109Z/native/verification' in cap['mcp_cwd'])
check('no_probe_model_or_shared_config', cap['model_requests_in_probe']==0 and cap['shared_config_changed'] is False)
check('no_bypass_flag_or_permission_override', cap['removed_native_builder_bypass_flag'] is True and cap['permission_override_added'] is False and not any('bypass' in s or 'dangerously' in s for s in cap['final_native_argv']) and cb['permission_override_added'] is False and cb['shared_implementation_changed'] is False)
check('recorded_sequential_roles_terminal', role['roles_were_sequential']=='root+author, then root+fresh verifier 001, then root+fresh verifier 002' and role['native_inflight']==0 and role['all_owned_model_processes_terminal'] is True)
check('start_local_role_bound', start['actual_role_upper_bound_in_this_stage']==2 and start['recursive_delegation_disabled_per_invocation'] is True)
check('backend_hidden_unknown', cap['backend_attestation']=='UNKNOWN' and role['provider_internal_requests_and_attestation']=='UNKNOWN' and reportbind['provider_model_attestation']=='UNKNOWN')

wd=js('watchdog_closed.json'); ar=js('archiver_closed.json')
check('normal_watchdog_receipt', wd==op['watchdog_closed_receipt'] and wd['all_registered_roles_terminal'] is True)
check('normal_archiver_receipt', ar==op['deadline_archiver_closed_receipt'] and ar['model_calls']==0)
procs=op['owned_native_processes']+op['owned_nonmodel_controls']+[op['readonly_client']]
check('9_creation_bound_processes_absent', len(procs)==9 and len({x['pid'] for x in procs})==9 and all(x['status']=='NOT_PRESENT' and x['expected_creation_time_100ns']>0 for x in procs))
procmap={x['pid']:x for x in procs}
check('role_exit_identity_matches_terminal', len(role['observations'])==6 and all(x['status']=='NOT_PRESENT' and procmap[x['pid']]['expected_creation_time_100ns']==x['expected_creation_time_100ns'] for x in role['observations']))
check('terminal_all_exited_no_inflight', op['all_registered_owned_processes_exited'] is True and op['native_verifications_inflight']==0)
goal=op['old_goal_readonly']
check('readonly_paused_goal', goal['status']=='paused' and goal['mutation_requested'] is False and op['old_goal_mutated'] is False)
check('no_other_project_or_next_round', op['shared_services_or_other_projects_stopped'] is False and op['no_next_round'] is True and op['new_model_requests_during_closeout']==0)
dt=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
timeline=[goal['at'],wacc['at'],repair['at'],manifest['at'],start['at'],cap['at'],ret['at'],pb['at'],acc['at'],role['at'],old['at'],wd['at'],ar['at'],op['at']]
check('ordered_recorded_timeline', all(dt(a)<=dt(b) for a,b in zip(timeline,timeline[1:])))
check('old_goal_is_historical_not_live', dt(goal['at'])<dt(start['at']))

out=dict(scope='Exactly 43 previously fetched immutable C155 objects; no new GitHub/native calls, no full archive or full implementation audit',object_count=43,total_bytes=sum(x['bytes'] for x in objects),math_objects=37,terminal_objects=6,index_matches=42,index_total_entries=len(index),index_self_hash='Not applicable; API blob and original local bytes checked',historical_math_readback=dict(recorded_paths=349,actual_objects_rechecked=37,other_paths_not_downloaded_here=312,all_recorded_rows_exact=True),all_checks_passed=True,check_count=len(checks),objects=objects,checks=checks,prompt_binding=dict(request_statement_raw_equal=True,request_proof_raw_equal=True,expected_prompt_bytes=len(expected),actual_prompt_bytes=len(actual),CRLF_conversions=2421,actual_normalized_equals_reconstructed_wrapper=True,raw_prompt_equal=False),repair=dict(original_verdict='wrong',final_verdict='correct',rejection_preserved=True,exact_original_to_revision_diff=True,old_statement_and_request_not_downloaded=True),frozen_manifest=dict(registered_entries=14,direct_path_objects_rechecked=7),native_report=dict(registered_entries=16,content_hash_rechecked_from_return=1,other_native_check_logs_not_downloaded=True,full_private_transcript_exported=False),native_verdict='correct',native_review_scope='Four frozen statements only; remaining W/DC, general CB and Xi extension excluded',execution=dict(final_config_vector_rechecked=True,configured_service_tier='priority',agents_enabled=False,activation_local_mcp=True,no_permission_expansion_in_recorded_argv=True,provider_attestation='UNKNOWN',provider_hidden_peak='UNKNOWN',recorded_stages='root+author, then root+fresh verifier 001, then root+fresh verifier 002',recorded_review_stage_role_bound=2,normal_closed_receipts_present=True,owned_unique_process_ids_absent=9,old_goal_readonly=goal['at'],old_goal_status=goal['status'],approval_policy_blocks_documented=True,complete_blocked_call_trace_not_reviewed=True),timeline=timeline)
(P/'EVIDENCE_BINDINGS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('objects','checks','timeline')},ensure_ascii=False,indent=2))
