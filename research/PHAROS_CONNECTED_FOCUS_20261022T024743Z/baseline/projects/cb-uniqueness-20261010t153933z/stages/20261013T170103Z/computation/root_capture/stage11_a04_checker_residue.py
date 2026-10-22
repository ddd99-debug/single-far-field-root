"""sub42 Stage11: finite exact pole reconstruction; DEFAULT pharos compute only.
No parameter sampling, physical search, or user data. CPU120s/RAM1GiB.
"""
import resource
resource.setrlimit(resource.RLIMIT_CPU,(120,120))
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
import json
from pathlib import Path
from functools import lru_cache
import sympy as S

names='a e v c g d1 d2 r1 r2 t1 t2 x y tau u l J k2'.split()
symbols={name:S.Symbol(name) for name in names}
globals().update(symbols)
jets={value:(name,0) for name,value in symbols.items()}
def symbol_derivative(value):
    if value==k2: return S.Integer(0)
    if value==tau: return -2*l*tau
    name,order=jets[value]
    answer=S.Symbol(name+str(order+1))
    jets[answer]=(name,order+1)
    return answer
@lru_cache(maxsize=3000)
def derivative(value):
    return S.expand(sum(S.diff(value,z)*symbol_derivative(z) for z in value.free_symbols))
def add(*arrays):
    keys=set().union(*(a.keys() for a in arrays)) if arrays else set()
    return {q:tuple(S.expand(sum(a.get(q,(0,0))[i] for a in arrays)) for i in range(2)) for q in keys}
def scale(array,value):
    return {q:tuple(S.expand(z*value) for z in pair) for q,pair in array.items()}
def T(array):
    return {q:(S.expand(derivative(cc)+l*cc-tau*(q-1)*ss),
               S.expand(derivative(ss)+l*ss+tau*(q-1)*cc)) for q,(cc,ss) in array.items()}
def M(array,xx,yy):
    return add(*({q+1:((xx*cc-yy*ss)/2,(yy*cc+xx*ss)/2),
                   q-1:((xx*cc+yy*ss)/2,(-yy*cc+xx*ss)/2)} for q,(cc,ss) in array.items()))
def Mr(array,degree):
    for _ in range(degree): array=M(array,x,y)
    return array
xi1=derivative(x)-tau*y
xi2=derivative(y)+tau*x
eta1=derivative(xi1)-tau*xi2
eta2=derivative(xi2)+tau*xi1
K=x*x+y*y
def Q(array,degree):
    result=add(scale(Mr(T(T(array)),degree),degree+1),scale(Mr(array,degree),S.Rational(degree+1,4)*K))
    if degree:
        result=add(result,scale(Mr(M(T(array),xi1,xi2),degree-1),degree*(degree+1)),
                   scale(Mr(M(array,eta1,eta2),degree-1),S.Rational(degree*(degree+1),4)))
    if degree>=2:
        result=add(result,scale(Mr(M(M(array,xi1,xi2),xi1,xi2),degree-2),S.Rational(5*degree*(degree-1)*(degree+1),24)))
    if degree==0: result=add(result,scale(array,k2))
    return result
wall={1:{1:a,2:tau*u/2-v,3:c,4:d1,5:r1,6:t1},
      2:{1:e,2:tau*u/2+v,3:g,4:d2,5:r2,6:t2}}
@lru_cache(None)
def comp(i,total,count):
    if not count: return S.Integer(total==0)
    return S.expand(sum(wall[i].get(j,0)*comp(i,total-j,count-1) for j in range(1,total+1)))
@lru_cache(None)
def D(j,q,h):
    return sum((-1)**(h-vv)*S.binomial(-1+S.Rational(j+q,2),vv)*S.binomial(S.Rational(j-q,2),h-vv)
               for vv in range(h+1))
co=(1,0,-1,0); si=(0,1,0,-1)
def U(i,degree,rows):
    answer=0
    for j in range(degree):
        for q,(cc,ss) in rows[j].items():
            for h in range(1,degree-j+1):
                phase=(h+(q if i==2 else 0))%4
                answer+=comp(i,degree-j,h)*D(j,q,h)*(co[phase]*cc+si[phase]*ss)
    return S.expand(answer)

