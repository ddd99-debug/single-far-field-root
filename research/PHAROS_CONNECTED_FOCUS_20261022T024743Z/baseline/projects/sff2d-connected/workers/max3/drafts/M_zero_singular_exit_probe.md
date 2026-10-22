# Conditional zero-singular probe: the original terminal sweep and the weighted flux

Author research, 2026-10-21. **UNVERIFIED. No fact_submit is authorized or used.**

**Completion update, 15:28:35 UTC:** a final indexed verification search
located accepted fact **45afb76ace565c1e**, and a fresh native fact_get
confirmed its complete statement and predecessors. Its actual-q,
physical-germ, selected-normalization and original-cover hypotheses
match the retained 0e9 interface. Thus it now supplies (ZS) in this
setting. The argument below was developed with (ZS) explicitly
conditional; the new limiting/energy statements remain unverified,
and the original half-moment remains unpaid. The earlier pending-status
language below records the state when this probe was formulated.

The requested original half-moment is not proved. The useful change is narrower:
under the explicit zero-singular hypothesis the previously stronger radial
Hardy/positive-Green-energy problem becomes equivalent to the original consumer.
The high-level flux can also be identified exactly with a weighted logarithmic
tail of the original terminal-event submeasure. Absolute continuity removes
the logarithmic limiting defect; it does not supply the rate required by that
weight. The complete source derivative system still has an unproved integrated
coercivity requirement.

This manuscript develops one diagnostic argument, including its internal
lemmas and stress tests. None of its new statements is a verified predecessor.
The sole native quantitative estimate used is fact **0e9e4b0317bb0e20**.
The coordinate logarithms are those of fact **e4c1af8963ee1d40**.
The unverified author candidate GM d6277d4be8b00da4 was neither used
nor re-proved; the later accepted statement 45afb76ace565c1e is used
only in the completion update to discharge the explicit premise.

## 1. Exact setting and historical interface

Keep every hypothesis and object in 0e9e4b0317bb0e20: the hypothetical
strictly nested admissible smooth Jordan equal-far-field pair; the original
fixed k>0 and d=(cos alpha,sin alpha); the coefficient-one incident plane;
the complete inner wall Gamma; its actual density q; the selected reduced
irreducible determinant component; its connected normalization S; canonical
R; physical basepoint s0; and the original pi:Delta->S with pi(0)=s0.
Write Z=z o pi, W=w o pi, calR=R o pi, and m=dtheta/(2pi).
The finite angular triple map is beta_0=(Z_b,W_b,R_b) and mu=(beta_0)_*m.
No new disk law is substituted for any part of mu.

The two coordinate logarithms have the original base normalization and satisfy

    exp Lz=(Z-a0)/rho,   exp Lw=(W-conj(a0))/rho,
    Lz+Lw=calR-2log rho,   Re Lj>0.

For this entire probe assume explicitly

    sigma_z^s=sigma_w^s=0.                                  (ZS)

Thus, with h_j=Re L_j,b, we have Re L_j=P[h_j], h_j>=0,
h_j in L1(m). At the start this was an additional premise, never a
consequence attributed to an unverified candidate. The completion update
identifies the fresh accepted fact that now supplies it.

The exact reviewed original endpoint geometry was fetched from the supplied
fixed-tree R003 angular/generic-source manuscripts, R005 frozen C-v2, and
the R005 R1 complete-chain audit. It says:

* Almost every endpoint is finite, belongs to cl(G) x cl(G*), and has at
  least one coordinate on its own source wall.
* Its R_b is the actual limiting sheet; both complete source equations
  pass to that sheet.
* Mixed_z means Z_b in Gamma and W_b in G*. Mixed_w is the reflected
  set. The remaining full-measure part consists of corners.
* The source-face marginal nu_z(E)=mu{Z_b in E}, E subset Gamma,
  is dominated by omega_G^{z0}(E); the reflected statement also holds.
  The exact stronger identity for each nonnegative continuous wall datum b
  and its bounded exterior harmonic extension u_b is

        integral u_b(Z_b) dm = u_b(z0).

  Domination follows by retaining only the source-face contribution.
* The original involution exchanges the two faces and preserves mu.
  Each face including corners has mass (1+mu(Corner))/2.

