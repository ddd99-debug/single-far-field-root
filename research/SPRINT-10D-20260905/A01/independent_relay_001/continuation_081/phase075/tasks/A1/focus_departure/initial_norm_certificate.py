"""Exact all-angle finite trial norm and real pairing certificate."""
from norm_support import *
data=json.loads((out/'DEPARTURE_RESPONSE.json').read_text(encoding='utf-8'))
bp,bm=[trialpoly(s) for s in data['base']]
wp,wm=[trialpoly({'coeffs':s}) for s in data['selected_derivative_coeffs']]
ep,em=[trialpoly(s) for s in data['rows'][-1]['shapes']]
b=normpair(bp,bm);w=normpair(wp,wm);lin=normpair(padd(bp,wp),padd(bm,wm));end=normpair(ep,em)
slope=(lin.sq()-b.sq()-w.sq())/2
rem=normpair(padd(ep,pscale(padd(bp,wp),-1)),padd(em,pscale(padd(bm,wm),-1)))
rec={'scope':'all-angle norms and real pairing of exact rational finite trial fields only; actual response controlled by separate whole-wall estimates','current_norm':b.record(),'derivative_trial_norm':w.record(),'linear_trial_norm':lin.record(),'selected_half_J_slope_trial':slope.record(),'endpoint_trial_norm':end.record(),'endpoint_linear_remainder_trial_norm':rem.record()}
(out/'INITIAL_NORM_CERTIFICATE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps(rec,indent=2))
