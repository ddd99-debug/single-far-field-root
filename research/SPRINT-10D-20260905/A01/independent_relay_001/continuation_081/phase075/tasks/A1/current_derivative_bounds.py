from interval_support import *
d=json.loads((out/'CURRENT_RESPONSE.json').read_text())
w=json.loads((out/'CURRENT_WALL_CERTIFICATE.json').read_text())['records']
n=json.loads((out/'CURRENT_NORM_CERTIFICATE.json').read_text())
assert len(w)>=2 and [v['mode'] for v in w[:2]]==['derivative','derivative']
def load_i(rec):return I(int(rec['lo_num']),int(rec['hi_num']),True)
base_b=[I.rat(13,10**13),I.rat(75,10**12)];base_b1=[I.rat(18,10**10),I.rat(119,10**9)]
Eb=512*sum((I.rat(40,29)*a+8*b for a,b in zip(base_b1,base_b)),I())
Ew=I()
for s in range(2):
 H=max(abs(Fraction(v)) for v in d['eta_rational'][9*s:9*(s+1)])
 Ew=Ew+8192*(I(0,int(w[s]['sup_value']['hi_num']),True)+dec(str(H))*(I.rat(45,29)*base_b1[s]+7*base_b[s]))
bn=load_i(n['current_norm']);wn=load_i(n['derivative_trial_norm']);sl=load_i(n['selected_half_J_slope_trial']);err=Eb*wn+(bn+Eb)*Ew;J=2*sl.enlarge(err)
rec={'scope':'complete current physical directional derivative, analytic PDE propagation and exact whole-wall/all-angle arithmetic; author result pending independent review','base_error':Eb.record(),'derivative_error':Ew.record(),'current_norm':bn.enlarge(Eb).record(),'current_derivative_norm':wn.enlarge(Ew).record(),'J_prime':J.record(),'check_minus6_to_minus5_7':J.l>I(-6).h and J.h<I.rat(-57,10).l}
(out/'CURRENT_DERIVATIVE_BOUNDS.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2));assert rec['check_minus6_to_minus5_7']
