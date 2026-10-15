"""Save actual completed remote readback and public transport provenance only."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A/'publication';M=A/'native/generation/results/c138'
R=P/'snapshots/final_002/REMOTE_READBACK.json'
receipt=json.loads(R.read_bytes());assert receipt['remote_all_bytes_equal'] is True
head=receipt['head'];assert head=='da9c4f9a6f8d3da072ef7416aa756a0926451809'
O=M/'coordinator_publication_receipt_005';O.mkdir(exist_ok=False);rows=[]
sha=lambda b:hashlib.sha256(b).hexdigest()
def keep(src,name,kind):
    raw=src.read_bytes();(O/name).write_bytes(raw)
    rows.append({'source':str(src.relative_to(A)),'copy':str((O/name).relative_to(M)),'bytes':len(raw),'sha256':sha(raw),'kind':kind,'byte_identical':True})
keep(R,'REMOTE_FINAL_READBACK.json','actual exact remote readback of the mathematical final commit')
for name in ('archive_nonmodel_004.py','archive_nonmodel_005.py'):
    keep(P/name,name,'actual public nonmodel transport adapter')
keep(Path(__file__),'save_final_receipt_005.py','actual public receipt adapter')
for name in ('PREPARED.json','INLINE_TREE_REQUEST_BINDING.json','CREATED_TREE.json','CREATED_COMMIT.json','PUBLISHED.json'):
    keep(P/'snapshots/final_002'/name,name.replace('.json','_PUBLIC.json'),'actual final publication metadata')
failures=[]
for op in sorted((P/'operations').glob('*_prepare')):
    f=op/'FAILURE.json'
    if not f.is_file():continue
    failures.append({'operation':op.name,**json.loads(f.read_bytes())})
    for name in ('FAILURE.json','COMMAND.json','HTTP_LOG.jsonl','GET_TRANSPORT_RETRIES.jsonl'):
        src=op/name
        if src.is_file():keep(src,op.name+'_'+name.replace('.jsonl','.md').replace('.json','.md'),'actual failed read-only preparation; no mathematical verdict')
for op in sorted((P/'operations').glob('*')):
    retry=op/'GET_TRANSPORT_RETRIES.jsonl'
    if retry.is_file() and not (op/'FAILURE.json').exists():
        keep(retry,op.name+'_GET_TRANSPORT_RETRIES.md','bounded retry of read-only transient transport; no write retry')
prefix=receipt['prefix']+'files/math/'
base='https://github.com/ddd99-debug/single-far-field-root/blob/'+head+'/'
names=['FINAL_RESULT.md','STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md','DEPENDENCY_SOURCE_LINKS_001.md','ACCEPTANCE.json','review_002/ACTUAL_RESPONSE.json','RESULT_INDEX.md','RESULT_INDEX.json','ACCEPTED_OBJECTS_BINDING.json','CHECKSUMS.sha256','FINAL_RUNTIME_STATE_INDEX.json','OLD_GOAL_FINAL_PUBLIC.json']
links={}
for name in names:
    row=next(x for x in receipt['files'] if x['remote_path']==prefix+name)
    assert row['exact'] is True
    links[name]={'url':base+prefix+name,'sha256':row['sha256'],'bytes':row['bytes']}
assert links['PROOF_PACKET_002.md']['sha256']=='07160da7b0e4de73b6176d5bddda194389a9e5d4a0ef2e7cca6e8af35badeb9c'
value={'at':datetime.now(timezone.utc).isoformat(),'mathematical_commit':head,'branch':receipt['branch'],'remote_all_bytes_equal':True,
    'manifest_url':base+receipt['prefix']+'MANIFEST.json','snapshot_report_url':base+receipt['prefix']+'SNAPSHOT_REPORT.json',
    'T_sph':'RETHLAS_VERIFIED','general_N_CB':'UNRESOLVED','Lean_formalized':False,'links':links,'readback_receipt_sha256':sha(R.read_bytes()),
    'readback_self_reference':'This receipt is appended in a subsequent metadata commit; it does not claim to contain its own future commit hash.',
    'read_only_transport_failures':failures,'all_frozen_proof_bytes_preserved':True,'no_C139':True,'PR91_preserved':receipt['PR91_preserved'],'C064_absent':receipt['C064_absent'],'local_head_index_branch_policy_preserved':receipt['local_head_index_branch_policy_preserved']}
(O/'PUBLICATION_RESULT_INDEX.json').write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(O/'EVIDENCE_INDEX.json').write_text(json.dumps({'at':value['at'],'records':rows,'private_transcripts_exported':False,'no_new_model_calls':True},indent=2)+'\n',encoding='utf-8')
lines=['# C138 actual final delivery','',
    'The mathematical final commit is `'+head+'`. Its complete published bytes have been read back exactly. T_sph is RETHLAS_VERIFIED; general N/CB remains unresolved. No Lean formalization or world-first claim is made.','',
    'The author, helper and both verifier last turns were observed completed; the author controller exited normally. The old Goal was read as paused and was not changed. No C139 is started.','',
    '| Object | Fixed link | SHA-256 |','|---|---|---|']
for name,row in links.items():lines.append('| '+name+' | [fixed object]('+row['url']+') | `'+row['sha256']+'` |')
lines+=['','The actual readback receipt is [REMOTE_FINAL_READBACK.json](REMOTE_FINAL_READBACK.json). The full logical-object manifest is [MANIFEST.json]('+value['manifest_url']+').','',
    'Review002 directly checked displayed predecessor mathematics but did not authenticate historical C059 source hashes in its workspace. The separate source bindings and review001 authenticate that provenance; the distinction is preserved in ACCEPTANCE.json.','',
    'Transport used the existing private Git-data channel. Transient GET failures alone were eligible for bounded retries. No HTTP permission/rate denial or write was automatically retried. The documented GitHub tree.content field allowed one full tree upload; all resulting blob hashes and exact additions were checked before committing. No shared configuration, timeout, permission or account was changed. [GitHub tree API documentation](https://docs.github.com/en/rest/git/trees#create-a-tree).','']
(O/'FINAL_DELIVERY.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({'mathematical_commit':head,'remote_all_bytes_equal':True,'links':len(links),'public_evidence_copies':len(rows)}))
