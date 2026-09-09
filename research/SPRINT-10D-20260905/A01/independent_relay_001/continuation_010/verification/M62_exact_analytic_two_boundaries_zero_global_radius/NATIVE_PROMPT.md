Run_id: 20260909T024016Z_5848a3131db8. Statement: # Exact analytic two-boundary countertest: statement

Let a<b be the first two positive zeros of spherical j_1. At frequency
one define on real space, using entire power-series interpretations,

    U_0=(x+i y)j_1(sqrt(x^2+y^2+z^2))/sqrt(x^2+y^2+z^2),
    V_n=(x+i y) I_1(n sqrt(x^2+y^2))/sqrt(x^2+y^2)
                                         cos(sqrt(1+n^2)z), n>=1,
    U_epsilon=U_0+sum_(n>=1)epsilon^n V_n.

Here I_1(w)=sum_(m>=0)(w/2)^(2m+1)/(m!(m+1)!), so no denominator
or square-root singularity is present in any individual V_n.

There is epsilon_0>0 with the following properties.

1. The family is jointly analytic on |epsilon|<epsilon_0 and a fixed
   spatial neighborhood of a real ball containing both base spheres.
   It solves (Delta+1)U=0 there. Every Eulerian jet at epsilon=0 is
   globally entire on C3: its n-th coefficient is V_n, n>=1.

2. For real |epsilon|<epsilon_0 there are real analytic positive
   radial graphs r_R(epsilon,theta_z), R=a,b, strictly nested, on
   which U_epsilon is exactly zero on BOTH ENTIRE boundaries.
   The graph functions are analytic on a neighborhood of the full
   closed theta_z interval, so the assertion includes both poles.
   They enclose smooth one-sided star-shaped balls with connected
   exteriors. The field on the annulus is nontrivial, with two
   linearly independent real components, and has analytic pullback
   dependence in every fixed C^m norm.

3. For every 0<epsilon<epsilon_0 put L=-log epsilon. The local
   field continues on the real cylinder sqrt(x^2+y^2)<L, but along
   the positive x axis it tends to plus infinity as x increases
   to L. More precisely, for h=L-x sufficiently small,

       U_epsilon(x,0,0)>=exp(-3)/(8pi sqrt(L)) h^(-1/2)-C_L.

   Consequently no globally smooth Helmholtz function on R3 can
   agree with this field on the annulus.

4. All outgoing Cauchy-extraction coefficients of this exact local
   field are zero. All outgoing Taylor jets are likewise zero.
   For positive epsilon there is therefore no alternative
   representation on the annulus by a globally entire incident
   plus an outgoing field on the exterior of its inner radial
   ball: such an outgoing field would have to vanish identically.

5. For every fixed R>0 and integer m>=0,

       lim_n ||V_n||_(C^m(closed B_R))^(1/n)=e^R.

   Thus the parameter series has exact radius e^(-R) in each such
   compact spatial norm, and zero common radius in the topology
   of globally entire Helmholtz fields. This failure occurs despite
   the exact analytic two-zero-boundary realization in item2.

This is an explicit auxiliary countertest to sufficiency of local
analyticity, entire finite jets and two exact zero surfaces for a
common global entire-incidence radius. Its first tangent is V_1,
not the canonical W_p-U_0; it does not test the specific canonical
higher jets. It is not an original fixed coefficient-one-plane
physical pair, a uniqueness theorem, or a statement at epsilon=1.
No claim that every negative or complex nonzero parameter fails
individual continuation is needed or made.

The complete proof and whole-tail bounds are in PROOF.md. This is
a private author candidate, not a native-verifier verdict.
. Proof:
# Exact analytic two-zero-boundary family with entire jets and zero common entire-incidence radius

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Private author candidate. No native-verifier result is used as a premise.
The proof is self-contained apart from the ordinary analytic implicit
function theorem and elementary uniqueness for Helmholtz solutions.

Dependency tag: UNCONDITIONAL_EXPLICIT_AUXILIARY_CONSTRUCTION.
This is not the canonical plane-tangent family, not an original physical
obstacle pair, and not a conclusion about the canonical higher jets.

## 1. Statement and exact formulas

