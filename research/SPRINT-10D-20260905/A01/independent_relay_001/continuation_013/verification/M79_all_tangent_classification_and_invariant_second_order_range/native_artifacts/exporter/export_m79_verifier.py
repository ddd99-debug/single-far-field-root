"""Final M79 verifier evidence preparation; root-owned --export only.
Reads complete final sources. No native call, replay, Git, network or install.
Actual bases: root CHECKSUMS -> RUN, certificate CHECKSUMS -> certificate_audit.
"""
from pathlib import Path
from fractions import Fraction
import argparse,ast,difflib,importlib.util,json,re,sys
sys.dont_write_bytecode=True
from lossless_export_core import *
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
WORK=RELAY/'.runtime/verification'
RUN_ID='20260909T102101Z_580127d1fc57'
RUN=WORK/'results'/RUN_ID
MEM=WORK/'memory'/RUN_ID
AUDIT=RUN/'certificate_audit'
CANDIDATE='M79_all_tangent_classification_and_invariant_second_order_range'
TARGET=RELAY/'continuation_013/verification'/CANDIDATE
OUT=TARGET/'native_artifacts'
SPEC=RELAY/'.runtime/c013_m79_prepare/m79_spec.json'
PRETERMINAL=RELAY/'.runtime/c013_m79_root_read_preterminal'
VALIDATOR=RELAY/'continuation_013/runtime/validate_continuation.py'
REQUEST_SHA='fb9c918ab2796fbc6defa46fec2fa3e60e4d621435c3588ba6e4661263993ee1'
SPEC_SHA='0811e19277897153845d42a5d6468cf4aa174af2117fc9db5c50321ebd8ea13b'
EXPORTER_FILES=['export_m79_verifier.py','lossless_export_core.py','ROOT_TERMINAL_AUTHORIZATION.json',
    'PENDING_RUN_OBSERVATION.json','DRY_RUN.json','NATIVE_RUN_BINDING.json','NATIVE_MANIFEST_OBSERVATION.json',
    'PRETERMINAL_SNAPSHOT_COMPARISON.json','EVIDENCE_RECORD_CHECK.json','EXPORT_SCOPE.md',
    'PREPARATION_LOG.txt','PREPARATION_CHECKSUMS.sha256']

def read(p):return p.read_text(encoding='utf-8-sig')
def jr(p):return strict_json(p.read_bytes())
def sha(p):return digest(p.read_bytes())
def rel(p):return relative(RELAY,p)
def private_put(name,value):
    p=safe(HERE,name)
    with p.open('xb') as f:f.write(encoded(value))

def snapshot_check():
    binding=jr(PRETERMINAL/'READ_SNAPSHOT_BINDING.json');rows=[];diffs=[]
    assert binding['terminal_observed'] is False and binding['acceptance'] is False
    for row in binding['files']:
        old=safe(PRETERMINAL,row['snapshot']);new=safe(RELAY,row['source_relative'])
        a,b=old.read_bytes(),new.read_bytes()
        assert digest(a)==row['sha256'] and len(a)==row['bytes']
        same=a==b
        rec={'snapshot_source_relative':rel(old),'native_source_relative':rel(new),
            'preterminal_sha256':digest(a),'final_sha256':digest(b),
            'preterminal_bytes':len(a),'final_bytes':len(b),'byte_identical':same}
        rows.append(rec)
        if not same:
            d=''.join(difflib.unified_diff(a.decode('utf-8-sig').splitlines(True),b.decode('utf-8-sig').splitlines(True),
                fromfile='preterminal/'+old.name,tofile='final/'+new.name))
            diffs.append({'name':'PRETERMINAL_TO_FINAL_'+new.name+'.diff','text':d})
    assert {Path(r['native_source_relative']).name for r in rows}=={'RESULT.md','verification.json'}
    return {'root_read_snapshot_binding_sha256':sha(PRETERMINAL/'READ_SNAPSHOT_BINDING.json'),
        'comparisons':rows,'all_byte_identical':all(r['byte_identical'] for r in rows),'complete_diffs':diffs,
        'scope':'Actual byte comparison to root retained preterminal reads; not independent mathematical acceptance.'}

