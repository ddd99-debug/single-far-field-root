"""M81 terminal evidence: private preparation and read-only checks; root-only export.

No native/model call, solver, subprocess, network, Git or environment operation.
Only --export writes the explicitly new public native directory, after review.
"""
from pathlib import Path
import argparse,difflib,importlib.util,json,re,sys
sys.dont_write_bytecode=True
from lossless_export_core import *
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
assert HERE.name=='c013_m81_verifier_export_prepare' and HERE.parent.name=='.runtime'
SOURCES={}
def cap(p):
 p=Path(p).resolve();raw=p.read_bytes()
 if not p.is_relative_to(HERE):
  key=relative(RELAY,p)
  if key in SOURCES and SOURCES[key]!=raw:raise ValueError('Source drift during read: '+key)
  SOURCES[key]=raw
 return raw
def txt(p):return cap(p).decode('utf-8-sig').replace('\r\n','\n').replace('\r','\n')
def jr(p):return strict_json(cap(p))
def rel(p):return relative(RELAY,p)
def src(n):return safe(RELAY,n)
def put(n,b):
 p=safe(HERE,n);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def jout(n,d):put(n,encoded(d))
def diff(a,b,an,bn):return ''.join(difflib.unified_diff(a.decode('utf-8-sig').splitlines(True),b.decode('utf-8-sig').splitlines(True),fromfile=an,tofile=bn))
def info(p):
 b=cap(p);return {'source_relative':rel(p),'bytes':len(b),'sha256':digest(b),'trailing_LF_bytes':len(b)-len(b.rstrip(b'\n')),'CRLF_pairs':b.count(b'\r\n')}

