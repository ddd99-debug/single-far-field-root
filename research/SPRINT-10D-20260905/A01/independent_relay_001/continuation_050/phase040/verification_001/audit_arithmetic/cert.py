from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).parent
checks={}
checks['full_high_degree_cutoff']=F(24,5)**2<F(30)
checks['j4_nonzero_bound']=F(24,5)**2<F(35)
checks['pi_upper_from_Machin']=16*F(1,5)-4*(F(1,239)-F(1,239)**3/3)<F(16,5)
# Polynomial coefficients in b, for the cleared endpoint of da/du.
def add(*terms):
    n=max(map(len,terms));return [sum(t[j] if j<len(t) else F(0) for t in terms) for j in range(n)]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
# (1+b)^2-2(1+b)+3b(1-b)=(1-b)(2b-1).
left=add(mul([F(1),F(1)],[F(1),F(1)]),[F(-2),F(-2)],mul([F(0),F(3)],[F(1),F(-1)]))
right=mul([F(1),F(-1)],[F(-1),F(2)])
checks['angular_path_endpoint_identity']=left==right
checks['angular_derivative_monotonic_bound']=-2+6*F(1,4)*F(2,3)==-1
def matzero():return [[F(0) for j in range(3)] for i in range(3)]
def L(H):
    tr=sum(H[i][i] for i in range(3))
    return [[-F(2,5)*(2*H[i][j]+(tr if i==j else 0)) for j in range(3)] for i in range(3)]
def Li(Y):
    tr=sum(Y[i][i] for i in range(3))
    return [[-F(5,4)*Y[i][j]+(tr/F(4) if i==j else 0) for j in range(3)] for i in range(3)]
def delta(i,j):return int(i==j)
def moment(i,j,k,l):return F(delta(i,j)*delta(k,l)+delta(i,k)*delta(j,l)+delta(i,l)*delta(j,k),15)
basis=[]
for i in range(3):
    for j in range(i,3):
        H=matzero();H[i][j]=H[j][i]=F(1);basis.append(H)
checks['six_control_inverse_all_basis']=all(Li(L(H))==H for H in basis)
checks['fourth_moment_all_basis']=all([[sum(moment(i,j,k,l)*H[k][l] for k in range(3) for l in range(3)) for j in range(3)] for i in range(3)]==[[F(2*H[i][j]+(sum(H[k][k] for k in range(3)) if i==j else 0),15) for j in range(3)] for i in range(3)] for H in basis)
# Q+iP is the exact inverse applied to a e1+i c e2, coefficients of a,c separately.
H=[[0,0,1],[0,0,0],[1,0,0]]
def mv(H,v):return [sum(F(H[i][j])*v[j] for j in range(3)) for i in range(3)]
def solvecheck(real,imag,expected_real,expected_imag):
    # (H-iI)(real+i imag)=(H real+imag)+i(H imag-real)
    return [x+y for x,y in zip(mv(H,real),imag)]==expected_real and [x-y for x,y in zip(mv(H,imag),real)]==expected_imag
checks['phase_map_a']=solvecheck([F(0),F(0),F(1,2)],[F(1,2),F(0),F(0)],[F(1),F(0),F(0)],[F(0)]*3)
checks['phase_map_c']=solvecheck([F(0),F(-1),F(0)],[F(0)]*3,[F(0)]*3,[F(0),F(1),F(0)])
checks['H_eigenvectors']=mv(H,[F(1),F(0),F(1)])==[F(1),F(0),F(1)] and mv(H,[F(1),F(0),F(-1)])==[F(-1),F(0),F(1)] and mv(H,[F(0),F(1),F(0)])==[F(0)]*3
out={'arithmetic':'exact fractions; finite algebra only, no PDE claim by computation','checks':checks,'all_pass':all(checks.values())}
(p/'cert.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
assert out['all_pass']