Let a<b be the first two positive zeros of spherical j_1 and put

    r^2=x^2+y^2+z^2, rho^2=x^2+y^2, Psi(theta)=theta_x+i theta_y,
    U_0(x,y,z)=(x+i y) j_1(r)/r.

The expression j_1(r)/r has its entire power-series interpretation
at r=0 and at complex r^2. For every integer n>=1 define

    lambda_n=sqrt(1+n^2),
    V_n(x,y,z)=(x+i y) [I_1(n rho)/rho] cos(lambda_n z),            (1.1)

where

    I_1(w)=sum_(m>=0) (w/2)^(2m+1)/[m!(m+1)!].                   (1.2)

Consequently I_1(n rho)/rho is an entire function of rho^2 with
value n/2 at rho=0. There is no branch choice or division singularity
in (1.1), including the real z axis or the complex set x^2+y^2=0.

For a sufficiently small parameter disk |epsilon|<epsilon_0 set

    U_epsilon=U_0+sum_(n>=1) epsilon^n V_n.                       (1.3)

The following claims hold.

* This is jointly analytic in epsilon and space on a fixed complex
  neighborhood of a real ball containing both base spheres. It is a
  Helmholtz field there. Every Eulerian coefficient at epsilon=0 is
  globally entire on C3: coefficient V_n, or derivative n!V_n.
* There are positive, strictly nested, real analytic radial functions
  r_a(epsilon,t), r_b(epsilon,t), t=theta_z, defined for every
  sufficiently small real signed epsilon and on a neighborhood of
  the whole closed interval -1<=t<=1, such that U_epsilon is zero
  on both entire embedded surfaces r=r_R(epsilon,theta_z).
  The enclosed regions are smooth one-sided radial balls with
  connected exteriors. The field is an actual analytic local
  Dirichlet field on the annulus, not only a formal boundary jet.
* For every positive epsilon<epsilon_0 the local field has no
  continuation as a globally smooth Helmholtz field on R3. It also
  cannot agree on the annulus with any globally entire incident
  field plus an outgoing field on the exterior of the inner ball.
* Every extracted outgoing coefficient is zero. In particular every
  outgoing Taylor jet is zero. The failure belongs entirely to the
  regular incident extension.
* For every R>0 and every fixed m>=0,

       lim_(n->infinity) ||V_n||_(C^m(closed B_R))^(1/n)=e^R.     (1.4)

  Thus the parameter Taylor series has exact C^m(closed B_R) radius
  e^(-R), and no positive common radius over all real spatial balls.

Only positive nonzero epsilon is claimed to fail individual global
extension. That is already enough to disprove a positive common
entire-incidence radius. No assertion concerning every negative or
complex parameter is needed.

## 2. Entire Helmholtz coefficients, without a cylindrical-axis defect

An especially useful representation is

    V_n(x,y,z)=(1/(2pi))int_0^(2pi)
       exp[n(x cos u+y sin u)] exp(iu) cos(lambda_n z) du.        (2.1)

To identify it, take real rho>0 and x=rho cos phi,y=rho sin phi.
The change u=phi+v gives exp(i phi) times
(2pi)^(-1)int exp(n rho cos v) exp(iv)dv. Expanding the exponential,
or its two complex angular factors, gives exactly I_1(n rho).
Thus (2.1) equals (1.1) off the axis. The integral is entire on C3,
and the power-series version (1.1) is also entire, so equality
extends everywhere, including the axis and complex null cylinder.

Splitting the cosine in (2.1) into its two exponentials, each
integrand has exponent vector

    (n cos u,n sin u,plus or minus i lambda_n).

The sum of its squared coordinates is n^2-lambda_n^2=-1.
It therefore satisfies (Delta+1)exp(exponent)=0. Differentiation
under the compact u integral proves (Delta+1)V_n=0 everywhere.
These directions are complex exponential directions. They are not
real-direction Herglotz plane waves, and no such interpretation is
required here.

For the base field, use the entire series

    j_1(r)/r=sum_(m>=0) (-1)^m(r^2)^m/[2^m m!(2m+3)!!].          (2.2)

