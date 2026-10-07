"""Exact geometric hostile test only; NOT a physical obstacle or scattering pair.

Omega=((0,1) minus {1/n:n>=1}) times (0,1)^2.
This bounded open set has infinitely many planar boundary pieces.
The interior epsilon-layer does not have volume O(epsilon), but does tend to zero.
All displayed quantities are exact fractions.  No packages required.
"""
from fractions import Fraction as Q
from math import isqrt
import json
from pathlib import Path

rows=[]
for N in [10,100,1000,10000]:
    e=Q(1,10*N*(N+1))
    # Maximal m with 1/[m(m+1)]>2e.  Strict inequality matters only
    # for an interval whose trimmed length is zero, so either endpoint convention agrees.
    cap=5*N*(N+1)
    m=(isqrt(1+4*cap)-1)//2
    while m*(m+1)>=cap:
        m-=1
    while (m+1)*(m+2)<cap:
        m+=1
    trimmed_x=Q(1)-Q(1,m+1)-2*e*m
    interior=(1-2*e)**2*trimmed_x
    layer=1-interior
    assert 0<layer<1
    assert layer/e>N
    # Elementary upper bound using a split at N: first N boundary
    # slabs contribute <=2 e N, the tail lies in x<1/(N+1),
    # and the y/z edge layers contribute <=4e.
    upper=2*e*N+Q(1,N+1)+4*e
    assert layer<=upper
    rows.append({"N":N,"epsilon":str(e),"last_interval":m,
                 "layer_volume_exact":str(layer),"layer_over_epsilon_exact":str(layer/e),
                 "upper_bound_exact":str(upper),
                 "layer_times_N_exact":str(layer*N)})

out={"scope":"Exact geometry test only; no Helmholtz or physical-obstacle claim.",
     "result":"O(epsilon) collar-volume shortcut fails; volume(layer)->0 remains valid.",
     "formula":"1-(1-2eps)^2*(1-1/(m+1)-2eps*m)","rows":rows}
p=Path(__file__).with_name("rough_cutoff_test.json")
p.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out,indent=2))
