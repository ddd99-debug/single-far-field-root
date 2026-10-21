"""Read-only exact reconstruction of one completed C158 physical certificate."""
from pathlib import Path
from fractions import Fraction as F
import json, math, hashlib, sys
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_013'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(name):return json.loads((O/name).read_text())
def rat(x):return [x.numerator,x.denominator]
def hr(v):return F(int(v[0],16),int(v[1],16))
def sqhi(x):
    den=2**100;m=math.isqrt(x.numerator*den*den//x.denominator)+1
    q=F(m,den);assert q*q>x;return q
def exphi(x):
    assert 0<=x<2
    return sum((x**j/F(math.factorial(j)) for j in range(40)),F(0))+x**40/F(math.factorial(40))/(1-x/41)

def main(key):
    assert key in range(11,17)
    out=O/f'PHYSICAL_CERTIFICATE_018_{key}.json';assert out.exists();saved_certificate=json.loads(out.read_text(encoding='utf8'))
    sn=read(f'SURFACE_NODES_{key}.json');an=read(f'ANALYTIC_{key}.json')
    au=read(f'IEEE_{key}.json');pn=read(f'POINT_CERTIFICATE_{key}.json')
    pa=read(f'POINT_IEEE_{key}.json');d=read(f'INPUT_{key}.json')
    config=next(c for c in read('CONFIG.json') if c['key']==str(key))
    node_audit=read('NODE_INPUT_AUDIT_021.json')
    for name,expected_hash in node_audit['binding'].items():assert sha(ROOT/name)==expected_hash
    h=sha(O/f'INPUT_{key}.json');band=[F(2*key-1,2),F(2*key+1,2)]
    assert config['input_sha256']==h and F(*d['kappa0'])==key and d['h']==[1,2] and d['J']==9
    assert all(v['input_sha256']==h for v in [an,au,pn,pa]) and sn['header']['input_sha256']==h
    assert [F(*v) for v in config['interval']]==band
    assert [F(*v) for v in an['kappa_interval']]==band and [F(*v) for v in pn['kappa']]==band
    assert pn['rho']==[[3,4],[5,6]] and pn['node_count']==65536 and pn['patch_count']==256
    assert all(sn['header'][k]==v for k,v in dict(P=16,n=40,J=9,Q=14).items())
    assert all(an[k]==v for k,v in dict(P=16,n=40,J=9,Q=14,source_count=4496).items())
    assert au['evaluator_sha256']==sha(O/f'ev_{key}.py')
    assert au['script_sha256']==sha(O/f'audit_{key}.py')
    assert au['chart_trig_source_sha256']==sha(O/'certify_surface_002.py')
    assert au['ball_audit_source_sha256']==sha(O/'audit_ieee_002.py')
    assert pa['evaluator_sha256']==sha(O/f'point_ev_{key}.py')
    assert pa['script_sha256']==sha(O/f'point_audit_{key}.py')
    assert sn['header']['script_sha256']==sha(ROOT/f'results/c158/scripts/surface_013_{key}.py')
    # Mathematical identity of the orbit-summed field and exact source containment.
    src=[[F(float.fromhex(t)) for t in row] for row in d['sources_hex']]
    rows=[[tuple(F(float.fromhex(t)) for t in c) for c in row] for row in d['coefficient_components_hex']]
    assert len(src)==4496 and len(rows)==10 and all(len(r)==4496 for r in rows)
    alpha=F(*config['alpha']);D=F(*config['D']);Dc=F(*config['Dc'])
    maximum=max(sum((v/alpha)**4+(v/alpha)**2 for v in z) for z in src)
    assert maximum<1 and maximum==F(*an['source_quartic_max'])
    assert max(abs(v) for z in src for v in z)<F(67,100)
    for g in range(562):
        z=src[8*g];expected=set()
        for swap in [False,True]:
            zz=[z[0],z[2],z[1]] if swap else z
            for a in [-1,1]:
                for b in [-1,1]:expected.add((zz[0],a*zz[1],b*zz[2]))
        assert len(expected)==8 and set(map(tuple,src[8*g:8*g+8]))==expected
        for r in rows:assert all(c==r[8*g] for c in r[8*g:8*g+8])
    # Recheck the upward sqrt budget used by the analytic producer.
    As=[]
    for row in rows:
        total=F(0)
        for a,b in row:
            x=a*a+b*b;den=2**48
            q=F(math.isqrt(x.numerator*den*den//x.denominator)+1,den)
            assert q*q>x;total+=q
        As.append(total)
    assert As==[F(*a) for a in an['component_l1']]
    A=sum(As);assert A==F(*an['coefficient_l1'])
    R=F(89,100);L=F(156,100);eps=F(105,1000);hh=F(1,2);Q=14
    assert (1-alpha)*F(785,1000)>D and (1+alpha)*R<L
    assert D*D/2-eps*eps>Dc*Dc and exphi(key*eps)<6
    M0=F(math.ceil(6*exphi(hh*F(995,1000))+A*6/(12*Dc)*exphi(hh*F(1665,1000))))
    M1=F(math.ceil(24*(key+hh)*exphi(hh*F(995,1000))+A*6/(12*Dc)*(4*(D+eps)/Dc)*(key+1/Dc+hh)*exphi(hh*F(1665,1000))))
    assert M0==F(*an['M0']) and M1==F(*an['M1'])
    E0=80*M0/2**40;E1=80*M1/2**40
    def tail(z,q):return exphi(z)*z**(q+1)/math.factorial(q+1)
    V=tail(hh*R,Q)+A/(12*D)*tail(hh*L,Q)
    W=F(787,1000)*(key*tail(hh*R,Q)+hh*tail(hh*R,Q-1)+A/(12*D)*((key+1/D)*tail(hh*L,Q)+hh*tail(hh*L,Q-1)))
    assert [E0,E1,V,W]==[F(*an[k]) for k in ['spatial_E0','spatial_E1','frequency_value_tail','frequency_derivative_tail']]
    # Complete surface coverage, including both incidence-coordinate signs.
    lines=[json.loads(s) for s in (O/f'SURFACE_RUN_{key}.jsonl').read_text().splitlines()]
    assert lines[0]==sn['header'] and lines[1:]==sn['patches']
    expected=[(a,s,i,j,m) for a,s,m in [(0,-1,4),(0,1,4),(1,1,8)] for i in range(8,16) for j in range(8 if a==0 else 0,16)]
    actual=[(r['axis'],r['sign'],r['pu'],r['pv'],r['multiplicity']) for r in sn['patches']]
    assert actual==expected and len(actual)==256 and sn['complete_patch_count']==256
    e0=hr(au['value_error_hex']);e1=hr(au['derivative_error_hex'])
    S0=F(0);S1=F(0)
    for p in sn['patches']:
        m0,mu,mv=[F(float.fromhex(t))+e for t,e in zip(p['maxima_hex'],[e0,e1,e1])]
        assert m0>0 and mu>0 and mv>0
        S0+=p['multiplicity']*m0*m0;S1+=p['multiplicity']*(mu*mu+mv*mv)
    factor=F(787,1000)**2*F(22,7)**2*F(1,16)**2;S0*=factor;S1*=factor
    G=sqhi(S0)+F(17,5)*(E0+V)
    T=F(17,5)*(sqhi(S1)+F(17,5)*sqhi(F(2))*(E1+W))
    # Independently reconstruct the actual continuous point interpolation budget.
    Sj=[sum((abs(a)+abs(b) for a,b in r),F(0)) for r in rows];C=sum(Sj)
    Cc=sum((s*(1+F(3,100)/hh)**j for j,s in enumerate(Sj)),F(0))
    Mr=F(math.ceil(1+3*C/(12*F(245,1000))))
    Mk=F(math.ceil(1+exphi(F(3,100)*F(1717,1000))*Cc/(12*F(353,1000))))
    EP=4*Mk*F(3)**(-15)/2+6*4*Mr*F(6)**(-15)/5
    assert EP==F(*pn['interpolation_error']) and max(Mr,Mk)==F(*pn['M'])
    assert hr(pa['node_error_hex'])==F(*pn['node_error']) and hr(pa['dct_total_error_hex'])==F(*pn['dct_error'])
    pl=[json.loads(s) for s in (O/f'POINT_RUN_{key}.jsonl').read_text().splitlines()]
    assert len(pl)==256 and [(p['ir'],p['ik']) for p in pl]==[(r,k) for r in range(8) for k in range(32)]
    assert pn['log_sha256']==sha(O/f'POINT_RUN_{key}.jsonl')
    low=[]
    for p in pl:
        ra=F(3,4)+F(p['ir'],96);ka=band[0]+F(p['ik'],32)
        assert [F(*v) for v in p['rho']]==[ra,ra+F(1,96)]
        assert [F(*v) for v in p['kappa']]==[ka,ka+F(1,32)]
        assert F(float.fromhex(p['computed_node_modulus_hex']))<2
        cc=[[F(float.fromhex(t)) for t in row] for row in p['coefficients_hex']]
        assert len(cc)==16 and all(len(r)==16 for r in cc)
        lo=cc[0][0]-sum((abs(cc[i][j]) for i in range(16) for j in range(16) if (i,j)!=(0,0)),F(0))-961*hr(pa['node_error_hex'])-hr(pa['dct_total_error_hex'])-EP
        assert lo==F(*p['lower']);low.append(lo)
    lower=min(low);assert lower==F(*pn['real_lower'])
    error=29*G+F(8,5)*T;margin=lower-error
    names=[f'{prefix}_{key}.{ext}' for prefix,ext in [('INPUT','json'),('ANALYTIC','json'),('IEEE','json'),('POINT_IEEE','json'),('POINT_CERTIFICATE','json'),('POINT_RUN','jsonl'),('SURFACE_RUN','jsonl'),('SURFACE_NODES','json'),('ev','py'),('audit','py'),('point_ev','py'),('point_audit','py')]]
    files=[O/n for n in names]+[O/'certify_surface_002.py',O/'audit_ieee_002.py',O/'CONFIG.json',O/'NODE_INPUT_AUDIT_021.json']
    files += [ROOT/f'results/c158/scripts/{name}' for name in [f'analytic_013_{key}.py',f'point_013_{key}.py',f'surface_013_{key}.py','assemble_018.py']]
    files += [ROOT/f'results/c158/{name}' for name in ['CONTINUOUS_CERTIFICATE_PROOF_006.md','CONTINUOUS_CERTIFICATE_PROOF_017.md','REDUCTION_AND_TRANSFER_001.md','NODE_INPUT_PROOF_021.md','GEOMETRY_026.md']]
    rec=dict(status='AUTHOR_NUMERIC_CERTIFICATE_PENDING_INDEPENDENT_REVIEW' if margin>0 else 'PHYSICAL_MARGIN_FAILED',
        family=key,input_sha256=h,G_upper=rat(G),T_upper=rat(T),point_real_lower=rat(lower),physical_error_upper=rat(error),strict_margin=rat(margin),
        candidate_kappa_interval=[rat(v) for v in band],physical_use_kappa_interval=[rat(v) for v in band],rho=[[3,4],[5,6]],
        original_k_restriction='0<k<=20 and kappa=rho*k',observation='r_star e2',
        full_surface_nodes=409600,full_point_nodes=65536,source_class=dict(alpha=rat(alpha),D=rat(D),Dc=rat(Dc)),
        arithmetic='IEEE basic binary64 nearest arithmetic/sqrt with gradual underflow; classical real dot products, arbitrary association/FMA; no overflow',
        binding={p.relative_to(ROOT).as_posix():sha(p) for p in files},
        point_slice_majorants=dict(Mrho=rat(Mr),Mkappa=rat(Mk)),independently_accepted=False,
        diagnostic=dict(G=float(G),T=float(T),finite_lower=float(lower),physical_error=float(error),margin=float(margin)))
    assert rec==saved_certificate, 'stored physical certificate differs from exact reconstruction'
    print(json.dumps(dict(family=key,status=rec['status'],**rec['diagnostic'])),flush=True)
    assert margin>0

if __name__=='__main__':main(int(sys.argv[1]))
