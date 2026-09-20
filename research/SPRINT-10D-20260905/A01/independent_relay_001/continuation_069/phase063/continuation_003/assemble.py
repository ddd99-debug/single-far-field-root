from pathlib import Path
import hashlib,json,datetime
P=Path(__file__).resolve().parent
D=P.parent/'continuation_002'
sha=lambda b:hashlib.sha256(b).hexdigest()
new_s=(P/'S.md').read_bytes(); core=(P/'P_CORE.md').read_bytes()
old_s=(D/'SUBMITTED_STATEMENT_REQ2.md').read_bytes()
old_p=(D/'SUBMITTED_PROOF_REQ2.md').read_bytes()
assert sha(old_s)=='b511806760955515b548cb9606ac5e9138fbc6be087dc1b79af3d60981e4bfe4'
assert sha(old_p)=='a271bbc99e4a89a4a7da6157c9bc7fc72197033dbbf561df180a3a142d975acc'
proof=core+b'\n\n# Appendix I: EXACT complete preceding statement and proof, supplied dependencies only\n\nThe following frozen statement/proof bytes are included for their carrying spectral, outgoing, matching and regularity arguments. Old operator-cost and aperture conclusions are not the NEW submission. No old verdict is a premise. New assertions A-D are in the opening statement and new core above.\n\n'+old_s+b'\n\n# Exact preceding complete proof\n\n'+old_p
for name,b in [('SUBMITTED_STATEMENT.md',new_s),('SUBMITTED_PROOF.md',proof),('P.md',proof)]:
    q=P/name
    assert not q.exists(),name
    q.write_bytes(b)
req={'statement':new_s.decode('utf8'),'proof':proof.decode('utf8')}
(P/'req1.json').write_text(json.dumps(req,ensure_ascii=False,indent=2),encoding='utf8',newline='\n')
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'statement_bytes':len(new_s),'proof_bytes':len(proof),'statement_sha256':sha(new_s),'proof_sha256':sha(proof),'encoding':'UTF-8 exact, no newline normalization of old submitted bytes','old_statement_sha256':sha(old_s),'old_proof_sha256':sha(old_p),'source_paths':{'old_statement':str(D/'SUBMITTED_STATEMENT_REQ2.md'),'old_proof':str(D/'SUBMITTED_PROOF_REQ2.md')},'new_scope':'A actual planar derivative / all finite separated balls; B graded full-series continuation; C whole common support; D actual fixed-template relocation exclusion','stage_request_number':5,'continuation_request_number':1,'native_timeout_seconds':3600,'timeout_settings_changed':False}
(P/'REQUEST_BINDING.json').write_text(json.dumps(binding,indent=2),encoding='utf8')
(P/'DEPENDENCY_BINDING.json').write_text(json.dumps({'utc':binding['utc'],'complete_old_statement_included':True,'complete_old_proof_included':True,'old_statement_sha256':sha(old_s),'old_proof_sha256':sha(old_p),'new_core_bytes':len(core),'new_core_sha256':sha(core),'author_only_not_imported':['continuation_002/RATIONAL_SEAM_REPAIR.md','continuation_002/RATIONAL_SEAM_REPAIR_FAILURE.md'],'independent_proof_required_for_all_new_arrows':True},indent=2),encoding='utf8')
print(json.dumps(binding))
