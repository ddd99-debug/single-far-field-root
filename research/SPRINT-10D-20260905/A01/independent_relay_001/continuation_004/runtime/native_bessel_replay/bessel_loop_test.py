"""Exact rational-series sign certificate for the auxiliary crossing-loop model.
No numerical claim about any physical plane-wave obstacle is made.
"""
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path

def term(x,n):
    return (-1)**n*Q(x,2)**(2*n+1)/Q(factorial(n)*factorial(n+1))

def bounds(x,N=14):
    # For n>=N, |t_(n+1)/t_n|=x²/[4(n+1)(n+2)]<1.
    assert Q(x*x,4*(N+1)*(N+2))<1
    s=sum((term(x,n) for n in range(N+1)),Q(0))
    nxt=s+term(x,N+1)
    return min(s,nxt),max(s,nxt)

rows=[]
for x,sign in [(3,1),(4,-1)]:
    lo,hi=bounds(x)
    assert lo>0 if sign==1 else hi<0
    rows.append({'x':x,'terms_through':14,'lower':str(lo),'upper':str(hi),'sign':sign,
                 'tail_justification':'alternating series, decreasing absolute terms for n>=14'})
out={'claim':'J1(3)>0 and J1(4)<0, using exact rational arithmetic',
     'definition':'J1(x)=sum_n (-1)^n (x/2)^(2n+1)/(n!(n+1)!)',
     'rows':rows,'verdict':'exact signs only; no physical same-plane-wave pair'}
p=Path(__file__).resolve().parent/'bessel_loop_test.json'
if p.exists():
    raise SystemExit('Existing result is frozen; choose a new version')
p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
