"""Check the newly transcribed complete scalar table, under pharos compute."""
import json
from pathlib import Path
import sympy as s
root=Path(__file__).resolve().parent
raw=json.loads((root/'max2_round13_ninth_residual.json').read_text())
p=s.symbols('p', positive=True, integer=True)
kap,t,a1,a2=s.symbols('kap t a1 a2')
loc={'p':p,'kap':kap,'t':t,'a1':a1,'a2':a2,'sqrt':s.sqrt}
zeta=s.sqrt(3)/2
P=lambda j:p+j
W=P(1)*P(2)*P(3)*P(4)*P(5)*P(7)*P(8)
R=W/P(3)
Z=P(1)*P(2)*P(3)*P(7)*P(8)
F21=9*p**5+11*p**4+615*p**3+13409*p**2+61944*p+79532
F22=9*p**5+227*p**4+2253*p**3+9953*p**2+16134*p-64
F11=p**6-227*p**5-4971*p**4-38969*p**3-139710*p**2-227492*p-132088
F12=p**4+249*p**3+2821*p**2+10299*p+11830
F13=p**4+42*p**3+337*p**2+732*p-104
checks={}
for eta in [-1,1]:
    D=a2-eta*a1
    v={}
    v['LLLL']=-zeta*kap*p*(p*p+6*p+11)/(3072*W)
    v['LLL']=zeta*kap**3*p*(3*p**3+68*p*p+540*p+1045)/(1536*W)+3*t*v['LLLL']+p*D*(p*p+11)/(384*Z)
    v['LL']=-zeta*kap**5*p*(p**4+39*p**3+337*p*p+465*p-626)/(512*W)+zeta*kap**3*t*p*(5*p*p+93*p+226)/(512*W)+kap**2*p*(eta*a1*F21-a2*F22)/(768*W)+3*t*t*v['LLLL']+p*D*t*(p*p+11)/(128*Z)
    v['L']=zeta*kap**7*p*(p**4+18*p**3+67*p*p-126*p+328)/(512*R)-3*zeta*kap**5*t*p*(p*p+9*p-1)/(256*R)+eta*kap**4*a1*p*F11/(128*W)-kap**4*a2*p*P(7)*(p**3+18*p*p+79*p+82)/(128*P(1)*P(2)*P(3)*P(4)*P(5))+9*zeta*kap**3*t*t*p/(512*R)+kap**2*t*p*(eta*a1*F12-a2*F13)/(128*W)+t**3*v['LLLL']+eta*zeta*kap*a1*a2*p*(p*p+9*p+22)/(8*P(4)*P(5))-zeta*kap*a2*a2*p*P(3)/(16*P(1))+p*D*t*t*(p*p+11)/(128*Z)
    v['I']=p*D*t**3*(p*p+11)/(384*Z)+eta*p*P(1)*P(8)*a1**3/3-eta*p*P(2)*P(3)*a1*a2*a2/2+p*(p-2)*(p-1)*a2**3/6
    v['LLG']=-3*eta*kap*p/(32*P(5)*P(7)*P(8))
    v['LGL']=-eta*kap*p*(3*p+5)/(64*P(1)*P(2)*P(8))
    v['GLL']=eta*kap*p/(16*P(1)*P(2))
    v['LG']=eta*kap*p*(kap*kap*P(4)*P(11)-3*t)/(32*P(5)*P(7)*P(8))+zeta*p*P(4)*(2*a1+eta*a2)/(2*P(5)*P(8))
    v['GL']=-eta*kap**3*p*(p-2)*P(5)/(32*P(1)*P(2)*P(4))+eta*kap*t*p*(p+27)/(64*P(1)*P(2)*P(8))+zeta*a1*p*(p-5)*P(5)/(6*P(1)*P(4))-eta*zeta*a2*p*P(5)/(6*P(1))
    v['G']=zeta*p*t*a1*(p**4+19*p**3+69*p*p-181*p-904)/(6*P(1)*P(4)*P(5)*P(8))-eta*zeta*p*t*a2*(p**3+15*p*p+90*p+188)/(6*P(1)*P(5)*P(8))
    checks[str(eta)]={}
    for word,expr in v.items():
        diff=s.cancel(s.expand(expr-s.sympify(raw[str(eta)]['9'][word],locals=loc)))
        checks[str(eta)][word]=bool(diff==0)
    print(eta,checks[str(eta)],flush=True)
(root/'max2_round13_manuscript_check.json').write_text(json.dumps(checks,indent=2))
assert all(all(v.values()) for v in checks.values())
