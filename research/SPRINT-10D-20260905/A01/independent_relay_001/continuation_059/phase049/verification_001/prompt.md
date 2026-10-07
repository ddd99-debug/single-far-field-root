Run_id: 20260918T033352Z_2817cfe8f1ea. Statement: # Exact original-plane complex-growth and source-support test (phase049)

Fix k>0 and d in S2. For a bounded smooth sound-soft obstacle D with connected exterior, let U_D(x)=exp(ik x dot d)+s_D(x), with U_D=0 on the whole boundary and s_D outgoing. Normalize the far field by s_D(r theta)=exp(ikr) A_D(theta,d)/r+O(r^-2). No extra incident direction or frequency is measured below.

**A. Actual ball field and characteristic complex continuation.** For every a>0, the original-admissible ball D=B_a(0) has

 A_D(z,d)=f_a(z dot d),
 f_a(w)=(i/k) sum_(l=0)^infinity (2l+1) j_l(ka)/h_l^(1)(ka) P_l(w).

Here z is on the complex unit quadric z dot z=1, and f_a is entire. This is the complete actual coefficient-one-plane scattering field, not a finite multipole surrogate. The actual signed surface source is retained, and its density is not identically zero on any open boundary patch. Every sufficiently high spherical degree of f_a is nonzero.

**B. Exact growth and failure of a proposed physical support indicator.** For any real e perpendicular to d with |e|=1, put z_t=t d+i sqrt(t^2-1)e, t>=1. Then

 lim_(t->infinity) log|f_a(t)|/sqrt(t)=sqrt(2) k a,
 lim_(t->infinity) log|f_a(t)|/(k t)=0.

The entire function f_a has order 1/2 and type sqrt(2)ka, where its order/type are defined using M(R)=max_(|w|<=R)|f_a(w)|. Consequently the proposed universal identity limsup log|A_D(z_t,d)|/(k t)=h_D(e) is false even for one actual original-plane ball: its support function is a, while the displayed limit is zero.

For B_a(c), the same incident plane has A_(B_a(c))(z,d)=exp(ik c dot(d-z)) f_a(z dot d). Therefore

 lim log|A_(B_a(c))(z_t,d)|/(k t)=c dot e,
 lim [log|A_(B_a(c))(z_t,d)|-k sqrt(t^2-1)c dot e]/sqrt(t)=sqrt(2)ka.

Thus the subleading scale distinguishes radii in this ball class; the leading support indicator misses the radius. No theorem about recovery of arbitrary obstacles or convex hulls from this subleading scale is claimed.

**C. Explicit all-mode bound and reproducible full-tail computation.** When k=a=1,c=0, for every t>=1,

 (1/12) cosh(sqrt(2(t-1))) <= -Re f_1(t) <= |f_1(t)|
 <= 2[cosh(sqrt(2t+1))+sqrt(2t+1)sinh(sqrt(2t+1))].

The complete certificate appended to the proof encloses the actual full complex values at t=2,8,32,128,512 by rational arithmetic, outward decimal rounding and an explicit bound on every omitted mode. The printed scaled logarithms are diagnostics only, not a proof of the limit. The source, output and all-mode inequalities are included in the proof.

**D. Downstream physical support test.** The actual scattered field of B_a(0) continues as an outgoing homogeneous field on R3 minus {0}. For every epsilon>0 its SAME far field can be represented by a smooth active volume source supported in 0<|x|<epsilon. It cannot be represented by a finite-order distribution supported just at 0. None of those active-source representations makes a smaller obstacle: the continued TOTAL original-plane field has a nonzero whole trace on every concentric sphere of radius b>0, b!=a. No conclusion is asserted about an arbitrary nonconcentric whole zero wall. The sources just described are auxiliary representations, not counterpairs or replacements of the actual normal source in A.

**Scope.** These statements test and refute a proposed global lower-bound step using an actual admissible obstacle and its original unit-plane field. They do not construct a second obstacle with the same data, prove full-class uniqueness, delete the normal source, characterize all possible growth functions, or import any enclosure theorem from a different dimension/boundary condition. The original terminal alternative remains unresolved.
. Proof:
# Complete proof of S(A)-(D)

