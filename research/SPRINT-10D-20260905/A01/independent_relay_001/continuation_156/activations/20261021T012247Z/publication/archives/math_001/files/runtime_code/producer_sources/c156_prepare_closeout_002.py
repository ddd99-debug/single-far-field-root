from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, ast

A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z')
R=A/'runtime'; P=A/'publication'; O=A/'native/generation/results/c156'
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')

assert not (P/'LAST_PUBLICATION.json').exists()
assert not any((P/'snapshots').glob('*/SNAPSHOT.json'))
base=A.parents[2]/'continuation_155/activations/20261020T201109Z/runtime/finish_c155_controls_002.py'
s=base.read_text(encoding='utf8')
s=s.replace('C155','C156').replace('c155','c156').replace('continuation_155','continuation_156').replace('20261020T201109Z','20261021T012247Z')
s=s.replace('math_003','math_001').replace('review_002','review_001').replace('"global_W_DC": "UNPROVED"','"A156": "UNPROVED"')
s=s.replace('New all-order actual-source bound and proper physical exclusion independently verified; full remaining two-wall correlated exponent is unpaid. Full target CHECKPOINT with limited success; no further dispatch.', 'Scoped compressed-radiation limitation and restricted correlation-tail representation independently verified. No new original-quartic physical exclusion. Strict original same-candidate Hankel residual remains unproved; no further dispatch.')
s=s.replace('("NATIVE_REVIEW_LAUNCH_001.json", "NATIVE_REVIEW_LAUNCH_002.json")','("NATIVE_REVIEW_LAUNCH_001.json",)')
ast.parse(s)
target=R/'finish_c156_controls_002.py'
assert not target.exists()
target.write_text(s,encoding='utf8',newline='\n')

# This script changes only the not-yet-frozen C156 publisher and C156 metadata.
archive=P/'archive_nonmodel_002.py'
s=archive.read_text(encoding='utf8')
s=s.replace("'PRE_FOLLOWTHROUGH.sha256','arxiv_search_attempts.json'", "'PRE_FOLLOWTHROUGH.sha256','FROZEN_ASSEMBLY.json','INPUT_HASH_AUDIT.json','arxiv_search_attempts.json'")
s=s.replace("research: archive Rethlas C156 actual correlated moments and scoped exclusion ", "research: archive Rethlas C156 scoped source-defect checkpoint ")
needle="    # Preserve the preceding exact readback only in a later snapshot/commit."
assert needle in s
s=s.replace(needle,"""    for name in ('FINAL_MATH_BINDING_AUDIT.json','OPERATIONAL_SCOPE_CLARIFICATION.json',
                 'LATE_DESCENDANT_CENSUS_FAILURE.json'):
        p=RUN/'runtime'/name
        if p.exists():add('runtime/'+name,p)
    for p in sorted((RUN/'runtime/commands').glob('*.json')):
        if p.is_file():add('actual_dispatch/commands/'+p.name,p)

"""+needle)
ast.parse(s)
archive.write_text(s,encoding='utf8',newline='\n')

save(R/'OPERATIONAL_SCOPE_CLARIFICATION.json',{
    'at':now(),'scope':'Execution provenance only; not part of accepted mathematical S1-S5',
    'verifier_arxiv_requests':'Two actual search_arxiv_theorems requests were rejected: MCP tool call requires approval, but approval policy is never. Original returns retained; no repetition or permission/configuration change.',
    'other_source_reading':'Verifier used its existing public web capability for the cited primary references. No denied MCP action was repeated with changed permissions.',
    'memory_persistence':'audit_driver.py invoked the unchanged native workspace memory/report functions directly. Do not claim the corresponding MCP RPC succeeded.',
    'routing_authority':'Actual final argv/effective capability probe bind the activation-local route. A model-written comment about static shared configuration does not establish the final effective route.',
    'backend_attestation':'UNKNOWN',
    'private_transcripts_exported':False,
    'new_model_requests':0})
save(R/'LATE_DESCENDANT_CENSUS_FAILURE.json',{
    'at':now(),'producer':'G:/c156_record_native_descendants_001.py',
    'observed_failure':'AssertionError at active-role guard after native review was already completed.',
    'effect':'Stopped before process enumeration or registry mutation; no historical child PID census reconstructed.',
    'actual_basis':'Registered owned parent/wrapper identities, native completion and kill-on-close Win32 job; provider internal requests remain UNKNOWN.',
    'model_calls':0})

sources=[]
out=R/'producer_sources';out.mkdir(exist_ok=True)
for p in sorted(Path('G:/').glob('c156_*.py')):
    b=p.read_bytes();dst=out/p.name
    if dst.exists(): assert dst.read_bytes()==b,str(dst)
    else: dst.write_bytes(b)
    sources.append({'source':str(p),'copy':str(dst),'bytes':len(b),'sha256':sha(b)})
save(R/'PRODUCER_SOURCES_BINDING.json',{'at':now(),'files':sources,'copy_byte_equal':True,'model_calls':0})
save(R/'CLOSEOUT_SOURCE_BINDING.json',{'at':now(),'base':str(base),'base_sha256':sha(base.read_bytes()),'output':str(target),'output_sha256':sha(target.read_bytes()),'scope':'C156-owned processes only; no model or old Goal mutation.'})
save(R/'RUN_CONTRACT_BEFORE_MATH_FREEZE.json',json.loads((A/'RUN_CONTRACT.json').read_bytes()))
print(json.dumps({'prepared_closeout':str(target),'producer_files':len(sources),'archive_sha256':sha(archive.read_bytes()),'remote_writes':0,'model_calls':0}))
