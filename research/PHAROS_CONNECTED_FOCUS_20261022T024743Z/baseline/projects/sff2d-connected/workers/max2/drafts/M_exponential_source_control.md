# Exponential source control and the original-cover escape remainder

Archival candidate. The coherent theorem was accepted on 2026-10-21 as fact
0e9e4b0317bb0e20. The submitted statement and proof are preserved separately in
M_exponential_statement.md and M_exponential_proof.md. Historical status language
below describes the original pre-verification round, not the current status.

Author candidate, max2, 2026-10-21. **Not verified; no fact_id.**

This is a conditional estimate for the actual M objects, not a proof of the
unconditional original-measure half-moment or of uniqueness. The new step is an
explicit entire-function harmonic majorant upgrading the historical A007 local
H2 bound to an exponential square-root moment. It descends to the same surface,
so the original-cover comparison retains an exact artificial-boundary remainder.
An entropy comparison gives another sufficient transfer condition, stated as
unpaid. A final conditional conclusion isolates a concrete joint-growth condition
that would pay the moment directly on the original cover.

## 1. Fixed objects and hypotheses

Fix k>0 and alpha real, and put

    lambda=(ik/2) exp(-i alpha), eta=(ik/2) exp(i alpha).

Let D be a bounded Jordan domain in C with a C-infinity embedded boundary Gamma,
let G=C\closure(D), and let G* be its complex conjugate. Choose a0 in D and
0<rho<dist(a0,Gamma). All source integrals use arclength ds on the COMPLETE Gamma.
Let q be the actual smooth inner normal density for the original coefficient-one
plane wave p(z,w)=exp(lambda z+eta w) in a hypothetical strictly nested admissible
equal-full-farfield pair. No source density is selected or changed in this result.

For a in Gamma define

    t_a=(z-a)(w-conjugate(a)),
    J(t)=sum_(j>=0) (-k^2 t/4)^j/(j!)^2,
    h_j=sum_(l=1)^j 1/l,
    E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
         -(1/(2pi))sum_(j>=1) (-1)^(j+1)h_j(k^2t/4)^j/(j!)^2,
    E^c(t)=E(t)-i J(t)/2.

Here gamma_E is Euler's constant. Let l_a(z) be the holomorphic logarithm of
(z-a)/(z-a0) on G normalized to zero at infinity, and let l_a*(w) be its conjugate
counterpart on G*. The single-Jordan topology gives zero winding of each ratio.

Let S be the SAME connected normalization selected by the physical outer-wall
germ, with holomorphic coordinates z:S->G, w:S->G* and the SAME canonical
holomorphic logarithm R. The precise source hypotheses used below are

    exp R=(z-a0)(w-conjugate(a0)),                          (1.1)
    p = integral_Gamma [E(t_a)-J(t_a)(R+l_a(z)+l_a*(w))/(4pi)]q(a) ds,
    p^(-1) = integral_Gamma [E^c(t_a)-J(t_a)(R+l_a(z)+l_a*(w))/(4pi)]conjugate(q(a)) ds.
                                                               (1.2)

These are both complete phase equations on the canonical lift. In particular
the R coefficient, the regular kernels and the global source logarithms are not
deleted. Define

    Q=1+R-2 log rho.

Equation (1.1) and the range of z,w imply Re Q>1 everywhere on S. All powers of Q
below use its principal logarithm on this right half-plane. This does not replace
R by a principal logarithm of the coordinate product.

Let pi:Delta->S be the original universal cover at its prescribed physical
basepoint. Write Z=z composed with pi, W=w composed with pi, and Rcal=R composed
with pi. Assume their already-paid finite angular endpoint map

    B_original(xi)=(Z_b(xi),W_b(xi),R_b(xi))

is defined for normalized angular measure m=dtheta/(2pi) almost every xi. Keep
mu=(B_original)_*m. Mixed_z consists of its arriving triples with first coordinate
on Gamma and second coordinate in G*, and Mixed_w is the reflected face.

For an auxiliary holomorphic parameter disk j:Delta->S, every coordinate and
logarithm is pulled back from this same S. Where a boundary measure nu_j is used,
it is the pushforward of m by that disk's finite angular endpoint map, retaining
the full triple and actual R. It is not identified with a restriction of mu.

The formulation with (1.1)-(1.2) as explicit hypotheses makes the estimate
self-contained without re-registering the historical construction of S.

## 2. Statements

