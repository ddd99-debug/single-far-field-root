"""Freeze the completed independent read, without replaying any computation."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json

HERE=Path(__file__).resolve().parent
RELAY=HERE.parents[1]
assert not (HERE/'FREEZE_MANIFEST.json').exists()
sources=[
 'continuation_007/completed_defect_asymptotic/COMPLETED_CHANNEL_REDUCTION.md',
 'continuation_007/completed_defect_asymptotic/STATEMENT.md',
 'continuation_007/completed_defect_asymptotic/SOURCE_AND_SCOPE_RECORD.md',
 'continuation_007/completed_defect_asymptotic/FREEZE_MANIFEST.json',
 'continuation_007/output_transfer_analysis/EXACT_OUTPUT_TRANSFER.md',
 'continuation_006/actual_noncancellation_followup/TRIPLE_FACTORIAL_DECOMPOSITION.md',
 'continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
 'continuation_006/shape_incidence_continuation/HIGHER_ORDER_ASYMPTOTIC_NOTE.md',
 'continuation_006/complex_second_order_asymptotic_attack/ACTUAL_PRODUCT_REDUCTION.md',
 'continuation_006/product_asymptotic_hostile_review/UNIFORM_SUMMATION_SUPPLEMENT.md',
 'continuation_006/second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md',
 'continuation_007/actual_defect_attack/ACTUAL_N_FULL_TAIL_COUNTERTEST_FROZEN.md',
 'continuation_007/actual_defect_attack/actual_N_interval_evaluation_v3.json',
]
expected={
 0:'8402d28a8d1bb9892581d666d10016d5b555d1540eacbcb6763c5b974998ff6a',
 1:'446129579039f2e6da64313f3ab90c6e4a3e367f58b0918edee4923697f47457',
 3:'f8ce9276d626344ad8f8c3c3e845e8441efb9fe67b87d1282c30b64609847878',
 4:'9d2022e5e3688962eb9e3dcf0e21425f9fc813487ac9f51e31a09a086f1276b3',
 5:'c31e8ec896c57355bd94135cb20a3cc98fff9a04a1123ab69ec6e7b1fb48a03f',
}
snap=HERE/'snapshots'
snap.mkdir(exist_ok=True)
records=[]
for i,relative in enumerate(sources):
    source=RELAY/relative
    data=source.read_bytes()
    digest=sha256(data).hexdigest()
    if i in expected:
        assert digest==expected[i], (relative,digest)
    target=snap/f'{i:02d}_{source.name}'
    if target.exists():
        assert target.read_bytes()==data
    else:
        target.write_bytes(data)
    records.append({'source':str(source),'source_relative_to_relay':relative,
                    'bytes':len(data),'sha256':digest,
                    'snapshot':target.relative_to(HERE).as_posix()})
for item in records:
    assert sha256(Path(item['source']).read_bytes()).hexdigest()==item['sha256']
files=[]
for path in sorted(HERE.rglob('*')):
    if path.is_file():
        data=path.read_bytes()
        files.append({'path':path.relative_to(HERE).as_posix(),
                      'bytes':len(data),'sha256':sha256(data).hexdigest()})
result={'frozen_at_utc':datetime.now(timezone.utc).isoformat(),
        'reviewer':'/root/azimuthal_audit',
        'finding':'No material mathematical defect found in the specified bounded conclusions.',
        'author_final_bytes_match_reviewed_bytes':True,
        'source_files_unchanged':True,
        'new_numerical_replays':0,'new_native_requests':0,
        'review_independence':'Independent of this new proof; prior M33/M35/actual-N authorship disclosed.',
        'actual_endpoint_representation_and_nonzero_contrast':'NOT_ESTABLISHED',
        'original_goal':'UNRESOLVED',
        'sources':records,'files':files}
manifest=HERE/'FREEZE_MANIFEST.json'
manifest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
bound=files+[{'path':manifest.name,'sha256':sha256(manifest.read_bytes()).hexdigest()}]
checks=HERE/'CHECKSUMS.sha256'
checks.write_text(''.join(f"{v['sha256']}  {v['path']}\n" for v in bound),encoding='utf-8')
for line in checks.read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    assert sha256((HERE/name).read_bytes()).hexdigest()==digest
print(json.dumps({'frozen_at_utc':result['frozen_at_utc'],'source_snapshots':len(records),
                  'bound_files_including_manifest':len(bound),
                  'hashes':{name:sha256((HERE/name).read_bytes()).hexdigest() for name in
                            ['AUDIT.md','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}},indent=2))
