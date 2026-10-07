"""Minimal lossless M83 native evidence preparation and root-owned export.
No subprocess, mathematical replay, native call, network, Git or installation.
"""
from pathlib import Path
import argparse,difflib,importlib.util,json,re,sys
sys.dont_write_bytecode=True
from lossless_export_core import *
import prepare_m83 as pending
HERE=Path(__file__).resolve().parent;RELAY=HERE.parent.parent
RUN_ID='20260909T120652Z_46f5a9be1db2'
CANDIDATE='M83_quadratic_vertical_waves_have_no_bounded_zero_wall'
RUN=RELAY/'.runtime/verification/results'/RUN_ID
MEMORY=RUN.parent.parent/'memory'/RUN_ID
REQUEST=RELAY/'continuation_013/verification'/CANDIDATE
OUT=REQUEST/'native'
SOURCES={}
def cap(p):
 p=Path(p).resolve();b=p.read_bytes()
 if not p.is_relative_to(HERE):
  n=relative(RELAY,p)
  if n in SOURCES:assert SOURCES[n]==b,'Source changed during read: '+n
  SOURCES[n]=b
 return b
def txt(p):return cap(p).decode('utf-8-sig').replace('\r\n','\n').replace('\r','\n')
def jr(p):return strict_json(cap(p))
def source(n):return safe(RELAY,n)
def inf(p):
 b=cap(p);return {'source_relative':relative(RELAY,p),'bytes':len(b),'sha256':digest(b),'CRLF_pairs':b.count(b'\r\n')}
def udiff(a,b,an,bn):return ''.join(difflib.unified_diff(a.decode('utf-8-sig').splitlines(True),b.decode('utf-8-sig').splitlines(True),fromfile=an,tofile=bn))
def put(n,b):
 p=safe(HERE,n);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def jout(n,d):put(n,encoded(d))

