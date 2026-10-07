from pathlib import Path
import json,time
from dec import D,radial,ev
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
t0=time.time();out=[]
for a in ['1','3','5']:
 for f in ['.5','1.1','2']:
  r=str(D(a)*D(f));v=radial(a,r)
  for mu in ['-3','-2','-1.2','1.2','2','3']:
   q=ev(a,r,mu,v)
   if D(q['J'])<0:out.append(q)
o={'status':'actual analytically continued angular field; mu outside [-1,1] is not a physical spatial point; high precision only','seconds':time.time()-t0,'negative_tests':out}
(p/'hb.json').write_bytes(json.dumps(o,indent=2).encode());print(json.dumps({'negative_count':len(out),'first':out[:1],'seconds':time.time()-t0},indent=2))
