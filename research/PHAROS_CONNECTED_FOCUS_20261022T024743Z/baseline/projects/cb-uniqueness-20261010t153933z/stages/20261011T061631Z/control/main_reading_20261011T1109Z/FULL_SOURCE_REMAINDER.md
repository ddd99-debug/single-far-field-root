# Actual source remainders under regularized physical matching

AUTHOR DERIVATION — UNVERIFIED. max, controlled round10, same stage
20261011T061631Z. No fact_submit is allocated or made. This is one coherent
partial calculation, not a replacement or resubmission of accepted
9777c4cd61c4e2fd or ccec61f8b1a236b2. No original pair is constructed.
General N/X/CB/SC remain OPEN.

## 1. The actual objects and the question

Use the original strictly nested matching CB pair of facts
ccec61f8b1a236b2 and 9777c4cd61c4e2fd. Thus k>0 and d in S^2 were
fixed before the obstacles, p(x)=exp(ik d dot x) has coefficient one,
D_- is compactly contained in D_+, both original complete smooth
boundaries Gamma_-, Gamma_+ and both own exteriors are connected, and
the complete complex FF4 far fields agree. No wall, material, hidden
fluid, resonant mode or physical source is changed.

Write U=U_-, q=partial_nu- U, r=partial_nu+ U, where each normal points
out of its material. Put Omega=D_+ minus closure(D_-), L=Delta+k^2,
and use FF4: s(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^(-2)).
The actual outgoing inner-exterior
Dirichlet Green function obeys L_z G(z,x)=-delta_x, and
P(x,y)=partial_nu_y G(x,y). For real h in L2(Gamma_-), set

  v_h(x)=-int_Gamma- h(y) q(y) P(x,y) dS_y,
  w_h=Vh=v_h|Gamma+,
  Ah=Im(bar(r) w_h),                    B(h,g)=w_h+r g.       (1.1)

For smooth real speeds these are the actual shape fields and their
complete matching error. The L2 inner version is only the separated
kernel extension; it is not assigned an unproved inner H1 trace.
All spaces of complex target functions are real when a real transpose
is taken.

The accepted fact 9777 gives outer-wall analyticity and fixed complex
source neighborhoods, with ||w_h||_C0 <= C||h||_L2. In a real analytic
chart (s,t), factor the ACTUAL outer trace

  r=rho r0,      r0=a0+i b0,      gcd(a0,b0)=1,               (1.2)

where rho is a real analytic greatest common divisor with ALL its
prime multiplicities. We focus on any chart whose actual rho is
nonunit. Its existence is not asserted. For h in H=ker A, accepted
9777 gives a unique real analytic primitive trace c_h with
w_h=r0 c_h. The unresolved condition is rho | c_h, for every such
actual source (or for H0=closure_L2(H intersect C-infinity_R)).

The calculation below gives the complete source kernels, then shows
exactly what survives a quantitative, physical approximate matching.
The approximation controls the full far-field derivative error but
preserves every primitive remainder. This is an obstruction to using
weak matching estimates as a proof of the missing exact divisibility.
It does not show that an actual nonzero remainder occurs.

## 2. Full nested-contour kernels, including units

Choose a common real t direction in which a0 and rho are regular,
ignoring the regularity requirement for a unit. Such a direction
avoids the zeros of their two nonzero leading homogeneous polynomials.
Prepare

  a0=e0 P0,       rho=e_rho D,
  P0(s,t)=t^n+sum_(l<n) p_l(s)t^l,
  D(s,t)=t^m+sum_(l<m) d_l(s)t^l,       m>=1.                (2.1)

Here e0,e_rho are actual nonvanishing real analytic units. If a0 is a
unit take n=0 and P0=1. The coefficients of the distinguished
polynomials vanish at s=0. Put d_m=1. All representatives are restricted
to fixed complex neighborhoods supplied by 9777 before h is chosen.
Choose nested t radii R0>Rrho>r_eval and shrink the s disc so P0 has no
zero on |xi|=R0, D has no zero on |zeta|=Rrho, and the required units
are nonzero on the closed domains. The contours and their bounds are
fixed independently of h and y.