def bind_run():
    ack=require_terminal_authorization(HERE);assert ack['run_id']==RUN_ID and ack['candidate']==CANDIDATE
    raw=(TARGET/'request.json').read_bytes();assert digest(raw)==REQUEST_SHA
    request=strict_json(raw);transport=jr(TARGET/'TRANSPORT.json')
    assert transport['state']=='FINISHED' and transport['request_sha256']==REQUEST_SHA
    response_raw=(TARGET/'response.raw.json').read_bytes();response=strict_json(response_raw)
    assert transport['response_sha256']==digest(response_raw)
    assert sha(SPEC)==SPEC_SHA
    spec=jr(SPEC);assert spec['candidate']==CANDIDATE
    st=safe(RELAY,spec['statement_source']);proof=safe(RELAY,spec['author_source'])
    assert sha(st)==spec['statement_source_sha256']==transport['statement_source_sha256']
    assert sha(proof)==spec['author_source_sha256']==transport['author_source_sha256']
    assert spec['append_complete_files']==transport['appended_files']
    assembled=read(proof)
    for item in spec['append_complete_files']:
        p=safe(RELAY,item['path']);assert sha(p)==item['sha256']
        assembled+='\n\n# Complete accompanying file: '+p.name+'\n\n```'+('python' if p.suffix=='.py' else 'text')+'\n'+read(p)+'\n```\n'
    assembled+='\n\n# Fresh complete verification boundary\n\n'+spec['fresh_scope']+'\n'
    assert request['statement']==read(st) and request['proof']==assembled
    assert read(TARGET/'statement.md')==request['statement'] and read(TARGET/'proof.md')==request['proof']
    norm=lambda x:x.replace('\r\n','\n').replace('\r','\n').strip()
    prompt=read(RUN/'prompt.md');prefix='Run_id: '+RUN_ID+'. Statement:';assert prompt.startswith(prefix)
    s,p=prompt[len(prefix):].split('Proof:',1);n=norm(request['statement'])
    assert norm(s).startswith(n) and norm(s)[len(n):].strip() in ('','.')
    suffix='Use AGENTS.md to verify the above proof for the statement.'
    assert suffix in p and norm(p.rsplit(suffix,1)[0])==norm(request['proof'])
    native=jr(RUN/'verification.json');assert native==response
    pending=jr(HERE/'PENDING_RUN_OBSERVATION.json')
    assert pending['run_id']==RUN_ID and pending['request_sha256']==REQUEST_SHA
    assert pending['native_prompt_sha256']==sha(RUN/'prompt.md')
    log=(RUN/'log.md').read_bytes();end=re.search(rb'(?m)^user\r?$',log).start();banner=log[:end]
    assert len(banner)==pending['banner_prefix_observation']['prefix_bytes']
    assert digest(banner)==pending['banner_prefix_observation']['prefix_sha256']
    bt=banner.decode('utf-8-sig');session=re.search(r'(?m)^session id:\s*([0-9a-f-]{36})\s*$',bt).group(1)
    assert session==pending['banner_prefix_observation']['session_id']
    assert re.search(r'(?m)^model:\s*gpt-6-astra\s*$',bt)
    assert re.search(r'(?m)^reasoning effort:\s*ultra\s*$',bt)
    report=native['verification_report']
    return {'candidate':CANDIDATE,'run_id':RUN_ID,'native_session_id':session,
        'request_sha256':REQUEST_SHA,'native_prompt_sha256':sha(RUN/'prompt.md'),
        'saved_response_sha256':digest(response_raw),'native_verdict_sha256':sha(RUN/'verification.json'),
        'transport_sha256':sha(TARGET/'TRANSPORT.json'),'source_spec_sha256':SPEC_SHA,
        'source_statement_sha256':spec['statement_source_sha256'],'source_proof_sha256':spec['author_source_sha256'],
        'all_35_complete_append_hashes_matched':len(spec['append_complete_files'])==35,
        'complete_request_reconstructed_from_bound_spec':True,'saved_response_equals_native_json':True,
        'request_statement_proof_prompt_binding':True,'normalization':'CRLF/CR to LF and outer whitespace; optional native statement protocol period only',
        'configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','effective_backend':'UNVERIFIED',
        'transport_finished_at_utc':transport['finished_at_utc'],'observed_native_verdict':native['verdict'],
        'observed_native_critical_errors':len(report['critical_errors']),'observed_native_gaps':len(report['gaps']),
        'private_terminal_log_sha256':digest(log),'private_terminal_log_bytes':len(log),
        'banner_byte_end_exclusive':end,'mathematical_acceptance_by_exporter':False,
        'scope':'Mechanical binding of the entire normalized scoped request and actual response; root independently owns mathematical acceptance. Original fixed-plane Goal is not completed.'}