Substituting U=(x+i y)F(r^2) into Helmholtz gives
4r^2 F''+10F'+F=0. The coefficients in (2.2) have exactly the
recurrence that solves this equation, with F(0)=1/3.
Thus U_0 is also globally entire and Helmholtz.

## 3. Genuine local analytic convergence with all derivatives

On any compact complex spatial set K, (2.1) gives a bound

    |V_n(x)|<=exp(C_K n),                                      (3.1)

because lambda_n<=sqrt(2)n. Each fixed spatial derivative changes
the right side only by a fixed power of n. For example, on a
complex Euclidean ball of radius R, one may use C_K=sqrt(3)R:

    n(|Re x|^2+|Re y|^2)^(1/2)+lambda_n|Im z|
                                         <=sqrt(3)nR.

The compact angular integral contributes only unit total variation.
We may equally bound by a larger constant on a slightly larger
complex neighborhood and use Cauchy's derivative estimates.

Hence the series (1.3) converges normally on each product
|epsilon|<=q<exp(-C_K) and K, with every fixed epsilon and spatial
derivative. It is jointly holomorphic there and satisfies Helmholtz
term by term. Fix a sufficiently large ball containing radius b+2,
then choose a small epsilon disk and a slightly larger complex ball.
This supplies one fixed neighborhood for both base spheres, the
origin, and all the small perturbed graphs below.

For real epsilon>0 there is a larger explicit real continuation
domain. Put L=-log epsilon. On every compact subset of the real
cylinder rho<L, z arbitrary, the series converges with all real
derivatives. Indeed for real variables the exponential integrand
in (2.1) is at most exp(n rho), while cosine and its derivatives
are bounded by powers of lambda_n. Compact subsets have rho<=R<L,
so their derivative series are dominated by
sum epsilon^n C_m n^m exp(nR). This is an actual Helmholtz field on
the connected cylinder, not a claimed global entire function.

We reduce epsilon_0 so that for positive epsilon<epsilon_0,
L>b+2, and all small graphs and their fixed neighborhoods are
contained in that cylinder and in the smaller local ball used
for uniform parameter analyticity.

## 4. Two exact analytic zero surfaces, including the poles

Define the analytic amplitude by its entire series, not by dividing
a field identity only where x+i y is nonzero:

    A_epsilon(x,y,z)=j_1(r)/r
          +sum_(n>=1)epsilon^n [I_1(n rho)/rho] cos(lambda_n z).

Then U_epsilon=(x+i y)A_epsilon identically. The amplitude is real
for real x,y,z,epsilon and is invariant under rotations about the
z axis. Its radial meridional form is

    F(epsilon,s,t)=j_1(s)/s
       +sum_(n>=1)epsilon^n
          [I_1(n s sqrt(1-t^2))/(s sqrt(1-t^2))]
                                                   cos(lambda_n st). (4.1)

Every quotient in brackets is its series in s^2(1-t^2); it is
analytic at t=plus or minus1 and at s=0. On a fixed complex
neighborhood of s=a or b and of the full real interval [-1,1],
the n-th amplitude summand is bounded by C n exp(Cn). This follows
directly from (1.2), or from the even integral in Section 5.
Consequently (4.1) is jointly analytic on one such neighborhood
for a common sufficiently small epsilon disk.

At epsilon=0 and R=a,b,

    F(0,R,t)=0,
    partial_s F(0,R,t)=j_1'(R)/R=kappa_R/R !=0.                  (4.2)

The derivative is independent of t. The roots are simple: using
j_1(s)=(sin s-s cos s)/s^2, at a positive root tan R=R and
kappa_R=cos R!=0. The first two positive roots lie on the first
two positive branches (pi,3pi/2) and (2pi,5pi/2), so a<b.

The ordinary analytic implicit function theorem and compactness
of [-1,1] give one common epsilon_0 and analytic solutions

    s=r_R(epsilon,t), r_R(0,t)=R,
    F(epsilon,r_R(epsilon,t),t)=0.                              (4.3)

For specificity, one can use the same small s disk at every t:
partial_s F stays close to the fixed nonzero number kappa_R/R,
and F(epsilon,R,t) is uniformly small. The usual contraction
proof of the implicit theorem is uniform on a complex neighborhood
of the compact t interval. The local branches coincide by unique
small-root selection. The real-coefficient conjugation identity
gives real r_R for real epsilon,t. This is a single analytic
function through both endpoints of [-1,1], not unrelated patches.