There is A>=1, depending only on the fixed actual source, k, Gamma, a0 and rho,
with the following properties. For B>=1 set

    a_B=A sqrt(1+B), b_B=A(1+B),
    tau_B=1/[16(a_B+1)], epsilon_B=8 tau_B^2,
    c_B=tau_B/sqrt(2), c_eta=max(1,|eta|^(-1/2)),
    gamma_B=c_B/c_eta,
    C_tau(F)=cosh(tau sqrt(-iF))+cosh(tau sqrt(iF)).       (2.1)

Each cosh expression in (2.1) means its entire power series, so it needs no
square-root branch. Define the globally harmonic function on the SAME S

    H_B = exp(c_B) [4 Re C_(tau_B)(eta w)
              +18 exp(1+epsilon_B b_B) Re Q^(epsilon_B)]. (2.2)

It has the following conditional positivity and domination:

    H_B >= exp(gamma_B sqrt(1+|w|)) >0  on {|z|<=B}.     (2.3)

Positivity outside this region is not asserted. On every entire parameter disk
j with |z composed with j|<=B,

    sup_(0<r<1) integral exp(gamma_B sqrt(1+|w(j(r xi))|)) dm(xi)
        <= H_B(j(0)) <= M_B(j(0)),                      (2.4)

where an explicit positive upper bound is

    M_B(s)=exp(c_B)[8 exp(tau_B sqrt(|eta w(s)|))
          +18 exp(1+epsilon_B b_B)|Q(s)|^(epsilon_B)].   (2.5)

The corresponding boundary inequality holds for nu_j by Fatou. There are
reflected versions with z,w exchanged and eta replaced by lambda.

On the ORIGINAL cover, put z0=Z(0), w0=W(0), Q0=Q(pi(0)) and
v0=log(|z0-a0|/rho)>0. There are constants K_*,c_*>0 independent of B,T such that,
for B sufficiently large to contain z0 and satisfy B>|a0|+rho, and T>=0,

    mu{|W_b|>T} <= K_* exp[-c_* sqrt((1+T)/(1+B))]
                   + v0/log((B-|a0|)/rho).             (2.6)

This bound includes all finite arrival types. It improves the first term of
historical M010/C015 but retains the original-measure escape remainder. More
precisely, that last term can be replaced by the exact joint-exit quantity
defined in Section 5; no estimate sufficient to integrate it is claimed.

Here is a distinct sufficient comparison condition. Let disjoint measurable sets
E_j cover Mixed_z up to a mu-null set. For each j, choose a whole parameter disk
j into the same S with |z|<=B_j, its arrival probability nu_j, and suppose

    mu restricted to E_j << nu_j.

For m_j=mu(E_j)>0 let r_j be the density of the PROBABILITY
mu restricted to E_j divided by m_j relative to nu_j. Set

    D_j=integral r_j log r_j dnu_j in [0,infinity].

Then, in extended nonnegative integrals,

    integral_(Mixed_z) sqrt(1+|W_b|) dmu
       <= sum_j (m_j/gamma_(B_j))
                     [D_j+log M_(B_j)(j(0))].          (2.7)

Zero-mass pieces are omitted. Thus finiteness of the displayed sum is a precise
sufficient condition. The absolute continuity, same-triple identifications and
weighted entropy summability are EXTRA; they have not been derived for the
original pair. The reflected condition pays the other face. This condition
requires no power L^q(q>1) density norm on an individual patch.

Finally, the following is an explicit extra joint-growth condition, not an
established property of S:

    min(1+|z(s)|,1+|w(s)|)<=B0 for every s in S         (2.8)

for some finite B0. Under (2.8), there are c,C>0 for which

    sup_(0<r<1) integral exp[c sqrt(1+|Z(r xi)|+|W(r xi)|)] dm(xi)<=C.
                                                               (2.9)

Consequently both requested half-moments under the ORIGINAL mu are finite.
Condition (2.8) allows the bounded coordinate to vary with s; it rules out
simultaneously unbounded coordinate excursions. Its proof is not supplied by
the endpoint fact that one coordinate lies on the compact wall.

## 3. Uniform complete-source bound, including source-face approach

Choose A0>=1 exceeding |a0| and every |a| on Gamma, and set
T0=(|z|+A0)(|w|+A0). Direct positive-series estimates give

    |J(t_a)|<=exp(k sqrt(T0)),
    |E(t_a)|+|E^c(t_a)|<=C(1+T0)exp(k sqrt(T0)).       (3.1)