def ball(s):
    m=re.fullmatch(r'\[([^\[\]]+?) \+/- ([^\[\]]+?)\]',s)
    if m:
        mid,rad=map(Fraction,m.groups());assert rad>=0;return mid-rad,mid+rad
    q=Fraction(s);return q,q

def evidence_check():
    extraction=jr(AUDIT/'EXTRACTION_MANIFEST.json');assert extraction['packet_sha256']==sha(RUN/'prompt.md')
    promptlines=read(RUN/'prompt.md').splitlines();extracted=[]
    for r in extraction['files']:
        start,end=r['prompt_lines'];value=('\n'.join(promptlines[start-1:end])+'\n').encode()
        p=safe(AUDIT,r['path']);assert digest(value)==r['normalized_sha256'] and p.read_bytes()==value
        extracted.append({'path':r['path'],'bytes':len(value),'sha256':digest(value),'prompt_lines':[start,end]})
    assert len(extracted)==15
    compact=jr(AUDIT/'submitted/COMPACT_INVERSE_CERTIFICATE.json')
    rowdata=jr(AUDIT/'ALL_8253_ROW_COMPARISONS.json')['rows'];assert len(rowdata)==8253
    expected=[]
    for p,record in enumerate(compact['records']):
        assert record['p']==p
        for parity,block in enumerate(record['blocks']):
            first=p+2+parity;indices=list(range(first,130,2))
            assert block['first']==first and block['last']==indices[-1]
            assert len(indices)==len(block['strict_integer_upper_bounds'])
            for offset,(j,n) in enumerate(zip(indices,block['strict_integer_upper_bounds'])):
                expected.append((p,parity,first,j,offset,n))
    assert len(expected)==8253
    for row,key in zip(rowdata,expected):
        assert tuple(row[k] for k in ['p','parity_offset','first','angular_index','row_offset','strict_integer_upper_bound'])==key
        assert row['independent_strict_comparison'] and row['replayed_strict_comparison'] and row['enclosures_overlap']
        a,b=ball(row['independent_row_sum_enclosure']),ball(row['replay_row_enclosure'])
        assert a[1]<key[-1] and b[1]<key[-1] and max(a[0],b[0])<=min(a[1],b[1])
    extra=jr(AUDIT/'FIRST_ORDER_AND_SIDE_ROW_COMPARISONS.json');assert len(extra)==256
    assert all(r['strictly_below_1000'] and r['overlaps_submitted_ball'] and ball(r['independent_ball'])[1]<1000 for r in extra)
    nr=jr(AUDIT/'NUMERICAL_AUDIT.json');assert nr['row_construction_precision']==1024
    comparisons=[]
    for r in nr['replay_comparisons']:
        a,b=jr(safe(AUDIT,r['submitted'])),jr(safe(AUDIT,r['replayed']))
        for k,values in r['ignored_nonmathematical_fields'].items():assert [a.pop(k,None),b.pop(k,None)]==values
        assert a==b;comparisons.append({'submitted':r['submitted'],'replayed':r['replayed'],'all_math_fields_equal':True})
    scan=jr(AUDIT/'audit/scan_1024/RESCALED_DEFECT_SCAN.json')
    summary=jr(AUDIT/'audit/scan_1024/SCAN_ANALYSIS.json');oldsummary=jr(AUDIT/'audit/scan_1024/SUBMITTED_SCAN_ANALYSIS.json')
    freshhash=summary.pop('source_sha256');oldhash=oldsummary.pop('source_sha256');assert summary==oldsummary
    assert freshhash==sha(AUDIT/'audit/scan_1024/RESCALED_DEFECT_SCAN.json')
    assert scan['N']==1024 and scan['precision_bits']==12288 and scan['last_mode']==700
    assert [r['l'] for r in scan['rows']]==list(range(2,701))
    assert [r['l'] for r in scan['ratios']]==list(range(100,699))
    for r in scan['rows']:
        a,b=ball(r['defect']);assert r['defect_excludes_zero'] and (b<0 or a>0)
    negatives=[]
    for r in scan['ratios']:
        a,b=ball(r['Q_signed_factorial_ratio']);assert r['available'] and (b<-1 or a>1)
        if b<0:negatives.append(r['l'])
        if r['l']%2:assert 50<a and b<100
    assert negatives==[560]
    comparison=jr(AUDIT/'SCAN_COMPARISON.json');assert comparison['fresh_scan_hash']==freshhash and comparison['historical_scan_hash_as_supplied']==oldhash
    oldengine=read(AUDIT/'audit/scan_1024/SUBMITTED_DERIVED_FINITE_ENGINE.py')
    newengine=read(AUDIT/'audit/scan_1024/DERIVED_FINITE_ENGINE.py')
    norm=lambda x:'\n'.join(s for s in x.splitlines() if not s.startswith('base=Path(')).rstrip()
    assert norm(oldengine)==norm(newengine)
    d=''.join(difflib.unified_diff(oldengine.splitlines(True),newengine.splitlines(True),fromfile='submitted_engine',tofile='fresh_private_engine'))
    assert d==read(AUDIT/'SCAN_ENGINE_DIFF.diff')
    bindingruns=jr(RUN/'BINDING_CHECK_RUNS.json');assert [r['exit_code'] for r in bindingruns]==[1,0]
    attempts=jr(AUDIT/'SCAN_COMPARISON_ATTEMPT1.json');assert attempts['solver_exit_code']==attempts['analyzer_exit_code']==0 and attempts['mathematical_failure'] is False
    runs=jr(AUDIT/'REPLAY_RUNS.json');scanruns=jr(AUDIT/'SCAN_REPLAY_RUNS.json')
    assert len(runs)==7 and all(r['exit_code']==0 for r in runs)
    assert len(scanruns)==2 and all(r['exit_code']==0 for r in scanruns)
    for r in runs:
        for stream in ['stdout','stderr']:assert (AUDIT/'logs'/(r['stem']+'.'+stream+'.txt')).is_file()
    return {'complete_15_prompt_extractions_byte_exact':True,'extracted_sources':extracted,
        'complete_8253_serialized_rows_exactly_ordered_and_strict_bounds_checked':True,
        'additional_serialized_rows_checked':256,'native_matrix_precision_as_source_and_record':1024,
        'replay_data_comparisons':comparisons,'reported_native_replay_exit_codes':[r['exit_code'] for r in runs],
        'reported_native_scan_exit_codes':[r['exit_code'] for r in scanruns],
        'fresh_scan_rows_read':699,'fresh_scan_ratios_read':599,'negative_Q_indices':negatives,
        'fresh_scan_entire_file_sha256':freshhash,'historical_scan_hash_not_claimed_as_read_by_native':oldhash,
        'scan_summary_math_fields_equal':True,'exact_engine_diff_reconstructed':True,
        'retained_statement_binding_exit_codes':[1,0],'derived_engine_metadata_failure_preserved':True,
        'preparer_ran_matrix_or_scan_or_native':False,
        'scope':'Complete source/output binding and exact rational checks of serialized records. Native code and outputs document independent replays; this preparer did not rerun them and does not accept the mathematical theorem.'}

