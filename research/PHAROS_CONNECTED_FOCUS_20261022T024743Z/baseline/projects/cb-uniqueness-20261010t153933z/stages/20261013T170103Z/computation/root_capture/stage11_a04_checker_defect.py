"""sub42, Stage11 20261013T170103Z: exact four-defect reconstruction.
Run ONLY via pharos compute DEFAULT. No parameter samples or geometry search.
Independent scaled formal-series implementation of accepted49bf (1)--(7).
CPU <= 120 s, address space <= 1 GiB; output stays beside this script.
"""
import resource
resource.setrlimit(resource.RLIMIT_CPU, (120, 120))
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
import json
from pathlib import Path
from functools import lru_cache
import sympy as S

DEPTH = 4
OUT = Path(__file__).with_suffix('.json')
variables = 'a e v c g d1 d2 r1 r2 t1 t2 x y tau u l I J V k2'.split()
z = {name:S.Symbol(name) for name in variables}
globals().update(z)
jet = {value:(name,0) for name,value in z.items()}

def dz(value):
    if value == k2:
        return S.Integer(0)
    if value == tau:
        return -2*l*tau
    name,order = jet[value]
    result = S.Symbol(name + str(order+1))
    jet[result] = (name,order+1)
    return result

@lru_cache(maxsize=4000)
def derivative(expression):
    return S.expand(sum(S.diff(expression,value)*dz(value)
                        for value in expression.free_symbols))

zero = (S.Integer(0),)*DEPTH
def const(value):
    return (S.sympify(value),)+zero[1:]
def plus(*values):
    return tuple(S.expand(sum(value[j] for value in values)) for j in range(DEPTH))
def scale(value, factor):
    return tuple(S.expand(factor*c) for c in value)
def shift(value, amount):
    return tuple(value[j-amount] if j>=amount else S.Integer(0)
                 for j in range(DEPTH))
def product(left,right):
    return tuple(S.expand(sum(left[j]*right[k-j] for j in range(k+1)))
                 for k in range(DEPTH))
def differentiate(value):
    return tuple(derivative(c) for c in value)

def ap(*arrays):
    keys=set().union(*(a.keys() for a in arrays)) if arrays else set()
    return {q:(plus(*(a.get(q,(zero,zero))[0] for a in arrays)),
               plus(*(a.get(q,(zero,zero))[1] for a in arrays))) for q in keys}
def asc(array,factor):
    return {q:(scale(c,factor),scale(s,factor)) for q,(c,s) in array.items()}
def ash(array,amount):
    return {q:(shift(c,amount),shift(s,amount)) for q,(c,s) in array.items()}

def scaled_T(array):
    # Exact T/n = T0 + epsilon T1; T1 differentiates EVERYTHING to its right.
    result={}
    for q,(cc,ss) in array.items():
        result[q]=(plus(scale(cc,-u),scale(ss,-tau),
                          shift(plus(differentiate(cc),scale(cc,l-u),scale(ss,-q*tau)),1)),
                   plus(scale(ss,-u),scale(cc,tau),
                          shift(plus(differentiate(ss),scale(ss,l-u),scale(cc,q*tau)),1)))
    return result

def M(array,xx,yy):
    pieces=[]
    for q,(cc,ss) in array.items():
        pieces.append({q+1:(scale(plus(scale(cc,xx),scale(ss,-yy)),S.Rational(1,2)),
                              scale(plus(scale(cc,yy),scale(ss,xx)),S.Rational(1,2))),
                       q-1:(scale(plus(scale(cc,xx),scale(ss,yy)),S.Rational(1,2)),
                              scale(plus(scale(cc,-yy),scale(ss,xx)),S.Rational(1,2)))})
    return ap(*pieces)
def Mr(array,degree):
    for _ in range(degree):
        array=M(array,x,y)
    return array

xi1=derivative(x)-tau*y
xi2=derivative(y)+tau*x
eta1=derivative(xi1)-tau*xi2
eta2=derivative(xi2)+tau*xi1
K=x*x+y*y
def scaled_Q(array,degree):
    # Q_degree/n^2; multiplying by epsilon^(degree+1) below makes
    # Q3,Q4 and the irrelevant higher potentials vanish by a PROVEN degree bound.
    out=asc(Mr(scaled_T(scaled_T(array)),degree),degree+1)
    if degree:
        out=ap(out,ash(asc(Mr(M(scaled_T(array),xi1,xi2),degree-1),degree*(degree+1)),1))
    potential=asc(Mr(array,degree),S.Rational(degree+1,4)*K)
    if degree:
        potential=ap(potential,asc(Mr(M(array,eta1,eta2),degree-1),S.Rational(degree*(degree+1),4)))
    if degree>=2:
        potential=ap(potential,asc(Mr(M(M(array,xi1,xi2),xi1,xi2),degree-2),
                                    S.Rational(5*degree*(degree-1)*(degree+1),24)))
    if degree==0:
        potential=ap(potential,asc(array,k2))
    return ap(out,ash(potential,2))

walls={1:{1:a,2:tau*u/2-v,3:c,4:d1,5:r1,6:t1},
       2:{1:e,2:tau*u/2+v,3:g,4:d2,5:r2,6:t2}}
@lru_cache(None)
def composition(side,total,count):
    if count==0:
        return S.Integer(total==0)
    return S.expand(sum(walls[side].get(j,0)*composition(side,total-j,count-1)
                        for j in range(1,total+1)))

