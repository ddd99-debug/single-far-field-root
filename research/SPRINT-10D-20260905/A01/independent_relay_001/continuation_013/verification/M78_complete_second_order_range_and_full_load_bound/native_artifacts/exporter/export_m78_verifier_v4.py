"""M78-only lossless verifier evidence exporter: prepare by default, root --export.

No verifier, Git, network, certificate execution, or frozen-source modification.
Main manifest paths resolve from verification workspace; nested replay paths
resolve from replay. Raw primary sources and search responses remain private.
"""
from pathlib import Path
import argparse, hashlib, importlib.util, json, re, sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
WORK=RELAY/'.runtime/verification'
RUN_ID='20260909T091155Z_c41ea51076f1'
RUN=WORK/'results'/RUN_ID
MEM=WORK/'memory'/RUN_ID
CANDIDATE='M78_complete_second_order_range_and_full_load_bound'
TARGET=RELAY/'continuation_013/verification'/CANDIDATE
OUT=TARGET/'native_artifacts'
VALIDATOR=RELAY/'continuation_013/runtime/validate_continuation.py'
SPEC=RELAY/'.runtime/c013_m78_prepare/m78_spec.json'
REQUEST_SHA='fb7af38ccb3f2567856d25e633e88b87c68b0d14f421c68d0f325da4a4e8aa86'