def collect():
 ack=require_terminal_authorization(HERE);assert ack['run_id']==RUN_ID and ack['candidate']==CANDIDATE
 cfg=jr(HERE/'export_spec.json')
 observation,scope=pending.read_inputs()
 assert observation==jr(HERE/'PENDING_INPUT_BINDING.json')
 verify_manifest(RELAY,HERE/'PENDING_CHECKSUMS.sha256',HERE)
 for n,b in pending.READS.items():assert cap(source(n))==b
 spec=jr(source(pending.SPEC));request=jr(REQUEST/'request.json');transport=jr(REQUEST/'TRANSPORT.json')
 assert transport['state']=='FINISHED' and transport['request_sha256']==pending.REQUEST_SHA
 assert digest(cap(REQUEST/'request.json'))==pending.REQUEST_SHA
 assert transport['appended_files']==spec['append_complete_files']
 assert transport['author_source_sha256']==spec['author_source_sha256']
 assert transport['statement_source_sha256']==spec['statement_source_sha256']
 assembled=txt(source(spec['author_source']));fence=chr(96)*3
 for row in spec['append_complete_files']:
  p=source(row['path']);assert digest(cap(p))==row['sha256']
  assembled+='\n\n# Complete accompanying file: '+p.name+'\n\n'+fence+('python' if p.suffix=='.py' else 'text')+'\n'+txt(p)+'\n'+fence+'\n'
 assembled+='\n\n# Fresh complete verification boundary\n\n'+scope+'\n'
 assert request=={'statement':txt(source(spec['statement_source'])),'proof':assembled}
 assert txt(REQUEST/'statement.md')==request['statement'] and txt(REQUEST/'proof.md')==assembled
 prompt=txt(RUN/'prompt.md');prefix='Run_id: '+RUN_ID+'. Statement:'
 assert prompt.startswith(prefix)
 st,pr=prompt[len(prefix):].split('Proof:',1)
 assert st.strip().startswith(request['statement'].strip())
 assert st.strip()[len(request['statement'].strip()):].strip() in ('','.')
 suffix='Use AGENTS.md to verify the above proof for the statement.'
 assert suffix in pr and pr.rsplit(suffix,1)[0].strip()==assembled.strip()
 native=jr(RUN/'verification.json');response=jr(REQUEST/'response.raw.json')
 assert native==response and native['verdict']=='correct'
 assert not native['verification_report']['critical_errors'] and not native['verification_report']['gaps']
 assert digest(cap(REQUEST/'response.raw.json'))==transport['response_sha256']==cfg['response_sha256']
 run_files=sorted(p for p in RUN.rglob('*') if p.is_file())
 assert {p.relative_to(RUN).as_posix() for p in run_files}==set(cfg['run_mapping'])|{'log.md'}
 assert {p.name for p in MEMORY.iterdir() if p.is_file()}==set(cfg['memory_mapping'])
 assert {p.name for p in REQUEST.iterdir() if p.is_file()}==set(cfg['request_inventory'])
 for p in run_files:cap(p)
 final_manifest=verify_manifest(RELAY,RUN/'CHECKSUMS.sha256',RUN)
 assert final_manifest['count']==19
 assert {r['source_relative'] for r in final_manifest['rows']}=={relative(RELAY,p) for p in run_files if p.name not in ('log.md','CHECKSUMS.sha256')}
 assert {p.relative_to(RUN).as_posix() for p in RUN.rglob('*.sha256')}=={'CHECKSUMS.sha256','logs/manifest_attempt_1.sha256'}

 # Read the actual final PowerShell writer and receipt from the original log.
 log=cap(RUN/'log.md');blocks=[]
 for match in re.finditer(rb'(?m)^exec\r?\n',log):
  tail=log[match.end():];endmatch=re.search(rb'\r?\n\r?\n',tail)
  if not endmatch:continue
  end=match.end()+endmatch.start()
  block=log[match.start():end]
  if b' exited 1 in ' in block or b'$stableFiles = @(' in block or b'"output_files_hashed": 17' in block:
   blocks.append({'start':match.start(),'end':end,'bytes':len(block),
     'kind':'final_manifest_writer' if b'$stableFiles = @(' in block else 'historical_manifest_writer' if b'"output_files_hashed": 17' in block else 'native_packaging_failure'})
 writers=[x for x in blocks if x['kind']=='final_manifest_writer'];assert len(writers)==1
 writer=log[writers[0]['start']:writers[0]['end']]
 assert b"results/"+RUN_ID.encode()+b"'" in writer
 assert b'[System.IO.Path]::GetRelativePath(' in writer and b'$auditDir' in writer
 assert b'$_.FullName -ne $manifestPath -and $_.FullName -ne $liveLogPath' in writer
 assert b'"stable_output_manifest_rows": 19' in writer and b'"status": "PASS"' in writer
 assert str(RUN.parent.parent).encode() in writer and b' succeeded in ' in writer
 assert sum(x['kind']=='native_packaging_failure' for x in blocks)==3
 assert sum(x['kind']=='historical_manifest_writer' for x in blocks)==1
 historical_writer=txt(RUN/'logs/assembly_attempt_3.py.txt')
 assert 'BASE = Path(__file__).resolve().parent' in historical_writer and 'path.relative_to(BASE).as_posix()' in historical_writer
 # Old manifest retains its old RUN base even though it is archived under logs/.
 old_raw=cap(RUN/'logs/manifest_attempt_1.sha256');old_rows=[];seen=set()
 remap={'assemble_audit.py':'logs/assembly_attempt_3.py.txt','RESULT.md':'logs/result_attempt_1.md'}
 for line in old_raw.decode().splitlines():
  assert SHA256.fullmatch(line[:64]) and line[64:66]=='  '
  sha,n=line[:64],canonical(line[66:]);assert n.casefold() not in seen;seen.add(n.casefold())
  if n=='log.md':
   # Independently found exact append-only prefix, checked here by exact hash.
   length=118852;raw=log[:length];assert digest(raw)==sha
   row={'original_path':n,'original_sha256':sha,'resolved_source_relative':relative(RELAY,RUN/'log.md'),
    'source_start_byte':0,'source_end_byte_exclusive':length,'historical_prefix_sha256':digest(raw),'bytes':length,
    'current_whole_sha256':digest(log),'historical_bytes_recovered_exactly':True,'whole_current_bytes_match':False}
  else:
   p=RUN/remap.get(n,n);b=cap(p);assert digest(b)==sha
   row={'original_path':n,'original_sha256':sha,'resolved_source_relative':relative(RELAY,p),'bytes':len(b),
    'archive_rename':n in remap,'historical_bytes_recovered_exactly':True,'whole_current_bytes_match':digest(cap(RUN/n))==sha}
  old_rows.append(row)
 assert len(old_rows)==17 and sum(not r['whole_current_bytes_match'] for r in old_rows)==3
 historical={'manifest':inf(RUN/'logs/manifest_attempt_1.sha256'),'original_base_relative_to_relay':relative(RELAY,RUN),
  'rows':old_rows,'original_row_count':17,'all_original_bytes_resolved':True,'all_current_named_files_match':False,
  'scope':'Two originals are archived under new names; the old mutable log is the exact first 118852 bytes of the terminal log. The native failed check could not open the live log; its diagnostic did not establish an actual byte mismatch at that time.'}
 manifest_observation={'final':final_manifest,'historical':historical,'actual_final_writer_log_range':writers[0],
  'actual_initial_writer_log_range':next(x for x in blocks if x['kind']=='historical_manifest_writer'),
  'final_writer_kind':'Actual PowerShell command and receipt; the final Python assembler was edited but not rerun over exclusive outputs.',
  'manifest_graph':{relative(RELAY,RUN/'CHECKSUMS.sha256'):[relative(RELAY,RUN/'logs/manifest_attempt_1.sha256')],relative(RELAY,RUN/'logs/manifest_attempt_1.sha256'):[]},'acyclic':True}

 # Native snapshots were written through text mode, so CRLF became LF.
 memory=[];events_diff='';parsed={}
 for n in cfg['memory_mapping']:
  live=cap(MEMORY/n)
  if n=='meta.json':continue
  archived=cap(RUN/'logs'/n);a=jsonl_records(archived);b=jsonl_records(live)
  assert not any(x['has_raw_payload'] for x in a+b)
  aa=[x['record'] for x in a if not x['blank']];bb=[x['record'] for x in b if not x['blank']]
  assert bb[:len(aa)]==aa
  if n!='events.jsonl':assert bb==aa
  else:
   assert len(aa)==18 and len(bb)==20
   events_diff=udiff(txt(RUN/'logs'/n).encode(),txt(MEMORY/n).encode(),'archived_LF/events.jsonl','terminal_LF/events.jsonl')
  assert txt(MEMORY/n).startswith(txt(RUN/'logs'/n))
  memory.append({'archived':inf(RUN/'logs'/n),'live':inf(MEMORY/n),'raw_byte_identical':archived==live,
   'equal_after_universal_newline_normalization':txt(MEMORY/n)==txt(RUN/'logs'/n),
   'archive_is_exact_normalized_text_prefix':True,'archive_records':len(aa),'live_records':len(bb),'new_records':bb[len(aa):]})
  parsed[n]=bb
 statements=[x['record'] for x in parsed['statement_checks.jsonl']];refs=[x['record'] for x in parsed['reference_checks.jsonl']]
 assert len(statements)==10 and len(refs)==1 and not parsed['failed_checks.jsonl']
 assert all(not r['critical_errors'] and not r['gaps'] for r in statements+refs)
 assert len(parsed['verification_reports.jsonl'])==2
 assert any(r['record']==native for r in parsed['verification_reports.jsonl'])
 assert refs[0]['external_paper_references']==[] and refs[0]['web_search_called'] is False
 events=[x.get('record',{}) for x in parsed['events.jsonl']]
 errors=[x for x in events if x.get('event')=='artifact_assembly_failure']
 assert len(errors)==2
 assert sum(x.get('event')=='output_checksum_validation_limitation' for x in events)==1
 freeze=next(x for x in events if x.get('event')=='frozen_source_readonly_check')
 assert freeze['result']['exit_code']==0 and freeze['result']['chunk_id']=='35cf06'
 integrity=strict_json(freeze['result']['output'].encode());assert integrity==jr(RUN/'logs/freeze_check.stdout.json')
 assert cap(RUN/'logs/freeze_packet.py')==cap(source('.runtime/c013_quadratic_vertical_exploration/freeze_packet.py'))
 assert integrity['manifest_rows']==5 and integrity['manifest_sha256']==observation['author_manifest_check']['native_manifest_sha256']
 # Complete native supplemental T2 final; no new helper invocation.
 helper=jr(HERE/'HELPER_SESSION_OBSERVATION.json');hraw=cap(HERE/helper['snapshot_relative'])
 assert Path(helper['original_absolute']).read_bytes()==hraw and digest(hraw)==helper['sha256']
 assert len(helper['selection'])==1
 hrow=helper['selection'][0];assert strict_json(hraw[hrow['start']:hrow['end']])==hrow['record']
 assert hrow['record']['payload']['phase']=='final_answer'

 files=[];excerpts=[];jsonl=[]
 def add(p,name):
  raw=cap(p)
  if p.suffix=='.jsonl':
   selected=select_jsonl(RELAY,p,OUT,name);assert not selected['source_whole_private']
   files.extend(selected['files']);assert not selected['excerpts']
   jsonl.append({'source_relative':relative(RELAY,p),'records':len(selected['safe_record_lines']),'every_line_parsed':True,'whole_byte_exact':True});return
  if p.suffix=='.json':assert not has_raw_payload(strict_json(raw))
  row,b=whole_record(RELAY,p,OUT,name);assert b==raw and row['byte_exact'];files.append(row)
 for n,target in cfg['run_mapping'].items():add(RUN/n,target)
 for n,target in cfg['memory_mapping'].items():add(MEMORY/n,target)
 for n,target in cfg['request_mapping'].items():add(REQUEST/n,target)
 add(source(pending.SPEC),'q/spec.json')
 add(source('.runtime/submit_c013_complete.py'),'q/submitter.py')
 add(source('.runtime/c013_m83_export.py'),'a/exporter.py')
 add(source(pending.PUBLIC+'/EXPORT_BINDING.json'),'a/binding.json')
 add(source(pending.PUBLIC+'/EXPORT_CHECKSUMS.sha256'),'a/checksums.sha256')
 # Existing public author whole files are rechecked and cross-bound, not recopied.
 banner_end=re.search(rb'(?m)^user\r?$',log).start();banner=log[:banner_end]
 session=re.search(rb'(?m)^session id:\s*([0-9a-f-]{36})\s*$',banner).group(1).decode()
 assert session=='01a08610-5c8c-73a0-bc03-bfb29cb4a620'
 assert re.search(rb'(?m)^model:\s*gpt-6-astra\s*$',banner) and re.search(rb'(?m)^reasoning effort:\s*ultra\s*$',banner)
 def excerpt(name,start,end,why):
  row,_=excerpt_record(RELAY,RUN/'log.md',log,OUT,name,start,end,record_scope=why);excerpts.append(row)
 excerpt('log/banner.txt',0,banner_end,'Complete original native banner')
 for i,row in enumerate(blocks,1):excerpt('log/process'+str(i)+'.txt',row['start'],row['end'],row['kind']+'; complete command, actual cwd, status and output')
 warnings=list(re.finditer(rb'(?m)^\d{4}-\d\d-\d\dT[^\r\n]+WARN[^\r\n]+after_agent hook failed[^\r\n]*',log));assert len(warnings)==1
 w=warnings[0];wend=log.find(b'\n',w.end())+1;excerpt('log/hook.txt',w.start(),wend,'Complete actual helper hook warning; Windows error 206')
 tokens=list(re.finditer(rb'(?m)^tokens used\r?\n([0-9,]+)\r?\n',log));assert len(tokens)==1
 token=tokens[0];assert strict_json(log[token.end():].strip())==native
 excerpt('log/terminal.txt',token.start(),len(log),'Complete terminal token line and exact native verdict')
 row,_=excerpt_record(RELAY,HERE/helper['snapshot_relative'],hraw,OUT,'h/t2_final.jsonl',hrow['start'],hrow['end'],
  source_first_line=hrow['line'],source_last_line=hrow['line'],complete_jsonl_record=True,record_scope='Complete actual supplemental native helper final; not an additional verdict on T1')
 excerpts.append(row)
 assert len({x['export_relative'].casefold() for x in files+excerpts})==len(files)+len(excerpts)
 code_diff=''
 versions=['logs/assembly_attempt_1.py.txt','logs/assembly_attempt_2.py.txt','logs/assembly_attempt_3.py.txt','assemble_audit.py']
 for a,b in zip(versions,versions[1:]):code_diff+=udiff(cap(RUN/a),cap(RUN/b),a,b)
 result_diff=udiff(cap(RUN/'logs/result_attempt_1.md'),cap(RUN/'RESULT.md'),'archived/RESULT.md','final/RESULT.md')
 checksum_diff=udiff(old_raw,cap(RUN/'CHECKSUMS.sha256'),'initial/CHECKSUMS.sha256','final/CHECKSUMS.sha256')
 binding={'candidate':CANDIDATE,'run_id':RUN_ID,'native_session_id':session,
  'root_terminal_observation':ack,'transport_started_at_utc':transport['started_at_utc'],'transport_finished_at_utc':transport['finished_at_utc'],
  'native_banner_started_at_utc':banner.decode('utf-8-sig').splitlines()[0],
  'request':inf(REQUEST/'request.json'),'native_prompt':inf(RUN/'prompt.md'),'actual_response':inf(REQUEST/'response.raw.json'),
  'saved_statement':inf(REQUEST/'statement.md'),'saved_proof':inf(REQUEST/'proof.md'),
  'assembled_LF_proof_bytes':len(assembled.encode()),'assembled_LF_proof_sha256':digest(assembled.encode()),
  'full_statement_proof_five_appendices_and_scope_reconstructed':True,'entire_native_prompt_matches_normalized_request':True,
  'normalization':'Universal LF line endings; native outer whitespace and optional statement protocol period only.',
  'existing_author_whole_bindings':observation['existing_public_whole_bindings'],
  'native_verdict':'correct','native_critical_errors':0,'native_gaps':0,'configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','effective_backend':'UNVERIFIED',
  'statement_records':10,'individual_check_strings':sum(len(x['checks']) for x in statements),'reference_records':1,'verification_report_records':2,
  'mathematical_failed_check_records':0,'native_packaging_failures':3,'helper_hook_warnings':1,
  'native_reported_tokens':int(token.group(1).replace(b',',b'')),
  'no_mathematical_numerical_program_or_replay':True,'root_math_acceptance_separate':True,'original_goal_completed':False,
  'first_open_arrow_language':'Native outside-scope physical-to-entire wording is preserved as an original record, not adopted as a viable direct-equality bridge; root separately adjudicates the original problem.'}
 return {'candidate':CANDIDATE,'run_id':RUN_ID,'destination_relative_to_relay':relative(RELAY,OUT),
  'files':files,'excerpts':excerpts,'jsonl_records':jsonl,'run_binding':binding,
  'manifest_observation':manifest_observation,'memory_comparisons':memory,'events_normalized_diff':events_diff,
  'native_assembly_diff':code_diff,'native_result_diff':result_diff,'native_manifest_diff':checksum_diff,
  'source_observations':[inf(source(n)) for n in sorted(SOURCES)],
  'private_raw_sources':[{'source_relative':relative(RELAY,RUN/'log.md'),'source_file_bytes':len(log),'source_file_sha256':digest(log),'reason':'Full current native transcript remains private; complete operational excerpts are separately bound.'},
   {'source_relative':relative(RELAY,HERE/helper['snapshot_relative']),'source_file_bytes':len(hraw),'source_file_sha256':digest(hraw),'original_absolute':helper['original_absolute'],'reason':'Whole current supplemental helper terminal transcript is private; complete final authored record is selected.'}],
  'core_binding':{'copied_core_sha256':digest(cap(HERE/'lossless_export_core.py')),'source_relative':'.runtime/c013_m81_verifier_export_prepare/lossless_export_core.py','byte_exact':True,'diff_bytes':0},
  'public_writes':0,'native_or_solver_calls':0,'mathematical_acceptance_by_preparer':False}

