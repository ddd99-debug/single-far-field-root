"""Read-only mathematical-file and preserved-history hashes; no model/DB/API writes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
A=Path(__file__).resolve().parents[1]
G=A.parent/'continuation_097/native/generation'
P=G/'results/c018_topology/T015'
def digest(b): return hashlib.sha256(b).hexdigest()
def load(f): return json.loads(f.read_bytes())
def audit(rows,root=None):
    bad=[]
    for r in rows:
        f=(root/r['path']) if root else Path(r['path'])
        if not f.is_file():bad.append({'path':str(f),'kind':'MISSING'});continue
        b=f.read_bytes()
        if len(b)!=r['bytes'] or digest(b)!=r['sha256']:bad.append({'path':str(f),'kind':'CHANGED','actual_sha256':digest(b)})
    return {'files':len(rows),'all_unchanged':not bad,'differences':bad}
old=audit(load(A/'runtime/OLD_NATIVE_BOUNDARY_HASHES.json')['files'],G)
config=audit(load(A/'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json'))
packets={}
for name in ('review_packet001','review_packet002'):
    home=P/name;binding=load(home/'BINDING.json');bad=[]
    for r in binding['files']:
        b=(home/r['packet_path']).read_bytes()
        if len(b)!=r['bytes'] or digest(b)!=r['sha256']:bad.append(r['packet_path'])
    packets[name]={'files':len(binding['files']),'binding_sha256':digest((home/'BINDING.json').read_bytes()),'all_exact':not bad,'differences':bad}
first=load(P/'review_packet001/BINDING.json')['files']
second=load(P/'review_packet002/BINDING.json')['files']
left={r['packet_path']:r for r in first}; right={r['packet_path']:r for r in second}
delta={'unchanged':[n for n in left if n in right and left[n]['sha256']==right[n]['sha256']], 'changed':[n for n in left if n in right and left[n]['sha256']!=right[n]['sha256']], 'new':[n for n in right if n not in left],'missing':[n for n in left if n not in right]}
reports={}
for role in ('R1','R2'):
    for name in ('FIRST_REPORT.md','ADDENDUM_PACKET002.md'):
        f=P/'reviews'/role/name;b=f.read_bytes();reports[role+'/'+name]={'bytes':len(b),'sha256':digest(b)}
rec={'schema':'c110-root-file-boundary-check-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'old_native_material':old,'configuration_hashes_only':config,'packets':packets,'packet_delta':delta,'report_bindings':reports,'model_requests_or_configuration_changes':False,'semantic_reading_is_separate':'ROOT_READ_SCOPE.md'}
out=A/'runtime/FINAL_BOUNDARY_CHECK.json'
assert not out.exists(),str(out)
out.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'old_native_files':old['files'],'old_native_unchanged':old['all_unchanged'],'config_sources':config['files'],'config_unchanged':config['all_unchanged'],'packets':{k:{x:v[x] for x in ('files','all_exact','binding_sha256')} for k,v in packets.items()},'delta':{k:len(v) for k,v in delta.items()}}))
assert old['all_unchanged'] and config['all_unchanged'] and all(x['all_exact'] for x in packets.values()) and not delta['missing']