The source marginal controls only the source coordinate. It does not bound
W_b or R_b on a fiber over Z_b. The present proof of the terminal sweep
below needs only the native finite-endpoint hypothesis; the reviewed support
and marginal assertions are explicitly retained for interpretation and the
stress test, not silently promoted to new native facts.

R008 is retained at its reviewed scope: each fixed bound on both coordinates
gives a bound on R, with no stated growth rate. No global sheet bound or
proper coordinate projection is assumed.

## 2. Recovering an original terminal submeasure from the finite-radius objects

Fix one permissible B and the transverse increasing sequence r_n in the
native theorem. For r=r_n put D_r=r Delta, Omega_r equal to the component
of D_r intersect {|Z|<B} containing 0, A_r its artificial boundary, and
omega_r its harmonic measure from 0. Let P_r be the disk Poisson operator.
These are exactly the accepted objects. In particular

    E_{B,r}(T)=integral_{A_r} P_r[1_{|W(r xi)|>T}](a) d omega_r(a).

For a function f on the angular circle define a positive measure beta_r by

    integral f d beta_r
      = integral_{A_r} P_r[f](a) d omega_r(a).              (2.1)

Here P_r[f] has boundary values f(xi) at r xi. Harmonic representation in
Omega_r, applied to a nonnegative continuous f, gives

    integral f dm
      = integral f d beta_r
        + integral_{partial Omega_r \ A_r} f(a/r) d omega_r(a).

It follows that beta_r=b_r m for a measurable 0<=b_r<=1. This conclusion
uses the full radius-r circle. It does not identify an auxiliary local
parameter-disk measure with mu.

There is a unique b_B in L-infinity(m), 0<=b_B<=1, such that b_r converges
weak-star to b_B as r tends to one along the allowed exhaustion. To see
this without assuming convergence of the artificial-boundary measures,
take f>=0 continuous on the unit circle and u=P_Delta[f].
The number

    H_r(u)=integral_{A_r}u(a) d omega_r(a)

increases with r. Indeed its harmonic extension on Omega_r is u on A_r
and zero on the radius-r part. On an earlier domain the later extension
has the same artificial boundary data and nonnegative data on the earlier
circle. The maximum principle gives the comparison. Also H_r(u)<=u(0).
Since u(r xi) converges uniformly to f(xi),

    |integral f b_r dm-H_r(u)| <= ||f-u(r .)||_infinity.

Thus all continuous tests have a limit. Positivity and beta_r<=m give a
limiting measure beta_B=b_B m<=m. Approximation of any L1(m) test by
continuous tests, with the uniform bound b_r<=1, proves weak-star
convergence against every L1 test. The argument also shows independence
of the permitted exhaustion.

If m{|W_b|=T}=0, the finite-endpoint hypothesis gives

    1_{|W(r xi)|>T} -> 1_{|W_b|>T} in L1(m).

Consequently

    lim_r E_{B,r}(T)=integral 1_{|W_b|>T} b_B dm.            (2.2)

There are at most countably many excluded T. Therefore the accepted
liminf remainder E_B agrees almost everywhere in T with the tail on the
right of (2.2). This is sufficient for every layer-cake integral here;
no atom-free assertion about |W_b| was needed.

The corresponding measure on the SAME original triple space is

    mu_B^exit=(beta_0)_*(b_B m) <= mu.                      (2.3)

The actual R-coordinate is retained. This is an original terminal
submeasure after artificial exit, not an artificial exit-state measure
and not the law of a new cover.

The complement has the native exponential bound

    integral exp(gamma_B sqrt(1+|W_b|))(1-b_B) dm
       <= H_B(s0).                                       (2.4)

At finite r, the harmonic-measure identity above and the accepted
positive majorant H_B on Omega_r prove (2.4) with W(r xi), b_r.
For fixed K replace the exponential by its minimum with K. The
finite-endpoint convergence is then L1 and weak-star convergence of b_r
passes the integral to the limit. Increase K by monotone convergence.

Tonelli now gives, in the extended nonnegative sense,

    (1/2) integral_1^infinity E_B(T) dT/sqrt(T)
       = integral (sqrt(|W_b|)-1)_+ b_B dm.                (2.5)

