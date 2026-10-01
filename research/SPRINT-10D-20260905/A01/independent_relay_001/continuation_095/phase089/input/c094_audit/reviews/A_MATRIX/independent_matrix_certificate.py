"""Independent trace-composition/interval audit; standard library only.

The author's displayed A/rhs had been exposed before this independently written
program. Multiplication is built by polynomial recurrence, and A is assembled
by complex boundary-trace composition, not the displayed expanded formula.
All certification uses directed decimal intervals. Decimal Gaussian solutions
are only exact-decimal candidates, subsequently checked by interval residuals.
"""
from decimal import Decimal, Context, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction
from math import factorial
from pathlib import Path
import hashlib
import json
import time

getcontext().prec = 110
LOW = Context(prec=110, rounding=ROUND_FLOOR)
HIGH = Context(prec=110, rounding=ROUND_CEILING)
D = Decimal
OUT = Path(__file__).resolve().parent


class Box:
    __slots__ = ('lo', 'hi')
    def __init__(self, lo=0, hi=None):
        if isinstance(lo, Box):
            self.lo, self.hi = lo.lo, lo.hi
        elif isinstance(lo, Fraction):
            self.lo = LOW.divide(D(lo.numerator), D(lo.denominator))
            self.hi = HIGH.divide(D(lo.numerator), D(lo.denominator))
        else:
            self.lo, self.hi = D(lo), D(lo if hi is None else hi)
        assert self.lo <= self.hi
    def __add__(x, y):
        y = Box(y)
        return Box(LOW.add(x.lo, y.lo), HIGH.add(x.hi, y.hi))
    __radd__ = __add__
    def __neg__(x):
        return Box(x.hi.copy_negate(), x.lo.copy_negate())
    def __sub__(x, y): return x + (-Box(y))
    def __rsub__(x, y): return Box(y) + (-x)
    def __mul__(x, y):
        y = Box(y)
        corners = [(a,b) for a in (x.lo,x.hi) for b in (y.lo,y.hi)]
        return Box(min(LOW.multiply(a,b) for a,b in corners),
                   max(HIGH.multiply(a,b) for a,b in corners))
    __rmul__ = __mul__
    def __truediv__(x, y):
        y = Box(y)
        assert not y.lo <= 0 <= y.hi
        return x * Box(LOW.divide(D(1),y.hi),HIGH.divide(D(1),y.lo))
    def __rtruediv__(x,y): return Box(y)/x
    def __pow__(x,n):
        if n < 0: return 1/(x**(-n))
        v = Box(1)
        for _ in range(n): v = v*x
        return v
    def root(x):
        assert x.lo >= 0
        # Decimal sqrt is correctly rounded; one adjacent representable
        # value on each side encloses the exact positive root.
        return Box(x.lo.sqrt().next_minus(),x.hi.sqrt().next_plus())
    def absbound(x): return max(x.lo.copy_abs(),x.hi.copy_abs())
    def center(x): return (x.lo+x.hi)/2
    def encode(x): return [str(x.lo),str(x.hi)]


def upsum(values):
    total = D(0)
    for v in values: total = HIGH.add(total,v)
    return total


def atan_inverse(q, count=180):
    partial = sum((Fraction((-1)**n,(2*n+1)*q**(2*n+1))
                   for n in range(count)),Fraction(0))
    error = Fraction(1,(2*count+1)*q**(2*count+1))
    return Box(Box(partial).lo,Box(partial+error).hi)


pi = 16*atan_inverse(5)-4*atan_inverse(239)
T = ((160*pi*pi-375).root()-15)/4
a = (pi*pi+T).root()-pi
b = a+2*pi
q = a/b


def sincos(x):
    sint, cost = x, Box(1)
    sins, coss = sint, cost
    for n in range(1,181):
        sint = -sint*x*x/((2*n)*(2*n+1))
        cost = -cost*x*x/((2*n-1)*(2*n))
        sins, coss = sins+sint,coss+cost
    error = Box(Fraction(8**362,factorial(362))).hi
    return sins+Box(-error,error),coss+Box(-error,error)


