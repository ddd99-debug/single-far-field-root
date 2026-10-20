"""Recheck the 27 already fetched C154 records without network/model calls.

Usage: python verify_c154_evidence.py [directory-containing-records-and-files]
Writes EVIDENCE_BINDINGS.json in that directory. This is a bounded object and
record audit, not a complete archive, implementation or native-math review.
"""
from pathlib import Path
from datetime import datetime
import hashlib
import json
import posixpath
import re
import sys

P = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
REPO = 'ddd99-debug/single-far-field-root'
MATH = 'f1f1a023014b1b9318a0a351afb61b9e78dc48f4'
TERMINAL = '246540bd7b3d800248c9e97449c3616274c6b132'
RUN = '20261020T185403Z_6789cbde21fc'
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def js(name): return json.loads((P/name).read_bytes())
checks = []
def check(name, ok, detail=None):
    checks.append(dict(check=name,passed=bool(ok),detail=detail))
    if not ok: raise AssertionError((name,detail))

ext = dict(result='.md',proof='.md',index='.md',multipole='.md',
    post_contact='.md',diagnostics='.md',statement='.md',dependencies='.md',
    actual_prompt='.md',native_checks='.jsonl')
objects=[]; raw={}
for filename in ('initial_sources.json','followup_sources.json','evidence_sources.json'):
    for row in js(filename):
        check('fetch_fulfilled',row['status']=='fulfilled')
        x=row['value']; inp=x['input']; result=x['result']; label=inp['label']
        sc=result['structuredContent']
        check('successful_utf8_'+label,not result.get('isError',False) and sc['encoding']=='utf-8')
        b=sc['content'].encode('utf-8'); raw[label]=b
        check('api_blob_'+label,blob(b)==sc['sha'])
        check('materialized_bytes_'+label,(P/(label+ext.get(label,'.json'))).read_bytes()==b)
        objects.append(dict(label=label,commit=inp['ref'],path=inp['path'],url=f"https://github.com/{REPO}/blob/{inp['ref']}/{inp['path']}",bytes=len(b),sha256=sha(b),git_blob_sha1=blob(b),api_git_blob_sha1=sc['sha'],fetch_record_file=filename))
check('27_unique_objects',len(objects)==27 and len({(x['commit'],x['path']) for x in objects})==27)
check('22_math_5_terminal',sum(x['commit']==MATH for x in objects)==22 and sum(x['commit']==TERMINAL for x in objects)==5)

index_obj=next(x for x in objects if x['label']=='index')
index={}
for m in re.finditer(r'^- \[(.*?)\]\((.*?)\) — (\d+) bytes; SHA-256 `([0-9a-f]{64})`',raw['index'].decode(),re.M):
    label,url,length,checksum=m.groups()
    if url.startswith(f'https://github.com/{REPO}/blob/'):
        commit,path=url.split('/blob/',1)[1].split('/',1)
    elif not url.startswith('http'):
        commit=TERMINAL; path=posixpath.normpath(posixpath.join(posixpath.dirname(index_obj['path']),url))
    else: continue
    index[(commit,path)]=(int(length),checksum)
for x in objects:
    if x['label']=='index': x['index_match']='Not applicable: index does not self-hash';continue
    pair=index.get((x['commit'],x['path']))
    check('index_'+x['label'],pair==(x['bytes'],x['sha256']),pair)
    x['index_match']=True

old=js('prior_readback.json');op=js('operational.json')
check('historical_211_paths',len(old['files'])==211 and old['head']==MATH and old['remote_all_bytes_equal'] is True)
check('historical_all_exact',all(x['exact'] is True for x in old['files']))
check('readback_receipt_hash',sha(raw['prior_readback'])==op['math_readback_sha256'])
oldmap={x['remote_path']:x for x in old['files']}
for x in objects:
    if x['commit']!=MATH:continue
    y=oldmap.get(x['path'])
    check('historical_readback_'+x['label'],y is not None and y['remote_commit']==MATH and all(y[k]==x[k] for k in ('bytes','sha256','git_blob_sha1')))