The surfaces

    Gamma_R(epsilon)={r_R(epsilon,theta_z)theta:theta in S2}       (4.4)

are real analytic embedded spheres. The scalar theta_z is a
global real analytic coordinate function on S2, even where the
usual azimuthal coordinate degenerates. Since r_R>0, the radial
map is an injective immersion and its inverse on its image is
x->x/|x|. Shrinking epsilon_0 gives

    r_a>0, r_b-r_a>(b-a)/2

uniformly on the whole sphere. The enclosed domains are bounded
open star-shaped balls with one-sided smooth boundaries. Their
exteriors are connected: each exterior point can move radially
outward to a common sufficiently large sphere.

By (4.3), the amplitude A_epsilon vanishes at EVERY point of each
surface. Therefore U_epsilon vanishes on both entire boundaries,
including their poles. At a pole x=y=0, no inference was obtained
by dividing U by x+i y; the amplitude itself satisfies the analytic
zero equation with its nonvanishing radial derivative. The total
field can have a critical zero there without making the constructed
surface singular. This is exactly why amplitude, rather than the
total complex field, is used in (4.2).

The field is nontrivial for all sufficiently small signed epsilon.
For example at one fixed point between the base spheres with y=z=0
and j_1(r)!=0, U_epsilon remains nonzero by continuity. Its real
and imaginary parts are xA_epsilon and yA_epsilon. Axisymmetry and
a real point with nonzero A show that they are linearly independent
as real functions: varying azimuth would otherwise force both
constant coefficients in a linear relation to be zero.

Thus (4.4) are two exact zero boundary components for a genuine
local eigenfield at eigenvalue one. After any analytic radial
pullback of the annulus, joint local analyticity also gives
analytic dependence in every fixed C^m norm on its closure.

The first velocities can be written explicitly:

    partial_epsilon r_R(0,t)
       =- I_1(R sqrt(1-t^2)) cos(sqrt(2)Rt)
                                      /[kappa_R sqrt(1-t^2)].   (4.5)

At t=plus or minus1 use the analytic limit
-R cos(sqrt(2)R)/(2kappa_R). These velocities are nonzero zonal
functions: at t=0 they equal -I_1(R)/kappa_R. They are different
from the retained canonical plane-tangent velocities, whose
nontrivial azimuthal orders are plus/minus1. More fundamentally,
the first Eulerian field is V_1, not W_p-U_0. No canonical seed
matching is being asserted.

## 5. A positive lower bound and actual finite-distance blowup

The exact integral identity

    I_1(t)= (t/pi)int_(-1)^1 exp(tu)sqrt(1-u^2)du                 (5.1)

follows by expanding the exponential. Odd moments vanish, and

    int_(-1)^1 u^(2m)sqrt(1-u^2)du
                   =pi(2m)!/[2*4^m m!(m+1)!].

The moment follows by the substitution u=sin v and the elementary
even-power integration recurrence; its m=0 value is pi/2. The
series obtained from (5.1) is exactly (1.2). In particular (5.1)
is positive for real t>0. For t>=1, restrict its integration to
1-1/t<=u<=1-1/(2t). On this interval exp(tu)>=exp(t-1),
sqrt(1-u^2)>=1/sqrt(2t), and its length is 1/(2t). Hence

    I_1(t)>=exp(t-1)/[2pi sqrt(2t)], t>=1.                      (5.2)

There is no need to assume a Bessel asymptotic without a remainder.
The same integral gives the elementary upper bound
|I_1(t)/t|<=exp(|t|)/2, with its value at zero interpreted by
continuity. The power series also shows I_1(t) is increasing for t>=0.

Fix 0<epsilon<epsilon_0 and L=-log epsilon>b+2. Along the positive
x axis, z=y=0 and rho=x=s>0, so the actual cylinder field is

    U_epsilon(s,0,0)=j_1(s)+sum_(n>=1)exp(-nL)I_1(ns), s<L.      (5.3)

