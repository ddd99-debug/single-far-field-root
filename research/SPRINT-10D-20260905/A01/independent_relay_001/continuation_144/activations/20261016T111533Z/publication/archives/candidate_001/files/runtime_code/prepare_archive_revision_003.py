from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1];pub=A/'publication'
old=pub/'archive_nonmodel_002.py';new=pub/'archive_nonmodel_003.py'
assert not new.exists()
s=old.read_text(encoding='utf8')
anchor="    items={}; skipped=[];prefix=PREFIX+label+'/'\n"
insert="""    # Reuse exact historical proof blobs already supplied to this native review.
    # prepare() independently verifies each fixed commit/path/blob before publication.
    external_reuse={}
    for binding in sorted((RUN/'native/generation/results/c144').glob('review_[0-9][0-9][0-9]/DEPENDENCY_BINDINGS.json')):
        data=load(binding)
        for entry in data.get('sources',[]):
            origin=entry['original_binding'];p=binding.parent/entry['packet_path']
            raw=stable(p);fp=fingerprint(raw)
            need(fp['bytes']==entry['actual_bytes']==origin['bytes'] and fp['sha256']==entry['actual_sha256']==origin['sha256'],'Historical dependency bytes changed')
            external_reuse[fp['sha256']]={**fp,'remote_commit':origin['ref'],'remote_path':origin['path']}
"""
assert s.count(anchor)==1;s=s.replace(anchor,anchor+insert)
anchor2="            if old and all(old.get(k)==row[k] for k in ('bytes','sha256','git_blob_sha1')):\n"
assert s.count(anchor2)==1
s=s.replace(anchor2,"            if old is None:\n                old=external_reuse.get(row['sha256'])\n"+anchor2)
s=s.replace("add('archiver/archive_nonmodel_002.py',Path(__file__))","add('archiver/archive_nonmodel_003.py',Path(__file__))")
new.write_text(s,encoding='utf8')
meta={'at':datetime.now(timezone.utc).isoformat(),'previous':str(old),'previous_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),'new':str(new),'new_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'scope':'Exact old dependency blob reuse only; prepare verifies every original commit/path/blob. No guard, write authorization, branch, history, model, or service change.'}
(pub/'ARCHIVER_IDENTITY_003.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf8')
cmd=A/'runtime/commands/016_native_review_actual_dispatch.json'
assert not cmd.exists()
cmd.write_text(json.dumps({'action':'steer','text':'review_001已于2026-10-16T14:29:38.517103Z实际进入原生独立核验，run_id=20261016T142938Z_7dc655a53264。提交仅冻结001，017/018及其完整依赖；019/020及后续不继承判定。请继续一个完整源链/实际严格预算难点，不改冻结包，不另发核验，不重复派工。当前三角色为外层、你、该verifier。'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
note=A/'native/generation/data/c144.refs/COORDINATOR_CHECKPOINT_004.md'
assert not note.exists()
note.write_text("""# C144 scoped candidate and actual native dispatch

AUTHOR_RESEARCH / native review pending. T_QN remains UNRESOLVED.

The first submitted theorem is T_RN_transverse: from the actual C143 full first-contact germ and a transverse source contact, propagate the same two-phase germs along any positive compact reverse-null-ray interval. It does not supply the real-source endpoint, all later contacts, a complete forward chain, or the finite endpoint product bound.

Frozen packet review_001 has been provided with complete dependency bytes to a genuinely new non-author native context. Request run 20261016T142938Z_7dc655a53264 began at 2026-10-16T14:29:38.517103Z. Request SHA-256 d9ee6be6c13c09447bbfa1dbfb33362b61ed64d1e2b38c987e6dc31b37ccbc16. No actual mathematical return was observed when this note was written.

Later author019 reselects one regular height inside the same paid full germ and tests closed-cone gluing; author020 computes a complete double disk plus rim Green cycle. Those records are outside review_001. The plane term +p and outer-sphere term -p cancel only together. The first unproved forward arrow is the full new Cauchy-footprint source face, including its derivative and rim, once the known collar is left.

Publication is incremental, exact-byte, private, and preserves the old proof blobs by fixed commit/path references. Archiving is not mathematical acceptance. No Horizon/Lean theorem is claimed.
""",encoding='utf8')
print(json.dumps(meta))

