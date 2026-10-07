"""Reuse optical identities only as checks of actual geometric C, with point errors."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
code=(p/'minimal_width4_directional_norm_certificate.py').read_text().split('record={')[0]
exec(compile(code,str(p/'minimal_width4_directional_norm_certificate.py'),'exec'),globals())
phys=json.loads((p/'MINIMAL_WIDTH4_PHYSICAL_ENCLOSURES.json').read_text())
def as_i(d):return I(int(d['lo_num']),int(d['hi_num']),True)
def up(d):
 v=as_i(d);return I(v.h,v.h,True)
def rad_err(key):return (as_i(phys[key]).h-as_i(phys[key]).l)/(2*S)
E0=sum((up(r['current_far_error_upper']) for r in phys['side_errors']),I())
EJ=sum((up(r['jacobian_far_error_upper']) for r in phys['side_errors']),I())
CP=up(phys['total_C_point_error']);MC=(4*pi*normpair(pscale(fp,I.rat(1,2)),pscale(fm,I.rat(-1,2))))
cm_pair=pairreal(cp,cm,pscale(fp,I.rat(1,2)),pscale(fm,I.rat(-1,2)))
ck=I(1)/(16*pi*pi)
lm=Cd.i-2*ck*cm_pair
lm_error=CP+2*ck*((EJ/2)*MC+(E0/2)*Cnorm+E0*EJ/4)
lhs=lm.enlarge(lm_error)
rhs=as_i(phys['slope_Re_RJ'])*ck/2
trialdef=lm-pairreal(fp,fm,wp,wm)*ck/2
rec={'scope':'Reused optical derivative identity consistency; no separate attainability theorem','actual_L_M_C_enclosure':lhs.record(),'actual_ck_over2_slope_enclosure':rhs.record(),'trial_A4_defect':trialdef.record(),'both_intervals_strictly_negative':lhs.h<0 and rhs.h<0,'actual_C_is_from_same_real_geometry':True,'point_error_used_not_L2_embedding':True}
(p/'MINIMAL_WIDTH4_OPTICAL_CONSISTENCY.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))
