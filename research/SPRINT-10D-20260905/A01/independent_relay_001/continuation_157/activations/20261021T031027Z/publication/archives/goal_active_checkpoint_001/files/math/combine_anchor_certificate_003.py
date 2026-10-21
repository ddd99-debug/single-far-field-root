"""Exact-rational assembly of the continuous finite-source anchor certificate.

Does not run a model or verifier. Requires the complete 384-stripe surface
run. All exported decimals are diagnostics; the rational assertions carry
the author certificate. Its mathematical premises are explicitly proved in
PHYSICAL_PREPARATION.md and SURFACE_CERTIFICATE_PROOF.md.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, math, datetime

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rat(x): return [x.numerator,x.denominator]
def frac(x): return F(*x)
def hfrac(x): return F(int(x[0],16),int(x[1],16))
def read(n): return json.loads((OUT/n).read_text(encoding='utf8'))
def sqrt_upper(x,bits=100):
    den=2**bits
    m=math.isqrt(x.numerator*den*den//x.denominator)+1
    y=F(m,den);assert y*y>x
    return y

def main():
    # The absence of a finished run is a hard precondition, not a sample bound.
    surface=read('SURFACE_ENCLOSURE_004.json')
    events=[json.loads(line) for line in (OUT/'SURFACE_RUN_004.jsonl').read_text().splitlines()]
    assert surface['merged_log_sha256']==sha(OUT/'SURFACE_RUN_004.jsonl')
    assert surface['preserved_log_sha256']==sha(OUT/'SURFACE_RUN_002.jsonl')
    assert surface['split_log_sha256']==sha(OUT/'SURFACE_SERIAL_RUN_004.jsonl')
    assert surface['resume_driver_sha256']==sha(OUT/'resume_surface_serial_004.py')
    assert surface['preserved_stripes']==83 and surface['complete_stripes']==384
    assert events[0]['all_stripes_complete'] is True
    assert len(events)==385 and events[0]['event']=='START'
    stripes=events[1:]
    expected=[(a,s,j) for a in range(3) for s in (-1,1) for j in range(64)]
    assert [(r['axis'],r['sign'],r['stripe']) for r in stripes]==expected
    assert all(r['event']=='STRIPE' for r in stripes)
    maxima=[max(F(row['maxima_l1'][j]) for row in stripes) for j in range(3)]
    assert maxima==[F(float.fromhex(v)) for v in surface['node_maxima_hex']]
    assert surface['source_input_sha256']==events[0]['source_input_sha256']==sha(OUT/'FINITE_FIELD_EXACT_INPUT_001.json')
    assert surface['script_sha256']==sha(OUT/'certify_surface_002.py')
    assert events[0]['total_nodes']==6*1024**2

    audit=read('IEEE_ERROR_AUDIT_002.json')
    assert audit['source_input_sha256']==surface['source_input_sha256']
    assert audit['evaluated_script_sha256']==surface['script_sha256']
    assert audit['audit_script_sha256']==sha(OUT/'audit_ieee_002.py')
    assert audit['operation_order']=='EXACT_ACTUAL_WEIGHTED_FIRST_GRAPH_PER_SOURCE'
    # Stronger allowances justified by the actual graph audit. The running
    # evaluator's earlier common 1e-4 allowance is not silently relied upon.
    e0=F(1,5000000);e1=F(1,25000)
    assert hfrac(audit['value_l1_error_hex_rational'])<e0
    assert hfrac(audit['derivative_l1_error_hex_rational'])<e1
    leb=read('LEBESGUE_ELEMENTARY_003.json')
    assert frac(leb['computed_mesh_max'])==F(float.fromhex(events[0]['lebesgue']['computed_max_hex']))
    assert frac(leb['uniform_lebesgue_upper'])<3
    assert hfrac(leb['recurrence_error_bound_hex'])<F(1,10000)

    tau=F(1,20);h=F(1,64)
    E0=4*(2*tau/(tau-h))*7000*(h/(2*(tau-h)))**16
    E1=4*(2*tau/(tau-h))*2100000*(h/(2*(tau-h)))**16
    assert E0==frac(surface['exact']['E0']) and E1==frac(surface['exact']['E1'])
    C0=9*(maxima[0]+e0)+E0
    Cu=9*(maxima[1]+e1)+E1
    Cv=9*(maxima[2]+e1)+E1
    G=F(61,10)*(maxima[0]+e0)+F(17,5)*E0
    T=F(17,5)*(F(61,10)*sqrt_upper((maxima[1]+e1)**2+(maxima[2]+e1)**2)+F(17,5)*sqrt_upper(F(2))*E1)

    # Physical constants: all comparisons below are exact rational checks.
    a=F(785,1000);R=F(89,100);delta=F(234,1000)
    assert a**4+a*a<1 and F(787,1000)**4+F(787,1000)**2>1
    assert F(79,100)**2/3+F(79,100)<1
    assert R**4/3+R*R>1
    assert 9/F(79,100)<F(17,5)**2
    assert 4*F(22,7)*R**3/a<F(17,5)**2
    assert (F(100,77)-1)*a>delta
    assert 1+(13*R)**2<144
    assert 2*R/a+sqrt_upper(R/a)<F(17,5)
    assert 24/a<31
    assert F(17,60)*(13/delta+1/delta**2+31/delta)<60
    assert F(17,60)*F(17,5)/delta<5
    assert R+F(1640,12)<138
    assert 1+13*R+F(1640*13,12)<1790
    assert F(17,5)*138<470 and F(17,5)*1790<6100
    assert F(1640,12)<137
    alpha=F(750001,1000000)
    assert a/F(77,100)-alpha*F(787,1000)>F(2,5)
    assert (13+F(1640,12)*(13/F(2,5)+1/F(2,5)**2))*F(787,1000)/F(19,25)**2<7500

    sharp=read('WEIGHTED_KERNEL_CHECK_003.json')
    assert sharp['script_sha256']==sha(OUT/'check_weighted_kernel_003.py')
    assert sharp['nodal_L2_factor']==[61,10] and sharp['physical_error_factors']==[[35,2],[5,4]]
    for n,digest in sharp['coordinator_dependencies'].items():
        assert digest==sha(ROOT/'data/c157.coordinator'/n)
    point=read('FINITE_POINT_CERTIFICATE_002.json')
    assert point['input_sha256']==surface['source_input_sha256']
    assert point['source_script_sha256']==sha(ROOT/'data/c157.coordinator/certify_point_fraction_002.py')
    assert frac(point['rho'])==F(153,200) and frac(point['k'])==F(129,8)
    assert frac(point['kappa'])==F(19737,1600)
    assert frac(point['real_lower'])>F(9,10)

    rho=F(153,200);k=F(129,8)
    dr=F(1,1000000);dk=F(1,100000)
    assert F(19,25)<rho-dr<rho+dr<F(77,100)
    assert 16<k-dk<k+dk<F(65,4)
    dkap=k*dr+rho*dk+dr*dk
    Gbox=G+470*dkap;Tbox=T+6100*dkap
    finite_lower=F(9,10)-137*dkap-7500*dr
    physical_error=F(35,2)*Gbox+F(5,4)*Tbox
    margin=finite_lower-physical_error
    assert margin>0, 'Continuous bounds do not yet pay this proposed subbox.'
    # A compact exact rational strict margin below the computed rational one.
    advertised=F((margin*1000).numerator//(margin*1000).denominator,1000)
    assert 0<advertised<margin
    deps=['SURFACE_ENCLOSURE_004.json','SURFACE_RUN_004.jsonl','SURFACE_RUN_002.jsonl',
          'SURFACE_SERIAL_RUN_004.jsonl','resume_surface_serial_004.py','certify_surface_002.py',
          'FINITE_FIELD_EXACT_INPUT_001.json','FINITE_POINT_CERTIFICATE_002.json',
          'audit_ieee_002.py','IEEE_ERROR_AUDIT_002.json',
          'check_lebesgue_elementary_003.py','LEBESGUE_ELEMENTARY_003.json',
          'PHYSICAL_PREPARATION.md','SURFACE_CERTIFICATE_PROOF.md',
          'WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md','check_weighted_kernel_003.py','WEIGHTED_KERNEL_CHECK_003.json']
    rec=dict(status='AUTHOR_CONTINUOUS_SUBBOX_CERTIFICATE_PENDING_INDEPENDENT_REVIEW',
        at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        observation='x0=r_*e2; Re U_(rho K)(x0;k,e1)',
        method='Exact weighted-node L2 plus full L2 Green-kernel norms',
        rho_interval=[rat(rho-dr),rat(rho+dr)],k_interval=[rat(k-dk),rat(k+dk)],
        source_input_sha256=surface['source_input_sha256'],all_surface_nodes=6*1024**2,
        raw_node_maxima=[rat(v) for v in maxima],evaluation_allowances=[rat(e0),rat(e1),rat(e1)],
        interpolation_errors=[rat(E0),rat(E1),rat(E1)],
        continuous_face_bounds=[rat(C0),rat(Cu),rat(Cv)],centre_G_upper=rat(G),centre_T_upper=rat(T),
        kappa_variation=rat(dkap),box_G_upper=rat(Gbox),box_T_upper=rat(Tbox),
        finite_point_real_lower=rat(finite_lower),full_physical_error_upper=rat(physical_error),
        strict_margin_rational=rat(margin),advertised_strict_margin=rat(advertised),
        diagnostic=dict(G=float(G),T=float(T),physical_error=float(physical_error),margin=float(margin)),
        artifact_sha256={n:sha(OUT/n) for n in deps},
        combiner_sha256=sha(Path(__file__)),independent_review='NONE',
        full_original_box='OPEN; overall A157 remains CHECKPOINT',fallback_activated=False)
    (OUT/'ANCHOR_SUBBOX_CERTIFICATE_003.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    print(json.dumps({k:rec[k] for k in ('status','rho_interval','k_interval','advertised_strict_margin','diagnostic')}))

if __name__=='__main__':main()