def collect():
 cfg=jr(HERE/'export_spec.json');ack=require_terminal_authorization(HERE)
 assert ack['run_id']==cfg['run_id'] and ack['candidate']==cfg['candidate']
 run=src(cfg['run_relative']);mem=src(cfg['memory_relative']);reqdir=src(cfg['request_directory_relative'])
 out=src(cfg['destination_relative_to_relay'])
 validator=src(cfg['validator_relative']);core=src(cfg['core_original_relative'])
 assert digest(cap(validator))==cfg['validator_sha256']
 assert cap(core)==cap(HERE/'lossless_export_core.py') and digest(cap(core))==cfg['core_sha256']
 core_binding={'source_relative':rel(core),'bytes':len(cap(core)),'sha256':digest(cap(core)),'copied_core_byte_exact':True,'diff_bytes':0,'validator_sha256':digest(cap(validator))}
 core_binding['preparer_diff_base']=info(src('.runtime/c013_m80_verifier_export_prepare/export_m80.py'))
 paths=sorted(p for p in run.rglob('*') if p.is_file())
 data={p.relative_to(run).as_posix():cap(p) for p in paths}
 assert set(data)==set(cfg['run_mapping'])|set(cfg['explicit_private_run_files'])
 assert {p.name for p in mem.iterdir() if p.is_file()}==set(cfg['memory_mapping'])
 assert {p.name for p in reqdir.iterdir() if p.is_file()}==set(cfg['request_mapping'])
 # Preserve the preterminal input observations unchanged, and compare all 52.
 pending=jr(HERE/'PENDING_RUN_OBSERVATION.json')
 for row in pending['snapshots']:
  original=cap(src(row['source_relative']));frozen=cap(HERE/row['snapshot_relative'])
  assert original==frozen and len(original)==row['bytes'] and digest(original)==row['sha256']
 assert len(pending['snapshots'])==52

 # Actual helper writer is an original complete terminal CommandExecution record.
 # External transcripts stay private; exact safe record excerpts use captured bytes.
 external=jr(HERE/'TERMINAL_SESSION_OBSERVATION.json')['external_sessions']
 session_records=[];writer=None
 for item in external:
  raw=cap(HERE/item['snapshot_relative'])
  assert len(raw)==item['bytes'] and digest(raw)==item['sha256']
  assert Path(item['original_absolute']).read_bytes()==raw
  for row in jsonl_records(raw):
   if row['blank']:continue
   record=row['record'];p=record.get('payload',{});event=p.get('item',{})
   if p.get('type')!='item_completed' or event.get('type')!='CommandExecution':continue
   command=' '.join(event.get('command',[]))
   iswriter=item['role']=='helper' and "dst=root/'CHECKSUMS.sha256'" in command
   failed=event.get('exit_code') not in (None,0)
   if iswriter:
    assert writer is None
    assert "root=Path('results/"+cfg['run_id']+"/helper')" in command
    assert 'p.relative_to(root).as_posix()' in command
    assert event['cwd'].replace('file:///','').replace('G:/','G:/').casefold()==str(run.parent.parent).replace('\\','/').casefold()
    assert event['exit_code']==0 and event['stdout']=='17 files checksummed\r\n'
    writer={'session_role':item['role'],'source_snapshot':item['snapshot_relative'],
       'original_absolute':item['original_absolute'],'source_session_sha256':item['sha256'],
       'source_line':row['number'],'start':row['start'],'end':row['end'],'complete_record':record}
   if iswriter or failed:
    assert not row['has_raw_payload']
    session_records.append({'source_snapshot':item['snapshot_relative'],'source_line':row['number'],
      'start':row['start'],'end':row['end'],'role':item['role'],
      'classification':'helper_manifest_writer' if iswriter else 'native_nonzero_command',
      'record':record})
 assert writer is not None and len(session_records)==4
 seal=cap(run/'seal_review_packet.py')
 assert b'root=Path(__file__).resolve().parent' in seal and b'p.relative_to(root).as_posix()' in seal
 manifests=[]
 for item in cfg['manifests']:
  base=run if not item['base_relative_to_run'] else safe(run,item['base_relative_to_run'])
  m=verify_manifest(RELAY,run/item['path'],base)
  assert m['count']==item['rows']
  actual={rel(p) for p in base.rglob('*') if p.is_file() and p.relative_to(base).as_posix() not in item['exclusions']}
  assert actual=={r['source_relative'] for r in m['rows']}
  manifests.append(m)
 assert {rel(p) for p in run.rglob('CHECKSUMS.sha256')}=={m['manifest_relative'] for m in manifests}
 manifest_observation={'manifests':manifests,'graph':check_manifest_graph(manifests),
  'root_writer':info(run/'seal_review_packet.py'),'helper_actual_writer':writer,
  'bases':'RUN for 78-row parent manifest; RUN/helper for 17-row helper manifest. Both actual writer commands are retained, with execution cwd for the inline helper writer.',
  'static_exact_inventory_checked':True,'original_bytes_unchanged':True}
 source_manifest=jr(run/'sources/MANIFEST.json')
 for row in source_manifest:
  b=cap(run/'sources'/row['pdf']);assert len(b)==row['bytes'] and digest(b)==row['sha256']

 # Reconstruct every full input in the actual submitter's newline convention.
 specpath=src(cfg['input_spec_relative']);assert digest(cap(specpath))==cfg['input_spec_sha256']
 spec=jr(specpath);request=jr(reqdir/'request.json');transport=jr(reqdir/'TRANSPORT.json')
 assert digest(cap(reqdir/'request.json'))==cfg['request_sha256']
 assert transport['state']=='FINISHED' and transport['request_sha256']==cfg['request_sha256']
 st=src(spec['statement_source']);proof=src(spec['author_source'])
 assert digest(cap(st))==spec['statement_source_sha256']==transport['statement_source_sha256']
 assert digest(cap(proof))==spec['author_source_sha256']==transport['author_source_sha256']
 assert spec['append_complete_files']==transport['appended_files'] and len(spec['append_complete_files'])==45
 assembled=txt(proof);attachments=[];fence=chr(96)*3
 for item in spec['append_complete_files']:
  p=src(item['path']);assert digest(cap(p))==item['sha256']
  attachments.append(info(p))
  assembled+='\n\n# Complete accompanying file: '+p.name+'\n\n'+fence+('python' if p.suffix=='.py' else 'text')+'\n'+txt(p)+'\n'+fence+'\n'
 assembled+='\n\n# Fresh complete verification boundary\n\n'+spec['fresh_scope']+'\n'
 assert request['statement']==txt(st) and request['proof']==assembled
 assert txt(reqdir/'statement.md')==request['statement'] and txt(reqdir/'proof.md')==assembled
 assert digest(assembled.encode())=='534568f90f4319d288726c51831eb7d90f82a415d51edc33a675aa7b560e432b'
 prompt=txt(run/'prompt.md');prefix='Run_id: '+cfg['run_id']+'. Statement:'
 assert prompt.startswith(prefix)
 ns,np=prompt[len(prefix):].split('Proof:',1);norm=lambda s:s.strip()
 assert norm(ns).startswith(norm(request['statement']))
 assert norm(ns)[len(norm(request['statement'])):].strip() in ('','.')
 suffix='Use AGENTS.md to verify the above proof for the statement.'
 assert suffix in np and norm(np.rsplit(suffix,1)[0])==norm(assembled)
 native=jr(run/'verification.json');response=jr(reqdir/'response.raw.json')
 assert native==response and digest(cap(reqdir/'response.raw.json'))==cfg['response_sha256']==transport['response_sha256']
 assert native['verdict']=='correct' and not native['verification_report']['critical_errors'] and not native['verification_report']['gaps']

 # Native memory snapshot precedes the last write event: retain both in full.
 memories=[];memory_diff='';counts={}
 for name in cfg['memory_mapping']:
  a=cap(run/'audit_memory'/name);b=cap(mem/name)
  assert b.startswith(a)
  if name not in ('events.jsonl','verification_reports.jsonl'):assert a==b
  ac=bc=None
  if name.endswith('.jsonl'):
   ar=jsonl_records(a);br=jsonl_records(b)
   assert not any(r['has_raw_payload'] for r in ar+br)
   ac=sum(not r['blank'] for r in ar);bc=sum(not r['blank'] for r in br)
   counts[name]={'snapshot':ac,'live':bc}
  memories.append({'snapshot':info(run/'audit_memory'/name),'live':info(mem/name),'byte_identical':a==b,'snapshot_is_exact_prefix':True,'appended_bytes':len(b)-len(a),'snapshot_records':ac,'live_records':bc})
  if a!=b:memory_diff+=diff(a,b,'snapshot/'+name,'terminal/'+name)
 statements=[r['record']['record'] for r in jsonl_records(cap(mem/'statement_checks.jsonl')) if not r['blank']]
 references=[r['record']['record'] for r in jsonl_records(cap(mem/'reference_checks.jsonl')) if not r['blank']]
 failed=[r['record']['record'] for r in jsonl_records(cap(mem/'failed_checks.jsonl')) if not r['blank']]
 state=jr(run/'STATE_DELTA.json')
 assert len(statements)==state['statement_check_count'] and len(references)==state['reference_check_count']
 assert all(not r.get('critical_errors') and not r.get('gaps') for r in statements+references)
 helper=jr(run/'helper/AUDIT_DETAILS.json')['records']
 assert all(r in statements for r in helper) and len(helper)==24
 assert len(failed)==2 and state['author_inventory_check_status']=='FAILED_AS_SUPPLIED_EXIT_1'
 reports=[r['record']['record'] for r in jsonl_records(cap(mem/'verification_reports.jsonl')) if not r['blank']]
 assert reports[0]['payload']==native and reports[-1]['event_type']=='final_report_written'

 # Compare every extracted code block to actual original private + public bytes.
 author_binding=jr(src(cfg['author_binding_relative']));code=[];code_diff=''
 for public_name,native_name in cfg['code_pairs']:
  row=next(r for r in author_binding['files'] if r['export_relative']==public_name)
  private=src(row['source_relative']);public=src('continuation_013/graph_trace/'+public_name);executed=run/native_name
  a=cap(private);b=cap(public);c=cap(executed)
  assert a==b and digest(a)==row['source_sha256']==row['export_sha256']
  assert c==txt(public).encode()+b'\n'
  iscodeexecuted=not public_name.endswith('capture_check.py')
  code.append({'original_private':info(private),'original_public_submitted':info(public),
   'native_extracted':info(executed),'private_public_byte_identical':True,
   'native_equals_normalized_source_plus_one_LF':True,'native_executed':iscodeexecuted,
   'scope':'capture_check.py was inspected, not run by this native verifier.' if not iscodeexecuted else 'Actual native replay records retain the extracted code hash and result.'})
  code_diff+=diff(b,c,'submitted/'+public_name,'native/'+native_name)
 extraction=[]
 for row in jr(run/'computations/EXTRACTION.json'):
  matches=[r for r in spec['append_complete_files'] if Path(r['path']).name==row['supplied_name']]
  assert len(matches)==1;p=src(matches[0]['path']);q=run/'computations'/row['saved_name']
  assert cap(q)==txt(p).encode()+b'\n' and digest(cap(q))==row['sha256'] and len(cap(q))==row['bytes']
  extraction.append({'original':info(p),'native':info(q),'normalized_source_plus_one_LF':True})
 for row in jr(run/'helper/EXTRACTION.json'):
  q=run/'helper'/row['file'];assert digest(cap(q))==row['sha256'] and len(cap(q))==row['bytes']
 original_arithmetic=src('.runtime/c013_oneway_nodal_attack/check_exact_algebra.py')
 assert cap(original_arithmetic)==cap(src('continuation_013/graph_trace/support/check_exact_algebra.py'))
 arithmetic_originals={'first_original_private':info(original_arithmetic),'staged_public_same_bytes':True}
 # Parsed output comparison is explicit; exact differing serialization is retained.
 comparisons=[];result_diff=''
 for supplied,fresh in [('GRAPH_CHECKS.json','computations/GRAPH_CHECKS.json'),('PARABOLOID_INTEGRALS.json','computations/PARABOLOID_INTEGRALS.json'),('EXACT_POLYNOMIAL_CHECKS.json','helper/EXACT_POLYNOMIAL_CHECKS.json'),('EXACT_ALGEBRA.json','helper/EXACT_ALGEBRA.json')]:
  p=src(next(r['path'] for r in spec['append_complete_files'] if Path(r['path']).name==supplied));q=run/fresh
  a=jr(p);b=jr(q);different=[k for k in sorted(set(a)|set(b)) if a.get(k)!=b.get(k)]
  if supplied=='EXACT_ALGEBRA.json':
   assert set(a)==set(b) and different==['script_sha256']
   assert a['script_sha256']==digest(cap(src('continuation_013/graph_trace/support/check_exact_algebra.py')))
   assert b['script_sha256']==digest(cap(run/'helper/check_exact_algebra.py'))
   assert a['check_count']==b['check_count']==16 and a['all_equal'] and b['all_equal']
  else:assert a==b
  result_diff+=diff(cap(p),cap(q),'supplied/'+supplied,'native/'+fresh)
  comparisons.append({'supplied':info(p),'native':info(q),'parsed_json_identical':a==b,
    'all_differing_top_level_fields':different,'all_mathematical_result_fields_equal':True,'byte_identical':cap(p)==cap(q)})
 replay=jr(run/'computations/REPLAY_RUNS.json');assert [x['returncode'] for x in replay]==[1,0,0]
 assert b"AttributeError: 'float' object has no attribute 'numerator'" in cap(run/'computations/check_graph_mechanisms_v1.py.replay.stderr.txt')
 assert not (run/'computations/V1_ATTEMPT.json').exists()
 for row in jr(run/'helper/REPLAY_PROCESS_LOG.json'):assert row['returncode']==0
 assert jr(run/'computations/INDEPENDENT_CAPTURE_RUN.json')['returncode']==0
 assert jr(run/'computations/INDEPENDENT_CERTIFICATE_AUDIT.json')==jr(run/'computations/INDEPENDENT_CERTIFICATE_AUDIT_CAPTURED.json')
 assert jr(run/'computations/INDEPENDENT_CERTIFICATE_AUDIT.json')['passed'] is True
 observation=jr(run/'computations/SUPPLIED_OBSERVATION.json')
 assert observation['actual_subprocess_exit_code']==1 and observation['all_listed_source_hashes_matched'] is True
 assert observation['extra_file_sha256']=='22b8db6592d816db50769b37db3c106f01d007493a04348dbb2f7d7aec2c7bbf'
 assert b"AssertionError: ([], ['logs/relay001/continuation_013_graph_trace/final.md'], [])" in cap(src('continuation_013/graph_trace/root_seal_check/stderr.txt'))
 bytes_observation={'code_pairs':code,'original_arithmetic':arithmetic_originals,'all_13_computations_extractions':extraction,
  'normalized_text_not_byte_identity':'The submitter reads UTF-8-sig with universal newlines. Each native extractor keeps the separator LF appended by the request assembler. All six code copies therefore have exactly one extra terminal LF relative to original LF sources. Five are replayed; capture_check.py is inspected only.',
  'native_extra_LF_narrative_correct_here':True,'saved_result_comparisons':comparisons,'native_replay_returncodes':replay,
  'preparer_replays':0,'historical_author_inventory_failure':observation}

 files=[];excerpts=[];private=[];jsonls=[]
 def add(p,target):
  raw=cap(p)
  if p.suffix=='.jsonl':
   selection=select_jsonl(RELAY,p,out,target)
   assert not selection['source_whole_private'],'Unexpected raw field; no automatic redaction'
   files.extend(selection['files']);excerpts.extend(selection['excerpts'])
   jsonls.append({'source_relative':rel(p),**{k:v for k,v in selection.items() if k not in ('files','excerpts','payload')}});return
  if p.suffix=='.json':assert not has_raw_payload(strict_json(raw)),rel(p)
  row,value=whole_record(RELAY,p,out,target);assert raw==value and row['byte_exact'];files.append(row)
 for n,target in cfg['run_mapping'].items():add(run/n,target)
 for n,reason in cfg['explicit_private_run_files'].items():
  b=cap(run/n);private.append({'source_relative':rel(run/n),'source_file_bytes':len(b),'source_file_sha256':digest(b),'reason':reason})
 for n,target in cfg['memory_mapping'].items():add(mem/n,target)
 for n,target in cfg['request_mapping'].items():add(reqdir/n,target)
 add(specpath,'q/spec.json');add(st,'a/statement.md');add(proof,'a/proof.md')
 for i,r in enumerate(spec['append_complete_files'],1):
  p=src(r['path']);add(p,'a/'+str(i).zfill(2)+p.suffix)
 for i,item in enumerate(code,1):add(src(item['original_private']['source_relative']),'a/private'+str(i)+'.py')
 add(original_arithmetic,'a/original.py')
 add(src(cfg['author_binding_relative']),'a/author_binding.json')
 for item in external:
  private.append({'source_relative':rel(HERE/item['snapshot_relative']),'source_file_bytes':item['bytes'],'source_file_sha256':item['sha256'],
   'external_original_absolute':item['original_absolute'],'reason':'Exact whole native session snapshot includes private instructions, raw retrieval and conversation; selected complete operational records only are public.'})
 for i,r in enumerate(session_records,1):
  p=HERE/r['source_snapshot'];row,_=excerpt_record(RELAY,p,cap(p),out,'log/session'+str(i)+'.jsonl',r['start'],r['end'],
    source_first_line=r['source_line'],source_last_line=r['source_line'],complete_jsonl_record=True,record_scope=r['classification'])
  excerpts.append(row)

 log=cap(run/'log.md');banner_end=re.search(rb'(?m)^user\r?$',log).start()
 banner=log[:banner_end];assert banner==cap(HERE/'INITIAL_BANNER.txt')
 session=re.search(rb'(?m)^session id:\s*([0-9a-f-]{36})\s*$',banner).group(1).decode()
 assert session=='01a085e7-a3e1-7243-9594-3b20617bec35'
 assert re.search(rb'(?m)^model:\s*gpt-6-astra\s*$',banner) and re.search(rb'(?m)^reasoning effort:\s*ultra\s*$',banner)
 row,_=excerpt_record(RELAY,run/'log.md',log,out,'log/banner.txt',0,banner_end);excerpts.append(row)
 warnings=list(re.finditer(rb'(?m)^\d{4}-\d\d-\d\dT[^\r\n]+WARN[^\r\n]+after_agent hook failed[^\r\n]*',log))
 assert len(warnings)==2
 first_end=log.find(b'\n',warnings[0].end())+1
 row,_=excerpt_record(RELAY,run/'log.md',log,out,'log/hook.txt',warnings[0].start(),first_end,record_scope='Complete earlier native helper hook failure.');excerpts.append(row)
 footer=log[warnings[-1].start():];token=re.search(rb'(?m)^tokens used\r?\n([0-9,]+)\r?\n',footer)
 assert token and b'os error 206' in footer
 assert strict_json(footer[token.end():].strip())==native
 row,_=excerpt_record(RELAY,run/'log.md',log,out,'log/terminal.txt',warnings[-1].start(),len(log),record_scope='Complete terminal warning, reported token line and final JSON.');excerpts.append(row)
 # The three unescaped historical tracebacks are inside the supplied prompt.
 prompt_end=log.find(suffix.encode(),banner_end)+len(suffix)
 tb=list(re.finditer(rb'(?m)^Traceback \(most recent call last\):',log))
 assert len(tb)==3 and all(m.start()<prompt_end for m in tb)
 assert len({r['export_relative'].casefold() for r in files+excerpts})==len(files)+len(excerpts)
 binding={'candidate':cfg['candidate'],'run_id':cfg['run_id'],'native_session_id':session,
  'configured_model':'gpt-6-astra','configured_effort':'ultra','effective_backend':'UNVERIFIED',
  'request':info(reqdir/'request.json'),'prompt':info(run/'prompt.md'),'response':info(reqdir/'response.raw.json'),
  'author_statement':info(st),'author_full_proof':info(proof),'attachments':attachments,
  'assembled_proof_utf8_bytes':len(assembled.encode()),'assembled_proof_utf8_sha256':digest(assembled.encode()),
  'saved_proof':info(reqdir/'proof.md'),'all_52_initial_input_snapshots_match':True,
  'entire_statement_proof_appendices_and_scope_reconstructed':True,'whole_native_prompt_matches_normalized_request':True,
  'normalization':'Universal LF line endings; only native outer whitespace and optional protocol period are ignored.',
  'transport_started_at_utc':transport['started_at_utc'],'transport_finished_at_utc':transport['finished_at_utc'],
  'root_terminal_observation':ack,'native_verdict':native['verdict'],'native_critical_errors':0,'native_gaps':0,
  'native_manifest_excluded_terminal_log':info(run/'log.md'),'native_footer_reported_tokens':int(token.group(1).replace(b',',b'')),
  'three_tracebacks_are_supplied_history':True,'native_hook_warnings':2,'native_nonzero_command_records':3,
  'helper_writer_preserved_as_complete_actual_event':True,'math_acceptance_by_preparer':False,'original_goal_completed':False}
 inventory=[{'source_relative':n,'bytes':len(b),'sha256':digest(b),'snapshot_relative':'snapshots/f'+str(i).zfill(3)+'.bin'} for i,(n,b) in enumerate(sorted(SOURCES.items()),1)]
 return {'candidate':cfg['candidate'],'run_id':cfg['run_id'],'destination_relative_to_relay':cfg['destination_relative_to_relay'],
  'files':files,'excerpts':excerpts,'private_raw_sources':private,'source_inventory':inventory,
  'jsonl_selection':jsonls,'memory_comparisons':memories,'review_record_counts':counts,
  'run_binding':binding,'manifest_observation':manifest_observation,'source_pdf_manifest':source_manifest,
  'byte_observation':bytes_observation,'complete_code_diff':code_diff,'complete_result_diff':result_diff,'complete_memory_diff':memory_diff,
  'core_binding':core_binding,'external_session_bindings':external,'session_operation_records':session_records,
  'native_statement_records':len(statements),'native_deduction_steps':sum(len(r.get('steps',r.get('deductions',[]))) for r in statements),
  'native_reference_records':len(references),'helper_records':len(helper),
  'public_export_executed':False,'scope':'Mechanical provenance; root owns full mathematical acceptance.'}