This is a standalone scoped original-plane test. No earlier verdict, summary, unpublished parent or numerical truncation is a premise. The original general inverse problem is not asserted solved. Write x0=ka>0 in formulas involving Bessel functions (the subscript avoids confusing this scalar with a spatial point). The symbol i denotes sqrt(-1), and dot products on C3 are bilinear.

## 1. Radial functions, their exact series and fixed-argument estimates

Let P_l be the Legendre polynomial defined by Rodrigues' formula P_l(w)=(2^l l!)^-1 (d/dw)^l (w^2-1)^l. Its generating function is (1-2wz+z^2)^-1/2, as follows by binomial expansion. The radial equation after separation of Delta+k^2 is

 t^2 v''+2t v'+[t^2-l(l+1)]v=0.

Its regular solution normalized at zero is

 j_l(t)=t^l/(2l+1)!! sum_(m>=0) (-1)^m t^(2m)/[2^m m! product_(r=1)^m(2l+2r+1)].                 (1)

Substitution proves the coefficient recurrence and convergence of this series, which also fixes its normalization. Set y_0(t)=-cos(t)/t, y_1(t)=-cos(t)/t^2-sin(t)/t and use y_(l+1)=(2l+1)y_l/t-y_(l-1). The same recurrence holds for j_l, starting j_0=sin(t)/t and j_1=sin(t)/t^2-cos(t)/t. These facts follow either from (1) or by differentiating the displayed starting functions and substituting. Set h_l=j_l+i y_l.

Their Wronskian is j_l y_l'-j_l' y_l=1/t^2. The radial equation makes t^2 times this Wronskian constant; the leading terms at zero give constant 1. Hence h_l(t) is nonzero for real t>0. The recurrence gives the finite exact expression

 h_l(t)=(-i)^(l+1) exp(it)/t sum_(m=0)^l [(l+m)!/(m!(l-m)!)] [i/(2t)]^m.                      (2)

It follows by induction from h_0=-i exp(it)/t, h_1=-exp(it)(t+i)/t^2. In particular its outgoing normalization is h_l(t)=(-i)^(l+1)exp(it)/t+O(t^-2) for fixed l.

For every fixed t>0 as l->infinity,

 j_l(t)=t^l/(2l+1)!! [1+O_t(1/l)],
 y_l(t)=-(2l-1)!!/t^(l+1) [1+O_t(1/l)].                (3)

Here and below (-1)!!=1. A proof retaining the full infinite series is useful. In (1), the sum of the absolute values of all terms after 1 is at most exp(t^2/[2(2l+3)])-1. For the second estimate the singular Frobenius series, verified in the same radial equation and by its leading coefficient, is

 y_l(t)=-(2l-1)!! t^(-l-1) sum_(m>=0) (-1)^m(t^2/4)^m/[m! (1/2-l)_m].                       (4)

The rising product (1/2-l)_m has no zero factor. For 1<=m<=floor(l/2), its absolute value is at least (l/2)^m, so these terms after 1 have sum O_t(1/l). For all m, each half-integer factor has absolute value at least 1/2, so the remaining tail is at most sum_(m>floor(l/2))(t^2/2)^m/m!=o_t(1/l). This proves (3), including the eventual signs j_l>0,y_l<0. Series (4) gives y_0=-cos(t)/t and the displayed y_1, and obeys the recurrence, so no extra independent solution is being selected. These estimates hold uniformly on any fixed compact positive t interval; derivatives follow by the radial recurrence or by differentiating the series.

## 2. The actual original-plane exterior solution

The coefficient-one expansion is

 exp(ikr mu)=sum_(l>=0)(2l+1)i^l j_l(kr)P_l(mu), mu=theta dot d.                            (5)

For completeness, orthogonality of the P_l follows by integration by parts in Rodrigues' formula, with integral P_l^2=2/(2l+1). Integrating exp(it mu)P_l(mu) over [-1,1] l times by parts and expanding the remaining exponential gives 2 i^l j_l(t). This proves the coefficients in (5). The factorial bound in (1), together with |P_l(mu)|<=1 on [-1,1] (also from the integral formula below), makes the series and each finite derivative uniformly convergent on bounded real x sets. Completeness of polynomials, or uniform convergence followed by the calculated coefficients, gives (5) as an identity.

