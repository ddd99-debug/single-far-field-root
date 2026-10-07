Run_id: 20260908T153441Z_a425619be477. Statement: Prove the entire local first-alias theorem in section 1: for each N>=4, a real analytic complex field with C_N character one, a simple zero of its linear axis coefficient, and a nonzero coefficient of conjugate(w)^(N-1) has no embedded smooth two-dimensional zero-surface patch through that axis point. No symmetry of the hypothetical surface is assumed. Also prove its exact regular-polygon Poisson-field application: for each fixed N=4,5,6, at every sufficiently close nonresonant radius to the second j1 root, no smooth zero-surface patch crosses a fixed compact interior axis segment. Check the included exact Arb computation plus infinite tails that certify the required first aliases. The general all-N application remains conditional on nonzero alias; off-axis domains and physical realizability of the free coefficients remain open. This is not original unrestricted obstacle uniqueness.. Proof:
# First-alias obstruction for regular polygons, without symmetry of the zero surface

Status: AUTHOR_CANDIDATE_UNVERIFIED. This is a bounded extension written after the previous candidate freeze. It changes none of the earlier frozen proofs or certificates. Its all-N statement is conditional on an explicitly nonzero coefficient; that coefficient is certified here only for N=4,5,6. No original physical counterexample or uniqueness theorem is claimed.

## 1. Local divisibility theorem for every N>=4

Write w=x+i y and let F(w,z) be complex valued and real analytic near an axis point (0,z_0). Suppose, for theta=2 pi/N,

    F(exp(i theta)w,z)=exp(i theta)F(w,z).                    (1.1)

Let A(z) be the coefficient of w in its transverse Taylor expansion, and B(z) the coefficient of conjugate(w)^(N-1). If

    A(z_0)=0,       A'(z_0)!=0,       B(z_0)!=0,              (1.2)

then no embedded C-infinity two-dimensional zero-surface patch of F can pass through (0,z_0). No symmetry, radial-graph form, or preassigned tangent plane is imposed on that surface. The derivative and coefficient in (1.2) may be complex.

Proof. Expand F as a convergent power series in w, conjugate(w), and t=z-z_0. These are valid complex-linear coordinates for the complexification of a real analytic expansion in x,y,t. Covariance (1.1) says that a nonzero monomial w^p conjugate(w)^q t^r must obey

    p-q = 1 modulo N.                                      (1.3)

In particular F is zero on the axis. For N>=4 there is no allowed quadratic transverse term other than w t; since A(z_0)=0, its homogeneous quadratic Taylor polynomial is exactly

    A'(z_0) t w.                                            (1.4)

At every tangent vector of a C2 zero surface through the point, (1.4) must vanish. The common real zero set of t w is the union of the horizontal plane {t=0} and the vertical axis {w=0}. A two-dimensional real linear plane contained in that union must be the horizontal plane. Hence the hypothetical smooth surface is locally a graph

    t=h(x,y),       h(0)=0,       Dh(0)=0,

with h real and smooth. This conclusion was derived, not assumed.

Now examine the Taylor polynomial of F(w,z_0+h(w,conjugate(w))) through degree N-1 in the two transverse variables. Every monomial with p>=1 in the original expansion remains divisible by w after substitution, regardless of the shape coefficients of h. If p=0, the covariance rule forces q=N-1,2N-1,3N-1,... . The first such term is B(z_0)conjugate(w)^(N-1). Its terms with positive powers of t acquire at least two further degrees because h=O(|w|^2). All later aliases already have higher degree. Therefore the homogeneous term of degree N-1 in the composition has the form

    B(z_0)conjugate(w)^(N-1) + w Q_(N-2)(w,conjugate(w)),    (1.5)

for some homogeneous complex polynomial Q_(N-2), with arbitrary shape corrections included in it.

If the composition vanished on a surface, its Taylor polynomial would vanish identically as a polynomial in real x,y. The invertible complex-linear change w=x+i y, conjugate(w)=x-i y identifies these polynomial coefficients with those in C[w,conjugate(w)]. The first term in (1.5) is not divisible by w while the second term is. Thus (1.5) cannot be the zero polynomial when B(z_0)!=0. This is the contradiction.

