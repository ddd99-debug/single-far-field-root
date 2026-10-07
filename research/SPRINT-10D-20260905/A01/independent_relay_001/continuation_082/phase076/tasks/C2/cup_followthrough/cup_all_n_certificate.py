"""Exact finite identity certificate; validity uses the proved rational-degree bound."""
from cup_resonance import P,T,L,run
from fractions import Fraction as Q
import json

rows=[]
for n in range(4,69,4):
    N=(n+1)*(n+3)
    expected=n*(P(-Q(133,120))+T+(P(Q(7,8))-P(Q(7,24*N)))*T**2+(9*T-7)*L/(6*N))
    actual=run(n)
    assert actual.c==expected.c,(n,actual,expected)
    rows.append({'n':n,'coefficient_identity':True})
    print('Exact full polynomial identity at n=',n,': PASS',flush=True)
print('All 17 exact rational parameter-polynomial rows agree.')
print('All-n inference requires the separate proof that D(n)*defect has degree <=16,')
print('where D=(n+1)^4(n+2)^4(n+3)^4; this program is not the degree-bound proof.')
with open(__file__.replace('.py','.json'),'w',encoding='utf8') as f:json.dump({'rows':rows,'sample_count':17,'degree_bound':16,'denominator':'(n+1)^4(n+2)^4(n+3)^4'},f,indent=2)
