"""Rebind existing C095 input bytes and save the unchanged C104 target contract.

No certificate replay, model/configuration/Goal/service/Git/API mutation.
"""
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
destination.write_text(json.dumps({'schema':'c104-directed-c095-dependency-binding-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),'baseline':bound['baseline'],
 'C095_frozen':bound['C095_frozen'],'manifest_sha256':sha(manifest_raw),'files':rows,
 'current_staged_and_original_bytes_equal':True,'certificate_replayed':False,
 'new_mathematical_acceptance':False,
 'scope':'Old attained states and real full-tail inverse are reused only where expressly stated; byte equality does not endorse their mathematics or transfer the multicomponent candidate to CB/SC.'},indent=2)+'\n',encoding='utf-8',newline='\n')
destination=A/'TARGET_CONTRACT.md';assert not destination.exists()
destination.write_text(f'''# C104 unchanged target and finite execution contract

The exact unchanged Goal objective is CURRENT_GOAL_OBJECTIVE.md. CB and SC remain
UNRESOLVED. Fixed original k,d and unit plane, all sound-soft walls, each complete own
exterior, outgoing scattered part and complete complex far field remain required.
CB requires connected material and connected full boundary. SC requires simply
connected material and connected exterior. No full-class inclusion is inferred.
Axial symmetry, strict nesting, analytic radial graphs, a rank-two axial spectral
cluster and the auxiliary source family are selected mechanisms, not Goal reductions.
The full seed spatial cluster has dimension eight. Neither the old separated candidate
nor a positive auxiliary t<1 state completes CB or SC.

Same Goal/native {bound['same_goal_native']}; old Goal {bound['old_goal']} stays paused.
Baseline {bound['baseline']}; old C095 source {bound['C095_frozen']} stays frozen.
No new mathematical lead or Goal. Original creation time, objective and counters stay
preserved. Actual state transitions are proved by supported requests/readbacks.

T0 {bound['T0']}; 90-minute checkpoint {bound['first_math_checkpoint_utc']};
four-hour decision {bound['four_hour_decision_utc']}; stop new exploration
{bound['stop_new_exploration_utc']}; hard end {bound['hard_deadline_utc']}.
At least the final three hours are reserved for review/closeout; no minimum time
or spending. At most three author and two independent nonauthor contexts, native
peak four including the existing lead. Existing requested Astra/ultra; hidden
backend identity UNKNOWN. No new floating scattering, optimization/scan, numerical
continuation, large interval sweep, installs, model tests or configuration changes.

Only current continuation_104 additions are authorized for the existing private
PR91/Issue89 archive and immutable byte readback. Preserve C064, local divergent
HEAD/index, C095, all old evidence and canonical. No public release, expert contact,
account change, quota purchase, database edit, PR merge or automatic C105.
Archive/CI and local mathematical acceptance do not solve the original targets.
''',encoding='utf-8',newline='\n')
print(json.dumps({'directed_C095_files_bound':len(rows),'requests':0,'certificate_replayed':False}))
