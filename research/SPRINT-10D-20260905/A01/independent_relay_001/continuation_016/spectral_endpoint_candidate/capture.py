from pathlib import Path
import hashlib,json,datetime
R=Path(__file__).resolve().parent;B=R.parent.parent
names={
 'good_radii_STATEMENT.md':'.runtime/c016_good_radii_audit_001/STATEMENT.md',
 'good_radii_PROOF.md':'.runtime/c016_good_radii_audit_001/PROOF.md',
 'interface_STATEMENT.md':'.runtime/c016_mellin_interface_attack_001/STATEMENT.md',
 'interface_PROOF.md':'.runtime/c016_mellin_interface_attack_001/PROOF.md'}
rows=[]
for n,s in names.items():
 p=B/s;b=p.read_bytes();q=R/'sources'/n;q.parent.mkdir(exist_ok=True)
 with q.open('xb') as f:f.write(b)
 assert q.read_bytes()==p.read_bytes()==b
 rows.append({'source_relative_to_relay':s,'snapshot':'sources/'+n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
v={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Actual frozen author dependencies, not native acceptance. Originals unchanged.','sources':rows}
with (R/'SOURCE_BINDING.json').open('xb') as f:f.write((json.dumps(v,indent=2)+'\n').encode())
print(json.dumps(v,indent=2))
