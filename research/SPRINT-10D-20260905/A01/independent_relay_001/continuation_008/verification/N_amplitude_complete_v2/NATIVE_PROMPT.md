Run_id: 20260908T214929Z_2e82e11926ed. Statement: # An exact original-plane scattered-amplitude countertest

For every already fixed k>0 and d in S², let D be the open ball of radius3/k centered at0. Let U=p_d+s be its actual outgoing sound-soft total field for precisely p_d(x)=exp(ikx·d), coefficient one, with zero trace on the entire sphere. Then

    [d/dρ |s((3/k+ρ)d)|²]_(ρ=0+) > k/3.

Consequently there is δ>0 such that |s((3/k+ρ)d)|²>1+(k/6)ρ>1 for 0<ρ<δ. The full field and its derivative here include every angular mode. The inequality follows from exact rational arithmetic and a proved bound on the entire infinite tail, not from an unvalidated finite partial-wave approximation.

This is a counterexample to the proposed universal bound |s|≤1 in the physical exterior under a unit single plane wave. It is not a pair of obstacles, does not assert an extra complete zero boundary, and does not settle the original fixed-plane uniqueness/counterexample problem.
. Proof:
# Scope, hypotheses and normalization

This proof concerns the entire exact physical solution for a ball. Its sole purpose is to test an attempted original-goal exclusion: if the scattered field always had modulus strictly below the unit plane wave in the exterior, the total field could not have an extra zero boundary. The theorem disproves that proposed bound in the original physical incidence class. No new measurement, incidence, boundary condition or finite-dimensional scattering model replaces the given physical problem.

Initially k=1 and D=B_3(0); d is any real unit vector. Put r=|x|, t=x·d/r. The physical solution exists and is smooth up to the sphere from outside. We use the standard smooth-boundary regularity for the scalar Helmholtz Dirichlet problem: a solution with smooth Dirichlet data on a smooth boundary has all one-sided spatial derivatives smooth on compact boundary collars. The incident field is entire and the sphere smooth, so the hypotheses hold. Exterior uniqueness follows from Green's imaginary-part flux and the outgoing spherical-harmonic expansion, or the usual Rellich lemma. These are elementary classical foundations for the physical problem, not imported research-paper claims.


# Definitions and elementary radial foundations

Use the real functions j_n,y_n and h_n=j_n+i y_n given by

    j0(r)=sin(r)/r, j1(r)=sin(r)/r²−cos(r)/r,
    y0(r)=−cos(r)/r, y1(r)=−cos(r)/r²−sin(r)/r,
    f_(n+1)(r)=(2n+1)f_n(r)/r−f_(n−1)(r).

Their initial formulas and recurrence give the spherical radial equation and the differential identity f_n'=f_(n−1)−(n+1)f_n/r for n≥1. The Wronskian j_n y_n'−j_n' y_n=1/r² holds at n=0 by direct differentiation. For n≥1 the differential identity reduces it to j_n y_(n−1)−j_(n−1)y_n, and the three-term recurrence makes that expression equal to the preceding Wronskian. Hence it holds for every n and h_n(r) never vanishes for real r>0. Define

    a_n=−i i^n(2n+1)/(9h_n(3)), b_n=−y_n(3),
    z_n=3e^(−3i)h_n(3),
    C=(−i/3)Σ_(n=0)^11 i^n(2n+1)/z_n.

These definitions precede all tail and coefficient claims. Direct substitution gives z0=−i, z1=−1−i/3 and z_(n+1)=(2n+1)z_n/3−z_(n−1), so C is a well-defined Gaussian rational. Legendre polynomials are normalized by P_n(1)=1; their standard Rodrigues formula is P_n(t)=(2^n n!)^(-1)(d/dt)^n(t²−1)^n.

# lemma lem:finite-exact-arithmetic

## statement