def sha(raw): return hashlib.sha256(raw).hexdigest()
def read(p): return p.read_text(encoding='utf-8-sig')
def encode(value): return (json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def relative(p): return p.resolve().relative_to(RELAY.resolve()).as_posix()
def safe(base,name):
    assert isinstance(name,str) and name and ':' not in name and '\\' not in name
    assert all(x not in ('','.','..') for x in name.split('/'))
    p=(base/name).resolve(); assert p.is_relative_to(base.resolve()); return p
def has_raw_result(value):
    if isinstance(value,dict): return 'raw_result' in value or any(has_raw_result(v) for v in value.values())
    if isinstance(value,list): return any(has_raw_result(v) for v in value)
    return False

def load_validator():
    spec=importlib.util.spec_from_file_location('m78_export_validator_v4',VALIDATOR)
    mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
    return mod

def check_manifest(path,base):
    rows=[];seen=set()
    for line in read(path).splitlines():
        assert len(line)>=67 and line[64:66]=='  '
        expected,name=line[:64],line[66:]
        assert re.fullmatch('[0-9a-f]{64}',expected) and name not in seen;seen.add(name)
        p=safe(base,name);raw=p.read_bytes();assert sha(raw)==expected
        assert p.resolve()!=path.resolve(),'Self-referencing manifest.'
        rows.append({'path':name,'source_relative':relative(p),'expected':expected,
                     'actual':sha(raw),'bytes':len(raw),'match':True})
    assert rows
    return {'manifest_relative':relative(path),'base_relative_to_relay':relative(base),
            'native_manifest_sha256':sha(path.read_bytes()),'rows':rows,'count':len(rows),'all_match':True}

def run_binding():
    request_bytes=(TARGET/'request.json').read_bytes();assert sha(request_bytes)==REQUEST_SHA
    request=json.loads(request_bytes)
    transport=json.loads(read(TARGET/'TRANSPORT.json'))
    response_bytes=(TARGET/'response.raw.json').read_bytes();response=json.loads(response_bytes)
    assert transport['state']=='FINISHED' and transport['request_sha256']==REQUEST_SHA
    assert transport['response_sha256']==sha(response_bytes)
    spec=json.loads(read(SPEC));assert spec['candidate']==CANDIDATE
    st=safe(RELAY,spec['statement_source']);proof=safe(RELAY,spec['author_source'])
    assert sha(st.read_bytes())==spec['statement_source_sha256']==transport['statement_source_sha256']
    assert sha(proof.read_bytes())==spec['author_source_sha256']==transport['author_source_sha256']
    assert spec['append_complete_files']==transport['appended_files']
    assembled=read(proof)
    for item in spec['append_complete_files']:
        p=safe(RELAY,item['path']);assert sha(p.read_bytes())==item['sha256']
        assembled+='\n\n# Complete accompanying file: '+p.name+'\n\n```'+('python' if p.suffix=='.py' else 'text')+'\n'+read(p)+'\n```\n'
    assembled+='\n\n# Fresh complete verification boundary\n\n'+spec['fresh_scope']+'\n'
    assert request['statement']==read(st) and request['proof']==assembled
    assert read(TARGET/'statement.md')==request['statement'] and read(TARGET/'proof.md')==request['proof']
    norm=lambda s:s.replace('\r\n','\n').replace('\r','\n').strip()
    prompt=read(RUN/'prompt.md');assert prompt.startswith('Run_id: '+RUN_ID+'. Statement:')
    body=prompt.split('Statement:',1)[1];stext,ptext=body.split('Proof:',1)
    stext=norm(stext);assert stext.startswith(norm(request['statement']))
    assert stext[len(norm(request['statement'])):].strip() in ('','.')
    assert norm(ptext.rsplit('Use AGENTS.md to verify the above proof for the statement.',1)[0])==norm(request['proof'])
    native=json.loads(read(RUN/'verification.json'));assert native==response
    metadata=json.loads(read(RUN/'AUDIT_METADATA.json'))
    assert metadata['input_sha256']==sha((RUN/'prompt.md').read_bytes())
    assert metadata['verification_sha256']==sha((RUN/'verification.json').read_bytes())
    assert native['verdict']=='correct' and not native['verification_report']['critical_errors'] and not native['verification_report']['gaps']
    raw=(RUN/'log.md').read_bytes();banner_end=re.search(rb'(?m)^user\r?$',raw).start()
    banner=raw[:banner_end];banner_text=banner.decode('utf-8-sig')
    session=re.search(r'(?m)^session id:\s*([0-9a-f-]{36})\s*$',banner_text)
    assert session and re.search(r'(?m)^model:\s*gpt-6-astra\s*$',banner_text)
    assert re.search(r'(?m)^reasoning effort:\s*ultra\s*$',banner_text)
    binding={'candidate':CANDIDATE,'run_id':RUN_ID,'native_session_id':session.group(1),
             'model_banner':'gpt-6-astra','reasoning_effort_banner':'ultra','effective_backend':'UNVERIFIED',
             'request_sha256':REQUEST_SHA,'native_prompt_sha256':sha((RUN/'prompt.md').read_bytes()),
             'saved_response_sha256':sha(response_bytes),'native_verdict_sha256':sha((RUN/'verification.json').read_bytes()),
             'transport_sha256':sha((TARGET/'TRANSPORT.json').read_bytes()),
             'private_terminal_log_sha256':sha(raw),'private_terminal_log_bytes':len(raw),
             'saved_response_equals_native_json':True,'complete_request_reconstructed_from_bound_author_spec':True,
             'exact_request_statement_proof_prompt_binding':True,
             'normalization':'CRLF/CR to LF and outer whitespace; optional native Statement protocol period only',
             'verdict':native['verdict'],'critical_errors':0,'gaps':0,
             'source_statement_sha256':spec['statement_source_sha256'],'source_proof_sha256':spec['author_source_sha256'],
             'source_spec_sha256':sha(SPEC.read_bytes()),'transport_finished_at_utc':transport['finished_at_utc'],
             'scope':'Complete submitted scoped statement only. No original Goal completion, nonlinear endpoint, or Lean claim.'}
    return binding,banner_end

def short_name(desired,ordinal):
    candidate=desired
    if len(str(OUT/candidate))>=248:
        p=Path(desired)
        stem=p.stem[:25];suffix=p.suffix
        candidate='s/'+str(ordinal).zfill(3)+'_'+sha(desired.encode())[:8]+'_'+stem+suffix
    assert len(str(OUT/candidate))<260,'Destination remains too long: '+candidate
    return candidate

def collect():
    # Explicitly instantiate the actual finalizer bases, not v3's run-relative assumption.
    main=check_manifest(RUN/'CHECKSUMS.sha256',WORK)
    nested=check_manifest(RUN/'replay/CHECKSUMS.sha256',RUN/'replay')
    actual_manifests={relative(p) for p in RUN.rglob('CHECKSUMS.sha256')}
    assert actual_manifests=={relative(RUN/'CHECKSUMS.sha256'),relative(RUN/'replay/CHECKSUMS.sha256')}
    expected_static={relative(p) for base in [RUN,MEM] for p in base.rglob('*')
                     if p.is_file() and p!=RUN/'CHECKSUMS.sha256' and p.name not in {'log.md','native.log','run_status.json'}}
    assert {x['source_relative'] for x in main['rows']}==expected_static
    assert {x['source_relative'] for x in nested['rows']}=={relative(p) for p in (RUN/'replay').rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256'}
    # The root manifest contains the nested manifest; neither points back to the root.
    assert relative(RUN/'replay/CHECKSUMS.sha256') in expected_static
    binding,banner_end=run_binding()
    files=[];excerpts=[];excluded=[];ordinal=0
    def whole(p,desired):
        nonlocal ordinal
        raw=p.read_bytes();raw.decode('utf-8-sig')
        if p.suffix=='.json': assert not has_raw_result(json.loads(raw)),str(p)
        if p.suffix=='.jsonl':
            for line in raw.splitlines():
                if line.strip(): assert not has_raw_result(json.loads(line)),str(p)
        if p.suffix=='.log':desired+='.txt'
        ordinal+=1;target=short_name(desired,ordinal)
        files.append({'source_relative':relative(p),'export_relative':target,
                      'original_relative_path':desired,'source_sha256':sha(raw),'export_sha256':sha(raw),
                      'bytes':len(raw),'byte_exact':True,'path_shortened':target!=desired})
    def omit(p,reason):
        raw=p.read_bytes();excluded.append({'source_relative':relative(p),'source_file_sha256':sha(raw),
                                           'source_file_bytes':len(raw),'reason':reason})
    for p in sorted(RUN.rglob('*')):
        if not p.is_file():continue
        name=p.relative_to(RUN).as_posix()
        if name.startswith('primary_sources/'):
            omit(p,'Third-party PDF, extracted relevant/full text, or rendered primary-source page. Retained private; whole-file hash and authored reading/applicability records are exported.')
        elif p.name in ('log.md','native.log','run_status.json'):
            omit(p,'Complete runtime conversation remains private; only the initial native banner is a bounded byte-exact excerpt.')
        else:
            assert p.suffix.lower() in {'.md','.mmd','.json','.jsonl','.sha256','.py','.log','.txt'},str(p)
            whole(p,name)
    for p in sorted(MEM.iterdir()):
        if not p.is_file():continue
        if p.name!='reference_checks.jsonl':whole(p,'memory/'+p.name)
    ref=MEM/'reference_checks.jsonl';raw=ref.read_bytes();offset=0;safe_lines=[];private_lines=[]
    for number,line in enumerate(raw.splitlines(keepends=True),1):
        record=json.loads(line)
        if has_raw_result(record):private_lines.append(number)
        else:
            desired='references/reference_check_line_'+str(number).zfill(3)+'.jsonl'
            ordinal+=1;target=short_name(desired,ordinal)
            excerpts.append({'source_relative':relative(ref),'export_relative':target,'original_relative_path':desired,
                             'source_file_sha256':sha(raw),'source_file_bytes':len(raw),
                             'source_start_byte':offset,'source_end_byte_exclusive':offset+len(line),
                             'source_first_line':number,'source_last_line':number,
                             'export_sha256':sha(line),'bytes':len(line),'byte_exact_contiguous_excerpt':True,
                             'complete_jsonl_record':True,'path_shortened':target!=desired})
            safe_lines.append(number)
        offset+=len(line)
    assert offset==len(raw) and safe_lines==[3,4,7] and private_lines==[1,2,5,6]
    assert 'independent_foundation_reconstruction' in json.loads(raw.splitlines()[3])['record']
    omit(ref,'Mixed JSONL: complete safe author records 3,4,7 are exported as exact full-line excerpts. Raw-result lines 1,2,5,6 are retained only inside this privately retained whole-file hash, with no field-level rewriting or search-block export.')
    banner=(RUN/'log.md').read_bytes()[:banner_end]
    desired='native_banner.log.txt';ordinal+=1;target=short_name(desired,ordinal)
    excerpts.append({'source_relative':relative(RUN/'log.md'),'export_relative':target,'original_relative_path':desired,
                     'source_file_sha256':binding['private_terminal_log_sha256'],'source_file_bytes':binding['private_terminal_log_bytes'],
                     'source_start_byte':0,'source_end_byte_exclusive':banner_end,'export_sha256':sha(banner),
                     'bytes':len(banner),'byte_exact_contiguous_excerpt':True,'path_shortened':target!=desired})
    assert len({x['export_relative'].casefold() for x in files+excerpts})==len(files)+len(excerpts)
    assert any(x['source_relative']==relative(MEM/'statement_checks.jsonl') for x in files)
    assert any(x['source_relative']==relative(MEM/'failed_checks.jsonl') for x in files)
    selected={x['source_relative'] for x in files};excluded_paths={x['source_relative'] for x in excluded}
    assert expected_static<=selected|excluded_paths
    report=json.loads(read(RUN/'replay/INDEPENDENT_REPLAY_REPORT.json'))
    assert report['all_exits_zero'] and all(x['exit_code']==0 for x in report['runs']) and len(report['runs'])==5
    binding.update(native_manifest_rows=main['count'],all_native_manifest_rows_match=True,
                   nested_manifest_rows=nested['count'],all_nested_manifest_rows_match=True,
                   live_log_explicitly_excluded=True)
    observation={'native_manifest_sha256':main['native_manifest_sha256'],'rows':main['rows'],'all_match':True,
                 'main_manifest_base_relative_to_relay':relative(WORK),'nested_manifests':[nested],
                 'all_discovered_manifests_checked':True,'log_in_manifest':False,
                 'noncyclic':'Root manifest contains replay manifest; neither contains itself or a reverse edge. No frozen artifact rewritten.'}
    plan={'candidate':CANDIDATE,'run_id':RUN_ID,'destination_relative_to_relay':relative(OUT),
          'files':files,'excerpts':excerpts,'excluded_private_files':excluded,
          'reference_jsonl_selection':{'complete_author_lines':safe_lines,'private_raw_result_lines':private_lines,
                                       'source_file_sha256':sha(raw),'source_file_bytes':len(raw)},
          'run_binding':binding,'manifest_observation':observation,
          'validator_sha256':sha(VALIDATOR.read_bytes()),
          'copied_or_executed_certificates_during_preparation':False,'public_export_executed':False,
          'write_scope_on_export':'New native_artifacts directory plus new NATIVE_RUN_BINDING.json and NATIVE_MANIFEST_OBSERVATION.json in this existing M78 verification directory only. Existing request/proof/statement/response/TRANSPORT bytes stay unchanged.',
          'lossless_scope':'Selected complete files and full JSONL/banner byte excerpts only. No reserialization of selected native records, no replacement characters introduced, no raw_result search block or full primary source exported.'}
    return plan

def materialize(plan):
    payload={}
    for row in plan['files']:
        raw=safe(RELAY,row['source_relative']).read_bytes();assert sha(raw)==row['source_sha256']
        payload[row['export_relative']]=raw
    for row in plan['excerpts']:
        raw=safe(RELAY,row['source_relative']).read_bytes()
        assert sha(raw)==row['source_file_sha256'] and len(raw)==row['source_file_bytes']
        data=raw[row['source_start_byte']:row['source_end_byte_exclusive']]
        assert sha(data)==row['export_sha256'];payload[row['export_relative']]=data
    return payload

def final_payload(plan):
    payload=materialize(plan);rows=list(plan['files'])
    for name in ['export_m78_verifier_v4.py','DRY_RUN.json','NATIVE_RUN_BINDING.json','NATIVE_MANIFEST_OBSERVATION.json','EXPORT_SCOPE.txt']:
        p=HERE/name;raw=p.read_bytes();desired='exporter/'+name;target=short_name(desired,len(rows)+len(plan['excerpts'])+1)
        assert target not in payload;payload[target]=raw
        rows.append({'source_relative':relative(p),'export_relative':target,'original_relative_path':desired,
                     'source_sha256':sha(raw),'export_sha256':sha(raw),'bytes':len(raw),'byte_exact':True,
                     'path_shortened':target!=desired})
    record={'destination_relative_to_relay':relative(OUT),'files':rows,'excerpts':plan['excerpts'],
            'excluded_private_files':plan['excluded_private_files'],'run_id':RUN_ID,
            'scope':plan['lossless_scope'],'manifest_bases':'Original root CHECKSUMS uses .runtime/verification; replay/CHECKSUMS uses the private replay directory. These source manifests are preserved unchanged; source_relative/export_relative map every selected file even when Windows names are shortened.'}
    payload['EXPORT_BINDING.json']=encode(record)
    validator=load_validator()
    check=validator.check_exports({relative(OUT)+'/'+n:raw for n,raw in payload.items()},require_current=False)
    assert check['complete_selected_binding_rows_checked']==len(rows) and check['selected_excerpt_rows_checked']==len(plan['excerpts'])
    for name in payload:assert len(str(safe(OUT,name)))<260
    payload['EXPORT_CHECKSUMS.sha256']=''.join(sha(raw)+'  '+n+'\n' for n,raw in sorted(payload.items())).encode('utf-8')
    return payload,check

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--export',action='store_true');args=parser.parse_args()
    plan=collect()
    if not args.export:
        assert not (HERE/'DRY_RUN.json').exists(),'Preserve completed dry run.'
        (HERE/'DRY_RUN.json').write_bytes(encode(plan))
        (HERE/'NATIVE_RUN_BINDING.json').write_bytes(encode(plan['run_binding']))
        (HERE/'NATIVE_MANIFEST_OBSERVATION.json').write_bytes(encode(plan['manifest_observation']))
        scope='''M78-specific exporter v4: prepared only. Root reviews DRY_RUN.json and then runs:
  python.exe -B .runtime/c013_m78_verifier_export_prepare/export_m78_verifier_v4.py --export
Main CHECKSUMS paths resolve from the verification WORKSPACE, not the run folder.
Replay CHECKSUMS paths resolve from replay. Both complete manifests are checked.
The request is reconstructed from complete author proof/spec and compared to the
native prompt with only the existing native protocol's whitespace/period rule.
Response/native JSON, banner session UUID, configured Astra/ultra and final
transport hashes are bound; effective backend identity remains UNVERIFIED.
All selected audit/replay/code/log/docs and five non-reference memory files are
byte-exact, including full statement_checks and failed_checks. Reference JSONL
lines 3,4,7 are complete byte excerpts: Kirsch applicability, full independent
DLMF all-order derivation, and contextual-source scope. Lines 1,2,5,6 contain
raw_result and remain private inside the whole reference file hash. Complete
third-party PDF/text/renderings and native log remain private. Only a bounded
native banner excerpt is copied from that log. No selected native JSONL line
is reserialized or redacted. Long Windows paths are deterministically shortened
with exact source/destination mapping, not silently flattened or overwritten.
The current unmodified validator's pure check_exports(require_current=False)
checks the planned isolated packet. This is not Git publication validation.
Export refuses an existing destination or two summary records. It writes only
new files, never changes requests/verdicts/frozen sources, and calls no verifier,
certificate program, Git, network or installation. Any replay needs a new private
namespace and reconstructed original relative paths; exported names may differ.
Original mathematics remains scoped; the strict fixed-plane goal is unresolved.
'''
        (HERE/'EXPORT_SCOPE.txt').write_text(scope,encoding='utf-8')
        payload,check=final_payload(plan)
        check.update(prepared_only=True,planned_whole_native_files=len(plan['files']),
                     planned_native_excerpts=len(plan['excerpts']),planned_total_export_files=len(payload),
                     main_manifest_rows=plan['run_binding']['native_manifest_rows'],
                     replay_manifest_rows=plan['run_binding']['nested_manifest_rows'],
                     path_shortened_rows=sum(x['path_shortened'] for x in plan['files']+plan['excerpts']))
        (HERE/'DRY_RUN_CHECK.json').write_bytes(encode(check))
        print(json.dumps(check));return
    assert plan==json.loads(read(HERE/'DRY_RUN.json')),'Source bytes or reviewed plan changed.'
    assert (HERE/'NATIVE_RUN_BINDING.json').read_bytes()==encode(plan['run_binding'])
    assert (HERE/'NATIVE_MANIFEST_OBSERVATION.json').read_bytes()==encode(plan['manifest_observation'])
    assert not OUT.exists(),'One-shot: preserve any existing or partial export.'
    for name in ['NATIVE_RUN_BINDING.json','NATIVE_MANIFEST_OBSERVATION.json']:assert not (TARGET/name).exists()
    payload,check=final_payload(plan)
    OUT.mkdir()
    for name,raw in payload.items():
        p=safe(OUT,name);p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(raw)
        assert sha(p.read_bytes())==sha(raw)
    for name in ['NATIVE_RUN_BINDING.json','NATIVE_MANIFEST_OBSERVATION.json']:
        with (TARGET/name).open('xb') as f:f.write((HERE/name).read_bytes())
    assert collect()==plan,'A bound source changed during export.'
    check_manifest(OUT/'EXPORT_CHECKSUMS.sha256',OUT)
    print(json.dumps({'exported':True,'run_id':RUN_ID,'native_session_id':plan['run_binding']['native_session_id'],
                      'whole_native_files':len(plan['files']),'excerpts':len(plan['excerpts']),
                      'export_total_files':len(payload),'export_checksum_sha256':sha(payload['EXPORT_CHECKSUMS.sha256']),
                      'submitted_native_request':False,'validator_isolated_scope_check':check}))

if __name__=='__main__':main()