META={'export_m81.py':'p/export.py','lossless_export_core.py':'p/core.py','export_spec.json':'p/spec.json',
 'ROOT_TERMINAL_AUTHORIZATION.json':'p/terminal.json','EXPORT_PLAN.json':'p/plan.json','NATIVE_RUN_BINDING.json':'p/run.json',
 'NATIVE_MANIFEST_CHECK.json':'p/manifests.json','BYTE_OBSERVATION.json':'p/bytes.json','CODE_SOURCE.diff':'p/code.diff',
 'MEMORY_SOURCE.diff':'p/memory.diff','CORE_BINDING.json':'p/core.json','CORE_SOURCE.diff':'p/core.diff',
 'SOURCE_SNAPSHOT_BINDING.json':'p/snapshot.json','COUNTS.json':'p/counts.json','README.md':'p/readme.md',
 'SCOPE_AUDIT.md':'p/scope.md','PREPARER_SOURCE.diff':'p/preparer.diff','build_final_spec.py':'p/buildspec.py',
 'RESULT_SOURCE.diff':'p/result.diff','PREP_ATTEMPT_1.json':'p/attempt1.json',
 'export_m81_attempt1.py':'p/attempt1.py','PREP_FIX.diff':'p/fix.diff'}
def payload_for(plan):
 payload=materialize(RELAY,plan['files'],plan['excerpts']);rows=list(plan['files']);out=src(plan['destination_relative_to_relay'])
 for n,target in META.items():
  row,b=whole_record(RELAY,HERE/n,out,target);assert row['byte_exact'] and row['export_relative'] not in payload
  rows.append(row);payload[row['export_relative']]=b
 binding={'destination_relative_to_relay':plan['destination_relative_to_relay'],'candidate':plan['candidate'],'run_id':plan['run_id'],
  'files':rows,'excerpts':plan['excerpts'],'private_raw_sources':plan['private_raw_sources'],
  'scope':'Whole exact safe original records and complete bounded native operational excerpts. Original native files and verdict unchanged. Mathematical acceptance belongs to root.',
  'manifest_bases':'Original RUN and RUN/helper manifests retain original names; EXPORT_CHECKSUMS is relative to this new destination and excludes itself.'}
 payload['EXPORT_BINDING.json']=encoded(binding)
 cfg=jr(HERE/'export_spec.json');p=src(cfg['validator_relative']);assert digest(cap(p))==cfg['validator_sha256']
 spec=importlib.util.spec_from_file_location('m81_pure_validator',p);mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
 checked=mod.check_exports({plan['destination_relative_to_relay']+'/'+n:b for n,b in payload.items()},require_current=False)
 assert checked['complete_selected_binding_rows_checked']==len(rows) and checked['selected_excerpt_rows_checked']==len(plan['excerpts'])
 payload['EXPORT_CHECKSUMS.sha256']=checksum_bytes(payload)
 assert max(len(str(safe(out,n))) for n in payload)<260
 return payload,checked

