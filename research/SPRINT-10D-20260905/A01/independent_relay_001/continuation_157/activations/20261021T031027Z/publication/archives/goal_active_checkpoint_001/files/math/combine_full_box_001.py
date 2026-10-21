"""Exact full-box physical margin assembly; refuses incomplete surface data."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib,math,datetime
O=Path(__file__).resolve().parent
def read(n):return json.loads((O/n).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rat(x):return [x.numerator,x.denominator]
def hfrac(x):return F(int(x[0],16),int(x[1],16))
def sqrt_upper(x):
    den=2**100;m=math.isqrt(x.numerator*den*den//x.denominator)+1;y=F(m,den)
    assert y*y>x;return y
def main():
    s=read('FREQUENCY_SURFACE_ENCLOSURE_001.json')
    assert s['complete_stripes']==192 and s['total_nodes']==3538944
    assert s['log_sha256']==sha(O/'FREQUENCY_SURFACE_RUN_001.jsonl')
    assert s['driver_sha256']==sha(O/'run_frequency_surface_001.py')
    assert s['benchmark_sha256']==sha(O/'FREQUENCY_STRIPE_BENCHMARK_001.jsonl')
    rows=[json.loads(r) for r in (O/'FREQUENCY_SURFACE_RUN_001.jsonl').read_text().splitlines()]
    assert len(rows)==193 and rows[0]['event']=='START'
    expected=[(a,sg,j) for a in range(3) for sg in (-1,1) for j in range(32)]
    assert [(r['axis'],r['sign'],r['stripe']) for r in rows[1:]]==expected
    maxima=[max(F(float.fromhex(r['maxima_hex'][j])) for r in rows[1:]) for j in range(3)]
    assert maxima==[F(float.fromhex(v)) for v in s['node_maxima_hex']]
    a=read('FREQUENCY_ANALYTIC_001.json');audit=read('FREQUENCY_IEEE_AUDIT_001.json')
    assert s['input_sha256']==a['input_sha256']==audit['input_sha256']==sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json')
    assert s['evaluator_sha256']==audit['evaluator_sha256']==sha(O/'frequency_surface_evaluator_001.py')
    assert audit['script_sha256']==sha(O/'audit_frequency_surface_001.py')
    assert audit['chart_trig_source_sha256']==sha(O/'certify_surface_002.py')
    assert audit['ball_audit_source_sha256']==sha(O/'audit_ieee_002.py')
    assert a['script_sha256']==sha(O/'check_frequency_analytic_001.py')
    leb=read('LEBESGUE24_001.json');assert F(*leb['uniform_upper'])<F(16,5)
    assert leb['script_sha256']==sha(O/'check_lebesgue24_001.py')
    e0=F(1,10**6);e1=F(1,10**4)
    assert hfrac(audit['value_error_hex'])<e0 and hfrac(audit['derivative_error_hex'])<e1
    E0=F(*a['spatial_E0']);E1=F(*a['spatial_E1'])
    V=F(*a['frequency_value_tail']);W=F(*a['frequency_derivative_tail'])
    m0=maxima[0]+e0;mu=maxima[1]+e1;mv=maxima[2]+e1
    G=F(61,10)*m0+F(17,5)*(E0+V)
    T=F(17,5)*(F(61,10)*sqrt_upper(mu*mu+mv*mv)+F(17,5)*sqrt_upper(F(2))*(E1+W))
    point=read('FREQUENCY_POINT_CERTIFICATE_002.json')
    assert point['input_sha256']==s['input_sha256']
    assert point['recombiner_sha256']==sha(O/'recombine_frequency_point_002.py')
    assert point['corrected_audit_sha256']==sha(O/'FREQUENCY_POINT_AUDIT_003.json')
    assert point['corrected_audit_script_sha256']==sha(O/'audit_frequency_point_003.py')
    assert point['original_certificate_sha256']==sha(O/'FREQUENCY_POINT_CERTIFICATE_001.json')
    for n,digest in point['artifact_sha256'].items():assert sha(O/n)==digest
    assert F(*point['real_lower'])>F(4,5)
    sharp=read('WEIGHTED_KERNEL_CHECK_003.json')
    assert sharp['script_sha256']==sha(O/'check_weighted_kernel_003.py')
    for n,digest in sharp['coordinator_dependencies'].items():assert sha(O.parents[1]/'data/c157.coordinator'/n)==digest
    error=F(35,2)*G+F(5,4)*T;margin=F(4,5)-error
    assert margin>0,'Complete continuous bound does not pay a positive full-box margin.'
    advertised=F((1000*margin).numerator//(1000*margin).denominator,1000)
    assert 0<advertised<margin
    deps=['FREQUENCY_SURFACE_ENCLOSURE_001.json','FREQUENCY_SURFACE_RUN_001.jsonl','run_frequency_surface_001.py',
          'FREQUENCY_STRIPE_BENCHMARK_001.jsonl','benchmark_frequency_stripe_001.py','frequency_surface_evaluator_001.py',
          'FREQUENCY_FIELD_EXACT_INPUT_005.json','FREQUENCY_ANALYTIC_001.json','check_frequency_analytic_001.py',
          'FREQUENCY_IEEE_AUDIT_001.json','audit_frequency_surface_001.py','LEBESGUE24_001.json','check_lebesgue24_001.py',
          'FREQUENCY_POINT_CERTIFICATE_002.json','FREQUENCY_POINT_AUDIT_003.json','audit_frequency_point_003.py',
          'recombine_frequency_point_002.py','FREQUENCY_CERTIFICATE_PROOF_001.md',
          'WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md','WEIGHTED_KERNEL_CHECK_003.json','check_weighted_kernel_003.py',
          'PHYSICAL_PREPARATION.md','SURFACE_CERTIFICATE_PROOF.md']
    rec=dict(status='AUTHOR_FULL_ORIGINAL_BOX_CERTIFICATE_CANDIDATE_PENDING_INDEPENDENT_REVIEW',
             at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             original_geometry='sum_j(x_j^4+x_j^2)<1',incidence='exp(i*k*x1), coefficient1, d=e1',
             rho_interval=[[19,25],[77,100]],k_interval=[[16,1],[65,4]],
             kappa_cover=[[304,25],[1001,80]],observation_family=['x0=r_*e2'],
             conclusion='Re U_(rho K)(x0;k,e1)>advertised_strict_margin uniformly; full far fields unequal',
             G_upper=rat(G),T_upper=rat(T),finite_approximant_real_lower=[4,5],
             full_physical_error=rat(error),strict_margin=rat(margin),advertised_strict_margin=rat(advertised),
             diagnostic=dict(G=float(G),T=float(T),error=float(error),margin=float(margin)),
             node_maxima=[rat(v) for v in maxima],evaluation_allowances=[rat(e0),rat(e1),rat(e1)],
             interpolation_errors=[rat(E0),rat(E1)],frequency_tails=[rat(V),rat(W)],
             artifact_sha256={n:sha(O/n) for n in deps},combiner_sha256=sha(Path(__file__)),
             independent_review='NONE',global_CB_status='OPEN',fallback_activated=False)
    (O/'FULL_BOX_CERTIFICATE_001.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    print(json.dumps({k:rec[k] for k in ['status','advertised_strict_margin','diagnostic']}))
if __name__=='__main__':main()
