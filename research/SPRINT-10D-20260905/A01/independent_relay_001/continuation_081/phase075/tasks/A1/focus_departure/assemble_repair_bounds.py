from interval_support import *
d=json.loads((out/'REPAIR_RESPONSE.json').read_text(encoding='utf-8'))
w=json.loads((out/'REPAIR_WALL_CERTIFICATE.json').read_text(encoding='utf-8'))['records']
n=json.loads((out/'REPAIR_NORM_CERTIFICATE.json').read_text(encoding='utf-8'))
old=json.loads((out.parent/'CURRENT_WALL_CERTIFICATE.json').read_text(encoding='utf-8'))['records'][2:]
assert len(w)==4
def read_i(r):return I(int(r['lo_num']),int(r['hi_num']),True)
def upper(r):return I(0,int(r['hi_num']),True)
base_b=[upper(r['sup_value']) for r in old];base_b1=[upper(r['sup_dmu']) for r in old]
Ebase=512*sum((I.rat(40,29)*a+8*b for a,b in zip(base_b1,base_b)),I())
Eder=I()
for side in range(2):
 H=max(abs(Fraction(v)) for v in d['eta_rational'][side*9:(side+1)*9])
 Eder=Eder+8192*(upper(w[side]['sup_value'])+dec(str(H))*(I.rat(45,29)*base_b1[side]+7*base_b[side]))
Eend=512*sum((I.rat(40,29)*upper(r['sup_dmu'])+8*upper(r['sup_value']) for r in w[2:]),I())
bn=read_i(n['current_norm']);wn=read_i(n['derivative_trial_norm']);en=read_i(n['endpoint_trial_norm']);ln=read_i(n['linear_trial_norm']);rn=read_i(n['endpoint_linear_remainder_trial_norm']);sn=read_i(n['selected_half_J_slope_trial'])
pair_error=Ebase*wn+(bn+Ebase)*Eder
actual={'current_norm':bn.enlarge(Ebase),'derivative_norm':wn.enlarge(Eder),'J_prime':2*sn.enlarge(pair_error),'linear_norm':ln.enlarge(Ebase+Eder),'endpoint_norm':en.enlarge(Eend),'nonlinear_remainder_norm':rn.enlarge(Ebase+Eder+Eend)}
actual['norm_increase']=actual['endpoint_norm']-actual['current_norm'];actual['J_increase']=actual['endpoint_norm'].sq()-actual['current_norm'].sq()
def between(z,a,b):return z.l>dec(a).h and z.h<dec(b).l
checks={'current_norm_14_95_to_14_98':between(actual['current_norm'],'14.95','14.98'),'actual_initial_descent_Jprime_minus19_to_minus18_5':between(actual['J_prime'],'-19','-18.5'),'actual_failed_endpoint_15_4_to_15_55':between(actual['endpoint_norm'],'15.4','15.55'),'actual_remainder_4_1_to_4_25':between(actual['nonlinear_remainder_norm'],'4.1','4.25'),'actual_norm_increase_gt_0_4':actual['norm_increase'].l>dec('.4').h,'actual_J_increase_gt12':actual['J_increase'].l>I(12).h}
result={'scope':'Complete actual physical repair departure via whole-wall certificates plus exact all-angle integrals and proved PDE error bounds. Not zero or global obstruction.','errors':{'current':Ebase.record(),'derivative':Eder.record(),'endpoint':Eend.record(),'half_J_pairing':pair_error.record()},'actual':{k:v.record() for k,v in actual.items()},'checks':checks}
initial_path=out/'INITIAL_ENDPOINT_PLUS_CERTIFICATE.json'
if initial_path.exists():
 iw=json.loads(initial_path.read_text(encoding='utf-8'))['records'][0]
 inn=json.loads((out/'INITIAL_NORM_CERTIFICATE.json').read_text(encoding='utf-8'))
 Ei=512*sum((I.rat(40,29)*upper(r['sup_dmu'])+8*upper(r['sup_value']) for r in [iw,w[3]]),I())
 ni=read_i(inn['endpoint_trial_norm']).enlarge(Ei)
 result['initial_failed_departure']={'endpoint_error':Ei.record(),'actual_norm':ni.record(),'actual_increase':(ni-actual['current_norm']).record(),'check_actual_norm_gt15_1':ni.l>dec('15.1').h,'check_actual_increase_gt_0_1':(ni-actual['current_norm']).l>dec('.1').h}
(out/'ACTUAL_REPAIR_BOUNDS.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
if not all(checks.values()):raise SystemExit(2)
