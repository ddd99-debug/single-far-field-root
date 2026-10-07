from pathlib import Path
import hashlib,json,datetime
root=Path.cwd()
base=root/'results/c018_original/C018_NATIVE_LEAD_001/phase_062/continuation_002'
parent=base.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
core=(base/'P_CORE.md').read_bytes()
old=(parent/'SUBMITTED_PROOF.md').read_bytes()
old_s=(parent/'SUBMITTED_STATEMENT.md').read_bytes()
fpath=root/'results/c018_original/C018_NATIVE_LEAD_001/phase_037/P.md'
fb=fpath.read_bytes()
start=fb.index(b'# F. Complete outgoing and variational foundation')
end=fb.index(b'# New proof: actual geometry, source spaces and limiting physical fields')
f=fb[start:end]
intro=b'\n\n# Carrying dependency appendix A: exact prior phase062 I-III statement/proof\n\nOnly its complete physical scattering, shell matching, mixed-reciprocity and scaled-layer arguments are used above. The other old results are not new submissions. Historical editorial correction: I-Q, not Q, is finite rank; the needed estimate uses ||Qw||<=||w||. No verdict is a premise. The exact original text follows.\n\n'
proof=core+intro+old_s+b'\n\n'+old+b'\n\n# Carrying dependency appendix B: exact complete phase037 foundation F\n\nThis is the full F section, from its heading up to but excluding the new shielding proof. It supplies the fixed-sphere compact outgoing form, not a black-box moving-domain result.\n\n'+f
s=(base/'S.md').read_bytes()
for name,raw in [('P.md',proof),('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',proof)]:
    p=base/name
    if p.exists(): raise RuntimeError('refuse overwrite '+name)
    p.write_bytes(raw)
request={'statement':s.decode('utf-8'),'proof':proof.decode('utf-8')}
(base/'req1.json').write_text(json.dumps(request,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
binding={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'native_tool':'verify_proof_service','timeout_seconds_unchanged':3600,'scope':'S(A-E) only; original unresolved','statement':{'bytes':len(s),'sha256':sha(s)},'proof':{'bytes':len(proof),'sha256':sha(proof)},'request_utf8_strings_exact':True,'dependencies':[{'path':str(parent.relative_to(root)/'SUBMITTED_STATEMENT.md'),'bytes':len(old_s),'sha256':sha(old_s),'operation':'exact full byte inclusion'},{'path':str(parent.relative_to(root)/'SUBMITTED_PROOF.md'),'bytes':len(old),'sha256':sha(old),'operation':'exact full byte inclusion'},{'path':str(fpath.relative_to(root)),'source_bytes':len(fb),'source_sha256':sha(fb),'extracted_byte_start':start,'extracted_byte_end_exclusive':end,'bytes':len(f),'sha256':sha(f),'operation':'exact byte substring; complete F section'}]}
(base/'INPUT_BINDING_REQ1.json').write_text(json.dumps(binding,indent=2),encoding='utf-8',newline='\n')
(base/'REQUEST_STATUS.json').write_text(json.dumps({'status':'prepared_not_dispatched','request':'req1.json','stage_completed_requests_before_this':2,'continuation_completed_requests':0,'pending':False},indent=2),encoding='utf-8',newline='\n')
print(json.dumps(binding,indent=2))