Define, for r>=a,

 U(r,theta)=exp(ikr mu)-sum_(l>=0)(2l+1)i^l [j_l(x0)/h_l(x0)] h_l(kr)P_l(mu).                (6)

The second term s is outgoing and U is zero on the WHOLE sphere r=a. Here is a uniform convergence/radiation justification rather than an interchange of unrelated fixed-l asymptotics. By (3), for all sufficiently large l,

 |j_l(x0)/h_l(x0)| <= C_(x0) x0^(2l+1)/[(2l+1)!!(2l-1)!!].                              (7)

For r>=a, the positive coefficients in the absolute value bound for (2) are largest at r=a. The m=l term there is (2l-1)!!/x0^l. If m=l-p, the ratio to that term is

 [2^p x0^p/p!] product_(j=0)^(p-1) (l-j)/(2l-j) <= (2x0)^p/p!.

Therefore |r exp(-ikr)h_l(kr)| <= k^-1 (2l-1)!! x0^-l exp(2x0), uniformly r>=a. Combining with (7) gives an absolutely summable bound C (2l+1)x0^(l+1)/(2l+1)!! for r s's terms. The finite number of low modes cause no issue. Differentiating (2) for r>=a introduces only polynomial factors in l and fixed powers of 1/a; angular derivatives also introduce polynomial factors on the real sphere. The factorial majorant still sums. This proves local smoothness through the boundary from the exterior, the PDE term by term, the outgoing condition, and dominated convergence for the far field. It also justifies the entire-boundary cancellation using (5).

Uniqueness of this exterior Dirichlet solution can be checked directly. An outgoing difference with zero trace has a spherical-harmonic expansion with radial h_l(kr); this follows by expanding its smooth Cauchy data on any enclosing sphere and solving each radial ODE, where the radiation condition removes the incoming solution. The imaginary part of Green's identity between r=a and r=R has zero inner term and, as R->infinity, gives k times the squared L2 far-field norm equal to zero. Orthogonality and the outgoing asymptotic in (2) force every harmonic coefficient to vanish, so the difference is zero. Thus (6) is the actual scattering solution for the stipulated unit plane, not just a field having a selected residual.

Taking its far field gives exactly

 f_a(w)=sum_(l>=0) a_l P_l(w),
 a_l=(i/k)(2l+1)j_l(x0)/h_l(x0),                       (8)

since -i^l(-i)^(l+1)=i. This sign and the incident coefficient one are retained throughout.

For complex w one has the polynomial identity

 P_l(w)=(1/pi) integral_0^pi [w+sqrt(w^2-1)cos phi]^l dphi.                              (9)

It follows by binomial expansion and integral cos^(2m) phi=pi (2m)!/(4^m(m!)^2); comparing the generating function above identifies the polynomial. Odd cosine powers integrate to zero, so the branch of the square root has no effect. Consequently

 |P_l(w)| <= [|w|+sqrt(|w|^2+1)]^l <=(2|w|+1)^l.       (10)

The coefficient bounds proved next show local uniform convergence of (8) on the whole complex w plane. It is therefore entire and gives the continuation on z dot z=1. Alternatively the actual compact boundary integral is holomorphic in z; agreement on the real observation sphere and analytic charts of the complex quadric identify the continuation. Locally the real sphere is a maximal totally real set in that quadric, and its power-series uniqueness follows by successively applying the one-variable identity theorem in two real coordinate directions.

## 3. Two-sided full-mode coefficient bounds

For real positive x0,

 Re a_l=(2l+1)j_l(x0)y_l(x0)/[k(j_l(x0)^2+y_l(x0)^2)],
 Im a_l=(2l+1)j_l(x0)^2/[k(j_l(x0)^2+y_l(x0)^2)].       (11)

Put b_l=x0^(2l)/[(2l-1)!!]^2. By (3), j_l/(-y_l)->0 and

 -Re a_l = a b_l[1+O_(x0)(1/l)],
 |a_l| = a b_l[1+O_(x0)(1/l)].                        (12)

