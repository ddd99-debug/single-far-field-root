from pathlib import Path
import datetime,hashlib,json,re,subprocess,sys
D=Path(__file__).resolve().parent; N=D.parent/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_074'
proof=(D/'request_snapshots/req3/SUBMITTED_PROOF.md').read_text(encoding='utf-8'); old=(D/'request_snapshots/req2/SUBMITTED_PROOF.md').read_text(encoding='utf-8')
sha=lambda b:hashlib.sha256(b).hexdigest()
def block(name,lang):return proof.split('## '+name+'\n',1)[1].split('```'+lang+'\n',1)[1].split('\n```',1)[0]+'\n'
replay=D/'root_replay_req3';replay.mkdir(exist_ok=True)
names=re.findall(r'^## (\w+\.py)$',proof,re.M)
assert len(names)==5
rows=[]
for name in names:
    raw=block(name,'python').encode();actual=(N/name).read_bytes()
    assert raw.rstrip(b'\r\n')==actual.rstrip(b'\r\n'),name
    (replay/name).write_bytes(raw);rows.append({'source':name,'bytes':len(raw),'submitted_code_sha256':sha(raw),'native_source_sha256':sha(actual),'relation':'byte_equal' if raw==actual else 'only_trailing_newlines_differ','complete_executable_content_equal':True})
for start,end in [('## 2. Exact all-mode radius6 response and multiplier bounds','# Appendix H:'),('## 6. Full physical non-axisymmetric second variation','# Appendix F: full fixed-obstacle'),('## 1. The outgoing multiplier, including its infinity term','# Appendix C:')]:
    text=start+proof.split(start,1)[1].split(end,1)[0].rstrip()
    if start.startswith('## 1.'):
        text=text.replace('# Appendix F: complete fixed-domain carrying proof','# Appendix F: complete fixed-domain carrying proof')
    assert text in old,('included carrying text differs',start)
assert proof.startswith((N/'P_E_CORE.md').read_text(encoding='utf-8'))
rec={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Exact req3 code and full carrying-excerpt binding; separate from fresh mathematical acceptance','proof_sha256':sha(proof.encode()),'sources':rows,'complete_carrying_excerpts_match_req2':True}
(D/'ROOT_E_SUBMISSION_CONTENT_CHECK.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec),flush=True)
if '--replay' in sys.argv:
    # Two unchanged source programs already ran in root_replay_req1; reuse only
    # their byte-bound exact outputs, then execute every changed/new program.
    for name in ['sphere_real_dual_and_curvature_certificate.py','nonzonal_shape_hessian_certificate.py']:
        assert (replay/name).read_bytes().rstrip(b'\r\n')==(D/'root_replay_req1'/name).read_bytes().rstrip(b'\r\n')
    for name in ['SPHERE_REAL_DUAL_AND_CURVATURE_CERTIFICATE.json','NONZONAL_SHAPE_HESSIAN_CERTIFICATE.json']:
        raw=(D/'root_replay_req1'/name).read_bytes();assert json.loads(raw)==json.loads((N/name).read_bytes());(replay/name).write_bytes(raw)
    runs=[]
    for name in names[2:]:
        log=replay/(name+'.run.log');start=datetime.datetime.now(datetime.timezone.utc).isoformat()
        with log.open('wb') as stream: c=subprocess.run([sys.executable,'-X','utf8','-B',str(replay/name)],cwd=replay,stdout=stream,stderr=subprocess.STDOUT)
        assert c.returncode==0,(name,c.returncode)
        runs.append({'source':name,'started_utc':start,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':c.returncode,'log_sha256':sha(log.read_bytes())});print(json.dumps(runs[-1]),flush=True)
    checks=[]
    for name in ['NONZONAL_FINITE_V4_PRE_SQRT.json','NONZONAL_FINITE_TAYLOR_TEST_V4.json','NONZONAL_FINITE_FOLLOWTHROUGH.json','NONZONAL_FINITE_COMPACT_CHECKS_V2.json']:
        assert json.loads((replay/name).read_bytes())==json.loads((N/name).read_bytes()),name
        checks.append({'output':name,'all_fields_and_integer_endpoints_equal':True})
    result={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Reproduction of req3 changed certificates; unchanged two programs reuse exact already-reproduced outputs','runs':runs,'checks':checks}
    (D/'ROOT_E_CERTIFICATE_REPLAY.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result),flush=True)
