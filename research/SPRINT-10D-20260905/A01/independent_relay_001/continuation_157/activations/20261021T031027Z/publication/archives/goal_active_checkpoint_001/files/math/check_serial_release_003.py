"""Read-only mathematical preflight; writes only its receipt inside workspace."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,datetime,sys
O=Path(__file__).resolve().parent;W=O.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):return json.loads((O/n).read_text(encoding='utf8'))
release=read('C157_GOAL_CONTINUATION_RELEASE.json')
assert release['activation_id']=='C157_20261021T031027Z'
assert release['native_goal_id']=='01a15c73-b2bc-7573-8dbe-d658bcae0b6c'
assert release['status']=='active' and release['goal_readback_active']
assert release['fixed_research_deadline'] is None and release['no_repeat_anchor_or_fit']
assert not (O/'FREQUENCY_SURFACE_RUN_001.jsonl').exists()
assert not (O/'AUTHOR_SERIAL_PIPELINE_RUN_002.jsonl').exists()
anchor=read('ANCHOR_SUBBOX_CERTIFICATE_003.json')
assert F(*anchor['advertised_strict_margin'])==F(469,1000)
assert anchor['combiner_sha256']==sha(O/'combine_anchor_certificate_003.py')
for n,h in anchor['artifact_sha256'].items():assert sha(O/n)==h
assert read('SURFACE_ENCLOSURE_004.json')['complete_stripes']==384
audit=read('FREQUENCY_IEEE_AUDIT_001.json');analytic=read('FREQUENCY_ANALYTIC_001.json')
assert sha(O/'frequency_surface_evaluator_001.py')==audit['evaluator_sha256']=='b5a71bdaf75f2300011881e3fbac741cc6692c8582858ceccda5e4e280ab327b'
assert sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json')==audit['input_sha256']==analytic['input_sha256']=='fa372deb500f78a7bbcb54513bd92edb05ef76d9464f57ef262f5e6c0d9986c5'
assert audit['script_sha256']==sha(O/'audit_frequency_surface_001.py')
assert analytic['script_sha256']==sha(O/'check_frequency_analytic_001.py')
point=read('FREQUENCY_POINT_CERTIFICATE_002.json')
assert F(*point['real_lower'])>F(4,5)
assert point['input_sha256']==audit['input_sha256']
assert point['corrected_audit_sha256']==sha(O/'FREQUENCY_POINT_AUDIT_003.json')
assert point['corrected_audit_script_sha256']==sha(O/'audit_frequency_point_003.py')
for n,h in point['artifact_sha256'].items():assert sha(O/n)==h
driver=(O/'run_frequency_surface_001.py').read_text()
assert 'SAVE_BOUNDARY_READY' not in driver
assert 'datetime.datetime(2026' not in driver
assert "activation/'runtime/STOP_NOW.json'" in driver  # explicitly authorised read-only stop signal
names=['C157_GOAL_CONTINUATION_RELEASE.json','run_frequency_surface_001.py',
       'serial_full_after_goal_002.py','frequency_surface_evaluator_001.py',
       'FREQUENCY_FIELD_EXACT_INPUT_005.json','ANCHOR_SUBBOX_CERTIFICATE_003.json',
       'FREQUENCY_POINT_CERTIFICATE_002.json','FREQUENCY_IEEE_AUDIT_001.json',
       'FREQUENCY_ANALYTIC_001.json','AUTHOR_PIPELINE_FAILURE_001.txt']
rec=dict(status='PASSED_SAVED_BOUNDARY_SERIAL_PREFLIGHT',
         at=datetime.datetime.now(datetime.timezone.utc).isoformat(),python=sys.executable,
         activation_id=release['activation_id'],native_goal_id=release['native_goal_id'],
         authority_commit=release['authority_commit'],fixed_research_deadline=None,
         anchor_complete_stripes=384,anchor_advertised_margin=[469,1000],
         full_surface_not_started=True,mathematical_inputs_unchanged=True,
         refused_outside_marker_not_retried=True,permission_change=False,
         artifact_sha256={n:sha(O/n) for n in names},
         amendment_read_order=['HANDOFF.md','ADDENDUM.md','GOAL_SPEC.json'],
         amendment_sha256={n:sha(W/'data/c157.goal_amendment'/n) for n in ['HANDOFF.md','ADDENDUM.md','GOAL_SPEC.json']},
         pending_freeze_note='serial_full_after_goal_002 emits its final log event after package assembly: root must refresh final CHECKSUMS after that log settles; no numerical reevaluation needed.')
(O/'SERIAL_RELEASE_PREFLIGHT_003.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(status=rec['status'],anchor_margin=rec['anchor_advertised_margin'],fixed_research_deadline=None,unchanged=True)))