The definitions above obey 0<b2<b3 and b3>1/2. More precisely, exact enclosing intervals are

    b2 ∈ [53407667/200000000, 2086237/7812500],
    b3 ∈ [101604611/200000000, 31751441/62500000],
    Re(e^(−6i)C) ∈ [−184515437/10^9, −46128859/250000000].

Put T=81/1146880. Using the unrounded Taylor enclosures in the exact calculation below, the interval enclosing −2Re(e^(−6i)C)±2T is contained in [368889621/10^9,369172127/10^9]. The separately displayed coarse interval for Re(e^(−6i)C) is informational and is not substituted for those unrounded enclosures. The former number is greater than1/3. This lemma concerns finite exact constants and does not yet assert a physical truncation estimate.

## proof

The recurrence gives b2=−2cos(3)/9+sin(3)/3 and b3=−13cos(3)/27+2sin(3)/9. For cos(x), sum the Taylor polynomial through degree40 and use error |x|^41/41!; for sin(x), sum through degree41 and use |x|^42/42!. These are Lagrange remainder bounds because every real sine/cosine derivative has modulus≤1. They are valid at x=3 and6 without assuming the initial Taylor terms decrease. The finite Gaussian-rational recurrences and all interval operations are specified in the entire code below. Outward rounding of displayed bounds uses only exact Fraction floor and ceiling. The statements follow by integer comparison of the resulting fractions.

This code was actually executed before recovery; its unchanged output is preserved below. Recovery does not rerun the already completed arithmetic certificate. The code's assignment named 'derivative' is, at this stage, merely the finite interval −2Re(e^(−6i)C)±2T; its identification with a physical enclosure is proved after the full-tail and boundary-series lemmas. Thus no tail claim is smuggled into this arithmetic lemma.

```python
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json
base=Path(__file__).resolve().parent
def add(z,w): return (z[0]+w[0],z[1]+w[1])
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def scale(a,z): return (a*z[0],a*z[1])
def inv(z):
    m=z[0]*z[0]+z[1]*z[1]
    assert m>0
    return (z[0]/m,-z[1]/m)
def trig(x,kind):
    value=sum(((-1)**m*F(x**(2*m+(kind=='sin')),factorial(2*m+(kind=='sin'))) for m in range(21)),F(0))
    # Taylor polynomial degree40 (cos) or41 (sin), Lagrange remainder.
    degree=40 if kind=='cos' else 41
    error=F(abs(x)**(degree+1),factorial(degree+1))
    return (value-error,value+error)
def isum(a,b): return (a[0]+b[0],a[1]+b[1])
def iscale(c,a): return (c*a[0],c*a[1]) if c>=0 else (c*a[1],c*a[0])
def coarse(a,den=10**9):
    lo=(a[0]*den).__floor__()
    hi=(a[1]*den).__ceil__()
    return [str(F(lo,den)),str(F(hi,den))]
sin3,cos3=trig(3,'sin'),trig(3,'cos')
# b2=-y2(3)=-2cos(3)/9+sin(3)/3; b3=-y3(3)=-13cos(3)/27+2sin(3)/9.
# Recurrence checked directly from y0=-cos(3)/3, y1=-cos(3)/9-sin(3)/3.
y0=iscale(F(-1,3),cos3)
y1=isum(iscale(F(-1,9),cos3),iscale(F(-1,3),sin3))
y2=isum(y1,iscale(-1,y0))
y3=isum(iscale(F(5,3),y2),iscale(-1,y1))
b2,b3=iscale(-1,y2),iscale(-1,y3)
assert b2[0]>0 and b3[0]>b2[1] and b3[0]>F(1,2)
z=[(F(0),F(-1)),(F(-1),F(-1,3))]
for n in range(1,11): z.append(add(scale(F(2*n+1,3),z[n]),scale(-1,z[n-1])))
ipowers=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
# e^{-3i}q(3d)=e^{-6i}C, C=(-i/3) sum_{n=0}^{11} i^n(2n+1)/z_n, plus tail.
C=(F(0),F(0))
for n in range(12): C=add(C,scale(F(2*n+1),mul(ipowers[n%4],inv(z[n]))))
C=mul((F(0),F(-1,3)),C)
cos6,sin6=trig(6,'cos'),trig(6,'sin')
real_prefix=isum(iscale(C[0],cos6),iscale(C[1],sin6))
# for n>=12, t_n=(2/9)(2n+1)(3/2)^{n-3}/(n-2)!, t_{n+1}/t_n<=1/6.
N=12
tN=F(2*(2*N+1),9)*F(3,2)**(N-3)/factorial(N-2)
ratio=F(3,2*(N-1))*F(2*N+3,2*N+1)
assert ratio<F(1,6)
tail=F(6,5)*tN
assert tail<F(1,1000)
derivative=(-2*real_prefix[1]-2*tail,-2*real_prefix[0]+2*tail)
assert derivative[0]>F(1,3)
report={'arithmetic':'exact fractions only; all inequalities strict','N':N,'b2_enclosure':coarse(b2),'b3_enclosure':coarse(b3),'C_exact':[str(x) for x in C],'C_enclosure':[coarse((x,x)) for x in C],'Re_exp_minus_6i_C_enclosure':coarse(real_prefix),'tail_exact':str(tail),'tail_less_than':'1/1000','dimensionless_outward_derivative_enclosure':coarse(derivative),'derivative_strictly_greater_than':'1/3','all_assertions_passed':True}
(base/'sphere_exact_v2_raw.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))
```

