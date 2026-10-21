"""Bounded offline audit of the C156 objects actually fetched by this coordinator.

This checks bytes and visible record consistency, not the mathematics, hidden
provider activity, the whole archive, or the current state of the user's PC.
"""
from pathlib import Path
from datetime import datetime
import hashlib, json, sys

P = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
REPO='ddd99-debug/single-far-field-root'
MATH='45b63bbf8853cefa8f2727c9f4475d41e7e1e1ec'
TERM='e2acc899f115ab08c6be19909db4627e27656183'
RUN='20261021T015650Z_8488eb8b26d8'
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(name): return (P/name).read_bytes()
def js(name): return json.loads(read(name))
checks=[]
def check(name,condition,detail=None):
    checks.append(dict(check=name,passed=bool(condition),detail=detail))
    if not condition: raise AssertionError((name,detail))

entries={(e['ref'],e['path']):e for e in js('index_entries.json')}
objects=[]; raw={}
for filename in ('initial_sources.json','followup_sources.json','detail_sources.json'):
    for record in js(filename):
        check('fetch_fulfilled',record['status']=='fulfilled')
        value=record['value']; req=value['request']; sc=value['result']['structuredContent']
        key=req['key']; b=sc['content'].encode('utf-8');raw[key]=b
        check('fetch_success_'+key,not value['result'].get('isError',False) and sc['encoding']=='utf-8')
        check('api_blob_'+key,blob(b)==sc['sha'])
        local={'proof':'proof.md','acceptance':'acceptance.json','object_index':'object_index.md'}.get(key,'fetched/'+key)
        check('local_bytes_'+key,read(local)==b)
        idx=entries.get((req['ref'],req['path']))
        if key!='object_index':
            check('index_'+key,idx is not None and idx['bytes']==len(b) and idx['sha256']==sha(b))
        objects.append(dict(label=key,commit=req['ref'],path=req['path'],local_path=local,bytes=len(b),sha256=sha(b),git_blob_sha1=blob(b),url=f"https://github.com/{REPO}/blob/{req['ref']}/{req['path']}",retrieval_file=filename))
check('40_unique_objects',len(objects)==40 and len({(o['commit'],o['path']) for o in objects})==40)
prefix='math/review_001/'
req=json.loads(raw[prefix+'NATIVE_REQUEST.json']); acc=json.loads(raw['acceptance'])
for field,key in [('statement',prefix+'STATEMENT.md'),('proof','proof')]:
    check('decoded_request_'+field,req[field].encode()==raw[key])
for field,key in [('statement',prefix+'STATEMENT.md'),('complete_proof','proof'),('request',prefix+'NATIVE_REQUEST.json'),('actual_return',prefix+'NATIVE_VERIFICATION.json')]:
    check('acceptance_'+field,acc[field]['bytes']==len(raw[key]) and acc[field]['sha256']==sha(raw[key]))
