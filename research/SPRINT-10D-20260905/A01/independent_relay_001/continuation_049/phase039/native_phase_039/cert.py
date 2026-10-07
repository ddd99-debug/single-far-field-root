from fractions import Fraction as Q
import json
def add(a,b):
    c=a.copy()
    for j,v in b.items(): c[j]=c.get(j,Q(0))+v
    return {j:v for j,v in c.items() if v}
def mulx(a,c):return {j+1:v*c for j,v in a.items()}
q={0:{},1:{1:Q(-1)}}
for l in range(1,5):q[l+1]=add(mulx(q[l],2*l+1),{j:-v for j,v in q[l-1].items()})
expected={1:{1:Q(-1)},2:{2:Q(-3)},3:{1:Q(1),3:Q(-15)},4:{2:Q(10),4:Q(-105)},5:{1:Q(-1),3:Q(105),5:Q(-945)}}
assert all(q[l]==expected[l] for l in expected)
pi_lower=16*(Q(1,5)-Q(1,3*125))-4*Q(1,239)
pi_upper=16*Q(1,5)-4*(Q(1,239)-Q(1,3*239**3))
assert 3<pi_lower<pi_upper<Q(16,5)
xlo=Q(36);xhi=Q(1024,25)
gaps={'l3_numerator':xlo-15,'l4_numerator':10*xlo-105,'l5_numerator':-xhi*xhi+105*xlo-945,'l6_energy':42-Q(129,20)**2}
assert all(v>0 for v in gaps.values())
out={'arithmetic':'exact fractions; no PDE or finite-tail replacement','j_l_at_2pi_polynomials_in_1_over_z':{str(l):{str(j):str(v) for j,v in q[l].items()} for l in expected},'pi_Machin_lower':str(pi_lower),'pi_Machin_upper':str(pi_upper),'strict_positive_gaps':{k:str(v) for k,v in gaps.items()},'claim':'For all sufficiently small positive ka<1/20 the annulus with h=a+2pi/k has k^2 eigenspace exactly its radial n=2 mode. The finite checks supplement the all-l energy proof, not a truncation.'}
print(json.dumps(out,indent=2))
