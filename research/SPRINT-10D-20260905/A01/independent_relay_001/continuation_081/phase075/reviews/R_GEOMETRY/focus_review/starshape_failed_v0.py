"""Nonauthor Fraction replay of all 32,768 star-shapedness cells.

No imports from author interval code.  Exact rational arithmetic replaces the
producer's fixed-denominator outward arithmetic.  Polynomial identities, cell
coverage and derivative constants are checked as part of this replay.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import comb, ceil
import json, time

base=Path(__file__).resolve().parent
data=json.loads((base/'inputs/quadrupole_starshape_certificate.json').read_text())
width=json.loads((base/'inputs/quadrupole_width_certificate.json').read_text())
def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]
    return min(p),max(p)
def scalar(x): return Q(x),Q(x)
def bern(co,u):
    v=(1-u[1],1-u[0]);co=co[:]
    while len(co)>1:
        co=[add(mul(v,co[i]),mul(u,co[i+1])) for i in range(len(co)-1)]
    return co[0]
def H_value(mu,weights):
    pp=[Q(1),mu,(3*mu*mu-1)/2,(5*mu**3-3*mu)/2,(35*mu**4-30*mu*mu+3)/8]
    return (1-mu*mu)*sum(Q(w,100)*p for w,p in zip(weights,pp))

start=time.time();results=[]
for n,(c,weights,key,hkey) in enumerate([
    (2,[59,-42,19,1,-11],'frozen_base_plus','H_plus_degree8_Bernstein'),
    (-2,[-59,39,24,-78,35],'frozen_base_minus','H_minus_degree8_Bernstein')]):
    rec=data['records'][n];S=rec['scale_denominator']
    assert S==1<<100
    beta=list(map(Q,width[key]));hh=list(map(Q,width[hkey]))
    assert len(beta)==len(hh)==9
    assert hh==list(map(Q,rec['H_degree8_Bernstein_exact']))
    for j in range(9):
        mu=Q(j-4,4);u=(mu+1)/2
        bval=sum(hh[i]*comb(8,i)*u**i*(1-u)**(8-i) for i in range(9))
        assert bval==H_value(mu,weights)
    qlo=Q(10**20);rlo=qlo;rhi=-qlo;dhi=Q(0);count=0
    for j in range(256):
        mu=(Q(j-128,128),Q(j-127,128))
        u=(Q(j,256),Q(j+1,256))
        for ell in range(64):
            tau=(Q(ell-32,16),Q(ell-31,16))
            co=[add(scalar(6+b),mul(tau,scalar(h))) for b,h in zip(beta,hh)]
            rr=bern(co,u)
            dco=[mul(scalar(4),sub(co[i+1],co[i])) for i in range(8)]
            dr=bern(dco,u)
            cc=scalar(c)
            qq=sub(add(mul(rr,rr),mul(mul(cc,mu),rr)),mul(mul(cc,sub(scalar(1),mul(mu,mu))),dr))
            qlo=min(qlo,qq[0]);rlo=min(rlo,rr[0]);rhi=max(rhi,rr[1]);dhi=max(dhi,abs(dr[0]),abs(dr[1]))
            count+=1
    assert count==16384==rec['cells']
    assert qlo>=Q(rec['Q_lower_numerator'],S)>0
    assert rlo>=Q(rec['radius_lower_numerator'],S)>3
    assert rhi<=Q(rec['radius_upper_numerator'],S)<9
    assert dhi<=Q(rec['radius_mu_derivative_abs_upper_numerator'],S)
    a=Q(rec['radius_lower_numerator'],S);b=Q(rec['radius_upper_numerator'],S)
    m=Q(rec['radius_mu_derivative_abs_upper_numerator'],S);q=Q(rec['Q_lower_numerator'],S)
    numerator=2*(b+2)/a+m*((b+2)/a+2*(b+2)/(a*a))
    denominator=q/(b*(b+2))
    C=ceil(numerator/denominator)
    assert C==rec['origin_radial_eta_Lipschitz_integer']==[112,164][n]
    result={'side':rec['side'],'all_exact_rectangular_cells':count,
      'H_identity_at_9_distinct_rational_points':True,'identity_degree_bound':8,
      'exact_fraction_Q_lower':str(qlo),'exact_fraction_radius_lower':str(rlo),
      'exact_fraction_radius_upper':str(rhi),'exact_fraction_abs_mu_derivative_upper':str(dhi),
      'all_author_bounds_enclose_Fraction_replay':True,
      'radius_lower_exceeds_3_and_upper_below_9':True,
      'author_Lipschitz_ceiling_recomputed':C}
    results.append(result);print(json.dumps(result),flush=True)
out={'role':'Independent author-side mathematical/arithmetic review; no verifier request',
     'arithmetic':'Python Fraction, no author interval imports',
     'cells_replayed':sum(r['all_exact_rectangular_cells'] for r in results),
     'all_passed':True,'records':results,'seconds_noncertificate':time.time()-start}
(base/'INDEPENDENT_STARSHAPE.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
