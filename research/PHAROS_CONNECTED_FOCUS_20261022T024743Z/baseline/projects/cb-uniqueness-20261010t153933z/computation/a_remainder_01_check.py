"""Nonauthor whole finite-certificate check. Run only by pharos compute DEFAULT.

New implementation of the printed finite recurrence, with a two-component
Laurent array. The A06 manuscript enters only after generation, as the target
certificate and candidate primitive. No old program is imported or executed.
Outputs are confined to the new a_remainder_01_check directory.
"""
import ast
import hashlib
import json
import re
import sys
import time
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

sys.setrecursionlimit(20000)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'computation/a_remainder_01_check'
OUT.mkdir(exist_ok=False)
STAGE = ROOT / 'stages/20261014T075449Z'
DOC = STAGE / 'authors/A/round06/PROOF.md'
started = time.monotonic()
bases = ['a','e','c','g','d1','d2','r1','r2','t1','t2','h1','h2',
         'z1','z2','l','u','v','x','y','I','J','V','K1','K2','K0','Km1']
names = ['tau','k2','tauInv']
nextname = {}
for b in bases:
    chain = [b]+[b+str(j) for j in range(1,9)]
    names.extend(chain)
    nextname.update(zip(chain,chain[1:]))
assert len(names) == len(set(names))
RING, *symbols = ring(','.join(names), QQ)
E = dict(zip(names,symbols))
globals().update(E)
ind = {s:j for j,s in enumerate(names)}
succ = {ind[s]:ind[t] for s,t in nextname.items()}
Z = RING.zero
ONE = RING.one

def normal(p):
    result = {}
    for m,c0 in p.items():
        mm = list(m)
        k = min(mm[ind['tau']],mm[ind['tauInv']])
        mm[ind['tau']] -= k
        mm[ind['tauInv']] -= k
        key = tuple(mm)
        result[key] = result.get(key,QQ.zero)+c0
    return RING.from_dict({m:c0 for m,c0 in result.items() if c0})

def ds(p):
    result = {}
    for m,c0 in p.items():
        for j,pow0 in enumerate(m):
            if not pow0 or names[j] == 'k2':
                continue
            mm = list(m)
            if names[j] in ('tau','tauInv'):
                mm[ind['l']] += 1
                c1 = c0*pow0*(-2 if names[j]=='tau' else 2)
            else:
                assert j in succ, names[j]
                mm[j] -= 1
                mm[succ[j]] += 1
                c1 = c0*pow0
            key = tuple(mm)
            result[key] = result.get(key,QQ.zero)+c1
    return normal(RING.from_dict({m:c0 for m,c0 in result.items() if c0}))

def aj(j,p):
    return normal(tau*(ds(p)+2*j*u*p))

# Each array key is (power,tag); values are [cosine,sine].
def put(out,key,c0,s0):
    old = out.get(key,(Z,Z))
    value = (old[0]+c0,old[1]+s0)
    if value[0] or value[1]: out[key] = value
    elif key in out: del out[key]

def lin(*terms):
    out = {}
    for scalar,ar in terms:
        for key,(c0,s0) in ar.items(): put(out,key,scalar*c0,scalar*s0)
    return out

def deriv(ar):
    out = {}
    for (p,q),(c0,s0) in ar.items():
        put(out,(p,q),ds(c0)+(l-u)*c0-q*tau*s0,
                       ds(s0)+(l-u)*s0+q*tau*c0)
        put(out,(p+1,q),-u*c0-tau*s0,-u*s0+tau*c0)
    return out

def mult(ar,b,c0):
    out = {}
    for (p,q),(cc,ss) in ar.items():
        put(out,(p,q+1),(b*cc-c0*ss)/2,(c0*cc+b*ss)/2)
        put(out,(p,q-1),(b*cc+c0*ss)/2,(-c0*cc+b*ss)/2)
    return out

def radial(ar,j):
    for unused in range(j): ar = mult(ar,x,y)
    return ar

