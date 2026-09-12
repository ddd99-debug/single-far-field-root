"""Directed-interval nonlinear self-row certificate with full infinite tails.
Uses frozen owned source and JSON from lead's exact first-order certificate.
No verifier, runtime modification, external read, or model call.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json, hashlib, time
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import factorial
BASE=Path('\\\\?\\'+str(Path(__file__).resolve().parent))
source=BASE/'nonlinear_sources/certify_tail_core.py'
ns={'__file__':str(source),'__name__':'owned_interval_kernel'}
# Only definitions and isolated roots: do not rerun or overwrite copied certificate.
exec(compile(source.read_text(encoding='utf-8').split('\nJ=64\n')[0],str(source),'exec'),ns)
R,C,I,rat,up= [ns[k] for k in ['R','C','I','rat','up']]
getcontext().prec=110
data=json.loads((BASE/'nonlinear_sources/TAIL_CORE_CERTIFICATE.json').read_text())
assert data['J']==64 and data['all_assertions_passed']
a=R(*data['a']['bracket']); b=R(*data['b']['bracket'])
# Check source-isolated intervals overlap and certify common unique roots.
assert a.lo<=ns['a'].hi and ns['a'].lo<=a.hi
assert b.lo<=ns['b'].hi and ns['b'].lo<=b.hi
K=64; N=K-1
ja,ya=ns['jy'](a,K+2); jb,yb=ns['jy'](b,K+2)
ha=[C(j,y) for j,y in zip(ja,ya)]; hb=[C(j,y) for j,y in zip(jb,yb)]
ts=[v/u for u,v in zip(ha,hb)]
ts[1]=C(yb[1]/ya[1])
H={z['index']:C(R(*z['enclosure']['re']),R(*z['enclosure']['im']))
   for z in data['H2_through_H65_enclosures']}
H[0]=H[2]; H[1]=H[3]
G=[C(),C()]+[H[l]-H[l+2] for l in range(2,N+1)]
f=[(-l*(l-1)*(H[l]-H[l+2])+2*(2*l+1)*H[l+2]).conj() for l in range(N+1)]
w=lambda l:F(16**l,factorial(l))
tail=D(data['weighted_tail_solution_bound'])
tail=max(tail,(R(H[64].norm())/rat(w(64))).hi,(R(H[65].norm())/rat(w(65))).hi)
# Every l>=64: |H_l|_1<=tail*w_l, |G_l|_1<=2tail*w_l, |f_l|_1<=4l²tail*w_l.
assert F(16,K+1)*F(K+1,K)**5<F(1,3)
assert F(4,K+1)*F(K+1,K)**2<F(1,3)
def padd(a,b):
    v=[C() for _ in range(max(len(a),len(b)))]
    for k,x in enumerate(a):v[k]=v[k]+x
    for k,x in enumerate(b):v[k]=v[k]+x
    return v
def pscale(a,x):return [z*x for z in a]
def pmul(a,b):
    v=[C() for _ in range(len(a)+len(b)-1)]
    for j,x in enumerate(a):
        for k,y in enumerate(b):v[j+k]=v[j+k]+x*y
    return v
def diff(a):return [a[j]*j for j in range(1,len(a))] or [C()]
def conjugate(a):return [z.conj() for z in a]
def integ(a):return sum((z*2/(j+1) for j,z in enumerate(a) if j%2==0),C())
def combine(co,polys):
    result=[C()]
    for z,p in zip(co,polys):result=padd(result,pscale(p,z))
    return result
def legendre(n):
    p=[[C(1)],[C(),C(1)]]
    for l in range(1,n):
        p.append(pscale(padd(pscale([C()]+p[-1],2*l+1),pscale(p[-2],-l)),C(1)/(l+1)))
    return p
P=legendre(N); dd=[diff(diff(p)) for p in P]; S2=[C(1),C(),C(-1)]
d2=lambda l: l*(l-1)*(l+1)*(l+2)//8
phase=[C(1),I,C(-1),-I]
incident=[phase[l%4]*(2*l+1) for l in range(N+1)]
scat=[(f[l]-incident[l]*ja[l])/ha[l] for l in range(N+1)]
rows=[16,20,24]
walls=[]
for radius,jr,hr,mult in [(a,ja,ha,R(1)),(b,jb,hb,R(7))]:
    hp=[hr[l]*l/radius-hr[l+1] for l in range(N+1)]
    jp=[jr[l]*l/radius-jr[l+1] for l in range(N+1)]
    ac=[incident[l]*jp[l]+scat[l]*hp[l] for l in range(N+1)]
    bc=[G[l]*hp[l]/ha[l] for l in range(N+1)]
    gc=[(G[l]*hr[l]/ha[l]).conj() for l in range(N+1)]
    ap=combine(ac,P); bp=pmul(S2,combine(bc,dd)); gp=combine(gc,dd)
    gamma=jr[0] # j1'=j0 at a zero of j1
    gamma_abs=R(min(abs(gamma.lo),abs(gamma.hi)))
    assert gamma.lo>0 or gamma.hi<0
    e=pscale(padd(pmul(conjugate(gp),ap),pmul(gp,bp)),C(2)/C(gamma))
    e=[C(z.im) for z in e]
    # Rigorous sup norms from |P_l|<=1 and |P_l''|<=d2(l).
    ng=sum((R(z.norm())*d2(l) for l,z in enumerate(gc)),R(0)).hi
    na=sum((R(z.norm()) for z in ac),R(0)).hi
    nb=sum((R(z.norm())*d2(l) for l,z in enumerate(bc)),R(0)).hi
    eg=(R(3)*R(tail)*rat(w(K))*K**4*mult).hi
    eb=(R(15)*R(tail)*rat(w(K))*K**5).hi
    ea=(R(30)*R(tail)*rat(w(K))*K**3+R(27)*rat(F(4**K,factorial(K)))*K**2).hi
    ee=(R(2)/gamma_abs*(R(eg)*(R(na)+R(nb))+R(ng)*(R(ea)+R(eb))+R(eg)*(R(ea)+R(eb)))).hi
    hc={}
    for l in rows:
        integral=integ(pmul(pmul(S2,diff(P[l])),e))
        core=integral.re*rat(F(-(2*l+1),2*l*(l+1)))
        err=(R(2*l+1)*R(ee)).hi # safe projection norm bound
        hc[l]=core+R(-err,err)
    walls.append({'h':hc,'core_sup_norms':{'g':str(ng),'A_radial':str(na),'B_radial':str(nb)},
                  'complete_tail_sup_bounds':{'g':str(eg),'A_radial_including_full_plane':str(ea),
                                             'B_radial':str(eb),'self_forcing_e':str(ee)}})
result=[]
for l in rows:
    residual=walls[1]['h'][l]-ts[l].re*walls[0]['h'][l]
    real_inner=residual/ts[l].im
    result.append({'ell':l,'I_l':ts[l].im.ser(),'R_l':residual.ser(),
                   'required_real_inner_coefficient':real_inner.ser()})
    if l==20:
        assert real_inner.lo>D('7e14') and real_inner.hi<D('7.3e14')
        assert residual.lo>D('0.0018') and residual.hi<D('0.002')
        x20_lower=real_inner.lo
# The l=20 real azimuthal-average geometric acceleration also cannot be small.
# Adding the allowable radial first-order homogeneous selfmode changes only
# degree 1 in this azimuthal-average acceleration equation.
inner=walls[0]
full_g=R(inner['core_sup_norms']['g'])+R(inner['complete_tail_sup_bounds']['g'])
full_A=R(inner['core_sup_norms']['A_radial'])+R(inner['complete_tail_sup_bounds']['A_radial_including_full_plane'])
full_B=R(inner['core_sup_norms']['B_radial'])+R(inner['complete_tail_sup_bounds']['B_radial'])
ga=ja[0]
ga_abs=R(min(abs(ga.lo),abs(ga.hi)),max(abs(ga.lo),abs(ga.hi)))
forcing_e_sup=(R(2)/ga_abs*full_g*(full_A+full_B)).hi
forcing_coeff_cap=(R(41)*forcing_e_sup).hi
geometric_square_cap=(R(4)/a*41*full_g*full_g/(ga_abs*ga_abs)).hi
eta20_lower=((R(x20_lower)-R(forcing_coeff_cap))/ga_abs-R(geometric_square_cap)).lo
eta_sup_lower=(R(eta20_lower)/41).lo
assert eta_sup_lower>D('7e13')
geometry={'azimuthal_average_s_eta_degree20_absolute_lower':str(eta20_lower),
          'dimensionless_inner_geometric_acceleration_sup_lower':str(eta_sup_lower),
          'safe_published_lower':'7e13',
          'scope':'Selected first-order representative plus arbitrary real radial homogeneous selfmode; all other directions require parent kernel certificate',
          'full_reduced_self_forcing_e_sup_cap':str(forcing_e_sup),
          'degree20_reduced_H_real_coefficient_cap':str(forcing_coeff_cap),
          'degree20_geometric_square_correction_cap':str(geometric_square_cap)}
out={'verdict':'CERTIFIED_NUMERIC','scope':'Conditional on copied complete first-order certificate; exact nonlinear rows with full plane and infinite tails. Finite magnitude only, not infinite no-range.',
     'precision':getcontext().prec,'retained_modes_through':N,'tail_H_weight_constant':str(tail),
     'inputs_sha256':{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [
         source,BASE/'nonlinear_sources/TAIL_CORE_CERTIFICATE.json',BASE/'nonlinear_sources/FIRST_ORDER_PROOF.md']},
     'walls':[{k:v for k,v in row.items() if k!='h'} for row in walls],
     'rows':result,'geometric_acceleration':geometry,'all_assertions_passed':True,'original_problem_solved':False}
(BASE/'NONLINEAR_INTERVAL_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
