from pathlib import Path
import json, hashlib, datetime
B=Path(__file__).resolve().parent.parent
R=B/'.runtime/verification/results/20260910T164042Z_918051781d21'
C=B/'continuation_016/complete_complex_mixed_candidate'
T=B/'continuation_016/verification/M98_complete_complex_mixed_foundations_v1'
H=lambda b:hashlib.sha256(b).hexdigest()
J=lambda p:json.loads(p.read_bytes())
rows=[]
for x in J(C/'INPUT_BINDINGS.json')['files']:
    paths=[Path(x['source_path']),C/x['snapshot_path'],R/'decoded'/x['restore_path']]
    blobs=[p.read_bytes() for p in paths]
    assert all(b==blobs[0] for b in blobs)
    assert len(blobs[0])==x['bytes'] and H(blobs[0])==x['sha256']
    rows.append({'id':x['id'],'path':x['restore_path'],'bytes':len(blobs[0]),'sha256':H(blobs[0]),'original_snapshot_fresh_equal':True})
assert len(rows)==67
restore=J(R/'decoded/RESTORATION_RECEIPT.json')
assert len(restore['restored_files'])==67
for x in restore['restored_files']:
    b=(R/'decoded'/x['path']).read_bytes()
    assert len(b)==x['bytes'] and H(b)==x['sha256']
req=J(T/'request.json'); transport=J(T/'TRANSPORT.json')
assert H((T/'request.json').read_bytes())==transport['request_sha256']
assert H((T/'response.raw.json').read_bytes())==transport['response_sha256']
assert req['statement']==(C/'STATEMENT.md').read_text(encoding='utf-8')
service_suffix='\n\nUse AGENTS.md to verify the above proof for the statement.'
assert req['proof']+service_suffix==(R/'transport/PROOF.md').read_text(encoding='utf-8')
for name in ['decode_sources.py','SOURCE_BYTES.json','REPORT_VALUES.json']:
    assert (C/name).read_bytes()+b'\n'==(R/'transport'/name).read_bytes()
groups=[('foundations',J(R/'agent_foundations/statement_checks.json')['statement_checks']),('root',J(R/'root_statement_checks.json')),('native',J(R/'agent_native/statement_checks.json')['checks_in_packet_order']),('native_mixed_crosscheck',J(R/'agent_native/group6_crosscheck.json')['checks'])]
expected=[dict(x,auditor=name) for name,xs in groups for x in xs]
actual=J(R/'statement_checks.json')
assert actual['checks']==expected and actual['count']==112==len(expected)
assert all(not x.get('critical_errors') and not x.get('gaps') for x in expected)
refs=J(R/'reference_checks.json')['reference_checks'];assert len(refs)==9
assert all(not x.get('critical_errors') and not x.get('gaps') for x in refs)
code=[]; runs=[]; reports=[]
for receipt,lane in [('REPRODUCTION_RECEIPT.json','continuation_016_complex_order'),('ALGEBRA_REPRODUCTION_RECEIPT.json','continuation_016_signed_transform')]:
    obj=J(R/'reproduction'/receipt)
    for x in obj['bindings']:
        src=R/'decoded/generation/results/relay001'/lane/x['name']
        dst=R/'reproduction/generation/results/relay001'/lane/x['name']
        assert src.read_bytes()==dst.read_bytes() and H(src.read_bytes())==x['sha256']
        code.append(dict(x,lane=lane))
    for x in obj['runs']:
        assert x['exit_code']==0
        cmd=x['command']; py=next(Path(s) for s in cmd if s.endswith('.py'))
        stem=py.stem+('_'+cmd[-1] if cmd[-1] in ['02','13','24','35'] else '')
        stdout=R/'reproduction'/(stem+'.stdout.log');stderr=R/'reproduction'/(stem+'.stderr.log')
        assert stderr.read_bytes()==b''
        if 'stdout_sha256' in x: assert H(stdout.read_bytes())==x['stdout_sha256']
        runs.append({'command':cmd,'exit_code':0,'stdout_sha256':H(stdout.read_bytes()),'stderr_empty':True})
    for x in obj['comparisons']:
        name=x['name'] if x['name'].endswith('.json') else x['name']+'.json'
        src=R/'decoded/generation/logs/relay001'/lane/name
        dst=R/'reproduction/generation/logs/relay001'/lane/name
        assert src.read_bytes()==dst.read_bytes()
        assert H(src.read_bytes())==x['original_sha256']==x['reproduced_sha256']
        reports.append({'lane':lane,'name':name,'sha256':H(src.read_bytes()),'whole_raw_equal':True,'whole_parsed_equal':J(src)==J(dst)})
assert len(code)==7 and len(runs)==8 and len(reports)==5
verdict=J(R/'verification.json');assert verdict['verdict']=='correct'
assert not verdict['verification_report']['critical_errors'] and not verdict['verification_report']['gaps']
out={'status':'ROOT_ACTUAL_COMPLETE_BYTE_AND_RECORD_COMPARISON','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'run_id':R.name,'source_files':rows,'decoded_originals':len(rows),'checks_by_auditor':{name:len(xs) for name,xs in groups},'all_statement_checks':112,'all_reference_checks':9,'code_bindings':code,'fresh_actual_runs':runs,'whole_report_comparisons':reports,'request_sha256':transport['request_sha256'],'response_sha256':transport['response_sha256'],'exact_service_suffix':service_suffix,'first_comparison_attempt':{'actual_tool':'3d40c5','exit_code':1,'cause':'The native extracted proof contains the complete submitted proof plus exactly the 60-character service instruction suffix; direct equality was too strict.','failed_script_sha256':H((B/'.runtime/compare_c016_m98_root.failed_v1.py').read_bytes()),'repair':'Require exact equality to the whole submitted proof plus this literal service suffix; no mathematical source or certificate changed.'},'scope':'Mechanical comparison of existing actual fresh evidence; no new mathematical execution or full physical endpoint acceptance.'}
p=B/'continuation_016/runtime/M98_ROOT_COMPARISON.json'
out['extracted_appendix_suffix_hex']='0a'
out['second_comparison_attempt']={'actual_tool':'edf84c','exit_code':1,'cause':'The extractor includes exactly one additional LF at each of the three fenced appendix endings.','failed_script_sha256':H((B/'.runtime/compare_c016_m98_root.failed_v2.py').read_bytes()),'repair':'Require whole original appendix bytes plus exactly one LF, not stripped code or partial JSON comparison.'}
with p.open('xb') as f:f.write((json.dumps(out,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'path':str(p),'sha256':H(p.read_bytes()),'source_files':len(rows),'checks':112,'references':9,'runs':len(runs),'reports':len(reports)},indent=2))
