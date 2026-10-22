# Complete scoped physical criterion and executed tests

## Definitions, dependencies and exact scope

All claims use the physical outgoing Helmholtz equation and a coefficient-one plane. Dimensionless a,r use k only by the explicit transformation in the last theorem. The real radial functions start with j0=sin r/r, y0=-cos r/r and j1=sin r/r²-cos r/r, y1=-cos r/r²-sin r/r, and obey f_(l+1)=(2l+1)f_l/r-f_(l-1). P_l are the Legendre polynomials with P0=1,P1=mu and their usual three-term recurrence. All summations here are infinite unless a cutoff is explicitly indicated.

Dependencies are elementary ODE and polynomial identities proved below, analytic continuation for solutions of the constant-coefficient Helmholtz equation, and exterior outgoing uniqueness. The latter is recalled below by its harmonic-coefficient proof. No old verifier response, old theorem, finite-fiber result, phase014 curvature result, positive-current claim, or reference to an inaccessible carrying proof is a premise. Standard implicit/inverse function arguments for smooth embedded surfaces are used explicitly. Exact integer arithmetic code and its complete output are included below. No stochastic/floating result is a premise.

# Lemma: radial identities and all-mode bounds

## Statement
The bounds and all-mode continuation in statement item1 hold.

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

Finally Rodrigues' formula gives integral_-1^1 exp(i r mu)P_l(mu)dmu=2 i^l j_l(r). Orthogonality and the normally convergent coefficient series yield the exact plane-wave expansion exp(i r mu)=sum_l(2l+1)i^l j_l(r)P_l(mu). At r=a the two series cancel in every mode, on the entire sphere, including the poles. Therefore this is the physical ball field by exterior uniqueness. This also proves the R_l representation in item5 by the algebra j_r h_a-j_a h_r=i(j_r y_a-j_a y_r).

# Lemma: actual modulus countertest with exact tails

## Statement
For a=3,r=15/4,mu=1 the two rational intervals in item4 hold, and |u^s|²>893281/800000>111/100.

## Proof and reproducibility
Evaluate the first41 terms, l0 through40, using the code below. It uses no external package, transcendental library evaluation, or floating arithmetic for any bound. Every interval endpoint is an integer divided by 10^180. Addition is exact; each multiplication and division is rounded outwards with integer floor and ceiling. Division is performed only after checking the denominator interval does not contain zero. The sin and cos enclosures are rational Taylor polynomials with the real-axis Taylor remainder; for sin the last polynomial degree is121 and the error is at most |x|^122/122!, and for cos degree120 the error is at most |x|^121/121!. These bounds hold because all derivatives of sin and cos on the real axis have modulus at most one. The radial recurrence then encloses every j_l and y_l used. Thus no instability in an upward recurrence can invalidate an interval enclosure; if its width were insufficient the final assertions would fail.

The full tail begins at L41. Replace exp(r) in (3) by 3^ceil(r)=81. The elementary inequality e<3 follows, for example, by summing 1/n! and bounding n!>=2^(n-1) for n>=1, with strict inequality for n>=3. Thus this replacement is a strict upper bound. The exact tail printed below is <10^-40. Add it symmetrically to both component intervals. The output's component intervals lie STRICTLY inside the readable rational intervals (their exact endpoints show strictness; the code's nonstrict checks already suffice for the strictly separated weaker square bound). The positive lower endpoints give

 (937/1000)^2+(977/2000)^2=893281/800000>111/100.

The plane still has modulus exactly one, so this disproves the proposed scattered-field modulus bound. It says nothing about a zero of the total field.

