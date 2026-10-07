from pathlib import Path
import csv,json,re,hashlib,datetime,difflib
O=Path(__file__).resolve().parent
S=O.parent
binding=json.loads((S/'INPUT_BINDING.json').read_text(encoding='utf-8'))['files']
cols=['new_id','new_location','commit','old_path','old_line_start','old_line_end','C094_review','E0_E1_M1','status','reviewer_note']
rows=[]; evidence=[]
def resolve(path):
 hits=[(k,v) for k,v in binding.items() if v['repository_path']==path or v['repository_path'].endswith('/'+path)]
 if len(hits)!=1: raise ValueError(('source must resolve uniquely',path,len(hits)))
 return hits[0]
def add(label,loc,path,ranges,review,kind,note,status='PENDING_C095_NONAUTHOR_REVIEW'):
 staged,meta=resolve(path)
 raw=(S/staged).read_bytes(); assert hashlib.sha256(raw).hexdigest()==meta['sha256']
 lines=raw.decode('utf-8').splitlines(keepends=True)
 for span in ranges.split(';'):
  nums=span.strip().split('-'); a=int(nums[0]);b=int(nums[-1]);assert 1<=a<=b<=len(lines)
  rows.append(dict(zip(cols,[label,loc,meta['commit'],meta['repository_path'],a,b,review,kind,status,note])))
  evidence.append({'new_id':label,'old_path':meta['repository_path'],'start':a,'end':b,'source_sha256':meta['sha256'],'span_sha256':hashlib.sha256(''.join(lines[a-1:b]).encode()).hexdigest(),'first_line':lines[a-1].rstrip(),'last_line':lines[b-1].rstrip()})
for source in ['tasks/ANALYTIC_EDITOR/SOURCE_MAP_ANALYTIC.csv','tasks/PHYSICAL_EDITOR/SOURCE_MAP.csv']:
 for r in csv.DictReader((O/source).open(encoding='utf-8-sig',newline='')):
  add(r['new_label'],r['new_file']+':'+r['new_lines'],r['frozen_path'],r.get('frozen_lines') or r['old_actual_line_ranges'],r.get('C094_reference') or r['c094_scoped_crosscheck'],r['classification'],r.get('reviewer_note') or r.get('reviewer_notes',''))
P='continuation_093/phase087/SUBMITTED_PROOF_REQ1.md'
def location(file,label):
 lines=(O/file).read_text(encoding='utf-8').splitlines()
 n=next(i+1 for i,t in enumerate(lines) if chr(92)+'label{'+label+'}' in t)
 return file+':'+str(n)
lead=[('main:counterpair','manuscript/sections/introduction.tex','5-29;2002-2016;2019-2034','E_TERMINAL full terminal chain','E0','Exact original fixed-data B restated before complete component proofs.'),
('eq:farfield-normalization','manuscript/sections/introduction.tex','19-21','E_TERMINAL normalization','E0','Coefficient-one incidence and 4pi far-field convention.'),
('eq:global-total-field','manuscript/sections/introduction.tex','2002-2016;2032-2034','C_TORUS/D_DEGREE terminal substitution','E0','Actual global field only after joint c=0/feedback root.'),
('sec:parameter-order','manuscript/sections/parameter_order.tex','9-17;1491-1524;1590-1604;1837-1877;1906-1921;1948-1980','C094 PARAMETER_DEPENDENCY and D_DEGREE','E1','Explicit acyclic ordering already imposed by complete proof.'),
('cert:finite-data','manuscript/appendices/certificate.tex','119-188;220-624;738-755;790-925','A_MATRIX FIRST_REPORT with prior-code-exposure qualification','E0','Finite directed certificate joined to analytic infinite tails; arithmetic unchanged.'),
('app:editorial-scope','manuscript/appendices/editorial_scope.tex','1353-1376','J1364_EXPOSITION_SCOPE; E_TERMINAL P1-P8','E1','False entire-product signature corrected; r=0,4 only.')]
for label,file,span,review,kind,note in lead:add(label,location(file,label),P,span,review,kind,note)
for file,span in [('manuscript/sections/introduction.tex','5-29;2002-2034'),('manuscript/sections/parameter_order.tex','9-17;1491-1524;1590-1604;1948-1980'),('manuscript/appendices/certificate.tex','119-188;220-624;738-755;790-925')]:
 add('whole-block:'+Path(file).stem,file+':1-'+str(len((O/file).read_text(encoding='utf-8').splitlines())),P,span,'Exact frozen complete proof, no verdict premise','E0','Whole carrying text including intervening prose; specific E1 rows take precedence.')
with (O/'SOURCE_MAP.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
(O/'SOURCE_MAP_EVIDENCE.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
mapped={r['new_id'].split(' [')[0] for r in rows};formal=[];missing=[]
for f in sorted((O/'manuscript').rglob('*.tex')):
 text=f.read_text(encoding='utf-8')
 for m in re.finditer(re.escape(chr(92)+'begin{')+r'(theorem|proposition|lemma|corollary|definition|assumption|remark)'+re.escape('}')+r'(.*?)'+re.escape(chr(92)+'end{')+r'\1'+re.escape('}'),text,re.S):
  labels=re.findall(re.escape(chr(92)+'label{')+r'([^}]+)'+re.escape('}'),m.group(2)); entry={'file':f.relative_to(O).as_posix(),'kind':m.group(1),'labels':labels,'line':text[:m.start()].count(chr(10))+1};formal.append(entry)
  if not any(x in mapped for x in labels):missing.append(entry)
old=(S/'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md').read_text(encoding='utf-8').splitlines(keepends=True)
new=(O/'revision/CORRECTED_PROOF_MINIMAL.md').read_text(encoding='utf-8').splitlines(keepends=True)
ops=[{'operation':t,'old_start':a+1,'old_end':b,'new_start':c+1,'new_end':d} for t,a,b,c,d in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes() if t!='equal']
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'map_rows':len(rows),'formal_objects':len(formal),'unmapped_formal_objects':missing,'minimal_edit_opcodes':ops,'input_sources_all_hash_valid':True}
(O/'SOURCE_MAP_QA.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
blocks=[(1,39),(777,789),(927,960),(989,1010),(1189,1237),(1340,1352),(1438,1462),(1554,1589),(1640,1665),(1898,1921),(2016,2034)]
out=['# Historical heading and scope transitions','','Exact quotes below are provenance, not proof premises. Historical conditional labels are discharged only at the complete numbered dependencies in the new manuscript. They are not unconditional isolated theorems.','']
for a,b in blocks:out+=['## Frozen P lines '+str(a)+'--'+str(b),'',chr(96)*3+'text',''.join(old[a-1:b]).rstrip(),chr(96)*3,'']
out+=['## Replacement dependency path','','Auxiliary source/finite-correction statements retain their limits in Appendix B. Local SECTION is proved for the complete X_L ball by Theorem an:local-section and Proposition an:iteration, using full N/R/J/K. Module III supplies the finite physical torus operator. Propositions ph:joint-root and ph:compact-root impose both controls and feedback. Proposition ph:physical-endpoint supplies all walls, own exteriors and distinctness. Historical conditional results are used only after their hypotheses are separately discharged.','']
(O/'HISTORICAL_HEADING_MAP.md').write_text('\n'.join(out),encoding='utf-8')
print(json.dumps(report,indent=2))
if missing:raise SystemExit(2)
