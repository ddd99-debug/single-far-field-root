"""Directed byte rebinding of the 27 existing C095 premises; no new acceptance."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

H=Path(__file__).resolve().parent;A=H.parents[1];REPO=A.parents[4]
bound=json.loads((A/'BOUNDARY.json').read_bytes());G=Path(bound['native_workspace'])
manifest_raw=(A/'INPUT_MANIFEST.json').read_bytes();manifest=json.loads(manifest_raw)
def sha(raw):return hashlib.sha256(raw).hexdigest()
rows=[]
for row in manifest['entries']:
    if row['historical_source_commit']!=bound['C095_frozen']:continue
    assert row['source_commit']==bound['baseline'] and row['local_equals_frozen'] is True
    staged=(G/row['staged_path']).read_bytes();local=(REPO/row['source_repo_path']).read_bytes()
    assert staged==local and len(staged)==row['bytes'] and sha(staged)==row['sha256']
    rows.append(dict(row))
assert len(rows)==27
destination=A/'C095_DEPENDENCY_BINDING.json';assert not destination.exists()
destination.write_text(json.dumps({'schema':'c103-directed-c095-dependency-binding-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),'baseline':bound['baseline'],
 'C095_frozen':bound['C095_frozen'],'manifest_sha256':sha(manifest_raw),'files':rows,
 'current_staged_and_original_bytes_equal':True,'certificate_replayed':False,
 'new_mathematical_acceptance':False,
 'scope':'Old SECTION, infinite inverse and full physical foundations used at their exact scope; the new physical proof reconstructs its own carrying interfaces. No torus return imported into CB/SC.'},indent=2)+'\n',encoding='utf-8',newline='\n')

text=f'''# C103 unchanged target and finite execution contract

CURRENT_GOAL_OBJECTIVE.md is the unchanged actual supported Goal objective.
CB and SC remain separately quantified: the fixed original k,d and coefficient
one plane, all sound-soft walls, complete own exterior PDE, connected exterior,
and full complex far field are retained. CB additionally requires path-connected
material and connected entire boundary. SC requires path-connected material
with trivial fundamental group; a full-class inclusion into CB is not assumed.
The selected strict nesting, ball topology, axial symmetry and source family
are research choices, not reductions of the full Goal. The old multicomponent
candidate does not complete either topology target. Old execution dates in
the preserved objective are historical, superseded only by this current finite
authorization and separate CURRENT_STAGE_REGISTRATION.md.

Same topology Goal/native {bound['same_goal_native']}; no creation. The old
Goal {bound['old_goal']} and old mathematical lead remain frozen. Actual
supported transitions and final readbacks are recorded independently of text.
Baseline {bound['baseline']}; C095 source {bound['C095_frozen']} is preserved
with its old precise status, not recertified by this stage's byte rebinding.

T0={bound['T0']}; 90-minute gate {bound['first_math_checkpoint_utc']}; four-hour
decision {bound['four_hour_decision_utc']}; stop new exploration
{bound['stop_new_exploration_utc']}; hard deadline {bound['hard_deadline_utc']}.
The last three hours are reserved for review and safe closeout. These are
maxima, not minimum duration or quota-use requirements. At most three authors,
two new nonauthors and four native contexts simultaneously including the lead.
Requested existing math model Astra/ultra; hidden backend remains UNKNOWN.
No model tests, service/config/database changes, installs, new floating
scattering, numerical continuation/scan/optimization or large interval sweep.
Actual independent reviews and fresh requests are recorded with their exact
input/output bytes; accepted subclaims do not complete the original Goal.

Only continuation_103 is authorized for private additive archival, with the
existing PR91/Issue89 flow and immutable remote readback. Preserve C064,
divergent local HEAD/index, old sources and accept/reject evidence, C095 and
canonical. No public release, contact, PR merge, quota purchase or automatic
C104. Finite mathematical execution and archival success are separate outcomes.
'''
destination=A/'TARGET_CONTRACT.md';assert not destination.exists()
destination.write_text(text,encoding='utf-8',newline='\n')
print(json.dumps({'directed_C095_files_bound':len(rows),'Goal_Git_or_model_request':False,
                  'certificate_replay':False}))