For a monic polynomial T use the fixed contour operators

  Q_T f(s,t)=(1/(2pi i))oint f(s,z)/[T(s,z)(z-t)] dz,
  R_T f(s,t)=(1/(2pi i))oint
       f(s,z)[T(s,z)-T(s,t)]/[T(s,z)(z-t)] dz.                (2.2)

Then f=T Q_T f+R_T f, with degree_t R_T f<degree T. For T=1 this
means Q_T=Id and R_T=0. These are the accepted analytic division
operators of 9777; the displays fix the version used on arbitrary
individual source kernels.

On REAL chart variables first define

  F_y(s,t)=Re[q(y)P(x(s,t),y)],
  J_y(s,t)=Im[q(y)P(x(s,t),y)],         y in complete Gamma_- . (2.3)

Only then holomorphically complexify F_y,J_y. No nonholomorphic real
part is taken at complex (s,t). Positive wall separation gives uniform
holomorphic bounds, including each fixed smooth y derivative. In
particular the smooth inner wall need not be analytic.

Define the real analytic kernel

  C_y=Q_P0(F_y/e0),           kappa_y=R_D C_y
       =sum_(j=0)^(m-1) K_j(s,y)t^j.                       (2.4)

For h in H the actual Re w_h is divisible by a0=e0 P0, so

  c_h=-int_Gamma- h C_y,       R_D c_h=sum_(j<m) kappa_(h,j)(s)t^j,
  kappa_(h,j)(s)=-int_Gamma- h(y)K_j(s,y)dS_y.              (2.5)

There is an explicit full double-contour formula. Set

  beta_j(s,zeta)=sum_(l=j+1)^m d_l(s) zeta^(l-1-j).

The polynomial identity
(D(s,zeta)-D(s,t))/(zeta-t)=sum_(j<m) beta_j(s,zeta)t^j
gives

  K_j(s,y)=(1/(2pi i)^2) oint_|zeta|=Rrho oint_|xi|=R0
       beta_j(s,zeta) F_y(s,xi)
       /[D(s,zeta) P0(s,xi) e0(s,xi) (xi-zeta)] dxi dzeta.   (2.6)

All q(y)P contributions occur inside F_y. None is freely prescribed or
removed. All multiplicities occur in D. The unit e_rho is absent only
from the ideal test: when the remainder is zero the actual quotient
by r is Q_D c_h/e_rho, not Q_D c_h.

The kernel K_j is real on real s, analytic in s and smooth on the
ENTIRE inner wall. Uniform contour bounds permit the full inner
integral and every fixed s or y derivative to pass through the contours.
Thus (2.5) is an identity of full analytic functions, not a sampled
moment condition.

The review packet uses instead Ctilde_y=e0^(-1) Q_P0 F_y. The exact
off-compatible difference is

  C_y-Ctilde_y
   =[e0^(-1)R_P0 F_y - R_P0(F_y/e0)]/P0.                   (2.7)

The numerator is divisible by P0 because it is the difference of the
two displayed division identities; the quotient is analytic. For an
actual h in H, BOTH remainders of the integrated Re w_h vanish, since
Re w_h=e0 P0 c_h. Therefore the integral of (2.7) against h vanishes
as an entire local analytic function. Consequently both conventions
give the same ACTUAL kappa_(h,j), even though their individual kernels
need not be equal. Multiplication by a unit has not been commuted
through a contour quotient on arbitrary source kernels.

## 3. Precisely which full source components ker A eliminates

This is useful for identifying the surviving term without assuming
that it can be independently chosen. Put

  E_y=R_P0(F_y/e0),          T_y=J_y-b0 C_y,
  S_y=(Q_D C_y)/e_rho.                                      (3.1)

