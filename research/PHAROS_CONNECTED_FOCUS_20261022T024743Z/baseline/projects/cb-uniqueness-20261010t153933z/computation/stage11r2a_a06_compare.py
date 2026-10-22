"""Exact full coefficient and primitive residuals after independent generation.

Author tables enter ONLY as subtrahends/candidate primitives, never as
generation inputs. Run with pharos compute DEFAULT.
"""
import ast, json, re, sys, time, hashlib
from pathlib import Path
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
sys.setrecursionlimit(20000)
BASE=Path(__file__).parent
OUT=BASE/'stage11r2a_a06_generated'
raw=json.loads((OUT/'raw_coefficients.json').read_text())
source=BASE.parent/'stages/20261013T170103Z/authors/A/round07/WHOLE_PERIODIC_TRANSFER.md'
body=source.read_text()
names=raw['names']+['tauInv']
PR,*gens=ring(','.join(names),QQ)
env=dict(zip(names,gens)); globals().update(env)
ix={s:i for i,s in enumerate(names)}
zero=PR.zero; one=PR.one
succ={}
for base in ['a','e','c','g','d1','d2','r1','r2','t1','t2','h1','h2','z1','z2',
             'l','u','v','x','y','I','J','V','K1','K2','K0','Km1']:
    chain=[base]+[base+str(j) for j in range(1,9)]
    succ.update({ix[s]:ix[t] for s,t in zip(chain,chain[1:])})
def canon(p):
    dd={}
    for mon,cf in p.items():
        if mon[ix['tau']] and mon[ix['tauInv']]:
            m=list(mon); cut=min(m[ix['tau']],m[ix['tauInv']])
            m[ix['tau']]-=cut; m[ix['tauInv']]-=cut; mon=tuple(m)
        dd[mon]=dd.get(mon,QQ.zero)+cf
    return PR.from_dict({m:c0 for m,c0 in dd.items() if c0})
def D(p):
    dd={}
    for mon,cf in p.items():
        for i,pow0 in enumerate(mon):
            if not pow0 or i==ix['k2']: continue
            m=list(mon)
            if i in (ix['tau'],ix['tauInv']):
                m[ix['l']]+=1; cc=(2 if i==ix['tauInv'] else -2)*pow0*cf
            else:
                assert i in succ, names[i]
                m[i]-=1; m[succ[i]]+=1; cc=pow0*cf
            m=tuple(m); dd[m]=dd.get(m,QQ.zero)+cc
    return canon(PR.from_dict({m:c0 for m,c0 in dd.items() if c0}))
def A(j,p): return canon(tau*(D(p)+2*j*u*p))
def inv_monomial(p):
    assert len(p)==1, 'Only scalar/tau denominators are allowed'
    mon,cf=next(iter(p.items())); ans=PR(1/cf)
    for i,pow0 in enumerate(mon):
        if pow0:
            assert names[i] in ('tau','tauInv'), names[i]
            ans*=env['tauInv' if names[i]=='tau' else 'tau']**pow0
    return ans
def parse(text):
    def visit(node):
        if isinstance(node,ast.Constant): return PR(node.value)
        if isinstance(node,ast.Name): return env[node.id]
        if isinstance(node,ast.UnaryOp):
            val=visit(node.operand)
            return -val if isinstance(node.op,ast.USub) else val
        if isinstance(node,ast.BinOp):
            lhs=visit(node.left)
            if isinstance(node.op,ast.Pow):
                power=ast.literal_eval(node.right)
                return lhs**power if power>=0 else inv_monomial(lhs)**(-power)
            rhs=visit(node.right)
            if isinstance(node.op,ast.Add): return lhs+rhs
            if isinstance(node.op,ast.Sub): return lhs-rhs
            if isinstance(node.op,ast.Mult): return lhs*rhs
            if isinstance(node.op,ast.Div): return lhs*inv_monomial(rhs)
        raise TypeError(ast.dump(node))
    return canon(visit(ast.parse(text.replace('^','**').strip(),mode='eval').body))
def sub(p,reps):
    keys={ix[s]:val for s,val in reps.items()}
    powers={}; out=zero
    for mon,cf in p.items():
        mm=list(mon); z=one
        for i,val in keys.items():
            if mm[i]:
                key=(i,mm[i])
                if key not in powers: powers[key]=canon(val**mm[i])
                z=canon(z*powers[key]); mm[i]=0
                if not z: break
        if z: out+=z*PR.from_dict({tuple(mm):cf})
    return canon(out)