For the harmonic-number series, use h_j<=j+1. With x=k sqrt(|t|),
the sum of (j+1)(x/2)^(2j)/(j!)^2 is at most
(1+x^2/4)exp(x): the term with j is bounded after shifting the index, and
sum (x/2)^(2j)/(j!)^2<=exp(x) follows from the central binomial coefficient
bound. This proves (3.1) from the displayed definitions, without an asymptotic
formula or a sector restriction.

The normalized source logarithms satisfy

    sup_(z in G) integral_Gamma |l_a(z)| |q(a)| ds < infinity,
                                                               (3.2)

and the three reflected/conjugate versions. Here is the geometric reason for
the uniformity up to the source face. Outside a large circle, the normalized
logarithms are O(1/|z|), uniformly in a. On a bounded region their real parts are
log|z-a|-log|z-a0|. The second term is uniformly bounded since a0 has positive
distance from G. A finite smooth graph cover of Gamma gives

    length(Gamma intersect B(z,r))<=C r

for all sufficiently small r, uniformly in z. Integration of this estimate
against the logarithmic layer-cake variable bounds integral log^-(|z-a|) ds;
the positive part is bounded on the remaining compact set.

For the imaginary parts, the normalized branches are jointly continuous in
(a,z) off the boundary diagonal. One can construct them first at a common
large exterior point and continue in z; zero winding makes this continuation
independent of path. Dependence on a remains continuous, including a full
source turn, since a fixed exterior z has winding zero around Gamma. Near any
point of the boundary diagonal, a smooth graph/tubular chart places z-a in a
fixed sector of aperture less than 2pi: for a sufficiently short chart the
inward normal cone is excluded for exterior z. A local logarithm consequently
has bounded argument. On the connected near-diagonal exterior chart it differs
from the normalized branch by a fixed integer multiple of 2pi i. Finitely many
charts, with compact overlaps away from the diagonal, bound these integers.
This proves a uniform bound for the imaginary parts and hence (3.2).

Inserting (3.1)-(3.2) into both FULL equations (1.2) gives

    |p|+|p|^(-1) <= C(1+T0)(1+|R|) exp(k sqrt(T0)).    (3.3)

In particular

    |Re(lambda z+eta w)|
       <= k sqrt(T0)+C+log(1+T0)+log(1+|R|).          (3.4)

The same R occurs in both equations. Since Re Q>1,
1+|R|<=C_rho |Q|. On |z|<=B, T0<=C(1+B)(1+|eta w|).
Also log(1+T0)<=C sqrt(T0), and |Re(lambda z)|<=C B.
Thus a single source-dependent A>=1 can be chosen so that, with F=eta w,

    |Re F|<=a_B sqrt(1+|F|)+b_B+log|Q|.              (3.5)

All of (3.1)-(3.5) hold at interior points approaching the source face and for
arbitrarily large actual logarithmic sheets. No endpoint limit, fixed-sheet
truncation, source-cut reset or mixed-side zero identity has been used.

## 4. An entire harmonic majorant for the parabolic inequality

The analytic calculation is stated generally. Let F,Q be holomorphic on any
Riemann surface, Re Q>1, and on a specified region suppose

    |Re F|<=a sqrt(1+|F|)+b+ell, ell=log|Q|>=0,

where a,b>=0. Put tau=1/[16(a+1)], epsilon=8tau^2,
c=tau/sqrt(2), and H=Re C_tau(F). We claim

    exp(c sqrt(|F|))
        <=4H+18 exp(1+epsilon b) Re Q^epsilon.       (4.1)

Fix a point and set r=|F|, x=Re F, y=Im F. First suppose

    r>=tau^(-2), sqrt(r)>=8tau(b+ell).               (4.2)

Then

    |x|/r <=sqrt(2)a tau+1/8 <1/4.

Thus |y|>=r/2. Choose the sign of iF whose real part is |y|, and take its
square root u+iv with u>=0. The exact square-root identities give

    u=sqrt((r+|y|)/2)>=sqrt(r/2),
    |v|=|x|/(2u)<=|x|/sqrt(2r),
    tau |v|<=tau a+1/(8sqrt(2))<1/4.                (4.3)

The other term in C_tau is cos(tau(u+iv)), since cosh is even. Therefore

    H=cosh(tau u)cos(tau v)+cos(tau u)cosh(tau v)
      >=(1/2)cosh(tau u)-2
      >=(1/4)exp(c sqrt(r))-2.                     (4.4)

