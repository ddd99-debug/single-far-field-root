"""Independent byte, fixture and proof embedding audit; no author writes."""
from pathlib import Path
from fractions import Fraction as F
import re,json,hashlib,shutil,difflib
O=Path(__file__).resolve().parent
A=O.parents[1]/'tasks'/'A2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return s.replace('\r\n','\n').strip()
binding=json.loads((A/'PROOF_INPUT_BINDING.json').read_text())
proof=(A/'PROOF.md').read_text(encoding='utf-8')
blocks=re.findall(r'```([^\n]*)\n(.*?)\n```',proof,re.S)
rows=[]
for name,h in binding['hashes'].items():
 p=A/name
 rows.append({'file':name,'sha256':sha(p),'binding_matches':sha(p)==h,'embedded_matches':any(norm(b)==norm(p.read_text(encoding='utf-8')) for _,b in blocks) if name.endswith(('.py','.json')) else None})
assert all(r['binding_matches'] for r in rows)
assert all(r['embedded_matches'] for r in rows if r['embedded_matches'] is not None)
fixture=json.loads((A/'FROZEN_ENDPOINTS.json').read_text(),parse_float=F)
parsed=json.loads((A/'FROZEN_ENDPOINTS.json').read_text())
dec=[]
def walk(a,b,path=''):
 if isinstance(a,F):dec.append((path,a==F(str(b))))
 elif isinstance(a,list):
  for i,(x,y) in enumerate(zip(a,b)):walk(x,y,path+'/'+str(i))
 elif isinstance(a,dict):
  for k in a:walk(a[k],b[k],path+'/'+k)
walk(fixture,parsed)
assert all(v for _,v in dec)
old=json.loads((A/'CERT_INPUTS.json').read_text(),parse_float=F)
def carrying(a):return {k:a[k] for k in ['case','beta','plus_control','minus_control']}|{s:a[s]['coeffs'] for s in ['plus','minus']}
old_equal=[carrying(a)==carrying(b) for a,b in zip(fixture[:4],old)]
assert all(old_equal)
costs=[max(abs(y-x) for side in ['plus_control','minus_control'] for x,y in zip(a[side],b[side])) for a,b in zip(fixture,fixture[1:])]
assert sum(costs,F(0))==F(binding['exact_cost'])
changes={}
for new,oldname in [('reproduce_wall.py','whole_trace_certificate.py'),('reproduce_norms.py','all_angle_certificate.py'),('reproduce_aggregate.py','aggregate_certificate.py')]:
 changes[new]=list(difflib.unified_diff((A/oldname).read_text().splitlines(),(A/new).read_text().splitlines(),fromfile=oldname,tofile=new,lineterm=''))
snapshot=O/'independent_five';snapshot.mkdir(exist_ok=True)
for name in binding['minimal_executable_inputs']+['PROOF.md','STATEMENT.md','PROOF_INPUT_BINDING.json','PHYSICAL_NORM_ENCLOSURES_EXTENDED.json']:
 shutil.copy2(A/name,snapshot/name)
for n in range(5):shutil.copy2(A/f'TRACE_{n:02d}.json',snapshot/f'author_TRACE_{n:02d}.json')
noncode=re.sub(r'```[^\n]*\n.*?\n```','[EXACT EMBEDDED BLOCK CHECKED]',proof,flags=re.S)
(O/'A2_PROOF_NONCODE.txt').write_text(noncode,encoding='utf-8')
report={'scope':'Exact five-endpoint binding and full embedded code/data comparison; v0 assertion incorrectly compared irrelevant removed diagnostic keys, retained for audit','files':rows,'decimal_count':len(dec),'all_decimal_roundtrips_exact':all(v for _,v in dec),'original_four_carrying_fixtures_identical':old_equal,'path_costs':[str(c) for c in costs],'total_cost':str(sum(costs,F(0))),'code_changes':changes,'block_count':len(blocks)}
(O/'FROZEN_PACKET_REVIEW.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
