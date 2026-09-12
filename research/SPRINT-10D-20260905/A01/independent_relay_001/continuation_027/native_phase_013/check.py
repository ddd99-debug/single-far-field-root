from fractions import Fraction as F
from pathlib import Path
import json

p=Path(__file__).resolve().parent
def add(a,b):
    c=dict(a)
    for m,v in b.items():c[m]=c.get(m,F(0))+v
    return {m:v for m,v in c.items() if v}
def dd(a,j):
    out={}
    for m,v in a.items():
        if m[j]>=2:
            n=list(m);n[j]-=2
            out[tuple(n)]=v*m[j]*(m[j]-1)
    return out
H={(1,0,2):F(4,5),(3,0,0):F(-1,5),(1,2,0):F(-1,5)}
lap={}
for j in range(3):lap=add(lap,dd(H,j))
assert lap=={}
first_F=F(-2)+F(3)
G_mu_v=F(-6)+F(12)
G_x=F(-12,5)+F(6,5)
ratio_mu_v=G_mu_v-3*first_F
ratio_x=G_x
coefficient=-F(3)+ratio_mu_v+ratio_x
assert coefficient==F(-6,5)
out={'arithmetic':'exact fractions, not floating residuals','Delta_H3':str(lap),
     'F_prime_degree2':str(first_F),'G_prime_mu_v':str(G_mu_v),
     'G_prime_x':str(G_x),'ratio_prime_mu_v':str(ratio_mu_v),
     'ratio_prime_x':str(ratio_x),'support_point_shift_contribution':'-3',
     'actual_mixed_phase_coefficient':str(coefficient),
     'scope':'Finite algebra in the analytic full-PDE derivation; no numerical claim of a physical root or entire-source tail.'}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
