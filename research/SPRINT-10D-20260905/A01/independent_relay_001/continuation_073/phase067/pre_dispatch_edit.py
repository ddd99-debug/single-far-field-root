from pathlib import Path
import json,hashlib,datetime
p=Path(__file__).resolve().parent
old=p/'pre_dispatch_v1'
old.mkdir(exist_ok=False)
for n in ['S.md','P_CORE.md','P.md','SUBMITTED_STATEMENT.md','SUBMITTED_PROOF.md','req1.json','REQUEST_BINDING_PRE.json']:
    (old/n).write_bytes((p/n).read_bytes())
s=(p/'S.md').read_text(encoding='utf-8')
s=s.replace('let A,B be ANY fixed smooth bounded sets','let A,B be ANY fixed bounded open one-sided C-infinity sets')
s=s.replace('Let C be any original-admissible common obstacle disjoint from closure B,','Let C be any original-admissible common obstacle with closure(C) disjoint from closure(B),')
t=(p/'P_CORE.md').read_text(encoding='utf-8')
t=t.replace('The full outgoing field is still u_e, since B is only a target.','The full actual total field is still u_e, since B is only a target; only its scattered part is outgoing.')
(p/'S.md').write_text(s,encoding='utf-8',newline='\n')
(p/'P_CORE.md').write_text(t,encoding='utf-8',newline='\n')
proof=t.encode('utf-8')
for name in ['phase040_complete_P','phase033_complete_C']:
    proof+=('\n\n---\n# COMPLETE EXACT REUSED DEPENDENCY: '+name+'\n\n').encode()+(p/(name+'.md')).read_bytes()
sb=s.encode('utf-8')
for n,b in [('P.md',proof),('SUBMITTED_STATEMENT.md',sb),('SUBMITTED_PROOF.md',proof)]: (p/n).write_bytes(b)
(p/'req1.json').write_text(json.dumps({'statement':s,'proof':proof.decode('utf-8')},ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
binding=json.loads((old/'REQUEST_BINDING_PRE.json').read_text(encoding='utf-8'))
binding.update(prepared_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='prepared_not_dispatched',transport='Exact UTF8 strings; measured files and dependency bytes are all LF (zero CRLF). No normalization in request strings.')
binding['files']={n:{'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'CRLF':b.count(b'\r\n'),'LF':b.count(b'\n')} for n,b in [('SUBMITTED_STATEMENT.md',sb),('SUBMITTED_PROOF.md',proof)]}
(p/'REQUEST_BINDING_PRE.json').write_text(json.dumps(binding,indent=2),encoding='utf-8')
(p/'PRE_DISPATCH_EDITS.md').write_text('''# Actual unsubmitted preflight edits

No verifier request had been dispatched. The complete prior prepared bytes are preserved in pre_dispatch_v1. The final candidate clarifies closure(C) disjoint closure(B), explicitly says bounded open one-sided C-infinity, and changes one informal phrase from full outgoing field to full actual total field (only its scattered part is outgoing). The original full proof already used positive closure separation and the original plane plus outgoing decomposition. These are preflight corrections, not a mathematical rejection or resubmission.

The initial ordered patch failed before applying any edit because it tried to match the opening paragraph after a later section. The subsequent script preserved S0/P_CORE0 and applied the edits. The first binding's generic mixed-newline description was inaccurate: measured source and candidate bytes all have zero CRLF. The current binding states the measured LF reality; the old descriptor is preserved.
''',encoding='utf-8')
print(json.dumps(binding,indent=2))