xi = (ds(x)-tau*y,ds(y)+tau*x)
eta = (ds(xi[0])-tau*xi[1],ds(xi[1])+tau*xi[0])
def raiseop(ar,j):
    terms = [(j+1,radial(deriv(deriv(ar)),j)),
             ((j+1)*(x*x+y*y)/4,radial(ar,j))]
    if j:
        terms += [(j*(j+1),radial(mult(deriv(ar),*xi),j-1)),
                  (QQ(j*(j+1),4),radial(mult(ar,*eta),j-1))]
    if j>=2:
        terms += [(QQ(5*j*(j-1)*(j+1),24),
                   radial(mult(mult(ar,*xi),*xi),j-2))]
    if j==0: terms += [(k2,ar)]
    return lin(*terms)

def nproduct(p,q):
    out = {}
    for i,ci in p.items():
        for j,cj in q.items(): out[i+j] = out.get(i+j,Fraction(0))+ci*cj
    return {j:c0 for j,c0 in out.items() if c0}

@lru_cache(None)
def choose(shift,h):
    p = {0:Fraction(1)}
    for j in range(h): p=nproduct(p,{1:Fraction(1,j+1),0:Fraction(shift-j,j+1)})
    return p

def integer_choose(n,h):
    p = Fraction(1)
    for j in range(h): p *= Fraction(n-j,j+1)
    return p

