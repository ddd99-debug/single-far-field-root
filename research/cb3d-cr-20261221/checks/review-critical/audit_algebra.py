"""Independent checks for the local recurrences (scaled variables, exact symbolic arithmetic)."""
import sympy as S
from math import comb
from functools import lru_cache
R = S.Rational
B,X = S.symbols('B X')
A,L,h6,h7,h8,h9 = [S.symbols(f'{name}_0:10') for name in ['A','L','h6','h7','h8','h9']]
jet = {x:y for v in (A,L,h6,h7,h8,h9) for x,y in zip(v,v[1:])}
def deriv(v):
    return S.expand(sum(S.diff(v,x)*jet[x] for x in v.free_symbols if x in jet))
def trace_test(n,init,H,angular=lambda v: deriv(deriv(v))+v/4,B=B):
    # Trace by homogeneous binomial coefficients with H/y as variable.
    Hpower=[{0:S.Integer(1)}]
    for j in range(1,n//2+1):
        new={}
        for i,a in Hpower[-1].items():
            for k,b in H.items():
                if i+k-1<=n:
                    new[i+k-1]=new.get(i+k-1,0)+a*b
        Hpower.append(new)
    @lru_cache(None)
    def mult(m,q,d):
        return sum(sum(comb(m-q,k-i)*comb(q,i)*(-1)**i for i in range(max(0,k-m+q),min(k,q)+1))*Hpower[k].get(d,0) for k in range(min(m,d//2)+1))
    c={}; residues={}
    for i in range(2,n+1):
        c[i,0]=S.sympify(init.get(i,0))
        for q in range(2,i+1,2):
            rhs=(i-q+2)*(i-q+1)*c[i,q-2]
            for k in range(i-q+1):
                v=c.get((i-k-2,q-2), S.Integer(0))
                rhs+=(-1)**k*(k+1)*angular(v)+(B*v if k==0 else 0)
            c[i,q]=S.expand(-rhs*R(1,q*(q-1)))
        tr=S.expand(sum(f*mult(m,q,i-m) for (m,q),f in c.items()))
        harm=S.re((1+S.I)**i).expand()
        if harm:
            for q in range(0,i+1,2):
                c[i,q]=S.expand(c[i,q]-tr/harm*comb(i,q)*(-1)**(q//2))
        else:
            residues[i]=tr
    return residues
H={3:R(1,2),4:-R(1,48),5:B/30,6:h6[0],7:h7[0],8:h8[0],9:h9[0]}
T=trace_test(10,{2:A[0],6:L[0]},H)
assert T[2]==T[6]==0
K=[h7[i]-2*h6[i] for i in range(3)]
claim=(A[0]*(-R(143,51840)+R(2881,15120)*B-R(407,14175)*B**2+R(2,567)*B**3)
 +A[2]*(R(1,48)-R(158,945)*B+R(4,567)*B**2)
 +A[4]*(R(1,405)+R(2,567)*B)
 +A[0]*(4*h9[0]+h6[0]/18-(1+4*B)*h7[0]/9)
 +(2*A[0]*K[2]+4*A[1]*K[1]-4*A[2]*K[0])/9-R(128,105)*B*L[0])
print('T2,T6,32 b^10 T10 minus (T4):', T[2],T[6],S.expand(T[10]-claim))
assert S.expand(T[10]-claim)==0
m=S.symbols('m',positive=True)
Y=S.Symbol('Y')
diff=m*(B/120-(B+Y)/(8*(m+1)*(m+3))+3*Y/(24*(m+1)*(m+3)))
assert S.simplify(diff-B*m*(m-2)*(m+6)/(120*(m+1)*(m+3)))==0
print('Scaled (T3) verified')

# Independently calculate the order-five face product by formal Laurent polynomials.
# Index n,d denotes z^d conjugate(z)^(n-d).
I=S.I
@lru_cache(None)
def face_factor(d,e,j):
    # Only powers 0,1,2 of Q/P are needed through relative degree 5.
    c=[1,I*(d-e),R(d+e-(d-e)**2,2)]
    return [1,0,c[1]/2,-c[1]/48,c[2]/4,-c[2]/48][j]
def angular_profile(mode,N):
    a=S.sign(N)/(2*I)
    V={N:{N:a,0:-a}}
    for n in range(N+1,N+6):
        V[n]={}
        def put(key,v):
            V[n][key]=S.expand(V[n].get(key,0)+v)
        for prev in range(N,n-1):
            j=n-2-prev
            potential=2*(R(1,4)-mode**2)*(-1)**j*(j+1)
            for d,v in V[prev].items():
                for c in range(j+1):
                    i=d+c+1
                    q=n-i
                    assert i*q
                    mul=comb(j,c)*((1-I)/2)**c*((1+I)/2)**(j-c)
                    put(i,-potential*v*mul/(4*i*q))
        tr=S.expand(sum(v*face_factor(d,b-d,n-b) for b,row in V.items() for d,v in row.items()))
        if n%4==2:
            assert tr==0
        else:
            # If z and its conjugate are exchanged and multiplied by +/- i,
            # invariant harmonic coefficients obey Cbar=i^n C.
            put(n,-tr/(1+I**n))
            put(0,-tr*I**n/(1+I**n))
    return [S.expand(sum(I*v*(d*face_factor(d-1,b-d,j+N-b)-(b-d)*face_factor(d,b-d-1,j+N-b))
                for b,row in V.items() if b<=j+N for d,v in row.items())) for j in range(6)]
def face_product(k,l):
    a,b=angular_profile(k,2),angular_profile(l,-6)
    metric={0:1,4:R(9,4),5:-R(1,4)}
    return S.expand(sum(g*a[t]*b[5-t-j] for j,g in metric.items() for t in range(6-j)))
p=[face_product(1,l)-face_product(0,3) for l in (2,4)]
print('J.15 and period divided by ell(1):',p,p[0]+R(5,4)*p[1])
assert p==[R(14,15),-R(472,15)] and p[0]+R(5,4)*p[1]==-R(192,5)
print('J.17 coefficient',-150+R(175,3)-300-20)

Ep=-1/(8*(m-2)*(m-1)); Em=-(2*m-3)/(8*(m-3)*(m-2)*(m-1));E3=m/(8*(m-4)*(m-2)*(m-1))
am=S.factor(2*(2*(m-2)*Ep+4*Em-2*(m-4)*E3))
bm=R(2,3)*m/(m-1)
assert S.simplify(am+m/((m-3)*(m-1)))==0
print('L.4 and L.5', am, S.simplify(4*(m-4)/6+6+bm/am))
Hs={3:R(1,2),4:-R(1,48),7:R(119,2880),9:R(127,69120)}
S10=trace_test(10,{2:1},Hs,lambda f:(X+R(1,4))*f,0)
S14=trace_test(14,{6:1},Hs,lambda f:(X+R(1,4))*f,0)
print('32*T10 and 128*T14:', S10, S14)
assert S.expand(S10[10]-(X**2+X)/405)==0
assert S14[6]==S14[10]==0 and S.expand(S14[14]-R(64,9009)-R(244,45045)*X+R(4,1287)*X**2)==0
h=R(8,3)
fac=1-2*(h+1+R(2,3))/(h+1-R(2,3))
print('M.6 factors',fac, -(4*h+2)*fac-2*(h+3)+R(2,3))
assert -(4*h+2)*fac-2*(h+3)+R(2,3)==R(358,27)
