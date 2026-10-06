"""Pin only relevant frozen prerequisites; copying is not semantic reading or acceptance."""
from pathlib import Path
import json, hashlib
A=Path(__file__).resolve().parents[1]; R=A.parent
BASE='dd1c01d1ab9afba4d86927998f8b404a08c9c816'
sha=lambda b:hashlib.sha256(b).hexdigest()
old=json.loads((R/'continuation_117/runtime/publication/DEPENDENCY_COPY_PLAN.json').read_bytes())
assert not (A/'runtime/publication/DEPENDENCY_COPY_PLAN.json').exists()
files=[]
for row in old['files']:
    if row['archive'].startswith('dependencies/C116/reviews/'): continue
    source=Path(row['source']); b=source.read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256']
    files.append({**row,'scope':
        'Frozen source of the old attained anchor, full response/strong recovery or off-zero prerequisite. '
        'No replay, new-domain assumption, or inherited C118 acceptance. Root read scope is separately recorded.'})
names=['RESULT.md','RESUME.md','ROOT_MATHEMATICAL_ADJUDICATION.md',
       'RESUME_POST_ARCHIVE004.md',
       'topology_T022/lead/001_ENDPOINT_COMPARISON_TEST.md',
       'topology_T022/lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md',
       'topology_T022/lead/003_DOMAIN_COMPARISON_AND_CURRENT_SELECTION.md',
       'topology_T022/lead/004_NATURAL_NORMALIZED_GEOMETRY_TEST.md',
       'topology_T022/lead/005_ACTUAL_ANCHOR_DUAL_SUBSTITUTION.md',
       'topology_T022/lead/007_SPHERICAL_FORWARD_CONSTANTS.md',
       'topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md',
       'topology_T022/authors/A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md',
       'topology_T022/authors/B/007_ACTUAL_ANCHOR_COMMUTATOR_AND_FEEDBACK_TEST.md',
       'topology_T022/NATURAL_CONTROL_DRIFT.md',
       'topology_T022/ACTUAL_FAMILY_AND_SOURCE.md']
for name in names:
    source=R/'continuation_117'/name
    assert source.is_file(),str(source)
    b=source.read_bytes()
    files.append({'source':str(source),'archive':'dependencies/C117/'+name,
                  'bytes':len(b),'sha256':sha(b),
                  'scope':'Required frozen C117 author-level source, decomposition, comparison or limitations. '
                          'AUTHOR_RESEARCH; no prior label carried to a C118 conclusion.'})
out={'schema':'c118-frozen-selected-dependency-plan-v1','baseline':BASE,
     'files':files,'copy_does_not_imply_full_read':True,
     'old_sources_changed':False,'old_verdicts_promoted':False}
path=A/'runtime/publication/DEPENDENCY_COPY_PLAN.json'
path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'selected_dependencies':len(files),'source_bytes':sum(x['bytes'] for x in files)}))