This proves exp(c sqrt(r))<=4H+8 in case (4.2).

If (4.2) fails, sqrt(r)<=tau^(-1)+8tau(b+ell). Hence

    exp(c sqrt(r))<=exp(1+epsilon b)exp(epsilon ell),
    |H|<=2 exp(tau sqrt(r))
          <=2 exp(1+epsilon b)exp(epsilon ell).

Writing C_b=exp(1+epsilon b), these inequalities give

    exp(c sqrt(r))<=4H+9 C_b exp(epsilon ell).       (4.5)

Inequality (4.5) also follows from (4.4) in its case because C_b>=e and ell>=0.
Finally epsilon<=1/32 and |arg Q|<pi/2, so

    |Q|^epsilon<=sec(pi epsilon/2) Re Q^epsilon
                 <=2 Re Q^epsilon.

This proves (4.1). The right side is globally harmonic, because C_tau is entire
and Q^epsilon is a globally defined holomorphic function. Multiplying by exp(c)
and using sqrt(1+r)<=1+sqrt(r) gives exactly (2.2)-(2.3), including positivity
on the specified region. No function in this construction depends on a local
choice of the arriving sheet.

Apply the harmonic mean identity to H_B composed with j on every finite-radius
circle. The pointwise majorization gives (2.4). Taking absolute values in its
explicit harmonic expression gives (2.5). Fatou gives its boundary version
where the full finite angular limits exist. This proves the exponential local
statement without first assuming any coordinate moment.

## 5. The comparison on the original cover and its exact remainder

Fix B containing z0, and a finite parameter radius r. Let Omega_(B,r) be the
component containing 0 of

    {|zeta|<r, |Z(zeta)|<B}.

Use regular B,r first. The level curves on a compact disk then form piecewise
smooth boundaries. Critical points of a nonconstant Z are isolated; critical
moduli form a countable set. Suitable radii transverse to a fixed regular level
can be used in a sequence tending to 1. Other cutoff choices follow by slightly
enlarging B. A constant Z needs no artificial-boundary term.

Let u_(r,T) be the Poisson extension in {|zeta|<r} of the indicator
1_{|W|>T} on its circle. It is harmonic and between zero and one. On the circle
portion of the boundary of Omega_(B,r), (2.3) dominates this indicator after
multiplication by exp(-gamma_B sqrt(1+T)). On the artificial portion |Z|=B,
H_B is nonnegative and the harmonic function

    v(zeta)=log(|Z(zeta)-a0|/rho)

satisfies

    v>=m_B:=log((B-|a0|)/rho)>0.

It is positive and harmonic throughout the original disk, since Z-a0 is
holomorphic and never zero. The maximum principle on Omega_(B,r) therefore gives

    integral 1_{|W(r xi)|>T} dm(xi)
       <=H_B(pi(0)) exp(-gamma_B sqrt(1+T))+v0/m_B. (5.1)

Indicator discontinuities can be handled by increasing continuous approximants
from below, supported where |W|>T. The inequalities survive the limit. This is
a comparison of the ORIGINAL Poisson extension u_(r,T); it does not delete the
original circle outside Omega_(B,r) or switch its angular probability.

For the exact remainder, denote harmonic measure of Omega_(B,r) from 0 by
omega_(B,r), and let A_(B,r) be its artificial boundary portion. Solving the
same comparison with the actual boundary values u_(r,T) on A_(B,r) gives

    integral 1_{|W(r xi)|>T} dm(xi)
       <=H_B(pi(0)) exp(-gamma_B sqrt(1+T))
          + E_(B,r)(T),                            (5.2)
    E_(B,r)(T)=integral_(A_(B,r)) u_(r,T) domega_(B,r).

Indeed the harmonic function with those data on A_(B,r) and zero on the circle
portion, added to the positive multiple of H_B, dominates u_(r,T) on the entire
boundary. The same harmonic comparison with v/m_B shows

    0<=E_(B,r)(T)<=v0/m_B.                         (5.3)

Along the regular sequence r increasing to 1, Fatou and the finite original
angular endpoints give the boundary version of (5.1). They also give (5.2) with
E_B(T)=liminf_(r->1)E_(B,r)(T). This is the remaining joint exit quantity: after
the coordinate-bounded region has been left, u_(r,T) retains the probability of
the ultimate |W|>T event. Replacing it by 1 is precisely the marginal escape
loss, not an identity about that event.