Actual preserved output:

```json
{
  "arithmetic": "exact fractions only; all inequalities strict",
  "N": 12,
  "b2_enclosure": [
    "53407667/200000000",
    "2086237/7812500"
  ],
  "b3_enclosure": [
    "101604611/200000000",
    "31751441/62500000"
  ],
  "C_exact": [
    "-38396526877624764824089867698952154128624262040420636102085622712862/278108524812292959827425492776256387407055744527935496668774403726375",
    "17236113529923672202389162195609596580614072315794052835827118829378/92702841604097653275808497592085462469018581509311832222924801242125"
  ],
  "C_enclosure": [
    [
      "-138063107/1000000000",
      "-69031553/500000000"
    ],
    [
      "92964321/500000000",
      "185928643/1000000000"
    ]
  ],
  "Re_exp_minus_6i_C_enclosure": [
    "-184515437/1000000000",
    "-46128859/250000000"
  ],
  "tail_exact": "81/1146880",
  "tail_less_than": "1/1000",
  "dimensionless_outward_derivative_enclosure": [
    "368889621/1000000000",
    "369172127/1000000000"
  ],
  "derivative_strictly_greater_than": "1/3",
  "all_assertions_passed": true
}
```

QED.

# lemma lem:full-tail-bound

## statement

For n≥3,

    |h_n(3)| > (1/2)(2/3)^(n−3)(n−2)!.

The absolute sum of a_n P_n(t) with n≥12, at any t∈[−1,1], is less than

    T=81/1146880 < 1/1000.                                      (2)

## proof

The elementary bound |P_n(t)|≤1 used here follows from P_n(t)=(1/π)∫_0^π[t+i sqrt(1−t²)cosφ]^n dφ: binomial expansion gives Rodrigues' polynomial and the integrand has modulus≤1.

Write b_n=−y_n(3). The initial recurrence gives

    b2=−2cos(3)/9+sin(3)/3,
    b3=−13cos(3)/27+2sin(3)/9.

The exact Taylor enclosures in the preceding lemma give 0<b2<b3 and b3>1/2. If b_n≥b_(n−1)>0 for n≥3, then

    b_(n+1)=(2n+1)b_n/3−b_(n−1)≥(2n−2)b_n/3>b_n.

Induction yields b_n>(1/2)∏_(m=3)^(n−1)(2m−2)/3=(1/2)(2/3)^(n−3)(n−2)!. Since |h_n|≥|y_n|=b_n, the first assertion follows. The magnitude of a_n P_n(t) is bounded above by

    t_n=(2/9)(2n+1)(3/2)^(n−3)/(n−2)!.