Together with (2.4), this proves that the requested E_B integral is finite
if and only if the original W half-moment is finite. This identification
does not require (ZS). The native theorem already proves the sufficient
direction; (2.1)-(2.5) justify the reverse direction on the exact original
finite-radius objects.

## 3. What zero singular mass changes, and no more

Set X=W-conj(a0). From (ZS),

    log|X|=log rho+P[h_w].

If the endpoint half-moment is finite, Jensen's inequality gives at every
zeta in Delta

    |X(zeta)|^(1/2)
       =sqrt(rho) exp(P[h_w](zeta)/2)
       <= P[|X_b|^(1/2)](zeta).                           (3.1)

Thus its radial means are uniformly bounded by the endpoint integral.
Conversely Fatou proves the endpoint bound from bounded radial means.
Adding or subtracting the constant conj(a0) does not change finiteness
of the half-moments of W and X. This proves, under (ZS),

    original E_B integral finite
      <=> integral sqrt(1+|W_b|) dm finite
      <=> sup_r integral sqrt(1+|W(r xi)|) dm finite.       (3.2)

It is enough to assume sigma_w^s=0 for this orientation. The reflected
orientation uses sigma_z^s=0.

There is a useful smooth version of the exact Green energy. Define

    Phi(w)=(1+|w|^2)^(1/4),
    kappa(w)=(1+|w|^2/4)(1+|w|^2)^(-7/4).

Then Delta_zeta Phi(W)=kappa(W)|W'|^2. With logarithmic Green function
G_r(0,zeta)=log(r/|zeta|), Green's identity gives

    integral Phi(W(r xi)) dm
       = Phi(W(0))+(1/(2pi)) integral_{D_r}
                    G_r(0,zeta) kappa(W)|W'|^2 dA.        (3.3)

The identity follows by integration by parts after deleting a small circle
about the Green pole; the inner-circle contribution is Phi(W(0)).
The domain and Green kernel increase to Delta and G_Delta=log(1/|zeta|).
Since the integrand is nonnegative, monotone convergence applies.
Phi(w) is comparable to sqrt(1+|w|). Hence (3.2) is also equivalent to

    integral_Delta G_Delta kappa(W)|W'|^2 dA < infinity.   (3.4)

Put Omega_B equal to the component of {|Z|<B} containing zero, and extend
its Green function by zero off Omega_B. Define

    calG_B=G_Delta-1_{Omega_B}G_{Omega_B} >=0.

The local part

    integral_{Omega_B}G_{Omega_B} kappa(W)|W'|^2 dA

is finite already from 0e9. Apply (3.3) on Omega_r: the boundary integral
of Phi(W) is bounded by a fixed multiple of H_B(s0). Increasing-domain
Green exhaustion gives the assertion. As a result (3.4) is equivalent to

    integral_Delta calG_B kappa(W)|W'|^2 dA < infinity.    (3.5)

This is the precise change from max2's earlier obstruction. With a common
singular denominator, an endpoint moment could be finite while (3.4) or
(3.5) diverged. Under the explicit zero-singular premise that distinction
disappears. Neither the magnitude in (3.5) nor a source estimate for it
has thereby been obtained.

## 4. The high-level flux before and after the radius limit

Keep the finite-radius kernels

    calG_{B,r}(zeta)=integral_{A_r}G_r(a,zeta)d omega_r(a)
                   =G_r(0,zeta)-1_{Omega_r}G_{Omega_r}(0,zeta).

The identity follows by harmonic representation, subtracting the second
Green pole when zeta belongs to Omega_r. In particular 0<=calG_{B,r}<=G_r.

For regular positive levels t put

    F_{r;t}=(1/(4pi sqrt(t)))
                integral_{|W|=t in D_r} calG_{B,r}|W'| ds,
    J_r(t)=integral_{A_r} log^+(|W(a)|/t) d omega_r(a).

The distributional Laplacian of log^+(|W|/t) is its level measure
|W'| ds/t. Applying the finite-domain Green formula, first with smooth
radial approximations, gives the exact identity

    F_{r;t}=(sqrt(t)/2) [
        integral log^+(|W(r xi)|/t)b_r dm-J_r(t)].          (4.1)

