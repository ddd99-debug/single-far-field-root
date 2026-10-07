"""Select only current used historical source aliases; no corpus recensus or calls."""
from pathlib import Path
import hashlib,json
H=Path(__file__).resolve().parent
A=H.parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P=G/'results/c018_topology/T014'
manifest=json.loads((A/'INPUT_MANIFEST.json').read_bytes())['entries']
by_path={r['staged_path']:r for r in manifest}
selected=json.loads((P/'authors/H-full/SOURCE_VALIDATION_002.json').read_bytes())
missing={r['blob_oid'] for r in selected if r['path'] not in by_path}
indexed={}
if missing:
    with (G/'inputs/c107/BLOB_INDEX.jsonl').open(encoding='utf-8') as stream:
        for line in stream:
            row=json.loads(line)
            if row['blob_oid'] in missing:
                indexed[row['blob_oid']]=row
                if len(indexed)==len(missing): break
assert set(indexed)==missing
files=[]
for r in selected:
    source=G/r['path']
    raw=source.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    assert r['matches'] is True and len(raw)==r['actual_bytes'] and digest==r['actual_sha256']
    if r['path'] in by_path:
        binding=by_path[r['path']]
        assert digest==binding['sha256'] and len(raw)==binding['bytes']
    else:
        binding=indexed[r['blob_oid']]
        assert binding['pre_C106_reachable'] is True
        assert digest==binding['sha256'] and len(raw)==binding['bytes']
    files.append({'source':str(source),'archive':'dependencies/objects/'+r['blob_oid']+source.suffix.lower(),
        'bytes':len(raw),'sha256':digest,'bindings':[binding],
        'read_scope':[{'role':'H-full / other source registries',
        'scope':'Use actual per-role READ_SCOPE_AND_PREDECESSORS; whole C105 archive is PARTIAL after Parts I-X and embedded old corpus. Byte copy is not fresh validation.'}],
        'carrying_current_forward_theorem':False})
dest=H/'DEPENDENCY_COPY_PLAN.json'
assert not dest.exists()
dest.write_text(json.dumps({'schema':'c109-selected-dependency-copy-plan-v1',
    'baseline':'c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4','files':files,
    'corpus_reenumerated':False,'source_index':'Targeted existing frozen C107 index only',
    'new_forward_theorem':'Self-contained packet02; C037 full noncarrying prior is already copied inside current packets.',
    'J14':'Diagnostic only, exact uploaded locators/hashes in author source registry; no duplicate body needed.',
    'public_papers':'LOCAL_ONLY; background, not theorem dependencies',
    'root_full_read_limit':'ROOT_READ_SCOPE.md; alias presence is not full-read or old-verdict promotion.'},
    ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'selected_objects':len(files),'bytes':sum(r['bytes'] for r in files),'new_forward_theorem_old_premises':0,'network_Git_Goal_model_calls':0}))

