from pathlib import Path
import json,hashlib,datetime
B=Path(__file__).resolve().parent
P=B.parent
inv=json.loads((P/'FILE_INVENTORY.json').read_bytes())
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'historical phase061 FILE_INVENTORY.json','exact':[],'authorized_pointer_updates':[],'unexpected':[]}
for f in inv['files']:
    v=(P/f['path']).read_bytes(); h=hashlib.sha256(v).hexdigest()
    if h==f['sha256'] and len(v)==f['bytes']: out['exact'].append(f['path']);continue
    if f['path'] in ['RESUME.md','PROGRESS.json']:
        rec={'path':f['path'],'old':f,'current_bytes':len(v),'current_sha256':h}
        if f['path']=='RESUME.md':
            prefix=v[:f['bytes']]; rec['old_bytes_preserved_as_prefix']=hashlib.sha256(prefix).hexdigest()==f['sha256']
            if rec['old_bytes_preserved_as_prefix']:
                (B/'parent_RESUME_before_append_exact.md').write_bytes(prefix)
        else:
            o=json.loads(v); o.pop('continuation_002',None)
            candidates=[(json.dumps(o,ensure_ascii=False,indent=2)+ending).replace('\n',nl).encode('utf-8') for ending in ['', '\n'] for nl in ['\n','\r\n']]
            matches=[v for v in candidates if hashlib.sha256(v).hexdigest()==f['sha256']]
            candidate=matches[0] if matches else candidates[0]
            rec['old_json_reconstruction_matches_hash']=bool(matches)
            if rec['old_json_reconstruction_matches_hash']:
                (B/'parent_PROGRESS_before_pointer_RECONSTRUCTED_exact.json').write_bytes(candidate)
        out['authorized_pointer_updates'].append(rec)
    else: out['unexpected'].append({'path':f['path'],'expected':f,'actual_sha256':h,'actual_bytes':len(v)})
(B/'PARENT_PRESERVATION.json').write_bytes(json.dumps(out,ensure_ascii=False,indent=2).encode('utf-8'))
print(json.dumps({'exact_count':len(out['exact']),'pointer_updates':out['authorized_pointer_updates'],'unexpected':out['unexpected']},ensure_ascii=False))
if out['unexpected']:raise SystemExit(1)
