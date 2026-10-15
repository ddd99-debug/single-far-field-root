from pathlib import Path
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c138'
sources=[]
for name in ('SOURCE_BINDINGS_001.json','SOURCE_BINDINGS_002.json'):
    raw=(A/name).read_bytes();obj=json.loads(raw)
    for row in obj['sources']:
        sources.append((row,name,hashlib.sha256(raw).hexdigest()))
lines=['# Fixed source links and exact dependency boundary','',
       'This is a nonmodel provenance index. It does not add a mathematical premise or extend any verdict. The precise carrying scope is DEPENDENCIES_PACKET_002.md.','',
       'C059 supplies the complete sphere response, punctured continuation and different-concentric-sphere exclusion. C137 is predecessor scope/context only; its proof is not a carrying dependency of the C138 packet. Source acceptance records are provenance, not a replacement for the complete proofs.','',
       '| Source | Fixed repository object | Bytes | SHA-256 |','|---|---|---:|---|']
seen=set()
for row,name,binding in sources:
    key=(row['ref'],row['path'])
    if key in seen:continue
    seen.add(key)
    url='https://github.com/ddd99-debug/single-far-field-root/blob/'+row['ref']+'/'+row['path']
    lines.append('| '+row['local_name']+' | [fixed source]('+url+') | '+str(row['bytes'])+' | `'+row['sha256']+'` |')
p=M/'DEPENDENCY_SOURCE_LINKS_001.md';assert not p.exists();p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'source_links':len(seen),'proof_scope_changed':False}))
