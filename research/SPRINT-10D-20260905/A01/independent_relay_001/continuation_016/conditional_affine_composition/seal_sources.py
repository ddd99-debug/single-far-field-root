"""Private source-identity/readback only; no mathematical driver or verifier."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
D=Path(__file__).resolve().parent
assert D.name=='c016_affine_composition_audit_001' and D.parent.name=='.runtime'
B=D.parent.parent;C=B/'continuation_016'
sha=lambda b:hashlib.sha256(b).hexdigest()
def encode(o):return (json.dumps(o,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def put(rel,data):
 p=D/rel;assert p.resolve().is_relative_to(D)
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(data)
 assert p.read_bytes()==data
 return p
def record(p):
 b=p.read_bytes();b.decode('utf-8',errors='strict')
 return {'path':p.relative_to(D).as_posix(),'bytes':len(b),'sha256':sha(b)}
specs=[
 ('complete_actual_qtail_candidate/STATEMENT.md','M104_STATEMENT.md','complete mathematical theorem read'),
 ('actual_qtail_composition_candidate/PROOF.md','M104_COMPOSITION_PROOF.md','complete mathematical composition read'),
 ('complete_all_m_kernel_candidate/STATEMENT.md','M105_STATEMENT.md','complete mathematical theorem read including original context'),
 ('complete_all_m_kernel_candidate/PROOF.md','M105_PROOF.md','complete mathematical kernel and interface proof read'),
 ('complete_actual_qtail_candidate/INPUT_BINDINGS.json','M104_INPUT_BINDINGS.json','stable metadata parsed for composition source binding only'),
 ('complete_actual_qtail_candidate/snapshot/S019.md','M104_SELECTED_COMPOSITION_S019.md','complete raw byte equality check with public composition')]
rows=[];originals=[]
for rel,name,scope in specs:
 source=C/rel;b=source.read_bytes();b.decode('utf-8',errors='strict')
 p=put('sources/'+name,b)
 rows.append({'original_absolute':str(source),'source_relative_to_relay':source.relative_to(B).as_posix(),
              'snapshot':p.relative_to(D).as_posix(),'bytes':len(b),'sha256':sha(b),
              'reading_scope':scope,'byte_exact':True})
 originals.append((source,b))
comp=(D/'sources/M104_COMPOSITION_PROOF.md').read_bytes()
assert comp==(D/'sources/M104_SELECTED_COMPOSITION_S019.md').read_bytes()
assert sha(comp)=='e3532f5582ea7c05880ac31d2c4d51d95098f47decd9deeb76f98c5dafb3f1c5'
assert sha((D/'sources/M105_PROOF.md').read_bytes())=='55959cbd66a5f7874b1ae5844becb73788740485eccda0f15988ba7c16be1236'
binding_bytes=(D/'sources/M104_INPUT_BINDINGS.json').read_bytes()
binding=json.loads(binding_bytes)
selected=[(i,r) for i,r in enumerate(binding['sources']) if r.get('sha256')==sha(comp)]
assert len(selected)==1
i,item=selected[0];assert i==18 and item['id']=='S019' and item['logical_path']=='composition/PROOF.md'
assert item['bytes']==len(comp)
put('M104_SELECTED_RECORD.derived.json',encode({'kind':'DERIVED_COMPLETE_PARSED_RECORD',
 'source_snapshot':'sources/M104_INPUT_BINDINGS.json','source_sha256':sha(binding_bytes),
 'json_pointer':'/sources/18','record':item,'not_a_raw_byte_span':True,
 'matched_public_snapshot_and_complete_composition':True}))
put('ROOT_REPORTED_START_STATUS.json',encode({'kind':'ROOT_REPORTED_NOT_TOOL_OBSERVED',
 'M104':{'post_time_text':'21:39:31.950320 UTC','status_at_assignment':'RUNNING'},
 'M105':{'post_time_text':'21:39:53.932750 UTC','status_at_assignment':'RUNNING'},
 'scope':'Task-assignment provenance only. No live or terminal output was read, polled or inferred.'}))
put('SOURCE_BINDINGS.json',encode({'format':'c016-affine-interface-complete-read-source-binding-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),'sources':rows,
 'all_reads_from_completed_public_candidate_inputs':True,'source_normalization':'NONE',
 'verifier_results_read':False,'full_M104_assembled_proof_newly_reviewed':False}))
for p,b in originals:assert p.read_bytes()==b,str(p)
put('READBACK.json',encode({'format':'c016-affine-interface-readback-v1',
 'observed_utc':datetime.now(timezone.utc).isoformat(),'source_pairs':len(rows),
 'all_full_source_bytes_match':True,'public_M104_composition_selected_identity':True,
 'scope':'byte/source identity only; conditional mathematical implication is in PROOF.md',
 'new_math_driver_model_verifier_POST_Lean':False,'only_new_private_files_written':True}))
manifest=[record(p) for p in sorted(D.rglob('*')) if p.is_file()]
put('MANIFEST.json',encode({'format':'c016-affine-interface-author-package-v1',
 'status':'CONDITIONAL_AUTHOR_INTERFACE_DRAFT','files':manifest,
 'excluded_controls':['MANIFEST.json','CHECKSUMS.sha256','SEAL.json']}))
checks=manifest+[record(D/'MANIFEST.json')]
put('CHECKSUMS.sha256',''.join(r['sha256']+'  '+r['path']+'\n' for r in checks).encode('utf-8'))
for r in checks:
 b=(D/r['path']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
seal={'format':'c016-affine-interface-private-seal-v1','sealed_utc':datetime.now(timezone.utc).isoformat(),
 'status':'CONDITIONAL_AUTHOR_INTERFACE_DRAFT','source_pairs':len(rows),'manifest_files':len(manifest),
 'statement':record(D/'STATEMENT.md'),'proof':record(D/'PROOF.md'),
 'interface_map':record(D/'INTERFACE_MAP.md'),'endpoint_note':record(D/'ENDPOINT_NOTE.md'),
 'manifest':record(D/'MANIFEST.json'),'bindings':record(D/'SOURCE_BINDINGS.json'),
 'checksums':record(D/'CHECKSUMS.sha256'),'all_readbacks_match':True,
 'M104_and_M105_accepted_or_terminal_inferred':False}
put('SEAL.json',encode(seal));print(json.dumps(seal,indent=2))
