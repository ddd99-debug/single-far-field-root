from tangent_axial import Joint
from joint_response import *
# Import the sharper actual axial geometry class explicitly after wildcard import.
from tangent_axial import Joint as AxialJoint
x=json.loads((P/'tangent_c.json').read_text())['x'];m=AxialJoint();r,base=m.evaluate(x);cols=[];dm=[];dv=[];h=2e-5
for j in range(len(x)):
    xp=x[:];xm=x[:];xp[j]+=h;xm[j]-=h;rp,mp=m.evaluate(xp);rn,mn=m.evaluate(xm)
    cols.append([(a-b)/(2*h) for a,b in zip(rp,rn)]);dm.append((math.log(mp['mass'])-math.log(mn['mass']))/(2*h));dv.append((math.log(mp['volume'])-math.log(mn['volume']))/(2*h))
H=[[sum(a*b for a,b in zip(c,d)) for d in cols] for c in cols];g=[sum(a*b for a,b in zip(c,r)) for c in cols];n=len(x);trials=[]
for lam in [.001,.01,.1,1.]:
    mat=[[H[i][j]+(lam*max(1,H[i][i]) if i==j else 0) for j in range(n)]+[dm[i],dv[i]] for i in range(n)]
    mat += [dm+[0.,0.],dv+[0.,0.]];sol=solve_real(mat,[-v for v in g]+[0.,0.]);dx=sol[:n]
    for cap in [.03,.1]:
        alpha=min(1.,cap/max(1e-30,max(map(abs,dx))));xx=[a+alpha*b for a,b in zip(x,dx)];geom=m.geometry(xx)
        if geom['separation_bound_float']<.25:trials.append({'lambda':lam,'cap':cap,'rejected':'geometry','geometry':geom});continue
        rr,new=m.evaluate(xx);pred=[v+alpha*sum(col[i]*dx[j] for j,col in enumerate(cols)) for i,v in enumerate(r)]
        massratio=new['mass']/base['mass'];volratio=new['volume']/base['volume'];useful=(new['target_max']<base['target_max'] and new['target_rms']<base['target_rms'] and .98<massratio<1.02 and .99<volratio<1.01)
        row={'lambda':lam,'cap':cap,'x':xx,'unscaled_direction_inf':max(map(abs,dx)),'step_scale':alpha,'predicted_cost':sum(v*v for v in pred),'actual_cost':sum(v*v for v in rr),'prediction_error':math.sqrt(sum((a-b)**2 for a,b in zip(rr,pred))),'mass_ratio':massratio,'volume_ratio':volratio,'improves_both_with_mass_volume':useful,'meta':new,'geometry':geom}
        trials.append(row);print(json.dumps(row),flush=True)
        (P/'RELEASE.json').write_text(json.dumps({'x':x,'baseline':base,'trials':trials,'scope':'finite local bound-release test; no accepted physical solution'},indent=2))
(P/'RELEASE.json').write_text(json.dumps({'x':x,'baseline':base,'trials':trials,'gradient_inf':max(map(abs,g)),'scope':'finite local bound-release test; no accepted physical solution'},indent=2))