This is the same high-level term, with the same sign and constants, as in
the capped formula of the prior source-return attempt.

The zero-singular premise is used at a specific limiting step. There is
a fixed C with

    0<=log^+(|W|/t)<=C+Re Lw

for t>=1. The functions Re Lw(r .)=P_r[h_w] converge in L1 and are
uniformly integrable. Angular endpoint convergence therefore gives
log^+(|W(r .)|/t)->log^+(|W_b|/t) in L1 for each fixed t.
Weak-star convergence of b_r now passes the first term of (4.1).

The second term has a limit J_B(t). For any nonnegative fixed continuous
datum on the artificial boundary, its harmonic extension with zero data
on the radius circle increases with r, by the same maximum-principle
argument used in section 2. This applies to log^+(|W|/t).
The native H_B bounds it uniformly, and also gives constants C_B,c_B>0
such that

    0<=J_B(t)<=C_B exp(-c_B sqrt(t)),  t>=1.               (4.2)

For example, bound log^+(x/t) by a constant times
exp(-gamma_B sqrt(t)/2) exp(gamma_B sqrt(1+x)).

It follows from (2.2), Tonelli, and (4.1) that, for almost every regular t,

    F_{B;t}:=lim_r F_{r;t}
       =(sqrt(t)/2) integral_t^infinity E_B(s) ds/s
          -(sqrt(t)/2)J_B(t).                             (4.3)

Every term is finite at a fixed t, since b_B<=1 and log(1+|W_b|) is
integrable. The order of operations was fixed t, then r->1.
There was no unproved interchange with t->infinity.

Formula (4.3) makes the remaining weighted defect explicit. The L1
endpoint logarithm ensures

    integral_t^infinity E_B(s) ds/s ->0,

but not its product with sqrt(t). That unweighted tail convergence was
already available; (ZS) removes the radius-limit defect, not the weight.
For a hypothetical tail C s^(-a),
the leading flux is C t^(1/2-a)/(2a). At a=1/2 it stays nonzero while
the half-moment diverges logarithmically. Even vanishing flux would not
suffice: the tail s^(-1/2)/log s has vanishing leading flux but divergent
integral E_B(s)ds/sqrt(s). These observations concern rate implications,
not realizations of the actual source.

For completeness, all finite cutoffs remain present in the identity

    (1/2) integral_L^M E_{B,r}(T)dT/sqrt(T)
      = I_{r;L,M}
        +(1/(8pi)) integral_{L<|W|<M}calG_{B,r}
                       |W|^(-3/2)|W'|^2 dA
        +F_{r;L}-F_{r;M},                                 (4.4)

where I_{r;L,M} is the artificial-boundary integral of
min((sqrt(|W|)-sqrt(L))_+,sqrt(M)-sqrt(L)).
Its uniform bound comes from H_B. The two level terms result from the
upward derivative jump at L and downward derivative jump at M.
Equation (4.3) does not authorize deleting F_{r;M} in (4.4) before limits.

## 5. The complete source still has to pay the energy

Use lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and exactly
J,E,E^c,H,H^c,V,V^c,l_a,l_a^* from 0e9. For a in the COMPLETE wall put

    t_a=(z-a)(w-conj(a)),
    L_a=R+l_a(z)+l_a^*(w),
    D_a=E'(t_a)-J'(t_a)L_a/(4pi),
    D_a^c=(E^c)'(t_a)-J'(t_a)L_a/(4pi).

The exact canonical identity is dL_a=dz/(z-a)+dw/(w-conj(a)).
Differentiating both source rows gives

    A_z=lambda p-integral[(w-conj(a))D_a
                              -J(t_a)/(4pi(z-a))]q ds,
    A_w=eta p-integral[(z-a)D_a
                              -J(t_a)/(4pi(w-conj(a)))]q ds,
    A_z^c=-lambda p^(-1)-integral[(w-conj(a))D_a^c
                              -J(t_a)/(4pi(z-a))]conj(q) ds,
    A_w^c=-eta p^(-1)-integral[(z-a)D_a^c
                              -J(t_a)/(4pi(w-conj(a)))]conj(q) ds.