Indeed the leading ratio is j_l/(-y_l)=x0^(2l+1)/[(2l+1)!!(2l-1)!!](1+O(1/l)), and (2l+1) cancels the extra factor in (2l+1)!!. Thus there exist L,c,C>0 depending only on x0,k such that for every l>=L,

 c b_l <= -Re a_l <= |a_l| <= C b_l.                  (13)

Every such mode is nonzero. The same upper bound, with enlarged C, holds for all l. This is not a finite cutoff assumption: all omitted modes have a common sign in their real part and a factorial envelope.

Use binom(2l,l)>=4^l/(2l+1), since it is the largest of the 2l+1 binomial coefficients whose sum is 4^l. It follows that

 1/[(2l-1)!!]^2=4^l/[(2l)! binom(2l,l)] <= (2l+1)/(2l)!.                               (14)

Equations (10),(13),(14) imply, for R>=0 and y=x0 sqrt(2R+1),

 max_(|w|<=R)|f_a(w)| <= C sum_(l>=0)(2l+1)y^(2l)/(2l)!
 = C[cosh y+y sinh y] <= C(1+y)exp(y).                (15)

This proves the required entire convergence and the upper type bound sqrt(2)x0.

For t>=1, Rodrigues expanded about 1 gives

 P_l(t)=sum_(m=0)^l binom(l,m)binom(l+m,m)((t-1)/2)^m
 >= binom(2l,l)((t-1)/2)^l.                          (16)

All terms are nonnegative. This formula follows by differentiating (t-1)^l(t+1)^l in Rodrigues using Leibniz's rule and then expanding t+1=2+(t-1). Multiplication by b_l reduces its last term EXACTLY to

 b_l binom(2l,l)((t-1)/2)^l = [2 x0^2(t-1)]^l/(2l)!. (17)

Hence (13) gives

 -Re f_a(t) >= c cosh(x0 sqrt(2(t-1))) - polynomial(t),                                 (18)

where the polynomial accounts for the finitely many l<L terms with their actual signs and for deleting the first L terms of cosh. For all sufficiently large t this is positive and at least (c/4) exp(x0 sqrt(2(t-1))). Combining (15) and (18) proves

 lim log|f_a(t)|/sqrt(t)=sqrt(2)x0.                    (19)

The same lower bound is available for M(t), while (15) bounds M(t), so lim log M(R)/sqrt(R)=sqrt(2)x0. In particular log log M(R)/log R tends to 1/2, and the type at that order is sqrt(2)x0. This proves all order/type and zero-linear-indicator assertions for a centered ball. No logarithm at a zero causes difficulty because (18) excludes zeros along the ray for sufficiently large t.

## 4. Original source, translations and the failed geometric inference

The normal n points from the solid ball into its exterior. Extend U by zero in the ball, writing U_ext. For a compactly supported smooth test psi, integration by parts in the fluid gives

 <(Delta+k^2)U_ext,psi>=integral_(|y|=a) psi(y) partial_n U(y)dS_y.                       (20)

The Dirichlet term is zero, but the actual normal source is not. With Phi_k(x)=exp(ik|x|)/(4pi|x|), for which (Delta+k^2)Phi_k=-delta_0, Green's representation yields

 s(x)=-integral_(|y|=a) Phi_k(x-y) partial_n U(y)dS_y,
 A_D(z,d)=-(1/(4pi)) integral_(|y|=a) exp(-ik z dot y) partial_n U(y)dS_y.                (21)

For an explicit way to avoid any bounded-side pole convention, let T be the right side of (20). The distribution U_ext-p+Phi_k*T solves the homogeneous Helmholtz equation in all of R3 and is outgoing outside a ball. Interior elliptic regularity makes it an entire smooth Helmholtz field. Expand in regular spherical harmonics about the origin: each nonzero regular radial j_l has an incoming as well as an outgoing component, so the radiation condition forces every coefficient to vanish. Hence U_ext=p-Phi_k*T, proving (21) and giving the interior single layer -p as well. The far-field expansion of Phi gives the second identity for real z and then for complex z by analyticity. Its density is smooth and not zero on any open sphere patch: if both U and its normal derivative vanished on a patch, zero extension across it would solve the homogeneous Helmholtz equation distributionally near that patch by (20), hence be analytic and zero there; continuation in the connected exterior would force U=0, contradicting U=p+O(1/r). Analyticity here follows, for example, from the harmonic lift U(x)exp(ks) in one extra real coordinate and its local Poisson formula.

