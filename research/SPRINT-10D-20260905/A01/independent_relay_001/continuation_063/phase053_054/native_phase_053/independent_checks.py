from joint_response import *

def radial_derivative(m,r,mu,resp):
    src,c,*_=resp;sn=math.sqrt(max(0,1-mu*mu));answer=1j*mu*cmath.exp(1j*r*mu)
    for (a,b),coef in zip(src,c):
        v=0j
        for cp in m.cos:
            dot=a*sn*cp+b*mu;rr=math.sqrt(max(1e-30,r*r+a*a+b*b-2*r*dot))
            v+=cmath.exp(1j*rr)*(1j*rr-1)*(r-dot)/rr**3
        answer+=coef*v/m.nphi
    return answer

name=sys.argv[1] if len(sys.argv)>1 else 'tangent_c'
x=json.loads((P/(name+'.json')).read_text())['x'];records=[]
for ni,nc,nfi,nfc,nphi in [(48,32,129,101,128),(64,44,161,129,256)]:
    m=Joint(ni=ni,nc=nc,nfi=nfi,nfc=nfc,nout=65,nphi=nphi,reg=1e-17)
    rep=m.report(x,513);resp=m.response(x)
    phase=[]
    for j in range(129):
        u=-1+2*j/128;ra,r=m.radii(x,u);v=m.value(r*math.sqrt(max(0,1-u*u)),r*u,resp);b=radial_derivative(m,r,u,resp)
        if abs(b)<1e-10:phase.append({'mu':u,'critical_sample':True,'value':[v.real,v.imag]});continue
        h=-(v*b.conjugate()).real/abs(b)**2;perp=v+b*h
        # No wall is inferred from pointwise corrections; retain inadmissible steps.
        rr=r+h;nv=m.value(rr*math.sqrt(max(0,1-u*u)),rr*u,resp) if rr>ra else None
        phase.append({'mu':u,'value':[v.real,v.imag],'radial_derivative':[b.real,b.imag],'h':h,'linear_perp_abs':abs(perp),'new_radial_gap':rr-ra,'pointwise_trial_abs':abs(nv) if nv is not None else None})
    # Same coefficients/sources, azimuthal rotations of fixed finite source polygons.
    oldcos=m.cos[:];shifts=[];basevals=m.targets(x,[-1+2*j/64 for j in range(65)],resp)
    for shift in [.125,.25,.5]:
        m.cos=[math.cos(2*PI*(j+.5+shift)/nphi) for j in range(nphi)]
        vals=m.targets(x,[-1+2*j/64 for j in range(65)],resp)
        shifts.append({'fraction_of_azimuth_step':shift,'target_max_change':max(abs(a-b) for a,b in zip(vals,basevals))})
    m.cos=oldcos
    brief={k:v for k,v in rep.items() if not isinstance(v,list)}
    noncritical=[z for z in phase if not z.get('critical_sample')]
    brief.update({'perpendicular_angular_sample_rms':math.sqrt(sum(z['linear_perp_abs']**2 for z in noncritical)/len(noncritical)),'max_radial_step':max(abs(z['h']) for z in noncritical),'min_proposed_radial_gap':min(z['new_radial_gap'] for z in noncritical),'azimuth_shifts':shifts})
    records.append({'report':rep,'pointwise_phase':phase,'brief':brief})
    (P/(name+'_independent.json')).write_text(json.dumps({'x':x,'records':records,'status':'finite floating tests only; no whole-trace norm, actual scattering solution or zero wall certified'},indent=2))
    print(json.dumps(brief),flush=True)