Here E_y is a polynomial of degree<n (zero for n=0); T_y and S_y are
real analytic on real variables. Direct substitution gives the complete
complex kernel identity

  q(y)P(x(s,t),y)
     =r(s,t) S_y(s,t)
       +r0(s,t) sum_(j<m) K_j(s,y)t^j
       +e0(s,t) E_y(s,t)+i T_y(s,t).                        (3.2)

In particular, the primitive remainder is not being substituted for
the lower source terms. Those terms are exactly the last two terms of
(3.2), and they are kept until the phase equation is used.

Indeed, if psi_y=a0 J_y-b0 F_y, then

  psi_y=a0 T_y-b0 e0 E_y,
  Ah=-rho int_Gamma- h psi_y.                              (3.3)

For h in H let E_h=-int h E_y and T_h=-int h T_y. The nonzero analytic
rho cancels as a germ in (3.3), yielding P0 T_h=b0 E_h.
Since gcd(P0,b0)=1, divisibility in the real analytic ring makes P0
divide E_h. But E_h has degree<n; uniqueness of division forces
E_h=0 and then T_h=0. When n=0 the conclusion follows directly.
The zero germs are zero on the fixed connected smaller domains by
analytic identity.

Thus the exact remaining ACTUAL-source identity is

  w_h=r u_h+r0 kappa_h,
  u_h=-int_Gamma- h S_y,       kappa_h=sum_(j<m) kappa_(h,j)t^j,
  c_h=D Q_D c_h+kappa_h,          u_h=(Q_D c_h)/e_rho.        (3.4)

The phase equation eliminates E_h,T_h, not kappa_h. Equations
(2.6), (3.2) and (3.4) identify the precise surviving full source
kernel r0 sum_j K_j t^j. This observation does not assert independence
of kappa_h from h or from the other physical equations.

## 4. A quantitative actual-source matching estimate

For every real L2 h and epsilon>0 define the REAL outer speed

  g_epsilon(h)
      =-Re(bar(r)w_h)/(|r|^2+epsilon^2),\qquad
  E_epsilon(h)=B(h,g_epsilon(h)).                            (4.1)

It is real analytic on the complete outer wall for each fixed epsilon.
For smooth h it is an allowed smooth physical outer speed: a smooth
normal speed extends to a compactly supported ambient vector field.
No uniform size of the allowable deformation parameter is claimed.

Algebra without division by a possibly zero r gives, for all h,

  E_epsilon(h)
     =[epsilon^2 w_h+i r Ah]/(|r|^2+epsilon^2).              (4.2)

In particular, for h in H,

  E_epsilon=epsilon^2 w_h/(|r|^2+epsilon^2).                 (4.3)

There are an integer M>=1 and constants C,C_j depending only on the
fixed original pair, such that, for 0<epsilon<=1 and h in H,

  ||E_epsilon||_L2(Gamma+) <= C epsilon^(1/(2M)) ||h||_L2,
  ||g_epsilon||_L2(Gamma+) <=
          C epsilon^(-1+1/(2M)) ||h||_L2.                  (4.4)

For a general real h the same construction gives the precise estimate

  ||E_epsilon(h)||_L2 <= C epsilon^(1/(2M))||h||_L2
                           +(1/(2epsilon))||Ah||_L2.       (4.5)

These estimates are uniform on bounded sets of the actual source space,
not uniform over geometries. They make no smooth-kernel density
assumption.

For a fixed actual h, this particular g_epsilon is also the unique
real L2 minimizer of

  ||w_h+r g||_L2^2+epsilon^2||g||_L2^2.                    (4.5a)

