from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(r'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_116'); R=A.parent; H=A/'runtime/publication'; G=R/'continuation_097/native/generation'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(n,v):
 f=H/n; assert not f.exists();f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
rows=[]
c111=R/'continuation_111/topology_T016/packet001'
selected=['COLLAR_LEMMA.md','DEPENDENCIES.md','REPRODUCTION.md','SOURCE_BINDINGS.json','CHECKSUMS.sha256',
'code/C095_CERT.json','code/determinant_derivative_001.js','code/recurrence_trial_002.js','code/trial_core_002.js',
'outputs/DETERMINANT_DERIVATIVE_001.txt','outputs/RECURRENCE_TRIAL_002.txt',
'dependencies/C095_seed_interval.py','dependencies/C105_B_SEED.md']
for n in selected:
 f=c111/n; b=f.read_bytes()
 rows.append({'source':str(f),'archive':'dependencies/C111/'+n,'bytes':len(b),'sha256':sha(b),'scope':'Reused complete OLD local prerequisite or original certificate; copied without execution or renewed verdict'})
for rel,dest,scope in [
('inputs/c108/C095/manuscript/appendices/compact_return.tex','dependencies/C095/compact_return.tex','Historical augmented/degree method; not new C116'),
('inputs/c107/corpus_text/80e2fef5e381da2dcf779d69a439a0db9c0715e1.txt','dependencies/C104/author_full_proof.md','Conditional rank-two fixed-wall tool; actual current eigenspace premise not re-established, not carrying'),
('inputs/c107/corpus_text/d194f26e1c0cf2c4ba6b1cf387194459a2333a50.txt','dependencies/C104/author_statement.md','Conditional rank-two tool statement')]:
 f=G/rel
 if not f.is_file():
  if '/d194f' in rel:
   continue
  raise FileNotFoundError(str(f))
 b=f.read_bytes();rows.append({'source':str(f),'archive':dest,'bytes':len(b),'sha256':sha(b),'scope':scope})
save('DEPENDENCY_COPY_PLAN.json',{'schema':'c116-targeted-dependency-copy-plan-v1','baseline':'fe4bc894003a6c3c7102ec5088993f4a6d47f71a','files':rows,
'full_primary_old_proofs':'Complete exact copies already in native review_packet001; this plan supplies supporting originals not already duplicated there',
'semantics':'A source/hash/copy is not a FULL read or a revalidation; old verdicts not inherited by new drafts'})
adapt=[]
for n in ['runtime/pause_completed_native_stage.py','runtime/publication/curate_stage.py']:
 f=A/n;adapt.append({'path':n,'bytes':len(f.read_bytes()),'sha256':sha(f.read_bytes())})
save('ARCHIVE_ADAPTATION_ADDENDUM001.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),'preserves':'ARCHIVE_ENTRY_ADAPTATION_C116.json with first candidate hashes',
'changes':['Correct next phase marker automatic_C117 in supported closeout receipt',
'Replace obsolete publication source-name literals by explicit current-source manifest; include exact necessary_dependencies and current dispatch folders'],
'current_sources':adapt,'guard_policy_or_credentials_changed':False,'runtime_actions_performed_by_this_script':False})
print(json.dumps({'dependency_files':len(rows),'plan_only':True,'Goal_or_remote_actions':False}))
