"""Cross-precision, fixed-degree convergence, and independent projection audit.

All reported numbers remain rounded finite-model diagnostics.
"""
from pathlib import Path
from decimal import Decimal as D,getcontext
import json,time
import second_order_probe as so

P=Path(__file__).resolve().parent
f=so.first;C=f.C
getcontext().prec=640;f.EPS=D(10)**-615;f.PI=f.pi_value()
def load(n,p=480):return json.loads((P/f'second_order_p{p}_N{n}.json').read_bytes())
def modes(r):return {z['l']:z for z in r['second_order_modes']}
def dec(z):return C(D(z[0]),D(z[1]))
def fmt(x):return format(x,'.35E')
runs={n:load(n) for n in (16,24,32,36)}
hi=load(36,640);a=D(hi['alpha']);b=D(hi['beta'])
mm={n:modes(r) for n,r in runs.items()};mh=modes(hi)
fields=('rhs_alpha_beta','v_l','trace_alpha','trace_beta','trace_alpha_abs','trace_beta_abs','det_yj','matrix_2norm_condition_number')
same=[{'l':l,'fields_equal':all(mm[36][l][key]==mh[l][key] for key in fields)} for l in mh]
assert all(x['fields_equal'] for x in same)
selected=(2,3,4,8,12,16,20,24,28,32,36,40,48,56,64,72,80)
convergence=[]
for l in selected:
    final=dec(mm[36][l]['trace_alpha'])
    row={'l':l,'absolute_inner_trace_by_N':{str(n):mm[n][l]['trace_alpha_abs'] for n in runs},
         'relative_change_N32_to_N36_complex_trace':fmt((dec(mm[32][l]['trace_alpha'])-final).norm()/max(D(1),final.norm()))}
    convergence.append(row)

ee=[dec(z) for z in hi['all_first_order_coefficients_full_precision']['e_l']]
cc=[dec(z) for z in hi['all_first_order_coefficients_full_precision']['c_l']]
ps=so.exact_legendre(121)
projection_checks=[]
walls=[]
for r in (a,b):
    projector=so.Projection(r,80,36,ps)
    w=so.wall_data(r,ee,cc,ps,80,projector)
    j,_,_=f.bessel(r,121)
    for l in (1,2,12,20,32,48,80):
        u=so.exact_u(ps,l)
        z=so.pmul([C(so.fd(x)) for x in u],[C()]+w['E'])
        # Project the polynomial U_l*t*E into ordinary Legendre polynomials
        # using exact rational monomial moments, then use the independent
        # identity integral exp(irt)P_n=2*i^n*j_n(r).
        legendre=[]
        for n in range(len(z)):
            legendre.append(sum((x*so.fd(so.monomial_legendre(m,n)) for m,x in enumerate(z)),C())*D(2*n+1)/2)
        integral=sum((coef*C(2)*f.phase_coefficient(n)/C(2*n+1)*j[n] for n,coef in enumerate(legendre)),C())
        polynomial=sum((v.i*so.fd(so.monomial_u(l,m)) for m,v in enumerate(w['Q'])),D(0))
        alternative=-D(2*l+1)/(2*l*(l+1)*w['q'])*(polynomial+(C(0,1)*integral).i)
        diff=abs(alternative-w['rhs'][l])
        assert diff<D('1e-450')
        projection_checks.append({'radius':'alpha' if r==a else 'beta','l':l,
                                  'alternative_Legendre_Bessel_vs_monomial_Taylor_abs_difference':fmt(diff)})
    walls.append(w)

wa,wb=walls
budgets=[]
for l in (2,4,8,12,16,20,24,28,32,36,40):
    ja,ya,jb,yb=wa['j'][l],wa['y'][l],wb['j'][l],wb['y'][l]
    ba,bb=wa['rhs'][l],wb['rhs'][l]
    ratio=(ja*jb+ya*yb)/(ja*ja+ya*ya)
    eta=bb-ratio*ba
    factor=(ja*ja+ya*ya)/abs(ya*jb-yb*ja)
    constant=(D(2*(2*l+1))/D(3*l*(l+1))).sqrt()
    budget=abs(eta)/(2*constant*(1+abs(ratio)))
    budgets.append({'l':l,'eta_finite':fmt(eta),'amplification_abs':fmt(factor),
                    'real_inner_trace_abs':fmt(abs(eta)*factor),
                    'sufficient_uniform_F_error_both_walls_for_half_trace_lower_bound':fmt(budget),
                    'actual_uniform_F_error_proved':False,
                    'warning':'Even a rigorously large single finite coefficient would not contradict smoothness; an unbounded sequence is required.'})

out={'status':'DIAGNOSTIC_AUDIT_PASS; not an interval or whole-system certificate',
     'precision_agreement':'All 79 degrees l=2..80 agree in all eight selected fields at the 45-decimal scientific output precision between 480-digit and 640-digit N36 computations.',
     'precision_field_checks':same,'fixed_degree_convergence':convergence,
     'independent_projection_checks':projection_checks,
     'conditional_transfer_budgets':budgets,
     'mathematical_gap':'No infinite first-order coefficient/normal-derivative tail bound, no uniform second-order F error, no asymptotic l-to-infinity lower bound, no nonlinear equal-data family.'}
(P/'NUMERICAL_AUDIT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':out['status'],'all_79_precision_checks_equal':True,
                  'independent_projection_max_abs_difference':fmt(max(D(z['alternative_Legendre_Bessel_vs_monomial_Taylor_abs_difference']) for z in projection_checks)),
                  'relative_N32_to_N36':{str(z['l']):z['relative_change_N32_to_N36_complex_trace'] for z in convergence},
                  'conditional_transfer_budgets':budgets},indent=2))