Indeed the integrand's dependence on real g is
(|r|^2+epsilon^2)g^2+2g Re(bar(r)w_h)+|w_h|^2, a strictly
positive quadratic. For h in H its minimum is exactly
int epsilon^2 |w_h|^2/(|r|^2+epsilon^2), which the following
sublevel proof bounds by C epsilon^(1/M)||h||_L2^2.
Thus even this explicitly minimized quadratic matching cost tends
to zero while the entire remainder in Section5 is unchanged.

Here is a proof retaining arbitrary zero strata. The nonzero real
analytic germ a=Re r at each outer point has a preparation a=u P in
some real linear chart, where P is monic of finite degree N. Take a
finite cover of smaller real rectangles, with bounded surface
Jacobians and |u| bounded below. At a fixed real s, factor P(s,t)
over C, counting all N roots. If |P(s,t)|<=delta, at least one
factor |t-z_l(s)| is <=delta^(1/N). Its intersection with a real
t interval has length at most 2delta^(1/N). Hence the total length
is at most 2N delta^(1/N), including repeated and nonreal roots.
If N=0 the chart has no sufficiently small values of |a|.

Since |r|>=|a|, integration in s and the finite cover give

  area{x in Gamma+: |r(x)|<=tau} <= C tau^(1/M),             (4.6)

where M is at least 1 and at least every nonzero degree N in this
cover. Enlarge C to cover all tau>0. No regular real zero arc,
transversality, isolated-zero model or shell truncation is used.

Split Gamma+ into |r|<=epsilon and dyadic annuli
2^j epsilon<|r|<=2^(j+1)epsilon, j>=0. On the first set the square of
the multiplier in (4.3) is at most 1; on the j-th annulus it is at
most 2^(-4j). Use (4.6) and sum
sum_j 2^(j/M-4j)<infinity. With the accepted bound
||w_h||_C0<=C||h||_L2 this proves the first estimate of (4.4).
The absolute multiplier for g_epsilon is bounded by
|r|/(|r|^2+epsilon^2). Its square is <=epsilon^(-2) on the first
set and <=(2^j epsilon)^(-2) on the j-th annulus.
The series sum_j 2^(j/M-2j) converges; this proves the second bound.
Finally |r|/(|r|^2+epsilon^2)<=1/(2epsilon) in (4.2) proves (4.5).

The estimate also controls the COMPLETE complex derivative far field.
For smooth h let v^+_(g_epsilon) be the actual outer-obstacle shape
field with boundary value -g_epsilon r. The difference v_h-v^+_(g_epsilon)
is outgoing on the full original G_+ with complete Dirichlet value
E_epsilon. The outgoing Green representation of ccec, applied to this
fixed outer obstacle, gives

  F_(v_h)(theta)-F_(v^+_(g_epsilon))(theta)
       =int_Gamma+ E_epsilon(x) Pi_+(theta,x)dS_x,           (4.7)

where Pi_+ is the normal derivative at x of the FF4 far field of its
outgoing Dirichlet Green function. It and its fixed angular
derivatives are smooth on the compact source/angle product, by the
same separated outgoing construction used in ccec. Cauchy--Schwarz
therefore gives

  ||F_(v_h)-F_(v^+_(g_epsilon))||_C^j(S^2)
       <= C_j epsilon^(1/(2M)) ||h||_L2,       h in H smooth. (4.8)

No real-frequency layer inverse or material nonresonance is used.
These are mathematical derivative responses, not extra observed
incident data. Their convergence does not produce an equal-data path.

## 5. The entire analytic remainder survives this approximation

For an actual h in H, insert r=rho r0 and w_h=r0 c_h into (4.1).
Since c_h,rho are real on the real chart,

  g_epsilon=-rho |r0|^2 c_h/(rho^2 |r0|^2+epsilon^2),
  E_epsilon=r0 c_(h,epsilon),
  c_(h,epsilon)=c_h+rho g_epsilon
               =epsilon^2 c_h/(rho^2 |r0|^2+epsilon^2).     (5.1)

For every epsilon>0 these are analytic germs. Because rho=e_rho D,

  R_D c_(h,epsilon)=R_D c_h=kappa_h.                        (5.2)

