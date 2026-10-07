"""Exact arithmetic sanity check, NOT the all-mode proof or a physical pair."""
from fractions import Fraction as Q
from pathlib import Path
import json
P=Path(__file__).resolve().parent
# Complex polynomial pairs over rational coefficients, epsilon variable, k=1.
N=5
def add(a,b):return [(a[i][0]+b[i][0],a[i][1]+b[i][1]) for i in range(N)]
def mul(a,b):
    out=[(Q(0),Q(0)) for _ in range(N)]
    for i in range(N):
        for j in range(N-i):
            r=a[i][0]*b[j][0]-a[i][1]*b[j][1]
            v=a[i][0]*b[j][1]+a[i][1]*b[j][0]
            out[i+j]=(out[i+j][0]+r,out[i+j][1]+v)
    return out
sin=[(Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(0)),(-Q(1,6),Q(0)),(Q(0),Q(0))]
em=[(Q(1),Q(0)),(Q(0),-Q(1)),(-Q(1,2),Q(0)),(Q(0),Q(1,6)),(Q(1,24),Q(0))]
mon=[(-r,-v) for r,v in mul(sin,em)]
assert mon[1]==(-1,0) and mon[2]==(0,1)
# Unit-sphere averages: mu0=-U0, mu1=-3*a.s+4pi*c*U0.
# In units where the average of1 is1, average s_i=0 and average s_i*s_j=delta_ij/3.
assert Q(1,3)*3==1
out={'scope':'exact k=1 free-sphere monopole Taylor sanity check only','formula':'-sin(epsilon)*exp(-i epsilon)',
     'coefficients_epsilon_0_through_4':[[str(r),str(v)] for r,v in mon],
     'expected_first_two':['-1','i'],'all_mode_proof':'P.md section2, not this finite check',
     'background_second_coefficient':'ik+4pi H_D(z,z) is proved analytically, not certified by this free check'}
(P/'coeff_check.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
