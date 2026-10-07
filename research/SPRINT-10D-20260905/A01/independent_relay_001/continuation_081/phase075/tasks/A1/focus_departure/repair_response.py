"""One exact compensated repair departure from beta3; binary64 diagnostics only."""
import ast,cmath,math,json,time
from pathlib import Path
from fractions import Fraction
OUT=Path(__file__).resolve().parent;PARENT=OUT.parent;OLD=PARENT.parents[2]/'phase_074'
helpers=(OLD/'updated_finite_response.py').read_text(encoding='utf-8-sig')
names={'leg','gauss','jn','hankels','factor','rhs_solve'}
exec(compile(ast.Module(body=[n for n in ast.parse(helpers).body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),'frozen_helpers','exec'))
own=(PARENT/'current_response.py').read_text(encoding='utf-8-sig')
exec(compile(ast.Module(body=[n for n in ast.parse(own).body if isinstance(n,ast.FunctionDef)],type_ignores=[]),'frozen_response_functions','exec'))
prior=json.loads((PARENT/'CURRENT_RESPONSE.json').read_text(encoding='utf-8'))
fixture=prior['rows'][-1]
beta_strings=fixture['beta_rational'];beta=[float(Fraction(v)) for v in beta_strings]
zeta_strings=['0']*18;zeta_strings[0]='7/10';zeta_strings[1]='2/5';zeta_strings[17]='-8/5';zeta=[float(Fraction(v)) for v in zeta_strings]
assert all(Fraction('-.2')<=Fraction(b)+Fraction(z)<=Fraction('1.8') for b,z in zip(beta_strings,zeta_strings))
M=72;Q=240;x,weight=gauss(Q);P=[leg(mu,M) for mu in x];ha=hankels(6,M)
ph=[cmath.exp(2j*(1-mu)) for mu in x];B=[[bern(mu,j) for j in range(9)] for mu in x]
start=time.time();base=[]
for i,bs in enumerate([beta[:9],beta[9:]]):
 known=[complex(float(z[0]),float(z[1])) for z in fixture['shapes'][i]['coeffs']]
 base.append(solve(bs,True,known));print('base',i,base[-1]['sampled_trace_max'],flush=True)
delta=[a*p-b/p for a,b,p in zip(base[0]['_far'],base[1]['_far'],ph)]
wc=[[sum(zeta[9*i+j]*base[i]['_dco'][j][n] for j in range(9)) for n in range(M+1)] for i in range(2)]
wd=[a*p-b/p for a,b,p in zip(far(wc[0]),far(wc[1]),ph)]
cols=[]
for sign,res in zip([1,-1],base):
 for co in res['_dco']:cols.append([sign*z*(p if sign==1 else 1/p) for z,p in zip(far(co),ph)])
report={'scope':'Prescribed exact departure from beta3, current-field derivatives recomputed, finite diagnostics only until separate certificates','M':M,'Q':Q,'current_beta_strings':beta_strings,'eta_rational':zeta_strings,'base':[{k:v for k,v in s.items() if not k.startswith('_')} for s in base],'selected_derivative_coeffs':[encode(c) for c in wc],'current_norm':norm(delta),'half_J_gradient':[pairing(delta,c) for c in cols],'selected_half_J_slope':pairing(delta,wd),'selected_derivative_norm':norm(wd),'full_linear_norm':norm([a+b for a,b in zip(delta,wd)]),'eta_max':max(abs(v) for v in zeta),'rows':[]}
print('current_departure_direction',json.dumps({k:report[k] for k in ['current_norm','selected_half_J_slope','selected_derivative_norm','full_linear_norm']}),flush=True)
(OUT/'REPAIR_RESPONSE.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
for tstr in ['1/1000','1/2','1']:
 t=float(Fraction(tstr));bst=[Fraction(b)+Fraction(tstr)*Fraction(z) for b,z in zip(beta_strings,zeta_strings)]
 shapes=[solve([float(v) for v in bst[:9]]),solve([float(v) for v in bst[9:]])]
 nd=[a*p-b/p for a,b,p in zip(shapes[0]['_far'],shapes[1]['_far'],ph)]
 rem=[a-b-t*c for a,b,c in zip(nd,delta,wd)]
 row={'t':tstr,'beta_rational':[str(v) for v in bst],'shapes':[{k:v for k,v in s.items() if not k.startswith('_')} for s in shapes],'norm':norm(nd),'remainder_norm':norm(rem),'remainder_over_t_squared':norm(rem)/t**2,'squared_norm_secant':(norm(nd)**2-norm(delta)**2)/t}
 report['rows'].append(row);(OUT/'REPAIR_RESPONSE.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 print('step',json.dumps({k:v for k,v in row.items() if k not in ['beta_rational','shapes']}),flush=True)
report['elapsed_seconds']=time.time()-start
(OUT/'REPAIR_RESPONSE.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
