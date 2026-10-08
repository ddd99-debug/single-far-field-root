"""Version the existing private sibling-archive and supported pause adapters.
This derivation performs no network, Git, Goal or model request. All prior bytes,
credential/approval/privacy/policy guards and RPC allowlists remain unchanged.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
B = Path(__file__).resolve().parents[1]
R = B.parents[1]
OLD = R/'continuation_131/CB_EXACT_MECHANISM_01'
H = B/'runtime/publication'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
H.mkdir(parents=True, exist_ok=True)
changes = [
    (b'6d93e0f5a22051432b1ac384f28a59fb5c9376a3', b'4c91b836ce3a5308da2066da9ff28c4045c95fd3'),
    (b'continuation_131/CB_EXACT_MECHANISM_01', b'continuation_132/CB_COMPACT_FEASIBILITY_01'),
    (b'CB-EXACT-MECHANISM-01', b'CB-COMPACT-FEASIBILITY-01'),
    (b'cb-exact-mechanism-01', b'cb-compact-feasibility-01'),
    (b'cb_exact_mechanism_01_contract', b'cb_compact_feasibility_01_contract'),
    (b'results/c018_topology/T036', b'results/c018_topology/T037'),
    (b'topology_T036', b'topology_T037'),
    (b'01a11b2c-b42d-7002-990d-e8f3fb00508e', b'01a11bc0-0df8-7743-8bbd-7644648ac953'),
    (b'cb_exact_mechanism01_supported_goal_close', b'cb_compact_feasibility01_supported_goal_close'),
    (b'cb_exactmechanism01_post_archive_readonly', b'cb_compact_feasibility01_post_archive_readonly'),
]
pairs = [
    ('runtime/publication/cb_exact_mechanism_01_contract.py','runtime/publication/cb_compact_feasibility_01_contract.py'),
    ('runtime/publication/curate_private_stage_002.py','runtime/publication/curate_private_stage_001.py'),
    ('runtime/publication/read_snapshot.py','runtime/publication/read_snapshot.py'),
    ('runtime/publication/publish_private_ref.py','runtime/publication/publish_private_ref.py'),
    ('runtime/publication/review_exact_whitespace.py','runtime/publication/review_exact_whitespace.py'),
    ('runtime/pause_same_goal_001.py','runtime/pause_same_goal_001.py'),
    ('runtime/publication/post_archive_goal_readback_001.py','runtime/publication/post_archive_goal_readback_001.py'),
]
records = []
for before_name, after_name in pairs:
    src, dst = OLD/before_name, B/after_name
    original = src.read_bytes()
    derived = original
    applied = []
    for before, after in changes:
        count = derived.count(before)
        if count:
            derived = derived.replace(before, after)
            applied.append({'from':before.decode(),'to':after.decode(),'occurrences':count})
    if before_name.endswith('read_snapshot.py'):
        old_ref = b'refs/heads/archive/a01-cb-phase-cert-01-20261008'
        new_ref = b'refs/heads/archive/a01-cb-exact-mechanism-01-20261008'
        assert derived.count(old_ref)==1
        derived = derived.replace(old_ref,new_ref)
        applied.append({'from':old_ref.decode(),'to':new_ref.decode(),'occurrences':1})
    # Only the current archive branch label and object description change.
    if before_name.endswith('publish_private_ref.py'):
        source_description = b'bounded complete-plane zero-wall research'
        replacement_description = b'bounded full-plane finite-matching feasibility research'
        assert derived.count(source_description)==1
        derived = derived.replace(source_description,replacement_description)
        applied.append({'from':source_description.decode(),'to':replacement_description.decode(),'occurrences':1})
    assert not dst.exists(),str(dst)
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_bytes(derived)
    assert src.read_bytes()==original
    compile(derived.decode('utf-8'),str(dst),'exec')
    records.append({'source':str(src),'source_sha256':sha(original),
        'derived':str(dst),'derived_sha256':sha(derived),'changes':applied,
        'source_unchanged':True,'compiled_syntax_only':True})
receipt = B/'runtime/ARCHIVE_ADAPTER_DERIVATION_001.json'
assert not receipt.exists()
receipt.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),
    'stage':'CB-COMPACT-FEASIBILITY-01','adapters':records,
    'permission_policy_privacy_guards_or_rpc_allowlists_changed':False,
    'new_platform_or_service':False,'runtime_actions_performed':0},
    ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'derived_adapters':len(records),'runtime_actions':0,'old_bytes_changed':False}))
