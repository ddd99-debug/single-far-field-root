"""Freeze six inputs and new orbit-summed graphs with newly adapted audits."""
from pathlib import Path
import json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_013';O.mkdir()
BASE=ROOT/'results/c158/certificate_006'
for helper in ['certify_surface_002.py','audit_ieee_002.py']:(O/helper).write_bytes((BASE/helper).read_bytes())
config=[]
for k in range(11,17):
    label=str(k);folder='families_011' if k==15 else 'families_008'
    src=ROOT/f'results/c158/{folder}/family_{k}.0.json';raw=src.read_bytes();d=json.loads(raw)
    assert d['h']==[1,2] and d['J']==9
    inp=f'INPUT_{label}.json';(O/inp).write_bytes(raw)
    alpha='700001' if k==15 else '750001';D='235' if k==15 else '196';DC='128' if k==15 else '90'
    rec=dict(key=label,k0=[k,1],h=[1,2],interval=[[2*k-1,2],[2*k+1,2]],Q=14,J=9,
        alpha=[int(alpha),1000000],D=[int(D),1000],Dc=[int(DC),1000],source_count=4496,
        source_file=str(src.relative_to(ROOT)),input_file=inp,input_sha256=hashlib.sha256(raw).hexdigest())
    config.append(rec)
    ev=(BASE/'frequency_surface_evaluator_001.py').read_text()
    ev=ev.replace('J=9;Q=12;DEG=J+Q;KAP=33/2;HH=1/4',f'J=9;Q=14;DEG=J+Q;KAP={k}.0;HH=1/2')
    ev=ev.replace("O/'INPUT.json'",f"O/'{inp}'")
    ev=ev.replace('return src,coeff','return src,coeff[::8].copy()')
    ev=ev.replace('mr=kr@coeff;mi=ki@coeff','mr=kr.reshape(len(x),-1,8).sum(axis=2)@coeff;mi=ki.reshape(len(x),-1,8).sum(axis=2)@coeff')
    (O/f'ev_{label}.py').write_text(ev)
    au=(BASE/'audit_surface_007.py').read_text()
    au=au.replace('import frequency_surface_evaluator_001 as ev',f'import ev_{label} as ev')
    au=au.replace('N=4496;J=9;Q=12;L=22','N=562;J=9;Q=14;L=24')
    au=au.replace("O/'INPUT.json'",f"O/'{inp}'")
    au=au.replace('len(a)==N','len(a)==8*N').replace('for a,b in row)','for a,b in row[::8])')
    au=au.replace('F(196,1000)**2',f'F({D},1000)**2')
    au=au.replace('kap=B(F(33,2));hh=B(F(1,4))',f'kap=B(F({k}));hh=B(F(1,2))')
    au=au.replace('M=k.mag()*S;E=k.e*S;gam=',
        'g8=8*u/(1-8*u)\n    k=B(-8*k.mag(),8*k.mag(),8*k.e+g8*8*(k.mag()+k.e)+8*ETA/(1-8*u))\n    M=k.mag()*S;E=k.e*S;gam=')
    au=au.replace("O/'frequency_surface_evaluator_001.py'",f"O/'ev_{label}.py'")
    au=au.replace("O/'FREQUENCY_IEEE_AUDIT_007.json'",f"O/'IEEE_{label}.json'")
    au=au.replace('EXACT_RATIONAL_C158_J9_Q12','EXACT_RATIONAL_C158_GROUPED_J9_Q14')
    au=au.replace("exact_graph='unweighted q-kernel, real matrix products", "exact_graph='unweighted q-kernel, exact orbit of8 summed with gamma8, grouped562-term real matrix products")
    (O/f'audit_{label}.py').write_text(au)
    # Source-specific analytic constants: same complete geometry proof, new D and Dc.
    s=(ROOT/'results/c158/scripts/check_analytic_006.py').read_text()
    s=s.replace("O=ROOT/'results/c158/certificate_006'", "O=ROOT/'results/c158/certificate_013'")
    s=s.replace("O/'INPUT.json'",f"O/'{inp}'")
    s=s.replace('alpha=F(750001,1000000)',f'alpha=F({alpha},1000000)')
    s=s.replace('k0=F(33,2);hh=F(1,4);Q=12',f'k0=F({k});hh=F(1,2);Q=14')
    s=s.replace('D=F(196,1000)',f'D=F({D},1000)')
    s=s.replace('F(9,100)',f'F({DC},1000)')
    s=s.replace('F(68,5)',f'(4*(D+eps)/F({DC},1000))')
    s=s.replace('kappa_interval=[[65,4],[67,4]]',f'kappa_interval=[[{2*k-1},2],[{2*k+1},2]]')
    s=s.replace("O/'ANALYTIC.json'",f"O/'ANALYTIC_{label}.json'")
    (ROOT/f'results/c158/scripts/analytic_013_{label}.py').write_text(s)
    pe=(BASE/'point_evaluator_006.py').read_text().replace('K0=33/2;H=1/4',f'K0={k}.0;H=1/2')
    (O/f'point_ev_{label}.py').write_text(pe)
    pa=(BASE/'point_audit_006.py').read_text().replace("O/'INPUT.json'",f"O/'{inp}'")
    pa=pa.replace('kap=B(F(65,4),F(67,4),F(1,2**42))',f'kap=B(F({2*k-1},2),F({2*k+1},2),F(1,2**42))')
    pa=pa.replace('B(F(33,2))',f'B(F({k}))').replace('B(F(1,4))','B(F(1,2))')
    pa=pa.replace("O/'point_evaluator_006.py'",f"O/'point_ev_{label}.py'")
    pa=pa.replace("O/'POINT_IEEE_AUDIT.json'",f"O/'POINT_IEEE_{label}.json'")
    (O/f'point_audit_{label}.py').write_text(pa)
    ps=(ROOT/'results/c158/scripts/point_006.py').read_text().replace("O=ROOT/'results/c158/certificate_006'", "O=ROOT/'results/c158/certificate_013'")
    ps=ps.replace('from point_evaluator_006 import values',f'from point_ev_{label} import values')
    ps=ps.replace("O/'INPUT.json'",f"O/'{inp}'")
    ps=ps.replace('F(67,4)*eps',f'F({2*k+1},2)*eps').replace('tau/F(1,4)','tau/F(1,2)')
    ps=ps.replace('lam=F(6);n=16;hp_rho=F(1,192);hp_kap=F(1,128)',
                  'lam=F(3);n=16;hp_rho=F(1,192);hp_kap=F(1,64)')
    ps=ps.replace('EP=7*4*M*lam**(1-n)/(lam-1)',
        'Mr=F(math.ceil(1+3*C/(12*dc)));Mk=F(math.ceil(1+exphi(tau*L)*Cc/(12*D)))\n    EP=4*Mk*F(3)**(1-n)/2+6*4*Mr*F(6)**(1-n)/5\n    assert hp_rho*(F(6)+F(1,6))/2<tau')
    ps=ps.replace("O/'POINT_IEEE_AUDIT.json'",f"O/'POINT_IEEE_{label}.json'")
    ps=ps.replace("O/'POINT_RUN.jsonl'",f"O/'POINT_RUN_{label}.jsonl'")
    ps=ps.replace('ka=F(65,4)+F(ik,64);kb=ka+F(1,64)',f'ka=F({2*k-1},2)+F(ik,32);kb=ka+F(1,32)')
    ps=ps.replace('kappa=[[65,4],[67,4]]',f'kappa=[[{2*k-1},2],[{2*k+1},2]]')
    ps=ps.replace("O/'POINT_CERTIFICATE.json'",f"O/'POINT_CERTIFICATE_{label}.json'")
    (ROOT/f'results/c158/scripts/point_013_{label}.py').write_text(ps)
    driver=(ROOT/'results/c158/scripts/surface_006.py').read_text()
    driver=driver.replace("O=ROOT/'results/c158/certificate_006'", "O=ROOT/'results/c158/certificate_013'")
    driver=driver.replace('import frequency_surface_evaluator_001 as ev',f'import ev_{label} as ev')
    driver=driver.replace("O/'INPUT.json'",f"O/'{inp}'").replace("O/'SURFACE_RUN.jsonl'",f"O/'SURFACE_RUN_{label}.jsonl'")
    driver=driver.replace("O/'SURFACE_NODES.json'",f"O/'SURFACE_NODES_{label}.json'")
    (ROOT/f'results/c158/scripts/surface_013_{label}.py').write_text(driver)
(O/'CONFIG.json').write_text(json.dumps(config,indent=2)+'\n')
manifest=[dict(path=p.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in O.iterdir() if p.is_file()]
(O/'PREPARATION_BINDINGS.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(dict(status='PREPARED_NEW_GRAPHS_NOT_EXECUTED',families=[r['key'] for r in config])))
