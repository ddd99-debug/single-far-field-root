from pathlib import Path
import hashlib,json,datetime
root=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T036')
work=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation').resolve()
dst=root/'review_packet002'
if dst.exists(): raise RuntimeError('immutable packet already exists')
dst.mkdir()
pairs=[
(root/'draft_packet002/STATEMENT.md',dst/'STATEMENT.md'),
(root/'draft_packet002/PROOF.md',dst/'PROOF.md'),
(root/'draft_packet002/DEPENDENCIES.md',dst/'DEPENDENCIES.md'),
(root/'draft_packet002/CLAIM_DIFFERENCE.md',dst/'CLAIM_DIFFERENCE.md'),
(work/'results/c018_topology/T030/candidate002/dependencies/C033_COMPLETE.md',dst/'dependencies/C033_COMPLETE.md'),
(work/'inputs/c107/corpus_text/2b0beb34bd05dae4481bd5791b2b28fe9f5b3cd3.txt',dst/'priors/C084_R3_STATEMENT.md'),
(work/'inputs/c107/corpus_text/4173df8de8edbb183eadc957faa8c5c30aef32c3.txt',dst/'priors/C084_R3_PROOF.md'),
(work/'inputs/c107/corpus_text/94496158cc3b37a681796a2e54af38f1a2a32552.txt',dst/'priors/C066_STATEMENT.md'),
(work/'inputs/c107/corpus_text/05df21c805bff63afbc98b46972a194b0f0a21ed.txt',dst/'priors/C066_PROOF.md')]
rows=[]
for source,target in pairs:
    source.resolve().relative_to(work); target.resolve().relative_to(root.resolve())
    b=source.read_bytes();target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    rows.append({'source':str(source.relative_to(work)).replace('\\','/'),'packet_path':str(target.relative_to(dst)).replace('\\','/'),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
binding={'frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'declared_object':'STATEMENT.md; exact implication, not construction impossibility','files':rows,'independent_review':'not yet dispatched','fresh':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED'}
(dst/'FROZEN_BINDING.json').write_text(json.dumps(binding,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({'packet':str(dst),'files':len(rows),'binding_sha256':hashlib.sha256((dst/'FROZEN_BINDING.json').read_bytes()).hexdigest()},ensure_ascii=False))



