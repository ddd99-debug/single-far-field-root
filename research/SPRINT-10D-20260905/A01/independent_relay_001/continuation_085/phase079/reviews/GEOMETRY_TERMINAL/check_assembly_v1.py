from pathlib import Path
import hashlib, json, difflib
root=Path.cwd().resolve()
base=root/'results/c018_original/C018_NATIVE_LEAD_001/phase_079'
out=base/'reviews/GEOMETRY_TERMINAL'
manifest=json.loads((base/'DRAFT_INPUT_BINDING_v1.json').read_text(encoding='utf-8-sig'))
proof=(base/'P_DRAFT_v1.md').read_bytes()
core=(base/'P_CORE_DRAFT_v1.md').read_bytes()
def sha(b): return hashlib.sha256(b).hexdigest()
def norm(b): return b.decode('utf-8-sig').replace('\r\n','\n').strip()
def local_read(p):
    p=p.resolve()
    if not p.is_relative_to(root): raise RuntimeError('outside workspace')
    return p.read_bytes()
checks={'statement':{}, 'core':{}, 'proof':{}, 'modules':[]}
for key in ['statement','core','proof']:
    info=manifest[key]; data=local_read(base/info['file'])
    checks[key]={'observed_sha256':sha(data),'matches_manifest':sha(data)==info['sha256'],'bytes':len(data)}
checks['core']['exact_prefix_of_assembled']=proof.startswith(core)
checks['core']['exact_assembled_occurrences']=proof.count(core)
checks['core']['first_byte_offset']=proof.find(core)
previous=-1
for entry in manifest['modules']:
    data=local_read(base/entry['file']); at=proof.find(data)
    item={'file':entry['file'],'observed_sha256':sha(data),'matches_manifest':sha(data)==entry['sha256'],
          'bytes':len(data),'matches_declared_bytes':len(data)==entry['bytes'],
          'exact_assembled_occurrences':proof.count(data),'first_byte_offset':at,
          'in_manifest_order':at>previous}
    previous=at
    checks['modules'].append(item)
oldproof=local_read(root/'staged_continuation/terminal_stage_20260926e/carrying_inputs/C084_PROOF.md')
oldstatement=local_read(root/'staged_continuation/terminal_stage_20260926e/carrying_inputs/C084_STATEMENT.md')
for item in checks['modules'][:3]:
    data=local_read(base/item['file'])
    old=oldstatement if 'STATEMENT' in item['file'] else oldproof
    item['normalized_exact_substring_of_previously_read_C084']=norm(data) in norm(old)
delta={}
for kind in ['STATEMENT','PROOF']:
    p1=base/'tasks/R2'/f'{kind}_v1.md';p2=base/'tasks/R2'/f'{kind}_v2.md'
    a=local_read(p1).decode('utf-8-sig').splitlines(keepends=True)
    b=local_read(p2).decode('utf-8-sig').splitlines(keepends=True)
    delta[kind]=''.join(difflib.unified_diff(a,b,fromfile=p1.name,tofile=p2.name))
checks['R2_v1_to_v2_diff']=delta
cursor=0
wrappers=[]
for payload in [core]:
    at=proof.find(payload,cursor)
    wrappers.append(proof[cursor:at].decode('utf-8'))
    cursor=at+len(payload)
for entry in manifest['modules']:
    payload=local_read(base/entry['file'])
    at=proof.find(payload,cursor)
    wrappers.append(proof[cursor:at].decode('utf-8'))
    cursor=at+len(payload)
wrappers.append(proof[cursor:].decode('utf-8'))
checks['assembled_wrapper_text']=wrappers
path=out/'ASSEMBLY_CHECK_v1.json'
path.write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(checks,ensure_ascii=False,indent=2))