Along the original disk

    A_z Z'+A_w W'=0,    A_z^c Z'+A_w^c W'=0.              (5.1)

In particular, with D_z=|A_z|^2+|A_z^c|^2 and
D_w=|A_w|^2+|A_w^c|^2,

    D_w|W'|^2=D_z|Z'|^2.                                 (5.2)

Where D_w>0, the exact integrand in (3.5) is

    calG_B kappa(W) (D_z/D_w)|Z'|^2.                      (5.3)

The expressions in the denominator include all of

    A_w=V_w-RH_w/(4pi)-H/[4pi(w-conj(a0))],
    A_w^c=V_w^c-RH_w^c/(4pi)-H^c/[4pi(w-conj(a0))].       (5.4)

At zeros of D_w use (5.2) and the unquotiented (3.5). Projection
ramification can have Z'=0 and W' nonzero; it is not evidence of energy
divergence. No uniform positive lower bound for D_w has been assumed.

The single closed source wall gives, for its unit tangent tau and full
kernel K_a=E(t_a)-J(t_a)L_a/(4pi),

    A_w=eta p-integral K_a(tau q)' ds
                   +integral tau^2 q (K_a)_z ds,

and the conjugate-density counterpart. All these are complete complex
integrals. Their cancellation is unchanged by (ZS). Zero singular mass
does not remove RH_w, control a reciprocal derivative, change the actual
q, or supply a sign for the retained integrals.

One concrete comparison budget illustrates the missing coercivity, rather
than disguising it as another entropy assumption. Put u_j=Re L_j. Since
Delta log(1+u_j)=-|L_j'|^2/(1+u_j)^2 and log(1+u_j)>=0,

    integral_Delta G_Delta |L_j'|^2/(1+u_j)^2 dA
       <=2pi log(1+u_j(0)).                               (5.5)

This finite budget does not even need (ZS). A genuine source differential
subordination of kappa(W)|W'|^2 to a fixed multiple of the sum of the two
densities in (5.5), possibly outside a set with independently bounded
energy, would pay (3.5) and hence the ORIGINAL E_B consumer.
On a regular portion it requires quantitative control of D_z/D_w, not
just upper source growth. At large |w| the own-coordinate term in (5.5)
has coefficient approximately |w|^(-2)/(log|w|)^2, whereas the target
coefficient is approximately |w|^(-3/2). The missing factor is of order
sqrt(|w|)(log|w|)^2. The other-coordinate derivative must supply that
gain or an integrated substitute. No such estimate follows from the
calculations above. A global pointwise version also encounters ordinary
projection ramification, so it is not proposed as a necessary condition.

This is the first unpaid complete-source step after the conditional
limiting repair. The native source upper estimates supply neither this
gain nor another bound for (5.3). This failure of the attempted proof is
not a theorem that the complete source system cannot supply one.

## 6. Why the Smirnov maximum-principle shortcut does not close

From (ZS), coordinate powers and E=exp(calR/2) have the expected outer
representations. But the accepted H_B contains the entire composition
C_tau(eta W), not just coordinate powers. Membership of W in N+ does
not imply the needed class for that composition or for the original
plane exponential.

An explicit scalar check is Y(zeta)=4/(1-zeta)^2. It is zero-free with
|Y|>1 in Delta; log Y=log4-2Log(1-zeta) has positive real part with
absolutely continuous Herglotz measure. Nevertheless the analytic
square root 2/(1-zeta) has real part 1+P(delta_1), so

    F(zeta)=exp(2/(1-zeta))

belongs to N but not N+: log|F| has the nonzero singular measure delta_1
and |F_b|=e almost everywhere. Exponentiating an outer coordinate root
has manufactured a new singular logarithmic loss. Also exp(Y) is not
even of bounded characteristic: on |theta|<=c(1-r), Re Y(re^{i theta})
is at least c'/(1-r)^2, so the mean of log^+|exp(Y)| grows like 1/(1-r).

These scalar examples do not satisfy the paired actual source equations.
They disprove the class-closure step itself. Applying a Smirnov maximum
principle to the native entire majorant needs a separate proof of its
hypotheses; using the desired sqrt-coordinate integrability to prove
those hypotheses would be circular.

