"""Physical pure-plane trace experiment using Python's built-in arithmetic.

Legendre product coefficients are computed as exact Fractions by the three-term
recurrence; field coefficients and Gaussian elimination use ordinary floats.
This is exploratory mathematics, not an interval or infinite-mode certificate.
"""
from fractions import Fraction
from functools import lru_cache
import cmath
import json
import math
from pathlib import Path

P=(-15+math.sqrt(160*math.pi**2-375))/4
a=-math.pi+math.sqrt(math.pi**2+P)
b=a+2*math.pi
M=44
N_VALUES=[6,10,14,18,22]
L=M+max(N_VALUES)

def hankels(r, count):
    vals=[-1j*cmath.exp(1j*r)/r,
          -cmath.exp(1j*r)*(1+1j/r)/r]
    for n in range(1,count):
        vals.append((2*n+1)/r*vals[-1]-vals[-2])
    return vals

def jn(n,r):
    denom=math.prod(range(1,2*n+2,2))
    term=r**n/denom
    terms=[term]
    for m in range(1,150):
        term *= -r*r/(2*m*(2*n+2*m+1))
        terms.append(term)
        if abs(term)<1e-18*max(abs(terms[0]),1e-300):
            break
    return math.fsum(terms)

def mul_x(seq):
    result={}
    for l,c in seq.items():
        result[l+1]=result.get(l+1,Fraction(0))+c*Fraction(l+1,2*l+1)
        if l:
            result[l-1]=result.get(l-1,Fraction(0))+c*Fraction(l,2*l+1)
    return {l:c for l,c in result.items() if c}

@lru_cache(None)
def legendre_product(m,n):
    """Exact coefficients of P_m P_n in the P_l basis."""
    prev={n:Fraction(1)}
    if m==0:
        return prev
    cur=mul_x(prev)
    for k in range(1,m):
        nxt={l:c*Fraction(2*k+1,k+1) for l,c in mul_x(cur).items()}
        for l,c in prev.items():
            nxt[l]=nxt.get(l,Fraction(0))-c*Fraction(k,k+1)
        prev,cur=cur,{l:c for l,c in nxt.items() if c}
    return cur

ha=hankels(a,L+1)
hb=hankels(b,L+1)
ja=[jn(l,a) for l in range(L+2)]
jb=[jn(l,b) for l in range(L+2)]
plane=[(1j)**l*math.sqrt(2*l+1) for l in range(L+1)]
prop=[hb[l]/ha[l] for l in range(L+1)]
u=[plane[l]*(jb[l]-ja[l]*prop[l]) for l in range(L+1)]
# These two identities are exact consequences of the saved resonance;
# impose them here to avoid cancellation of ordinary floating-point values.
u[0]=u[3]=0j
ga=[-1j*plane[l]/(a*a*ha[l]) for l in range(L+1)]
gb=[plane[l]*(l/b*jb[l]-jb[l+1]
              -ja[l]*(l/b*hb[l]-hb[l+1])/ha[l]) for l in range(L+1)]

def product_column(g,n):
    out=[0j]*(L+1)
    for m in range(M+1):
        factor=g[m]*math.sqrt((2*m+1)*(2*n+1))
        for l,c in legendre_product(m,n).items():
            out[l]+=factor*float(c)/math.sqrt(2*l+1)
    return out

def norm(xs):
    return math.sqrt(math.fsum(abs(x)**2 for x in xs))

def solve(matrix,rhs):
    A=[list(row)+[q] for row,q in zip(matrix,rhs)]
    n=len(A)
    pivots=[]
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(A[i][k]))
        A[k],A[pivot]=A[pivot],A[k]
        p=A[k][k]
        pivots.append(abs(p))
        if abs(p)<1e-18:
            return None,pivots
        for i in range(k+1,n):
            f=A[i][k]/p
            A[i][k]=0.0
            for j in range(k+1,n+1):
                A[i][j]-=f*A[k][j]
    x=[0.0]*n
    for i in range(n-1,-1,-1):
        x[i]=(A[i][n]-math.fsum(A[i][j]*x[j] for j in range(i+1,n)))/A[i][i]
    return x,pivots

rows=[]
for N in N_VALUES:
    inner=[]; outer=[]
    for n in range(N+1):
        pc=product_column(ga,n)
        inner.append([-prop[l]*pc[l] for l in range(L+1)])
        outer.append(product_column(gb,n))
    columns=inner+outer
    low=[[columns[j][l].real for j in range(2*N+2)] for l in range(N+1)]
    low += [[columns[j][l].imag for j in range(2*N+2)] for l in range(N+1)]
    rhs=[-z.real for z in u[:N+1]]+[-z.imag for z in u[:N+1]]
    scales=[norm([low[i][j] for i in range(2*N+2)]) for j in range(2*N+2)]
    mat=[[row[j]/scales[j] for j in range(2*N+2)] for row in low]
    y,pivots=solve(mat,rhs)
    row={'N':N,'min_scaled_gaussian_pivot':min(pivots),
         'floating_solve_completed':y is not None}
    if y is not None:
        h=[y[j]/scales[j] for j in range(2*N+2)]
        resid=[u[l]+sum(columns[j][l]*h[j] for j in range(2*N+2)) for l in range(L+1)]
        row.update(projected_residual_l2=norm(resid[:N+1]),
                   omitted_retained_residual_l2=norm(resid[N+1:]),
                   inner_velocity_l2=norm(h[:N+1]),outer_velocity_l2=norm(h[N+1:]),
                   inner_constant_velocity=h[0],outer_constant_velocity=h[N+1])
    rows.append(row)

result={'status':'FLOATING_POINT_DIAGNOSTIC_NOT_CERTIFIED',
        'physical_incidence':'coefficient-one exp(i r mu), k=1',
        'radii':{'a':a,'b':b},
        'equation':'-P_(a,b)(g_a h_a)+g_b h_b=-U_a(b,.)',
        'normal_derivative_degrees_retained':M,'output_degrees_retained':L,
        'legendre_products':'Exact rational recurrence, converted to floats only when assembled',
        'initial_trace_l2_retained':norm(u),
        'degree_one_coefficient_abs':abs(u[1]),
        'degree_one_exact_formula_float':math.sqrt(3)*(b-a)/(b*b*math.sqrt(1+a*a)),
        'runs':rows,
        'limitations':['No interval arithmetic or certified field-tail bounds.',
                       'Ill-conditioning may dominate reported floating residuals and recovered velocities.',
                       'Projected linear solves do not constitute admissible Newton displacements.',
                       'No exact nonlinear equality, residual range membership or convergence is claimed.']}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
