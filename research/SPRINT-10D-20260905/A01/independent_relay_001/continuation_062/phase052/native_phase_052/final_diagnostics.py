from response_search import *
d=json.loads((ROOT/'peak_c.json').read_text());x=d['x'];L=d['L'];m=Model(L,64,161,65,256,.8,1e-17)
rep=m.report(x,513);sources,c,ir,qd,cs=m.response(x)
# Ring quadrature/azimuth test at fixed coefficients and source positions.
base_cos=m.cos[:];points=[math.cos(PI*j/64) for j in range(65)];base=m.values(x,points,0);tests=[]
for n,shift in [(128,.5),(256,0.),(384,.5)]:
    m.nphi=n;m.cos=[math.cos(2*PI*(j+shift)/n) for j in range(n)]
    vals=[]
    for mu in points:
        r=m.radii(x,mu)[0];vals.append(cmath.exp(1j*r*mu)+sum(a*b for a,b in zip(m.row(r,mu,sources),c)))
    tests.append({'nphi':n,'shift':shift,'max_change_fixed_response':max(abs(a-b) for a,b in zip(vals,base)),'max_trace':max(map(abs,vals))})
m.nphi=256;m.cos=base_cos
# Geometry derivatives and current whole trace, with finite differences as a
# diagnostic of sensitivities. There is no all-mode inverse conclusion.
def peak_eval(xx):
    rr,meta=m.evaluate(xx);n=m.nout
    for j in range(n):
        w=(n*(rr[j]**2+rr[n+j]**2))**1.5;rr[j]*=w;rr[n+j]*=w
    rr[2*n:]=[100*z for z in rr[2*n:]]
    return rr
r=peak_eval(x);grad=[]
for j in range(len(x)):
    xx=x[:];xx[j]+=1e-5;rr=peak_eval(xx);grad.append(sum(a*(b-a)/1e-5 for a,b in zip(r,rr)))
bd=bounds(L);projected=[]
for v,g,(lo,hi) in zip(x,grad,bd):
    projected.append(0. if (v<=lo+1e-10 and g>0) or (v>=hi-1e-10 and g<0) else g)
out={'geometry_source':'peak_c.json','actual_ns':64,'nfit':161,'nphi_base':256,'independent':rep,'ring_quadrature_tests':tests,'finite_peak_gradient':grad,'projected_gradient_inf':max(map(abs,projected)),'status':'diagnostics only: no sup, interval, tail, exact stationary point or actual physical endpoint'}
(ROOT/'FINAL_DIAGNOSTICS.json').write_text(json.dumps(out,indent=2))
print(json.dumps({**out,'independent':{k:v for k,v in rep.items() if 'values' not in k}},indent=2))