The exact source-paper context was checked in Choa--Kim--Shapiro,
1998-09-03 author version, sections 2.3--2.6. Its composition result is
for precomposition by a holomorphic disk self-map, with an already given
N or N+ function on the target disk. It is not closure under arbitrary
entire postcomposition. No composition-operator compactness theorem is
being imported.

## 7. Zero-singular analytic stress test with the actual marginal formulation

This test strengthens the earlier finite-base analytic test by eliminating
the common singular mass altogether. It still fails actual source growth,
as checked explicitly below. It is not an actual-q counterexample.

Let h=(1+zeta)/(1-zeta), so Re h>0 and h_b=iy. Normalized angular measure
becomes dy/[pi(1+y^2)]. Fix c>=1 and define nonnegative L1 boundary data

    g_+(y)=c log(1+y^2) 1_{y>0},
    g_-(y)=c log(1+y^2) 1_{y<0}.

Let G_+,G_- be their disk holomorphic Herglotz transforms with imaginary
part zero at zeta=0. In the h-plane the positive-side transform is

    G_+(h)=(c/pi) integral_0^infinity log(1+t^2)
               [1/(h-it)-it/(1+t^2)]dt,

and G_- is its reflected transform. The integrals converge locally
normally. Their real parts are the corresponding Poisson integrals.
In particular

    G_++G_-=2c Log(1+h).

For a real alpha set

    Z=e^(i alpha) exp G_+,
    W=e^(-i alpha) exp G_-,
    R=2c Log(1+h).                                       (7.1)

Use the unit circle as the marked source wall and a0=0, 0<rho<1.
Both coordinates have modulus >1 in the interior. The coordinate
logarithms are G_++i alpha-log rho and G_--i alpha-log rho, so both
singular Herglotz measures are exactly zero. Also exp R=ZW,
Z(0)=e^(i alpha)2^c, W(0)=conj(Z(0)), and the model has the reflected
swap symmetry. It has finite full endpoint triples except on a null set.
At y>0, |Z_b|=(1+y^2)^c and |W_b|=1; at y<0 the roles are reversed.
Thus the two marked Mixed faces have mass 1/2 each.

The precise source-face marginal domination holds for these maps: for
any nonnegative continuous unit-circle datum b, its bounded harmonic
extension to the exterior composed with Z is bounded harmonic on Delta.
Its full angular mean is its value at Z(0), and removing the non-source
part yields exactly nu_z<=omega_G^{Z(0)}. The same proof applies to W.
No independent arbitrary boundary probability was inserted.

The finite-double-coordinate-base condition also holds, in a stronger
form than R008: if |Z|,|W|<=B then

    0<Re R<=2log B,    |Im R|<c pi,
    |R|<=2log B+c pi.                                    (7.2)

Nevertheless

    m{|W_b|>T}
      =(1/pi) integral_{sqrt(T^(1/c)-1)}^infinity
                         dy/(1+y^2)
      ~ (1/pi)T^(-1/(2c)).

Both original opposite-coordinate half-moments diverge for c>=1.

Here is the exact lost actual-source hypothesis, not merely a missing
label. On the side y>0 the small coordinate is W. If
phi_-(y)=Im G_-(iy), differentiating the convergent integral gives

    phi_-'(y)
      =(c/pi) integral_0^infinity log(1+t^2)/(y+t)^2 dt
      =c[1+(2/pi)y log y]/(1+y^2).

The second equality follows by integration by parts and decomposition
of 2t/[(1+t^2)(y+t)]. Hence the phase of the large coordinate,
alpha+2c arctan y-phi_-(y), has derivative

    c[1-(2/pi)y log y]/(1+y^2)

and decreases without bound, asymptotic to -(c/pi)(log y)^2 plus a
constant. For the fixed lambda=(ik/2)e^(-i alpha), there is a sequence
y_j->infinity on which lambda Z_b is positive real. Since |W_b|=1,

    |Re(lambda Z_b+eta W_b)| >= (k/2)|Z_b|-k/2.

The necessary complete-source estimate from 0e9 would bound this by

    k sqrt((|Z_b|+A0)(|W_b|+A0))
       +C+log(1+(|Z_b|+A0)(|W_b|+A0))+log(1+|R_b|),

