from pathlib import Path
import hashlib,json,datetime,urllib.request
P=Path(__file__).resolve().parent
D=P.parent/'phase_063'/'continuation_003'
sha=lambda b:hashlib.sha256(b).hexdigest()
s=(P/'S.md').read_bytes();core=(P/'P_CORE.md').read_bytes()
ds=(D/'SUBMITTED_STATEMENT.md').read_bytes();dp=(D/'SUBMITTED_PROOF.md').read_bytes()
assert sha(ds)=='9768a4e3655cd1e1ab037ee34743e872b5a5286e0691b318f4794561578ef9ff'
assert sha(dp)=='15bb32469337fb1b03224bf9bf5e0e2aead2bd73fcfb62dd5edc1338ad5d7297'
proof=core+b'\n\n# Appendix: EXACT complete old statement and proof, carrying dependencies only\n\nThe following immutable text supplies its full annular, outgoing, matching, regularity and radial-series arguments. Its D4-only conclusions are not assumed for the new branch or room family. The NEW A-D statement is separate; no old verdict is a premise.\n\n'+ds+b'\n\n# Exact complete old proof\n\n'+dp
for name,b in [('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',proof),('P.md',proof)]:
    assert not (P/name).exists(),name
    (P/name).write_bytes(b)
req={'statement':s.decode('utf8'),'proof':proof.decode('utf8')}
(P/'req1.json').write_bytes(json.dumps(req,ensure_ascii=False,indent=2).encode('utf8'))
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'statement_bytes':len(s),'proof_bytes':len(proof),'statement_sha256':sha(s),'proof_sha256':sha(proof),'core_bytes':len(core),'core_sha256':sha(core),'dependency_statement_sha256':sha(ds),'dependency_proof_sha256':sha(dp),'dependency_complete':True,'encoding':'exact UTF-8; old newline bytes unchanged','current_stage_request':1,'previous_stage_requests_preserved':5,'timeout_seconds':3600,'timeout_settings_changed':False,'scope':'new exact A-D only, original UNRESOLVED'}
(P/'REQUEST_BINDING.json').write_text(json.dumps(binding,indent=2),encoding='utf8')
(P/'DEPENDENCY_BINDING.json').write_text(json.dumps({'utc':binding['utc'],'dependency_statement':str(D/'SUBMITTED_STATEMENT.md'),'dependency_proof':str(D/'SUBMITTED_PROOF.md'),'hashes':{'statement':sha(ds),'proof':sha(dp)},'all_dependency_bytes_included':True,'author_root_notes_not_premises':True,'old_closed_spectral_controls_credited':['phase003/NONLINEAR','phase011/D','phase040/NONAFFINE'],'source_map':'LITERATURE_AND_DEDUP.md'},indent=2),encoding='utf8')
try:
    with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=10) as r:
        hb=r.read()
    (P/'HEALTH.exact.json').write_bytes(hb)
    binding['health']=json.loads(hb)
except Exception as e:binding['health_read_error']=repr(e)
print(json.dumps(binding))