META={'export_m83.py':'p/export.py','export_spec.json':'p/spec.json','lossless_export_core.py':'p/core.py',
 'ROOT_TERMINAL_AUTHORIZATION.json':'p/root_terminal.json','EXPORT_PLAN.json':'p/plan.json',
 'NATIVE_RUN_BINDING.json':'p/run.json','MANIFEST_OBSERVATION.json':'p/manifests.json','MEMORY_OBSERVATION.json':'p/memory.json',
 'ASSEMBLY_SOURCE.diff':'p/assembly.diff','RESULT_SOURCE.diff':'p/result.diff','MANIFEST_SOURCE.diff':'p/manifests.diff',
 'MEMORY_NORMALIZED.diff':'p/events.diff','CORE_SOURCE.diff':'p/core.diff','README.md':'p/readme.md','COUNTS.json':'p/counts.json',
 'prepare_m83.py':'p/pending.py','PENDING_INPUT_BINDING.json':'p/input.json','FRESH_SCOPE.txt':'p/scope.txt',
 'PREP_FAILURE.json':'p/prep_failure.json','PREP_FIX.diff':'p/prep_fix.diff'}
def payload_for(plan):
 payload=materialize(RELAY,plan['files'],plan['excerpts']);rows=list(plan['files'])
 for name,target in META.items():
  row,b=whole_record(RELAY,HERE/name,OUT,target);assert row['byte_exact'] and row['export_relative'] not in payload
  rows.append(row);payload[row['export_relative']]=b
 binding={'destination_relative_to_relay':relative(RELAY,OUT),'candidate':CANDIDATE,'run_id':RUN_ID,'files':rows,'excerpts':plan['excerpts'],
  'existing_author_whole_bindings':plan['run_binding']['existing_author_whole_bindings'],'private_raw_sources':plan['private_raw_sources'],
  'scope':'New native records are copied whole; author originals remain in their rechecked existing whole export. Complete actual statement/full proof/appendices also occur in the exact saved request and native prompt. No original record or verdict is rewritten.'}
 payload['EXPORT_BINDING.json']=encoded(binding)
 path=source('continuation_013/runtime/validate_continuation.py')
 assert digest(cap(path))=='e1d2e0e8cb36ed636bd62d85ff47e4296ac798405786aee4a68d8b6d633de5f1'
 spec=importlib.util.spec_from_file_location('m83_final_pure_validator',path);mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
 check=mod.check_exports({relative(RELAY,OUT)+'/'+n:b for n,b in payload.items()},require_current=False)
 assert check['complete_selected_binding_rows_checked']==len(rows) and check['selected_excerpt_rows_checked']==len(plan['excerpts'])
 payload['EXPORT_CHECKSUMS.sha256']=checksum_bytes(payload)
 assert max(len(str(OUT/n)) for n in payload)<260
 return payload,check