### Complete executable certificate
```python
from fractions import Fraction as F
from pathlib import Path
import json, math, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
S=10**180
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
 for m in range(61):
  s+=(-1)**m*x**(2*m+1)/math.factorial(2*m+1)
  c+=(-1)**m*x**(2*m)/math.factorial(2*m)
 # Absolute Taylor remainder, real axis: all derivatives bounded by one.
 es=abs(x)**122/math.factorial(122)
 ec=abs(x)**121/math.factorial(121)
 return I(s-es,s+es),I(c-ec,c+ec)
def jy(x,n):
 x=F(x);s,c=trig(x);j=[s/x,s/(x*x)-c/x];y=[-c/x,-c/(x*x)-s/x]
 for l in range(1,n):
  j.append((F(2*l+1)/x)*j[-1]-j[-2]);y.append((F(2*l+1)/x)*y[-1]-y[-2])
 return j,y
def solve():
 a=F(3);r=F(15,4);N=40;ja,ya=jy(a,N);jr,yr=jy(r,N);sr=I(0);si=I(0)
 for l in range(N+1):
  den=ja[l]*ja[l]+ya[l]*ya[l]
  re=-(2*l+1)*ja[l]*(ja[l]*jr[l]+ya[l]*yr[l])/den
  im=-(2*l+1)*ja[l]*(ja[l]*yr[l]-ya[l]*jr[l])/den
  re,im=[(re,im),(-im,re),(-re,-im),(im,-re)][l%4]
  sr+=re;si+=im
 L=N+1;x=a*a/r;df=math.prod(range(1,2*L,2))
 tail=F(3**math.ceil(r))*a/r*x**L/df/(1-x/F(2*L+1))
 assert tail<F(1,10**40)
 sr+=I(-tail,tail);si+=I(-tail,tail)
 re_lo,re_hi=F(9370,10000),F(9371,10000);im_lo,im_hi=F(4885,10000),F(4886,10000)
 assert sr.lo>=re_lo*S and sr.hi<=re_hi*S
 assert si.lo>=im_lo*S and si.hi<=im_hi*S
 lower=re_lo**2+im_lo**2
 assert lower>F(111,100)
 return {'arithmetic':'integer outward intervals on denominator 10^180; all transcendental errors from rational Taylor bounds','a':'3','r':'15/4','mu':'1','N':N,'tail_bound':str(tail),'Re_us_interval':sr.pair(),'Im_us_interval':si.pair(),'readable_Re_interval':[str(re_lo),str(re_hi)],'readable_Im_interval':[str(im_lo),str(im_hi)],'modulus_squared_lower':str(lower),'claims_checked':True}
if __name__=='__main__':
 t=time.time();o=solve();o['seconds']=time.time()-t
 (p/'cert.json').write_bytes(json.dumps(o,indent=2).encode());print(json.dumps(o,indent=2))

```

### Complete actual certificate output
```json
{
  "arithmetic": "integer outward intervals on denominator 10^180; all transcendental errors from rational Taylor bounds",
  "a": "3",
  "r": "15/4",
  "mu": "1",
  "N": 40,
  "tail_bound": "151142494861412464406901776719917613056/3773770339437859741302065793485132337951331636727303475709049962460994720458984375",
  "Re_us_interval": [
    "937020345569137847633913781646120868119335918701302464798347493976788168998181169666360324699906769583861082127902200703443589813993765632921799066853847153118157668538262763272229/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "937020345569137847633913781646120868119335998802888553328911105254991239629529624342834659639020118250721229842759320529042011693764329457438354442023474765954444335518216195879799/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  ],
  "Im_us_interval": [
    "1526766262621387442990785622868273056041530962068688273634037362584452637407320445160554159211782095850943788907818538750649431308977491724814555893183987558649197907799313902033/3125000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
    "488565204038843981757051399317847377933289987963566336093455567305227914601690997127851665886883619339159758089265576636359324129550774558588841270776774294363881536902283044195419/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000"
  ],
  "readable_Re_interval": [
    "937/1000",
    "9371/10000"
  ],
  "readable_Im_interval": [
    "977/2000",
    "2443/5000"
  ],
  "modulus_squared_lower": "893281/800000",
  "claims_checked": true,
  "seconds": 0.0059986114501953125
}
```

# Lemma: an actual signed summand defeats termwise positivity

## Statement
The (l,m)=(0,1) term in the unordered-pair expansion of J_a is negative just after r=a+pi, for every a>0.

## Proof
All R_l are real on real r,a. The normal convergence already proved justifies multiplication, angular differentiation and rearrangement of the double series. The diagonal terms are real. Pairing (l,m) and (m,l) gives exactly

 J_a=sum_(l<m) Im(conjugate(c_l)c_m) R_l R_m (P_l P_m'-P_m P_l').           (4)

No low-high or high-high term has been dropped in this equality. Using h0(a)=-i exp(i a)/a and h1(a)=-exp(i a)(1+i/a)/a,

 c0=-a exp(-i a), c1=3a exp(-i a)/(1+i/a),
 Im(conjugate(c0)c1)=3a³/(a²+1)>0.

As P0=1,P1=mu, the polynomial Wronskian in (4) is one for this pair. Direct substitution of j0,y0,j1,y1 gives, with Delta=r-a,

 R0=-sin Delta/(a r),
 R1=[Delta cos Delta-(1+a r)sin Delta]/(a² r²).

At Delta=pi, R1=-pi/[a²(a+pi)²]<0. By continuity it remains negative for sufficiently small positive epsilon=Delta-pi, whereas R0 is positive there. This proves the claim. It rules out assigning a nonnegative sign to each of the actual physical modal-pair contributions. It does not refute positivity of their complete sum, and no conclusion about zeros of V follows from this summand alone.

