from pathlib import Path
import json,hashlib,datetime
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'runtime/FIXED_HISTORY_MANIFEST.json').read_text(encoding='utf-8'))
index={r['id']:r for r in manifest['sources']}
out=root/'runtime/R_004_REFERENCE_SUPPLY.json'
assert not out.exists()
rows=[]
for name in ['R001_BOUNDARY_ORDER','R001_ACTIVE_CELLS','R001_ERRATA']:
 entry=index[name];src=root/entry['local'];b=src.read_bytes()
 assert hashlib.sha256(b).hexdigest()==entry['sha256']
 dest=root/'native/R/data/cb2d/CB2D-R001-20261016.refs'/f'{name}.md'
 existed=dest.exists()
 if existed:assert dest.read_bytes()==b
 else:
  with dest.open('xb') as f:f.write(b)
 rows.append({'source':entry,'destination':str(dest),'already_present':existed,'exact_bytes_equal':dest.read_bytes()==b})
receipt={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'R','stage':'R_004','reason':'Actual R004 visible progress reports two carrying historical files absent from its initially limited context. They are now supplied from the already fixed source manifest.','read_claim':'File delivery only. No claim that the running reviewer has received a new model message or read the late files; actual subsequent tool evidence is required. Missing-at-first-check history remains.','files':rows,'old_files_mutated':False}
out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'at_utc':receipt['at_utc'],'new_files':sum(not x['already_present'] for x in rows)}))
