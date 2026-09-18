import math,json,time,hashlib
from pathlib import Path
from coupled_peak import Coupled,OLD
from nodal_grid import value_derivative
P=Path(__file__).resolve().parent
def inspect(C,y):
    x,c=C.split(y);m=C.model;resp=m.response(x);mus=[-1+2*j/512 for j in range(513)];vi=[];vc=[];vo=[];perp=[]
    for u in mus:
        sn=math.sqrt(max(0,1-u*u));a=m.radii(x,u)[0];rc=m.cr(x,u);r=C.radius(u,c)
        vi.append(m.value(a*sn,a*u,resp));vc.append(m.value(rc*sn,x[14]+rc*u,resp));v,b=value_derivative(m,r,u,resp);vo.append(v)
        if abs(b)>1e-12:perp.append(v-b*(v*b.conjugate()).real/abs(b)**2)
        else:perp.append(v)
    M,V=C.mass(y,resp,40,10)
    original_cos=m.cos[:];angles=[]
    for fraction in [.125,.25,.5]:
        pts=[]
        for j in range(33):
            u=-1+2*j/32;sn=math.sqrt(max(0,1-u*u));a=m.radii(x,u)[0];b=C.radius(u,c);rc=m.cr(x,u)
            pts += [('inner',a*sn,a*u),('target',b*sn,b*u),('common',rc*sn,x[14]+rc*u)]
        baseline=[m.value(r,z,resp) for _,r,z in pts]
        m.cos=[math.cos(2*math.pi*(j+.5-fraction)/m.nphi) for j in range(m.nphi)]
        shifted=[m.value(r,z,resp) for _,r,z in pts];m.cos=original_cos[:]
        angles.append({'grid_fraction':fraction,'max_changes':{name:max(abs(a-b) for (n,_,_),a,b in zip(pts,baseline,shifted) if n==name) for name in ['inner','target','common']}})
    return {'inner_max':max(map(abs,vi)),'common_max':max(map(abs,vc)),'target_max':max(map(abs,vo)),'target_rms_uniform_mu':math.sqrt(sum(abs(z)**2 for z in vo)/len(vo)),'perpendicular_rms':math.sqrt(sum(abs(z)**2 for z in perp)/len(perp)),'mass_quadrature_40_10':M,'volume':V,'geometry_float':C.geometry(y,4097),'azimuthal_shift_diagnostics':angles,'target_values':[[u,z.real,z.imag] for u,z in zip(mus,vo)],'inner_values':[[u,z.real,z.imag] for u,z in zip(mus,vi)],'common_values':[[u,z.real,z.imag] for u,z in zip(mus,vc)],'source':resp[0],'coefficients':[[z.real,z.imag] for z in resp[1]],'config':m.config()}

def compare(C,y0,y1):
    m=C.model;x0,c0=C.split(y0);resp0=m.response(x0);x1,c1=C.split(y1);resp1=m.response(x1);pts=[]
    for j in range(24):
        u=-1+2*(j+.5)/24;lo=max(m.radii(x0,u)[0],m.radii(x1,u)[0])+.05;hi=min(C.radius(u,c0),C.radius(u,c1))-.05
        if hi<=lo:continue
        sn=math.sqrt(1-u*u)
        for q in range(6):
            r=lo+(hi-lo)*(q+.5)/6;w=4*math.pi/24*(hi-lo)/6*r*r
            a=m.value(r*sn,r*u,resp0);b=m.value(r*sn,r*u,resp1);pts.append((w,a,b))
    na=sum(w*abs(a)**2 for w,a,b in pts);nb=sum(w*abs(b)**2 for w,a,b in pts);lam=sum(w*a.conjugate()*b for w,a,b in pts)/na
    relative=math.sqrt(sum(w*abs(b-lam*a)**2 for w,a,b in pts)/nb)
    out=[]
    for j in range(65):
        u=-1+2*j/64;sn=math.sqrt(max(0,1-u*u));a=C.radius(u,c0);b=C.radius(u,c1)
        old=m.value(a*sn,a*u,resp0);oldnew=m.value(b*sn,b*u,resp0);new=m.value(b*sn,b*u,resp1)
        out.append({'mu':u,'old':[old.real,old.imag],'new':[new.real,new.imag],'shape_term':[(oldnew-old).real,(oldnew-old).imag],'response_term':[(new-oldnew).real,(new-oldnew).imag]})
    return {'overlap_points':len(pts),'best_complex_scale':[lam.real,lam.imag],'scale_modulus':abs(lam),'overlap_mass_ratio':nb/na,'relative_non_scaling_defect':relative,'decomposition_on_actual_changed_targets':out,'scope':'Finite overlap quadrature; not a proof of globally scaled fields or of exclusive attenuation/phase cancellation.'}

def run():
    start=time.time();cpb=(P/'COUPLED_PEAK.json').read_bytes();mpb=(P/'MASS_PROBE.json').read_bytes();cp=json.loads(cpb);mp=json.loads(mpb)
    if cp['status']!='FINITE_DIAGNOSTIC_ONLY' or mp['status']!='FINITE_MASS_RETRACTION_DIAGNOSTIC':raise RuntimeError('unfinished input')
    cfg={'ni':64,'nc':44,'nfi':161,'nfc':129,'nout':65,'nphi':256,'reg':1e-17};C=Coupled(config=cfg);initial=[C.seed[j] for j in OLD]+[0.]*(C.L+1)
    points=[('coupled_peak',cp['y'])]
    if mp['best']:points.append(('mass_retracted',mp['best']['y']))
    out={'status':'INDEPENDENT_FINITE_REFITS_NOT_CERTIFICATES','inputs':{'COUPLED_PEAK.json':hashlib.sha256(cpb).hexdigest(),'MASS_PROBE.json':hashlib.sha256(mpb).hexdigest()},'reports':{},'comparisons':{}}
    for name,y in points:
        rep=inspect(C,y);out['reports'][name]=rep;out['comparisons'][name]=compare(C,initial,y)
        print(json.dumps({'name':name,**{k:v for k,v in rep.items() if not isinstance(v,list)},'comparison':{k:v for k,v in out['comparisons'][name].items() if k!='decomposition_on_actual_changed_targets'}}),flush=True)
    out['elapsed']=time.time()-start;(P/'INDEPENDENT.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':run()