def collect():
    require_terminal_authorization(HERE)
    binding=bind_run();snapshots=snapshot_check();evidence=evidence_check()
    # These two explicit bases follow the complete actual finalizer scripts.
    main=verify_manifest(RELAY,RUN/'CHECKSUMS.sha256',RUN)
    nested=verify_manifest(RELAY,AUDIT/'CHECKSUMS.sha256',AUDIT)
    all_found={rel(p) for p in RUN.rglob('CHECKSUMS.sha256')}
    assert all_found=={m['manifest_relative'] for m in [main,nested]}
    graph=check_manifest_graph([main,nested])
    actual={rel(p) for p in RUN.rglob('*') if p.is_file() and p.name!='log.md' and p!=RUN/'CHECKSUMS.sha256'}
    assert actual=={r['source_relative'] for r in main['rows']}
    assert {rel(p) for p in AUDIT.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256'}=={r['source_relative'] for r in nested['rows']}
    frozen={r['source_relative'] for r in main['rows']}
    snapshot_rows=[]
    for p in sorted((RUN/'review_records').glob('*.jsonl')):
        source=MEM/p.name;assert source.read_bytes()==p.read_bytes()
        snapshot_rows.append({'memory_source_relative':rel(source),'frozen_snapshot_relative':rel(p),
            'sha256':sha(p),'bytes':p.stat().st_size,'byte_identical':True,'jsonl_records':len([r for r in jsonl_records(p.read_bytes()) if not r['blank']])})
    assert len(snapshot_rows)==5
    final=jr(RUN/'FINAL_ARTIFACT_CHECK.json');assert final['verification_output_sha256']==sha(RUN/'verification.json')
    assert final['helper_manifest_entries_verified']==nested['count']
    assert {Path(r['memory_source_relative']).stem:r['jsonl_records'] for r in snapshot_rows}==final['review_record_counts']
    files=[];excerpts=[];excluded=[];jsonl=[]
    def omit(p,why):
        excluded.append({'source_relative':rel(p),'source_file_sha256':sha(p),'source_file_bytes':p.stat().st_size,'reason':why})
    def add(p,desired):
        if p.suffix=='.jsonl':
            s=select_jsonl(RELAY,p,OUT,desired)
            files.extend(s['files']);excerpts.extend(s['excerpts'])
            jsonl.append({'source_relative':rel(p),**{k:v for k,v in s.items() if k not in ['files','excerpts','payload']}})
            if s['source_whole_private']:omit(p,'Mixed or excerpt-selected JSONL: complete safe lines only; all raw-result lines stay private inside full original hash.')
            return
        if p.suffix=='.json' and has_raw_payload(jr(p)):
            omit(p,'Original JSON contains raw search/tool payload; no redaction is represented as a complete original.');return
        assert p.suffix.lower() in {'.md','.mmd','.py','.json','.sha256','.txt','.diff','.log'},str(p)
        row,_=whole_record(RELAY,p,OUT,desired);files.append(row)
    for p in sorted(RUN.rglob('*')):
        if not p.is_file():continue
        n=p.relative_to(RUN).as_posix()
        if p.name=='log.md':omit(p,'Whole raw native conversation stays private; only exact initial banner and all visible actual traceback blocks are exported as bounded byte excerpts.')
        elif p.suffix.lower() in {'.pdf','.png','.jpg','.html'}:
            assert n.startswith('references/');omit(p,'Complete third-party primary PDF/rendered pages remain private. Full hash and authored complete source-use/derivation records are exported.')
        else:add(p,n)
    for p in sorted(MEM.iterdir()):
        if p.is_file():add(p,'memory/'+p.name)
    add(PRETERMINAL/'READ_SNAPSHOT_BINDING.json','root_read/READ_SNAPSHOT_BINDING.json')
    log=(RUN/'log.md').read_bytes()
    banner,_=excerpt_record(RELAY,RUN/'log.md',log,OUT,'native_banner.log.txt',0,binding['banner_byte_end_exclusive'])
    excerpts.append(banner);failures=[];pos=0
    while True:
        start=log.find(b'Traceback (most recent call last):',pos)
        if start<0:break
        stop=log.find(b'\n\n',start)
        assert 0<stop-start<8000,'Review any unusually large traceback extent.'
        block=log[start:stop+1];assert b'Error' in block
        name='native_failures/traceback_'+str(len(failures)+1).zfill(3)+'.log.txt'
        row,_=excerpt_record(RELAY,RUN/'log.md',log,OUT,name,start,stop+1,
            record_scope='Complete actual traceback only; next native transcript item excluded.')
        excerpts.append(row);failures.append(row);pos=stop
    assert len(failures)==3
    assert b'IndexError: list index out of range' in log[failures[1]['source_start_byte']:failures[1]['source_end_byte_exclusive']]
    assert len({r['export_relative'].casefold() for r in files+excerpts})==len(files)+len(excerpts)
    assert frozen<={r['source_relative'] for r in files}|{r['source_relative'] for r in excluded}
    assert all(any(r['source_relative']==rel(MEM/name) for r in files) for name in ['statement_checks.jsonl','failed_checks.jsonl','reference_checks.jsonl'])
    binding.update(main_manifest_rows=main['count'],certificate_manifest_rows=nested['count'],
        all_native_manifests_match=True,all_five_memory_snapshots_byte_exact=True)
    observation={'main_manifest':main,'certificate_manifest':nested,'all_discovered_manifests_checked':True,
        'manifest_graph':graph,'memory_snapshot_comparisons':snapshot_rows,
        'memory_meta_not_native_frozen':True,
        'writers':[{'source_relative':rel(p),'sha256':sha(p)} for p in [RUN/'finalize_verification_artifacts.py',AUDIT/'finalize_audit.py',AUDIT/'refresh_checksums.py']],
        'noncyclic':'Root manifest is relative to run and includes certificate_audit/CHECKSUMS. Nested manifest is relative to certificate_audit. Neither contains itself or a reverse edge. Complete live log is excluded. Original manifests copied unchanged.'}
    return {'candidate':CANDIDATE,'run_id':RUN_ID,'destination_relative_to_relay':rel(OUT),'files':files,'excerpts':excerpts,
        'excluded_private_files':excluded,'complete_jsonl_selection':jsonl,'native_traceback_excerpts':failures,
        'run_binding':binding,'manifest_observation':observation,'preterminal_snapshot_comparison':snapshots,
        'evidence_record_check':evidence,'validator_sha256':sha(VALIDATOR),
        'top_level_summary_copies':[{'source_relative':rel(HERE/name),'export_relative_to_relay':rel(TARGET/name),
            'sha256':digest(encoded(value)),'bytes':len(encoded(value))} for name,value in
            [('NATIVE_RUN_BINDING.json',binding),('NATIVE_MANIFEST_OBSERVATION.json',observation)]],
        'public_export_executed':False,'native_request_submitted':False,'native_or_certificate_replay_executed':False,
        'original_mathematical_goal_completed':False,
        'export_scope':'All selected full original audit/replay/code/docs/JSON/log records, entire safe reference/statement/failed JSONL and exact banner/traceback excerpts. Complete primary PDFs/renderings and raw conversation stay private. Mathematical acceptance belongs to root.'}

def summary_payload(plan):
    payload={};rows=[]
    for r in plan['top_level_summary_copies']:
        source=safe(RELAY,r['source_relative']);raw=source.read_bytes()
        assert digest(raw)==r['sha256'] and len(raw)==r['bytes']
        target=safe(RELAY,r['export_relative_to_relay']);assert target.parent==TARGET.resolve()
        name=target.name;payload[name]=raw
        rows.append({'source_relative':rel(source),'export_relative':name,'source_sha256':digest(raw),
            'export_sha256':digest(raw),'bytes':len(raw),'byte_exact':True})
    payload['EXPORT_BINDING.json']=encoded({'destination_relative_to_relay':rel(TARGET),'files':rows,'excerpts':[],
        'scope':'Exact copies of two controller-authored native-binding summaries; this metadata copy is not mathematical acceptance. Existing request/proof/response files are untouched.'})
    return payload

def final_payload(plan,include_preparation):
    payload=materialize(RELAY,plan['files'],plan['excerpts']);rows=list(plan['files'])
    if include_preparation:
        for name in EXPORTER_FILES:
            p=HERE/name;row,raw=whole_record(RELAY,p,OUT,'exporter/'+name)
            assert row['export_relative'] not in payload;payload[row['export_relative']]=raw;rows.append(row)
    bind={'destination_relative_to_relay':rel(OUT),'candidate':CANDIDATE,'files':rows,'excerpts':plan['excerpts'],
        'excluded_private_files':plan['excluded_private_files'],'scope':plan['export_scope'],
        'source_manifest_bases':'RUN for native root manifest; certificate_audit for its nested manifest. Complete final memory is separately hash-bound and five copied review records are native-frozen.',
        'noncyclic':'EXPORT_CHECKSUMS excludes itself; this binding does not hash its enclosing manifest.'}
    payload['EXPORT_BINDING.json']=encoded(bind)
    s=importlib.util.spec_from_file_location('m79_final_export_validator',VALIDATOR)
    v=importlib.util.module_from_spec(s);sys.modules[s.name]=v;s.loader.exec_module(v)
    supplied={rel(OUT)+'/'+n:b for n,b in payload.items()}
    if include_preparation:supplied.update({rel(TARGET)+'/'+n:b for n,b in summary_payload(plan).items()})
    check=v.check_exports(supplied,require_current=False)
    assert check['complete_selected_binding_rows_checked']==len(rows)+(2 if include_preparation else 0)
    assert check['selected_excerpt_rows_checked']==len(plan['excerpts'])
    payload['EXPORT_CHECKSUMS.sha256']=checksum_bytes(payload)
    assert max(len(str(safe(OUT,n))) for n in payload)<260
    return payload,check

def main():
    parser=argparse.ArgumentParser();m=parser.add_mutually_exclusive_group()
    m.add_argument('--check',action='store_true');m.add_argument('--export',action='store_true');args=parser.parse_args()
    require_terminal_authorization(HERE);plan=collect()
    if not args.check and not args.export:
        private_put('DRY_RUN.json',plan)
        for name,key in [('NATIVE_RUN_BINDING.json','run_binding'),('NATIVE_MANIFEST_OBSERVATION.json','manifest_observation'),
                         ('PRETERMINAL_SNAPSHOT_COMPARISON.json','preterminal_snapshot_comparison'),('EVIDENCE_RECORD_CHECK.json','evidence_record_check')]:
            private_put(name,plan[key])
        for d in plan['preterminal_snapshot_comparison']['complete_diffs']:
            with safe(HERE,d['name']).open('x',encoding='utf-8',newline='\n') as f:f.write(d['text'])
        payload,check=final_payload(plan,False)
        print(json.dumps({'prepared_only':True,'whole_native_and_root_files':len(plan['files']),'native_excerpts':len(plan['excerpts']),
            'main_manifest_rows':plan['run_binding']['main_manifest_rows'],'certificate_manifest_rows':plan['run_binding']['certificate_manifest_rows'],
            'actual_native_traceback_excerpts':3,'preterminal_final_bytes_identical':plan['preterminal_snapshot_comparison']['all_byte_identical'],
            'isolated_validator':check,'public_writes':0,'verifier_or_replay_calls':0}));return
    assert plan==jr(HERE/'DRY_RUN.json'),'Final native state or reviewed mapping drifted.'
    verify_manifest(RELAY,HERE/'PREPARATION_CHECKSUMS.sha256',HERE)
    payload,check=final_payload(plan,True)
    if args.check:
        print(json.dumps({'all_sources_and_preparation_match':True,'planned_export_files':len(payload),
            'maximum_public_path':max(len(str(safe(OUT,n))) for n in payload),'validator':check,'public_writes':0}));return
    assert not OUT.exists(),'One-shot export preserves existing or partial destination.'
    summaries=summary_payload(plan)
    for name in summaries:assert not (TARGET/name).exists()
    OUT.mkdir()
    for name,raw in payload.items():
        p=safe(OUT,name);p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(raw)
        assert sha(p)==digest(raw)
    for name,raw in summaries.items():
        with (TARGET/name).open('xb') as f:f.write(raw)
    assert collect()==plan,'Source drift during export; preserve result for review.'
    verify_manifest(RELAY,OUT/'EXPORT_CHECKSUMS.sha256',OUT)
    print(json.dumps({'exported':True,'run_id':RUN_ID,'total_files':len(payload),
        'export_checksum_sha256':digest(payload['EXPORT_CHECKSUMS.sha256']),'new_summary_files':2,'new_top_level_binding_files':1,
        'native_or_replay_calls':0,'existing_request_response_modified':False}))

if __name__=='__main__':main()