Consequently every full analytic coefficient function is unchanged:

  [t^j]R_D c_(h,epsilon)(s,t)
       =-int_Gamma- h(y)K_j(s,y)dS_y,
                  j=0,...,m-1.                            (5.3)

This is the surviving term requested in the source question. It is
unchanged for ALL epsilon and ALL s in its analytic representative,
while (4.4) and (4.8) tend to zero. The inner source is the same h
throughout; none of its qP components has been replaced.

One must not apply a fixed contour estimate for the source family
Vh to E_epsilon. The latter includes the added outer control. Its
complexified denominator may have poles whose distance from the real
chart tends to zero with epsilon. Equality (5.2) follows from analytic
germ division and the exact identity c_(h,epsilon)-c_h=rho g_epsilon.
It does not assert a common holomorphic radius or a common holomorphic
norm for that family. Its remainder germ has the fixed analytic
continuation kappa_h; the dividend has not been assigned a fixed
complex neighborhood. This is the specific missing uniformity in a
tempting attempt to pass (4.4) through the remainder operator.

If some actual kappa_h is nonzero, accepted9777 part3 supplies a finite
real jet functional ell at a chart center, annihilating all jets of
r times a real smooth function, with ell(w_h)!=0. Represent it by a
complex tangential point distribution lambda:

  ell(w)=Re<bar(lambda),w>,       C_lambda=Re(r bar(lambda))=0.

The complete product equation C_lambda=0 is used; support at {r=0}
alone would not be enough for derivatives of delta distributions.
For this test,

  ell(E_epsilon)=ell(w_h)
     =-int_Gamma- h(y)K_lambda(y)dS_y !=0,                  (5.4)
  K_lambda=Re(q partial_nu- Z_lambda),
  Z_lambda(z)=<bar(lambda(x)),G(z,x)>.

If lambda has order at most N, continuity gives

  ||E_epsilon||_C^N >= |int h K_lambda|/C_lambda' >0         (5.5)

with a fixed positive seminorm constant C_lambda'. Thus the
distributional obstruction is not lost in an L2 limit. This is
conditional on a nonzero actual remainder; its occurrence is not
claimed or constructed.

## 6. What BOTH full transpose equations do and do not force

For every complex outer distribution lambda, with its separated
potential near the complete inner wall, ccec gives

  Re<bar(lambda),B(h,g)>
       =-int_Gamma- h K_lambda+<C_lambda,g>,                (6.1)
  K_lambda=Re(q partial_nu- Z_lambda),\qquad
  C_lambda=Re(r bar(lambda)).

All h,g in this formula are real smooth controls. Its L2 version
uses complex lambda in L2 and the exact bounded real Hilbert maps.

For an L2 lambda satisfying C_lambda=0, (4.4) and (6.1) already imply

  int_Gamma- h K_lambda=0 for EVERY h in H.                 (6.2)

To see this without any quotient domain assertion, put g=g_epsilon:
the left side of (6.1) is bounded by
||lambda||_L2 ||E_epsilon||_L2 and tends to zero. Alternatively,
on {r!=0}, w_h/r is real and Re(bar(lambda)w_h)=0 pointwise;
the zero set of r has measure zero by accepted9777.
Neither argument assumes lambda/(ir) belongs to L2.

Thus finite-energy outer tests satisfying the outer equation cannot
distinguish the phase-compatible actual traces from the smoothly
divisible ones. Requiring in addition K_lambda=0 is a genuine
restriction on lambda, but contributes no new pairing on these h.
This is a direct source/regularization calculation, not a claim
that the L2 and smooth transpose domains coincide.

For a general distribution the identical relation is instead

  Re<bar(lambda),E_epsilon>=-int h K_lambda
          when C_lambda=0.                                (6.3)

