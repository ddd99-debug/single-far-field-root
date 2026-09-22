from pathlib import Path
import datetime,hashlib,json,re,subprocess,sys
D=Path(__file__).resolve().parent
N=D.parent/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_074'
raw=(D/'request_snapshots/req4/SUBMITTED_PROOF.md').read_bytes();proof=raw.decode()
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
req=json.loads((N/'req4.json').read_bytes());assert req['proof'].encode()==raw
assert (N/'MOVING_DOMAIN_REPAIR_REQ4.md').read_text(encoding='utf-8').strip() in proof
names=re.findall(r'^## (\w+\.py)$',proof,re.M);assert len(names)==7,names
replay=D/'root_replay_req4';replay.mkdir(exist_ok=True)
rows=[]
for name in names:
    code=(proof.split('## '+name+'\n',1)[1].split('```python\n',1)[1].split('\n```',1)[0]+'\n').encode()
    native=(N/name).read_bytes();assert code.rstrip(b'\r\n')==native.rstrip(b'\r\n'),name
    (replay/name).write_bytes(code)
    rows.append({'source':name,'submitted_code_sha256':sha(code),'native_source_sha256':sha(native),'relation':'byte_equal' if code==native else 'only_terminal_newlines_differ'})
for name in names[:5]:
    assert (replay/name).read_bytes().rstrip(b'\r\n')==(D/'root_replay_req3'/name).read_bytes().rstrip(b'\r\n'),name
rec={'observed_utc':now(),'proof_sha256':sha(raw),'complete_repair_included':True,'sources':rows,'unchanged_five_certificate_codes':True,'scope':'Content binding only; fresh acceptance separate'}
(D/'ROOT_REQ4_CONTENT_CHECK.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec),flush=True)
if '--replay' in sys.argv:
    for name in ['SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json','NONZONAL_FINITE_TAYLOR_TEST_V4.json','NONZONAL_FINITE_FOLLOWTHROUGH.json']:
        b=(D/'root_replay_req3'/name).read_bytes();assert json.loads(b)==json.loads((N/name).read_bytes());(replay/name).write_bytes(b)
    runs=[]
    for name in names[5:]:
        start=now();log=replay/(name+'.run.log')
        with log.open('wb') as stream:c=subprocess.run([sys.executable,'-X','utf8','-B',str(replay/name)],cwd=replay,stdout=stream,stderr=subprocess.STDOUT)
        assert c.returncode==0,(name,c.returncode)
        runs.append({'source':name,'started_utc':start,'finished_utc':now(),'exit_code':c.returncode,'log_sha256':sha(log.read_bytes())});print(json.dumps(runs[-1]),flush=True)
    checks=[]
    for name in ['NONZONAL_UNIFORM_PATH_BOUND.json','NONZONAL_UNIFORM_PATH_COMPACT_CHECKS.json']:
        assert json.loads((replay/name).read_bytes())==json.loads((N/name).read_bytes()),name
        checks.append({'output':name,'all_fields_and_integer_endpoints_equal':True})
    result={'observed_utc':now(),'scope':'Independent replay of two new req4 programs; five unchanged programs already reproduced under preserved req1/req3 receipts','runs':runs,'checks':checks}
    (D/'ROOT_REQ4_CERTIFICATE_REPLAY.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)
