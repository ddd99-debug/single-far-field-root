from pathlib import Path
from cert2 import js
import json
p=Path(__file__).resolve().parent
data=[]
for l,v in enumerate(js(5,5)):
    lo=v.z[0]-v.r;hi=v.z[0]+v.r
    # The wide rational intervals absorb subtraction rounding as well.
    brackets=[('-0.192','-0.191'),('-0.096','-0.095'),('0.134','0.135'),('0.229','0.230'),('0.187','0.188')]
    from decimal import Decimal as D
    a,b=map(D,brackets[l])
    assert a<lo<hi<b and (b<0 or a>0)
    data.append({'l':l,'rigorous_wide_interval':[str(a),str(b)]})
(p/'split.json').write_bytes(json.dumps({'low_degrees':data,'all_l_ge_5':'j_l(5) >= (5^l/(2l+1)!!) (1-25/(4l+6)) >0 by the alternating decreasing series; no cutoff inference','scope':'Author-only exact split-counterpair applicability test; outside reqv'},indent=2).encode())
print(json.dumps(data,indent=2))
