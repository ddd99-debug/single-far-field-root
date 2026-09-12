# Complete scoped physical criterion and executed tests

## Definitions, dependencies and exact scope

All claims use the physical outgoing Helmholtz equation and a coefficient-one plane. Dimensionless a,r use k only by the explicit transformation in the last theorem. The real radial functions start with j0=sin r/r, y0=-cos r/r and j1=sin r/r²-cos r/r, y1=-cos r/r²-sin r/r, and obey f_(l+1)=(2l+1)f_l/r-f_(l-1). P_l are the Legendre polynomials with P0=1,P1=mu and their usual three-term recurrence. All summations here are infinite unless a cutoff is explicitly indicated.

Dependencies are elementary ODE and polynomial identities proved below, analytic continuation for solutions of the constant-coefficient Helmholtz equation, and exterior outgoing uniqueness. The latter is recalled below by its harmonic-coefficient proof. No old verifier response, old theorem, finite-fiber result, phase014 curvature result, positive-current claim, or reference to an inaccessible carrying proof is a premise. Standard implicit/inverse function arguments for smooth embedded surfaces are used explicitly. Exact integer arithmetic code and its complete output are included below. No stochastic/floating result is a premise.

# Lemma: radial identities and all-mode bounds

## Statement
The radial bounds and all-mode continuation proved in this lemma hold for the V_a defined in the submitted statement.

## Proof
Rodrigues' formula and integration by parts, or direct power-series integration, give

 j_l(z)=z^l/(2^(l+1) l!) integral_-1^1 exp(i z t)(1-t²)^l dt.

For completeness, expanding the exponential, the odd terms vanish. Beta integration of the even terms gives the power series with first term z^l/(2l+1)!! and successive ratio -z²/[2m(2l+2m+1)]. This solves the spherical radial equation, has the stated initial values and recurrence, and hence is the stated j_l. For real a, the modulus of the exponential in this integral is one. The integral of (1-t²)^l is 2^(2l+1)(l!)²/(2l+1)!. Therefore |j_l(a)|<=a^l/(2l+1)!!.

The outgoing recurrence gives the exact finite expression

 h_l(z)=(-i)^(l+1) exp(i z)/z sum_(s=0)^l (l+s)!/[s!(l-s)!] (i/(2z))^s.       (1)

It holds at l0,1, and substitution in the recurrence checks it at each next index. For real z>0,

 |z h_l(z)|²=sum_(s=0)^l C_(l,s) z^(-2s),
 C_(l,s)=(l+s)!(2s)!/[(l-s)!(s!)² 2^(2s)].                               (2)

