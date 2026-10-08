"""Bind the final expanded LOCAL_ONLY inventory without relaxing old exclusions."""
from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
H=Path(__file__).resolve().parent
src=H/'curate_cb_7h_01_005.py'
dst=H/'curate_cb_7h_01_006.py'
assert not dst.exists()
old=src.read_bytes(); text=old.decode('utf-8')
needle="inventory = load(N / 'LOCAL_ONLY_INVENTORY_001.json')"
replacement="""inventory_raw = (N / 'LOCAL_ONLY_INVENTORY_002.json').read_bytes()
ready = load(N / 'FINAL_READY.json')
ready_inventory = next(v for v in ready['hashes'] if v['path']=='LOCAL_ONLY_INVENTORY_002.json')
assert sha(inventory_raw)==ready_inventory['sha256']
inventory = json.loads(inventory_raw)
assert inventory['supersedes_for_archive']=='LOCAL_ONLY_INVENTORY_001.json retained unchanged'
assert len(inventory['files'])==ready['local_only_file_count']
old_inventory=load(N / 'LOCAL_ONLY_INVENTORY_001.json')
old_rows=old_inventory.get('files',old_inventory.get('entries'))
assert isinstance(old_rows,list)
by_name={r['path']:r for r in inventory['files']}
assert len(by_name)==len(inventory['files'])
for r in old_rows:
    assert r['path'] in by_name
    assert by_name[r['path']]['bytes']==r['bytes'] and by_name[r['path']]['sha256']==r['sha256']
# Normalize the final native-relative schema for the existing exact verifier.
normalized=[]
for r in inventory['files']:
    rel=Path(r['path'])
    assert not rel.is_absolute() and '..' not in rel.parts
    normalized.append({'path':native_prefix+rel.as_posix(),'bytes':r['bytes'],'sha256':r['sha256'],'reason':r['reason']})
inventory=normalized"""
assert text.count(needle)==1
text=text.replace(needle,replacement)
dst.write_text(text,encoding='utf-8',newline='\n')
sha=lambda b:hashlib.sha256(b).hexdigest()
assert src.read_bytes()==old
receipt={'recorded_utc':datetime.now(timezone.utc).isoformat(),'source':src.name,'source_sha256':sha(old),'target':dst.name,'target_sha256':sha(dst.read_bytes()),'change':'Use FINAL_READY-pinned inventory002, verify all old001 exclusions remain byte-identical, normalize only relative-path schema for existing guards. No excluded body becomes eligible.','privacy_guard_weakened':False,'mathematical_source_changed':False,'remote_writes':0,'curator_executed':False}
(H/'CURATOR_ADAPTATION_006.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt,ensure_ascii=False))
