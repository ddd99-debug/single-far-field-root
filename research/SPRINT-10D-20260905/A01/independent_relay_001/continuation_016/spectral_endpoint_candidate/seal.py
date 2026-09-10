from pathlib import Path
import json,hashlib,datetime,ast
R=Path(__file__).resolve().parent;B=R.parent.parent
H=lambda b:hashlib.sha256(b).hexdigest()
J=lambda x:(json.dumps(x,indent=2)+'\n').encode()
def put(n,b):
 with (R/n).open('xb') as f:f.write(b)
 assert (R/n).read_bytes()==b
for p in R.glob('*.py'):ast.parse(p.read_text(encoding='utf8'))
src=json.loads((R/'SOURCE_BINDING.json').read_bytes())
for x in src['sources']:
 b=(R/x['snapshot']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256']
 assert (B/x['source_relative_to_relay']).read_bytes()==b
b=(R/'EXACT_CHECKS.json').read_bytes();o=(R/'exact_checks.stdout.txt').read_bytes();err=(R/'exact_checks.stderr.txt').read_bytes();j=json.loads(b)
assert json.loads(o)==j and err==b'' and H((R/'exact_checks.py').read_bytes())==j['code_sha256']
receipt={'status':'AUTHOR_COMPLETE_PROOF_SEALED_NOT_FRESH','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_capture':{'tool':'89a08b','exit':0},'exact_diagnostic':{'tool':'3b84a1','exit':0,'actual_output_time':j['at_utc'],'cases':len(j['cases']),'low_modes':len(j['low_modes'])},'raw_output':{'bytes':len(b),'sha256':H(b)},'stdout':{'bytes':len(o),'sha256':H(o)},'stderr':{'bytes':len(err),'sha256':H(err)},'complete_parsed_output_matches':True,'raw_output_equals_stdout_bytes':b==o,'actual_failures':[],'mathematical_status':'AUTHOR_CANDIDATE','native_models_verifiers':0,'source_modifications':0,'public_writes':0,'original_goal':'UNRESOLVED'}
put('ACTUAL_RECEIPT.json',J(receipt))
rows=[]
for p in sorted(R.rglob('*')):
 if p.is_file():
  b=p.read_bytes();rows.append({'path':p.relative_to(R).as_posix(),'bytes':len(b),'sha256':H(b)})
put('MANIFEST.json',J({'format':'c016-spectral-endpoint-author-seal-v1','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'status':'AUTHOR_NOT_FRESH','new_native_models':0}))
put('CHECKSUMS.sha256',(''.join(x['sha256']+'  '+x['path']+'\n' for x in rows)+H((R/'MANIFEST.json').read_bytes())+'  MANIFEST.json\n').encode())
for x in rows:assert H((R/x['path']).read_bytes())==x['sha256']
print(json.dumps({'status':'FROZEN','files':len(rows)+2,'artifacts':[{'path':n,'bytes':(R/n).stat().st_size,'sha256':H((R/n).read_bytes())} for n in ['STATEMENT.md','PROOF.md','ADVERSE_EXAMPLES.md','SOURCES_AND_SCOPE.md','READOUT.md','ACTUAL_RECEIPT.json','MANIFEST.json','CHECKSUMS.sha256']]},indent=2))