To make constants explicit, a_B=A sqrt(1+B), b_B=A(1+B) imply

    gamma_B>=c_*/sqrt(1+B),
    c_*=1/[16sqrt(2)c_eta(A+1)],
    epsilon_B b_B<=1/(32A)<=1/32,
    tau_B<=1/16, epsilon_B<=1/32.

Thus (2.5) at the original basepoint is bounded above, uniformly in B, by

    K_*=exp(1/(16sqrt(2)))
         [8 exp(sqrt(|eta w0|)/16)+18 exp(33/32)|Q0|^(1/32)].

This proves (2.6). With B fixed, an extra bound E_B(T)=O(T^(-beta)) for some
beta>1/2 would pay the half-moment by layer cake. No such bound is proved here.
Allowing B to depend on T and using only (5.3) still leaves the historical
logarithmic escape obstruction; it has not become a summable source tail.
Indeed, if B<=T, the second term in (2.6) is at least
v0/(log T+|log rho|). If B>T, its first term is at least K_*exp(-c_*).
For large T the infimum over this entire family of displayed upper bounds is
therefore bounded below by a positive constant times 1/log T. This concerns
the bounds, not a lower bound on the actual tail.

For the reflected assertion, use F=lambda z on {|w|<=B}, replace c_eta by
max(1,|lambda|^(-1/2)), and use
log(|W-conjugate(a0)|/rho) on the artificial |W|=B boundary. The two constants
coincide because |lambda|=|eta|. Equations (3.3)-(3.5) remain valid after this
exchange, so the explicit majorant calculation and finite-disk comparison
apply with precisely these replacements.

## 6. Entropy transfer on the identified actual arrival triples

For any probability nu, density r>=0 with integral r dnu=1, measurable X>=0,
gamma>0, and integral exp(gamma X)dnu<=M<infinity, the inequality

    gamma integral X r dnu <= integral r log r dnu+log M   (6.1)

holds in extended integrals. To prove it when the entropy is finite, first set
X_N=min(X,N), normalize exp(gamma X_N)dnu to a probability beta_N, and write
r/(exp(gamma X_N)/M_N) for the density of r dnu relative to beta_N.
The elementary inequality t log t>=t-1 gives nonnegativity of its entropy.
Expansion gives

    gamma integral X_N r dnu <= integral r log r dnu+log M_N.

Here r log r has bounded negative part, M_N<=M, and monotone convergence applies
to the left side. Infinite entropy makes (6.1) automatic. This proves (6.1)
without assuming the target integral finite in advance.

Apply (6.1) with nu=nu_j, r=r_j, gamma=gamma_(B_j), and
X=sqrt(1+|second endpoint coordinate|). The local exponential estimate (2.4)
and Fatou supply its premise. Multiplication by m_j and summation over the
DISJOINT original-measure sets E_j prove (2.7). Every mu on the left is the
original pushforward; no holomorphic mean is taken under a conditioned mu.

For an individual patch the entropy requirement is strictly weaker than any
L^q(q>1) density condition. For example, relative to Lebesgue probability on
(0,1), the density

    r(t)=3/[t(log(1/t))^4] for 0<t<exp(-1), and zero otherwise

has integral one and finite entropy: after s=log(1/t), its entropy integrand is
3[s-4log s+log 3]/s^4. But integral r^q diverges for every q>1, because the same
change of variables yields a positive multiple of
integral_1^infinity exp((q-1)s)s^(-4q) ds. This tests only the measure condition;
it is not asserted to be an actual source-arrival density.

Conversely, the historical C014 strip example does not automatically satisfy
this weaker condition. Its global density dy/[pi(1+y^2)] and the left strip
edge density dy/[2L cosh(pi y/L)] give ratio
2L cosh(pi y/L)/[pi(1+y^2)]. The logarithm grows like pi|y|/L, so its entropy
against the global density is infinite. Thus the new comparison keeps that
known transfer obstruction visible.

## 7. The conditional original-measure growth conclusion

Assume the extra condition (2.8). Put

    F=lambda z+eta w, M=max(1+|z|,1+|w|), m=min(1+|z|,1+|w|).

Since |lambda|=|eta|=k/2,

    |F| >=(k/2)(M-m), so M<=2|F|/k+B0.             (7.1)

Also T0<=C M m<=C_(B0)(1+|F|). Equation (3.4) therefore gives

    |Re F|<=a sqrt(1+|F|)+b+log|Q|