For n≥12, t_(n+1)/t_n=[3/(2(n−1))][(2n+3)/(2n+1)]≤81/550<1/6, since each factor decreases in n. Summing the geometric majorant gives Σ_(n≥12)t_n≤(6/5)t_12=81/1146880. The strict initial lower bound for |h_n| makes the bound for the actual series strict. This estimate covers every discarded mode. QED.

# lemma lem:full-boundary-series

## statement

Let q(t)=∂rU(3,t), with the normal pointing out of the ball. Define real spherical Bessel functions by

    j0(r)=sin(r)/r, j1(r)=sin(r)/r²−cos(r)/r,
    y0(r)=−cos(r)/r, y1(r)=−cos(r)/r²−sin(r)/r,
    f_(n+1)(r)=(2n+1)f_n(r)/r−f_(n−1)(r),
    h_n=j_n+i y_n.

With Legendre polynomials P_n normalized by P_n(1)=1, the exact boundary derivative is

    q(t)=Σ_(n=0)^∞ [−i i^n(2n+1)/(9 h_n(3))] P_n(t).                 (1)

The series converges absolutely and uniformly. In particular at the shadow pole t=1 every term has P_n(1)=1.

## proof

Rotations fixing d leave both the ball and incident plane unchanged. Exterior uniqueness makes U axisymmetric. Projecting onto Legendre polynomials in t gives the radial equation

    f''+2f'/r+[1−n(n+1)/r²]f=0.

The plane expansion has coefficients i^n(2n+1)j_n(r). One direct justification is Rodrigues' formula for P_n, integration by parts in ∫_(-1)^1 e^{irt}P_n(t)dt, and the resulting identity ∫e^{irt}P_n(t)dt=2i^n j_n(r). It may also be taken as the definition of j_n; integration by parts gives exactly the initial functions and recurrence displayed above. The two displayed real functions j_n,y_n solve the radial equation. Their Wronskian is

    j_n y_n'−j_n' y_n=1/r².

For n=0 this follows by differentiation of sin(r)/r and −cos(r)/r. The differential recurrences f_n'=f_(n−1)−(n+1)f_n/r, obtained inductively from the same initial functions and recurrence, preserve this Wronskian for successive n. Thus h_n(3)≠0, because real j_n,y_n cannot vanish simultaneously. The outgoing radial solution is h_n: its recurrence and h0=−i e^{ir}/r, h1=−e^{ir}(1+i/r)/r show its outgoing asymptotics; the independent conjugate solution is incoming.

Projection of the physical scattered field and its Sommerfeld condition therefore gives the exact nth total radial coefficient

    i^n(2n+1)[j_n(r)−j_n(3)h_n(r)/h_n(3)].

Differentiating at r=3 is valid for the projected smooth physical field, without differentiating an unspecified remainder. The Wronskian gives j_n'−j_n h_n'/h_n=−i/(r²h_n). This proves every coefficient in (1).

The preceding full-tail lemma gives a summable absolute majorant for its terms, since |P_n(t)|≤1 on [−1,1]. For clarity that elementary bound follows from the integral formula

    P_n(t)=(1/π)∫_0^π [t+i sqrt(1−t²)cosφ]^n dφ;

expansion of the integral verifies Rodrigues' polynomial, and the integrand has modulus at most1. The uniformly convergent series thus defines a continuous function with exactly q's Legendre coefficients. Completeness of polynomials in continuous functions (or of the Legendre basis in L²) makes it equal to q everywhere. Hence the boundary value is the full physical derivative, not a truncated model. QED.


# lemma lem:full-sign

## statement

For the exact physical boundary derivative, −2Re[e^(−3i)q(1)]>1/3.

## proof

Since 1/h_n(3)=3e^(−3i)/z_n, the n=0,...,11 part of e^(−3i)q(1) is e^(−6i)C. The full-tail lemma gives |e^(−3i)q(1)−e^(−6i)C|<T. Therefore −2Re[e^(−3i)q(1)] lies inside the finite arithmetic interval −2Re[e^(−6i)C]±2T. Its certified lower endpoint is 368889621/10^9>1/3. This controls all remaining angular modes and proves a strict inequality for the actual physical field. QED.

