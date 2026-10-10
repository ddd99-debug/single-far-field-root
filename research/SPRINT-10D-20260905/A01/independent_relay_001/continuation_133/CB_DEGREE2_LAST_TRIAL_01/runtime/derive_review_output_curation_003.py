from pathlib import Path
import hashlib,json,datetime,re
b=Path(__file__).resolve().parents[1]
h=b/'runtime/publication'
n=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T038')
sha=lambda raw:hashlib.sha256(raw).hexdigest()
reviewed_hashes={
'07348a631e85f0943a3d1c10d47b488699353e5299bb8d9fdb16ab48332e979b',
'a27cc4d88a2bfde9fa6b4a284582b4ab2252dace5a3883028d5e6b34e4bcbb6e',
'19679a7b1fcb0e9aecdfc22daa1be3560034968ef048fc78fe87da8fe1a1c9cc',
'1a0143eb1f56cf37ae3ec03d2496d89bd92acf9d05e3ec27bb60cbb8d3e844f9',
'55a957d2e9732401300d155835d598ed648a2ec7917ffb7a3973e8107f7a6036',
'f68d0828954b4adffd67d7df2a9cbbd9a6fa716cb4a295f22f4223caad514a35',
'185c7fe69133344c71123999f64e66a5852bdbf79cff3bded255b2f94ce3378a',
'c03ca0122eb712a93bd7eb590f46117d53c62687e6bf9573fc368172134e6daf',
'a0cde665ec7a37769bff3e0b859437db2801e20ae044887fafd2cdaa27296da4'}
approved={}
for f in sorted(n.rglob('*.log')):
    raw=f.read_bytes(); raw.decode('utf-8')
    assert len(raw)<20000 and sha(raw) in reviewed_hashes,str(f)
    approved[f.relative_to(n).as_posix()]=sha(raw)
src=h/'curate_private_stage_002.py'; raw=src.read_bytes(); text=raw.decode()
pattern=r'        approved_math_logs=\{[^\n]*\}'
assert len(re.findall(pattern,text))==1
text=re.sub(pattern,'        approved_math_logs='+repr(approved),text,count=1)
dest=h/'curate_private_stage_003.py';assert not dest.exists()
dest.write_text(text,encoding='utf-8',newline='\n')
record={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':src.name,'source_sha256':sha(raw),'derived':dest.name,'derived_sha256':sha(dest.read_bytes()),'reason':'Exact, fully read scientific algebra outputs and narrow review-freeze receipts; preserve their filenames and bytes. No app/private transcript is included. Duplicate packet copies must have these same reviewed bytes.','exact_reviewed_log_hashes':approved,'privacy_guard_unchanged':True,'publication_policy_unchanged':True,'new_remote_writes':0,'denied_action_retried':False}
out=b/'runtime/REVIEW_OUTPUT_CURATION_DERIVATION_003.json';assert not out.exists()
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'at':record['at'],'reviewed_exact_output_files':len(approved),'privacy_and_publication_guards_unchanged':True,'curation_not_executed':True}))