on the WHOLE original cover, for finite a,b depending on the fixed data and B0.
The harmonic majorant of Section 4 applies globally to this F and Q. Its
harmonic mean at the prescribed original basepoint is finite. Equation (7.1)
then converts its exponential square-root bound into (2.9), after decreasing
the positive exponent and enlarging the constant. Fatou gives the same bound
under the ORIGINAL endpoint probability mu. In particular the two desired
half-moments, even without restricting to Mixed, are finite.

The missing condition is an interior statement on S, not the already-paid
boundary assertion that at least one endpoint coordinate is on Gamma. A radial
path ending on Gamma can have arbitrarily large simultaneous interior
excursions. Nothing in this proof excludes them in the actual source system.

## 8. Sharpness of the local exponential scale and scope

The exponent 1/2 in the analytic parabolic estimate cannot be improved using
only that estimate. On Delta let

    L(zeta)=2+Log(2/(1-zeta)), F(zeta)=i L(zeta)^2, Q(zeta)=2.

The logarithm is the branch with Re Log(2/(1-zeta))>0 and imaginary part between
-pi/2 and pi/2. Thus |F|=|L|^2>4 and

    |Re F|=2|Re L Im L|<=pi |L|=pi sqrt(|F|).

This satisfies the WHOLE-disk analytic premise, including a coordinate avoiding
a fixed disk. As theta tends to zero along the boundary,
|L(exp(i theta))|=log(1/|theta|)+O(1). Therefore

    integral exp(c sqrt(|F_b|)) dm <infinity for 0<c<1,
    integral exp(c |F_b|^beta) dm =infinity for every c>0 and beta>1/2.

For the second assertion use theta=exp(-s); the divergent integral has an
exponent c s^(2beta)-s. This is only a countertest of a stronger analytic
inference. It is not an actual compact-source solution, not a common-zero
normalization and not a physical counterexample.

The result proves neither the entropy sum in (2.7), the joint-growth condition
(2.8), nor an integrable bound for E_B(T). It does not claim that any of them is
necessary for the target moment. Even a paid moment would leave C010's complete
mixed-source correlation and compensation terms unresolved.

## 9. Provenance, literature and intended verification

All historical paths below refer to supplied commit
54f7103bc5fbc3c21ac86265a8fd97f708f2b705 of the in-project repository.git, under
research/CB2D_UNIQUENESS/rounds/. Fully read: R002
results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md; R005
results/math/M_ATOMIC_COORDINATE_BALANCE_001.md,
results/lanes/A/ACTUAL_SOURCE_COLLAR_HARDY_007.md,
results/math/M_LOCAL_HARDY_GLOBAL_TRANSFER_010.md, and
results/lanes/C/HARDY_REFLECTION_TRANSFER_013.md,
EXPLICIT_HARDY_MEASURE_TRANSFER_TEST_014.md,
FINITE_DISK_COMPARISON_AND_ROUTE_DECISION_015.md,
FULL_JUMP_CYCLE_PERIOD_010.md.

Those sources already contain the global complete-source growth, local H2,
local L4/original L^(4/3) criterion and the logarithmic artificial-boundary loss.
These are historical baselines, not claimed novel here. The new calculation is
the entire cosh-square-root majorant, its exponential local bound, and the
resulting same-surface quantitative comparison and entropy interface.

For the entropy step, Matlas search returned Marc Arnaudon, Anton Thalmaier,
Feng-Yu Wang, *Gradient Estimate and Harnack Inequality on Non-Compact Riemannian
Manifolds*, arXiv:0801.4708v1 (2008), Lemma 2.4, equation (2.7). The paper's
finite-measure statement bounds integral psi f by integral f log(f/integral f)
plus (integral f)log integral exp(psi), for f>=0 integrable and psi f integrable.
Its proof normalizes f and applies Jensen. PDF page 5, lemma and complete proof
were read in downloads/0801.4708v1.txt. The arXiv version page lists only v1;
the targeted correction search found no correction relevant to this elementary
lemma. Section 6 above gives a complete proof with truncation, so no uninspected
manifold or diffusion result is imported. The complete citation should be
included in external_refs if the candidate is submitted.

No mathematical computation, physical source construction, new incidence,
changed geometry class, new covering measure or native verifier call was used.
TASK.md assigns the sole verification turn elsewhere. This candidate is ready
for main to assess for a later native verification turn; until accepted it is
awareness only and is not a premise for a separate proof.
