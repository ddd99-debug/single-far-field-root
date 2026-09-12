from pathlib import Path
import json,time
from dec import D,radial,ev
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
t0=time.time();bad=[]
for a in ['1','3','5','10']:
 for f in ['.5','1.1','2']:
  r=str(D(a)*D(f));v=radial(a,r)
  dat=[ev(a,r,str(D(j)/4),v) for j in range(-8,9)]
  for n,x in enumerate(dat):
   for y in dat[n+1:]:
    xr,xi=map(D,x['U']);yr,yi=map(D,y['U'])
    h=(xr*yi-xi*yr)/(D(y['mu'])-D(x['mu']))
    det=D(x['J'])*D(y['J'])-h*h
    if det<0:bad.append({'a':a,'r':r,'mu1':x['mu'],'mu2':y['mu'],'det':str(det),'J1':x['J'],'J2':y['J'],'offdiag':str(h)})
o={'status':'exploratory finite Pick minor for the actual full series; not proof of global half-plane behavior','seconds':time.time()-t0,'bad_count':len(bad),'negative_minors':bad}
(p/'pick.json').write_bytes(json.dumps(o,indent=2).encode());print(json.dumps({'bad_count':len(bad),'first':bad[:1],'seconds':time.time()-t0},indent=2))