Only a finite Taylor jet is used; the argument does not presume an analytic zero surface. In particular smooth nonanalytic or flat shape corrections cannot remove the displayed nonzero coefficient. This proves the theorem.

## 2. What lower shape corrections can and cannot cancel

The lowest rotationally allowed non-alias terms have the form w times functions of |w|^2 and z. A real displacement h can sometimes absorb radial terms of this form, provided the needed coefficients after division by A'(z_0) are real. Other terms having a factor w can also interact with lower shape corrections. This proof does not assume these lower equations are solvable; their failure would only give an earlier obstruction.

Even if every lower equation is solvable, all these corrections remain divisible by w. The pure conjugate(w)^(N-1) coefficient in (1.5) survives. It cannot be canceled by arbitrary real smooth shape coefficients of any lower degree or by a horizontal tilt, which (1.4) already disallows. The first-alias condition is therefore a rigorous obstruction after all such possible corrections have been allowed.

If B(z_0)=0, this theorem says nothing about higher aliases or existence of a zero surface. If A'(z_0)=0, the tangent-plane reduction may fail. Neither missing condition is silently dropped.

## 3. Exact regular-polygon Poisson fields

Fix the unit-frequency normalization k=1. For general originally fixed k>0, set y=kx and L=kR; the kernel scales as K_R^k(x,R omega)=k^2 K_L^1(kx,L omega), so this change preserves all zero-surface assertions.

For N>=4 let

    phi_j=2 pi j/N,
    omega_j=(cos phi_j,sin phi_j,0),
    c_j=exp(i phi_j),       j=0,...,N-1.

At a nonresonant radius R, let

    F_(N,R)(x)=sum_j c_j K_R(x,R omega_j),
    K_R(x,R omega)=1/(4 pi R^2) sum_(l>=0)(2l+1)
         [j_l(|x|)/j_l(R)]P_l(xhat dot omega).

These are exact real-kernel Poisson sums. Rotating by 2 pi/N permutes the sources and proves (1.1). Reflection in y conjugates the field, so the coefficients below are real for real z; evenness in z follows from the equatorial source positions.

The linear and first-alias coefficients on the positive axis are

    A_(N,R)(z)=N/(8 pi R^2 z) sum_(l>=0)(2l+1)
                              [j_l(z)/j_l(R)]P_l'(0),

    B_(N,R)(z)=N/[4 pi R^2 2^m m! z^m]
                  * sum_(l>=m, l-m even)(2l+1)[j_l(z)/j_l(R)]P_l^(m)(0),
    m=N-1.                                                  (3.1)

For the first formula use sum_j c_j cos(phi-phi_j)=(N/2)exp(i phi). For the second, the coefficient of exp(-i m phi) in sum_j c_j cos(phi-phi_j)^m is N/2^m when m=N-1. This is the first angular alias. Radial corrections from |x|=sqrt(z^2+|w|^2) multiply lower monomials by powers of |w|^2 and retain a factor w; they cannot contribute to the pure conjugate(w)^m coefficient. The Legendre Taylor factor 1/m! gives (3.1).

All expansions converge with every derivative on compact interior sets. They extend evenly and analytically to z=0.

## 4. Simple axis roots near the second degree-one pole

Let a in (pi,3pi/2) and R_* in (2pi,5pi/2) be respectively the first and second positive zeros of j_1. The j_1 zero at R_* is simple, and no other angular degree vanishes there: the supplied certificate checks l=0,2,...,7, while l>=8 is excluded by the centrifugal bound l(l+1)>=72>R_*^2.

For each fixed N and each compact |z|<=s<R_*, isolate the l=1 term in A. Its remainder is uniformly bounded with derivatives near R_*. The large-degree part converges geometrically; the finitely many other denominators remain nonzero. Consequently

    j_1(R) A_(N,R)(z)
       -> [3N/(8 pi R_*^2)] j_1(z)/z                       (4.1)

in C1 and higher fixed norms there. The limit is nonzero at zero and has simple zeros only at z=+a and z=-a inside (-R_*,R_*).

