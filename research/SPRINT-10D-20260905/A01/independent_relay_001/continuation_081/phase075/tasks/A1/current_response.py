"""C081 A1: exact fixed beta2; binary64 discovery, never a certificate."""
import ast, cmath, math, json, time
from pathlib import Path
from fractions import Fraction
OUT=Path(__file__).resolve().parent
OLD=OUT.parents[2]/'phase_074'
# Reuse only explicit standard-library functions; no old top-level computation.
source=(OLD/'updated_finite_response.py').read_text(encoding='utf-8-sig')
names={'leg','gauss','jn','hankels','factor','rhs_solve'}
defs=[n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name in names]
exec(compile(ast.Module(body=defs,type_ignores=[]),str(OLD/'updated_finite_response.py'),'exec'))
beta_strings=['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']
beta=[float(v) for v in beta_strings]
fixture=json.loads((OLD/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8-sig'))['rows'][1]
assert [Fraction(str(v)) for v in fixture['plus_control']+fixture['minus_control']]==[Fraction(v) for v in beta_strings]
M=72;Q=240
x,weight=gauss(Q);P=[leg(mu,M) for mu in x];ha=hankels(6,M)
ph=[cmath.exp(2j*(1-mu)) for mu in x]
def bern(mu,j):
 t=(mu+1)/2
 return math.comb(8,j)*t**j*(1-t)**(8-j)
B=[[bern(mu,j) for j in range(9)] for mu in x]
def radial(mu,bs):return 6+sum(bern(mu,j)*b for j,b in enumerate(bs))
def far(co):return [sum(c*p[n]*(-1j)**(n+1)/ha[n] for n,c in enumerate(co)) for p in P]
def encode(co):return [[str(z.real),str(z.imag)] for z in co]
def norm(v):return math.sqrt(2*math.pi*sum(w*abs(z)**2 for w,z in zip(weight,v)))
def pairing(u,v):return 2*math.pi*sum(w*(a.conjugate()*b).real for w,a,b in zip(weight,u,v))
def solve(bs,derivatives=False,known=None):
 radii=[radial(mu,bs) for mu in x];hh=[hankels(r,M) for r in radii]
 mat=[[math.sqrt(w)*p[n]*h[n]/ha[n] for n in range(M+1)] for w,p,h in zip(weight,P,hh)]
 qr=factor(mat)
 fit=rhs_solve(qr,[-math.sqrt(w)*cmath.exp(1j*r*mu) for w,r,mu in zip(weight,radii,x)])
 co=fit if known is None else known
 result={'coeffs':encode(co),'fit_vs_used_max':max(abs(a-b) for a,b in zip(co,fit)),'min_qr_pivot':min(abs(qr[1][n][n]) for n in range(M+1))}
 if derivatives:
  ur=[]
  for r,mu,p,h in zip(radii,x,P,hh):
   dh=[(1j-1/r)*h[0]]+[h[n-1]-(n+1)*h[n]/r for n in range(1,M+1)]
   ur.append(1j*mu*cmath.exp(1j*r*mu)+sum(co[n]*dh[n]*p[n]/ha[n] for n in range(M+1)))
  dco=[rhs_solve(qr,[-math.sqrt(w)*br[j]*v for w,br,v in zip(weight,B,ur)]) for j in range(9)]
  result['derivative_coeffs']=[encode(v) for v in dco]
  result['_dco']=dco
 sample=0
 for n in range(1025):
  mu=-1+n/512;r=radial(mu,bs);hr=hankels(r,M);pp=leg(mu,M)
  sample=max(sample,abs(cmath.exp(1j*r*mu)+sum(co[j]*pp[j]*hr[j]/ha[j] for j in range(M+1))))
 result['sampled_trace_max']=sample;result['_far']=far(co)
 return result
start=time.time();base=[]
for side,bs in [('plus',beta[:9]),('minus',beta[9:])]:
 known=[complex(*z) for z in fixture[side]['coeffs']]
 base.append(solve(bs,True,known));print('base',side,base[-1]['sampled_trace_max'],flush=True)
delta=[a*p-b/p for a,b,p in zip(base[0]['_far'],base[1]['_far'],ph)]
cols=[]
for sign,res in zip([1,-1],base):
 for co in res['_dco']:
  cols.append([sign*z*(p if sign==1 else 1/p) for z,p in zip(far(co),ph)])
H=[[pairing(a,b) for b in cols] for a in cols];grad=[pairing(delta,a) for a in cols]
L=sum(H[j][j] for j in range(18));eta=[0.]*18;yy=eta[:];tt=1.
for it in range(10000):
 gg=[grad[i]+sum(H[i][j]*yy[j] for j in range(18)) for i in range(18)]
 en=[min(1.8-beta[i],max(-.2-beta[i],yy[i]-gg[i]/L)) for i in range(18)]
 tn=(1+math.sqrt(1+4*tt*tt))/2;yy=[en[i]+(tt-1)/tn*(en[i]-eta[i]) for i in range(18)];eta=en;tt=tn
# Rational selection toward feasibility, with geometry kept as exact beta+eta.
eta_strings=[]
for i,e in enumerate(eta):
 lo=Fraction('-0.2')-Fraction(beta_strings[i]);hi=Fraction('1.8')-Fraction(beta_strings[i])
 ee=min(hi,max(lo,Fraction(round(e*10**9),10**9)))
 eta_strings.append(str(ee.numerator)+'/'+str(ee.denominator))
eta=[float(Fraction(v)) for v in eta_strings]
wc=[[sum(eta[9*side+j]*base[side]['_dco'][j][n] for j in range(9)) for n in range(M+1)] for side in range(2)]
wd=[a*p-b/p for a,b,p in zip(far(wc[0]),far(wc[1]),ph)]
report={'scope':'binary64 diagnostics; exact beta2 and exact rational selected eta; no certificate until separate interval programs','M':M,'Q':Q,'beta2_strings':beta_strings,'eta_rational':eta_strings,'base':[{k:v for k,v in z.items() if not k.startswith('_')} for z in base],'selected_derivative_coeffs':[encode(z) for z in wc],'current_norm':norm(delta),'half_J_gradient':grad,'selected_half_J_slope':pairing(delta,wd),'selected_derivative_norm':norm(wd),'full_linear_norm':norm([a+b for a,b in zip(delta,wd)]),'eta_max':max(abs(e) for e in eta),'rows':[]}
(OUT/'CURRENT_RESPONSE.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('selection',json.dumps({k:report[k] for k in ['current_norm','selected_half_J_slope','selected_derivative_norm','full_linear_norm','eta_max','eta_rational']}),flush=True)
for tstr in ['1/1000','1/100','1/10','1/2','1']:
 t=float(Fraction(tstr));bst=[Fraction(b)+Fraction(tstr)*Fraction(e) for b,e in zip(beta_strings,eta_strings)]
 shapes=[solve([float(v) for v in bst[:9]]),solve([float(v) for v in bst[9:]])]
 newdelta=[a*p-b/p for a,b,p in zip(shapes[0]['_far'],shapes[1]['_far'],ph)]
 remainder=[a-b-t*c for a,b,c in zip(newdelta,delta,wd)]
 row={'t':tstr,'beta_rational':[str(v) for v in bst],'shapes':[{k:v for k,v in z.items() if not k.startswith('_')} for z in shapes],'norm':norm(newdelta),'remainder_norm':norm(remainder),'remainder_over_t_squared':norm(remainder)/t**2,'squared_norm_secant':(norm(newdelta)**2-norm(delta)**2)/t}
 report['rows'].append(row)
 (OUT/'CURRENT_RESPONSE.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 print('step',tstr,json.dumps({k:v for k,v in row.items() if k not in ['shapes','beta_rational']}),flush=True)
report['elapsed_seconds']=time.time()-start
(OUT/'CURRENT_RESPONSE.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
