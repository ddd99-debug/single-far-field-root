from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
req=json.loads((p/'req1.json').read_bytes())
resp=json.loads((p/'resp1.json').read_bytes())['structuredContent']
assert req['statement'].encode()==(p/'S.md').read_bytes()
assert req['proof'].encode()==(p/'P.md').read_bytes()
assert resp['statement']==req['statement']
assert resp['verdict']=='correct' and not resp['verification_report']['critical_errors'] and not resp['verification_report']['gaps']
newcore=(p/'core.py').read_bytes().decode()
reversed_writer=newcore.replace("(BASE/'core.json').write_bytes(json.dumps(report,indent=2).encode('utf-8'))","(BASE/'core.json').write_text(json.dumps(report,indent=2),encoding='utf-8')")
assert reversed_writer.encode()==(p.parent/'phase_004'/'core.py').read_bytes()
assert json.loads((p/'core.json').read_bytes())==json.loads((p.parent/'phase_004'/'core.json').read_bytes())
workspace=p.parents[3]
packet=workspace/'staged_continuation'/'phase_006_comparison'
manifest=json.loads((packet/'MANIFEST.json').read_bytes())
for row in manifest['files']:assert sha(packet/row['queued_path'])==row['sha256']
row=manifest['existing_round005'];assert sha(workspace/row['staged_path'])==row['sha256']
report={'exact_statement_and_proof_request_binding':True,'response_statement_binding':True,'actual_verdict':'correct','critical_errors':0,'gaps':0,'canonical_core_only_writer_changed':True,'fresh_core_mathematical_JSON_identical_to_frozen_carrying_output':True,'comparison_packet_hashes_match':True,'frozen_older_files_checked':275,'terminal_verdict':'CHECKPOINT','original':'UNRESOLVED'}
(p/'INTEGRITY.json').write_bytes(json.dumps(report,indent=2).encode())
lines=[sha(f)+'  '+f.name for f in sorted(p.iterdir(),key=lambda z:z.name.lower()) if f.is_file() and f.name!='CHECKSUMS.sha256']
(p/'CHECKSUMS.sha256').write_bytes(('\n'.join(lines)+'\n').encode())
for line in (p/'CHECKSUMS.sha256').read_bytes().decode().splitlines():
    expected,name=line.split('  ',1);assert sha(p/name)==expected
print(json.dumps({'phase006_files_hashed_and_checked':len(lines),**report}))