@lru_cache(None)
def displacement(r,q,h):
    out = {}
    for j in range(h+1):
        factor = (-1)**(h-j)*integer_choose((r-q)//2,h-j)
        for p,c0 in choose((r+q)//2,j).items():
            out[p] = out.get(p,Fraction(0))+factor*c0
    return {p:QQ(c0.numerator,c0.denominator) for p,c0 in out.items() if c0}

walls = {1:{2:a,3:tau*u/2-v,4:c,5:d1,6:r1,7:t1,8:h1,9:z1},
         2:{2:e,3:tau*u/2+v,4:g,5:d2,6:r2,7:t2,8:h2,9:z2}}
@lru_cache(None)
def compositions(i,m,h):
    if h==0: return ONE if m==0 else Z
    if m<h: return Z
    return sum((walls[i][j+1]*compositions(i,m-j,h-1)
                for j in range(1,m-h+2)),Z)

def cosine(j): return (1,0,-1,0)[j%4]
def sine(j): return (0,1,0,-1)[j%4]
def addscalar(out,p,value):
    value += out.get(p,Z)
    if value: out[p] = value
    elif p in out: del out[p]

def wallloads(columns,r,low):
    answer = ({},{})
    for j,column in enumerate(columns):
        for (p,q),(cc,ss) in column.items():
            for h in range(1,r-j+1):
                for i,phase in ((1,h),(2,q+h)):
                    value = compositions(i,r-j,h)*(cosine(phase)*cc+sine(phase)*ss)
                    if not value: continue
                    for hpower,cf in displacement(j,q,h).items():
                        if p+hpower>=low: addscalar(answer[i-1],p+hpower,cf*value)
    return answer

def source(columns,r):
    return lin(*[(-1,raiseop(columns[r-2-j],j)) for j in range(r-1)])

def inverses(src,r,low):
    out = {}
    for (p,q),(cc,ss) in src.items():
        assert 2-r<=q<r and (r-q)%2==0
        for j in range(max(0,p-low)):
            factor=QQ((-1)**j*(r+q)**j,(r-q)*2**(j+1))
            put(out,(p-1-j,q),factor*cc,factor*ss)
    return out

def nextrow(columns,r,state):
    low = r-5
    ar = inverses(source(columns,r),r,low) if r>=2 else {}
    u1,u2 = wallloads(columns,r,low)
    powers = set(u1)|set(u2)|{p for p,q in ar}
    for p in powers:
        cc = -u1.get(p,Z)-sum((v0[0] for (pp,q),v0 in ar.items() if pp==p and q<r),Z)
        ss = -sine(r)*(u2.get(p,Z)+sum((sine(q)*v0[1] for (pp,q),v0 in ar.items() if pp==p and q<r),Z)) if r%2 else Z
        put(ar,(p,r),cc,ss)
    for p,value in state.items():
        if p>=low: put(ar,(p,r),Z,value)
    print('generated row',r,'terms',sum(len(c0)+len(s0) for c0,s0 in ar.values()),flush=True)
    return ar

Lam=(a*a-e*e)/2
H4=a**4-6*a*a*e*e+e**4
H6=a**6-15*a**4*e*e+15*a*a*e**4-e**6
first = {2:-Lam,1:-Lam-I,0:2*Lam-I-V,-1:-4*Lam+2*I-2*J+2*V,
         -2:8*Lam-4*I+6*J-4*V,-3:-16*Lam+8*I-14*J+8*V}
second = {4:H4/24,3:I*Lam+H4/4-a*e*v,2:K2,1:K1,0:K0,-1:Km1}
def terminal(columns,r):
    low = r-5
    one,two = wallloads(columns,r,low)
    wall = dict(one)
    for p,value in two.items(): addscalar(wall,p,(-1 if r%4==0 else 1)*value)
    bulk = {}
    for (p,q),(cc,ss) in source(columns,r).items():
        if q not in range(2-r,r,4): continue
        for j in range(max(0,p-low)):
            factor=QQ(2*(-1)**j*(r+q)**j,(r-q)*2**(j+1))
            addscalar(bulk,p-1-j,factor*cc)
    total = dict(wall)
    for p,value in bulk.items(): addscalar(total,p,value)
    return wall,bulk,total

columns=[{(0,0):(Z,ONE)}]
for r in range(1,6): columns.append(nextrow(columns,r,first if r==2 else {}))
W2,B2,E2=terminal(columns,6)
columns=columns[:4]
for r in range(4,8): columns.append(nextrow(columns,r,second if r==4 else {}))
W3,B3,E3=terminal(columns,8)
generated={'W2':W2,'B2':B2,'E2':E2,'W3':W3,'B3':B3,'E3':E3}
print('Generation completed before opening target coefficient text',flush=True)

def inverse_monomial(p):
    assert len(p)==1
    m,cf=next(iter(p.items()))
    answer=RING(1/cf)
    for j,power in enumerate(m):
        if power:
            assert names[j] in ('tau','tauInv')
            answer *= E['tauInv' if names[j]=='tau' else 'tau']**power
    return answer

def parse(s):
    def walk(node):
        if isinstance(node,ast.Constant):
            assert isinstance(node.value,int)
            return RING(node.value)
        if isinstance(node,ast.Name): return E[node.id]
        if isinstance(node,ast.UnaryOp):
            value=walk(node.operand)
            assert isinstance(node.op,(ast.USub,ast.UAdd))
            return -value if isinstance(node.op,ast.USub) else value
        assert isinstance(node,ast.BinOp)
        left=walk(node.left)
        if isinstance(node.op,ast.Pow):
            power=ast.literal_eval(node.right)
            assert isinstance(power,int)
            return left**power if power>=0 else inverse_monomial(left)**(-power)
        right=walk(node.right)
        if isinstance(node.op,ast.Add): return left+right
        if isinstance(node.op,ast.Sub): return left-right
        if isinstance(node.op,ast.Mult): return left*right
        if isinstance(node.op,ast.Div): return left*inverse_monomial(right)
        raise ValueError(ast.dump(node))
    return normal(walk(ast.parse(s.replace('^','**').strip(),mode='eval').body))

body=DOC.read_text()
tables={}
for match in re.finditer(r'^(W2|B2|E2|W3|B3|E3)\[(\d+)\] = (.+)$',body,re.M):
    label,p,text=match.groups()
    key=(label,int(p))
    assert key not in tables
    tables[key]=parse(text)
assert len(tables)==36
residuals={}
inventory={}
def check(label,value):
    value=normal(value)
    residuals[label]=str(value)
    print(label,'ZERO' if not value else 'NONZERO',len(value),flush=True)

for (label,p),target in tables.items():
    got=generated[label].get(p,Z)
    check('generation_'+label+'_'+str(p),got-target)
    used=[names[j] for j in range(len(names)) if any(m[j] for m in target)]
    inventory[label+'_'+str(p)]={'terms':len(target),'variables':used,'sha256':hashlib.sha256(str(target).encode()).hexdigest()}
for order,hi,lo in ((2,6,1),(3,8,3)):
    for p in range(lo,hi+1):
        check('sum_'+str(order)+'_'+str(p),tables['W'+str(order),p]+tables['B'+str(order),p]-tables['E'+str(order),p])

def replace(p,mapping):
    keys={ind[s]:value for s,value in mapping.items()}
    result=Z
    cache={}
    for mon,cf in p.items():
        mm=list(mon)
        product=ONE
        for j,value in keys.items():
            if mm[j]:
                key=(j,mm[j])
                if key not in cache: cache[key]=normal(value**mm[j])
                product=normal(product*cache[key])
                mm[j]=0
        result += product*RING.from_dict({tuple(mm):cf})
    return normal(result)

Vstar=k2+(x*x+y*y)/4-tau*tau+ds(l)+l*l
def jop(z): return ds(ds(z))+4*l*ds(z)+(x*x+y*y-9*tau*tau+4*ds(l)+4*l*l)*z
Gminus=x*y*(ds(l)+l*l-tau*tau)+(x*xi[1]+y*xi[0])*l+tau*(x*xi[0]-y*xi[1])+(x*x+y*y)*x*y/4+(x*eta[1]+y*eta[0])/4+5*xi[0]*xi[1]/12
Rsource=(v/2-a*e)*Vstar+(-a*jop(x)+e*jop(y))/8+3*tau*(a*ds(y)+e*ds(x))/4+l*tau*(a*y+e*x)/4+Gminus/4
Bsource=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2+tau*(a*ds(a)-e*ds(e))-a*e*tau*tau-ds(a)*ds(e)-tau*(ds(a)*y+ds(e)*x)-3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y)-tau*tau*x*y/2+u*u*(-2*a*e-a*x+e*y+v+x*y/2)+u*(-2*ds(a*e)-ds(a)*x+ds(e)*y+ds(v))+v*tau*tau
Qsource=d1-d2+Bsource
Vactual=(ds(a*e)+(ds(a)*x-ds(e)*y)/2-ds(v)/2+u*(2*a*e+a*x-e*y-v-x*y/2))*tauInv+3*(a*y+e*x)/2+(x*x-y*y)/2
substitutions={'V':Vactual,'I1':Qsource*tauInv-2*u*I,'J1':Rsource*tauInv-2*u*J}
for base in ('V','I','J'):
    begin=0 if base=='V' else 1
    for j in range(begin+1,8):
        previous=base+(str(j-1) if j>1 else '')
        substitutions[base+str(j)]=replace(ds(substitutions[previous]),substitutions)
def reduce(p): return replace(p,substitutions)

gg={p:reduce(E2.get(p,Z)) for p in range(1,7)}
ee={p:reduce(E3.get(p,Z)) for p in range(3,9)}
check('g4_primitive',gg[4]+aj(2,H4/24))
check('g3_primitive',gg[3]-reduce(aj(2,-I*Lam-5*H4/24+a*e*v)))
check('e6_primitive',ee[6]-aj(3,H6/720))
check('e5_primitive',ee[5]-reduce(aj(3,7*H6/360+I*H4/24-a*e*(a*a-e*e)*v/6)))
check('e5_before_source',E3.get(5,Z)-aj(3,7*H6/360+I*H4/24-a*e*(a*a-e*e)*v/6)+(5*a**4/24)*(aj(1,I)-Qsource))
F2=-gg[2]-gg[3]+4*gg[4]
F1=-gg[1]-gg[2]+4*gg[3]-16*gg[4]
SJ=-(5*a**4-6*a*a*e*e+5*e**4)/12
SI=-133*(a**4+e**4)/12+23*a*a*e*e/2-6*a*e*v-Lam*V
t0text=body.split('    T0 = ',1)[1].split('\n\n',1)[0].strip().rstrip('.')
T0=parse(' '.join(t0text.splitlines()))
Tlocal=T0+(QQ(11,2)*SJ-a*e*v)*V
aux={m.group(1):parse(m.group(2)) for m in re.finditer(r'^(FI|FC) = (.+)$',body,re.M)}
assert set(aux)=={'FI','FC'}
FI,FC=aux['FI'],aux['FC']
H=6*a*a-e*e+(u*u-tau*tau)/4
e30=replace(ee[3],{base+(str(j) if j else ''):Z for base in ('K1','K2') for j in range(9)})
Pk=Lam*K1+(I+8*Lam)*K2
check('K_groups',ee[3]-e30-reduce(aj(3,Pk))-(a*a/2)*aj(2,K1)-(H-I)*aj(2,K2))
check('R_G',e30+(a*a/2)*F1+(H-I)*F2-reduce(aj(3,-I**3/3-6*Lam*I*I+SJ*J))-I*FI-FC)
check('R_FI',FI-reduce(aj(2,SI)))
check('R_FC',FC-reduce(SI*Qsource+aj(3,Tlocal)))
Phi=Pk-I**3/3-6*Lam*I*I+SJ*J+SI*I+Tlocal
res=reduce(E3.get(3,Z)-aj(3,Phi))
check('entire_e3_minus_A3Phi',replace(res,{'K11':F1*tauInv-4*u*K1,'K21':F2*tauInv-4*u*K2}))
for base in ('K0','Km1'):
    indices=[ind[base+(str(j) if j else '')] for j in range(9)]
    for p in range(3,9):
        terms=RING.from_dict({m:cf for m,cf in E3.get(p,Z).items() if any(m[j] for j in indices)})
        check(base+'_all_descendants_e'+str(p),terms)
    for label in ('W3','B3'):
        terms=RING.from_dict({m:cf for m,cf in generated[label].get(3,Z).items() if any(m[j] for j in indices)})
        expected=a*e*(u*u-tau*tau)*K0/2 if base=='K0' else Z
        if label=='B3': expected=-expected
        check(label+'_complete_'+base+'_contribution',terms-expected)

# Check the WHOLE assembly and every appended byte, not merely a saved PASS.
whole=(STAGE/'authors/A/round06/WHOLE_REMAINDER_AND_SOURCE.md').read_bytes()
statement=(STAGE/'authors/A/round06/STATEMENT.md').read_bytes()
proof=DOC.read_bytes()
assert proof in whole and statement in whole
source=(STAGE/'authors/A/round06/SOURCE_COMPARISON.md').read_bytes()
assert source.rstrip() in proof
raw=(ROOT/'computation/stage11r2a_a06_generated/RAW_CERTIFICATE.md').read_bytes()
assert raw.rstrip() in proof
extra=whole.replace(statement,b'',1).replace(proof,b'',1)
assembly={'whole_extra':extra.decode(),'statement_in_whole':True,'proof_in_whole':True,
          'source_comparison_in_proof':True,'entire_raw_certificate_in_proof':True}

allzero=all(value=='0' for value in residuals.values())
result={'status':'EXACT_FINITE_CERTIFICATE_CHECK','all_residuals_zero':allzero,
        'number_of_residuals':len(residuals),'row_count':len(tables),
        'auxiliary_count':len(aux),'elapsed_seconds':time.monotonic()-started,
        'native_verified':False,'advice_only':True,'assembly':assembly,
        'whole_sha256':hashlib.sha256(whole).hexdigest(),
        'proof_sha256':hashlib.sha256(proof).hexdigest(),
        'inputs':'Printed recurrence; entire A06 manuscript as comparison target only after generation'}
(OUT/'RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
(OUT/'RESIDUALS.json').write_text(json.dumps(residuals,indent=2)+'\n')
(OUT/'COEFFICIENT_INVENTORY.json').write_text(json.dumps(inventory,indent=2)+'\n')
(OUT/'GENERATED.json').write_text(json.dumps({label:{str(p):str(value) for p,value in data.items()} for label,data in generated.items()},indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
assert allzero