def radial(x, maxdegree):
    sx,cx = sincos(x)
    irregular = [-cx/x, -cx/(x*x)-sx/x]
    for l in range(1,maxdegree):
        irregular.append((2*l+1)*irregular[-1]/x-irregular[-2])
    regular = []
    leading = Box(1)
    for l in range(maxdegree+1):
        if l: leading = leading*x/(2*l+1)
        summand = total = Box(1)
        for n in range(1,181):
            summand = -summand*x*x/(2*n*(2*l+2*n+1))
            total = total+summand
        next_ratio = Box(64)/(362*(2*l+363))
        error = (summand.absbound()*next_ratio/(1-next_ratio)).hi
        regular.append(leading*(total+Box(-error,error)))
    return regular,irregular


def multiply_mu(coeffs):
    result = {}
    for l,c in coeffs.items():
        result[l+1] = result.get(l+1,Fraction(0))+c*Fraction(l+1,2*l+1)
        if l:
            result[l-1] = result.get(l-1,Fraction(0))+c*Fraction(l,2*l+1)
    return result


def multiply_p3_column(l):
    once = multiply_mu({l:Fraction(1)})
    thrice = multiply_mu(multiply_mu(once))
    degrees = set(once)|set(thrice)
    result = {j:(5*thrice.get(j,0)-3*once.get(j,0))/2 for j in degrees}
    result = {j:c for j,c in result.items() if c}
    assert all(c>0 for c in result.values()) and sum(result.values())==1
    assert min(result)>=0 and max(result)<=l+3
    return result