# lemma lem:intensity-and-original-normalization

## statement

At k=1, the outward derivative of |s|² at x=3d is −2Re[e^(−3i)q(1)]. For arbitrary originally fixed k,d, the corresponding derivative for the ball of radius3/k is k times this number.

## proof

On the entire sphere s=−p. At the pole, ∂r s=q−i e^(3i). Hence

    ∂r|s|²=2Re[−e^(−3i)(q−i e^(3i))]=−2Re[e^(−3i)q].

For general k keep the same direction d and set y=kx. If U_1(y;d)=e^(iy·d)+s_1(y;d) is the unit-frequency solution for B3, then U_k(x)=U_1(kx;d) solves the exact Helmholtz equation with frequency k outside B_(3/k). Its boundary trace is zero on the whole sphere, and its incident field is precisely e^(ikx·d), with coefficient one. Its scattered part is outgoing; under the usual e^(ikr)/r convention its far field is F_1/k. Exterior uniqueness identifies it with the physical solution. The radial derivative acquires the factor k. The ball has one-sided analytic boundary, is bounded and has connected exterior. No restriction on the target class is inferred from this particular example. QED.

# theorem thm:original-plane-amplitude-overshoot

## statement

# An exact original-plane scattered-amplitude countertest

For every already fixed k>0 and d in S², let D be the open ball of radius3/k centered at0. Let U=p_d+s be its actual outgoing sound-soft total field for precisely p_d(x)=exp(ikx·d), coefficient one, with zero trace on the entire sphere. Then

    [d/dρ |s((3/k+ρ)d)|²]_(ρ=0+) > k/3.

Consequently there is δ>0 such that |s((3/k+ρ)d)|²>1+(k/6)ρ>1 for 0<ρ<δ. The full field and its derivative here include every angular mode. The inequality follows from exact rational arithmetic and a proved bound on the entire infinite tail, not from an unvalidated finite partial-wave approximation.

This is a counterexample to the proposed universal bound |s|≤1 in the physical exterior under a unit single plane wave. It is not a pair of obstacles, does not assert an extra complete zero boundary, and does not settle the original fixed-plane uniqueness/counterexample problem.

## proof

The full-sign lemma gives the strict dimensionless derivative bound. The intensity and normalization lemma identifies it with the physical scattered-intensity derivative and restores every prescribed k,d with coefficient exactly one. At the boundary |s|²=1. Smoothness up to the sphere and the strict derivative bound imply that for some δ>0 the radial derivative remains greater than k/6 on [0,δ). Integrating gives |s((3/k+ρ)d)|²>1+(k/6)ρ for 0<ρ<δ. This proves the complete scoped assertion. QED.

## Dependencies, scope and first open arrow

The carrying chain is elementary radial/Legendre identities, finite exact rational arithmetic with Taylor remainders, an analytic bound for the entire infinite tail, smooth physical Dirichlet regularity and exterior uniqueness, and exact scaling back to the original k,d and unit incident coefficient. Every nontrivial calculation is above. No literature theorem, previous verifier verdict or finite-mode equality is a carrying premise.

The first unproved original-goal arrow is to exclude, or exactly realize, a second entire zero Dirichlet boundary of a coefficient-one single-plane physical field. A scattered modulus greater than one does not imply U=0, nor a closed zero surface, nor a distinct same-data obstacle pair. The original full target remains unresolved.

## Reproducibility

The complete saved request contains this whole proof and its exact statement. The original sphere_exact_v2.py and its actual output remain frozen; the source and output are embedded above. Repeating that arithmetic is unnecessary to reproduce the logical tail bounds and original physical normalization. Any external verification report must be a real fresh native response; this file asserts none in advance.


Use AGENTS.md to verify the above proof for the statement.