The limit in (4.4) is insufficient to pass to this pairing; (5.4)
gives the exact term it can retain. If BOTH C_lambda=0 and
K_lambda=0 hold, (6.3) is zero, as it must be. In a local
decomposition (3.4), this says

  Re<bar(lambda),r0 kappa_h>=0                              (6.4)

for tests supported in that chart. What is missing is that enough
of the divisor tests have source kernels annihilating H0 (or H).
Their outer product equation alone does not provide this.
Conversely, requiring K_lambda=0 on every real speed would be
stronger than the actual requirement K_lambda perpendicular to H0.
No quantifier is exchanged.

In particular the endpoint is still, for the actual (2.6),

  int_Gamma- h(y)K_j(s,y)dS_y=0
       for every smooth h in ker A, every j, and every s.   (6.5)

The same statement for H is stronger unless smooth-kernel density
is separately proved. We retain H0 and H as distinct closed spaces.
Equations (4.4), (4.8), and the full L2 transpose supply no limit
argument establishing (6.5), since (5.3) is unchanged in that limit.

There is also a precise conditional failure of a possible dual
density shortcut. If the actual h and detecting point distribution
lambda of (5.4) exist, no sequence of L2 multipliers lambda_n with
C_(lambda_n)=0 can converge to lambda as distributions: each
Re<bar(lambda_n),w_h> is zero by (6.2), whereas its required limit
is ell(w_h)!=0. This neither constructs such h nor disproves the
source-annihilation arrow; it explains why density of regular
outer tests cannot be silently used to delete derivative tests.

## 7. All rigid controls and BOTH complete Green pairings

For every constant real vector b, and every real skew matrix K with
Kd=0, accepted ccec gives actual matching controls

  h_b=b dot nu_-,        gamma_b=b dot nu_+,
  h_K=(Kx) dot nu_-,     gamma_K=(Kx) dot nu_+,
  Vh_X=-r gamma_X.                                         (7.1)

The outer normal and speeds are analytic by9777. Hence on every
actual factor chart

  c_(h_X)=-rho gamma_X,\qquad
  int_Gamma- h_X(y)K_j(s,y)dS_y=0                           (7.2)

as full analytic functions of s for ALL j. This checks translations
and axial rotations, including their behavior at all critical
points. They are not declared to generate ker A.
For these controls (4.1) reads
g_epsilon=gamma_X |r|^2/(|r|^2+epsilon^2), consistent with (5.2).

Retain the full shell space E_C={e in H0^1(Omega;C):Le=0}, with
q_e=partial_nu- e and r_e=partial_nu+ e. Accepted9777 gives
int_Gamma+ w_h r_e=-int_Gamma- h q q_e for EVERY actual h.
With E_epsilon=w_h+r g_epsilon this becomes

  int_Gamma+ g_epsilon r r_e
       =int_Gamma- h q q_e+int_Gamma+ E_epsilon r_e.         (7.3)

No shell mode is discarded. In particular the two physical choices
e=U and e=bar(U) give respectively

  int_Gamma+ g_epsilon r^2
       =int_Gamma- h q^2+int_Gamma+ E_epsilon r,             (7.4)
  int_Gamma+ g_epsilon |r|^2
       =int_Gamma- h |q|^2+int_Gamma+ E_epsilon bar(r).      (7.5)

For h in H both errors tend to zero at rate O(epsilon^(1/(2M))||h||).
The last error is real, in agreement with real speeds. Equations
(7.3)--(7.5) hold simultaneously with the invariant entire remainder
(5.3). Thus the two complete Green pairings can be recovered to
arbitrary accuracy, and indeed (7.3) for every shell mode can be,
without obtaining any decay of the exact divisor moments.
This is a concrete account of what their weights fail to control;
it is not a claim that the actual moments can be prescribed freely.
In particular the bounded boundary densities r g_epsilon converge
in L2 to -w_h, while the speeds themselves need not remain bounded.
The Green pairings and the exterior response (4.7) see these densities.
They do not supply a norm for division of the density by r.

