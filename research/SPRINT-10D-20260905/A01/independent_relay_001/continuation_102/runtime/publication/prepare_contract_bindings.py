"""Record the current frozen target and rebind existing C095 input bytes.

This is read/hash evidence only, not a certificate replay or a Goal change.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
REPO = A.parents[4]
bound = json.loads((A / 'BOUNDARY.json').read_bytes())
G = Path(bound['native_workspace'])
manifest_raw = (A / 'INPUT_MANIFEST.json').read_bytes()
manifest = json.loads(manifest_raw)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

rows = []
for row in manifest['entries']:
    if row['historical_source_commit'] != bound['C095_frozen']:
        continue
    assert row['source_commit'] == bound['baseline']
    assert row['local_equals_frozen'] is True
    staged = (G / row['staged_path']).read_bytes()
    local = (REPO / row['source_repo_path']).read_bytes()
    assert staged == local
    assert len(staged) == row['bytes'] and sha(staged) == row['sha256']
    rows.append(dict(row))
assert len(rows) == 27
destination = A / 'C095_DEPENDENCY_BINDING.json'
assert not destination.exists()
destination.write_text(json.dumps({
    'schema': 'c102-directed-c095-dependency-binding-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'baseline': bound['baseline'], 'C095_frozen': bound['C095_frozen'],
    'manifest_sha256': sha(manifest_raw), 'files': rows,
    'current_staged_and_original_bytes_equal': True,
    'frozen_commit_equality': 'Actual entry setup manifest evidence retained; not a new full-chain mathematical audit.',
    'certificate_replayed': False, 'new_mathematical_acceptance': False,
    'scope': 'Complete central/local analytic and infinite-tail source and directed exact certificate premises; no torus return imported into CB/SC.',
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
contract = f'''# C102 exact target and finite-stage boundary

USER_TASK.md preserves the authorized attachment bytes. CB requires a
bounded connected smooth single-sided material with entire connected
boundary and connected exterior. SC separately requires path-connected
material with trivial fundamental group and connected exterior. The frozen
Goal requires a proof of SC inclusion in CB, not an assumed boundary condition
or an inference from first homology. Every physical wall is sound-soft.
The original fixed k>0, d in S2 and coefficient-one p=exp(ik d.x), the full
complex far field and genuinely outgoing scattered part remain unchanged.
Strict nesting, axial symmetry and analyticity are selected construction
restrictions, not a reduction of either full topology class. CB/SC remain
UNRESOLVED; no prior multicomponent candidate solves them.

Same topology Goal/native {bound['same_goal_native']}; no new Goal/lead.
Old Goal {bound['old_goal']} is kept unchanged. Actual status transitions
and final process/Goal observations are bound in FINAL_CONTROL_STATE.json,
not simulated in this contract. Baseline {bound['baseline']}; frozen C095
{bound['C095_frozen']} retains its historical internally reviewed,
nonformal, externally unconfirmed candidate status. No current recertification.

T0={bound['T0']}. First checkpoint {bound['first_math_checkpoint_utc']};
four-hour decision {bound['four_hour_decision_utc']}; no new discovery after
{bound['stop_new_exploration_utc']}; hard end {bound['hard_deadline_utc']}.
At least three hours reserved for review and closeout. Limits are maxima,
not minimum duration or quota-use targets. Requested existing mathematical
roles Astra/ultra, hidden runtime identity UNKNOWN. At most three authors
and two new nonauthors; actual three authors, no mature review submission.
No fresh/model identity test, install, purchase/reset, service/config/DB
change, new floating scattering/scan/optimization, public release or contact.

The current authorized archive is continuation_102 only, with concentrated
private PR91/Issue89 reporting and immutable remote readback. Preserve C064,
the divergent local HEAD/index, old sources/rejections/acceptances, canonical
and C095. PR91 is not merged. No automatic C103. Archive is not promotion.
'''
destination = A / 'TARGET_CONTRACT.md'
assert not destination.exists()
destination.write_text(contract, encoding='utf-8', newline='\n')
print(json.dumps({'target_recorded': True, 'directed_C095_files_bound': len(rows),
                  'Goal_Git_or_model_request': False, 'certificate_replay': False}))
