"""Independent-grid diagnostics of fixed fields; no interval claim in this file."""
import json,math,pathlib
from direct_plane import Model,legendre
from bounded_plane import BoundedModel
from sobolev_plane import SobolevModel
from pole_plane import PoleModel

base=pathlib.Path(__file__).resolve().parent
record={'status':'FLOATING_ONLY','trials':{}}
for name in ['ba','bb','bc','ha','hb','hc','pa2','pb3']:
    old=json.loads((base/('trial_'+name+'.json')).read_text())
    par=old['parameters'];N,M=par['N'],par['M']
    is_pole='y' in old
    is_h='objective' in old or is_pole
    vals=[]
    for Q in [120,240,480,960]:
        if is_pole:
            model=PoleModel(N,M,Q,par['eta'],par['inner_weight']);x=old['y']
        elif is_h:
            model=SobolevModel(N,M,Q,par['eta'],par['inner_weight']);x=old['x']
        else:
            model=BoundedModel(N,M,Q);x=old['x']
        vals.append({'Q':Q,'objective':model.evaluate(x,False)[0]})
    full=model.full if is_pole else model
    xx=model.expand(x) if is_pole else x
    c,a,b=full.unpack(xx)
    maxima=[];argmax=[];arg_bounds=[]
    for side in [0,1]:
        best=(-1,None,None,None)
        amin=math.inf;amax=-math.inf;bmin=math.inf;bmax=-math.inf
        for j in range(4097):
            mu=-1+j/2048;p=legendre(max(N,M),mu)
            ra,rb,_,_=full.radii(a,b,p);r=[ra,rb][side]
            v,_,_=full.field(c,r,mu,p)
            if abs(v)>best[0]:best=(abs(v),j-2048,2048,[v.real,v.imag])
            f=sum(a[i]*p[i] for i in range(N+1));g=sum(b[i]*p[i] for i in range(N+1))
            amin=min(amin,f);amax=max(amax,f);bmin=min(bmin,g);bmax=max(bmax,g)
        maxima.append(best[0]);argmax.append({'numerator':best[1],'denominator':best[2],'value':best[3]})
        arg_bounds=[amin,amax,bmin,bmax]
    # Geometry-only directions are checked separately from potentially huge field coefficients.
    _,rr,jj=model.evaluate(x,True)
    tests=[]
    offset=2*(M+1)-(8 if is_pole else 0)
    for j in [offset,offset+2,offset+N+1,offset+N+3]:
        for eps in [1e-3,1e-4]:
            xp=x[:];xm=x[:];xp[j]+=eps;xm[j]-=eps
            rp=model.evaluate(xp,False)[1];rm=model.evaluate(xm,False)[1]
            fd=[(p-m)/(2*eps) for p,m in zip(rp,rm)]
            col=[row[j] for row in jj]
            err=math.sqrt(sum((p-m)**2 for p,m in zip(fd,col)))
            tests.append({'index':j,'epsilon':eps,'relative_l2_error':err/max(1e-30,math.sqrt(sum(v*v for v in col)))})
    record['trials'][name]={'quadrature':vals,'maxima_grid4097':maxima,'maximizers':argmax,
                           'logistic_argument_ranges_sampled':arg_bounds,'geometry_derivative_checks':tests}
    print(name,vals,maxima,flush=True)
(base/'independent_checks.json').write_text(json.dumps(record,indent=2),encoding='utf8')