Here is an independent coefficient check avoiding a positivity assumption on oscillatory terms. Set w=z h_l(z), L=l(l+1), Q=1-L/z². Then w''+Qw=0, so D=|w|² satisfies D'''+4QD'+2Q'D=0. Expression (1) makes D an even polynomial in z^-1 with constant term1: odd terms cancel in the product of a real-coefficient polynomial at i/z and -i/z. Comparing coefficients in this third-order equation gives
 C_(l,s)=(2s-1)[L-s(s-1)] C_(l,s-1)/(2s).
With C_(l,0)=1, this is precisely (2), and it terminates at s=l. Every coefficient in (2) is positive. Its final coefficient is ((2l-1)!!)^2. In particular h_l(a) never vanishes for real a>0 and |h_l(a)|>=(2l-1)!!/a^(l+1).

Reverse the sum in (1). The ratio of the term of index l-m in absolute value to the final term, before exp(i z)/z, is

 (2z)^m/m! product_(j=0)^(m-1) (l-j)/(2l-j) <= z^m/m!

for 0<=m<=l, l>=1. The l0 case is immediate. For real r>0 this proves

 |h_l(r)| <= (2l-1)!! r^(-l-1) exp(r).

Combining these inequalities gives exactly

 (2l+1)|j_l(a)h_l(r)/h_l(a)| <= exp(r)(a/r)(a²/r)^l/(2l-1)!! = B_l.       (3)

The integral representation P_l(cos theta)=pi^-1 integral_0^pi (cos theta+i sin theta cos phi)^l dphi, checked by the same polynomial recurrence, implies |P_l(mu)|<=1 for -1<=mu<=1. The identity P_l'=sum_(0<=j<l, l-j odd)(2j+1)P_j follows by telescoping P_(j+1)'-P_(j-1)'=(2j+1)P_j. Consequently |P_l'|<=l(l+1)/2, including endpoints by polynomial continuity.

For complex mu in any fixed bounded set, the three-term recurrence instead bounds |P_l(mu)| by C^l, for example C=2 max|mu|+2. On a compact complex r-domain avoiding zero, the same reverse-polynomial estimate bounds h_l by a constant times (2l-1)!! r_min^(-l-1). The constants may depend on this compact domain; they do not depend on l. The factorial denominator in (3), with a corresponding constant in place of real r, therefore gives normal convergence. Locally choose the analytic square-root branch r=(x dot x)^(1/2) around any nonzero real x and mu=x dot d/r. It follows that the series defines a real analytic Helmholtz solution on R³ minus0. Normal convergence also gives every derivative there. This is an actual continuation of the selected field, not a statement about arbitrary loads.

The exact ratios B_(l+1)/B_l=(a²/r)/(2l+1) decrease with l. With D_l=l(l+1)/2, the derivative-bound ratio is

 D_(l+1)B_(l+1)/(D_l B_l)=(l+2)(a²/r)/[l(2l+1)],

also decreasing for l>=1. Summing geometric majorants beginning at L=N+1 proves the two tail estimates stated. If V=V_N+e, V_mu=(V_N)_mu+f, with |e|<=delta0, |f|<=delta1, expand Im(conjugate(V)V_mu). The three error terms give exactly the stated bound.

To verify outgoingness uniformly rather than infer it from convergence at a fixed r, fix R>a. From (2), r|h_l(r)|<=R|h_l(R)| for r>=R. Thus the series is uniformly O(1/r), by its summable bound at R. Differentiating (1) directly gives, for r>=R,

 |(partial_r-i)h_l(r)| <= (l+1)/r² sum_(s=0)^l (l+s)!/[s!(l-s)!](2R)^(-s).

After multiplication by (2l+1)|j_l(a)/h_l(a)|, the sum of these bounds is at most R/r² sum_l (l+1)B_l(R), which is finite. Hence the scattered series satisfies the Sommerfeld condition. Its smooth far field follows by dominated convergence and the same bounds with polynomial angular derivatives.

Finally Rodrigues' formula gives integral_-1^1 exp(i r mu)P_l(mu)dmu=2 i^l j_l(r). Orthogonality and the normally convergent coefficient series yield the exact plane-wave expansion exp(i r mu)=sum_l(2l+1)i^l j_l(r)P_l(mu). At r=a the two series cancel in every mode, on the entire sphere, including the poles. Therefore this is the physical ball field by exterior uniqueness. The further algebraic identity j_r h_a-j_a h_r=i(j_r y_a-j_a y_r) will not be needed below.


# Lemma: the complete value and derivative certificate for F

## Statement
The three rational inequalities in the submitted statement hold.

## Proof
All definitions and complete carrying radial bounds appear above. The points here are angular analytic-continuation points, not real spatial points. To bound their tails, use the Legendre recurrence: |P_l(z)|<=8^l on |z|<=3. Indeed P0=1,P1=z satisfy this bound, and the recurrence gives the induction step because (2l+1)/(l+1)<2 and l/(l+1)<1, and 2*3/8+1/64<1. Cauchy's derivative formula on |z-x|=1, for real |x|<=2, then gives |P'_l(x)|<=8^l. The same bound holds for P_l(x).

For a3,r6, multiplying the complete scattered-term bound by8^l therefore gives the same majorant for both value and derivative. With N100,L101, X=8a²/r=12, use exp(6)<3^6 and sum the geometric tail with ratio at most12/(2L+1). The exact positive rational tail printed below is less than10^-75.

The executable code below uses outward intervals with endpoints in 10^-700 Z. The integer arithmetic rules enclose every operation; division is checked away from zero. sin and cos are Taylor expanded through degrees481 and480 respectively, with errors bounded by |x|^482/482! and |x|^481/481!, using real-axis derivative bounds. Thus their intervals, the radial recurrence, each division by |h_l(3)|², the angular polynomial recurrence and its differentiated recurrence all enclose their exact mathematical values. The interval evaluation retains every term of degrees0 through100, adds the proved full tails to both components and both derivative components, and computes J and the two-point determinant with the same outward rules. The code prints widened rational readable intervals by floor/ceiling; they too remain enclosures.

The assertions in the complete code verify strict separation from the stated endpoints. Its actual complete output is included. No high-precision floating output, sampled sign, or previously issued PASS is a premise.

### Complete executable source
```python
from fractions import Fraction as F
from pathlib import Path
import json, math, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
S=10**700
def ceildiv(a,b):return -((-a)//b)
class I:
 def __init__(self,a,b=None,raw=False):
  if raw:self.lo,self.hi=a,b
  else:
   a=F(a);b=a if b is None else F(b)
   self.lo=(a.numerator*S)//a.denominator;self.hi=ceildiv(b.numerator*S,b.denominator)
 @staticmethod
 def co(x):return x if isinstance(x,I) else I(x)
 def __add__(x,y):
  y=I.co(y);return I(x.lo+y.lo,x.hi+y.hi,True)
 __radd__=__add__
 def __neg__(x):return I(-x.hi,-x.lo,True)
 def __sub__(x,y):return x+-I.co(y)
 def __rsub__(x,y):return I.co(y)+-x
 def __mul__(x,y):
  y=I.co(y);q=[x.lo*y.lo,x.lo*y.hi,x.hi*y.lo,x.hi*y.hi]
  return I(min(q)//S,ceildiv(max(q),S),True)
 __rmul__=__mul__
 def __truediv__(x,y):
  y=I.co(y);assert y.lo*y.hi>0
  q=[F(a*S,b) for a in (x.lo,x.hi) for b in (y.lo,y.hi)]
  lo=min(q);hi=max(q)
  return I(lo.numerator//lo.denominator,ceildiv(hi.numerator,hi.denominator),True)
 def pair(x):return [str(F(x.lo,S)),str(F(x.hi,S))]
def trig(x):
 x=F(x);s=F(0);c=F(0)
 for m in range(241):
  s+=(-1)**m*x**(2*m+1)/math.factorial(2*m+1)
  c+=(-1)**m*x**(2*m)/math.factorial(2*m)
 # Absolute Taylor remainder, real axis: all derivatives bounded by one.
 es=abs(x)**482/math.factorial(482)
 ec=abs(x)**481/math.factorial(481)
 return I(s-es,s+es),I(c-ec,c+ec)
def jy(x,n):
 x=F(x);s,c=trig(x);j=[s/x,s/(x*x)-c/x];y=[-c/x,-c/(x*x)-s/x]
 for l in range(1,n):
  j.append((F(2*l+1)/x)*j[-1]-j[-2]);y.append((F(2*l+1)/x)*y[-1]-y[-2])
 return j,y

def calc(mu):
 a=F(3);r=F(6);N=100;ja,ya=jy(a,N);jr,yr=jy(r,N)
 P=[I(1),I(mu)];Pd=[I(0),I(1)]
 for l in range(1,N):
  P.append(((2*l+1)*mu*P[-1]-l*P[-2])/(l+1))
  Pd.append(((2*l+1)*(P[-2]+mu*Pd[-1])-l*Pd[-2])/(l+1))
 sr=I(0);si=I(0);sm=I(0);sn=I(0)
 for l in range(N+1):
  den=ja[l]*ja[l]+ya[l]*ya[l]
  re=-(2*l+1)*ja[l]*(ja[l]*jr[l]+ya[l]*yr[l])/den
  im=-(2*l+1)*ja[l]*(ja[l]*yr[l]-ya[l]*jr[l])/den
  re,im=[(re,im),(-im,re),(-re,-im),(im,-re)][l%4]
  sr+=re*P[l];si+=im*P[l];sm+=re*Pd[l];sn+=im*Pd[l]
 L=N+1;x=8*a*a/r;df=math.prod(range(1,2*L,2))
 tail=F(3**6)*a/r*x**L/df/(1-x/F(2*L+1))
 assert tail<F(1,10**75)
 t=I(-tail,tail);s,c=trig(r*mu)
 return c+sr+t,s+si+t,-r*s+sm+t,r*c+sn+t,tail
def solve():
 x=F(3,2);y=F(2);xr,xi,xpr,xpi,t=calc(x);yr,yi,ypr,ypi,t2=calc(y)
 Jx=xr*xpi-xi*xpr;Jy=yr*ypi-yi*ypr;K=(xr*yi-xi*yr)/(y-x);det=Jx*Jy-K*K
 assert Jx.lo>43*S and Jx.hi<44*S
 assert Jy.lo>58*S and Jy.hi<60*S
 assert det.hi<-505*S and det.lo>-506*S
 def small(q):return [str(F(q.lo//(10**690),10**10)),str(F(ceildiv(q.hi,10**690),10**10))]
 return {'arithmetic':'outward integer intervals, grid10^-700','a':'3','r':'6','x':'3/2','y':'2','N':100,'tail_value_and_derivative':str(t),'Jx':small(Jx),'Jy':small(Jy),'Kxy':small(K),'det':small(det),'claims_checked':True,'scope':'actual angular analytic continuation, x and y outside physical interval; obstruction to a global half-plane Hermite-Biehler hypothesis, not current negativity on physical points'}
if __name__=='__main__':
 t=time.time();o=solve();o['seconds']=time.time()-t
 (p/'hc.json').write_bytes(json.dumps(o,indent=2).encode());print(json.dumps(o,indent=2))

```

### Complete actual output
```json
{
  "arithmetic": "outward integer intervals, grid10^-700",
  "a": "3",
  "r": "6",
  "x": "3/2",
  "y": "2",
  "N": 100,
  "tail_value_and_derivative": "5045923331307350927007955081209499542200315930467004717940437052299543076552067698917376/1756127604859808399110190871014339715398627196584084076669363727044554741617015029085573626710929378935620143633531187472690069031431267919615416775047779083251953125",
  "Jx": [
    "34877111/800000",
    "435963887501/10000000000"
  ],
  "Jy": [
    "147418734477/2500000000",
    "589674937909/10000000000"
  ],
  "Kxy": [
    "554619723313/10000000000",
    "277309861657/5000000000"
  ],
  "det": [
    "-1263151479909/2500000000",
    "-1010521183927/2000000000"
  ],
  "claims_checked": true,
  "scope": "actual angular analytic continuation, x and y outside physical interval; obstruction to a global half-plane Hermite-Biehler hypothesis, not current negativity on physical points",
  "seconds": 0.3063507080078125
}
```

# Theorem: failure of the proposed global half-plane inequality

## Statement
F does not satisfy |F(z)|<|F#(z)| for all Im z>0. This conclusion has only the scope in the submitted statement.

## Proof
Suppose otherwise. Then F# has no upper half-plane zero, since the strict inequality could not hold at such a zero. Thus s=F/F# is analytic there and |s|<1. The two-point Schwarz-Pick inequality is

 |(s(z)-s(w))/(1-s(z)conjugate(s(w)))| <= |(z-w)/(z-conjugate(w))|.

For clarity this follows directly from Schwarz's lemma: compose s with the disk automorphism sending s(w) to0 and precompose by the inverse of the upper-half-plane automorphism (z-w)/(z-conjugate(w)), which sends w to0. The resulting disk map fixes0, so its modulus is at most the modulus of its argument.

Writing b=s(z),c=s(w), the identities

 |1-b conjugate(c)|²-|b-c|²=(1-|b|²)(1-|c|²),
 |z-conjugate(w)|²-|z-w|²=4 Im z Im w

show after rearrangement that the Hermitian two-by-two matrix with entries

 H(z,w)=[1-s(z)conjugate(s(w))]/[-i(z-conjugate(w))]

is positive semidefinite: its diagonals are nonnegative and Schwarz-Pick is exactly its nonnegative determinant condition. Multiply rows/columns by F#(z) and its conjugates. The resulting positive semidefinite kernel is

 G(z,w)=[F#(z)conjugate(F#(w))-F(z)conjugate(F(w))]/[-i(z-conjugate(w))].

Take z=x+i epsilon,w=y+i epsilon with x=3/2,y=2 and epsilon>0. F is entire by the carrying proof, so these entries have limits as epsilon decreases to0. For distinct real x,y the numerator tends to 2i Im(conjugate(F(x))F(y)), and the denominator tends to i(y-x); hence G tends to2K. On the diagonal, expansion of the two squared moduli gives

 |F#(x+i epsilon)|²-|F(x+i epsilon)|²=4 epsilon J(x)+O(epsilon²).

The denominator is2epsilon, so G(x+i epsilon,x+i epsilon) tends to2J(x). Positive semidefinite matrices form a closed set (evaluate each quadratic form and pass to the limit). Therefore the determinant of the limiting two-by-two K matrix is nonnegative. This contradicts the certified bound below -505. The proposed inequality is false.

## Scope and use

The explicit analytic property has been refuted for the actual continued ball field at fixed a3,r6. This prevents using that global half-plane property as a black-box reason for strict current positivity on physical angular points. It does not refute positivity itself: the countertest arguments are outside[-1,1], and both diagonal currents at those test points are in fact positive. No original same-data pair is asserted or excluded by this countertest alone. The unresolved original physical step remains exclusion or realization of two complete admissible walls for the fixed coefficient-one plane.
