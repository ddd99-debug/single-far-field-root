"""C120 small byte-exact historical side copies; no corpus census or old edits."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,subprocess
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120"); R=A.parent; repo=R.parents[3]
G=R/'continuation_097/native/generation'
H=A/'runtime/publication'; S=A/'runtime/dependency_staging'
base='841dce2218deab3d83c0e605de682776b49066a4'
sha=lambda b:hashlib.sha256(b).hexdigest()
def git(*args):
 q=subprocess.run(['git','-c','core.fsmonitor=false',*args],cwd=repo,capture_output=True)
 assert q.returncode==0,q.stderr.decode(errors='replace')
 return q.stdout
def save(f,b):
 assert not f.exists(),str(f)
 f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
rows=[]
prefix=R.relative_to(repo).as_posix()
specs=[
('C097_CONF0CAL_PROOF.md','d8f1be2585dbfb473eaaccebdb572f655985c3f3',
 prefix+'/continuation_097/topology_T002/authors/A/PROOF.md',
 'Nearest inspected complete confocal/control predecessor; present A reproduces the carrying argument. Root FULL; author C FULL. No old verdict promotion.'),
('C106_CONF0CAL_STATEMENT.md','a67709ea6dd48cb410fc778f45ce17dc8460e049',
 prefix+'/continuation_106/topology_T011/authors/B/CALIBRATION_CONFOCAL_STATEMENT_001.md',
 'Exact prior scope only. Root FULL statement; author C FULL corresponding proof; root does not claim full proof read.'),
('C048_CONF0CAL_COMMON_C_PROOF.md','efdccb1ca9bc6938dc7140c1c0c956a936cee9a1',
 prefix+'/continuation_048/phase038/native_phase_038/A.md',
 'Nearest complete same-focal design, including its common-C assumptions. Root FULL this 19557-byte body; longer P2c body was PARTIAL, not a premise.'),
('C087_HIGHER_ORDER_FOLLOWTHROUGH.md','b259829474be7b0af502987c3a1d8bb3e92e3cc5',
 prefix+'/continuation_087/phase081/tasks/A2/HIGHER_ORDER_FOLLOWTHROUGH.md',
 'OLD polynomial-flux/jet interfaces, completely rederived in current C/D. Root and lead FULL. Its original AUTHOR_RESEARCH status is preserved.')]
for name,oid,path,scope in specs:
 raw=git('cat-file','blob',oid)
 actual=git('rev-parse',base+':'+path).decode().strip()
 assert actual==oid,(name,actual,oid)
 dest=S/name;save(dest,raw)
 rows.append({'source':str(dest),'archive':'dependencies/selected_priors/'+name,
              'bytes':len(raw),'sha256':sha(raw),'original_git_blob':oid,
              'original_baseline_path':path,'read_scope':scope,
              'role':'Nearest-prior scope and method origin; current carrying equations are explicitly in packet005.'})
old=G/'inputs/c108/priors/C104/p002_PROOF.md'
raw=old.read_bytes()
heading=raw.index(b'## 2. Complete exterior continuity')
fragment=raw[:heading]
dest=S/'C104_COMPLETE_SECTION1_EXACT_EXTRACT.md';save(dest,fragment)
rows.append({'source':str(dest),'archive':'dependencies/selected_priors/'+dest.name,
 'bytes':len(fragment),'sha256':sha(fragment),'source_original_path':str(old),
 'source_full_bytes':len(raw),'source_full_sha256':sha(raw),
 'source_byte_range':[0,heading],'extract_byte_exact':True,
 'read_scope':'Root FULL section1; later source only PARTIAL and not carrying. Exact all-degree seed; unused M0 display is historical, not a premise. Current exact seed and explicit definitions are in packet005.',
 'role':'Exact seed antecedent and all-mode reproduction only; no old dynamic estimates or verdict are imported.'})
for name in ('RESULT.md','RESUME.md'):
 path=prefix+'/continuation_119/'+name
 raw=git('cat-file','blob',base+':'+path)
 local=R/'continuation_119'/name
 assert local.read_bytes()==raw
 dest=S/('C119_'+name);save(dest,raw)
 rows.append({'source':str(dest),'archive':'dependencies/recovery/'+dest.name,
 'bytes':len(raw),'sha256':sha(raw),'original_baseline_path':path,
 'read_scope':'Actual starting recovery and scope; not a current mathematical dependency.',
 'role':'Recovery/history only; C119 remains AUTHOR_RESEARCH.'})
plan={'schema':'c120-minimal-old-source-copy-plan-v1','baseline':base,
 'created_utc':datetime.now(timezone.utc).isoformat(),'files':rows,
 'complete_current_proof_dependencies':'topology_T025/review_packet005; later immutable editorial clarification if produced',
 'old_sources_changed':False,'old_acceptance_promoted':False,'C064_material_included':False,
 'corpus_reenumerated':False,'copy_is_not_semantic_read':True}
save(H/'DEPENDENCY_COPY_PLAN.json',(json.dumps(plan,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps({'selected_files':len(rows),'bytes':sum(r['bytes'] for r in rows),
 'baseline_matched_for_full_Git_sources':True,'old_edits_Goal_remote_mutations':False}))
