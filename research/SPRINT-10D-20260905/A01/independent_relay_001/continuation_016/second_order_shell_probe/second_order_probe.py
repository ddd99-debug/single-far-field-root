"""Finite second-order shell diagnostics; not interval or infinite-tail proof.

Run only from/import files in this directory. The original first-order source
is copied byte-for-byte; its exposed copy adds only return-array fields.
"""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from functools import lru_cache
from math import factorial
import argparse
import json
import time
import hashlib
import spectral_diagnostics_exposed as first

HERE=Path(__file__).resolve().parent
C=first.C

def ds(x,digits=45): return format(x,f'.{digits}E')
def cs(z,digits=45): return [ds(z.r,digits),ds(z.i,digits)]
def fd(x): return D(x.numerator)/D(x.denominator)
def pscale(a,s): return [x*s for x in a]
def padd(a,b): return [(a[i] if i<len(a) else C())+(b[i] if i<len(b) else C()) for i in range(max(len(a),len(b)))]
def pmul(a,b):
    ans=[C() for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        if not(x.r or x.i):continue
        for j,y in enumerate(b):
            if y.r or y.i:ans[i+j]=ans[i+j]+x*y
    return ans
def pconj(a):return [x.conj() for x in a]
def pint(a):return sum((x*C(D(2)/D(i+1)) for i,x in enumerate(a) if i%2==0),C())
def pexp(a,mom,shift=0):return sum((x*mom[i+shift] for i,x in enumerate(a)),C())

def exact_legendre(n):
    ps=[[F(1)],[F(0),F(1)]]
    for l in range(1,n):
        z=[F(0)]*(l+2)
        for i,x in enumerate(ps[l]):z[i+1]+=(2*l+1)*x/F(l+1)
        for i,x in enumerate(ps[l-1]):z[i]-=l*x/F(l+1)
        ps.append(z)
    return ps

def dfact(n):
    z=1
    while n>0:z*=n;n-=2
    return z

@lru_cache(None)
def monomial_legendre(m,l):
    if m<l or (m-l)%2:return F(0)
    return F(2*factorial(m),dfact(m-l)*dfact(m+l+1))

@lru_cache(None)
def monomial_u(l,m):
    # U_l=(1-t^2)P_l'=l(l+1)/(2l+1)*(P_{l-1}-P_{l+1}).
    return F(l*(l+1),2*l+1)*(monomial_legendre(m,l-1)-monomial_legendre(m,l+1))

def exact_u(ps,l):
    u=[F(0)]*(l+2)
    c=F(l*(l+1),2*l+1)
    for i,x in enumerate(ps[l-1]):u[i]+=c*x
    for i,x in enumerate(ps[l+1]):u[i]-=c*x
    # Independent exact check against differentiating P_l.
    direct=[F(0)]*(l+2)
    for i in range(1,len(ps[l])):
        direct[i-1]+=i*ps[l][i];direct[i+1]-=i*ps[l][i]
    assert direct==u
    return u

def exp_moments(r,nmax):
    # Stable direct Taylor moments are used in the projection. The independent
    # integration-by-parts recurrence is checked, never assumed stable.
    terms=[C(1)]
    for n in range(1,3000):
        terms.append(terms[-1]*C(0,r)/C(n))
        if terms[-1].norm()<first.EPS/100:break
    else:raise RuntimeError('Taylor moment cap')
    direct=[]
    for m in range(nmax+1):
        direct.append(sum((z*C(D(2)/D(m+n+1)) for n,z in enumerate(terms) if (m+n)%2==0),C()))
    s,c=first.sincos(r);ep=C(c,s);em=C(c,-s)
    recur=[C(2*s/r)]
    for m in range(1,nmax+1):
        recur.append((ep-((-1)**m)*em-m*recur[-1])/C(0,r))
    differences=[(x-y).norm() for x,y in zip(direct,recur)]
    return direct,{'moment_max_degree':nmax,'direct_Taylor_term_count':len(terms),
                   'max_abs_direct_vs_recurrence_difference':ds(max(differences)),
                   'degree_of_max_difference':differences.index(max(differences))}

class Projection:
    def __init__(self,r,lmax,max_n,ps):
        self.r=r
        self.mom,self.mom_check=exp_moments(r,lmax+max_n+5)
        self.kernels={}
        for l in range(1,lmax+1):
            u=exact_u(ps,l)
            pairs=[(n,fd(x)) for n,x in enumerate(u) if x]
            self.kernels[l]=[sum((self.mom[n+m]*x for n,x in pairs),C()) for m in range(max_n+3)]

    def rhs(self,E,Q,q,l):
        polynomial=sum((z.i*fd(monomial_u(l,m)) for m,z in enumerate(Q)),D(0))
        plane=sum((C(0,1)*z*self.kernels[l][m+1] for m,z in enumerate(E)),C()).i
        # b_l is the P_l^1 coefficient of -Im G_1, with P_l^1=-s P_l'.
        return -D(2*l+1)/(2*l*(l+1)*q)*(polynomial+plane)

def angular_polynomial(coeff,ps,derivative=0):
    out=[C() for _ in range(max(1,len(coeff)-derivative))]
    for l,z in enumerate(coeff):
        if l<derivative:continue
        for m in range(derivative,len(ps[l])):
            mult=1
            for j in range(derivative):mult*=m-j
            out[m-derivative]=out[m-derivative]+z*C(fd(ps[l][m])*mult)
    return out

def wall_data(r,ee,cc,ps,lmax,projection):
    n=len(ee)-1
    j,y,h=first.bessel(r,max(lmax,n)+1)
    hp=[-h[1]]+[h[l-1]-(l+1)*h[l]/r for l in range(1,len(h))]
    q=j[0]-2*j[1]/r
    E=angular_polynomial([ee[l]*h[l] for l in range(n+1)],ps,2)
    Er=angular_polynomial([ee[l]*hp[l] for l in range(n+1)],ps,2)
    S=angular_polynomial([cc[l]*h[l] for l in range(n+1)],ps)
    Sr=angular_polynomial([cc[l]*hp[l] for l in range(n+1)],ps)
    s2=[C(1),C(),C(-1)]
    Q=padd(pmul(s2,pmul(pconj(E),Er)),pmul(E,Sr))
    rhs=[None]+[projection.rhs(E,Q,q,l) for l in range(1,lmax+1)]
    # Exact-form current check uses an independent direct polynomial integral.
    mom=projection.mom
    boundary_current=(pexp(Sr,[z.conj() for z in mom])
                      +C(0,1)*pexp(pconj(S),mom,1)
                      +pint(pmul(pconj(S),Sr))
                      +pint(pmul(pmul(s2,s2),pmul(pconj(E),Er)))).i
    defect_poly=padd(pconj(S),pscale(pmul(s2,E),C(-1)))
    defect_flux=(pexp(Sr,[z.conj() for z in mom])
                 +C(0,1)*pexp(defect_poly,mom,1)
                 +pint(pmul(defect_poly,Sr))).i
    local_flux_identity_error=r*r*(boundary_current+q*D(4)/3*rhs[1]-defect_flux)
    delta=[]
    for l in range(n+1):
        e_trace=-l*(l-1)*ee[l]*h[l]+2*(2*l+1)*sum((ee[m]*h[m] for m in range(l+2,n+1,2)),C())
        delta.append(first.phase_coefficient(l)*j[l]+cc[l]*h[l]-e_trace.conj())
    # Parseval for the complete plane trace: normalized measure dt/2.
    tail=D(1)-sum((D(2*l+1)*j[l]*j[l] for l in range(n+1)),D(0))
    if tail<0 and abs(tail)<first.EPS*10000:tail=D(0)
    assert tail>=0
    delta_l2sq=sum((z.norm()**2/D(2*l+1) for l,z in enumerate(delta)),D(0))+tail
    return {'r':r,'q':q,'j':j,'y':y,'h':h,'rhs':rhs,'E':E,'Q':Q,
            'boundary_current':boundary_current,'defect_flux':defect_flux,
            'local_flux_identity_error':local_flux_identity_error,
            'first_order_delta_low_max':max(z.norm() for z in delta[:-2]),
            'first_order_delta_normalized_L2':delta_l2sq.sqrt(),
            'delta_modes':delta,'plane_trace_tail_squared_normalized_L2':tail}

def run_one(a,b,n,lmax,ps,pa,pb,precision):
    start=time.perf_counter()
    first_result=first.free_tail_m02(a,b,n)
    ee=first_result.pop('_all_e_l');cc=first_result.pop('_all_c_l')
    wa=wall_data(a,ee,cc,ps,lmax,pa);wb=wall_data(b,ee,cc,ps,lmax,pb)
    modes=[]
    for l in range(2,lmax+1):
        ya,ja,yb,jb=wa['y'][l],wa['j'][l],wb['y'][l],wb['j'][l]
        ba,bb=wa['rhs'][l],wb['rhs'][l]
        det=ya*jb-yb*ja
        assert det!=0
        vr=(ba*jb-bb*ja)/det;vi=(ya*bb-yb*ba)/det
        v=C(vr,vi);ta=v*wa['h'][l];tb=v*wb['h'][l]
        ss=ya*ya+ja*ja+yb*yb+jb*jb
        cond=(ss+(ss*ss-4*det*det).sqrt())/(2*abs(det))
        residual=max(abs(ta.i-ba),abs(tb.i-bb))
        modes.append({'l':l,'rhs_alpha_beta':[ds(ba),ds(bb)],'v_l':cs(v),
                      'trace_alpha':cs(ta),'trace_beta':cs(tb),
                      'trace_alpha_abs':ds(ta.norm()),'trace_beta_abs':ds(tb.norm()),
                      'det_yj':ds(det),'matrix_2norm_condition_number':ds(cond),
                      'matrix_2norm_condition_log10':ds(cond.log10()),
                      'imaginary_boundary_solve_abs_residual':ds(residual)})
    compat=b*b*wb['q']*wb['rhs'][1]-a*a*wa['q']*wa['rhs'][1]
    current_jump=b*b*wb['boundary_current']-a*a*wa['boundary_current']
    predicted=D(3)/4*(b*b*wb['defect_flux']-a*a*wa['defect_flux'])
    record={'status':'DIAGNOSTIC_ONLY; finite first-order approximant, rounded Decimal, no infinite-tail certificate',
            'precision_digits':precision,'N_enforced':n,'L_second_order_max':lmax,
            'alpha':ds(a,precision-10),'beta':ds(b,precision-10),
            'first_order_native_report':first_result,
            'all_first_order_coefficients_full_precision':{'e_l':[cs(z,precision-10) for z in ee],'c_l':[cs(z,precision-10) for z in cc]},
            'wall_diagnostics':{},
            'resonant_l1':{'rhs_alpha_beta':[ds(wa['rhs'][1]),ds(wb['rhs'][1])],
                           'oriented_r2_q_b_compatibility_defect':ds(compat),
                           'predicted_from_first_order_boundary_defect_flux':ds(predicted),
                           'identity_difference':ds(compat-predicted),
                           'direct_shell_current_jump':ds(current_jump),
                           'scope':'No l=1 solve performed. For an actual full first-order match the compatibility vanishes by Green current conservation; finite trace defect accounts for nonzero values.'},
            'second_order_modes':modes,
            'elapsed_seconds':time.perf_counter()-start,
            'limitations':['No interval bounds.','The original free-tail first-order convergence/tail is unproved.','Finite second-order high-degree growth cannot by itself exclude a smooth infinite first-order solution or a nonlinear family.','Only the central m=1 imaginary equation is solved; real heights require additional modes and pole divisibility.','This is an auxiliary affine illumination homotopy at epsilon=0, not the original physical plane-wave endpoint.']}
    for name,w in [('alpha',wa),('beta',wb)]:
        record['wall_diagnostics'][name]={key:ds(w[key]) for key in ('q','boundary_current','defect_flux','local_flux_identity_error','first_order_delta_low_max','first_order_delta_normalized_L2','plane_trace_tail_squared_normalized_L2')}
    destination=HERE/f'second_order_p{precision}_N{n}.json'
    destination.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    assert destination.stat().st_size<500000
    return record

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--precision',type=int,default=480)
    parser.add_argument('--ns',type=int,nargs='+',default=[16,24,32,36])
    parser.add_argument('--lmax',type=int,default=80)
    args=parser.parse_args()
    assert args.precision>=480 and 2<=min(args.ns) and args.lmax>=max(args.ns)+2
    getcontext().prec=args.precision
    first.EPS=D(10)**(-args.precision+25)
    first.PI=first.pi_value()
    a,b=first.j1root('4.5'),first.j1root('7.7')
    ps=exact_legendre(max(args.lmax+1,max(args.ns)+2))
    pa=Projection(a,args.lmax,max(args.ns),ps);pb=Projection(b,args.lmax,max(args.ns),ps)
    print(json.dumps({'stage':'projection_moments_ready','precision':args.precision,'alpha':pa.mom_check,'beta':pb.mom_check}),flush=True)
    summary={'status':'DIAGNOSTIC_ONLY','precision_digits':args.precision,'moment_crosschecks':{'alpha':pa.mom_check,'beta':pb.mom_check},'runs':[],
             'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    for n in args.ns:
        r=run_one(a,b,n,args.lmax,ps,pa,pb,args.precision)
        brief={'N':n,'elapsed_seconds':r['elapsed_seconds'],'resonant_l1':r['resonant_l1'],
               'first_order_boundary_defect_L2':{k:v['first_order_delta_normalized_L2'] for k,v in r['wall_diagnostics'].items()},
               'selected_trace_alpha_abs':{str(z['l']):z['trace_alpha_abs'] for z in r['second_order_modes'] if z['l'] in (2,3,4,8,12,16,20,24,28,32,36,40,48,56,64,72,80)}}
        summary['runs'].append(brief)
        print(json.dumps(brief),flush=True)
    (HERE/f'SUMMARY_p{args.precision}.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print('SECOND_ORDER_FINITE_DIAGNOSTIC_COMPLETE',flush=True)

if __name__=='__main__':main()
