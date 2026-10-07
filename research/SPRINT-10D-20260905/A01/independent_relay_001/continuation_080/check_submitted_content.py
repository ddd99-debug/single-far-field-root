from pathlib import Path
import datetime,hashlib,json,re,subprocess,sys
D=Path(__file__).resolve().parent; R=D.parent
N=R/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_074'
snap=D/'request_snapshots/req1'; proof=(snap/'SUBMITTED_PROOF.md').read_text(encoding='utf-8')
sha=lambda b:hashlib.sha256(b).hexdigest()
def block(title,lang):
    part=proof.split(title+'\n',1)[1]
    return part.split('```'+lang+'\n',1)[1].split('\n```',1)[0]+'\n'
prefix=block('## COMMON_PREFIX','python')
rec={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Mechanical full submission/data/source binding, separate from mathematical acceptance','proof_sha256':sha((snap/'SUBMITTED_PROOF.md').read_bytes()),'codes':[],'fixtures':[],'outputs':[]}
replay=D/'root_replay_req1'; replay.mkdir(exist_ok=True)
names=re.findall(r'^## Complete body: (.+)$',proof,re.M)
for name in names:
    code=(prefix+block('## Complete body: '+name,'python')).encode()
    actual=(N/name).read_bytes()
    assert code==actual,('code reconstruction differs',name)
    (replay/name).write_bytes(code)
    rec['codes'].append({'name':name,'bytes':len(code),'sha256':sha(code),'exact':True})
for name,index in [('FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json',0),('UPDATED_FINITE_RESPONSE.json',1)]:
    fixture=json.loads(block('## Input filename '+name,'json'))
    source=json.loads((N/name).read_bytes(),parse_float=str)
    f=fixture['rows'][index]; s=source['rows'][index]
    for key in ['plus_control','minus_control']: assert f[key]==s[key]
    for key in ['plus','minus']:assert f[key]['coeffs']==s[key]['coeffs']
    (replay/name).write_text(json.dumps(fixture),encoding='utf-8')
    rec['fixtures'].append({'name':name,'row':index,'all_used_exact_values_equal':True,'original_sha256':sha((N/name).read_bytes())})
for name in re.findall(r'^## ([A-Z][A-Z0-9_]+CERTIFICATE.json)$',proof,re.M):
    o=json.loads(block('## '+name,'json')); assert o==json.loads((N/name).read_bytes())
    rec['outputs'].append({'name':name,'all_values_equal':True,'sha256':sha((N/name).read_bytes())})
assert len(rec['codes'])==5 and len(rec['fixtures'])==2 and len(rec['outputs'])==5
old=(N.parent/'phase_052/P2.md').read_text(encoding='utf-8')
f0=proof.split('## 1. The outgoing multiplier, including its infinity term',1)[1].split('# Appendix F: complete fixed-domain carrying proof',1)[0].strip()
ff=proof.split('## 2. Actual analytic dependence for a fixed smooth obstacle',1)[1].split('# Appendix D: COMPLETE exact data fixtures',1)[0].strip()
assert f0 in old and ff in old
rec['old_carrying_sections_exact']=True
assert proof.startswith((N/'P_CORE.md').read_text(encoding='utf-8'))
(D/'ROOT_SUBMISSION_CONTENT_CHECK.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec),flush=True)
if '--replay' in sys.argv:
    runs=[]
    for name in names:
        log=replay/(name+'.run.log'); start=datetime.datetime.now(datetime.timezone.utc).isoformat()
        with log.open('wb') as stream: completed=subprocess.run([sys.executable,'-X','utf8','-B',str(replay/name)],cwd=replay,stdout=stream,stderr=subprocess.STDOUT)
        assert completed.returncode==0,('certificate execution failed',name)
        runs.append({'source':name,'started_utc':start,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':completed.returncode,'log_sha256':sha(log.read_bytes())})
        print(json.dumps(runs[-1]),flush=True)
    checks=[]
    for row in rec['outputs']:
        name=row['name']; produced=json.loads((replay/name).read_bytes()); original=json.loads((N/name).read_bytes())
        assert produced==original,('replay output differs',name)
        checks.append({'output':name,'all_fields_and_exact_interval_endpoints_equal':True})
    result={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Operator reproduction of the exact submitted code and rational fixtures; not an independent model verdict or original-goal proof','runs':runs,'checks':checks}
    (D/'ROOT_CERTIFICATE_REPLAY.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result),flush=True)
