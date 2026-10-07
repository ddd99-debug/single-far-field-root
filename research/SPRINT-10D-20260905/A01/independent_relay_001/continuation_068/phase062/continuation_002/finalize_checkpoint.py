from pathlib import Path
import json,hashlib,datetime
b=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_062/continuation_002')
sha=lambda x:hashlib.sha256(x).hexdigest()
checks=[]
for n,tag in [(1,'1'),(2,'2b')]:
    req=json.loads((b/('req'+tag+'.json')).read_text(encoding='utf-8'))
    sn='SUBMITTED_STATEMENT.md' if n==1 else 'SUBMITTED_STATEMENT_REQ2b.md'
    pn='SUBMITTED_PROOF.md' if n==1 else 'SUBMITTED_PROOF_REQ2b.md'
    s=(b/sn).read_bytes(); p=(b/pn).read_bytes()
    bind=json.loads((b/('INPUT_BINDING_REQ'+tag+'.json')).read_text(encoding='utf-8'))
    assert req['statement'].encode()==s and req['proof'].encode()==p
    assert sha(s)==bind['statement']['sha256'] and sha(p)==bind['proof']['sha256']
    ret=json.loads((b/('resp'+str(n)+'_text.exact.txt')).read_text(encoding='utf-8'))
    obj=json.loads((b/('resp'+str(n)+'_structured.json')).read_text(encoding='utf-8'))
    assert ret==obj and ret['statement'].encode()==s
    assert ret['verdict']=='correct'
    assert ret['verification_report']['critical_errors']==[] and ret['verification_report']['gaps']==[]
    checks.append({'actual_request':tag,'statement_sha256':sha(s),'proof_sha256':sha(p),'exact_binding':True,'correct_zero_errors_gaps':True})
v0=json.loads((b/'INPUT_BINDING_REQ2.json').read_text(encoding='utf-8'))
assert sha((b/'SUBMITTED_STATEMENT_REQ2.md').read_bytes())==v0['statement']['sha256']
assert sha((b/'SUBMITTED_PROOF_REQ2.md').read_bytes())==v0['proof']['sha256']
old=json.loads((b/'INPUT_BINDING_REQ1.json').read_text(encoding='utf-8'))
root=Path.cwd()
for d in old['dependencies']:
    raw=(root/Path(d['path'])).read_bytes()
    if 'source_sha256' in d:
        assert sha(raw)==d['source_sha256']
        assert sha(raw[d['extracted_byte_start']:d['extracted_byte_end_exclusive']])==d['sha256']
    else: assert sha(raw)==d['sha256']
parent=(b.parent/'RESUME.md').read_bytes()
prefix=parent[:parent.index(b'\n\n## Continuation002 pointer ')]
assert sha(prefix)=='54b70ad1ef13d26a88904bbdd38cb888a1ebe9f45e58021b7685db6de3303c59'
status=json.loads((b/'REQUEST_STATUS.json').read_text(encoding='utf-8'))
assert status['pending']==[] and status['continuation_actual_calls']==2
record={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'verdict':'CHECKPOINT','original':'UNRESOLVED','actual_request_bindings':checks,'prepared_v0_preserved':True,'carrying_predecessor_bytes_unchanged':True,'parent_resume_old_prefix_unchanged':True,'only_parent_change':'explicit appended recovery pointers','pending_requests':0,'new_actual_requests':2,'current_stage_completed_requests':4,'mathematical_rejections_this_continuation':0,'private_transcript_or_raw_http_claim':False,'backend':'UNVERIFIED'}
(b/'FINAL_CHECK.json').write_text(json.dumps(record,indent=2),encoding='utf-8',newline='\n')
files=sorted(p for p in b.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
lines=[sha(p.read_bytes())+'  '+p.relative_to(b).as_posix() for p in files]
(b/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
for line in lines:
    h,name=line.split('  ',1)
    assert sha((b/name).read_bytes())==h
print(json.dumps({'final_utc':record['utc'],'verified_manifest_entries':len(lines),'author_files_including_manifest':len(files)+1,'manifest_sha256':sha((b/'CHECKSUMS.sha256').read_bytes()),'pending_requests':0,'original':'UNRESOLVED','verdict':'CHECKPOINT'},indent=2))
