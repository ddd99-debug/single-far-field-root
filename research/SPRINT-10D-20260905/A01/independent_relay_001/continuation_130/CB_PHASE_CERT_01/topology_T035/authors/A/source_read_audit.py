from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[4]
assert (ROOT/'data/c018_topology/T035.md').is_file()
paths=[
 'data/c018_topology/T035.md',
 'data/c018_topology/T035.refs/USER_TASK_ORIGINAL.md',
 'data/c018_topology/T035.refs/INPUT_MANIFEST.json',
 'data/c018_topology/T035.refs/SOURCE_BINDINGS.json',
 'data/c018_topology/T035.refs/ROOT_INTERVAL_SCHEME_001.md',
 'data/c018_topology/T035.refs/ROOT_HIGH_MODE_ATTACK_002.md',
 'results/c018_topology/T025/review_packet005/PROOF_A.md',
 'results/c018_topology/T025/review_packet005/ENDPOINT_DETAIL_A.md',
 'results/c018_topology/T025/review_packet005/STATEMENT_A.md',
 'results/c018_topology/T025/review_packet005/DEPENDENCIES_AND_DELTA_A.md',
 'results/c018_topology/T025/review_packet005/SOURCE_BINDINGS.json',
 'results/c018_topology/T035/lead/M001_RADIAL_ALGEBRA_AND_SCHEME.md',
 'results/c018_topology/T035/lead/M002_RADIAL_SERIES_PROOF.md',
 'results/c018_topology/T035/authors/B/001_EARLY_BOUND.md',
 'results/c018_topology/T035/authors/C/FIRST_RETURN_001.md',
 'results/c018_topology/T035/prompt_lineage/spawn_A_001.json',
 'results/c018_topology/T035/prompt_lineage/spawn_A_001_RETURN.json',
]
binding=json.loads((ROOT/'data/c018_topology/T035.refs/SOURCE_BINDINGS.json').read_text(encoding='utf-8-sig'))
bound={d['staged']:d for d in binding['full_required_sources']}
paths+=list(bound)
t025=json.loads((ROOT/'results/c018_topology/T025/review_packet005/SOURCE_BINDINGS.json').read_text(encoding='utf-8-sig'))
t025map={d['name']:d['sha256'] for d in t025['files']}
records=[]
for p in paths:
    data=(ROOT/p).read_bytes()
    h=hashlib.sha256(data).hexdigest()
    r={'path':p,'bytes':len(data),'sha256':h,'lines':len(data.decode('utf-8-sig').splitlines()),'read_range':'FULL'}
    if p in bound:
        r['bound_bytes_match']=len(data)==bound[p]['bytes']
        r['bound_sha256_match']=h==bound[p]['sha256']
        assert r['bound_bytes_match'] and r['bound_sha256_match']
    if '/review_packet005/' in p and Path(p).name in t025map:
        r['T025_bound_sha256_match']=h==t025map[Path(p).name]
        assert r['T025_bound_sha256_match']
    records.append(r)
packet={'utc':datetime.now(timezone.utc).isoformat(),'records':records,
 'read_repairs':['The initial combined T034 output was globally truncated around the B008 ending/C005 beginning. The entire C005 was reread independently and the final eight B008 lines reread; both complete source texts were thereby covered.'],
 'other_reads':[{'path':'results/c018_topology/T025/reviews/R2/exact_identity_checks.explicit_python.run.json','read_range':'rg matched executable line only; operational runtime path, not mathematics'},{'path':'results/c018_topology/T025/records/ROOT_EXECUTION_SUPPORT005.md','read_range':'rg matched line5 only; operational runtime path, not mathematics'}],
 'scope':'No prior review/verifier verdict read or used. No private material uploaded, no public retrieval, no external file content inspected.'}
(OUT/'READ_RANGES_AND_BINDINGS.json').write_text(json.dumps(packet,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(records),'T034_source_bindings':'ALL_MATCH','T025_used_source_bindings':'ALL_MATCH'}))
