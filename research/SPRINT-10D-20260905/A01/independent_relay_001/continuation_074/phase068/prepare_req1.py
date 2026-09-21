from pathlib import Path
import hashlib,json,datetime,urllib.request

root=Path.cwd()
base=root/'results/c018_original/C018_NATIVE_LEAD_001/phase_068'
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
deps=[('C033','results/c018_original/C018_NATIVE_LEAD_001/phase_033/C.md'),('F040','results/c018_original/C018_NATIVE_LEAD_001/phase_040/F.md')]
records=[]
parts=[(base/'P_CORE.md').read_bytes().decode('utf-8')]
(base/'dependencies').mkdir(exist_ok=True)
for label,rel in deps:
    raw=(root/rel).read_bytes()
    target=base/'dependencies'/f'{label}.md'
    if target.exists():
        assert target.read_bytes()==raw
    else: target.write_bytes(raw)
    records.append({'label':label,'source':rel,'copy':str(target.relative_to(root)),'bytes':len(raw),'sha256':sha(raw),'CRLF_count':raw.count(b'\r\n')})
    parts.append('\n\n# COMPLETE CARRYING DEPENDENCY '+label+'\n\n'+raw.decode('utf-8'))
proof=''.join(parts)
statement=(base/'S.md').read_bytes().decode('utf-8')
for name,value in [('P.md',proof),('SUBMITTED_STATEMENT.md',statement),('SUBMITTED_PROOF.md',proof)]:
    target=base/name
    if target.exists(): assert target.read_bytes()==value.encode('utf-8')
    else: target.write_bytes(value.encode('utf-8'))
request={'statement':statement,'proof':proof}
(base/'req1.json').write_bytes(json.dumps(request,ensure_ascii=False,indent=2).encode('utf-8'))
binding={'utc':stamp(),'status':'prepared_not_dispatched','request_tool':'native verify_proof_service','existing_timeout_seconds':3600,'inputs':{key:{'bytes':len(value.encode('utf-8')),'sha256':sha(value.encode('utf-8')),'CRLF_count':value.count('\r\n')} for key,value in request.items()},'dependencies':records,'representation':'Exact UTF-8 string concatenation; dependency newline bytes retained inside submitted proof. JSON decoding reproduces exact strings. No patch newline equivalence substituted for byte equality.'}
(base/'REQUEST_BINDING_PREPARED.json').write_text(json.dumps(binding,ensure_ascii=False,indent=2),encoding='utf-8')
try:
    with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=20) as f: health=f.read()
    (base/'VERIFIER_HEALTH_RAW.json').write_bytes(health)
    print(health.decode('utf-8'))
except Exception as e:
    (base/'VERIFIER_HEALTH_ERROR.txt').write_text(repr(e),encoding='utf-8')
    print('HEALTH_READ_ERROR',repr(e))
progress={'stage':'C074 / terminal_stage_20260921f','phase':'phase_068','utc':stamp(),'question':'Mature all-order closed-contact cubic balance; finite analytic orthogonalized torus repair; exact complete outgoing response cost','first_open_arrow':'Fresh audit of complete candidate, then full physical matching at balanced geometry remains unproved','requests':{'dispatched':0,'completed':0,'pending':0},'helpers':{'dispatched':0,'completed':0,'pending':0},'prior_phase067_requests':{'dispatched':1,'completed':1,'pending':0},'in_flight':[],'original':'UNRESOLVED','outer_goal':'paused; not operated','backend_identity':'UNVERIFIED','latest_files':['S.md','P_CORE.md','SUBMITTED_PROOF.md','HOSTILE_SECOND_CONTACT.md','ANALYTIC_ANGLE_REPAIR.md']}
(base/'PROGRESS.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(binding,ensure_ascii=False,indent=2))