## 8. Exact size of the loss on an actual regular real divisor branch

This subsection is conditional and supplements, not replaces, the
arbitrary-stratum statements above. Suppose an actual chart has

  rho(s,t)=e(s,t)t^m,\qquad r0(s,0)!=0,
  c_h(s,t)=t^ell beta(s,t),\qquad 0<=ell<m,                 (8.1)

on I x (-delta,delta), where I is a compact interval, the real
analytic e and beta(s,0) are nonzero, and h is an ACTUAL phase source.
If an actual remainder has this behavior, such an interval can be
chosen in that regular stratum. Neither its existence nor the
existence of a nonliftable actual h is asserted. Singular and
isolated real factors remain covered by Sections2--7.

Let J(s,t)>0 be the surface-area Jacobian and write
e_*=e(s,0), z_*=r0(s,0), beta_*=beta(s,0), J_*=J(s,0).
From the exact physical formulas (4.1), (5.1), the substitution
t=epsilon^(1/m)u gives

  epsilon^(-(2ell+1)/m) ||E_epsilon||_L2(chart)^2 -> A_E>0,
  epsilon^(-(2ell-2m+1)/m) ||g_epsilon||_L2(chart)^2 -> A_g>0, (8.2)

where

  A_E=int_I J_* |z_* beta_*|^2
       int_R u^(2ell)/(1+|e_* z_*|^2 u^(2m))^2 du ds,

  A_g=int_I J_* e_*^2 |z_*|^4 beta_*^2
       int_R u^(2m+2ell)/(1+|e_* z_*|^2 u^(2m))^2 du ds.     (8.3)

Both integrals converge. At infinity their powers are respectively
2ell-4m<=-2m-2 and 2ell-2m<=-2; near zero they have nonnegative
powers. The coefficients are uniformly bounded on a sufficiently
small compact rectangle and |e r0| is bounded below. After the
rescaling, these same integrable functions dominate the integrands;
dominated convergence proves (8.2). All displayed constants retain
the actual analytic units and surface measure.

Since 2ell-2m+1<0, the outer speed norm diverges while the error
norm goes to zero. More explicitly,

  ||E_epsilon|| ~ sqrt(A_E) epsilon^((2ell+1)/(2m)),
  ||g_epsilon|| ~ sqrt(A_g) epsilon^(-(2m-2ell-1)/(2m)).     (8.4)

Also, for every j<m, the t^j Taylor coefficient of
E_epsilon/r0 is the corresponding coefficient of c_h. In particular

  (1/ell!) partial_t^ell(E_epsilon/r0)(s,0)=beta(s,0).       (8.5)

The associated point tests are legitimate derivative distributions.
For fixed s=s0 let T_j f=(1/j!)partial_t^j f(s0,0) and set
bar(lambda_j)=(1/r0)T_j (multiplication of the distribution by the
smooth reciprocal). Then

  Re<bar(lambda_j),w>=T_j Re(w/r0),\qquad
  C_(lambda_j)=Re(r bar(lambda_j))=rho T_j=0, \quad j<m.

Their exact source kernels are

  K_(lambda_j)(y)=
       (1/j!)partial_t^j Re[q(y)P(x(s0,t),y)/r0(s0,t)]_(t=0). (8.6)

For phase-compatible sources these recover the coefficients of c_h.
They are alternative representatives of the same divisor tests; the
full general kernels remain (2.6). If a0 is a unit on this chart,
the difference between Re(w)/a0 and Re(w/r0) is
-b0(a0 Im w-b0 Re w)/(a0|r0|^2), so the two representatives agree
after the actual phase equation, not on arbitrary individual kernels.

This provides an explicit surviving derivative source moment with all
orders j<m retained. It does not permit replacing the original rho
by a chosen monomial globally.

## 9. Mixed radiation remains a stringent actual-source check