def main():
 ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group();g.add_argument('--check',action='store_true');g.add_argument('--export',action='store_true');ap.add_argument('--reviewed-plan-sha256');args=ap.parse_args()
 plan=collect()
 if not args.check and not args.export:
  assert not (HERE/'EXPORT_PLAN.json').exists(),'Preserve an existing preparation'
  jout('EXPORT_PLAN.json',plan);jout('NATIVE_RUN_BINDING.json',plan['run_binding']);jout('MANIFEST_OBSERVATION.json',plan['manifest_observation']);jout('MEMORY_OBSERVATION.json',plan['memory_comparisons'])
  for name,key in [('ASSEMBLY_SOURCE.diff','native_assembly_diff'),('RESULT_SOURCE.diff','native_result_diff'),('MANIFEST_SOURCE.diff','native_manifest_diff'),('MEMORY_NORMALIZED.diff','events_normalized_diff')]:put(name,plan[key].encode())
  put('CORE_SOURCE.diff',b'');put('native_log.private.md',cap(RUN/'log.md'))
  put('PREP_FIX.diff',udiff(cap(HERE/'export_m83_attempt1.py'),cap(HERE/'export_m83.py'),'preparer_attempt1/export_m83.py','final/export_m83.py').encode())
  jout('COUNTS.json',{'native_run_files':21,'native_whole_files':20,'whole_source_files':len(plan['files']),'exact_excerpts':len(plan['excerpts']),
   'current_native_manifest_rows':19,'historical_native_manifest_rows':17,'historical_original_rows_resolved':17,
   'complete_safe_jsonl_files':len(plan['jsonl_records']),'native_statement_records':10,'individual_check_strings':plan['run_binding']['individual_check_strings'],
   'native_reference_records':1,'native_report_records':2,'complete_author_files_reused':7,'full_appendices_in_request':5,
   'native_mathematical_failed_records':0,'native_packaging_failures':3,'helper_hook_failures':1,'native_numerical_replays':0,'preparer_native_or_solver_calls':0,'public_writes':0})
  payload,check=payload_for(plan)
  for name,b in payload.items():put('preview/'+name,b)
  checks={'status':'PREPARED_ONLY','all_frozen_inputs_match':True,'complete_request_prompt_and_response_bound':True,
   'actual_final_PS_writer_base_checked':True,'current_19_manifest_rows_match':True,'all_17_historical_rows_resolved':True,
   'old_log_exact_prefix_bytes':118852,'all_safe_memory_original_bytes_retained':True,'line_ending_changes_and_two_new_events_explicit':True,
   'all_actual_packaging_failures_preserved':True,'no_numerical_replay_invented':True,'author_whole_files_reused_without_duplicate_appendix_exports':True,
   'core_byte_exact':True,'pure_binding_check':check,'preview_files':len(payload),'maximum_windows_target_path':max(len(str(OUT/n)) for n in payload),
   'plan_sha256':digest(cap(HERE/'EXPORT_PLAN.json')),'export_binding_sha256':digest(payload['EXPORT_BINDING.json']),
   'export_checksum_sha256':digest(payload['EXPORT_CHECKSUMS.sha256']),'native_or_solver_calls':0,'public_writes':0}
  jout('ALL_CHECKS.json',checks)
  inventory=sorted(p for p in HERE.rglob('*') if p.is_file() and p.name!='PREPARATION_CHECKSUMS.sha256')
  put('PREPARATION_CHECKSUMS.sha256',''.join(digest(p.read_bytes())+'  '+p.relative_to(HERE).as_posix()+'\n' for p in inventory).encode())
  verify_manifest(RELAY,HERE/'PREPARATION_CHECKSUMS.sha256',HERE)
  print(json.dumps({**checks,'preparation_files':len(inventory),'preparation_manifest_sha256':digest(cap(HERE/'PREPARATION_CHECKSUMS.sha256'))},indent=2));return
 assert plan==jr(HERE/'EXPORT_PLAN.json'),'Source/plan drift'
 check=verify_manifest(RELAY,HERE/'PREPARATION_CHECKSUMS.sha256',HERE)
 assert {p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file() and p.name!='PREPARATION_CHECKSUMS.sha256'}=={r['path'] for r in check['rows']}
 assert cap(HERE/'native_log.private.md')==cap(RUN/'log.md')
 payload,pure=payload_for(plan)
 assert set(payload)=={p.relative_to(HERE/'preview').as_posix() for p in (HERE/'preview').rglob('*') if p.is_file()}
 assert all(cap(HERE/'preview'/n)==b for n,b in payload.items())
 if args.check:print(json.dumps({'sealed_sources_and_preview_match':True,'files':len(payload),'pure_binding_check':pure,'public_writes':0,'native_or_solver_calls':0},indent=2));return
 assert args.reviewed_plan_sha256==digest(cap(HERE/'EXPORT_PLAN.json')),'Exact reviewed-plan SHA required'
 assert not OUT.exists(),'Never overwrite an existing or partial native export'
 OUT.mkdir(parents=False)
 for n,b in payload.items():
  p=safe(OUT,n);p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as f:f.write(b)
  assert p.read_bytes()==b
 assert collect()==plan,'Source drift during root export; retain written output'
 verify_manifest(RELAY,OUT/'EXPORT_CHECKSUMS.sha256',OUT)
 print(json.dumps({'exported':True,'files':len(payload),'destination_relative_to_relay':relative(RELAY,OUT),'export_checksum_sha256':digest(payload['EXPORT_CHECKSUMS.sha256']),'original_sources_modified':False,'native_or_solver_calls':0},indent=2))

if __name__=='__main__':
 if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
 main()
