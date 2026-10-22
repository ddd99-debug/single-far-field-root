"""Factor already audited p+9 symbolic expressions; pharos compute only."""
import json
from pathlib import Path
import sympy as s
root=Path(__file__).resolve().parent
raw=json.loads((root/'max2_round13_ninth_residual.json').read_text())
p=s.symbols('p', positive=True, integer=True)
kap,t,a1,a2,eta,delta,b=s.symbols('kap t a1 a2 eta delta b')
loc={'p':p,'kap':kap,'t':t,'a1':a1,'a2':a2,'sqrt':s.sqrt}
group={}
for word in raw['1']['9']:
    pm=[s.sympify(raw[str(e)]['9'][word],locals=loc) for e in [1,-1]]
    unified=s.cancel((pm[0]+pm[1])/2+eta*(pm[0]-pm[1])/2)
    poly=s.Poly(unified,kap,t,a1,a2)
    group[word]=[{'powers':powers,'coefficient':str(s.factor(co))} for powers,co in poly.terms()]
    print(word)
    for term in group[word]:print(' ',term)
(root/'max2_round13_grouped_coefficients.json').write_text(json.dumps(group,indent=2))

# Leading g-jet coefficients in the fully constrained physical-amplitude row.
ap3=3*kap*(p+3)*(p+10)/(16*(p+4)*(p+5)*(p+6))
cp=2*p*(p+4)/(kap*eta*(s.sqrt(3)/2)*(p+3))
transformed=3*p/(4*eta*(s.sqrt(3)/2)*(p+5)*(p+6))
physical=s.factor(transformed-ap3*cp)
print('normalized coefficient of kap^4 g4 in physical row:',physical)
print('normalized coefficient of kap^4 g4 in transformed row:',transformed)
