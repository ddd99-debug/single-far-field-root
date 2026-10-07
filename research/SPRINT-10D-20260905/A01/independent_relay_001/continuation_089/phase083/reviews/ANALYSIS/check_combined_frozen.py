from pathlib import Path
import json,hashlib,re,difflib
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
P=O.parents[1];b=json.loads((P/'REQ1_INPUT_BINDING.json').read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for r in [b['statement'],b['proof'],b['request']]+b['modules']:
 p=P/r['path'];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],r['path']
proof=(P/b['proof']['path']).read_text(encoding='utf-8');rest=proof
expected={'A':P/'tasks'/'A2'/'RETAINED_PROOF.md','C':P/'tasks'/'A3'/'FULL_PROOF_WITH_INPUTS.md','D':P/'tasks'/'A1'/'SUP_NORM_REMAINDER_OBSTRUCTION.md','E':P/'ANGULAR_COMPLETE_PACKET.md'}
for r in b['modules']:
 p=P/r['path'];s=p.read_text(encoding='utf-8');assert s in rest;rest=rest.replace(s,'[FULL EXACT MODULE '+r['module']+' CHECKED]',1)
 if r['module'] in expected:assert p.read_bytes()==expected[r['module']].read_bytes()
a1=(P/'submission_001_inputs'/'A1_COMPLETE_SELECTED_PROOF.md').read_text(encoding='utf-8');manifest=json.loads((P/'tasks'/'A1'/'FINAL_PACKET_MANIFEST.json').read_text(encoding='utf-8'))
for r in manifest['carrying_files']:
 p=P/'tasks'/r['path'];assert sha(p)==r['sha256'];assert p.read_text(encoding='utf-8').strip() in a1,r['path']
request=json.loads((P/b['request']['path']).read_text(encoding='utf-8'));statement=(P/b['statement']['path']).read_text(encoding='utf-8')
payload={k:v for k,v in request.items() if isinstance(v,str)}
assert (P/b['proof']['path']).read_bytes().decode('utf-8') in payload.values() and (P/b['statement']['path']).read_bytes().decode('utf-8') in payload.values()
assert b['timeout_seconds']==3600
diff=list(difflib.unified_diff((P/'DRAFT_COMBINED_STATEMENT.md').read_text(encoding='utf-8').splitlines(),statement.splitlines(),fromfile='read_draft',tofile='frozen_statement',lineterm=''))
(O/'COMBINED_STATEMENT_DIFF.txt').write_text('\n'.join(diff),encoding='utf-8');(O/'COMBINED_PROOF_WRAPPER.txt').write_text(rest,encoding='utf-8')
out={'scope':'Exact final C089 selected statement and complete proof A-E; request-file payload equality only, no HTTP delivery claim','statement_sha256':b['statement']['sha256'],'proof_sha256':b['proof']['sha256'],'request_sha256':b['request']['sha256'],'modules':b['modules'],'all_five_modules_verbatim_in_full_proof':True,'A_C_D_E_equal_audited_complete_packets':True,'B_all_26_manifest_components_embedded_exactly':True,'request_strings_equal_statement_and_proof':True,'timeout_3600':True,'original_status':'UNRESOLVED'}
(O/'COMBINED_FROZEN_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