The preceding calculation must not be used to repeat the failed
claim that a nonzero proper-support probe is complex-orthogonal to
all real source controls. Here is the exact check, rederived using
only the two accepted facts rather than treating the unverified
round9 v2 as a predecessor.

For any complex distribution lambda on a proper closed subset of
Gamma+, let H_G(x,z)=Im G(x,z), c_k=k/(16pi^2), and

  R_lambda(z)=<lambda(x),H_G(z,x)>,\qquad
  I_h=int_S2 F_lambda(theta) bar(F_(v_h)(theta)) dS_theta.

Accepted9777 supplies the smooth-kernel identity
H_G(x,z)=c_k int Psi(theta,x)bar(Psi(theta,z))dS_theta,
strict positivity Q_rad(lambda)=c_k||F_lambda||^2 for nonzero
proper-support lambda, and Psi(-d,x)=U(x).
Substitute the COMPLETE source formula for F_(v_h) and differentiate
the smooth identity at the actual inner wall. The result is

  c_k I_h=-int_Gamma- h bar(q) partial_nu- bar(R_lambda).    (9.1)

If I_h vanished for every real smooth speed supported on ANY
nonempty inner patch, testing real and imaginary parts would make
bar(q)partial_nu bar(R_lambda)=0 there. The nonzero set of actual
q is dense by ccec. On a smaller patch, R_lambda therefore has
zero Dirichlet and normal traces. It is a smooth homogeneous
Helmholtz field on all G_- because the imaginary part of the Green
source is zero. Zero-Cauchy continuation in ccec makes it zero on
the connected G_-. But
Re<bar(lambda),R_lambda|Gamma+>=Q_rad(lambda)>0, a contradiction.
Thus (9.1) is a nonzero complex functional on every such REAL patch
control space. This says neither that both its real components are
nonzero nor that it is nonzero on the restricted space H.

For completeness the mixed Green identity, retaining the full outer
source and the incoming conjugate of v_h, is

  <bar(lambda),bar(w_h)>+int_Gamma- h bar(q)partial_nu Z_lambda
       =-2i c_k I_h.                                       (9.2)

The inner Wronskian is -h bar(q)partial_nu Z_lambda and the outer
outgoing/incoming Wronskian is -2ik/(16pi^2) times I_h.
Neither K_lambda=Re(q partial_nu Z_lambda)=0 nor
C_lambda=Re(r bar(lambda))=0 changes the bar(q) in (9.2) to q.
Both full equations must still be imposed, with their actual
conjugations. Their real mixed stress has no fixed sign.

Finally

  R_lambda=(Z_bar(lambda)-bar(Z_lambda))/(2i)

has incoming FF4 amplitude i bar(F_lambda)/2. Its zero inner trace
does not make it an outgoing h=0 response. Approximation (4.4)
starts with ACTUAL Vh; it does not insert R_lambda as such a trace.
Support positivity therefore supplies no new cancellation of (9.1),
no proof of (6.5), and no original-pair contradiction.

## 10. First unpaid arrow

The exact remaining operator is (2.6) evaluated on the actual
phase kernel, with all source components and multiplicities retained.
Section3 identifies the components that the phase constraint really
removes; (5.3) is what it leaves in the quantitative matching limit.
Sections6--9 verify that neither the full L2 transpose, the two
complete Green pairings, the rigid controls nor a wrongly outgoing
radiation-return field consumes that term.

A positive completion must prove (6.5) for H0, or supply a genuinely
stronger actual-source estimate that controls these analytic
remainders (not just an L2 boundary error or a far-field error).
There is no such estimate in the present derivation. No actual
nonzero remainder or joint-transpose multiplier has been produced;
automatic lifting remains unproved, not refuted.

Even that completion would concern tangent controls at a hypothetical
pair. The separate original-pair global consumer is assessed in
GLOBAL_CONSUMER.md. No path or isolated-pair exclusion is inferred.
