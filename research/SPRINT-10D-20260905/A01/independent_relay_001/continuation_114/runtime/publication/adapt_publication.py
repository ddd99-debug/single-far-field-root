"""Literal current-stage adaptation of the established private additive flow."""
from pathlib import Path
import hashlib,json
H=Path(__file__).resolve().parent;OLD=H.parents[2]/'continuation_113/runtime/publication'
BASE='530ad1819a9bc56dcca462e87eecbfc4a9a47748';rows=[]
for name in ('c113_contract.py','publish_stage.py','curate_stage.py'):
    src=OLD/name;raw=src.read_bytes();s=raw.decode('utf-8')
    if name=='publish_stage.py':
        prev="old_tail='<!-- A01-C112-T -->\\nC112: #89; CB/SC UNRESOLVED.'"
        assert s.count(prev)==1;s=s.replace(prev,"old_tail='__PREVIOUS_PR_TAIL__'")
    s=s.replace('eac923c9d14d15485c5b3537ae128502d3cd7ca2',BASE)
    s=s.replace('C113','C114').replace('c113','c114').replace('continuation_113','continuation_114').replace('T018','T019').replace('stage113.index','stage114.index')
    if name=='publish_stage.py':
        s=s.replace("old_tail='__PREVIOUS_PR_TAIL__'","old_tail='<!-- A01-C113-T -->\\nC113: #89; CB/SC UNRESOLVED.'")
        s=s.replace('Archive C114 joint zero-control tube certification research','Archive C114 full plane feedback and authentic prompt lineage research')
    if name=='curate_stage.py':
        s=s.replace("('topology_T019','execution_evidence','dependencies')","('topology_T019','execution_evidence','dependencies','prompt_lineage')")
    s=s.replace('\r\n','\n').replace('\r','')
    dst=H/name.replace('c113','c114');assert not dst.exists();dst.write_text(s,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':hashlib.sha256(raw).hexdigest(),'destination':dst.name,'destination_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'changes':'Current baseline/stage/PR pointer/commit wording, literal prompt_lineage folder allowlist, new helper line-ending normalization only; guards unchanged'})
(H/'HELPER_ADAPTATION.json').write_text(json.dumps({'schema':'c114-stage-only-publication-adaptation-v1','baseline':BASE,'adapted':rows,'old_sources_changed':False,'platform_or_policy_changed':False,'Git_or_API_mutations':False,'current_adjudication_required':True},indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'stage':'C114','adapted':len(rows),'Git_or_API_mutations':False}))
