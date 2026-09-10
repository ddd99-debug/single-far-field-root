"""Seal the bounded private author proof, sources and exact diagnostics."""
from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parent;B=R.parent.parent
H=lambda b:hashlib.sha256(b).hexdigest()
J=lambda x:(json.dumps(x,indent=2)+'\n').encode()
def put(n,b):
 with (R/n).open('xb') as f:f.write(b)
 assert (R/n).read_bytes()==b
bindings=json.loads((R/'SOURCE_BINDING.json').read_bytes())
for x in bindings['sources']:
 b=(R/x['snapshot']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256']
 assert (B/x['path_relative_to_relay']).read_bytes()==b
raw=(R/'EXACT_CHECKS.json').read_bytes();stdout=(R/'exact_checks.stdout.txt').read_bytes();stderr=(R/'exact_checks.stderr.txt').read_bytes()
assert json.loads(raw)==json.loads(stdout) and stderr==b''
out=json.loads(raw);assert out['code_sha256']==H((R/'exact_checks.py').read_bytes())
receipt={'status':'AUTHOR_PROOF_AND_EXACT_DIAGNOSTICS_SEALED_NOT_FRESH','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'capture_tool':'375dcf','capture_exit':0,'exact_diagnostic_tool':'75db45','exact_diagnostic_exit':0,'actual_diagnostic_time':out['at_utc'],'angular_cases':out['angular_cases'],'matrix_cases':len(out['matrix_and_semigroup_cases']),'counterexample_finite_cases':len(out['counterexample_ratios']),'raw_json':{'bytes':len(raw),'sha256':H(raw)},'stdout':{'bytes':len(stdout),'sha256':H(stdout)},'stderr':{'bytes':len(stderr),'sha256':H(stderr)},'parsed_whole_json_equal':True,'raw_json_stdout_byte_equal':raw==stdout,'new_native_models_verifiers':0,'public_writes':0,'original_goal':'UNRESOLVED','mathematical_status':'AUTHOR_CANDIDATE','source_complete_byte_preservation':True}
put('ACTUAL_RECEIPT.json',J(receipt))
rows=[]
for p in sorted(R.rglob('*')):
 if p.is_file():
  b=p.read_bytes();rows.append({'path':p.relative_to(R).as_posix(),'bytes':len(b),'sha256':H(b)})
put('MANIFEST.json',J({'format':'c016-mellin-interface-author-seal-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'status':'AUTHOR_NOT_FRESH_VERIFIED','new_native_runs':0,'no_source_modifications':True}))
put('CHECKSUMS.sha256',(''.join(x['sha256']+'  '+x['path']+'\n' for x in rows)+H((R/'MANIFEST.json').read_bytes())+'  MANIFEST.json\n').encode())
for x in rows:assert H((R/x['path']).read_bytes())==x['sha256']
print(json.dumps({'status':'FROZEN','files':len(rows)+2,'artifacts':[{ 'path':n,'bytes':(R/n).stat().st_size,'sha256':H((R/n).read_bytes())} for n in ['STATEMENT.md','PROOF.md','SOURCES_AND_SCOPE.md','ADVERSARIAL_READOUT.md','ACTUAL_RECEIPT.json','MANIFEST.json','CHECKSUMS.sha256']]},indent=2))