@lru_cache(None)
def scaled_D(j,q,h):
    # epsilon^h D_(j,q,h)(1/epsilon), directly from finite products.
    result=zero
    for vv in range(h+1):
        term=const(1)
        for rr in range(vv):
            term=product(term,(S.Integer(1),S.Rational(j+q,2)-rr,0,0))
        term=shift(term,h-vv)
        factor=(-1)**(h-vv)*S.binomial(S.Rational(j-q,2),h-vv)/S.factorial(vv)
        result=plus(result,scale(term,factor))
    return result

cosine=(1,0,-1,0)
sine=(0,1,0,-1)
def normalized_wall(side,degree,rows):
    result=zero
    for j in range(degree):
        for q,(cc,ss) in rows[j].items():
            for h in range(1,degree-j+1):
                phase=(h+(q if side==2 else 0))%4
                mode=plus(scale(cc,cosine[phase]),scale(ss,sine[phase]))
                term=product(scaled_D(j,q,h),mode)
                result=plus(result,scale(shift(term,degree-j-h),composition(side,degree-j,h)))
    return result

A=(a*a-e*e)/2
forced=(-A,-A-I,2*A-I-V,-4*A+2*I+2*V-2*J)
rows=[{0:(zero,const(1))}]
for j in range(1,6):
    source=ap(*(ash(asc(scaled_Q(rows[j-2-aa],aa),-1),aa+1)
                for aa in range(j-1)))
    row={}
    for q in range(2-j,j,2):
        inverse=tuple((-S.Rational(j+q,2))**r/S.Integer(2*(j-q)) for r in range(DEPTH))
        cc,ss=source.get(q,(zero,zero))
        row[q]=(product(cc,inverse),product(ss,inverse))
    u1=normalized_wall(1,j,rows)
    u2=normalized_wall(2,j,rows)
    harmonic_c=scale(plus(u1,*(cc for cc,ss in row.values())),-1)
    if j%2:
        harmonic_s=scale(plus(u2,*(scale(ss,sine[q%4]) for q,(cc,ss) in row.items())),-sine[j%4])
    else:
        harmonic_s=forced if j==2 else zero
    row[j]=(harmonic_c,harmonic_s)
    rows.append(row)
    print('row',j,'exact coefficients',sum(sum(len(S.Add.make_args(c)) for c in pair[0]+pair[1]) for pair in row.values()),flush=True)

wall=plus(normalized_wall(1,6,rows),normalized_wall(2,6,rows))
bulk=zero
for aa in range(5):
    if aa+1>=DEPTH:
        continue
    source=asc(scaled_Q(rows[4-aa],aa),-1)
    for q,den in ((-4,10),(0,6),(4,2)):
        inverse=tuple((-S.Rational(6+q,2))**r/S.Integer(den) for r in range(DEPTH))
        bulk=plus(bulk,shift(product(source.get(q,(zero,zero))[0],inverse),aa+1))
total=plus(wall,bulk)

B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2
B+=tau*(a*derivative(a)-e*derivative(e))-a*e*tau*tau-derivative(a)*derivative(e)
B-=tau*(derivative(a)*y+derivative(e)*x)+3*tau*u*(a*y+e*x)+tau*u*(x*x-y*y)+tau*tau*x*y/2
B+=u*u*(-2*a*e-a*x+e*y+v+x*y/2)+u*(-2*derivative(a*e)-derivative(a)*x+derivative(e)*y+derivative(v))+v*tau*tau
H=a**4-6*a*a*e*e+e**4
expected4=-tau*(derivative(H)+4*u*H)/24
T=I*(a*a-e*e/2)
expected3=-tau*(derivative(T)+4*u*T)+tau*I*(a*derivative(a)+u*a*a)+(a*a/2)*(d1-d2+B)+5*expected4+tau*(derivative(a*e*v)+4*u*a*e*v)
checks={'e6':S.expand(total[0]),'e5':S.expand(total[1]),
        'e4_minus_formula':S.expand(total[2]-expected4),
        'e3_minus_formula_before_primitive':S.expand(total[3]-expected3)}
checks['e3_minus_formula']=S.expand(checks['e3_minus_formula_before_primitive'].subs(
    S.Symbol('I1'),(d1-d2+B)/tau-2*u*I))

project=Path(__file__).resolve().parent.parent
cert=project/'stages/20261013T170103Z/independent/A04/checker/sources/initial/COEFFICIENT_CERTIFICATE.txt'
certificate_check={}
for line in cert.read_text().splitlines():
    if line.startswith(('W6 =','B6 =','W5 =','B5 =','W4 =','B4 =','W3 =','B3 =')):
        label,expr=line.split(' = ',1)
        # I is a REAL symbolic primitive, not SymPy's imaginary unit.
        candidate=S.sympify(expr,locals={str(v):v for v in jet}|z)
        actual=(wall if label[0]=='W' else bulk)[6-int(label[1])]
        certificate_check[label]=str(S.expand(actual-candidate))

def row_print(row):
    return {str(q):{'cos':[str(c) for c in pair[0]],'sin':[str(c) for c in pair[1]]}
            for q,pair in sorted(row.items())}
payload={'stage':'20261013T170103Z','checker':'sub42','algorithm':'normalized epsilon=1/n ring modulo epsilon^4',
         'all_parameter_exact':True,'finite_parameter_samples':False,
         'resources':{'cpu_seconds':120,'address_space_bytes':1024**3},
         'rows':[row_print(row) for row in rows],
         'wall':{str(6-i):str(c) for i,c in enumerate(wall)},
         'bulk':{str(6-i):str(c) for i,c in enumerate(bulk)},
         'total':{str(6-i):str(S.factor(c)) for i,c in enumerate(total)},
         'checks':{name:str(value) for name,value in checks.items()},
         'author_certificate_differences':certificate_check}
OUT.write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({'checks':payload['checks'],'author_certificate_differences':certificate_check,'output':str(OUT)},indent=2),flush=True)
