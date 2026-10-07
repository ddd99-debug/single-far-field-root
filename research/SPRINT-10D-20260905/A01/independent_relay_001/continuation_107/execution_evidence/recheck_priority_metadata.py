"""Read-only Git object/ancestor checks for three exact index-minimum discrepancies.

The initial machine indices/shards and N records are not modified. A narrowly
bound metadata erratum supplies effective DAG minima; this is not theorem priority.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess,functools
A=Path(__file__).resolve().parents[1]
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
B=Path(json.loads((A/'CORPUS_SCOPE.json').read_bytes())['mirror_path'])
targets=json.loads((G/'results/c018_topology/T012/corpus_gate/N_OPEN_GAPS_v001.json').read_bytes())['alias_order_discrepancies']
oids={r['oid']for r in targets}
rows={}
for line in (A/'corpus_index/BLOB_INDEX.jsonl').open(encoding='utf-8'):
    r=json.loads(line)
    if r['blob_oid']in oids:rows[r['blob_oid']]=r
assert set(rows)==oids
graphfile=A/'corpus_index/COMMIT_PARENTS.json'
assert graphfile.read_bytes()==(G/'inputs/c107/COMMIT_PARENTS.json').read_bytes()
parents=json.loads(graphfile.read_bytes())
@functools.lru_cache(None)
def ancestors(c):
    s=set()
    for p in parents.get(c,[]):s.add(p);s.update(ancestors(p))
    return frozenset(s)
def git(*args,check=True):
    r=subprocess.run(['git','-c','core.longpaths=true','--git-dir='+str(B),*args],capture_output=True)
    if check:assert r.returncode==0,(args[:2],r.returncode)
    return r
adjudications=[]
for oid in sorted(oids):
    r=rows[oid]
    commits=sorted({c for alias in r['aliases']for c in alias['introduced_commits']})
    minima=sorted(c for c in commits if not any(d!=c and d in ancestors(c)for d in commits))
    pair_checks=[]
    for c in commits:
        for d in commits:
            if c==d:continue
            code=git('merge-base','--is-ancestor',d,c,check=False).returncode
            assert code in (0,1)
            assert (code==0)==(d in ancestors(c))
            pair_checks.append({'ancestor':d,'descendant':c,'is_ancestor':code==0})
    source_checks=[]
    for c in minima:
        aliases=[alias['path']for alias in r['aliases']if c in alias['introduced_commits']]
        assert aliases
        for path in aliases:
            actual=git('rev-parse',c+':'+path).stdout.decode().strip()
            assert actual==oid
            source_checks.append({'commit':c,'path':path,'actual_blob_oid':actual,'exact':True})
    adjudications.append({'blob_oid':oid,'sha256':r['sha256'],
        'initial_index_minimal_locatable_commits':r['minimal_locatable_commits'],
        'effective_minimal_locatable_commits':minima,
        'effective_order':'ORDERED'if len(minima)==1 else'UNORDERED',
        'introduced_commit_union':commits,'independent_Git_ancestor_checks':pair_checks,
        'source_object_checks':source_checks,
        'decision':'METADATA_MINIMA_RESOLVED_BY_ALIAS_UNION_AND_GIT_DAG',
        'theorem_firstness_or_semantic_novelty':'UNRESOLVED; copy introduction is not theorem priority'})
out={'schema':'c107-priority-metadata-erratum-v1','observed_utc':datetime.now(timezone.utc).isoformat(),
    'mirror':str(B),'parent_graph_sha256':hashlib.sha256(graphfile.read_bytes()).hexdigest(),
    'initial_blob_index_sha256':hashlib.sha256((A/'corpus_index/BLOB_INDEX.jsonl').read_bytes()).hexdigest(),
    'all_reported_minimum_discrepancies_resolved_as_metadata':True,
    'records':adjudications,'initial_indices_shards_N_and_frozen_math_modified':False,
    'use':'Apply effective minima for these three OIDs when reading initial JSONL indices or N checkpoints. All other fields remain unchanged. No correctness/novelty verdict is inferred.'}
dest=A/'CORPUS_PRIORITY_ERRATUM_001.json';assert not dest.exists()
dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'observed_utc':out['observed_utc'],'discrepancies':len(adjudications),
    'resolved_metadata':True,'theorem_novelty':'UNRESOLVED','initial_evidence_modified':False}))