result={}; residuals={}; START=time.monotonic()
def check(label,p):
    p=canon(p); result[label]={'zero':not bool(p),'terms':len(p)}
    residuals[label]=str(p)
    print(label,'ZERO' if not p else 'NONZERO',len(p),flush=True)
    if p: print(str(p)[:800],flush=True)
def table(section):
    return {m.group(1):parse(m.group(2)) for m in re.finditer(r'^(E\d+|W\d+|B\d+|FI|FC) = (.+)$',section,re.M)}
blocks={}
for heading,nexthead,label in [
    ('## Complete third source e8 through e3','## Complete second source g6 through g1','E3'),
    ('## Complete second source g6 through g1','## Raw third-source wall/bulk coefficient certificate','E2'),
    ('## Raw third-source wall/bulk coefficient certificate','## Raw second-source wall/bulk coefficient certificate','WB3'),
    ('## Raw second-source wall/bulk coefficient certificate','## Final FI, FC coefficient expressions','WB2')]:
    blocks[label]=table(body.split(heading,1)[1].split(nexthead,1)[0])
blocks['aux']=table(body.split('## Final FI, FC coefficient expressions',1)[1])
gen={label:{int(j):parse(expr) for j,expr in raw[label].items()}
     for label in ['E2','W2','B2','E3','W3','B3']}
for order,highest,lowest in [(2,6,1),(3,8,3)]:
    for p in range(highest,lowest-1,-1):
        check(f'R_gen{order}_{p}',gen[f'E{order}'][p]-blocks[f'E{order}'][f'E{p}'])
        for typ in ['W','B']:
            check(f'R_gen{typ}{order}_{p}',gen[f'{typ}{order}'][p]-blocks[f'WB{order}'][f'{typ}{p}'])
        check(f'R_sum{order}_{p}',blocks[f'WB{order}'][f'W{p}']+
              blocks[f'WB{order}'][f'B{p}']-blocks[f'E{order}'][f'E{p}'])

# Full definitions of the geometric sources, reconstructed from accepted inputs.
Lam=(a*a-e*e)/2; H4=a**4-6*a*a*e*e+e**4
H6=a**6-15*a**4*e*e+15*a*a*e**4-e**6
Vstar=k2+(x*x+y*y)/4-tau*tau+l1+l*l
xi1=x1-tau*y; xi2=y1+tau*x
eta1=D(xi1)-tau*xi2; eta2=D(xi2)+tau*xi1
def Jop(z): return D(D(z))+4*l*D(z)+(x*x+y*y-9*tau*tau+4*l1+4*l*l)*z
Gminus=x*y*(l1+l*l-tau*tau)+(x*xi2+y*xi1)*l+tau*(x*xi1-y*xi2)\
       +(x*x+y*y)*x*y/4+(x*eta2+y*eta1)/4+5*xi1*xi2/12
R=(v/2-a*e)*Vstar+(-a*Jop(x)+e*Jop(y))/8\
       +3*tau*(a*y1+e*x1)/4+l*tau*(a*y+e*x)/4+Gminus/4
B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2\
   +tau*(a*a1-e*e1)-a*e*tau*tau-a1*e1-tau*(a1*y+e1*x)\
   -3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y)-tau*tau*x*y/2\
   +u*u*(-2*a*e-a*x+e*y+v+x*y/2)\
   +u*(-2*D(a*e)-a1*x+e1*y+v1)+v*tau*tau
Q=d1-d2+B
Vact=(D(a*e)+(a1*x-e1*y)/2-v1/2\
      +u*(2*a*e+a*x-e*y-v-x*y/2))*tauInv+3*(a*y+e*x)/2+(x*x-y*y)/2
reps={'V':Vact,'I1':Q*tauInv-2*u*I,'J1':R*tauInv-2*u*J}
for base0 in ['V','I','J']:
    start=0 if base0=='V' else 1
    for p in range(start+1,7):
        previous=base0+(str(p-1) if p-1 else '')
        reps[base0+str(p)]=sub(D(reps[previous]),reps)