native=json.loads(raw[prefix+'NATIVE_VERIFICATION.json'])
check('native_correct',native['verdict']=='correct' and not native['verification_report']['critical_errors'] and not native['verification_report']['gaps'])
check('responses_semantically_equal',all(json.loads(raw[k])==native for k in [prefix+'ACTUAL_RESPONSE.json',prefix+'native_report/verification.json',prefix+'native_report/report_payload.json']))
check('actual_response_adds_CRLF',raw[prefix+'ACTUAL_RESPONSE.json']==raw[prefix+'NATIVE_VERIFICATION.json']+b'\r\n')
check('native_report_byte_identical',raw[prefix+'NATIVE_VERIFICATION.json']==raw[prefix+'native_report/verification.json'])
pb=json.loads(raw[prefix+'ACTUAL_PROMPT_BINDING.json'])
expected=(f'Run_id: {RUN}. Statement: '+req['statement']+'. Proof:\n'+req['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode()
actual=raw[prefix+'ACTUAL_NATIVE_PROMPT.md']
check('expected_prompt_binding',len(expected)==pb['expected_stdin_utf8_bytes'] and sha(expected)==pb['expected_stdin_utf8_sha256'])
check('actual_prompt_binding',len(actual)==pb['saved_actual_prompt_bytes'] and sha(actual)==pb['saved_actual_prompt_sha256'])
check('exact_LF_to_CRLF',expected!=actual and expected.replace(b'\n',b'\r\n')==actual)
check('6568_line_endings',actual.count(b'\r\n')==6568 and actual.count(b'\r')==6568 and len(actual)-len(expected)==6568)
check('flags_do_not_overclaim',pb['raw_byte_equal'] is False and pb['normalized_equal'] is True)
ret=json.loads(raw[prefix+'NATIVE_RETURN_BINDING.json']);start=json.loads(raw[prefix+'NATIVE_CALL_STARTED.json'])
op=json.loads(raw['math/FINAL_OPERATIONAL_RECEIPT.json'])
for name,x in [('acceptance',acc),('prompt',pb),('return',ret),('start',start),('operational',op)]:check('run_'+name,x['native_run_id']==RUN)
check('return_bindings',ret['request_sha256']==sha(raw[prefix+'NATIVE_REQUEST.json'])==start['request_sha256'] and ret['native_verification_sha256']==sha(raw[prefix+'NATIVE_VERIFICATION.json']))
check('native_return_record',ret['actual_native_return'] is True and ret['HTTP_used'] is False and ret['semantic_match'] is True)
check('five_scopes',len(acc['accepted_if_correct'])==5 and acc['accepted_if_correct']==op['accepted_scope'] and acc['not_accepted']==op['not_accepted'])
check('no_new_physical_or_Lean',acc['new_physical_exclusion'] is False and acc['HORIZON_LEAN_VERIFIED'] is False and op['formalization']=='NONE')
check('acceptance_in_terminal',sha(raw['acceptance'])==op['acceptance_sha256'])
manifest=json.loads(raw[prefix+'FROZEN_MANIFEST.json']); fm={e['path']:e for e in manifest['files']}
checked_manifest=[]
for o in objects:
    if o['label'].startswith(prefix) and '/' not in o['label'][len(prefix):]:
        name=o['label'][len(prefix):]
        if name in fm:
            check('manifest_'+name,fm[name]['bytes']==o['bytes'] and fm[name]['sha256']==o['sha256']);checked_manifest.append(name)
check('manifest_proof',fm['PROOF.md']['bytes']==len(raw['proof']) and fm['PROOF.md']['sha256']==sha(raw['proof']))
checked_manifest.append('PROOF.md')
check('author_request_binding',start['author_request_sha256']==sha(raw[prefix+'REQUEST.json']))

historical_key='prior_receipts/'+MATH+'_REMOTE_READBACK.json'
old=json.loads(raw[historical_key]); oldmap={r['remote_path']:r for r in old['files']}
check('historical_221',old['head']==MATH and len(oldmap)==len(old['files'])==221 and old['remote_all_bytes_equal'] is True)
check('all_historical_rows_exact',all(x['exact'] is True for x in old['files']))
check('historical_receipt_binding',sha(raw[historical_key])==op['math_readback_sha256'])
for o in objects:
    if o['commit']==MATH:
        r=oldmap.get(o['path'])
        check('historical_'+o['label'],r is not None and r['remote_commit']==MATH and all(r[k]==o[k] for k in ('bytes','sha256','git_blob_sha1')))

cap=json.loads(raw[prefix+'native_report/ACTUAL_FINAL_NATIVE_CAPABILITY.json'])
def vector(args):return [(v,args[i+1]) for i,v in enumerate(args[:-1]) if v in ('--config','-c','--disable')]
check('whole_config_vector',vector(cap['final_native_argv'])==vector(cap['read_only_probe_argv']) and cap['same_complete_config_vector'] is True)
check('disabled_dispatch',cap['features']=={'multi_agent':False,'multi_agent_v2':False} and cap['agents_enabled'] is False)
check('no_added_bypass',cap['removed_native_builder_bypass_flag'] is True and cap['permission_override_added'] is False and not any('bypass' in a or 'dangerously' in a for a in cap['final_native_argv']))
check('no_shared_config',cap['shared_config_changed'] is False and cap['model_requests_in_probe']==0)
check('local_native_paths',all('continuation_156/activations/20261021T012247Z/native/verification' in a for a in cap['mcp_args']) and 'continuation_156/activations/20261021T012247Z/native/verification' in cap['mcp_cwd'])
check('local_role_limit',start['actual_role_upper_bound_in_this_stage']==2 and start['recursive_delegation_disabled_per_invocation'] is True)
check('provider_not_attested',cap['backend_attestation']==start['backend_attestation']=='UNKNOWN')
role=json.loads(raw['runtime/ROLE_REGISTRY.json'])
check('role_terminal',role['native_verifications_inflight']==0 and all(r['state'] in ('stopped','completed') for r in role['roles']))
check('operational_copy',raw['runtime/FINAL_PROCESS_READBACK.json']==raw['math/FINAL_OPERATIONAL_RECEIPT.json'])
procs=op['owned_native_processes']+op['owned_nonmodel_controls']+[op['readonly_client']]
check('registered_seven_absent',len(procs)==7 and len({r['pid'] for r in procs})==7 and all(r['status']=='NOT_PRESENT' and r['expected_creation_time_100ns']>0 for r in procs))
check('all_exited_no_native',op['all_registered_owned_processes_exited'] is True and op['native_verifications_inflight']==0)
check('old_goal_readonly',op['old_goal_readonly']['status']=='paused' and op['old_goal_readonly']['mutation_requested'] is False and op['old_goal_mutated'] is False)
check('no_cross_project_or_next',op['shared_services_or_other_projects_stopped'] is False and op['no_next_round'] is True and op['new_model_requests_during_closeout']==0)
check('normal_close_receipts',op['watchdog_closed_receipt']['all_registered_roles_terminal'] is True and op['deadline_archiver_closed_receipt']['model_calls']==0)
math_count=sum(x['commit']==MATH for x in objects)
out=dict(scope='Forty actually fetched immutable objects only; historical archive and local process observations are not fresh complete or live audits',object_count=len(objects),total_bytes=sum(o['bytes'] for o in objects),math_objects=math_count,terminal_objects=len(objects)-math_count,index_entries=len(entries),checks=checks,check_count=len(checks),all_checks_passed=True,objects=objects,prompt=dict(decoded_statement_raw_equal=True,decoded_proof_raw_equal=True,expected_bytes=len(expected),actual_bytes=len(actual),CRLF_conversions=6568,raw_equal=False,normalized_equal=True),historical_math_readback=dict(recorded_paths=221,refetched_math_objects=math_count,other_paths_not_refetched=221-math_count),frozen_manifest=dict(entries=len(fm),directly_checked=checked_manifest),native_scope='S1-S5 and limited failed-attempt analysis only',new_physical_exclusion=False,formalization='NONE',provider_attestation='UNKNOWN',old_goal_observation=op['old_goal_readonly']['at'],operational_final_observation=op['at'],registered_processes_absent=7)
(P/'EVIDENCE_BINDINGS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('objects','checks')},ensure_ascii=False,indent=2))
