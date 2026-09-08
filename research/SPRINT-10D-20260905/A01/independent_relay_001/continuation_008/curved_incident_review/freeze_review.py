from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

here=Path(__file__).resolve().parent
relay=here.parents[1]
author=relay/'continuation_008/curved_incident_test'
sha=lambda b:hashlib.sha256(b).hexdigest()
def readj(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def put(name,obj):
    p=here/name;assert not p.exists(),str(p)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

expected={
 'PROOF.md':'47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab',
 'STATEMENT.md':'982211459ab41295e284ff4eecdf28aab3ba2c0407937e895aeb8fcb268ae581',
 'FREEZE_MANIFEST.json':'7630e6513b1d3f6231d1fa210012a716cbe8c6b14b8406936112cd58f0e5d4ad',
}
for name,h in expected.items():assert sha((author/name).read_bytes())==h,name
manifest=readj(author/'FREEZE_MANIFEST.json')
records=[]
for r in manifest['files']:
    source=relay/r['path'];raw=source.read_bytes()
    assert len(raw)==r['bytes'] and sha(raw)==r['sha256'],str(source)
    dest=here/'final_author_snapshots'/source.name;dest.parent.mkdir(parents=True,exist_ok=True)
    assert not dest.exists();dest.write_bytes(raw)
    records.append({**r,'snapshot':dest.relative_to(here).as_posix(),'matches':True})
mp=here/'final_author_snapshots/FREEZE_MANIFEST.json'
assert not mp.exists();mp.write_bytes((author/'FREEZE_MANIFEST.json').read_bytes())
dependencies=[]
for r in manifest['carrying_sources']:
    source=relay/r['path'];raw=source.read_bytes()
    assert len(raw)==r['bytes'] and sha(raw)==r['sha256'],str(source)
    dependencies.append({**r,'matches':True})
assert (here/'source_snapshots/author_PROOF.draft.md').read_bytes()==(author/'PROOF.md').read_bytes()
initial=readj(here/'INITIAL_SOURCE_BINDINGS.json')
for r in initial['sources']:
    raw=(relay/r['source']).read_bytes()
    assert len(raw)==r['bytes'] and sha(raw)==r['sha256'],r['source']
    if 'snapshot' in r:assert (here/r['snapshot']).read_bytes()==raw
extra=[]
for name,source in [
 ('SECOND_ORDER_RANGE_AUDIT.md','continuation_006/second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md'),
 ('FAR_FIELD_TOPOLOGY_ADDENDUM.md','continuation_006/shape_incidence_continuation/FAR_FIELD_TOPOLOGY_ADDENDUM.md')]:
    raw=(relay/source).read_bytes();dest=here/'source_snapshots'/name
    assert not dest.exists();dest.write_bytes(raw)
    extra.append({'source':source,'snapshot':dest.relative_to(here).as_posix(),
                  'bytes':len(raw),'sha256':sha(raw),'review_scope':'Complete proof re-read during this review'})
put('FINAL_SOURCE_BINDINGS.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),
 'author_manifest_sha256':expected['FREEZE_MANIFEST.json'],'author_files':records,
 'all_declared_carrying_sources':dependencies,'additional_complete_reads':extra,
 'initial_draft_identical_to_final_frozen_proof':True,
 'review_requested_mathematical_repairs':0,'new_numerical_replays':0,'native_requests':0,
 'initial_capture_script_sha256':sha((here/'capture_inputs.py').read_bytes()),
 'initial_capture_exit_code':0})
rows=[]
for p in sorted(here.rglob('*')):
    if not p.is_file() or p.name=='CHECKSUMS.sha256' or p==here/'FREEZE_MANIFEST.json':continue
    raw=p.read_bytes();raw.decode('utf-8-sig')
    rows.append({'path':p.relative_to(here).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
freeze={'frozen_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/azimuthal_audit',
 'status':'Complete independent review; no material mathematical gap found',
 'scope':'Canonical auxiliary two-sphere curved-incident second-order agreement only',
 'original_goal':'UNRESOLVED','native_verification_performed':False,
 'git_or_publication_actions_performed':False,'files':rows}
put('FREEZE_MANIFEST.json',freeze)
mh=sha((here/'FREEZE_MANIFEST.json').read_bytes())
checksum=here/'CHECKSUMS.sha256';assert not checksum.exists()
allrows=rows+[{'path':'FREEZE_MANIFEST.json','sha256':mh}]
checksum.write_text(''.join(r['sha256']+'  '+r['path']+'\n' for r in sorted(allrows,key=lambda r:r['path'])),encoding='utf-8')
print(json.dumps({'frozen_utc':freeze['frozen_utc'],'files':len(rows),
 'audit_sha256':sha((here/'AUDIT.md').read_bytes()),
 'independent_derivation_sha256':sha((here/'INDEPENDENT_RESONANCE_AND_TAIL_DERIVATION.md').read_bytes()),
 'curved_rhs_addendum_sha256':sha((here/'CURVED_RIGHT_HAND_SIDE_ADDENDUM.md').read_bytes()),
 'manifest_sha256':mh,'checksums_sha256':sha(checksum.read_bytes())}))