def reduce(p): return sub(p,reps)
g={j:reduce(gen['E2'][j]) for j in range(1,7)}
ee={j:reduce(gen['E3'][j]) for j in range(3,9)}
check('g4_primitive',g[4]+A(2,H4/24))
check('g3_primitive',g[3]-reduce(A(2,-I*Lam-5*H4/24+a*e*v)))
check('e6_primitive',ee[6]-A(3,H6/720))
check('e5_primitive',ee[5]-reduce(A(3,7*H6/360+I*H4/24-a*e*(a*a-e*e)*v/6)))
F2=-g[2]-g[3]+4*g[4]; F1=-g[1]-g[2]+4*g[3]-16*g[4]
SJ=-(5*a**4-6*a*a*e*e+5*e**4)/12
SI=-133*(a**4+e**4)/12+23*a*a*e*e/2-6*a*e*v-Lam*V
txt=body.split('T0 = ',1)[1].split('```',1)[0].strip().rstrip('.')
T0=parse(' '.join(txt.splitlines()))
newproof=BASE.parent/'stages/20261014T075449Z/authors/A/round06/PROOF.md'
newtxt=newproof.read_text().split('    T0 = ',1)[1].split('\n\n',1)[0].strip().rstrip('.')
check('manuscript_T0_exact',parse(' '.join(newtxt.splitlines()))-T0)
T=T0+(QQ(11,2)*SJ-a*e*v)*V
FI=blocks['aux']['FI']; FC=blocks['aux']['FC']
H=6*a*a-e*e+(u*u-tau*tau)/4
e30=sub(ee[3],{base0+str(p) if p else base0:zero
               for base0 in ['K1','K2'] for p in range(0,8)})
Pk=Lam*K1+(I+8*Lam)*K2
check('R_K_groups',ee[3]-e30-reduce(A(3,Pk))-(a*a/2)*A(2,K1)-(H-I)*A(2,K2))
check('R_G',e30+(a*a/2)*F1+(H-I)*F2\
      -reduce(A(3,-I**3/3-6*Lam*I*I+SJ*J))-I*FI-FC)
check('R_FI',FI-reduce(A(2,SI)))
check('R_FC',FC-reduce(SI*Q+A(3,T)))
Phi=Pk-I**3/3-6*Lam*I*I+SJ*J+SI*I+T
actual=reduce(ee[3]-A(3,Phi))
check('FULL_e3_minus_A3Phi',sub(actual,{'K11':F1*tauInv-4*u*K1,
                                      'K21':F2*tauInv-4*u*K2}))
for base0 in ['K0','Km1']:
    indices=[ix[base0]+j for j in range(9)]
    for p in range(3,9):
        check(f'lower_state_{base0}_e{p}',PR.from_dict({mon:cf for mon,cf in gen['E3'][p].items()
                                        if any(mon[i] for i in indices)}))
# The sealed raw W3/B3 tables suppressed the O(1) second-state term.
# Retain it explicitly in both columns; their sum was already exact.
K0wall=a*e*(u*u-tau*tau)*K0/2
check('R_genW3_3_CORRECTED',gen['W3'][3]-blocks['WB3']['W3']-K0wall)
check('R_genB3_3_CORRECTED',gen['B3'][3]-blocks['WB3']['B3']+K0wall)
out={'status':'EXACT_RATIONAL_RESIDUALS','native_verified':False,
     'all_zero':all(v0['zero'] for v0 in result.values()),'results':result,
     'all_required_combined_and_corrected_zero':all(v0['zero'] for label,v0 in result.items()
             if label not in ['R_genW3_3','R_genB3_3']),
     'raw_table_correction':{'W3_add':str(K0wall),'B3_add':str(-K0wall),
                            'K0':'the actual [n^0] coefficient of the complete Z2'},
     'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'generator_output_sha256':hashlib.sha256((OUT/'raw_coefficients.json').read_bytes()).hexdigest(),
     'elapsed_seconds':time.monotonic()-START}
(OUT/'residual_summary.json').write_text(json.dumps(out,indent=2)+'\n')
(OUT/'full_residuals.json').write_text(json.dumps(residuals,indent=2)+'\n')
print('COMPLETE original_tables_exact',out['all_zero'],
      'corrected_combined',out['all_required_combined_and_corrected_zero'],
      'seconds',out['elapsed_seconds'],flush=True)
