from fractions import Fraction as F
from pathlib import Path
import datetime,json
R=Path(__file__).resolve().parents[1]
t=F('3.26');n=F('12.5');dm=F('4.6');dp=F('8.621');ds=F('4.85')
a=dm*t*t-2*ds*t-2*dp
b=dm*n*n-(1+2*dp+2*ds*t)*n-dp*t*t
assert a>0 and b>0
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_EXACT_QUADRATIC_CHECK_ONLY','tangent_quadratic':str(a),'exterior_quadratic':str(b),'inverse_norm_upper':str(1+n),'continuous_Rellich_premises':'Explicit in companion proof; not proved by arithmetic','all_positive':True}
p=R/'results/COORDINATOR_DIRECT_INVERSE_ADDENDUM_013.json';assert not p.exists()
p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8');print(json.dumps(out))
