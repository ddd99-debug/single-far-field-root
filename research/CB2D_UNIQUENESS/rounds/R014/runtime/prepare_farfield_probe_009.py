"""Create a separate recorded diagnostic; never alter the earlier trace probe."""
from pathlib import Path
import hashlib,json,datetime
ROOT=Path(__file__).resolve().parents[1]
src=ROOT/'runtime/probe_actual_joint_graph.py'
dst=ROOT/'runtime/probe_actual_farfield_009.py'
old=src.read_text(encoding='utf-8')
edits=[
 ('Fixed actual a=1,b=4 linear diagnostic','Fixed actual a=1,b=4 TWO-ACTUAL-FIELD linear diagnostic'),
 ("DEST=ROOT/'results/coordinator_probe_006'","DEST=ROOT/'results/coordinator_probe_009'"),
 ("'rho':rho}","'qplus':-2j*i/(4*math.pi*h_b),\n          'ff_multiplier':-4j*((-1j)**n)/h_b,\n          'rho':rho}"),
 ("else sum(c*data[int(n-l)]['b'] for l,c in row)","else sum(c*data[int(n-l)]['qplus'] for l,c in row)"),
 ("['q','t','b','rho']","['q','qplus','t','b','rho','ff_multiplier']"),
 ("'check_l2_trace_norm_finite_modes':float(math.sqrt(8*math.pi)*np.linalg.norm(residual)),","'check_l2_trace_norm_finite_modes':float(math.sqrt(8*math.pi)*np.linalg.norm(residual)),\n   'check_l2_full_farfield_finite_modes':float(math.sqrt(2*math.pi)*np.linalg.norm(np.array([data70[n]['ff_multiplier'] for n in range(-80,81)])*residual)),"),
 ("'basis':'Real constant/cos/sin whole-wall controls; actual original-plane q,T,b; all convolutions in the tested output range'","'basis':'Real constant/cos/sin whole-wall controls; BOTH original-plane actual q_minus,q_plus,T; all convolutions in the tested output range'"),
 ("'equation':'W_h + g b = -T; W_n = -H_n(4)/H_n(1) (h q)_n'","'equation':'W_h + g q_plus = -T; W_n = -H_n(4)/H_n(1) (h q_minus)_n. This is the trace-equivalent exact far-field Newton equation, not moving-trace Newton.'"),
 ("'ACTUAL_JOINT_LINEAR_PROBE.json'","'ACTUAL_TWO_FIELD_LINEAR_PROBE.json'"),
 ("'initial_l2_trace_finite_modes':","'fit_norm_note':'Least squares in full outer trace modes; exact zero is equivalent to far-field Newton, finite least squares minima need not agree with a far-field-weighted fit.',\n 'initial_l2_trace_finite_modes':"),
]
new=old
for a,b in edits:
 assert new.count(a)==1,(a,new.count(a))
 new=new.replace(a,b)
assert not dst.exists()
dst.write_text(new,encoding='utf-8')
manifest={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'source':str(src),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
 'destination':str(dst),'destination_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),
 'explicit_replacements':[{'before':a,'after':b} for a,b in edits],
 'original_unchanged':True,'reason':'Test C002 exact q_plus-based equation on the existing a=1,b=4 physical trial outside its tiny-size regime. Uncertified linear diagnostic only.'}
with (ROOT/'runtime/FARFIELD_PROBE_009_PREPARATION.json').open('x',encoding='utf-8') as f:
 json.dump(manifest,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'script':str(dst),'sha256':manifest['destination_sha256']}))