# Theorem: the conditional physical ball-versus-full-class bridge

## Statement
Items2 and3 of the submitted statement hold. The current inequality is an extra sufficient hypothesis that is not established in this proof.

## Proof
First work with k=1,c=0,d=e_z. Let D be an arbitrary admissible competitor with the same full complex far field as B_a. The difference of its outgoing scattered field and the ball's is an outgoing homogeneous solution outside a large sphere. To recall the needed Rellich argument, expand that solution in spherical harmonics on such spheres. Each radial coefficient is b_lm h_l(r), because the incoming radial component is excluded by the radiation condition. The far-field coefficient is (-i)^(l+1)b_lm. A zero full complex far field therefore makes every b_lm zero. The two total fields agree outside a large ball.

The ball continuation is analytic on all punctured real space by the first lemma. The competitor field is analytic in G_D. A connected open subset of R³ remains connected after deletion of one point: a polygonal path in the open set can, when it meets that point, be modified in a small ball contained in the open set to go around it. If the point is not in the set there is nothing to change. Thus G_D minus{0} is connected. Analytic unique continuation from the exterior equality gives

 U_D(x)=V_a(|x|,x dot d/|x|) on all G_D minus{0}.                         (5)

This derives equality separately using the larger analytic domain of this PARTICULAR ball field. It does not assume equality in the bounded common-exterior components of two arbitrary physical obstacles. For any q in boundary(D), q!=0, take exterior points tending to q. Smooth one-sided boundary regularity gives U_D(q)=0; continuity of the explicit continuation gives V_a(q)=0.

One further unconditional conclusion is that 0 cannot be in G_D. If it were, (5) would extend the punctured ball field through0 by the analytic function U_D near0. Its scattered part would then be an entire outgoing Helmholtz solution. Such a solution is zero: its regular spherical radial coefficients are multiples of j_l, whose incoming and outgoing parts have equal nonzero coefficients, so the radiation condition forces each one to vanish. The total field would be exp(i x dot d), contradicting its entire zero trace on |x|=a. This argument proves nonremovability without assuming a pole order or estimating growth in an unproved cone.

Now suppose the stated current inequality holds. At any point with r!=a and -1<mu<1 it forces V_a!=0, since V_a=0 would give J_a=0. Therefore every boundary point of D off the d-axis must have radius a. Points off that axis are dense in its smooth two-dimensional boundary: a nonempty open patch of an embedded surface cannot lie in a line, as its parametrization has rank two. By continuity of radius, the entire boundary is contained in |x|=a, including any putative point at0. In particular such a point at0 is impossible.

The boundary is nonempty. Otherwise a bounded open admissible set is empty, and its zero scattered field would force the ball's scattered field to vanish by the preceding outgoing uniqueness argument; that is impossible because the plane is nonzero on the ball boundary. A nonempty compact smooth two-dimensional submanifold contained in the sphere is both closed and open in that sphere. To see the open assertion locally, its tangent space equals the sphere tangent space and a sphere coordinate chart restricted to its local parametrization has invertible differential, so the inverse function theorem applies. The sphere is connected, hence boundary(D) is the entire sphere.

The complement of that sphere has exactly the bounded ball and the unbounded exterior as connected components. Membership in D is constant on each such component because there is no boundary there. Boundedness excludes the unbounded component; nonemptiness and openness include the ball. Thus D=B_a. This treats arbitrary initially disconnected D or boundary, nonnested positions, and all whole boundary traces; no such restriction was introduced along the proof.

For the originally fixed k,d and any center c, choose an orthogonal map sending d to e_z and set X=k(x-c) in those coordinates. The incident field is exp(ik c dot d) exp(i X_z), with a nonzero factor of modulus one. Both physical total fields can be divided by this SAME factor during the argument. Equality of their physical far fields gives equality of their exterior solutions before rescaling by the Rellich argument; hence it remains equality after this change of variables. The ball radius becomes a/k, and the inverse coordinate change gives D=B_(a/k)(c). No incident amplitude was changed in the physical assertion. For item4 choose c=0, so the displayed numeric scattered value has exactly coefficient-one normalization at x=15d/(4k).

## Scope boundary and first unproved implication

The sign assumption in item3 has not been proved or refuted. It is not being inferred from samples, from a small tail at selected points, from positivity of an individual scattering operator, or from a modal-pair sign. The original whole-class uniqueness theorem does not follow even if this particular ball criterion were discharged. No second admissible obstacle has been constructed. The complete scope of the submitted theorem is the explicit continuation and bounds, the stated conditional physical bridge, and the two executed tests of possible proof mechanisms.
