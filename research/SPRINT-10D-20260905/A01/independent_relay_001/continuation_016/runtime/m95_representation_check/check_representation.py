"""Read-only transport representation audit; no mathematics, model or retry calls."""
from pathlib import Path
from decimal import Decimal
import json,hashlib,datetime,collections,re
R=Path(__file__).resolve().parent;B=R.parent.parent;C=B/'continuation_016';RT=B/'.runtime'
sha=lambda b:hashlib.sha256(b).hexdigest()
cache={};manifest=[]
def raw(p):
 p=Path(p)
 if str(p) not in cache:
  b=p.read_bytes();cache[str(p)]=b;manifest.append({'path':str(p),'length':len(b),'sha256':sha(b)})
 return cache[str(p)]
def text(p):
 # Match the existing submission reader's universal-newline UTF-8-sig behavior.
 return raw(p).decode('utf-8-sig').replace('\r\n','\n').replace('\r','\n')
def pairs(xs):
 d={}
 for k,v in xs:
  assert k not in d,('duplicate JSON key',k)
  d[k]=v
 return d
def reject_constant(x):raise AssertionError(('non-standard JSON constant',x))
def parse(p):return json.loads(raw(p).decode('utf-8-sig'),object_pairs_hook=pairs,parse_float=Decimal,parse_constant=reject_constant)
counts=collections.Counter()
def equal(a,b,path='$'):
 assert type(a) is type(b),(path,'type differs',type(a).__name__,type(b).__name__)
 counts[type(a).__name__]+=1
 if isinstance(a,dict):
  assert list(a)==list(b),(path,'key sequence differs')
  for k in a:equal(a[k],b[k],path+'['+json.dumps(k)+']')
 elif isinstance(a,list):
  assert len(a)==len(b),(path,'list length differs')
  for i,(x,y) in enumerate(zip(a,b)):equal(x,y,path+f'[{i}]')
 else:assert a==b,(path,'scalar differs')

spec1p=C/'runtime/M95_SPEC.json';spec2p=C/'runtime/M95_SPEC_V2.json'
s1=parse(spec1p);s2=parse(spec2p);bindp=C/'complete_cubic_transport_v2/REPRESENTATION_BINDING.json';bind=parse(bindp)
assert {k:v for k,v in s1.items() if k not in ('candidate','append_complete_files','fresh_scope')}=={k:v for k,v in s2.items() if k not in ('candidate','append_complete_files','fresh_scope')}
assert s2['fresh_scope'].startswith(s1['fresh_scope'])
assert s1['candidate']=='M95_complete_cubic' and s2['candidate']=='M95_complete_cubic_v2'
assert len(s1['append_complete_files'])==13 and len(s2['append_complete_files'])==14
orig={};compact_checks=[];code_checks=[]
for i,item in enumerate(s1['append_complete_files']):
 p=B/item['path'];old=raw(p);assert sha(old)==item['sha256'];orig[item['path']]=old
 newitem=s2['append_complete_files'][i];q=B/newitem['path'];new=raw(q);assert sha(new)==newitem['sha256']
 if p.suffix=='.json':
  before=dict(counts);a=parse(p);b=parse(q);equal(a,b)
  binding=next(z for z in bind['complete_json_derivations'] if z['original']==item)
  assert binding['compact']==newitem and binding['original_bytes']==len(old) and binding['compact_bytes']==len(new)
  assert binding['complete_parsed_value_equal'] is True and binding['byte_identical'] is False
  compact_checks.append({'index':i,'original_path':str(p),'original_length':len(old),'original_sha256':sha(old),
   'compact_path':str(q),'compact_length':len(new),'compact_sha256':sha(new),'byte_identical':old==new,
   'complete_type_sensitive_value_equal':True,'same_object_key_order_and_array_order':True,
   'node_counts':{k:counts[k]-before.get(k,0) for k in counts if counts[k]-before.get(k,0)},
   'source_sha256_field':a.get('source_sha256') if isinstance(a,dict) else None})
 else:
  assert item==newitem and old==new
  code_checks.append({'index':i,'path':str(p),'length':len(old),'sha256':sha(old),'same_original_attachment_in_both_requests':True})
assert len(compact_checks)==10 and len(code_checks)==3
assert s2['append_complete_files'][-1]['path']==bindp.relative_to(B).as_posix()
assert s2['append_complete_files'][-1]['sha256']==sha(raw(bindp))