rows=[{},{}]
lead={0:(S.Integer(0),S.Integer(1))}
edge_checks={}
for j in range(2,6):
    source=scale(add(*(Q(rows[j-2-aa],aa) for aa in range(j-1))),-1)
    edge=scale(Q(lead,j-2),-1)
    edge_checks[str(j)]=str(source.get(2-j,(0,0)))
    row={}
    for q in range(2-j,j,2):
        sourcepair=edge.get(q,(0,0)) if q==2-j else source.get(q,(0,0))
        divisor=2*(j-q) if q==2-j else (j-q)*(j+q-2)
        row[q]=tuple(S.expand(z/S.Integer(divisor)) for z in sourcepair)
    hc=-U(1,j,rows)-sum(pair[0] for pair in row.values())
    hs=-si[j%4]*(U(2,j,rows)+sum(si[q%4]*pair[1] for q,pair in row.items())) if j%2 else (2*J if j==2 else S.Integer(0))
    row[j]=(S.expand(hc),S.expand(hs))
    rows.append(row)
    print('residue row',j,'terms',sum(len(S.Add.make_args(z)) for pair in row.values() for z in pair),flush=True)

G=scale(add(*(Q(rows[4-aa],aa) for aa in range(5))),-1)
edge=scale(Q(lead,4),-1)
Rminus=S.expand(U(1,6,rows)+U(2,6,rows)+edge.get(-4,(0,0))[0]/10+G.get(0,(0,0))[0]/12+G.get(4,(0,0))[0]/8)
Vstar=k2+K/4-tau*tau+derivative(l)+l*l
Vaux=(derivative(a*e)+(derivative(a)*x-derivative(e)*y)/2-derivative(v)/2+u*(2*a*e+a*x-e*y-v-x*y/2))/tau
Vaux+=3*(a*y+e*x)/2+(x*x-y*y)/2
B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2
B+=tau*(a*derivative(a)-e*derivative(e))-a*e*tau*tau-derivative(a)*derivative(e)-tau*(derivative(a)*y+derivative(e)*x)
B-=3*tau*u*(a*y+e*x)+tau*u*(x*x-y*y)+tau*tau*x*y/2
B+=u*u*(-2*a*e-a*x+e*y+v+x*y/2)+u*(-2*derivative(a*e)-derivative(a)*x+derivative(e)*y+derivative(v))+v*tau*tau
def Jcal(z):
    return derivative(derivative(z))+4*l*derivative(z)+(K-9*tau*tau+4*derivative(l)+4*l*l)*z
Gminus=x*y*(derivative(l)+l*l-tau*tau)+(x*xi2+y*xi1)*l+tau*(x*xi1-y*xi2)+K*x*y/4+(x*eta2+y*eta1)/4+S.Rational(5,12)*xi1*xi2
R=(v/2-a*e)*Vstar+(-a*Jcal(x)+e*Jcal(y))/8+S.Rational(3,4)*tau*(a*derivative(y)+e*derivative(x))+l*tau*(a*y+e*x)/4+Gminus/4
Hc=-5*a*a+2*e*e-Vaux-Vstar/16+tau*tau/2-l*u/2-u*u-derivative(u)/4
Jvalues=[J]+[S.Symbol('J'+str(i)) for i in range(1,4)]
A=[S.expand(Rminus.coeff(symbol)) for symbol in Jvalues]
H0=Rminus.subs({symbol:0 for symbol in Jvalues})
def adjoint(z):
    return S.expand(-derivative(z)-(4*u+2*l)*z)
adj=A[0]+adjoint(A[1])+adjoint(adjoint(A[2]))+adjoint(adjoint(adjoint(A[3])))
target=2*(d1-d2+B)+R/2+tau*(derivative(Hc)+2*u*Hc)
checks={'linearity_in_J_jets':S.expand(Rminus-H0-sum(cc*ss for cc,ss in zip(A,Jvalues))),
        'A3':S.expand(A[3]-tau/16),
        'fifth_d1':S.expand(S.diff(Rminus,d1)-(Vstar/4+2*J)),
        'fifth_d2':S.expand(S.diff(Rminus,d2)-(Vstar/4-2*J)),
        'adjoint_identity_22':S.expand(adj-target)}
project=Path(__file__).resolve().parent.parent
candidate=project/'stages/20261013T170103Z/independent/A04/checker/sources/proof_first_available/FULL_POLE_EXPANSION.txt'
candidate_expr=S.sympify('\n'.join(candidate.read_text().splitlines()[1:]),locals={str(v):v for v in jets}|symbols)
checks['full_author_pole_expansion_difference']=S.expand(Rminus-candidate_expr)
payload={'stage':'20261013T170103Z','checker':'sub42','all_parameter_exact':True,
         'edge_no_residue_checks':edge_checks,
         'rows':[{str(q):[str(z) for z in pair] for q,pair in row.items()} for row in rows],
         'Rminus':str(Rminus),'J_coefficients':[str(z) for z in A],
         'checks':{key:str(val) for key,val in checks.items()},
         'resources':{'cpu_seconds':120,'address_space_bytes':1024**3}}
output=Path(__file__).with_suffix('.json')
output.write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({'checks':payload['checks'],'output':str(output)},indent=2),flush=True)