The absolute-value upper bound from (21) is C exp(k a sqrt(t^2-1)), since Im z_t=sqrt(t^2-1)e. It is valid but not sharp. Equations (18)-(19) show that the ACTUAL signed/complex normal load cancels the linear exponential scale, despite its nonvanishing on every open boundary patch. This is the exact false line in the proposed support-function argument. It is not source deletion, a finite multipole model, a lack of radiation, or a nonphysical chosen density.

For a ball centered at c, the physical total field is exp(ik c dot d) U_0(x-c). Its incoming part is still exactly exp(ik x dot d). Since |r theta-c|=r-theta dot c+O(1/r), its real far field is exp(ik c dot(d-theta))f_a(theta dot d). Holomorphic continuation gives the same formula for z. Taking absolute values on z_t gives the exact factor exp(k sqrt(t^2-1)c dot e), proving both limits in B. Its actual support function in direction e is c dot e+a, so the missing radius is explicit.

The subleading coefficient does recover a within the ball class, by (19). It does not give the whole trace of U on any unknown competitor, nor an assertion that every field with this growth came from a ball. Equal original far fields already give equal exterior fields on the unbounded common exterior; these asymptotics add no proof of equality through solids or of uniqueness of a whole zero wall. Thus the proposed convex-hull route fails at its lower indicator bound, and the repaired secondary scale is not silently promoted to full-class injectivity.

## 5. Unit-radius all-mode constants and the exact arithmetic enclosure

Take k=a=x0=1. Series (1) is alternating with strictly decreasing positive term sizes. Thus for every l>=0,

 (5/6)/(2l+1)!! < j_l(1) <=1/(2l+1)!!.                (22)

The first omitted relative term is 1/[2(2l+3)]<=1/6. Put Y_l=-y_l(1)/(2l-1)!!. Then Y_0=cos1, Y_1=cos1+sin1, and

 Y_(l+1)=Y_l-Y_(l-1)/[(2l+1)(2l-1)] (l>=1).          (23)

Alternating sine/cosine series give 5/6<sin1<1 and 1/2<cos1<1. In particular 0<Y_0<Y_1<2. By induction Y_l is positive and decreasing for l>=1, and

 Y_l >= Y_1[1-sum_(j=1)^(l-1)1/((2j-1)(2j+1))]
 =Y_1[1/2+1/(2(2l-1))] >1/2 (l>=1).                 (24)

For the induction, use the upper bound Y_(j-1)<=Y_1 in the telescoped recurrence; positivity obtained from that lower bound then justifies the next decreasing step. Thus 1/2<Y_l<2 for all l, also including l=0.

If r_l=j_l(1)/(-y_l(1)), (22)-(24) imply

 5/[12(2l+1)((2l-1)!!)^2] <=r_l<=2/[(2l+1)((2l-1)!!)^2]<=2.

Since -Re a_l=(2l+1)r_l/(1+r_l^2) and |a_l|<=(2l+1)r_l, we obtain the all-mode bound

 1/[12((2l-1)!!)^2] <= -Re a_l <= |a_l| <=2/[((2l-1)!!)^2].                            (25)

Using (16)-(17) for every l, without deleting low modes, gives the lower bound in C. Using (14)-(15) with C=2 gives its upper bound.

Here is the rigorous omitted-tail rule used by the appended standard-library program. For real integer t>=1, set X=2t+1 and T_l=(2l+1)X^l/(2l)!. Equations (10),(14),(25) give |a_l P_l(t)|<=2T_l. For l>=N+1,

 T_(l+1)/T_l=X(2l+3)/[(2l+2)(2l+1)^2]
 <=3X/[2(2N+3)^2]=rho_N.

If rho_N<1, the complete omitted complex tail is bounded by 2T_(N+1)/(1-rho_N). This is what the output reports. All real parts a_l are negative and imaginary parts are positive, while P_l(t)>0; therefore partial sums are also lower bounds for -Re f_1 and Im f_1.

