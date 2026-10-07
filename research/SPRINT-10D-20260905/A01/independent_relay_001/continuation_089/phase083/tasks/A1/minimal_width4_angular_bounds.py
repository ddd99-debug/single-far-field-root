"""Exact H2 norms and full physical angular-tail bounds for the selected J/C."""
from pathlib import Path
import json,hashlib,math
p=Path(__file__).resolve().parent
src=p/'minimal_width4_directional_norm_certificate.py'
angular_directional_source=src
code=src.read_text(encoding='utf-8').split('record={')[0]
exec(compile(code,str(src),'exec'),globals())
phys=json.loads((p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').read_text())
def ii_record(d):
    sh=P-d['denominator_power_two'];assert sh>=0
    return I(int(d['lo_num'])<<sh,int(d['hi_num'])<<sh,True)
def upper(d):
    u=ii_record(d);return I(u.h,u.h,True)
EJ=sum((upper(r['jacobian_far_error_upper']) for r in phys['side_errors']),I())
def deriv(a):return [v*n for n,v in enumerate(a)][1:]
def helmholtz_sphere(a,s):
    da=deriv(a);dda=deriv(da)
    aa=padd(padd(dda,pscale(da,2*s)),pscale(a,s*s))
    bb=padd(da,pscale(a,s))
    return padd(padd(a,pscale(pmul([C(1),C(),C(-1)],aa),-1)),pmul([C(),C(2)],bb))
for r in range(len(mom),2*(N+2)+1):
    v=sum((tm.scale(I.rat(2,r+m+1)) for m,tm in enumerate(terms) if (r+m)%2==0),C())
    mom.append(C(v.r.enlarge(2*etail),v.i.enlarge(2*etail)))
def poly_norm(a):return (2*pi*integ(pmul(a,[v.conj() for v in a])).r).sqrt()*4*pi
rows=[]
for name,a,b,err in [('J',wp,wm,EJ),('C',cp,cm,EJ/2)]:
    h2=normpair(helmholtz_sphere(a,C(0,-2)),helmholtz_sphere(b,C(0,2)))*4*pi
    eh2=err*I.rat(5862,16)
    pn=poly_norm(a)+poly_norm(b)
    tails=[]
    for M in [16,32,64]:
        cutoff=N+M
        eps=I.rat(8*2**(M+1),math.factorial(M+1))
        trialtail=eps*pn
        physicaltail=trialtail+eh2/I(1+(cutoff+1)*(cutoff+2))
        tails.append({'global_angular_cutoff':cutoff,'trial_translation_tail_upper':trialtail.record(),'actual_tail_upper':physicaltail.record()})
    rows.append({'quantity':name,'trial_H2_norm':h2.record(),'H2_error_upper':eh2.record(),'actual_H2_norm':h2.enlarge(eh2).record(),'tails':tails})
record={'scope':'Actual complete J/C H2 and omitted global angular tails, including all physical feedback; f=4pi FF1, k-normalized1. All norms divide by original k.','spectral_H2_convention':'sum_lm(1+l(l+1))^2|f_lm|^2','proof':'H2 response constant5862 versus L2 constant16 applied to the same explicit trace-discrepancy bound, not an arbitrary L2-to-H2 implication; translation Taylor truncation of exp(plusminus2imu) has sup error<=8*2^(M+1)/(M+1)!, so degree96+M trial projection error is at most that factor times summed local polynomial L2 norms. Physical error tail uses its H2 norm divided by1+(L+1)(L+2).','records':rows,'input_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [angular_directional_source,p/'minimal_width4_angular_arithmetic.py',p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json',p/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json']}}
(p/'MINIMAL_WIDTH4_ANGULAR_BOUNDS.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))