source_checks=[]
for key in ('statement_source','author_source'):
 p=B/s1[key];b=raw(p);assert s1[key]==s2[key] and sha(b)==s1[key+'_sha256']==s2[key+'_sha256']
 source_checks.append({'kind':key,'path':str(p),'length':len(b),'sha256':sha(b),'same_physical_source_and_declared_sha_in_both_specs':True})
assert bind['source_statement_sha256']==s1['statement_source_sha256'] and bind['source_proof_sha256']==s1['author_source_sha256']

# Reconstruct both full transport requests independently from all complete attachments.
transports=[]
for label,spec in [('first',s1),('v2',s2)]:
 root=RT/('c016_m95_transport' if label=='first' else 'c016_m95_transport_v2')
 req=parse(root/'request.json');assert set(req)=={'statement','proof'}
 statement=text(B/spec['statement_source']);proof=text(B/spec['author_source'])
 segments=[]
 for item in spec['append_complete_files']:
  p=B/item['path'];filetext=text(p)
  append='\n\n# Complete accompanying file: '+p.name+'\n\n```'+('python' if p.suffix=='.py' else 'text')+'\n'+filetext+'\n```\n'
  offset=len(proof);proof+=append;segments.append({'path':str(p),'source_sha256':sha(raw(p)),'assembled_character_offset':offset,'appended_character_length':len(append),'complete_source_text_character_length':len(filetext),'complete_text_sha256':sha(filetext.encode())})
 proof+='\n\n# Fresh complete verification boundary\n\n'+spec['fresh_scope']+'\n'
 assert req['statement']==statement==text(root/'statement.md')
 assert req['proof']==proof==text(root/'proof.md')
 transports.append({'label':label,'root':str(root),'request_sha256':sha(raw(root/'request.json')),
  'statement_text_sha256':sha(statement.encode()),'proof_text_sha256':sha(proof.encode()),
  'full_request_reconstruction_equal':True,'statement_chars':len(statement),'proof_chars':len(proof),'full_attachment_segments':segments})
assert transports[0]['statement_text_sha256']==transports[1]['statement_text_sha256']
assert transports[1]['request_sha256']=='3b1d299c8b42ec150e5ec9b94229400fbb55b140b744d7b8bf001d668589e737'