def main():
 ap=argparse.ArgumentParser();group=ap.add_mutually_exclusive_group();group.add_argument('--check',action='store_true');group.add_argument('--export',action='store_true');ap.add_argument('--reviewed-plan-sha256');args=ap.parse_args()
 plan=collect()
 if not args.check and not args.export:
  assert not (HERE/'EXPORT_PLAN.json').exists(),'Already prepared; preserve existing seal'
  jout('EXPORT_PLAN.json',plan)
  for n,k in [('NATIVE_RUN_BINDING.json','run_binding'),('NATIVE_MANIFEST_CHECK.json','manifest_observation'),('BYTE_OBSERVATION.json','byte_observation'),('CORE_BINDING.json','core_binding')]:jout(n,plan[k])
  put('CODE_SOURCE.diff',plan['complete_code_diff'].encode());put('MEMORY_SOURCE.diff',plan['complete_memory_diff'].encode());put('CORE_SOURCE.diff',b'')
  put('RESULT_SOURCE.diff',plan['complete_result_diff'].encode())
  put('PREP_FIX.diff',diff(cap(HERE/'export_m81_attempt1.py'),cap(HERE/'export_m81.py'),'preparer_attempt1/export_m81.py','final/export_m81.py').encode())
  for r in plan['source_inventory']:
   b=SOURCES[r['source_relative']];assert digest(b)==r['sha256'];put(r['snapshot_relative'],b)
  jout('SOURCE_SNAPSHOT_BINDING.json',{'files':plan['source_inventory'],'external_sessions':plan['external_session_bindings'],
    'scope':'Every actual native/source byte captured after root terminal. External copies are byte-exact terminal native sessions. Hashes do not establish mathematical reading.'})
  jout('COUNTS.json',{'native_run_files':80,'native_whole_files':67,'native_private_files':13,'native_manifests':[78,17],
   'whole_source_records':len(plan['files']),'exact_operational_excerpts':len(plan['excerpts']),
   'private_raw_sources':len(plan['private_raw_sources']),'review_record_counts':plan['review_record_counts'],
   'native_statement_records':plan['native_statement_records'],'native_deduction_steps':plan['native_deduction_steps'],
   'native_reference_records':plan['native_reference_records'],'helper_records':24,'complete_attachments':45,
   'safe_whole_jsonl_files':len(plan['jsonl_selection']),'source_snapshots':len(plan['source_inventory']),
   'memory_snapshot_identical_files':4,'memory_snapshot_exact_prefix_files_with_additions':2,
   'native_nonzero_commands':3,'native_hook_warnings':2,'preparer_solver_calls':0,'public_writes':0})
  old=cap(src('.runtime/c013_m80_verifier_export_prepare/export_m80.py'))
  put('PREPARER_SOURCE.diff',diff(old,cap(HERE/'export_m81.py'),'frozen_M80/export_m80.py','M81/export_m81.py').encode())
  payload,checked=payload_for(plan)
  for n,b in payload.items():put('preview/'+n,b)
  jout('PURE_BINDING_CHECK.json',{'scope':'Private in-memory byte map; no actual public export performed.',**checked})
  checks={'status':'PREPARED_ONLY','whole_statement_full_proof_45_appendices_and_prompt_bound':True,
   'initial_52_input_snapshots_unchanged':True,'both_actual_manifest_writer_bases_verified':True,
   'all_78_and_17_native_manifest_rows_match':True,'all_native_safe_jsonl_whole':True,
   'snapshot_and_live_memory_separately_complete':True,'all_six_extracted_code_extra_LF_comparisons_bound':True,
   'original_private_public_code_compared':True,'three_saved_certificates_equal_as_parsed_json':True,
   'staged_arithmetic_results_equal_and_only_actual_script_hash_differs':True,
   'all_original_failures_preserved':True,'core_unchanged':True,'original_native_records_unchanged':True,
   'scope_audit_is_not_independent_complete_math_acceptance':True,'preview_files':len(payload),
   'maximum_public_windows_path':max(len(str(src(plan['destination_relative_to_relay'])/n)) for n in payload),
   'export_checksum_sha256':digest(payload['EXPORT_CHECKSUMS.sha256']),'export_binding_sha256':digest(payload['EXPORT_BINDING.json']),
   'plan_sha256':digest(cap(HERE/'EXPORT_PLAN.json')),'public_writes':0,'native_or_solver_calls':0}
  jout('ALL_CHECKS.json',checks)
  inventory=sorted(p for p in HERE.rglob('*') if p.is_file() and p.name!='PREPARATION_CHECKSUMS.sha256')
  put('PREPARATION_CHECKSUMS.sha256',''.join(digest(p.read_bytes())+'  '+p.relative_to(HERE).as_posix()+'\n' for p in inventory).encode())
  verify_manifest(RELAY,HERE/'PREPARATION_CHECKSUMS.sha256',HERE)
  print(json.dumps({**checks,'preparation_manifest_sha256':digest(cap(HERE/'PREPARATION_CHECKSUMS.sha256')),'preparation_files':len(inventory)},indent=2));return
 assert plan==jr(HERE/'EXPORT_PLAN.json'),'Actual source or frozen plan drift'
 checked_manifest=verify_manifest(RELAY,HERE/'PREPARATION_CHECKSUMS.sha256',HERE)
 assert {p.relative_to(HERE).as_posix() for p in HERE.rglob('*') if p.is_file() and p.name!='PREPARATION_CHECKSUMS.sha256'}=={r['path'] for r in checked_manifest['rows']}
 for r in plan['source_inventory']:assert cap(HERE/r['snapshot_relative'])==SOURCES[r['source_relative']]
 payload,checked=payload_for(plan)
 assert set(payload)=={p.relative_to(HERE/'preview').as_posix() for p in (HERE/'preview').rglob('*') if p.is_file()}
 assert all(cap(HERE/'preview'/n)==b for n,b in payload.items())
 if args.check:
  print(json.dumps({'all_sources_and_sealed_plan_and_preview_match':True,'files':len(payload),'public_writes':0,'native_or_solver_calls':0,'pure_binding_check':checked},indent=2));return
 assert args.reviewed_plan_sha256==digest(cap(HERE/'EXPORT_PLAN.json')),'Exact reviewed plan SHA required'
 out=src(plan['destination_relative_to_relay']);assert not out.exists(),'No overwrite of existing or partial export'
 out.mkdir(parents=False)
 for n,b in payload.items():
  p=safe(out,n);p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as f:f.write(b)
  assert digest(p.read_bytes())==digest(b)
 assert collect()==plan,'Source drift during root-owned export; preserve actual files'
 verify_manifest(RELAY,out/'EXPORT_CHECKSUMS.sha256',out)
 print(json.dumps({'exported':True,'files':len(payload),'destination_relative':rel(out),'export_checksum_sha256':digest(payload['EXPORT_CHECKSUMS.sha256']),'existing_source_files_modified':False,'native_or_solver_calls':0},indent=2))

if __name__=='__main__':
 if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
 main()