At s=L, (5.2) bounds its n-th positive summand below by
exp(-1)/(2pi sqrt(2nL)) for all sufficiently large n. That
positive series diverges. Monotone convergence in s therefore
already proves U_epsilon(s,0,0)->+infinity as s increases to L,
because the fixed j_1 term stays bounded.

There is also a useful explicit local bound. Put h=L-s and assume
0<h<=min(L/2,1/4). For integers ceil(1/h)<=n<=floor(2/h),
ns>=1, exp(-nh)>=exp(-2), and there are at least 1/(2h)
such integers. Formula (5.2) gives

    sum_n exp(-nL)I_1(ns)
          >= exp(-3)/[8pi sqrt(L)] h^(-1/2).                   (5.4)

Indeed ns<=nL, n<=2/h and the preceding count produce exactly
the displayed lower constant. Thus the failure is an actual
unbounded field approaching a finite real point (L,0,0), not
merely a failed choice of a complex series representation.

If a globally smooth Helmholtz function v agreed with U_epsilon
on the annulus, it would agree throughout B_L by analytic unique
continuation. The field U_epsilon is smooth and Helmholtz in B_L
by Section 3, and that ball is connected. Then (5.4) would force
v to be unbounded while approaching the point (L,0,0), contradicting
continuity of v there. Thus no globally entire real-space extension
exists. In particular no entire holomorphic extension on C3 exists.

## 6. No alternate entire-incident plus outgoing split

This point cannot be inferred from divergence of one field series
alone; we give the exact range argument.

For each fixed small real parameter, U_epsilon is regular on a
ball containing the annulus. Projecting on real orthonormal
spherical harmonics gives on that ball

    U_epsilon(r,theta)=sum_lm alpha_lm j_l(r)Y_lm(theta),          (6.1)

with no irregular y_l term. Equivalently, for any centered sphere
S_c in that ball,

    int_(S_c) [U_epsilon partial_nu(j_lY_lm)
                         -j_lY_lm partial_nu U_epsilon]dS=0,   (6.2)

by Green's identity on B_c, since both fields are regular inside.
The outward-from-ball orientation is used. The outgoing extraction
coefficient is i times (6.2), so all d_lm are exactly zero. The
same reasoning applies to every globally entire coefficient V_n,
giving beta_(n,lm)=d_(n,lm)=0, including n=0.

Suppose nevertheless that v is globally entire and s is outgoing
on the connected exterior of the inner radial ball D_a(epsilon),
with v+s=U_epsilon on the annulus. Choose epsilon_0 small enough
that max_theta r_a<c<min_theta r_b for one fixed c. On the exterior
of the inner enclosing round sphere the outgoing expansion of s
has radial modes d_lm h_l, whereas v has only j_l modes. Matching
in a spherical subannulus around c and using h_l=j_l+i y_l
forces i d_lm=0 in every mode, because (6.1) has no y_l terms.
Completeness gives s=0 outside that round sphere. Unique continuation
in the connected exterior gives s=0 everywhere it is defined.

Hence v=U_epsilon on the annulus, which Section 5 excludes for
positive epsilon. This proves the claimed nonexistence of any
alternate global entire-incident plus outgoing representation.
It is not an assertion that one has chosen a poor splitting.

One can equivalently glue U_epsilon-v, regular in B_L, to s in
the exterior, obtaining a globally regular outgoing solution.
Its spherical radial modes are simultaneously j_l and h_l, so
all vanish. This gives the same conclusion without assigning
singularities to an arbitrary outgoing series.

The argument covers the physically relevant exterior of the inner
radial obstacle, hence rules out a common physical total field for
the two zero boundaries with any globally entire illumination at
these positive parameter values. It does not assert uniqueness for
arbitrary obstacles or for the original fixed plane.

## 7. Exact compact-dependent parameter radii

For real x,y,z, formula (1.1) gives

    |V_n(x,y,z)|<=I_1(n rho)<=I_1(nR), (x,y,z) in closed B_R.

Equality is attained at (R,0,0). Consequently

    ||V_n||_(C^0(closed B_R))=I_1(nR).                           (7.1)

The lower bound (5.2) and the upper bound following it imply

    lim_n I_1(nR)^(1/n)=e^R, R>0.                               (7.2)

