from fractions import Fraction as F
from pathlib import Path
import json

out = Path(__file__).resolve().parents[1] / 'calculations' / 'OLD_RADIUS_SCOPE_EXACT001.json'
assert not out.exists()
tests=[]
def lt(name,left,right):
    ok=left<right
    tests.append({'name':name,'left':str(left),'right':str(right),'strict_less':ok})
    assert ok,name
lt('old a lower bound exceeds 10^50',10**50,497664*F(8,3)**108)
lt('cubic payment at old a less than 1e-8',F(2560000,497664)/F(8,3)**28,F(1,10**8))
lt('all nonlinear terms at old a less than one',F(1,800)+F(15,28)+F(3,8)+F(1,10**8),F(1))
lt('all-root linear upper bound at pi>3',-F(15,2)*9+1+F(77,8)+4,-F(52))
lt('linear plus full remainder less than -50',-F(423,8)+F(1),-F(50))
lt('new real row defect fits old a', (F(10**27)+77*4*10**11)/10**50+F(5992,10**25),F(1))
lt('old quantitative rank deviation less than 1/64',F(4*10**11,10**50)+F(56,10**25),F(1,64))
lt('actual Newton source center fits old radius',8*(F(132,10**50)+2*(F(4*10**11,10**50)+F(56,10**25))),F(1))
lt('old rank round threshold dominated by current sum term',2816**2,(128*56)**2)
record={'question':'Exact finite constant checks for applying unchanged all-root response estimates to the radius already specified in old author A Lemma4; no radius selected or changed.','arithmetic':'integers and Fraction only','checks':tests,'all_passed':True,'float_or_PDE_scan':False}
with out.open('x',encoding='utf-8',newline='\n') as f:
    json.dump(record,f,indent=2);f.write('\n')
print(json.dumps(record,indent=2))
