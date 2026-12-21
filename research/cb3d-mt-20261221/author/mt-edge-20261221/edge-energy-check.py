"""Exact finite symbol cross-check for the top derivatives in (S2)."""
from pathlib import Path
from runpy import run_path

s = run_path(Path(__file__).with_name("edge-order-check.py").as_posix())
P,L,R,H = (s[x] for x in ("P","L","R","H"))
Q,add,mul,F = (s[x] for x in ("Q","plus","mul","projected"))

for m in (2,6,10,14,18,198):
    a,c = m+1,m+7
    M = a*(a+2)*(c-2)*c
    T0 = mul(-2,P)
    T1 = {k:4*(a+2)*k*v for k,v in P.items()}
    T2 = add(mul(Q(3*M,a*c),add(L,mul(-1,R),mul(-4,P,P))),
             mul(2*(m*m+8*m+13)-1,P),
             mul(Q(M,2*a*c)-Q(3*M,2*c*(c-2)),{k:-k*k*v for k,v in P.items()}))
    left = []
    for n in range(-3,4):
        image = F(m,m+8,P,L,R,H,{n:Q(1)},True)
        residual = add({j-n:M*v for j,v in image.items()},
                       mul(-n**4,T0),mul(-n**3,T1),mul(n**2,T2))
        left.append(residual)
    for x,y,z in zip(left,left[1:],left[2:]):
        assert not add(x,mul(-2,y),z)
    print("Residual multiplier has degree at most one, m =",m)