def cadd(x,y): return x[0]+y[0],x[1]+y[1]
def cmul(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


MAXDEG = 220
HEAD = 32
FINISH = 200
ja,ya = radial(a,MAXDEG)
jb,yb = radial(b,MAXDEG)
E = []
for l in range(MAXDEG+1):
    den = ja[l]*ja[l]+ya[l]*ya[l]
    E.append(((jb[l]*ja[l]+yb[l]*ya[l])/den,
              (yb[l]*ja[l]-jb[l]*ya[l])/den))
E[0] = (q,Box(0))
E[3] = (q**4*(15-6*b*b)/(15-6*a*a),Box(0))
alpha = -1/(a*b)
beta = -1/(b*b*E[3][0])
gamma = -1/(a*a)
v = Box('0.1')
M = [multiply_p3_column(l) for l in range(MAXDEG+1)]


def m(r,c): return M[c].get(r,Fraction(0)) if 0<=c<=MAXDEG else Fraction(0)


def trace_column(c,u):
    """Im[(alpha+beta*zeta# M) E (1+zeta M) P_c]."""
    inner = {c:(Box(1),Box(0))}
    for j,val in M[c].items():
        inner[j] = cadd(inner.get(j,(Box(0),Box(0))),(u*val,v*val))
    result = {}
    for j,zc in inner.items():
        propagated = cmul(E[j],zc)
        result[j] = cadd(result.get(j,(Box(0),Box(0))),
                         (alpha*propagated[0],alpha*propagated[1]))
        for r,val in M[j].items():
            term = cmul((beta*u*val,-beta*v*val),propagated)
            result[r] = cadd(result.get(r,(Box(0),Box(0))),term)
    return {r:value[1] for r,value in result.items()}


plane = []
for l in range(MAXDEG+1):
    val = ((2*l+1)*(jb[l]-E[l][0]*ja[l]),-(2*l+1)*E[l][1]*ja[l])
    for _ in range(l%4): val = (-val[1],val[0])
    plane.append((Box(0),Box(0)) if l in (0,3) else val)


def load(r,u,phase):
    # phase1 is -i f, and both multiplication signs follow directly from
    # the conjugated normal factor rather than expanded source formulas.
    def component(l):
        re,im = plane[l]
        return (re,im) if phase==0 else (im,-re)
    pr,pi_ = component(r)
    im = alpha*pi_
    for c in range(max(0,r-3),r+4):
        cr,ci = component(c)
        im = im+cmul((beta*u*m(r,c),-beta*v*m(r,c)),(cr,ci))[1]
    return im/gamma


def make_rows(u,last_shifted):
    rows = [{} for _ in range(last_shifted+4)]
    for c in range(last_shifted+10):
        for r,value in trace_column(c,u).items():
            if r<len(rows): rows[r][c] = value
    return rows


zero_rows = make_rows(Box(0),HEAD-1)
Dhead = [zero_rows[n+3][n] for n in range(HEAD)]
assert all(not z.lo<=0<=z.hi for z in Dhead)


def scaled_rows(u,last_shifted):
    raw = make_rows(u,last_shifted)
    scale = [Dhead[n] if n<HEAD else raw[n+3][n] for n in range(last_shifted+1)]
    assert all(not z.lo<=0<=z.hi for z in scale)
    rows = [{c:value/scale[n] for c,value in raw[n+3].items()}
            for n in range(last_shifted+1)]
    # The diagonal quotient is exactly 1 in every tail row, by definition.
    for n in range(HEAD,last_shifted+1): rows[n][n]=Box(1)
    return raw,rows,scale


def solve_candidate(matrix, right):
    """Decimal elimination creates a candidate, never a certificate."""
    n = len(matrix)
    width = len(right[0])
    work = [list(matrix[j])+list(right[j]) for j in range(n)]
    for c in range(n):
        pivot = max(range(c,n),key=lambda r:abs(work[r][c]))
        assert work[pivot][c]
        work[c],work[pivot] = work[pivot],work[c]
        for r in range(c+1,n):
            if not work[r][c]: continue
            factor = work[r][c]/work[c][c]
            work[r][c] = D(0)
            for j in range(c+1,n+width):
                if work[c][j]: work[r][j] -= factor*work[c][j]
    solution = [[D(0)]*width for _ in range(n)]
    for r in range(n-1,-1,-1):
        for k in range(width):
            solution[r][k] = (work[r][n+k]-sum((work[r][c]*solution[c][k]
                                                   for c in range(r+1,n)),D(0)))/work[r][r]
    return solution


def odd_product(n):
    product = 1
    for j in range(1,n+1,2): product *= j
    return product


rho = Fraction(1,10**18)
qp = Fraction(105,1000)
ar = Fraction(21,800)
qreal = Fraction(16,5)*(3*ar*qp**3+qp**2+qp**4+qp**6)
qtail = (qreal*(1+rho)+Fraction(1024,100)*rho+Fraction(84,100)*rho*qp**3)/(1-Fraction(1001,1000)*rho)
assert qtail < Fraction(35965,10**6)
tail_box = Box(qtail)


preconditioners = []
def certify_inverse(left,right):
    u = Box(left,right)
    _,B,_ = scaled_rows(u,HEAD-1)
    center_u = Box((D(left)+D(right))/2)
    _,Bmid,_ = scaled_rows(center_u,HEAD-1)
    core = [[Bmid[r].get(c,Box(0)).center() for c in range(HEAD)] for r in range(HEAD)]
    R = solve_candidate(core,[[D(r==c) for c in range(HEAD)] for r in range(HEAD)])
    remainder_rows = []
    for r in range(HEAD):
        vals = []
        for c in range(HEAD+9):
            value = Box(int(r==c))-sum((R[r][j]*B[j].get(c,Box(0)) for j in range(HEAD)),Box(0))
            vals.append(value.absbound())
        remainder_rows.append(upsum(vals))
    contraction = max(tail_box.hi,max(remainder_rows))
    pnorm = max(D(1),max(upsum(abs(x) for x in row) for row in R))
    data = {'u':[str(left),str(right)],'head_dimension':HEAD,
            'last_retained_column':HEAD+8,'contraction_upper':str(contraction),
            'finite_core_remainder_upper':str(max(remainder_rows)),
            'infinite_tail_upper':str(tail_box.hi),'P_norm_upper':str(pnorm),
            'R_exact_decimal':[[str(x) for x in row] for row in R]}
    preconditioners.append(data)
    return contraction,pnorm


def certify_endpoint(u):
    contraction,pnorm = certify_inverse(u,u)
    assert contraction < 1
    raw,B,scale = scaled_rows(Box(u),FINISH+3)
    core = [[B[r].get(c,Box(0)).center() for c in range(FINISH+1)] for r in range(FINISH+1)]
    forcing = [[load(r+3,Box(u),phase)/scale[r] for phase in (0,1)] for r in range(FINISH+4)]
    h = solve_candidate(core,[[f.center() for f in row] for row in forcing[:FINISH+1]])
    true_residual = []
    all_errors = []
    remote_bound = Box(Fraction(20000*70**(FINISH+4),odd_product(2*(FINISH+4)-1))).hi
    for phase in (0,1):
        residual = max((sum((value*h[c][phase] for c,value in B[r].items() if c<=FINISH),Box(0))
                        -forcing[r][phase]).absbound() for r in range(FINISH+4))
        residual = max(residual,remote_bound)
        error = HIGH.divide(HIGH.multiply(pnorm,residual),LOW.subtract(D(1),contraction))
        true_residual.append(residual)
        all_errors.append(error)
    C = [[None,None],[None,None]]
    for rr in (1,2):
        row_norm = upsum(z.absbound() for z in raw[rr].values())
        for phase in (0,1):
            value = sum((z*h[c][phase] for c,z in raw[rr].items()),Box(0))-load(rr,Box(u),phase)
            error = HIGH.multiply(row_norm,all_errors[phase])
            C[rr-1][phase] = value+Box(-error,error)
    determinant = C[0][0]*C[1][1]-C[0][1]*C[1][0]
    data = {'u':str(u),'compatibility':[[z.encode() for z in row] for row in C],
            'determinant':determinant.encode(),'true_infinite_residual_upper':list(map(str,true_residual)),
            'infinite_solution_error_upper':list(map(str,all_errors)),
            'forcing_remote_tail_upper':str(remote_bound),
            'approximant_max_abs':[str(max(abs(row[j]) for row in h)) for j in (0,1)],
            'candidate_exact_decimal':[[str(x) for x in row] for row in h]}
    print(json.dumps({k:v for k,v in data.items() if k!='candidate_exact_decimal'}),flush=True)
    return data


def main():
    started = time.time()
    assert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)
    assert D('.100')<q.lo<q.hi<D('.101')
    assert D('-.21')<alpha.lo<alpha.hi<D('-.20') and D(8)<beta.lo<beta.hi<D(9)
    radial_seeds = []
    for x,y in ((a,ya),(b,yb)):
        ratio = x*y[32]/(63*y[31])
        norm = -y[32]*x**33/odd_product(63)
        assert D('.97')<ratio.lo<ratio.hi<D(1)
        assert D(1)<norm.lo<norm.hi<D(2)
        radial_seeds.append({'R32':ratio.encode(),'normalized_v32':norm.encode()})
    resonances = {}
    for l in (1,2,4,5,6):
        value = jb[l]*ya[l]-yb[l]*ja[l]
        assert not value.lo<=0<=value.hi
        resonances[str(l)] = value.encode()
    assert (b*b).hi<56
    for c in range(MAXDEG-3):
        for r,coef in M[c].items():
            assert coef*Fraction(1,2*r+1)==m(c,r)*Fraction(1,2*c+1)
    print('Independent polynomial recurrence, radial seeds, and control resonances checked.',flush=True)
    contraction,pnorm = certify_inverse('0.08','0.09')
    assert contraction < 1
    print('Uniform infinite inverse contraction upper: '+str(contraction),flush=True)
    endpoints = [certify_endpoint(s) for s in ('0','0.08','0.09')]
    assert D(endpoints[0]['determinant'][0])>0
    assert D(endpoints[1]['determinant'][0])>0
    assert D(endpoints[2]['determinant'][1])<0
    output = {'scope':'Independent infinite shifted axisymmetric base inverse and both phase compatibility columns; no nonlinear or physical-terminal certificate',
              'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'a':a.encode(),'b':b.encode(),'q':q.encode(),'alpha':alpha.encode(),'beta':beta.encode(),'gamma':gamma.encode(),
              'radial_seeds':radial_seeds,'nonresonant_radial_degrees':resonances,
              'analytic_Qtail_exact_rational':[str(qtail.numerator),str(qtail.denominator)],
              'preconditioners':preconditioners,'endpoints':endpoints,
              'full_check_count':1,'elapsed_seconds':time.time()-started}
    (OUT/'INDEPENDENT_CERTIFICATE.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print('COMPLETE independent full infinite-base check; elapsed '+str(output['elapsed_seconds']),flush=True)


if __name__=='__main__': main()
