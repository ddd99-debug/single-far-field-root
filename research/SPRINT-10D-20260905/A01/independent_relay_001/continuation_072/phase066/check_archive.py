from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
checks=[]; statuses=[]
for i in (1,2):
    suf='' if i==1 else '_REQ2'
    sf=p/('SUBMITTED_STATEMENT'+suf+'.md'); pf=p/('SUBMITTED_PROOF'+suf+'.md')
    req=json.loads((p/f'req{i}.json').read_text(encoding='utf-8'))
    assert req['statement'].encode('utf-8')==sf.read_bytes()
    assert req['proof'].encode('utf-8')==pf.read_bytes()
    checks.append(f'req{i} exact UTF8 strings equal immutable submitted files')
    wp=p/f'resp{i}_wrapper.json'
    if not wp.exists():
        statuses.append({'request':i,'status':'pending_or_not_archived'})
        continue
    wrapper=json.loads(wp.read_text(encoding='utf-8'))
    text=next(c['text'] for c in wrapper['content'] if c['type']=='text')
    obj=json.loads(text)
    assert obj==wrapper['structuredContent']
    assert obj['statement']==req['statement']
    (p/f'resp{i}_text.txt').write_bytes(text.encode('utf-8'))
    report=obj['verification_report']
    summary={'request':i,'verdict':obj['verdict'],'critical_errors':len(report.get('critical_errors',[])),'gaps':len(report.get('gaps',[])),'returned_statement_bound':True}
    statuses.append(summary); checks.append(f'resp{i} complete exposed text/structured identity and returned statement binding')
    target=p/f'RETURN_BINDING{i}.json'
    binding={**summary,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exact_files':{x.name:{'bytes':len(x.read_bytes()),'sha256':hashlib.sha256(x.read_bytes()).hexdigest()} for x in [sf,pf,p/f'req{i}.json',wp,p/f'resp{i}_text.txt',p/f'resp{i}_structured.json']},'scope':'Actual exposed native wrapper/text/structured only. No raw HTTP bytes, private transcript, or external archive inspection claimed.'}
    if target.exists():
        old=json.loads(target.read_text(encoding='utf-8'))
        assert old['exact_files']==binding['exact_files']
    else: target.write_text(json.dumps(binding,ensure_ascii=False,indent=2),encoding='utf-8')
foundation=p.parents[3]/'results/c018_original/C018_NATIVE_LEAD_001/phase_039/F.md'
f=foundation.read_bytes()
assert hashlib.sha256(f).hexdigest()=='f6b2274a16b1019dedb4100bc9aedb0650d4d1077bc36922017776cc9346af95'
assert (p/'SUBMITTED_PROOF.md').read_bytes().endswith(f)
assert (p/'SUBMITTED_PROOF_REQ2.md').read_bytes().endswith(f)
checks.append('Exact unchanged complete phase039 F suffix in both requests')
for source,manifest in [('SUBMITTED_STATEMENT.md','REQUEST_BINDING_PRE.json'),('SUBMITTED_PROOF.md','REQUEST_BINDING_PRE.json'),('SUBMITTED_STATEMENT_REQ2.md','REPAIR_BINDING_PRE.json'),('SUBMITTED_PROOF_REQ2.md','REPAIR_BINDING_PRE.json')]:
    expected=json.loads((p/manifest).read_text(encoding='utf-8'))['files'][source]
    data=(p/source).read_bytes(); assert len(data)==expected['bytes'] and hashlib.sha256(data).hexdigest()==expected['sha256']
checks.append('Both pre-dispatch exact statement/proof manifests remain unchanged')
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'requests':statuses,'helpers':0,'original_status':'UNRESOLVED','formalization':'NOT_COVERED / NOT_RUN','verification_scope':'S2(A-D) only if actual req2 correct0/0 and author accepts separately'}
(p/'FINAL_CHECK.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
files=sorted(x for x in p.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256')
manifest=''.join(hashlib.sha256(x.read_bytes()).hexdigest()+'  '+x.relative_to(p).as_posix()+'\n' for x in files)
(p/'CHECKSUMS.sha256').write_text(manifest,encoding='utf-8',newline='\n')
print(json.dumps({'files_bound':len(files),**result},ensure_ascii=False))
