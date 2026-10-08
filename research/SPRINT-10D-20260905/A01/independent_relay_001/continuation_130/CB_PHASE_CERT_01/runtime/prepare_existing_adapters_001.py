from pathlib import Path
import hashlib,json
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
old=R/'continuation_129/CB_POST_7H_01';B=R/'continuation_130/CB_PHASE_CERT_01';rows=[]
changes=[('continuation_129/CB_POST_7H_01','continuation_130/CB_PHASE_CERT_01'),('b745d6a2764287594f39b27269f88a81f9a5359c','718402648a8f694b6d74fa066d781e70dd68c4e0'),('CB-POST-7H-01','CB-PHASE-CERT-01'),('cb-post-7h-01','cb-phase-cert-01'),('cb_post_7h_01','cb_phase_cert_01'),('topology_T034','topology_T035'),('c018_topology/T034','c018_topology/T035'),('archive/a01-cb-post-7h-01-20261008','archive/a01-cb-phase-cert-01-20261008')]
for rel in ['runtime/read_versions.py','runtime/pause_same_goal_001.py','runtime/publication/publish_private_ref.py','runtime/publication/curate_private_stage_001.py','runtime/publication/cb_post_7h_01_contract.py','runtime/publication/review_exact_whitespace.py']:
    src=old/rel;s=src.read_text(encoding='utf-8')
    for a,b in changes:s=s.replace(a,b)
    if rel.endswith('read_versions.py'):
        s=s.replace('Known denied service not retried; no fresh submission','Historical denied service not retried; actual current submission status recorded separately')
    dest=B/rel.replace('cb_post_7h_01','cb_phase_cert_01');assert not dest.exists(),str(dest);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s,encoding='utf-8',newline='\n')
    rows.append({'source':str(src),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'current':str(dest),'current_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
f=B/'runtime/EXISTING_ADAPTER_BINDINGS_001.json';assert not f.exists();f.write_text(json.dumps({'sources':rows,'changes':changes,'import_or_prepare_only':'No publication, pause or review has yet been performed by preparing these scripts','unchanged_policy_and_permission_guards':True,'privacy_guard_not_relaxed':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Prepared existing scoped adapters; no remote writes or Goal writes')