The script encloses sin1 and cos1 between consecutive alternating partial sums using Fractions. It propagates -y_l(1) by its exact linear recurrence with interval endpoints in the correct directions. It encloses j_l(1) between consecutive partial sums of (1). Positivity is checked, and positive numerator/denominator interval bounds are used in (11). Legendre values at the integer t are exact rationals. The tail above completes every value to the full field. Decimal lower endpoints are rounded with ROUND_FLOOR, upper endpoints and tail with ROUND_CEILING. The logarithmic midpoint column is expressly diagnostic. It is not used in (19).

## 6. Executed downstream repair: smaller source support is not a second obstacle

The series for s in (6) converges with every derivative on any real compact subset of r>0, not just r>=a. To see this, use (2) for r>=r0>0 with its own positive argument kr0, and combine it with (7). The resulting high-mode majorant is a fixed polynomial in l times C_(r0) [k a^2/r0]^l/(2l+1)!!; it is summable for every fixed r0>0. Thus s extends homogeneously to the full punctured real space. No equality with a physical field inside its solid is being asserted: this is an explicitly constructed analytic continuation of the known spherical solution.

Choose a real C-infinity radial cutoff chi_epsilon that is zero for r<=epsilon/3 and one for r>=2epsilon/3. Define v_epsilon=chi_epsilon s on r>0 and zero near 0. This is smooth on all of R3, agrees with the actual outgoing scattered field outside B_epsilon, and

 f_epsilon=(Delta+k^2)v_epsilon=2 grad chi_epsilon dot grad s+(Delta chi_epsilon)s

is a smooth compact volume source in epsilon/3<r<2epsilon/3. It has exactly the original far field by equality of the fields outside that ball. With the sign convention for Phi, v_epsilon=-Phi*f_epsilon, as the difference is an entire outgoing homogeneous solution and is zero by the regular spherical expansion argument. All cutoff terms are retained. This construction is a source representation, not a Dirichlet scattering solution for B_epsilon.

A distribution supported at one point has finite order locally and is a finite linear combination of derivatives of delta. Here is the needed fact explicitly: continuity of a distribution on test functions supported in a fixed compact neighborhood bounds it by finitely many sup norms of derivatives, say through N. If a test function's derivatives through a sufficiently high finite Taylor order vanish at 0, multiply it by cutoffs supported in shrinking balls; the distribution has the same value because its support is {0}, while the finite derivative bound and Taylor remainder make this value tend to zero. Therefore it depends only on a finite jet at 0 and is a finite sum of derivatives of delta. The outgoing field of such a source is a finite linear combination of derivatives of Phi. Its far field is a polynomial in the observation direction times the constant spherical outgoing amplitude, hence has only finitely many spherical degrees. This contradicts A's nonzero coefficients for every sufficiently high degree. Thus no such point-supported distribution represents this far field. In particular a zero linear indicator on the complex characteristic quadric does not justify a full-C3 Paley-Wiener point-source conclusion.

Finally evaluate the complete continued total field on any sphere r=b>0. Its lth coefficient is

 (2l+1)i^l h_l(kb) [j_l(kb)/h_l(kb)-j_l(ka)/h_l(ka)].                                  (26)

For sufficiently large l both ratios are nonzero, and (3) gives

 [j_l(ka)/h_l(ka)]/[j_l(kb)/h_l(kb)]
 =(a/b)^(2l+1)[1+O_(ka,kb)(1/l)].                    (27)

If a!=b its modulus tends to zero or infinity, so the bracket in (26) cannot vanish for every high l. The entire real sphere trace is therefore nonzero. Orthogonality and uniform convergence of the series justify detecting this by any one nonzero coefficient. This test uses the actual TOTAL field, not merely its far field or a compact source moment. It shows exactly where replacing the obstacle by a smaller support fails in this actual example, without excluding nonconcentric competitors or a different general mechanism.

## 7. Dependencies, reproduction and scope

The carrying dependencies have been supplied in sections 1-6: radial ODE/series/recurrences, Rodrigues and its integral and expansion identities, whole-field convergence and exterior uniqueness, Green's signed source identity, elementary factorial bounds, the full-tail arithmetic rule, cutoff source construction and the finite-jet description of point-supported distributions. Standard integration by parts, power-series calculus and completeness of spherical harmonics are used in their usual Euclidean meanings. No theorem from a different incident field, dimension, boundary condition or variable frequency is applied.