Since m=N-1>=3, the l=1 derivative in B vanishes identically. Thus B_(N,R)(z) is continuous through R=R_* near z=+a and z=-a. If B_(N,R_*)(a)!=0, it is also nonzero at -a by evenness and stays nonzero near both points. Equation (4.1) then puts all zeros of A_(N,R) on any fixed |z|<=s in those neighborhoods, where they are simple. At such roots the hypotheses (1.2) apply. At every other axis point A!=0 and the real Jacobian already has rank two, which also precludes a two-dimensional zero surface.

Therefore, CONDITIONAL ON B_(N,R_*)(a)!=0, for every 0<s<R_* and every sufficiently close nonresonant R, no smooth zero-surface patch of F_(N,R) can cross the axis segment |z|<=s. Every bounded smooth whole-zero-boundary domain compactly contained in B_s and intersecting the axis would have a boundary point there and is consequently excluded. This includes smooth radial graphs close to S_a after choosing a<s<R_*.

The coefficient condition is certified below only for N=4,5,6. No all-N sign or nonvanishing assertion is made.

## 5. Bounded rigorous coefficient checks for N=4,5,6

The new standalone `alias_certificate.py` ran using the existing Python executable specified in `../REPRODUCE.md`; it does not import or execute the frozen triangle script. Its output JSON records Python 3.12.14, python-flint 0.7.1, FLINT 3.2.0, and 768-bit working precision.

As in the earlier independently saved calculation, the script brackets roots of sin z-z cos z by 180 exact-rational bisections, starting at [4.4,4.6] and [7.7,7.8]. Endpoint signs and the fixed sign of z sin z prove existence and uniqueness in these brackets. All comparisons are checked with Arb. The rational endpoints and all low-degree nonresonance intervals are saved.

For l>=m with l-m even the derivative coefficient is the exact rational

    P_l^(m)(0)=(-1)^((l-m)/2) (l+m)!
                 /[2^l ((l-m)/2)! ((l+m)/2)!],              (5.1)

and it is zero otherwise. Finite sums are evaluated through l=100 by the rigorously enclosed half-integer Bessel formula j_l(z)=sqrt(pi/(2z))J_(l+1/2)(z). Every denominator is checked to exclude zero.

Here is the full analytic tail bound, including all omitted orders. Let M=101, q=a_+/R_-<1 from the rational root endpoints, and

    C=1/[1-R_+^2/(2(2M+3))].

The alternating spherical-Bessel series gives 0<j_l(a)/j_l(R_*)<=C q^l for every l>=M, because its successive terms decrease and its first correction bounds the denominator below. From (5.1), with u=(l-m)/2 and v=(l+m)/2,

    |P_l^(m)(0)|
      =[(l+m)!/l!] * binomial(l,u)/2^l
      <=(l+m)^m <=(2l)^m.

Thus the absolute tail is bounded by

    3*2^m*C sum_(l=M)^infinity l^(m+1)q^l
      <= 3*2^m*C M^(m+1)q^M
                    /[1-q(1+1/M)^(m+1)].                  (5.2)

The denominator is checked positive for each of the three tested m. The inequality follows by bounding every successive ratio of l^(m+1)q^l by q(1+1/M)^(m+1). The program adds the entire tail as a symmetric outward-rounded ball.

The resulting first-alias intervals are:

    N=4: B in [-0.0006315525363408571 +/- 5.44e-20],
    N=5: B in [ 0.000092128608348168  +/- 1.91e-19],
    N=6: B in [ 0.000002669255251053  +/- 8.56e-19].

Each excludes zero. Hence the conditional conclusion of section 4 is established for these three fixed N at author-plus-computation level, pending its own fresh independent verification. The actual sum tail bounds before the harmless coefficient prefactor are respectively less than 1.260e-14, 2.584e-12 and 5.302e-10. No unbounded-error numerical residual is used.

## 6. Scope, dependencies and stop boundary

This completes the bounded requested extension. Its general mathematical lemma covers arbitrary smooth zero surfaces, and specifically identifies why the first non-w-divisible alias cannot be canceled by any lower shape correction. The finite coefficient checks cover only N=4,5,6. No further coefficient scan or unbounded research queue was started.

The polygon coefficients are freely specified auxiliary drives. They are not asserted to arise from the actual closed-sphere normal derivative under the originally prescribed coefficient-one incident plane wave. The proof excludes certain candidate closed zero surfaces; it does not produce a second obstacle, eliminate off-axis domains, or solve original single-far-field uniqueness.

