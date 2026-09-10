from pathlib import Path
import hashlib,ast,difflib,json
r=Path(__file__).resolve().parent
old=(r/'test_uniform_m_v2.py').read_bytes()
assert hashlib.sha256(old).hexdigest()=='7b3c644f38aea515283449692b7ff42d8fd9a3f5e59e3a945a2725252d7b177c'
new=old.replace(b"'m':4",b"'m':m").replace(b"_UNIFORM_DIAGNOSTIC_V2.json",b"_UNIFORM_DIAGNOSTIC_V3.json")
assert new!=old and b"'m':4" not in new
ast.parse(new)
with (r/'test_uniform_m_v3.py').open('xb') as f:f.write(new)
diff=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile='test_uniform_m_v2.py',tofile='test_uniform_m_v3.py'))
with (r/'UNIFORM_PROBE_METADATA_V3.diff').open('x',encoding='utf8',newline='\n') as f:f.write(diff)
note={'kind':'ACTUAL_METADATA_ERROR_PRESERVED','old_run':'a52638','old_driver_sha256':hashlib.sha256(old).hexdigest(),
 'issue':'Actual argv=5 and all computed kappa/index ranges used m=5, but the report retained the original literal m:4. Raw old report is preserved unchanged and not treated as a clean certificate.',
 'repair':'New exact driver changes the metadata to the actual variable m; a new output name preserves the old raw record. Recalculation required.',
 'new_driver_sha256':hashlib.sha256(new).hexdigest()}
with (r/'UNIFORM_PROBE_METADATA_FAILURE.json').open('x',encoding='utf8') as f:json.dump(note,f,indent=2);f.write('\n')
print(json.dumps(note,indent=2))