# Read only the old failed log and the two stable native prompts. Never new log/result.
first=RT/'verification/results/20260910T123851Z_41af890810ad'
second=RT/'verification/results/20260910T124101Z_41af890810ad'
assert sorted(p.name for p in first.iterdir())==['log.md','prompt.md']
oldlog=raw(first/'log.md');error=b'Error: turn/start: turn/start failed: Input exceeds the maximum length of 1048576 characters. (code -32602), data: {"input_error_code":"input_too_large","max_chars":1048576,"actual_chars":1073583}'
assert error in oldlog;erroroffset=oldlog.index(error)
assert sha(oldlog)==bind['first_native_log_sha256'] and sha(raw(first/'prompt.md'))==bind['first_native_prompt_sha256']
oldtransport=parse(RT/'c016_m95_transport/TRANSPORT.json');assert oldtransport['error_type']=='HTTPError' and oldtransport['error']=='HTTP Error 500: Internal Server Error'
assert oldtransport['request_sha256']==transports[0]['request_sha256']
prompt_checks=[]
for label,root,stamp in [('first',first,'20260910T123851Z_41af890810ad'),('v2',second,'20260910T124101Z_41af890810ad')]:
 request=parse(RT/('c016_m95_transport' if label=='first' else 'c016_m95_transport_v2')/'request.json')
 expected='Run_id: '+stamp+'. Statement: '+request['statement']+'. Proof:\n'+request['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.'
 actual=text(root/'prompt.md');assert actual==expected
 prompt_checks.append({'label':label,'path':str(root/'prompt.md'),'physical_length':len(raw(root/'prompt.md')),'physical_sha256':sha(raw(root/'prompt.md')),
  'universal_newline_character_count':len(actual),'exact_request_wrapping_verified':True,'cap':1048576,'under_cap':len(actual)<1048576,'margin_characters':1048576-len(actual)})
assert prompt_checks[0]['universal_newline_character_count']==1073583
assert prompt_checks[1]['universal_newline_character_count']==873399
preflight=parse(C/'complete_cubic_transport_v2/PREFLIGHT.json');assert preflight['estimated_exact_prompt_chars']==873399

# Match retained raw certificate hashes and embedded source hashes to original files.
certificate_bindings=[]
codepath=C/'complete_cubic_candidate/original/certify_blocks.py';codehash=sha(raw(codepath))
assert len(raw(codepath))==8671
for z in compact_checks:
 if re.fullmatch(r'block_\d\d_certificate.json',Path(z['original_path']).name):
  a=parse(Path(z['original_path']));b=parse(Path(z['compact_path']));assert a['source_sha256']==b['source_sha256']==codehash
  certificate_bindings.append({'original_certificate_sha256':z['original_sha256'],'compact_certificate_sha256':z['compact_sha256'],'original_source_code_sha256':codehash,'unchanged_embedded_source_sha256':True})
assert len(certificate_bindings)==4

# Hash tools as provenance only; do not import or execute them.
for p in [RT/'prepare_c016_m95_transport_v2.py',RT/'submit_c016_m95_private.py',RT/'submit_c016_m95_private_v2.py']:raw(p)
for rec in manifest:
 p=Path(rec['path']);b=p.read_bytes();assert b==cache[rec['path']];rec['second_read_sha256']=sha(b);rec['unchanged_during_check']=True
report={'status':'M95_COMPLETE_REPRESENTATION_READONLY_CHECK_PASS','checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'scope':'Transport representation and provenance only. No mathematical claim reviewed, native solver/model call/retry/export performed. New native log, output, verdict and session were not read; no new terminal status claimed.',
 'initial_attempt':{'actual_parent_tool':'1c707d','native_run':first.name,'native_log_sha256':sha(oldlog),'native_log_error_byte_offset':erroroffset,'native_log_error_byte_length':len(error),'error_span_sha256':sha(error),'HTTP500_observed_in_saved_transport':True,'rejected_at_turn_start_input_too_large':True,'raw_failure_preserved':True},
 'second_attempt_parent_attestation':{'outer_handle':95563,'start_tool':'99c375','started_at_utc':'2026-09-10T12:41:01.233392Z','request_sha256':transports[1]['request_sha256'],'scope':'Parent supplied start receipt. Initial transport metadata was observed RUNNING in inventory; no later transport state or mathematical result read.'},
 'original_statement_and_assembled_proof_sources':source_checks,'complete_code_attachments':code_checks,
 'compact_json_complete_comparisons':compact_checks,'node_counts_all_json':dict(counts),'certificate_raw_and_code_bindings':certificate_bindings,
 'complete_transport_reconstructions':transports,'actual_stable_native_prompts':prompt_checks,
 'mathematical_source_content_unchanged':True,'JSON_complete_typed_values_and_order_equal':True,
 'representation_changes':'JSON serialization whitespace/escaping and attachment filenames; an additional full representation binding and transport-scope paragraph. Original mathematical statement/proof/code bytes and all original attachment values retained.',
 'source_file_count':len(manifest),'all_source_bytes_unchanged_during_check':True,
 'checker_sha256':sha(Path(__file__).read_bytes())}
(R/'RECEIPT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(R/'SOURCE_HASHES.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(R/'SCOPE.md').write_text('''# M95 representation check only

Both complete transport requests were reconstructed from their exact statements, full assembled proof sources and every complete attachment. Ten compact JSON files were independently parsed with duplicate-key rejection, exact Decimal real-number parsing, exact integers, and recursive type-sensitive comparisons; every scalar, key sequence and array entry agrees. Three code attachments and both original mathematical sources retain their physical source hashes. Four current certificate embedded code hashes still identify the unchanged 8,671-byte code. Original raw certificate hashes remain distinct from compact-derivative hashes.

The old saved HTTP 500 and exact native turn/start input_too_large error are preserved. Its actual stable native prompt is 1,073,583 characters. The new actual stable native prompt is 873,399 characters, 175,177 below the 1,048,576 cap, and matches its full request exactly. This checks length/representation only, not backend acceptance or completion.

No current verifier mathematical output, current native log, verdict or session was read. An initial RUNNING transport metadata record was observed during inventory; no later status is claimed. No mathematics, model call, retry, native execution or export was performed. Only this private check directory was written. Source hashes were reread unchanged. The old native path resolves physically under `.runtime/verification/results/`, not the initially suggested nonexistent `.runtime/nativeverification/results/`.
''',encoding='utf8')
print(json.dumps({'status':report['status'],'source_files':len(manifest),'compact_JSON_files':len(compact_checks),'code_files':len(code_checks),'recursive_nodes':sum(counts.values()),'actual_first_prompt_chars':1073583,'actual_new_prompt_chars':873399,'cap_margin':175177,'receipt_sha256':sha((R/'RECEIPT.json').read_bytes()),'source_hashes_sha256':sha((R/'SOURCE_HASHES.json').read_bytes()),'no_terminal_claim':True},indent=2))