The retrieved primary papers are contextual only. Guevara Vasquez--Mauck arXiv:1708.05764 Lemmas 1-2 concern Herglotz integrals/finite projections, not this inverse theorem. The selected sampling/enclosure literature likewise does not supply a full-class lower indicator bound. None is an omitted proof premise. Classical partial-wave and enclosure ideas are antecedents; no worldwide priority is asserted.

Reproduce the new certificate with the installed Python and growth_certificate.py in this phase. The exact source and actual output follow in this proof packet. No package installation, paid API, finite-domain collocation or model-only numerical claim is involved. The earlier v0 decimal display used nearest rounding and is preserved as an unsubmitted formatting/interval-presentation preflight; the submitted version rounds outward. No old certificate is replayed as new progress.

This proves exactly S(A)-(D). It refutes one proposed general support-indicator identity on an actual original-plane obstacle and executes its smaller-source repair test. It does not refute original uniqueness, construct an original pair, or establish a general replacement lower bound. The first remaining physical obligation is a new exact consequence of the two whole original zero walls that survives the demonstrated characteristic-quadric cancellations, or an exact admissible realization of both walls.


# Complete new certificate source

```python
"""Exact rational enclosure of the full unit-ball far field at complex angles.
Only standard library. Finite sums are completed by the proved all-mode tail.
The all-mode inequalities are proved in P.md, not inferred from this run.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import json,pathlib

def trig_interval(kind,n=50):
    # alternating series through m=n; true value between this and next sum
    s=sum((F((-1)**m,factorial(2*m+(kind=='sin'))) for m in range(n+1)),F(0))
    t=F((-1)**(n+1),factorial(2*(n+1)+(kind=='sin')))
    return min(s,s+t),max(s,s+t)
def dec(x,upper=False):
    with localcontext() as c:
        c.prec=35; c.rounding=ROUND_CEILING if upper else ROUND_FLOOR
        return str(Decimal(x.numerator)/Decimal(x.denominator))
def j_interval(l):
    odd=1
    for r in range(1,2*l+2,2): odd*=r
    term=F(1); s=term
    for m in range(1,61):
        term *= F(-1,2*m*(2*l+2*m+1)); s+=term
    nxt=term*F(-1,2*61*(2*l+2*61+1))
    return min(s,s+nxt)/odd,max(s,s+nxt)/odd
sinlo,sinhi=trig_interval('sin'); coslo,coshi=trig_interval('cos')
assert sinlo>F(5,6) and sinhi<1 and coslo>F(1,2) and coshi<1
records=[]
for t in [2,8,32,128,512]:
    N=3*isqrt(2*t+1)+35
    X=2*t+1
    Y=[(coslo,coshi),(coslo+sinlo,coshi+sinhi)] # -y_l(1)
    for l in range(1,N):
        Y.append(((2*l+1)*Y[-1][0]-Y[-2][1],(2*l+1)*Y[-1][1]-Y[-2][0]))
    P=[F(1),F(t)]
    for l in range(1,N): P.append(((2*l+1)*t*P[-1]-l*P[-2])/(l+1))
    rlo=rhi=ilo=ihi=F(0)
    for l in range(N+1):
        jl,jh=j_interval(l); yl,yh=Y[l]
        assert jl>0 and yl>0 and P[l]>0
        dlo=jl*jl+yl*yl; dhi=jh*jh+yh*yh
        rlo+=(2*l+1)*jl*yl/dhi*P[l]
        rhi+=(2*l+1)*jh*yh/dlo*P[l]
        ilo+=(2*l+1)*jl*jl/dhi*P[l]
        ihi+=(2*l+1)*jh*jh/dlo*P[l]
    rho=F(3*X,2*(2*N+3)**2)
    assert rho<1
    first=F((2*N+3)*X**(N+1),factorial(2*N+2))
    tail=2*first/(1-rho)
    rhi+=tail; ihi+=tail
    with localcontext() as c:
        c.prec=35
        mid=Decimal((rlo+rhi).numerator)/Decimal((rlo+rhi).denominator)/2
        scaled_log=str(mid.ln()/Decimal(t).sqrt())
    records.append({'t':t,'N':N,'minus_real_A_interval':[dec(rlo),dec(rhi,True)],'imag_A_interval':[dec(ilo),dec(ihi,True)],'absolute_complex_tail_bound':dec(tail,True),'scaled_log_minus_real_diagnostic':scaled_log})
out={'normalization':'k=a=1,c=0, incident exp(i x dot d), A=(i) sum (2l+1) j_l(1)/h_l(1) P_l(t)',
     'method':'exact Fraction arithmetic, alternating trigonometric/Bessel enclosures, full factorial tail',
     'limitations':'Decimal interval endpoints rounded outward; positive tail rounded upward. Scaled logs are diagnostic, not certificates. No obstacle pair or finite-mode replacement.',
     'trig_bounds':{'sin_lower_gt_5_over_6':True,'cos_lower_gt_half':True},'records':records}
p=pathlib.Path(__file__).resolve().parent
(p/'growth_certificate.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps(out,indent=2))

```

