"""Independent exact binding of scalar D9 to full polynomial G iterates.
Run only through pharos compute DEFAULT. No asymptotic conclusion from data.
"""
from pathlib import Path
from fractions import Fraction
import math
import json

base=Path(__file__).with_name('max2_round10_complement_probe.py')
ns={}
exec(compile(base.read_text().split('starts={',1)[0],str(base),'exec'),ns)
E,ev,inverse=ns['E'],ns['ev'],ns['inverse']
v=[Fraction(1)]
for j in range(1,21):
    value=Fraction(j+1)
    for s in range(1,j+1):
        a=Fraction(math.prod(range(6*j-6*s+5,6*j-3*s+5)),math.factorial(3*s+1))
        value-=a*v[j-s]
    v.append(value)
    w=(-1)**j*value
    previous=(-1)**(j-1)*v[j-1]
    assert 6*j**3*previous<=w<=11*j**3*previous

p=inverse({0:E(Fraction(1,2)),2:E(Fraction(1,2))},4)
d=4
checks=[]
for h in range(61):
    if h%3==0:
        j=h//3
        target=d+2
        ip={a+1:q/(4*(a+1)*(target-1-a)) for a,q in p.items()}
        # target divisible by6, hence cos(target*alpha)=1.
        tau=ev(ip,target,True)-ev(ip,target)
        actual=tau*(4*(d+1)*((-1)**h))
        expected=E(Fraction(9,8)*Fraction(1,4**(3*j))*v[j]/math.factorial(6*j+4))
        assert not(actual-expected), (j,actual.dump(),expected.dump())
        checks.append({'j':j,'degree':d,'exact_match':True,'v_j':str(v[j])})
    if h<60:
        d+=2
        p=inverse(p,d)

out={'status':'PASS_FINITE_EXACT_IDENTITY_CHECK','checks':checks,
     'claim_limit':'21 exact coefficient matches, not a substitute for the written all-j proof'}
target_path=Path(__file__).with_suffix('.json')
target_path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'count':len(checks),'output':str(target_path),
                  'first_four_v':[str(x) for x in v[:4]]},indent=2))
