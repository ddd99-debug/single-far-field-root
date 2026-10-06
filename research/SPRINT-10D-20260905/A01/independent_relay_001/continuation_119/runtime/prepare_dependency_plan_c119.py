"""Pin exact necessary frozen dependencies; this is not semantic full reading or acceptance."""
from pathlib import Path
import hashlib,json
A=Path(__file__).resolve().parents[1];R=A.parent;OLD=R/'continuation_118'
sha=lambda b:hashlib.sha256(b).hexdigest()
previous=json.loads((OLD/'runtime/publication/DEPENDENCY_COPY_PLAN.json').read_bytes());rows=[]
for row in previous['files']:
    p=Path(row['source']);b=p.read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
    rows.append({**row,'scope':'Frozen attained-state/full-response/strong-recovery/offzero predecessor. No new-domain assumption or inherited C119 acceptance. Actual read scopes recorded individually.'})
names=['RESULT.md','RESUME.md','RESUME_POST_ARCHIVE004.md','ROOT_MATHEMATICAL_ADJUDICATION.md',
'topology_T023/ACTUAL_OBJECT_AND_SPACES.md','topology_T023/FULL_VECTOR_TRIAL_AND_DEFECT.md','topology_T023/GEOMETRY_CONTROL_AND_NONLINEAR_BUDGET.md',
'topology_T023/lead/004_TWO_PRECONDITIONED_TRIALS_COMPARISON.md','topology_T023/lead/005_IMPLICIT_REMAINDER_RESUMMATION_TEST.md','topology_T023/lead/006_FINAL_SOURCE_AND_NORM_ADJUDICATION.md',
'topology_T023/authors/B/003_CURRENT_COLUMNS_SEED_HIGH_TRIAL.md','topology_T023/authors/B/005_GENERATED_SOURCE_CORRELATION_TEST.md','topology_T023/authors/C/002_STRONG_RECOVERY_AND_LEGAL_STEP_BUDGET.md']
for name in names:
    p=OLD/name;b=p.read_bytes()
    rows.append({'source':str(p),'archive':'dependencies/C118/'+name,'bytes':len(b),'sha256':sha(b),'scope':'Required precise C118 AUTHOR_RESEARCH dependency or real recovery observation. No verdict inheritance.'})
out={'schema':'c119-frozen-selected-dependency-plan-v1','baseline':'52d0461bb7dff49fc4d004d37ed95f0467fb75ca','files':rows,'copy_does_not_imply_full_read':True,'old_sources_changed':False,'old_verdicts_promoted':False}
p=A/'runtime/publication/DEPENDENCY_COPY_PLAN.json';assert not p.exists()
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'selected_dependencies':len(rows),'source_bytes':sum(x['bytes'] for x in rows)}))
