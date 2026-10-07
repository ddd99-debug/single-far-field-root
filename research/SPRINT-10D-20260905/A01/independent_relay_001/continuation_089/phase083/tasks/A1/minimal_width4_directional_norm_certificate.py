"""Exact all-angle trial J,C,linear error and finite nonlinear remainder.
Physical discrepancy is bounded separately by derivative_certificate.py and A2.
"""
from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent;A2=OUT.parent/'A2'
src=OUT/'minimal_width4_angular_arithmetic.py'
exec(compile(src.read_text(encoding='utf-8'),str(src),'exec'),globals());out=OUT
fixture=json.loads((OUT/'MINIMAL_WIDTH4_INPUT.json').read_text())
cur={s:{'control':d['current_control'],'coeffs':d['current_coeffs']} for s,d in fixture['sides'].items()}
upd={'new_response':{s:{'control':d['new_control'],'coeffs':d['new_coeffs']} for s,d in fixture['sides'].items()}}

def linpoly(side):
 co=[C(dec(z[0]),dec(z[1])) for z in fixture['sides'][side]['selected_derivative_coeffs']]
 return pcomb(Ps,[c*cip(-(n+1))/ha[n] for n,c in enumerate(co)])
fp=trialpoly(cur['plus']);fm=trialpoly(cur['minus']);wp=linpoly('plus');wm=linpoly('minus')
np=trialpoly(upd['new_response']['plus']);nm=trialpoly(upd['new_response']['minus'])
def pairreal(xp,xm,yp,ym):
 diag=integ(pmul(xp,[v.conj() for v in yp])).r+integ(pmul(xm,[v.conj() for v in ym])).r
 cross=(e4*osc(pmul(xp,[v.conj() for v in ym]))).r+(e4*osc(pmul(yp,[v.conj() for v in xm]))).r
 return 2*pi*(diag-cross)*(4*pi)*(4*pi)
cp=pscale(wp,I.rat(1,2));cm=pscale(wm,I.rat(-1,2))
lp=padd(fp,wp);lm=padd(fm,wm)
rp=padd(np,pscale(lp,-1));rm=padd(nm,pscale(lm,-1))
forward=lambda x:sum(x,C())*4*pi
Jd=forward(padd(wp,pscale(wm,-1)));Cd=forward(padd(cp,pscale(cm,-1)))
Rnorm=4*pi*normpair(fp,fm);Jnorm=4*pi*normpair(wp,wm);Cnorm=4*pi*normpair(cp,cm)
record={'scope':'EXACT trial values including all angles and forward point; actual physical enclosures require certified field/source errors','Rnorm':Rnorm.record(),'Jnorm':Jnorm.record(),'Cnorm':Cnorm.record(),'linear_residual_norm':(4*pi*normpair(lp,lm)).record(),'nonlinear_remainder_norm':(4*pi*normpair(rp,rm)).record(),'slope_Re_RJ':pairreal(fp,fm,wp,wm).record(),'C_R_pairing':pairreal(cp,cm,fp,fm).record(),'J_forward_real':Jd.r.record(),'J_forward_imag':Jd.i.record(),'C_forward_real':Cd.r.record(),'C_forward_imag':Cd.i.record(),'eta_convention':'exact decimal endpoint minus exact decimal start','input_hashes':{str(p.name):hashlib.sha256(p.read_bytes()).hexdigest() for p in [src,OUT/'MINIMAL_WIDTH4_INPUT.json']}}
(OUT/'MINIMAL_WIDTH4_DIRECTIONAL_NORMS.json').write_text(json.dumps(record,indent=2));print(json.dumps(record),flush=True)
