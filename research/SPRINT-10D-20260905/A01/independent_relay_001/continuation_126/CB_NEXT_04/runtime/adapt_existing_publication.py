"""Reuse the preceding additive archive flow; stage aliases and metadata only.
Preserve original authentication, C064, index, privacy, approval and tree guards.
"""
from pathlib import Path
from datetime import datetime, timezone
import ast, hashlib, json

R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
OLD=R/'continuation_125/CB_NEXT_03/runtime/publication'; B=R/'continuation_126/CB_NEXT_04'; H=B/'runtime/publication'
changes=[('1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36','f24a8c3ba546d59fd463e491d702b34c654845f9'),('archive/a01-cb-next-03-20261007','archive/a01-cb-next-04-20261008'),('continuation_125/CB_NEXT_03','continuation_126/CB_NEXT_04'),('cb_next_03','cb_next_04'),('cb-next-03','cb-next-04'),('CB-NEXT-03','CB-NEXT-04'),('CB_NEXT_03','CB_NEXT_04'),('topology_T030','topology_T031'),('c018_topology/T030','c018_topology/T031')]
rows=[]
for name,dest in [('cb_next_03_contract.py','cb_next_04_contract.py'),('publish_private_ref.py','publish_private_ref.py'),('curate_cb_next_03_v003.py','curate_cb_next_04.py'),('review_exact_whitespace.py','review_exact_whitespace.py')]:
    src=OLD/name; raw=src.read_bytes(); code=raw.decode('utf-8-sig'); applied=[]
    for a,c in changes:
        count=code.count(a)
        if count:code=code.replace(a,c);applied.append({'before':a,'after':c,'occurrences':count})
    if name=='curate_cb_next_03_v003.py':
        a="bound = json.loads((B / 'BOUNDARY.json').read_bytes())"
        assert code.count(a)==1
        code=code.replace(a,a+" | json.loads((B / 'ARCHIVE_BOUNDARY_LINK.json').read_bytes())")
        applied.append({'change':'Map the same actual native UUID/output path via supplementary alias metadata; original BOUNDARY bytes unchanged'})
    ast.parse(code); f=H/dest; assert not f.exists();f.write_text(code,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':hashlib.sha256(raw).hexdigest(),'adapted':dest,'adapted_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'changes':applied})
link={'native_results':str(R/'continuation_097/native/generation/results/c018_topology/T031'),'same_goal_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','current_stage':'CB-NEXT-04','actual_turn_id':'01a11728-e81f-79a1-9d93-366eba15c8b3','original_BOUNDARY_and_executed_request_bytes_unchanged':True}
assert not (B/'ARCHIVE_BOUNDARY_LINK.json').exists();(B/'ARCHIVE_BOUNDARY_LINK.json').write_text(json.dumps(link,indent=2)+'\n',encoding='utf-8')
rec={'observed_utc':datetime.now(timezone.utc).isoformat(),'stage':'CB-NEXT-04','sources':rows,'latest_curation_privacy_exclusions_preserved':True,'existing_authentication_permission_timeout_policy_C064_original_author_privacy_approval_tree_guards_preserved':True,'new_goal_or_native_platform':False,'remote_writes':0,'root_approval_generated':False,'mathematical_verdict':False,'inherited_whitespace_exception':False}
assert not (H/'PUBLICATION_ADAPTATION.json').exists();(H/'PUBLICATION_ADAPTATION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'adapted_sources':len(rows),'remote_writes':0,'approval_generated':False,'parent':'f24a8c3ba546d59fd463e491d702b34c654845f9'},indent=2))
