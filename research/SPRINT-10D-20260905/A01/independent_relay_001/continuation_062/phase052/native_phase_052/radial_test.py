"""Hostile test beyond the finite outer graph: independent pointwise radial
minima of the SAME recomputed response. Numerical minima are not lower bounds.
"""
from response_search import *
name=sys.argv[1] if len(sys.argv)>1 else 'run_a'
d=json.loads((ROOT/(name+'.json')).read_text());x=d['x'];m=Model(d['L'],64,161,65,192,.8,1e-17)
sources,c,ir,qd,cs=m.response(x)
def val(mu,r):return cmath.exp(1j*r*mu)+sum(z*v for z,v in zip(m.row(r,mu,sources),c))
def minimize(mu,l,r):
    gr=(math.sqrt(5)-1)/2;a=r-gr*(r-l);b=l+gr*(r-l);fa=abs(val(mu,a))**2;fb=abs(val(mu,b))**2
    for _ in range(28):
        if fa<fb:r=b;b=a;fb=fa;a=r-gr*(r-l);fa=abs(val(mu,a))**2
        else:l=a;a=b;fa=fb;b=l+gr*(r-l);fb=abs(val(mu,b))**2
    t=(l+r)/2;return t,val(mu,t)
rows=[]
for j in range(17):
    mu=-1+j/8;a=m.radii(x,mu)[0];rr=[a+1+q/10 for q in range(81)];vs=[val(mu,r) for r in rr]
    cand=[(rr[0],vs[0]),(rr[-1],vs[-1])]
    for q in range(1,len(rr)-1):
        if abs(vs[q])<=min(abs(vs[q-1]),abs(vs[q+1])):cand.append(minimize(mu,rr[q-1],rr[q+1]))
    r,v=min(cand,key=lambda z:abs(z[1]));rows.append({'mu':mu,'inner_r':a,'best_r':r,'gap':r-a,'abs':abs(v),'real':v.real,'imag':v.imag,'local_minima_found':len(cand)-2})
    print(json.dumps(rows[-1]),flush=True)
rep=m.report(x,513)
out={'source_geometry':name+'.json','config':{'ns':64,'nfit':161,'nphi':192,'sf':.8,'reg':1e-17},'rows':rows,'range_tested':'inner radius + [1,9]','status':'floating pointwise minima, NOT certified global lower bounds or actual Dirichlet solution','inner_fit_max':max(map(abs,ir)),'qr_min_diag':qd,'scaled_coef_max':cs,'independent':rep}
(ROOT/(name+'_radial.json')).write_text(json.dumps(out,indent=2))
