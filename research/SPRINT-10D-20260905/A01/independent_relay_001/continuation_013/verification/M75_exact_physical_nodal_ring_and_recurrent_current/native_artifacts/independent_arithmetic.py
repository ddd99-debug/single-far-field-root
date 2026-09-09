"""Independent Fraction reconstruction using ODE coefficient recursion and
Euler derivatives of a generating function, not the author's factorial sums
and shifted-moment implementation. Also verifies the entire threshold chain.
"""
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,sys
sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent
SUP=ROOT/'supplied'
def read(name):return json.loads((SUP/name).read_text())
def rat(o):return F(int(o['numerator']),int(o['denominator']))
def euler(terms):
    ans={}
    for (p,s),v in terms.items():
        ans[p,s]=ans.get((p,s),F(0))+p*v
        ans[p+1,s+1]=ans.get((p+1,s+1),F(0))+s*v
    return ans
def value(terms,q):return sum((v*q**p/(1-q)**s for (p,s),v in terms.items()),F(0))
results=[]
for rec in read('sphere_extension_bounds.json')['results']:
    a,r=F(rec['a']),F(rec['radius']);n=rec['finite_terms'];finite=F(0)
    for ell in range(n):
        coeff=[F(1)]
        for m in range(1,ell+1):coeff.append(coeff[-1]*F((2*m-1)*(ell+m)*(ell-m+1),2*m))
        den=sum((c/a**(2*m+2) for m,c in enumerate(coeff)),F(0))
        num=sum((c/r**(2*m+2)*(1+F((m+1)*(2*m+1),1)/r**2 if rec['gradient'] else 1) for m,c in enumerate(coeff)),F(0))
        finite+=(2*ell+1)*num/den
    q=(a/r)**2
    terms={(n+1,1):F(1)};ds=[value(terms,q)]
    for _ in range(3):terms=euler(terms);ds.append(value(terms,q))
    tail=F(rec['exponential_upper'])*(2*ds[1]-ds[0]+((4*ds[3]-4*ds[2]+ds[1])/r**2 if rec['gradient'] else 0))
    total=finite+tail; margin=F(rec['exact_threshold'])-total
    for key,v in [('finite_sum',finite),('tail_upper',tail),('total_upper',total),('positive_margin',margin)]:assert rat(rec[key])==v,(rec['name'],key)
    assert margin>0
    results.append({'name':rec['name'],'all_four_rationals_reconstructed':True,'diagnostic_total':float(total),'diagnostic_margin':float(margin)})
v=read('vortex_certificate_v1.json');d=read('multipoles_v1.json');c=read('complete_certificate_v2.json')
assert d['n']==50 and len(d['coefficients'])==102 and d['a']=='3' and d['c']=='8'
A=[[F(x) for x in row] for row in d['preconditioner']]
an=max(sum(map(abs,row)) for row in A)
bn=max(sum(max(abs(F(x)) for x in item) for item in row) for row in v['B'])
assert an==F(v['preconditioner_norm']) and bn==F(v['jacobian_remainder_norm'])
eta=F(v['boundary_eta'][1]);eps=F(v['node_error'][1]);M=F(v['ellipse_M'][1]);delta=F(d['box_radius']);fn=F(v['preconditioned_center_error'])
assert 102*eps+4*M/F(2**50)<=eta<F('1.656e-12')
assert eps<F('3.228e-15') and M<F(374) and bn<F('.025156') and fn<F('1.383e-14')
E0,E1=84*eta,132*eta
kappa=bn+2*an*E1;mapping=fn+bn*delta+an*E0;det=A[0][0]*A[1][1]-A[0][1]*A[1][0]
for key,val in [('physical_field_error',E0),('physical_gradient_error',E1),('contraction_kappa',kappa),('mapping_error',mapping),('positive_preconditioner_determinant',det)]:assert rat(c[key])==val,key
assert E0<F('1.4e-10') and E1<F('2.2e-10') and kappa<F('.026') and mapping<F('2.6e-7')<delta and det>0
rho,z=map(F,d['center']);radii=[]
for center in (F(-8),F(8)):
    dz=min(abs(z-delta-center),abs(z+delta-center))
    r2=(rho-delta)**2+dz**2
    assert r2>F(18,5)**2
    radii.append({'center':str(center),'min_radius_squared':str(r2)})
# General l <= 100 finite Hankel-polynomial square identity, exact Gaussian
# rational convolution; guards the h^(1) convention and coefficient factors.
polynomial_checks=[]
for ell in range(101):
    poly=[F(factorial(ell+m),factorial(m)*factorial(ell-m)*2**m) for m in range(ell+1)]
    for degree in range(2*ell+1):
        re=F(0);im=F(0)
        for m in range(max(0,degree-ell),min(ell,degree)+1):
            n=degree-m;phase=(m-n)%4;v0=poly[m]*poly[n]
            if phase==0:re+=v0
            elif phase==1:im+=v0
            elif phase==2:re-=v0
            else:im-=v0
        expected=F(factorial(degree)*factorial(ell+degree//2),2**degree*factorial(degree//2)**2*factorial(ell-degree//2)) if degree%2==0 else F(0)
        assert im==0 and re==expected,(ell,degree)
    polynomial_checks.append(ell)
report={'status':'INDEPENDENT_RECONSTRUCTION_PASS','sphere_bounds':results,'coefficient_recursion':'c[l,0]=1; c[l,m]/c[l,m-1]=(2m-1)(l+m)(l-m+1)/(2m)','tail_method':'Euler derivatives of q^(N+1)/(1-q), using j=l+1','all_supplied_rational_fields_reconstructed':True,'positive_square_polynomial_identity_checked_degrees':polynomial_checks,'radius_squared_checks':radii,'diagnostics':{'field_error':float(E0),'gradient_error':float(E1),'contraction_kappa':float(kappa),'mapping_error':float(mapping),'det_A':float(det)},'limits':'Finite identity checks supplement the symbolic all-degree derivation; diagnostic floats are not premises. Decimal endpoint validity is audited in INTERVAL_AUDIT.md.'}
with (ROOT/'INDEPENDENT_ARITHMETIC.json').open('x') as out:json.dump(report,out,indent=2)
print(json.dumps(report,indent=2))
