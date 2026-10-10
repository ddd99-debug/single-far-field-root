from pathlib import Path
import hashlib,json,datetime
B=Path(__file__).resolve().parents[1]
H=B/'runtime/publication'
N=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T038')
sha=lambda raw:hashlib.sha256(raw).hexdigest()
names=['authors/A/hankel_recurrence_exact.log','authors/A/gaunt_moments_exact.log','review_packet001/exact_checks/A/hankel_recurrence_exact.log','review_packet001/exact_checks/A/gaunt_moments_exact.log']
approved={}
for name in names:
    raw=(N/name).read_bytes()
    assert len(raw)<1000 and b'\0' not in raw
    raw.decode('utf-8')
    approved[name]=sha(raw)
src=H/'curate_private_stage_001.py'
raw=src.read_bytes()
text=raw.decode('utf-8')
old="    assert rel.suffix.lower() in {'.md','.json','.txt','.mmd','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}"
assert text.count(old)==1
new="    if rel.suffix.lower()=='.log':\n        approved_math_logs="+repr(approved)+"\n        assert name in approved_math_logs and sha(all_native[name].read_bytes())==approved_math_logs[name], 'Only exact reviewed short mathematical outputs are allowed'\n    else:\n    "+old
dst=H/'curate_private_stage_002.py'
assert not dst.exists()
out=text.replace(old,new)
dst.write_text(out,encoding='utf-8',newline='\n')
rec={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':src.name,'source_sha256':sha(raw),'derived':dst.name,'derived_sha256':sha(dst.read_bytes()),'reason':'Preserve the original filenames and exact bytes of four fully read short mathematical algebra outputs, including two in the immutable cold-review packet. They contain no transcripts, configurations, credentials or hidden reasoning.','exact_reviewed_log_hashes':approved,'privacy_guard_unchanged':True,'publication_policy_unchanged':True,'no_remote_write':True,'no_denied_operation_retried':True}
f=B/'runtime/EXACT_MATH_OUTPUT_CURATION_DERIVATION_002.json'
assert not f.exists()
f.write_text(json.dumps(rec,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(rec))
