from pathlib import Path
from fractions import Fraction as F
import json,re,hashlib,shutil,difflib
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
A=O.parents[1]/'tasks'/'A2';D=O/'independent_retained';D.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return s.replace('\r\n','\n').strip()
b=json.loads((A/'RETAINED_PROOF_INPUT_BINDING.json').read_text());proof=(A/'RETAINED_PROOF.md').read_text(encoding='utf-8');old=(A/'PROOF.md').read_text(encoding='utf-8')
assert old in proof and sha(A/'PROOF.md')==b['preserved_old_proof_sha256']
blocks=re.findall(r'```[^\n]*\n(.*?)\n```',proof,re.S)
for n,h in b['hashes'].items():assert sha(A/n)==h,n
for n in b['new_minimal_reproduction_inputs']:
 assert any(norm(s)==norm((A/n).read_text(encoding='utf-8')) for s in blocks),n
 shutil.copy2(A/n,D/n)
for n in b['original_outputs']+['ALL_ANGLE_NORMS_LARGER.json','ALL_ANGLE_NORMS_POST.json','PHYSICAL_NORM_ENCLOSURES_LARGER_P512.json','PHYSICAL_NORM_ENCLOSURES_POST_P512.json','RETAINED_STATEMENT.md','RETAINED_PROOF_INPUT_BINDING.json']:
 shutil.copy2(A/n,D/('author_'+n))
f=json.loads((A/'RETAINED_FROZEN_ENDPOINTS.json').read_text(),parse_float=F);parsed=json.loads((A/'RETAINED_FROZEN_ENDPOINTS.json').read_text());count=0
def walk(a,z):
 global count
 if isinstance(a,F):count+=1;assert a==F(str(z))
 elif isinstance(a,list):
  for x,y in zip(a,z):walk(x,y)
 elif isinstance(a,dict):
  for k in a:walk(a[k],z[k])
walk(f,parsed)
oldf=json.loads((A/'FROZEN_ENDPOINTS.json').read_text(),parse_float=F)
assert all(f[0][s+'_control']==oldf[4][s+'_control'] for s in ['plus','minus'])
allf=oldf[:4]+f
costs=[max(abs(x-y) for s in ['plus','minus'] for x,y in zip(p[s+'_control'],q[s+'_control'])) for p,q in zip(allf,allf[1:])]
assert [str(x) for x in costs]==b['step_costs'] and sum(costs,F(0))==F(b['total_cost'])
for p in allf:
 for s in ['plus','minus']:assert all(F(-1,5)<=x<=F(9,5) for x in p[s+'_control'])
changes={}
for n,oldname in [('RETAINED_reproduce_wall.py','whole_trace_refined.py'),('RETAINED_reproduce_norms.py','reproduce_norms.py')]:
 changes[n]=list(difflib.unified_diff((A/oldname).read_text().splitlines(),(A/n).read_text().splitlines(),fromfile=oldname,tofile=n,lineterm=''))
newtext=proof.replace(old,'[OLD COMPLETE FIVE-CASE PROOF EXACTLY CHECKED]')
newtext=re.sub(r'```[^\n]*\n.*?\n```','[EXACT EMBEDDED BLOCK CHECKED]',newtext,flags=re.S)
(O/'RETAINED_PROOF_NONCODE.txt').write_text(newtext,encoding='utf-8')
out={'scope':'Exact separate retained seven-endpoint packet binding','hashes':b['hashes'],'old_complete_proof_embedded_exactly':True,'minimal_input_blocks_embedded_exactly':True,'decimal_tokens_checked':count,'exact_step_costs':[str(v) for v in costs],'exact_total_cost':str(sum(costs,F(0))),'old_case4_geometry_reused_exactly':True,'all_segments_in_box':True,'changes':changes}
(O/'RETAINED_BINDING_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