The real analytic expansion and rotational identities are derived above. Spherical conventions use [DLMF 10.47](https://dlmf.nist.gov/10.47) and [10.51](https://dlmf.nist.gov/10.51). [FLINT real hypergeometric documentation](https://flintlib.org/doc/arb_hypgeom.html) and [python-flint real-ball documentation](https://python-flint.readthedocs.io/en/latest/arb.html) specify the ball/Bessel interfaces; the local runtime version is recorded separately from these newer online documentation versions. No native verifier or Lean checker was run by this helper. Earlier frozen inputs remain byte-for-byte intact.


# V2 definition clarification before native submission

The original author source is preserved. The B sum is explicitly restricted
to l>=m with l-m even, as in the actual certificate. Since m>=3, its
continuation to R=R_* has no formal 0/0 summand at l=1. This is only a
clarification of the removed zero coefficients, not an assigned pole value.

# Complete interval certificate source

```python
"""Bounded Arb check of first-alias coefficients for N=4,5,6 only.

Independent output path; never imports or executes the frozen triangle script.
The full analytic tail is included. No native/physical certificate is claimed.
"""
from fractions import Fraction
from math import factorial
from pathlib import Path
import json,sys,flint
from flint import arb,fmpq,ctx
ctx.prec=768

def A(q):
    return arb(fmpq(q.numerator,q.denominator)) if isinstance(q,Fraction) else arb(q)

def root_bracket(lo,hi,increasing):
    lo,hi=Fraction(lo),Fraction(hi)
    def f(q):
        z=A(q)
        return z.sin()-z*z.cos()
    assert (f(lo)<0 and f(hi)>0) if increasing else (f(lo)>0 and f(hi)<0)
    z=arb(A((lo+hi)/2),A((hi-lo)/2))
    assert z*z.sin()>0 if increasing else z*z.sin()<0
    for _ in range(180):
        mid=(lo+hi)/2
        v=f(mid)
        assert v>0 or v<0
        if (v<0)==increasing: lo=mid
        else: hi=mid
    return lo,hi,arb(A((lo+hi)/2),A((hi-lo)/2))

alo,ahi,a=root_bracket('4.4','4.6',False)
rlo,rhi,R=root_bracket('7.7','7.8',True)
assert arb.pi()<a and a<3*arb.pi()/2
assert 2*arb.pi()<R and R<5*arb.pi()/2

def jl(l,z):
    return (arb.pi()/(2*z)).sqrt()*z.bessel_j(A(Fraction(2*l+1,2)))

low={}
for l in range(8):
    if l==1: continue
    v=jl(l,R)
    assert not v.contains(0)
    low[str(l)]=v.str(40)
assert R*R<72

L=100
M=L+1
q=A(ahi/rlo)
C=1/(1-A(rhi*rhi)/A(2*(2*M+3)))
assert 0<q and q<1 and C>0
results=[]
for N in [4,5,6]:
    m=N-1
    finite=arb(0)
    for l in range(m,L+1,2):
        derivative=Fraction((-1)**((l-m)//2)*factorial(l+m),2**l*factorial((l-m)//2)*factorial((l+m)//2))
        denominator=jl(l,R)
        assert not denominator.contains(0)
        finite+=(2*l+1)*jl(l,a)/denominator*A(derivative)
    # Exact coefficient formula gives |P_l^(m)(0)| <= (l+m)!/l! <= (2l)^m.
    # For l>=M, successive l^(m+1)q^l ratios are <=q(1+1/M)^(m+1).
    ratio=q*A(Fraction(M+1,M))**(m+1)
    assert ratio<1
    tail=3*2**m*C*M**(m+1)*q**M/(1-ratio)
    total=finite+arb(0,tail.upper())
    coefficient=N*total/(4*arb.pi()*R*R*2**m*factorial(m)*a**m)
    assert not total.contains(0)
    assert not coefficient.contains(0)
    results.append({'N':N,'m':m,'finite_sum':finite.str(55),'absolute_tail_bound':tail.str(45),'full_sum':total.str(45),'first_alias_B':coefficient.str(45),'nonzero_certified':True})

report={
    'scope':'First aliases for regular N-gons N=4,5,6 at first j1 zero a and second j1 pole R; k=1.',
    'precision_bits':ctx.prec,'python_version':sys.version,'python_flint_version':flint.__version__,'flint_version':getattr(flint,'__FLINT_VERSION__','UNAVAILABLE'),
    'a':a.str(60),'R':R.str(60),
    'a_lower':str(alo),'a_upper':str(ahi),'R_lower':str(rlo),'R_upper':str(rhi),
    'low_degree_nonresonance':low,'large_degree_nonresonance':'l>=8 implies l(l+1)>=72>R^2',
    'cutoff':L,'results':results,'all_N_nonvanishing_claimed':False,'native_verifier_run':False,'physical_counterexample':False,
}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))

```

# Actual interval output, independently replayed on a copy

```json
{
  "scope": "First aliases for regular N-gons N=4,5,6 at first j1 zero a and second j1 pole R; k=1.",
  "precision_bits": 768,
  "python_version": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "python_flint_version": "0.7.1",
  "flint_version": "3.2.0",
  "a": "[4.493409457909064175307880927280322082215583872290040803 +/- 1.34e-55]",
  "R": "[7.7252518369377071641950689330629866263781593046107911866 +/- 7.51e-56]",
  "a_lower": "6886129957530251759878584215525006226138453224466404193/1532495540865888858358347027150309183618739122183602176",
  "a_upper": "17215324893825629399696460538812515565346133061166010483/3831238852164722145895867567875772959046847805459005440",
  "R_lower": "118389139921730529805717053332089647150305387459100840379/15324955408658888583583470271503091836187391221836021760",
  "R_upper": "5919456996086526490285852666604482357515269372955042019/766247770432944429179173513575154591809369561091801088",
  "low_degree_nonresonance": {
    "0": "[0.1283745535258991366930307782338695021607 +/- 1.85e-41]",
    "2": "[-0.1283745535258991366930307782338695021607 +/- 1.85e-41]",
    "3": "[-0.08308761722956779341077917525388880657471 +/- 1.77e-42]",
    "4": "[0.05308725767024373056437387032212457261824 +/- 3.00e-42]",
    "5": "[0.1449348332319897754957103710824791362791 +/- 6.13e-42]",
    "6": "[0.1532857123252382546512387979802256412139 +/- 4.33e-41]",
    "7": "[0.1130132961351442309778394140903007310558 +/- 4.30e-42]"
  },
  "large_degree_nonresonance": "l>=8 implies l(l+1)>=72>R^2",
  "cutoff": 100,
  "results": [
    {
      "N": 4,
      "m": 3,
      "finite_sum": "[-515.64863318773839433785594774337009646756403306998589 +/- 8.95e-51]",
      "absolute_tail_bound": "[1.25965528029656623515056999752343105886017486e-14 +/- 4.57e-59]",
      "full_sum": "[-515.6486331877384 +/- 1.83e-14]",
      "first_alias_B": "[-0.0006315525363408571 +/- 5.44e-20]",
      "nonzero_certified": true
    },
    {
      "N": 5,
      "m": 4,
      "finite_sum": "[2163.1909997919145803858149652234859653589407675217620 +/- 4.64e-50]",
      "absolute_tail_bound": "[2.58369012161584611162360073987989300112558289e-12 +/- 1.95e-57]",
      "full_sum": "[2163.19099979191 +/- 7.17e-12]",
      "first_alias_B": "[9.2128608348168e-5 +/- 1.91e-19]",
      "nonzero_certified": true
    },
    {
      "N": 6,
      "m": 5,
      "finite_sum": "[2346.8493451462063612314600012389821499153085424487462 +/- 3.61e-50]",
      "absolute_tail_bound": "[5.30150792886494730074057552596319035509516971e-10 +/- 4.31e-55]",
      "full_sum": "[2346.849345146 +/- 7.37e-10]",
      "first_alias_B": "[2.669255251053e-6 +/- 8.56e-19]",
      "nonzero_certified": true
    }
  ],
  "all_N_nonvanishing_claimed": false,
  "native_verifier_run": false,
  "physical_counterexample": false
}

```


Use AGENTS.md to verify the above proof for the statement.