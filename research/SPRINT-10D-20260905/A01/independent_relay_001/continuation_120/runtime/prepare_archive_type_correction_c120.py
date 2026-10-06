"""Preserve the failed archive attempt; correct one empty stdout archive alias.
No mathematical/native evidence edit, permission change, Git or remote mutation.
The existing publisher and cumulative policy remain unchanged.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json

A=Path(__file__).resolve().parents[1]
REPO=A.parents[4]
H1=A/'runtime/publication'
H2=A/'runtime/publication_corrected_002'
BASE='841dce2218deab3d83c0e605de682776b49066a4'
PREFIX=A.relative_to(REPO).as_posix()+'/'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda f:json.loads(f.read_bytes())
rec=load(H1/'PREPARED.json')
assert rec['policy_exit']==1 and rec['diff_exit']==2
assert not any((H1/n).exists() for n in ('PUSH_ATTEMPT.json','PR_WRITE_ATTEMPT.json','COMMENT_WRITE_ATTEMPT.json','PUBLISHED.json'))
operation=Path(rec['operation_dir'])
policy=(operation/'POLICY.stdout.txt').read_bytes()
assert policy.count(b'- invalid JSON')==1 and b'reviews/R1/exact_checks.stdout.json' in policy
assert not (operation/'POLICY.stderr.txt').read_bytes()
relative='topology_T025/reviews/R1/exact_checks.stdout.json'
source=A/relative; alias=A/(relative+'.txt')
assert source.resolve().is_relative_to(A.resolve()) and alias.resolve().is_relative_to(A.resolve())
assert source.read_bytes()==b'' and not alias.exists() and not H2.exists()
G=Path(load(A/'BOUNDARY.json')['native_workspace'])
P=G/'results/c018_topology/T025'
assert (P/'reviews/R1/exact_checks.stdout.json').read_bytes()==b''
native_pins={}
for f in list((P/'review_packet005').glob('*'))+[P/'reviews/R1/REPORT_PACKET005.md',P/'reviews/R2/REPORT_PACKET005.md',P/'ERRATA_AND_FINAL_QUALIFICATIONS.md']:
    if f.is_file(): native_pins[str(f.relative_to(P))]=sha(f.read_bytes())

def save(f,v):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def copy(f,d):
    assert not d.exists(),str(d)
    d.parent.mkdir(parents=True,exist_ok=True)
    d.write_bytes(f.read_bytes())

C=A/'archive_correction_002'
copy(A/'ARCHIVE_CURATION.json',C/'ARCHIVE_CURATION_ORIGINAL.json')
for n in ('PREPARED.json','ROOT_APPROVAL_PIN.json','FINAL_SCOPE_READY.json'):
    copy(H1/n,C/('INITIAL_'+n))
for n in ('POLICY.json','POLICY.stdout.txt','POLICY.stderr.txt','DIFF_CHECK.json','DIFF_CHECK.stdout.txt','DIFF_CHECK.stderr.txt'):
    copy(operation/n,C/('INITIAL_'+n))
original_curation=(A/'ARCHIVE_CURATION.json').read_bytes()
curation=json.loads(original_curation)
selected=[x for x in curation['copies_byte_exact'] if x['archive']==relative]
assert len(selected)==1 and selected[0]['bytes']==0 and selected[0]['sha256']==sha(b'')
source.rename(alias)
selected[0]['archive']=relative+'.txt'
curation['archival_type_correction']={
    'original_record_sha256':sha(original_curation),
    'original_record_preserved':'archive_correction_002/ARCHIVE_CURATION_ORIGINAL.json',
    'original_native_name':relative.removeprefix('topology_T025/'),
    'archive_alias':relative+'.txt','bytes_unchanged':True,'native_original_changed':False,
    'reason':'An actual zero-byte stdout is text, not valid JSON. Keep its exact bytes under a .txt archive alias.'}
(A/'ARCHIVE_CURATION.json').write_text(json.dumps(curation,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
note=A/'ARCHIVE_TYPE_CORRECTION.md'
assert not note.exists()
note.write_text(f'''C120 archive type correction — no mathematical change

The first unpublished preparation object {rec['head']} failed the unchanged cumulative policy (exit1) because one actual ZERO-BYTE reviewer stdout was named .json. Initial policy/diff/approval/preparation records and the original curation are preserved in archive_correction_002. There was no push or GitHub write attempt for that object.

The native original reviews/R1/exact_checks.stdout.json stays unchanged. Its byte-exact archive alias is now topology_T025/reviews/R1/exact_checks.stdout.json.txt (0 bytes, SHA256 {sha(b'')}). This is the failed unqualified Python's actual empty output, not the subsequent successful exact check; exact_checks.run.json and exact_checks.actual_output.json retain those separate actual returns. No empty output is invented or changed into a successful computation.

All native proof/review/erratum bytes and mathematical decisions are unchanged. Checksum manifests use original native names; apply this one documented archive alias when resolving them. The current publication scope/readiness is runtime/publication_corrected_002; runtime/publication records the failed first preparation. No permission, policy, privacy rule, model/configuration or canonical change. The unchanged full policy will run on the corrected additive object. Whitespace, if any, requires its own exact CURRENT diagnostic review.
''',encoding='utf-8',newline='\n')
H2.mkdir()
for n in ('publish_stage.py','c120_contract.py','review_exact_whitespace.py','SNAPSHOT.json','SNAPSHOT_RECEIPT.json','LOCAL_STATUS.z','PR_TITLE.txt','ISSUE_COMMENT_TEMPLATE.md','PR_ADDITION_TEMPLATE.md'):
    copy(H1/n,H2/n)
receipt={
    'schema':'c120-archive-type-correction-v1','utc':datetime.now(timezone.utc).isoformat(),
    'baseline':BASE,'unpublished_initial_head':rec['head'],'initial_policy_exit':1,
    'initial_remote_write_attempts':0,'native_original':str(P/'reviews/R1/exact_checks.stdout.json'),
    'original_archive_name':relative,'corrected_archive_alias':relative+'.txt','bytes':0,
    'sha256':sha(b''),'native_proof_review_erratum_pins':native_pins,
    'mathematical_bytes_or_verdict_changed':False,'permissions_or_policy_changed':False,
    'new_math_or_Goal_actions':0,'current_publication_home':str(H2.relative_to(A)),
    'raw_API_snapshot_and_status_copies':'LOCAL_ONLY, excluded from corrected allowlist'}
save(A/'ARCHIVE_CORRECTION_RECEIPT.json',receipt)

manifest=load(H1/'ROOT_FINAL_MANIFEST.json')
manifest['root_documents'] += ['ARCHIVE_TYPE_CORRECTION.md','ARCHIVE_CORRECTION_RECEIPT.json']
manifest['publication_sources'] += [
    'runtime/prepare_archive_type_correction_c120.py',
    'runtime/publication_corrected_002/publish_stage.py',
    'runtime/publication_corrected_002/c120_contract.py',
    'runtime/publication_corrected_002/review_exact_whitespace.py']
manifest['first_preparation_disposition']='Failed content-type validation, no remote write; originals retained'
manifest['same_mathematical_object']=True
save(H2/'ROOT_FINAL_MANIFEST.json',manifest)
roots=set(manifest['root_documents'])|{'ARCHIVE_CURATION.json'}
root_hashes={n:sha((A/n).read_bytes()) for n in sorted(roots)}
save(H2/'FINAL_SCOPE_READY.json',{'schema':'c120-final-scope-ready-v1','baseline':BASE,'stage':'continuation_120',
    'root_documents':root_hashes,'same_topology_goal_actually_paused':True,
    'old_goal_unchanged_paused':True,'all_C120_owned_roles_closed':True,'canonical_write':False,
    'formalization':'NOT_FORMALIZED','archive_type_correction':'ARCHIVE_TYPE_CORRECTION.md',
    'mathematical_object_changed':False})
save(H2/'ROOT_APPROVAL_PIN.json',{'schema':'c120-root-approval-pin-v1','status':'APPROVED_FOR_EXACT_ARCHIVE',
    'reviewed_by':'root_adjudicator','baseline':BASE,'stage':'continuation_120',
    'final_scope_ready_sha256':sha((H2/'FINAL_SCOPE_READY.json').read_bytes()),
    'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,
    'minimal_historical_dependencies_reviewed':True,'canonical_promotion':False,
    'review_scope':'Original complete scope retained; actual first validation failure preserved; exact zero-byte text alias corrected; no mathematical change.'})

paths=[]
oldallow=load(H1/'ALLOWLIST.json')
for row in oldallow['files']:
    f=REPO/row['path']
    if f==source:f=alias
    assert f.is_file(),str(f)
    paths.append(f)
paths.extend(C.rglob('*'))
paths.extend(A/n for n in ('ARCHIVE_TYPE_CORRECTION.md','ARCHIVE_CORRECTION_RECEIPT.json','runtime/prepare_archive_type_correction_c120.py'))
paths.extend(H2/n for n in ('publish_stage.py','c120_contract.py','review_exact_whitespace.py','ROOT_FINAL_MANIFEST.json','FINAL_SCOPE_READY.json','ROOT_APPROVAL_PIN.json','ISSUE_COMMENT_TEMPLATE.md','PR_ADDITION_TEMPLATE.md','SNAPSHOT_RECEIPT.json'))
spec=importlib.util.spec_from_file_location('unchanged_c120_privacy',H1/'c120_contract.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
class Assertions:
    @staticmethod
    def need(condition,reason): assert condition,reason
rows=[]
for f in sorted(set(x for x in paths if x.is_file())):
    assert f.resolve().is_relative_to(A.resolve()) and f.suffix.lower() not in {'.jsonl','.z','.bin'}
    b=f.read_bytes();b.decode('utf-8');assert b'\0' not in b and len(b)<=1000000
    guard.privacy_guard(Assertions,f,b)
    if f.suffix.lower()=='.json':json.loads(b)
    rows.append({'path':f.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
assert all(row['path'].startswith(PREFIX) for row in rows)
save(H2/'ALLOWLIST.json',{'schema':'c120-exact-additive-allowlist-v1','baseline':BASE,'prefix':PREFIX,
    'files':rows,'final_scope_ready_sha256':sha((H2/'FINAL_SCOPE_READY.json').read_bytes()),
    'root_approval_pin_sha256':sha((H2/'ROOT_APPROVAL_PIN.json').read_bytes()),
    'previous_preparation_failed_without_remote_write':True,'mathematical_object_changed':False})
for name,expected in native_pins.items():assert sha((P/name).read_bytes())==expected
assert (P/'reviews/R1/exact_checks.stdout.json').read_bytes()==b'' and alias.read_bytes()==b''
print(json.dumps({'status':'ARCHIVE_TYPE_CORRECTED','archive_files':len(rows),
    'empty_output_bytes_preserved':True,'native_math_evidence_changed':False,
    'all_json_valid':True,'policy_changed':False,'Git_mutations':0,'remote_mutations':0,
    'corrected_publication_home':str(H2)}))