which is O(|Z_b|^(1/2)+log|Z_b|). This is impossible for late j.
All functions extend to finite one-sided limits at each such iy_j, so
the strict violation also occurs at nearby interior points.

The test therefore retains zero singular mass, the original-disk kind
of finite endpoint support, exact bounded-harmonic marginal identities,
reflection, conjugate physical basepoint normalization, and finite-base
R control. It loses the actual complete source equations, even their
known global upper-growth consequence; it supplies no selected physical
determinant component and no closed physical outer oval. It cannot
refute the conditional actual-source moment claim.

## 8. Assessment and reading ledger

Two direct routes were tested, rather than declaring an outer
factorization to be a moment theorem.

1. Boundary-to-interior Smirnov maximum principle: blocked at the
   entire source compositions. The scalar example identifies the false
   closure inference. The missing function-class hypothesis would
   already require new quantitative source information.
2. Full two-row transport after artificial exit: the exact terminal
   sweep and fixed-level flux limits can be justified. Under (ZS),
   the positive source Green energy is now an equivalent consumer.
   Its bound, or a weighted differential subordination sufficient for
   that bound, remains unpaid.

The tail/flux identifications are author-level analytic improvements in
the formulation of the remaining obligation. They do not lower the
known source-coercivity difficulty by themselves. **No conditional
original-moment theorem has been proved.**

Worth continuing: **uncertain** for the full-source energy route; **no**
for automatic Smirnov postcomposition or another unweighted return
contraction. The next useful input must estimate (5.3), retaining (5.4),
or give a different actual-source bound on the original terminal tails.
There is no recommendation to spend a gate on the separate routine
identities or the source-free countermodel.

Even a future moment theorem would pay only the original integral
interface. C010's full composition/arc compensation, zero Mixed mass,
the nonnested geometry, and original fixed-plane-wave uniqueness remain
separate open obligations. C093--C095's complete feedback is preserved
as a three-dimensional baseline; no dimensional transplantation occurs.

Actual reading in this round:

* TASK.md at start and during work; fixed PROBLEM.md and current
  expert_guidance/GUIDANCE.md; own local notes/events.
* Native 0e9 full statement/proof and e4 statement; indexed recall of
  relevant proofs, failures and verification records. The pending
  common-loss statement was recalled for status only, not re-proved.
* Complete max2 reports 20261021T131116Z, 134830Z, 141433Z; GM
  4ef007853b3eb38a's complete source-return argument.
* Complete common_factor_downstream_audit.md, m_boundary_control_audit.md,
  connected_log_joint_escape_sources.md.
* Supplied repository.git, fixed tree
  54f7103bc5fbc3c21ac86265a8fd97f708f2b705:
  R003 M_ANGULAR_ARRIVALS_001, M_GENERIC_SOURCE_ARRIVALS_003;
  R005 frozen C_CORNER_EXCLUSION_CANDIDATE_004_v2 and R1 FIRST_REPORT.
  Only the actual support/marginal and reviewed-scope clauses are new
  bearing historical reads here; unrelated historical assertions are
  not elevated by proximity.
* Choa--Kim--Shapiro author text, sections 2.3--2.6, from the existing
  shared exact file; its author-hosted version and publication record
  were checked publicly. A correction query found no relevant notice,
  which is not a proof that none exists.
* Dong--Yang, arXiv:2201.02360v4, Lemma 3.1 was grounded through exact
  theorem search. The exact v4 PDF was downloaded to this worker's
  downloads and extracted once; section 2.2 and the complete Lemma 3.1
  statement/proof in section 3.1.2 were read. The current arXiv page
  confirms v4. A separate correction search did not complete and was
  cancelled; no absence-of-corrections conclusion is drawn. The paper's
  Green function for Delta/2 is G_D/pi in our logarithmic convention,
  so its half factor gives 1/(2pi) here. The capped level formula uses
  smooth approximation, not the paper's polar-singularity clause.
  The Green formula is derived directly here; no special holomorphic-form
  exhaustion structure is assumed on S.

No mathematical computation, new actor, new physical construction,
new data, outward publication, model/account change, Goal change or
fact_submit occurred.