acc=js('acceptance.json');req=js('request.json');native=js('native.json')
check('actual_correct',native['verdict']=='correct' and not native['verification_report']['critical_errors'] and not native['verification_report']['gaps'])
check('request_fields',set(req)=={'statement','proof'})
for key,label in [('statement','statement'),('complete_proof','proof'),('request','request'),('actual_return','native')]:
    check('acceptance_binding_'+key,acc[key]['bytes']==len(raw[label]) and acc[key]['sha256']==sha(raw[label]))
for field in ('statement','proof'):
    check('decoded_request_bytes_'+field,req[field].encode()==raw[field])
check('response_CRLF_only',raw['response']==raw['native']+b'\r\n' and js('response.json')==native)
ret=js('return_binding.json');pb=js('prompt_binding.json')
for x,label in [(acc,'acceptance'),(ret,'return'),(pb,'prompt'),(js('native_start.json'),'start'),(js('native_binding.json'),'report'),(op,'operational')]:
    check('native_run_'+label,x['native_run_id']==RUN)
check('return_request_hash',ret['request_sha256']==sha(raw['request']))
check('return_native_hash',ret['native_verification_sha256']==sha(raw['native']))
check('actual_native_not_HTTP',ret['actual_native_return'] is True and ret['HTTP_used'] is False and ret['semantic_match'] is True)
expected=(f'Run_id: {RUN}. Statement: '+req['statement']+'. Proof:\n'+req['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode()
actual=raw['actual_prompt'];norm=actual.replace(b'\r\n',b'\n')
check('expected_prompt_exact_binding',len(expected)==pb['expected_stdin_utf8_bytes'] and sha(expected)==pb['expected_stdin_utf8_sha256'])
check('actual_prompt_exact_binding',len(actual)==pb['saved_actual_prompt_bytes'] and sha(actual)==pb['saved_actual_prompt_sha256'])
check('prompt_exact_CRLF_conversion',expected!=actual and expected.replace(b'\n',b'\r\n')==actual and expected==norm)
check('prompt_1242_newlines',len(actual)-len(expected)==1242 and actual.count(b'\r\n')==1242 and actual.count(b'\r')==1242)
check('prompt_flags_accurate',pb['raw_byte_equal'] is False and pb['normalized_equal'] is True)

manifest=js('frozen_manifest.json');fm={x['path']:x for x in manifest['files']}
for path,label in [('STATEMENT.md','statement'),('PROOF.md','proof'),('DEPENDENCIES.md','dependencies'),('DEPENDENCY_BINDINGS.json','dependency_bindings'),('NATIVE_REQUEST.json','request')]:
    check('frozen_manifest_'+label,fm[path]['bytes']==len(raw[label]) and fm[path]['sha256']==sha(raw[label]))
db=js('dependency_bindings.json')
check('dependency_boundary',db['carrying_bodies_fully_embedded_in_proof'] is True and db['unproved_L_W_A154_excluded'] is True and db['old_acceptance_not_inherited'] is True)
check('accepted_scope_same_as_terminal',acc['accepted_if_correct']==op['accepted_scope'] and acc['not_accepted']==op['not_accepted'])
check('formal_none',acc['HORIZON_LEAN_VERIFIED'] is False and op['formalization']=='NONE')
check('acceptance_hash_terminal',sha(raw['acceptance'])==op['acceptance_sha256'])
bind=js('native_binding.json');bm={x['packet_path']:x for x in bind['records']}
for path,label in [('native_report/statement_checks.jsonl','native_checks'),('native_report/verification.json','native')]:
    check('native_report_'+label,bm[path]['bytes']==len(raw[label]) and bm[path]['sha256']==sha(raw[label]) and bm[path]['copy_byte_equal'] is True)
check('namespace_run_match',bind['actual_namespace'].endswith('memory\\'+RUN))
nr=[json.loads(x) for x in raw['native_checks'].decode().splitlines() if x.strip()]
check('20_native_checked_records',len(nr)==20 and all(x['record']['status']=='checked' and not x['record']['critical_errors'] and not x['record']['gaps'] for x in nr))

av=js('native_argv.json');cap=js('final_capability.json');role=js('role_audit.json')
check('final_argv_binding',av['final_argv']==cap['final_native_argv'])
def config_vector(argv):
    return [(x,argv[i+1]) for i,x in enumerate(argv[:-1]) if x in ('--config','-c','--disable')]
check('probe_uses_whole_vector',config_vector(av['final_argv'])==config_vector(cap['read_only_probe_argv']) and cap['same_complete_config_vector'] is True)
check('controlled_features',cap['features']=={'multi_agent':False,'multi_agent_v2':False} and cap['agents_enabled'] is False)
check('configured_model_effort_tier',cap['model']=='gpt-6-astra' and cap['effort']=='ultra' and cap['service_tier']=='priority')
check('activation_local_MCP',all('continuation_154/activations/20261020T180002Z/native/verification' in s for s in cap['mcp_args']) and 'continuation_154/activations/20261020T180002Z/native/verification' in cap['mcp_cwd'])
check('no_probe_model_or_shared_config',cap['model_requests_in_probe']==0 and cap['shared_config_changed'] is False)
check('role_record_two_no_overlap',role['concurrent_model_roles_including_outer_coordinator']==2 and role['author_and_verifier_overlap'] is False and role['native_verifications_inflight']==0)
check('backend_hidden_unknown',cap['backend_attestation']=='UNKNOWN' and role['provider_internal_hidden_request_peak']=='UNKNOWN' and role['provider_attestation']=='UNKNOWN' and bind['provider_model_attestation']=='UNKNOWN')

wd=js('watchdog_closed.json');ar=js('archiver_closed.json')
check('normal_watchdog_receipt',wd==op['watchdog_closed_receipt'] and wd['all_registered_roles_terminal'] is True)
check('normal_archiver_receipt',ar==op['deadline_archiver_closed_receipt'] and ar['model_calls']==0)
procs=op['owned_native_processes']+op['owned_nonmodel_controls']+[op['readonly_client']]
check('8_creation_bound_processes_absent',len(procs)==8 and len({x['pid'] for x in procs})==8 and all(x['status']=='NOT_PRESENT' and x['expected_creation_time_100ns']>0 for x in procs))
check('terminal_all_exited_no_inflight',op['all_registered_owned_processes_exited'] is True and op['native_verifications_inflight']==0)
goal=op['old_goal_readonly']
check('readonly_paused_goal',goal['status']=='paused' and goal['mutation_requested'] is False and op['old_goal_mutated'] is False)
check('no_other_project_or_next_round',op['shared_services_or_other_projects_stopped'] is False and op['no_next_round'] is True and op['new_model_requests_during_closeout']==0)
dt=lambda s:datetime.fromisoformat(s.replace('Z','+00:00'))
timeline=[manifest['at'],js('native_start.json')['at'],nr[0]['timestamp_utc'],nr[-1]['timestamp_utc'],ret['at'],acc['at'],goal['at'],old['at'],wd['at'],ar['at'],op['at']]
check('ordered_recorded_timeline',all(dt(a)<=dt(b) for a,b in zip(timeline,timeline[1:])))

out=dict(scope='Exactly 27 previously fetched immutable C154 objects; no new GitHub/native calls, no full archive or full implementation audit',object_count=27,total_bytes=sum(x['bytes'] for x in objects),math_objects=22,terminal_objects=5,index_matches=26,index_self_hash='Not applicable; API blob and original local bytes checked',historical_math_readback=dict(recorded_paths=211,actual_objects_rechecked=22,other_paths_not_downloaded_here=189,all_recorded_rows_exact=True),all_checks_passed=True,check_count=len(checks),objects=objects,checks=checks,prompt_binding=dict(request_statement_raw_equal=True,request_proof_raw_equal=True,expected_prompt_bytes=len(expected),actual_prompt_bytes=len(actual),CRLF_conversions=1242,actual_normalized_equals_reconstructed_wrapper=True,raw_prompt_equal=False),native_verdict='correct',native_review_scope='Three frozen physical statements only; W/L/A154 excluded',execution=dict(final_config_vector_rechecked=True,configured_service_tier='priority',agents_enabled=False,activation_local_mcp=True,provider_attestation='UNKNOWN',provider_hidden_peak='UNKNOWN',recorded_roles=2,recorded_overlap=False,normal_closed_receipts_present=True,owned_unique_process_ids_absent=8,old_goal_readonly=goal['at'],old_goal_status=goal['status']),timeline=timeline)
(P/'EVIDENCE_BINDINGS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('objects','checks','timeline')},ensure_ascii=False,indent=2))
