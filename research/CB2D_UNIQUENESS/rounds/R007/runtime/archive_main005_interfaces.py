from publication import *
G=ROOT/'native/generation';dest=D/'native_main_handoff_005'
assert (R/'dispatches/MAIN_005/COMPLETION.json').exists()
assert not dest.exists();dest.mkdir(parents=True)
rows=[]
for p in sorted((G/'runtime').glob('*005*.json')):
 raw=p.read_bytes();json.loads(raw);(dest/p.name).write_bytes(raw)
 rows.append({'source':p.relative_to(G).as_posix(),'archived_name':p.name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
assert rows
put(dest/'INTERFACE_RETURN_MANIFEST.json',{'at_utc':now(),
 'scope':'Exact saved public native API returns from MAIN005. No private model reasoning. Text API transport is not a claim of original file byte preservation.',
 'same_main':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','files':rows})
print(json.dumps({'public_interface_returns':len(rows)}))
