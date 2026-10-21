"""Exact assembly; refuses incomplete surface or point coverage."""
from pathlib import Path
from fractions import Fraction as F
import json,math,hashlib,collections
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_006'
def read(name):return json.loads((O/name).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rat(x):return [x.numerator,x.denominator]
def hr(v):return F(int(v[0],16),int(v[1],16))
def sqhi(x):
    den=2**100;m=math.isqrt(x.numerator*den*den//x.denominator)+1
    q=F(m,den);assert q*q>x;return q
def main():
    sn=read('SURFACE_NODES.json');an=read('ANALYTIC.json');au=read('FREQUENCY_IEEE_AUDIT_007.json')
    pn=read('POINT_CERTIFICATE.json');pa=read('POINT_IEEE_AUDIT.json')
    h=sha(O/'INPUT.json');assert all(v['input_sha256']==h for v in [an,au,pn,pa]) and sn['header']['input_sha256']==h
    assert au['evaluator_sha256']==sha(O/'frequency_surface_evaluator_001.py')
    assert au['chart_trig_source_sha256']==sha(O/'certify_surface_002.py') and au['ball_audit_source_sha256']==sha(O/'audit_ieee_002.py')
    assert pa['evaluator_sha256']==sha(O/'point_evaluator_006.py')
    assert sn['header']['script_sha256']==sha(ROOT/'results/c158/scripts/surface_006.py')
    lines=[json.loads(s) for s in (O/'SURFACE_RUN.jsonl').read_text().splitlines()]
    assert lines[0]==sn['header'] and lines[1:]==sn['patches']
    expected=[(a,s,i,j,m) for a,s,m in [(0,-1,4),(0,1,4),(1,1,8)] for i in range(8,16) for j in range(8 if a==0 else 0,16)]
    actual=[(r['axis'],r['sign'],r['pu'],r['pv'],r['multiplicity']) for r in sn['patches']]
    assert actual==expected and len(actual)==256 and sn['complete_patch_count']==256
    e0=hr(au['value_error_hex']);e1=hr(au['derivative_error_hex'])
    S0=F(0);S1=F(0)
    for p in sn['patches']:
        m0,mu,mv=[F(float.fromhex(t))+e for t,e in zip(p['maxima_hex'],[e0,e1,e1])]
        S0+=p['multiplicity']*m0*m0;S1+=p['multiplicity']*(mu*mu+mv*mv)
    factor=F(787,1000)**2*F(22,7)**2*F(1,16)**2;S0*=factor;S1*=factor
    G=sqhi(S0)+F(17,5)*(F(*an['spatial_E0'])+F(*an['frequency_value_tail']))
    T=F(17,5)*(sqhi(S1)+F(17,5)*sqhi(F(2))*(F(*an['spatial_E1'])+F(*an['frequency_derivative_tail'])))
    pl=[json.loads(s) for s in (O/'POINT_RUN.jsonl').read_text().splitlines()]
    assert len(pl)==256 and [(p['ir'],p['ik']) for p in pl]==[(r,k) for r in range(8) for k in range(32)]
    assert pn['log_sha256']==sha(O/'POINT_RUN.jsonl')
    low=[]
    for p in pl:
        ra=F(3,4)+F(p['ir'],96);ka=F(65,4)+F(p['ik'],64)
        assert list(map(lambda v:F(*v),p['rho']))==[ra,ra+F(1,96)]
        assert list(map(lambda v:F(*v),p['kappa']))==[ka,ka+F(1,64)]
        assert F(float.fromhex(p['computed_node_modulus_hex']))<2
        cc=[[F(float.fromhex(t)) for t in row] for row in p['coefficients_hex']]
        assert len(cc)==16 and all(len(r)==16 for r in cc)
        lo=cc[0][0]-sum((abs(cc[i][j]) for i in range(16) for j in range(16) if (i,j)!=(0,0)),F(0))-961*hr(pa['node_error_hex'])-hr(pa['dct_total_error_hex'])-F(*pn['interpolation_error'])
        assert lo==F(*p['lower']);low.append(lo)
    lower=min(low);assert lower==F(*pn['real_lower'])
    error=29*G+F(8,5)*T;margin=lower-error
    rec=dict(status='AUTHOR_NUMERIC_CERTIFICATE_PENDING_INDEPENDENT_REVIEW' if margin>0 else 'PHYSICAL_MARGIN_FAILED',
        input_sha256=h,G_upper=rat(G),T_upper=rat(T),point_real_lower=rat(lower),physical_error_upper=rat(error),strict_margin=rat(margin),
        candidate_kappa_interval=[[65,4],[67,4]],physical_use_kappa_interval=[[65,4],[50,3]],rho=[[3,4],[5,6]],
        original_k_restriction='0<k<=20 and kappa=rho*k',observation='r_star e2',
        full_surface_nodes=409600,full_point_nodes=65536,
        arithmetic='IEEE basic binary64 nearest arithmetic/sqrt with gradual underflow; classical real dot products, arbitrary association/FMA; no overflow',
        binding={p.name:sha(p) for p in O.iterdir() if p.is_file()},
        diagnostic=dict(G=float(G),T=float(T),finite_lower=float(lower),physical_error=float(error),margin=float(margin)))
    out=O/'PHYSICAL_CERTIFICATE_008.json';assert not out.exists();out.write_text(json.dumps(rec,indent=2)+'\n')
    print(json.dumps(dict(status=rec['status'],**rec['diagnostic'])),flush=True)
    assert margin>0
    ledger=json.loads((ROOT/'results/c158/COVERAGE_LEDGER_001.json').read_text())
    for leaf in ledger['leaves']:
        if leaf['responsibility']=='UNCOVERED' and F(leaf['kappa'][0])>=F(65,4) and F(leaf['kappa'][1])<=F(50,3):
            leaf.update(responsibility='C158_AUTHOR_CERTIFICATE_008',evidence='certificate_006/PHYSICAL_CERTIFICATE_008.json',margin=str(margin),source_family='families_004/family_16.5.json',observation='r_star e2',author_new_certificate=True,independently_accepted=False)
    ledger['counts']=dict(collections.Counter(p['responsibility'] for p in ledger['leaves']))
    areas=collections.defaultdict(F)
    for p in ledger['leaves']:areas[p['responsibility']]+=(F(p['rho'][1])-F(p['rho'][0]))*(F(p['k'][1])-F(p['k'][0]))
    ledger['areas']={k:str(v) for k,v in areas.items()};assert sum(areas.values())==F(11,24)
    ledger['revision']='008';ledger['new_certificate_scope']='author candidate; all remaining uncovered leaves retained'
    p=ROOT/'results/c158/COVERAGE_LEDGER_008.json';assert not p.exists();p.write_text(json.dumps(ledger,indent=2)+'\n')
    (ROOT/'results/c158/COVERAGE_LEDGER.json').write_text(p.read_text())
    print(json.dumps(ledger['counts']),flush=True)
if __name__=='__main__':main()