For higher real spatial derivatives, differentiate (2.1).
A derivative of total order at most m introduces at most
(sqrt(2)n)^m in the integrand. Its real exponential is at most
exp(n rho)<=exp(nR); the differentiated cosine is bounded by
the corresponding lambda_n power. Thus

    ||V_n||_(C^m(closed B_R))<=C_m(1+n)^m exp(nR).                (7.3)

The norm includes the zeroth derivative, so (7.1),(7.2) and
(7.3) prove exactly (1.4), for any standard sum/max C^m norm.
The Cauchy-Hadamard root test in this Banach space gives radius
e^(-R). No asymptotic in a growing truncation or unbounded
derivative order is being exchanged with a limit.

Every fixed jet is nevertheless an entire Helmholtz wave of
finite exponential type. All orders are simultaneously realized
by the same analytic LOCAL field and by its two exact analytic
zero surfaces. What fails is a common parameter disk for their
global entire realization: inf_(R>0)e^(-R)=0. At any nonzero
complex epsilon, choose R>-log|epsilon|; then even the terms
epsilon^n V_n fail to tend to zero in C^0(closed B_R).
Thus the displayed Taylor series cannot converge in the
globally entire/local-C-infinity topology at that parameter.
For positive epsilon Section 5 proves the stronger fact that
no alternative entire extension of the local sum exists.

This example does not contradict a theorem with an additional
uniform bound on all coefficient norms. It proves that exact
two-zero-boundary constraints, analytic local parameter dependence,
and individual entire Eulerian jets do not imply that bound.

## 8. Minimal comparison and precise limits

Only the clearly related retained FC4 construction was compared:
c009/flat_correction_review/PROOF.md, Section 7. It uses the finite
entire Herglotz field Psi[j_1(r)+3e theta_z j_2(r)] and the same
scalar radial implicit-function mechanism. Both whole boundaries
are zero there, and its scattered fields are exactly zero.

The present example uses an infinite sequence of explicitly entire
Helmholtz jets. Its local sum and exact analytic radial zero surfaces
exist, but for every sufficiently small positive epsilon the field
has a real finite-distance blowup and admits no global entire-plus-
outgoing split. Thus it tests a condition not refuted by the finite
FC4 example: adding exact local zero boundaries does not repair the
loss of a common global radius. No claim of historical novelty is
made beyond this precise comparison set.

The proof uses none of the canonical v_n, its fixed five-dimensional
high-order shape gauge, or its plane-minus-base first tangent.
The explicit first tangent (4.5) is different. Therefore the example
does not decide the actual canonical C_n(T), nor invalidate a special
estimate that could hold for that family. It is also not a physical
pair for the original coefficient-one plane: at positive parameter
it has no globally entire illumination at all. At the base the
illumination is U_0, not that plane.

No numerical experiment, arithmetic replay, new native run, recursive
worker, Git operation, B/Goal edit, installation or publication was
used. All infinite-series statements above have explicit compact
majorants or positive lower bounds.


# Fresh complete verification boundary

Independently verify the COMPLETE five-item statement and all eight proof sections. This is the explicit auxiliary I_1(n*rho)cos(sqrt(1+n^2)z) family, not the canonical W_p-U_0 tangent and not the original physical plane-wave problem. Check the entire meaning of every quotient and complex null-cylinder/axis, exact Helmholtz integral representation, one local analytic parameter disk with all fixed derivatives, uniform real analytic radial implicit functions through BOTH poles and whole two boundaries, nontriviality and real-component independence, explicit finite-distance real blowup including the stated lower constant, exact compact Cm(B_R) coefficient root/radius e^-R, and the complete no-alternative entire-incident+outgoing argument from vanishing Cauchy-extracted d. Individual finite jets being entire must not be confused with the local sum being globally entire. No assertion about every negative/complex nonzero parameter is made. Ordinary analytic IFT and Helmholtz uniqueness are stated dependencies; the Bessel identities/lower estimates are proved directly from complete series/integrals. No numerical evidence or previous verdict is a premise. All roles gpt-6-astra / ultra. Return actual full result and all errors/gaps; do not promote this exact auxiliary countertest to an original fixed-plane physical counterexample.


Use AGENTS.md to verify the above proof for the statement.