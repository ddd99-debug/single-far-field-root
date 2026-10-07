from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,difflib

here=Path(__file__).resolve().parent
relay=here.parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
def put(name,obj):
    p=here/name;assert not p.exists(),str(p)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
sources=[
 ('continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
  '7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11',
  'Complete carrying proof for canonical first velocities; complete read'),
 ('continuation_006/shape_incidence_continuation/certify_complex_dipole.py',
  '43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00',
  'Complete existing carrying finite certificate program; no new replay'),
 ('continuation_006/shape_incidence_continuation/complex_dipole_certificate.json',
  'ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436',
  'Complete existing carrying finite certificate output; no new replay'),
 ('continuation_008/curved_incident_test/PROOF.md',
  '47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab',
  'Complete read; separate linear-scale diagnostic only'),
 ('continuation_008/actual_bessel_symbol_attack/ACTUAL_BESSEL_SYMBOLS_v3.md',
  '9a448911dc743c859db28158b2dd1c2f57b93148ec1c3ec35baa762aa7e40968',
  'Complete earlier author proof; normalized j/y limits for separate linear diagnostic'),
]
rows=[]
for source,expected,scope in sources:
    p=relay/source;raw=p.read_bytes();assert sha(raw)==expected,source
    rows.append({'path':source,'bytes':len(raw),'sha256':sha(raw),'use':scope})
put('SOURCE_BINDING.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),
 'sources':rows,'native_verdict_is_premise':False,'new_numerical_run':False,
 'main_statement_dependencies':rows[:3],'separate_diagnostic_dependencies':rows[3:]})
before=(here/'history/PROOF_before_A1_clarification.md').read_text(encoding='utf-8')
after=(here/'PROOF.md').read_text(encoding='utf-8')
diff=here/'history/A1_CLARIFICATION.diff.txt';assert not diff.exists()
diff.write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),
 fromfile='PROOF before full A1 clarification',tofile='PROOF final')),encoding='utf-8')
files=[]
for p in sorted(here.rglob('*')):
    if not p.is_file() or p.name in ('FREEZE_MANIFEST.json','CHECKSUMS.sha256'):continue
    raw=p.read_bytes();raw.decode('utf-8-sig')
    files.append({'path':p.relative_to(here).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
record={'frozen_utc':datetime.now(timezone.utc).isoformat(),'author':'/root/azimuthal_audit',
 'status':'Complete bounded function-space countertest; no native called by author',
 'statement':'STATEMENT.md','proof':'PROOF.md','separate_linear_diagnostic':'LINEAR_SCALE_DIAGNOSTIC.md',
 'original_goal':'UNRESOLVED','exact_solution_manifold_nonexistence_claimed':False,
 'files':files,'carrying_sources':rows}
put('FREEZE_MANIFEST.json',record)
mp=here/'FREEZE_MANIFEST.json';mh=sha(mp.read_bytes())
cp=here/'CHECKSUMS.sha256';assert not cp.exists()
items=files+[{'path':'FREEZE_MANIFEST.json','sha256':mh}]
cp.write_text(''.join(r['sha256']+'  '+r['path']+'\n' for r in sorted(items,key=lambda r:r['path'])),encoding='utf-8')
print(json.dumps({'frozen_utc':record['frozen_utc'],'files':len(files),
 'statement_sha256':sha((here/'STATEMENT.md').read_bytes()),'proof_sha256':sha((here/'PROOF.md').read_bytes()),
 'linear_diagnostic_sha256':sha((here/'LINEAR_SCALE_DIAGNOSTIC.md').read_bytes()),
 'manifest_sha256':mh,'checksums_sha256':sha(cp.read_bytes())}))
