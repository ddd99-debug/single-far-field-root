# Exact source-specific first Newton vector, one inner wall P0..P3.
# Complete rational low-output Jacobian; not a nonlinear solve or tail truncation.
from pathlib import Path
base=Path(__file__).with_name('low_jacobian001.py')
exec(compile(base.read_text(encoding='utf-8').split('result=dict(')[0],str(base),'exec'))
def minor_det(row,col):
 rows=[r for r in range(4) if r!=row];cols=[c for c in range(4) if c!=col]
 out=zero
 for perm in permutations(range(3)):
  inv=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
  v=one
  for i,p in enumerate(perm):v=mul(v,columns[cols[p]][rows[i]])
  out=add(out,sc(v,(-1)**(inv+row+col)))
 return out
def terms(p):return [[i,str(c)] for i,c in enumerate(p) if c]
answers=[]
for j in range(4):
 c2=minor_det(2,j);c3=minor_det(3,j)
 # h_j=(c*n0+c^2*n1)/(k*D_rhs*detM), c=pi,t=1/a.
 n0=mul(mul(E[j],[F(0),F(0),F(1)]),add(sc(mul(c2,[F(1),F(0),F(-1)]),-1),mul(c3,[F(0),F(2)])))
 n1=mul(mul(E[j],[F(0),F(0),F(1)]),add(sc(mul(c2,[F(0),F(1)]),-1),mul(c3,[F(0),F(0),F(1)])))
 answers.append(dict(j=j,n0=terms(n0),n1=terms(n1)))
out=dict(question='Actual first Newton response to -H1 with H0 preserved, outer ball fixed',variable='t=1/a, a=n*pi; c=pi; k fixed',formula='h_j=(c*n0_j(t)+c^2*n1_j(t))/(k*D_rhs(t,c)*detM(t))',D_rhs='(1+c*t-t*t)^2+(2*t+c*t*t)^2',detM=terms(det),vectors=answers,scope='Four real physical inner-wall controls only; exact low output derivative of complete PDE. No nonlinear corrected state, no full-tail estimate, no obstruction to other/two-wall controls.',source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),base_source_sha256=hashlib.sha256(base.read_bytes()).hexdigest())
p=OUT/'calculations/ACTUAL_NEWTON_002.json'
if p.exists():raise RuntimeError('append-only conflict')
p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'det_leading':terms(det)[0],'vector_leading':[{'j':a['j'],'n0_leading':a['n0'][0] if a['n0'] else None,'n1_leading':a['n1'][0] if a['n1'] else None} for a in answers]}))
