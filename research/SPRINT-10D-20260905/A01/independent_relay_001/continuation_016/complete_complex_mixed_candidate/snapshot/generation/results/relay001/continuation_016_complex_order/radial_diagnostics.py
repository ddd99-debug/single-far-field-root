"""Fresh rounded diagnostics, never an interval or infinite-domain certificate."""
from pathlib import Path
import hashlib, json, sys, datetime
BASE=Path.cwd();DEST=BASE/'logs/relay001/continuation_016_complex_order'
report={'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'python':sys.version,'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'kind':'ROUNDED_DIAGNOSTIC_NOT_CERTIFICATE','tests':[]}
try:
    import mpmath as mp
    mp.mp.dps=650
    report['mpmath_version']=mp.__version__;report['decimal_precision']=mp.mp.dps
    a=mp.findroot(lambda r:mp.sin(r)-r*mp.cos(r),(mp.mpf('4.49'),mp.mpf('4.50')))
    b=mp.findroot(lambda r:mp.sin(r)-r*mp.cos(r),(mp.mpf('7.72'),mp.mpf('7.73')))
    report['roots_rounded']=[str(a),str(b)]
    alpha=a/b
    def fmt(x): return mp.nstr(x,50)
    def S_N(nu,r,N):
        term=mp.mpc(1);total=term
        for k in range(1,N):
            term*=r*r/(4*k*(nu-k));total+=term
        return total
    def normalized(nu,r):
        A=mp.gamma(nu)*mp.power(r/2,-nu)/mp.pi
        J=mp.besselj(nu,r);Y=mp.bessely(nu,r)
        return -Y/A,(J+1j*Y)/(-1j*A),(J-1j*Y)/(1j*A)
    def logB(x):return mp.log(mp.pi)+(1-2*x)*mp.log(x)+(6+mp.log(16))*x+6
    def logbound(x,N):
        t=x-mp.mpf('.5')
        first=mp.log(2)+N*mp.log(32/t)-mp.loggamma(N+1)
        second=mp.log(5)+logB(t)+16/t
        return max(first,second)+mp.log1p(mp.exp(-abs(first-second)))
    cases=[mp.mpc(1024,0),mp.mpc('1024.5',0),mp.mpc(1024,1024*mp.sqrt(3)),mp.mpc(1024,-1024*mp.sqrt(3)),mp.mpc(1024,2048)]
    for nu in cases:
        N=128;nr=[]
        for r in (a,b):
            vals=normalized(nu,r);partial=S_N(nu,r,N)
            lb=logbound(nu.real,N)
            nr.append({'r':fmt(r),'nu':fmt(nu),'N':N,'normalized_distance_from_1':[fmt(abs(v-1)) for v in vals],'log10_remainder':[fmt(mp.log10(abs(v-partial))) for v in vals],'proved_upper_bound_log10':fmt(lb/mp.log(10)),'rounded_checks_within_bound':[bool(abs(v-partial)<=mp.exp(lb)) for v in vals]})
        ratios=[]
        for branch in range(3):
            va=normalized(nu,a)[branch];vb=normalized(nu,b)[branch]
            va2=normalized(nu+2,a)[branch];vb2=normalized(nu+2,b)[branch]
            quotient=mp.power(alpha,nu+mp.mpf('.5'))*vb/va
            quotient2=mp.power(alpha,nu+mp.mpf('2.5'))*vb2/va2
            ratios.append({'branch':branch,'abs_shifted_ratio':fmt(abs(quotient2/quotient)),'relative_shifted_difference':fmt(abs((quotient2-quotient)/quotient))})
        item={'test':'large_order_bounds','values':nr,'quotients':ratios};report['tests'].append(item);print(json.dumps(item),flush=True)
    nu=mp.mpf(64)+mp.mpf('1e-200');r=b
    A=mp.gamma(nu)*mp.power(r/2,-nu)/mp.pi
    E=mp.besselj(nu,r)/A
    S=mp.hyper([], [1-nu],-r*r/4)
    actual=-mp.bessely(nu,r)/A
    correction=mp.cot(mp.pi*nu)*E
    item={'test':'adverse_near_integer_connection_pole','nu_offset':'1e-200','degree_center':64,'r':fmt(r),'log10_abs_S':fmt(mp.log10(abs(S))),'log10_abs_cotE':fmt(mp.log10(abs(correction))),'actual_normalized_Y':fmt(actual),'identity_residual':fmt(abs(S-correction-actual)),'interpretation':'Dropping cot(pi nu)E is invalid here even though E is tiny. Actual normalized Y is regular.'}
    report['tests'].append(item);print(json.dumps(item),flush=True)
    nu=mp.mpc('1024.5',37)
    def qp(nu,sgn):
        f=lambda r:mp.besselj(nu,r)+sgn*1j*mp.bessely(nu,r)
        return mp.sqrt(a/b)*f(b)/f(a)
    item={'test':'holomorphic_conjugation','relative_pointwise_conjugation_error':fmt(abs(qp(nu,-1)-mp.conj(qp(nu,1)))/abs(qp(nu,-1))),'schwarz_identity_error':fmt(abs(qp(nu,-1)-mp.conj(qp(mp.conj(nu),1)))/abs(qp(nu,-1)))}
    report['tests'].append(item);print(json.dumps(item),flush=True)
except Exception as exc:
    report['failure']=repr(exc)
    print(json.dumps({'failure':repr(exc)}),flush=True)
    raise
finally:
    report['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    (DEST/'radial_diagnostics.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