# Actual author certificate output (exit 0)

```json
{
  "normalization": "k=a=1,c=0, incident exp(i x dot d), A=(i) sum (2l+1) j_l(1)/h_l(1) P_l(t)",
  "method": "exact Fraction arithmetic, alternating trigonometric/Bessel enclosures, full factorial tail",
  "limitations": "Decimal interval endpoints rounded outward; positive tail rounded upward. Scaled logs are diagnostic, not certificates. No obstacle pair or finite-mode replacement.",
  "trig_bounds": {
    "sin_lower_gt_5_over_6": true,
    "cos_lower_gt_half": true
  },
  "records": [
    {
      "t": 2,
      "N": 41,
      "minus_real_A_interval": [
        "2.2452234265120201657025883126271640",
        "2.2452234265120201657025883126271641"
      ],
      "imag_A_interval": [
        "0.98835676199690150692849849397262393",
        "0.98835676199690150692849849397262394"
      ],
      "absolute_complex_tail_bound": "1.1674981207107803620080502124362470E-95",
      "scaled_log_minus_real_diagnostic": "0.57191152707988677763721102097023966"
    },
    {
      "t": 8,
      "N": 47,
      "minus_real_A_interval": [
        "20.184041874546093400773826314741816",
        "20.184041874546093400773826314741817"
      ],
      "imag_A_interval": [
        "1.9404691578052031360080030196197485",
        "1.9404691578052031360080030196197486"
      ],
      "absolute_complex_tail_bound": "2.2602574850676206799429797509492026E-89",
      "scaled_log_minus_real_diagnostic": "1.0623898560748177919466438342292457"
    },
    {
      "t": 32,
      "N": 59,
      "minus_real_A_interval": [
        "1296.2366019054637399342767476414711",
        "1296.2366019054637399342767476414712"
      ],
      "imag_A_interval": [
        "7.5057070540152812210728734135557182",
        "7.5057070540152812210728734135557183"
      ],
      "absolute_complex_tail_bound": "2.1683267255674614382877112346370981E-88",
      "scaled_log_minus_real_diagnostic": "1.2669975409197436095234012561353791"
    },
    {
      "t": 128,
      "N": 83,
      "minus_real_A_interval": [
        "4167930.0334181089257509257550781740",
        "4167930.0334181089257509257550781741"
      ],
      "imag_A_interval": [
        "66.118581858317000384545781863623254",
        "66.118581858317000384545781863623255"
      ],
      "absolute_complex_tail_bound": "3.6876905361472956659353033054630495E-98",
      "scaled_log_minus_real_diagnostic": "1.3472974027070198591766978072094922"
    },
    {
      "t": 512,
      "N": 131,
      "minus_real_A_interval": [
        "38260962962509.724234532435827000167",
        "38260962962509.724234532435827000168"
      ],
      "imag_A_interval": [
        "1584.8576969710605112300348378815927",
        "1584.8576969710605112300348378815928"
      ],
      "absolute_complex_tail_bound": "7.7574267387267918321143523921526707E-127",
      "scaled_log_minus_real_diagnostic": "1.3821927289067408779414607572802917"
    }
  ]
}
```


Use AGENTS.md to verify the above proof for the statement.