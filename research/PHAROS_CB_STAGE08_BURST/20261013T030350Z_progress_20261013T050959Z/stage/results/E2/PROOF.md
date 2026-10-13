# E2 — complete regulated phase pairing, critical wall charge, and angular source moments

**Exploratory mathematical candidate, not an accepted fact. No native submission.**
First actual formula (2.1) was saved immediately, before the source synthesis and
before the 03:12:31 clock read. This is its expanded single principal body.
Original hard stop: 2026-10-13T03:33:50.871359Z. The mandatory FOLLOWUP and
matching stage control file relay the operator's03:24 cancellation of that
cutoff. Same stage continues to current-account subscription exhaustion,
native hard limit or user stop; no replacement deadline or new actor/Goal.

## 1. Exact scope and dependencies

Fix the original k>0, d in S^2 and p=exp(ik d.x), coefficient one. Suppose the
original smooth CB pair is strictly nested, closure(D_-) compactly contained
in D_+, and its complete complex FF4 columns agree. Write

    Omega=D_+\closure(D_-), U=U_-, Z={U=0} in Omega,
    q=partial_nu- U, r=partial_nu+ U,
    rho=|U|, S=rho^2, J=Im(conjugate(U) grad U).

The material-outward normals are nu_-,nu_+; the shell-outward normal is -nu_-
at the inner wall and nu_+ at the outer wall. U is smooth on the complete closed
shell, solves (Delta+k^2)U=0, and vanishes on BOTH complete original walls.
No source, wall, frequency, illumination or resonance is varied.

Used accepted scopes:

- e1a550f65eb9c368, its independent Part II: EVERY component C of Omega\Z
  contains a closed piecewise smooth loop ell with integral_ell alpha=2pi m,
  m a nonzero integer, where alpha=Im(dU/U). Separately, its exact local
  simple-divisor factorization is used only in Section4 with all its extra
  hypotheses.
- a47c11bc04d476f2, statement5 and proof Section9: for the zero extension of rho,

      nu=(Delta+k^2)rho
        =1_(Omega\Z) rho|alpha|^2 dx
          +2|a_R| H^2|R+|q|dS_Gamma-+|r|dS_Gamma+,       (1.1)
      nu(R^3)=k^2 integral_Omega rho.

  R is the regular analytic interior nodal-sheet locus and a_R its normal
  derivative, with either sheet orientation. Z\R is locally H^2-null; it has
  no nu mass. Neither physical-wall critical set has nu mass. This is NOT a
  statement that a phase-curl current has no critical or vortex mass.
- The smooth actual-field entrance of ccec61f8b1a236b2 is inherited through
  these facts. No boundary-control deformation or equal-data path is used.

The assigned d293f2d5cf2747e2 was inspected. It is an X formal logarithmic
transport theorem in a specified cosine/strict-slope model, not a general-N
cohomological theorem. It supplies no premise here. This mismatch is explicit.

Pinned fact_search/get calls were attempted before proving; they returned tool
errors. The exact accepted local fact files were used. Reading scopes and
paired-author exposure are recorded in SOURCE_LEDGER.md.

## 2. All-stratum weighted two-chain identity

Put U=a+ib and, for epsilon>0,

    alpha_epsilon=(a db-b da)/(S+epsilon^2).

Direct exterior differentiation gives

    d alpha_epsilon
      =2epsilon^2 da wedge db/(S+epsilon^2)^2.            (2.1)

Indeed d(a db-b da)=2 da wedge db and
 dS wedge (a db-b da)=2S da wedge db.
Therefore, for any oriented compact piecewise smooth two-chain Sigma and real
smooth weight f,

    integral_boundarySigma f alpha_epsilon
      =integral_Sigma df wedge alpha_epsilon
       +2epsilon^2 integral_Sigma f da wedge db/(S+epsilon^2)^2. (2.2)

This is also valid with the actual full-shell ZERO EXTENSION
u_tilde=1_Omega U, and hence with arbitrary ambient spanning chains in R^3.
Here a,b,S in (2.1)-(2.2) mean the zero-extended objects. To check regularity,
in any inward wall coordinate t>=0 write U=t A(y,t) by the fundamental theorem
of calculus. Its phase numerator is

    Im(conjugate(U)dU)=t^2 Im(conjugate(A)dA).

It and its first derivatives extend continuously by zero across t=0. For
fixed positive epsilon the one-form alpha_epsilon is consequently C^1 across
each wall, despite u_tilde itself having only a Lipschitz zero extension.
The exterior-derivative calculation holds piecewise and distributionally,
with no finite-epsilon wall delta. Stokes applies to the global C^1 form.
Both walls and every interior critical/nodal point remain in the formula.

Every closed loop ell in an actual nonzero component has an ambient spanning
piecewise smooth singular two-chain (for example a triangulated cone). Thus
(2.2) does NOT require H1(Omega)=0. Any excursions through a material or beyond
the outer wall are paid by the zero-extension boundary layers. For f=1,

    lim_(epsilon->0) 2epsilon^2 integral_Sigma
                    da wedge db/(S+epsilon^2)^2
      = integral_ell alpha =2pi m.                       (2.3)

The full scalar limit in (2.3) exists because the boundary loop is compact and
U is nonzero there. It neither asserts weak convergence of the whole signed
defect current nor says its mass is bounded uniformly over arbitrary chains.
For arbitrary f, the COMBINED right side of (2.2) has the boundary limit
integral_ell f alpha; the two terms need not have separate limits.

For a chain cut back from both walls by a distance delta, let beta_delta be
its induced additional oriented boundary. The exact relative formula is

 integral_ell f alpha_epsilon
   =integral_Sigma_delta [df wedge alpha_epsilon+f d alpha_epsilon]
       -integral_beta_delta f alpha_epsilon.             (2.4)

It applies whenever the cut is transverse and the resulting chain is piecewise
smooth. Beta_delta contains ALL its inner and outer pieces. It is not lawful
to discard them on the ground that U=0 at the limiting physical wall.

A useful special local interpretation, without any regular-vortex assumption:
if a disk has only one interior zero and nonzero U on its boundary, the limit
of its unweighted term in (2.3) is 2pi times the boundary degree, even if that
zero is degenerate. With a weight constant near each of finitely many such
zeros the corresponding charges are 2pi f(z_j)degree_j. The general formula
(2.2) requires no isolated-zero hypothesis and retains the complete remainder.

## 3. Complete actual q/r trace and the noncommuting wall limits

In the inward collars write U=t A_-(y,t) and U=t A_+(y,t). The exact complete
traces are A_-(y,0)=q(y) and A_+(y,0)=-r(y). Pullback to t=delta gives

 alpha_epsilon|_(t=delta)
   =Im(conjugate(A_delta)d_Gamma A_delta)
                       /[|A_delta|^2+(epsilon/delta)^2]. (3.1)

For every fixed lambda>0, epsilon=lambda delta followed by delta->0 gives,
on the ENTIRE compact walls, including every zero of q or r,

    alpha^q_lambda=Im(conjugate(q)d_Gamma q)/(|q|^2+lambda^2),
    alpha^r_lambda=Im(conjugate(r)d_Gamma r)/(|r|^2+lambda^2). (3.2)

Convergence is smooth at each fixed lambda by smooth division with a positive
denominator. The sign A_+=-r cancels in its phase numerator. At fixed epsilon,
delta->0 instead gives zero. On a compact noncritical wall patch, taking
epsilon->0 first gives Im(dq/q), respectively Im(dr/r). At a critical wall
point this last rule requires a separate analysis; (3.2) alone cannot justify
interchanging the limits. Section4 calculates an actual missing defect.

No free boundary density enters these formulas. The source formulas from a47
are, with Phi_k(z)=exp(ik|z|)/(4pi|z|),

    U(x)=p(x)-integral_Gamma- Phi_k(x-y)q(y)dS_y,
    grad U=ik d p-integral_Gamma- grad_x Phi_k(x-y)q(y)dS_y,
    r(x)=ik(d.nu_+(x))p(x)
         -integral_Gamma- partial_nu+(x)Phi_k(x-y)q(y)dS_y. (3.3)

These may be inserted directly into (2.1), (2.2), (3.1) and the later moments.
The unit-plane term in r remains. The far-field relation
 integral_Gamma- q/p=integral_Gamma+ r/p
also remains available, but it gives no nonlinear phase-moment cancellation.

## 4. An explicit critical charge and its positive source pairing

This section has the EXTRA LOCAL hypotheses in e1a; it is not a generic
critical-set classification. In an analytic outer-wall chart (s,t), with inward
normal coordinate n, assume the actual inward derivative is
 a=e(s,t)t r0(s,t), with e real analytic nowhere zero, r0 complex analytic
nowhere zero, and

    gamma(s)=-(1/3)[grad_Gamma arg(r0).grad_Gamma t]_(t=0),
    |gamma|>=gamma_*>0.

Use the exact accepted factorization

    U=n b(s,t,n)[t-zeta(s,n)], b(s,t,0)=e(s,t)r0(s,t),
    zeta=x_c-i eta,
    x_c=mu(s)n^2+O(n^3), eta=gamma(s)n^2+O(n^3),          (4.1)

with the uniform derivatives furnished by that statement. Put T=t-x_c and
b0(s)=b(s,0,0). For tangential differentiation d_y in (s,t), exact algebra gives

 alpha_epsilon|n
  = [T^2+eta^2]/[T^2+eta^2+epsilon^2/(n^2|b|^2)] Im(d_y b/b)
    +[-eta dt+eta d_y x_c+T d_y eta]
                  /[T^2+eta^2+epsilon^2/(n^2|b|^2)].    (4.2)

Let epsilon/n^3->ell with 0<=ell<infinity, and n->0. Then as a tangential
one-form distribution on a compact smaller chart,

 alpha_epsilon|n -> alpha0-c_ell(s) delta(t)dt,
 alpha0=Im(d_Gamma r0/r0),
 c_ell(s)=pi gamma(s)/sqrt(gamma(s)^2+ell^2/|b0(s)|^2).   (4.3)

For ell=0 this is the one-sided HALF-turn defect
 -pi sign(gamma)delta(t)dt. It is absent from Im(da/a) on t!=0, which is just
alpha0 there. The constant change between a=-r and r adds no phase derivative.

Proof of the limit: the first scalar factor in (4.2) is at most one and tends
to one for t!=0. The smooth one-form Im(d_y b/b) converges to alpha0, so bounded
convergence applies. In the -eta dt term set T=n^2 u. Its integral against a
smooth test converges to the test at t=0 times

    -integral_R gamma(s)du/[u^2+gamma(s)^2+ell^2/|b0(s)|^2]
       =-c_ell(s).

Uniform |gamma|>=gamma_* and upper/lower bounds for |b| give a C/(1+u^2)
integrable majorant, with uniform tail control; no formal delta substitution
is needed. The eta d_y x_c term is O(n^2) in L1 because d_y x_c=O(n^2) and
integral |eta|/(T^2+eta^2)dt is bounded. The T d_y eta term is
O(n^2|log n|) in L1 because d_y eta=O(n^2). They vanish.

There is a distinct resolved regime: if n^3<<epsilon<<n, the first term still
converges to alpha0, while the singular term has L1 bound C n^3/epsilon->0.
Thus it loses the critical charge. In particular the epsilon=lambda n then
lambda->0 procedure in (3.2) cannot be substituted for the unregularized
one-sided collar limit. This is a concrete order-of-limits defect.

There is also an actual SOURCE-SPECIFIC SIGN, not merely a period statement.
Since alpha0 dot grad_Gamma t=-3gamma at t=0, for any nonnegative smooth weight
w compactly supported in this chart,

 <alpha_limit-alpha0, w alpha0>_Gamma
   =3pi integral_(t=0)
       w gamma^2/[sqrt(gamma^2+ell^2/|b0|^2)|grad_Gamma t|] d length >=0. (4.4)

Here the bracket contracts covectors with the physical wall metric and uses
its surface measure; delta(t)dS=d length/|grad_Gamma t|. At ell=0 the factor is
3pi |gamma|/|grad_Gamma t|. Formula (4.4) includes the sign and full actual
primitive-factor phase. It is strictly positive if w is positive on a segment.
It is LOCAL and cannot be summed over unanalysed strata as if their signs or
existence were already controlled.

## 5. A complete weighted angular-amplitude identity

This section is GENERAL N again. It avoids a global argument. Let h be any
real smooth 2pi-periodic function, and define the globally single-valued
function

    F_h(U)=rho h(arg U) on U!=0, F_h(0)=0,

extended by zero outside Omega. For complex h take real and imaginary parts.
Let theta_R=arg a_R, theta_q=arg q, theta_r=arg r where nonzero; all expressions
with zero coefficient are assigned zero. Then the following signed measure
identity is derived here:

 (Delta+k^2)F_h(U)
   =1_(Omega\Z) rho(h+h'')(arg U)|alpha|^2 dx
      +|a_R|[h(theta_R)+h(theta_R+pi)] H^2|R
      +|q|h(theta_q)dS_Gamma-
      +|r|h(theta_r+pi)dS_Gamma+.                        (5.1)

It includes BOTH complete walls and every nodal/critical set. For every smooth
real spatial weight w near closure(Omega), its exact pairing is

 integral_Omega rho h(arg U)(Delta w+k^2 w)dx
   = integral_(Omega\Z) w rho(h+h'')(arg U)|alpha|^2 dx
      +integral_R w|a_R|[h(theta_R)+h(theta_R+pi)]dH^2
      +integral_Gamma- w|q|h(theta_q)dS
      +integral_Gamma+ w|r|h(theta_r+pi)dS.               (5.2)

Proof, including exceptional sets. The homogeneous map z->|z|h(arg z) is
Lipschitz on the complex plane, with Lipschitz constant bounded by a constant
times ||h||_infinity+||h'||_infinity. Thus F_h(U) is globally Lipschitz after
zero extension and |grad F_h(U)|<=C_h|grad U| almost everywhere in Omega.
Away from Z choose a LOCAL phase theta. The real and imaginary Helmholtz
identities give

    Delta rho+k^2 rho=rho|grad theta|^2,
    2grad rho.grad theta+rho Delta theta=0.

Differentiate rho h(theta); the h' terms cancel, leaving exactly
rho(h+h'')(theta)|grad theta|^2. There is no global lifting assumption.

Near a regular interior nodal sheet use U=t A(y,t), A nonzero. On its positive
side F_h=t|A|h(arg A); on its negative side
F_h=-t|A|h(arg A+pi). The jump of the t derivative is
|a_R|[h(theta_R)+h(theta_R+pi)], giving the displayed sheet measure.
On a physical wall t>=0 is inward, so the derivative jump of its zero
extension is |a|h(arg a). Here a=q on Gamma_- and a=-r on Gamma_+; these are
precisely the signs in (5.1).

Let mu_h be the right side of (5.1). It is a finite signed measure and
|mu_h|<=C_h' nu by (1.1), with C_h' bounded in terms of ||h|| and ||h+h''||.
The distribution T=(Delta+k^2)F_h(U)-mu_h is supported only on the exceptional
interior zero set and the two wall-critical sets. It has no unseen mass there:

For a compact portion K of the interior exceptional set, H^2(K)=0. Cover K
by finitely many balls within an arbitrarily small neighborhood, with
sum radius^2 arbitrarily small, and construct a cutoff eta equal to one
near K, 0<=eta<=1, with integral|grad eta|<=C sum radius^2. For a fixed smooth
compact test phi, T(phi)=T(phi eta), because T is zero off K in that local
region. Integration by parts bounds the derivative contribution by

 ||grad F_h(U)||_infinity
 [||grad phi||_infinity vol(supp eta)+||phi||_infinity integral|grad eta|].

The zeroth-order term tends to zero with the volume. The measure term tends
to zero because |mu_h|<=C nu and nu(K)=0. Shrinking the neighborhoods proves
T=0 at every interior exceptional point, by compact exhaustion.

For the compact wall-critical set K_w, smoothness gives |grad U|<=delta in a
sufficiently small closed-shell neighborhood, and hence
|grad F_h(U)|<=C_h delta there and zero in the material/outside shell. Cover
K_w by the O(a^-2) balls of radius O(a) provided by finitely many smooth wall
charts. The same cutoff has integral|grad eta|<=C independent of a, and
volume O(a). First a->0 makes the measure term zero since nu(K_w)=0 and the
zeroth-order terms vanish. The remaining bound is C delta. Let delta->0.
Thus T is zero at wall-critical points as well. This proves (5.1) and (5.2).

This removability concerns the degree-one AMPLITUDE compositions F_h only.
Their gradients are bounded. It cannot be applied to alpha=Im(dU/U), whose
singular phase charge was explicitly exhibited in Section4.

## 6. Strict actual-source moment constraints and a tube lower bound

Define finite positive measures on the phase circle by

    A(B)=integral_{x in Omega\Z: U/rho in B} rho|alpha|^2 dx,
    M(B)=integral_{x in Omega\Z: U/rho in B} rho dx.

For the Fourier moments use A_m=integral exp(im theta)dA and similarly M_m.
For m>=1 put

    Q_m=integral_Gamma- q^m/|q|^(m-1)dS,
    R_m=integral_Gamma+ r^m/|r|^(m-1)dS,
    S_m=integral_R |a_R| exp(im arg a_R)dH^2.

Each zero quotient is zero. For odd m the sheet expression below vanishes
and S_m need not be assigned an orientation-independent meaning. Substitution
of h=exp(im theta) into (5.2), w=1, gives

 Q_m+(-1)^m R_m+[1+(-1)^m]S_m-k^2 M_m
                  =(m^2-1) A_m.                        (6.1)

The m=1 identity is the ordinary complete-shell Helmholtz moment and is not
claimed as new information. The m=0 identity is exactly accepted (1.1):

    A_0=k^2 M_0-||q||_1-||r||_1-2 integral_R |a_R|.      (6.2)

The phase measure A has FULL SUPPORT on S^1. In fact choose any nonempty open
phase arc I and a nonnegative smooth nonzero g supported in I. The e1a loop
in any fixed actual nonzero component has degree m!=0, so

    integral_ell g(arg U)alpha=m integral_0^(2pi)g(theta)dtheta !=0.

This follows by local lifts along the loop, or by splitting g into its mean
and the derivative of a periodic primitive. Consequently some point of the
loop has g(arg U)>0 and alpha!=0. A small ball in that component has positive
rho|alpha|^2 and phases in I. Therefore A(I)>0. This is not inferred from
zero total index or simple connectedness.

It follows that |A_m|<A_0 for every nonzero integer m. Equality in the triangle
inequality would force exp(im theta) to be constant A-almost everywhere, whose
support would then lie in finitely many circle points, a contradiction.
More generally every nonzero trigonometric polynomial P obeys
integral|P|^2 dA>0, so all finite Toeplitz moment matrices of A are positive
definite. No angular scattering-functional hypothesis is substituted here;
A is explicitly the actual spatial phase-energy pushforward.

For example the complete ODD third-moment relation has no interior-sheet
phase ambiguity and gives the concrete STRICT full-source condition

 | integral_Gamma- q^3/|q|^2
     -integral_Gamma+ r^3/|r|^2
     -k^2 integral_Omega U^3/|U|^2 |
   < 8[ k^2 integral_Omega |U|-||q||_1-||r||_1
                              -2 integral_R |a_R| ].    (6.3)

All terms are finite. The coefficient 8 is exactly 3^2-1. The strict positive
right side is the complete phase energy. Formula (3.3) makes every term a
functional of the original q and the original unit p, retaining the full r.
This is a necessary inequality, not an opposite source estimate or a proof of N.

There is also an explicit geometric quantitative strengthening of A_0>0.
Take an embedded nonzero-period loop and a sufficiently small smooth solid
tube X:S^1 x B->C around it, with B a two-dimensional disk. If the first loop
is not embedded, a small perturbation in the three-dimensional open component
preserves its period and makes it embedded. Let s have its fixed periodic
coordinate, J_X>0 be the volume Jacobian, and m!=0 the common integer degree
of its parallel loops. Cauchy--Schwarz on each loop gives

    (2pi m)^2 <= [integral rho(X)|alpha(X)|^2 J_X ds]
                 [integral |partial_s X|^2/(rho(X)J_X) ds].

Integration in the disk yields the explicit positive bound

    A_0 >= (2pi m)^2 integral_B
          [integral_S1 |partial_s X|^2/(rho(X)J_X)ds]^-1 dy >0. (6.4)

The tube is a compact subset of C so all denominators are positive and finite.
It does not impose a handle-free shell. No geometry-independent lower bound
for its right side has been proved; making the tube thin can make it small.

## 7. Actual outcome and first unpaid arrow

This body derives one connected phase/source package:

1. A full regulated relative two-chain pairing valid across all actual nodal,
   critical and physical-wall sets, including arbitrary ambient spanning
   chains and complete q/r collar traces.
2. On the EXACT e1a simple-divisor patch, the scale-resolved critical half-turn
   charge and its positive actual-source cross pairing (4.4).
3. For GENERAL N, a complete signed angular-amplitude measure and explicit
   strict nonlinear q/r moment constraints such as (6.3), with no exceptional
   defect deleted and no global real phase assumed.

The general-N consumer is still unpaid: one needs an independent actual-source
bound or sign incompatible with (2.3), (4.4), or (6.3). The nonlinear source
moments in (6.3) are NOT eliminated by the single forward identity; neither
CB topology nor accepted amplitude energy bounds every two-chain phase defect
or forces its periods to vanish. Positive local critical pairing (4.4) has
not been extended to all critical strata or converted into a global exclusion.

Thus general N, X, CB and SC remain OPEN. No physical counterpair, source
search, numerical experiment, new fact, formal verification, independent
review or novel-literature priority is claimed. This helper has not submitted
and will not submit. The formulas are candidates for the main's targeted
checking and physical-source consumer work in the same authorized stage.

## 8. Direct fixed-plane two-wall consumer (03:28 refinement)

There is a more useful source-only left side than (6.3). In (5.2) use the
EXISTING mathematical test w=bar p=exp(-ik d.x); it satisfies
(Delta+k^2)w=0 and requires no new observation. For odd m>=3 the regular-sheet
term cancels and one obtains

 integral_Gamma- bar p q^m/|q|^(m-1)
   -integral_Gamma+ bar p r^m/|r|^(m-1)
       =(m^2-1) integral_(Omega\Z)
                    bar p rho exp(im arg U)|alpha|^2 dx. (8.1)

In particular the actual cubic forward-source residual obeys

 |integral_Gamma- bar p q^3/|q|^2
    -integral_Gamma+ bar p r^3/|r|^2|
   <8[ k^2 integral_Omega rho-||q||_1-||r||_1
                                  -2 integral_R |a_R|]. (8.2)

Here is a careful proof of strictness; it is not an invalid assertion that
subtracting the incident phase preserves the energy measure's phase support.
The energy measure rho|alpha|^2 dx has positive mass by e1a/a47, and its density
is continuous off Z. Equality in the triangle bound for (8.1) would force
bar p exp(im arg U)=c, |c|=1, on its positive-density open set. Hence the real
analytic function

    Im(conjugate(c) bar p U^m)

vanishes on a nonempty open ball. The actual connected exterior G_- and
interior analyticity make it vanish throughout G_-. At infinity,
bar p U^m=exp(i(m-1)k d.x)+O(1/|x|) for this fixed integer m. Along x=t d,
choose arbitrarily large t with Im(conjugate(c)exp(i(m-1)kt))=1. This contradicts
identical vanishing. Thus the inequality is strict for every m>=2 to which the
stated signed wall/sheet formula is applied; (8.2) uses odd m=3 to remove sheets
from its left side. The sheets remain in the phase-energy budget on the right.

This is still a necessary actual-source inequality. The ordinary forward
identity cancels the LINEAR q/r moment (m=1), not its cubic analogue. No
independent lower bound on the same nonlinear source residual, large enough
to contradict (8.2), has been obtained.

## 9. Continuing bridge: source-controlled vortex creation at a critical transition

This refinement removes |gamma|>0 from the SIMPLE REAL DIVISOR model only;
it does not remove the analytic simple-divisor hypothesis. Its derivation is
spelled out below rather than attributed to the narrower accepted statement.

Suppose the actual analytic inward conormal is a=t b0(s,t), b0 nonzero complex
analytic. Put
 gamma(s)=-(1/3)[Im(d_Gamma b0/b0).grad_Gamma t]_(t=0),
 B(s)=|b0(s,0)|, z(s)=B(s)gamma(s).
The same exact root factor U=n b(t-x_c+i eta) exists, with
 eta/n^2->gamma and x_c=O(n^2), even when gamma vanishes. For every fixed
ell>0 and epsilon/n^3->ell, the complete tangential phase limit is

 alpha_epsilon|n -> alpha0-c_ell(s)delta(t)dt,
 c_ell(s)=pi z(s)/sqrt(z(s)^2+ell^2),
 alpha0=Im(d_Gamma b0/b0).                               (9.1)

In particular the tangential TWO-CURRENT is explicitly

 d_Gamma(alpha_epsilon|n) ->
  -pi ell^2 z'(s)/(z(s)^2+ell^2)^(3/2) delta(t)ds wedge dt. (9.2)

Thus a compactly supported smooth test weight f has the source pairing

 lim integral f d_Gamma(alpha_epsilon|n)
  =-pi integral f(s,0)ell^2 z'(s)/(z(s)^2+ell^2)^(3/2) ds. (9.3)

At a SIMPLE zero gamma(s0)=0, gamma'(s0)!=0, taking ell->0 gives exactly
 -2pi sign(gamma'(s0)) f(s0,0), on a small isolating chart. This local signed
charge does not disappear when an entire closed contour has zero total charge.

There is an ACTUAL interior vortex behind this limiting charge. Write
 g(s,n)=eta(s,n)/n^2, extended analytically to n=0. The simple zero hypothesis
and the elementary implicit-function construction give s=s_*(n), with
 g(s_*(n),n)=0 and s_*(0)=s0. The true interior zero curve is

 (s,t,n)=(s_*(n), x_c(s_*(n),n), n),  n>0.                (9.4)

The determinant of the two real components in the ordered (s,t) slice is

 det partial_(s,t)(Re U,Im U)
     =-n^2 |b|^2 eta_s
     =-n^4 |b0(s0,0)|^2 gamma'(s0)+O(n^5),             (9.5)

at that zero. It is nonzero for small n>0. Every sufficiently small positively
oriented (ds wedge dt) meridian has phase degree
 -sign(gamma'(s0)), and therefore period -2pi sign(gamma'(s0)).
The forced physical coefficient gamma supplies the sign of this vortex.
No new physical configuration or free choice of U is being made.

The factorization proof and limit checks are completed in Section9.1 below;
the general-N exclusion remains open.

### 9.1 Full factor and transition proof

In the actual analytic Fermi chart the Helmholtz equation is
 U_nn+H U_n+Delta_(Gamma_n)U+k^2U=0.
On n=0 it implies U_nn=-Ha and
 U_nnn=(H^2-H_n-k^2)a-Delta_Gamma a.
Thus f=U/n is analytic and

 f=a-(H/2)na+(n^2/6)[(H^2-H_n-k^2)a-Delta_Gamma a]+O(n^3).

No sign or nonvanishing of gamma has been used. At t=n=0,
f_t=b0(s,0)!=0. On fixed small complexified neighborhoods the map
 t -> t-f(s,t,n)/b0(s,0)
has derivative of absolute value at most1/2 and sends a small closed t disk
into itself. Iteration supplies a unique analytic root zeta(s,n), uniformly
on compact s subintervals. Since f(s,0,n)=O(n^2), the root is O(n^2).
The divided difference
 b=integral_0^1 f_t(s,zeta+v(t-zeta),n)dv
is nonzero analytic and f=b(t-zeta). Substituting the root in the expansion
shows

 zeta=[Delta_Gamma(t b0)/(6b0)]_(t=0)n^2+O(n^3)
      =[Delta_Gamma t/6+(grad_Gamma b0/b0).grad_Gamma t/3]_(t=0)n^2
        +O(n^3).

Therefore eta=-Im zeta has exactly the coefficient gamma in Section9, including
at gamma=0. This independently establishes the extension of the factorization;
the narrower accepted |gamma|>0 conclusion was not silently widened.

For ell>0 the denominator in (4.2), after T=n^2u, is bounded below by a positive
multiple of n^4(u^2+ell^2) for all sufficiently small n. Thus the argument for
(4.3) works with no lower bound on |gamma|. The kernel integral is
pi gamma/sqrt(gamma^2+ell^2/B^2), which equals c_ell in (9.1). Differentiation
of distributions is continuous, alpha0 is closed because b0 is nonzero, and

 c_ell'=pi ell^2 z'/(z^2+ell^2)^(3/2).

This proves (9.2)-(9.3). If gamma has a simple zero, so does z=B gamma.
The substitution v=z(s) on its small monotonicity interval and the primitive
v/sqrt(v^2+ell^2) give total mass2 and the orientation sign. This proves the
stated -2pi sign(gamma') charge at that point in the further ell->0 limit.

The analytic function g=eta/n^2 satisfies g(s0,0)=0 and g_s(s0,0)=gamma'(s0).
The same elementary contraction, now in real s with parameter n, supplies
s_*(n). The equation U=0 in n>0 is exactly T=eta=0; hence (9.4) is its actual
unique nearby zero curve. At a zero derivatives of the multiplier n b are
multiplied by T+i eta=0, and therefore drop out of the Jacobian, giving
 det partial_(s,t)(Re U,Im U)=n^2|b|^2 det partial_(s,t)(T,eta)
                           =-n^2|b|^2 eta_s.
This proves (9.5). Linearization on a sufficiently small transverse circle
is a homotopy through nonzero complex values to an invertible real linear
map, whose winding is the sign of its determinant. The actual vortex degree
therefore matches the boundary two-current charge exactly.

At each fixed small n>0, the rank-two inverse-function coordinates (a,b)
also show directly that the finite-epsilon two-current assigns weighted mass
2pi times that signed degree at the vortex. Indeed
 integral_(R^2) 2epsilon^2/(a^2+b^2+epsilon^2)^2 da db=2pi,
and the mass outside any fixed neighborhood of the origin tends to zero.
A smooth spatial test tends to its value at the vortex under this approximate
identity. This pays the entire local critical-to-vortex contribution.

### 9.2 Quantitative energy payment on a nonzero-gamma segment

There is a source coefficient for the phase energy of the same critical layer.
Retain a compact s interval with |gamma|>=gamma_*>0. Let w(s) be smooth,
nonnegative and compactly supported in that interval, and use the actual
metric Jacobian j and inverse coefficient g^{tt}. For any fixed small
coordinate chart, set

 E_delta=integral_(0<n<delta, |t|<delta)
                   w(s) rho|alpha|^2 j ds dt dn.

Then the scaling limit, proved in Section9.3, is

 delta^-2 E_delta -> integral_I w(s)|b0(s,0)|j(s,0,0)g^{tt}(s,0,0)ds
                   =integral_(t=0) w |grad_Gamma a| d length. (9.6)

The leading transverse density is
 n|b0|g^{tt} eta^2/(T^2+eta^2)^(3/2),
whose t integral is 2n|b0|g^{tt}+o(n). Integrating0<n<delta gives the displayed
coefficient. The smooth-phase, tangential-s and normal contributions are
lower order on this shrinking strip. This proposed quantitative payment is
not asserted uniformly as gamma->0; the exactly real-factor case gamma=0
identically has a different limit and is not covered.

### 9.3 Proof of the critical-layer energy coefficient

Under the nonzero-gamma hypotheses, put beta=Im(db/b) and alpha=beta+sigma.
Uniformly on the compact chart, beta and the smooth metric coefficients are
bounded, |eta| is comparable to n^2, and

 sigma_t=-eta/(T^2+eta^2),
 |sigma_s|<=C n^2/(T^2+eta^2)^(1/2),
 |sigma_n|<=C n/(T^2+eta^2)^(1/2).

Here the last two inequalities follow from their EXACT numerators
eta x_c,s+T eta_s and eta x_c,n+T eta_n. Thus no real-root displacement has been
discarded. Also rho=n|b|(T^2+eta^2)^(1/2).

The main transverse term is
 n w |b| j g^{tt} eta^2/(T^2+eta^2)^(3/2).
On |t|<delta and n<delta its smooth coefficient differs from its value at
(s,0,0) by O(delta). Since x_c=O(n^2), eta=O(n^2), direct integration gives

 integral_(-delta)^delta eta^2/(T^2+eta^2)^(3/2)dt
      =2+O(n^4/delta^2).

Consequently its integral is delta^2 times the coefficient in (9.6), with
error O(delta^3+delta^4). The bounded-beta energy is O(delta^4). The sigma_s
energy is O(delta^6(1+|log delta|)); the sigma_n energy is
O(delta^4(1+|log delta|)). These estimates use only
 integral_(-delta)^delta (T^2+eta^2)^(-1/2)dt
       <=C[1+log(delta/n^2)]
and integration in n. All mixed terms are o(delta^2) by Cauchy--Schwarz with
the preceding positive bounds and the uniformly positive definite metric.
The Fermi metric has no normal-tangential cross terms. This proves (9.6).

Finally on t=0, |grad_Gamma a|=|b0||grad_Gamma t| and
 j g^{tt}ds=|grad_Gamma t|d length. The source expression in (9.6) is therefore
coordinate invariant. By the complete budget (6.2), this is an explicit local
lower contribution to the SAME full phase energy A0. The rest of that energy
is retained as a nonnegative remainder. It is not an independent opposite
estimate and is not uniform through an interval where gamma can vanish.

## 10. A concrete nonlinear annihilator of the WHOLE shell eigenspace

This general-N refinement supplies an explicit actual-field load for the
source-separation interface; it does not assume a bounded inverse. Let

 E={v in H_0^1(Omega;C):(Delta+k^2)v=0},
 dA_x=1_(Omega\Z)rho|alpha|^2 dx,
 F_m(U)=rho exp(im arg U), m odd and m>=3,
 f_m=exp(im arg U)dA_x/dx.

The COMPLETE distributional formula (5.1) gives, inside Omega,

    L F_m(U)=-(m^2-1)f_m,  F_m(U) in H_0^1(Omega),
    integral_Omega conjugate(v) f_m=0 for EVERY v in E.  (10.1)

The interior nodal-sheet coefficient cancels because m is odd; all critical
terms were already paid in Section5. The load f_m is L1 and H^-1, not presumed
L2: the H^-1 assertion follows from the displayed equation and F_m in H_0^1.
To prove the annihilation, test that weak equation by v. The symmetric
Dirichlet Helmholtz form vanishes because v is in its complete kernel. Each
v is smooth up to the complete walls, so the integral is also an ordinary
absolutely convergent integral. No resonant mode is omitted.

The full source consumer (8.1) is equivalently

 B_m:=integral_Gamma- bar p q^m/|q|^(m-1)
             -integral_Gamma+ bar p r^m/|r|^(m-1)
       =(m^2-1) integral_Omega conjugate(p) f_m.          (10.2)

This is an explicit nonlinear load generated by the actual U; its orthogonality
to E is proved, rather than defining an unknown annihilator with a desired
value. Its physical plane value is the displayed complete boundary residual,
which has not been proved nonzero or of a required size.

There is a finite-dimensional exact bound with all resonances retained. Equip
functions with the weighted inner product
 <u,v>_A=integral_Omega u conjugate(v)dA_x.
The restriction to E is positive definite: if a nonzero eigenfunction vanished
A_x-almost everywhere, it would vanish on an open positive-phase-energy ball
in one of its nonzero shell components, and analytic continuation in that
component would make it zero there. Such a ball exists in every open shell
component by e1a, because U cannot vanish identically on an open set of its
connected actual exterior. Applying the same argument component by component
proves injectivity of E into this weighted Hilbert space.

Let P_E^A be the orthogonal projection onto this entire finite-dimensional E
and define the explicit weighted complement norm

 C_p^A=||p-P_E^A p||_A^2.

For any complete basis phi_1,...,phi_M of E,
 G_ij=<phi_j,phi_i>_A, b_i=<p,phi_i>_A,

    C_p^A=A_0-b^*G^(-1)b,      0<C_p^A<=A_0.            (10.3)

Positivity follows because p cannot equal a zero-Dirichlet eigenfunction on
the positive-energy open set of every shell component: analyticity would
extend equality to the component and contradict |p|=1 on its boundary.
The complete eigenspace finiteness and regularity are the standard smooth
bounded Dirichlet spectral setup already used in a47; no mode bound is added.

Equation (10.1) says e^{im arg U} is orthogonal to E in L2(A_x). Since its norm
is sqrt(A_0), Cauchy--Schwarz gives the strictly sharpened full-source bound

    |B_m| < (m^2-1) sqrt(A_0 C_p^A),   m odd, m>=3.       (10.4)

For completeness, equality cannot occur. It would make
 e^{im arg U}=lambda(p-v), v=P_E^A p, on the positive-energy open set.
Consequently |p-v| is a fixed constant there. Real analyticity extends that
squared-modulus relation to every shell component, and its zero-Dirichlet
boundary trace makes the constant1. Hence C_p^A=A_0 and the projection identity
forces v=0. Equality then reduces to the already excluded constant-phase
condition bar p exp(im arg U)=constant from Section8. This proves strictness.

This realizes a complete resonant annihilator and a quantitative projection
improvement using the ACTUAL phase-energy weight. It does not pay the remaining
source-separation arrow: neither an independent lower bound for |B_m| nor a
uniform useful upper bound on C_p^A is established. Reconstructing F_m through
a complementary resolvent would retain exactly its nonlinear wall conormals,
not make B_m disappear. No inverse or original-pair exclusion is claimed.

## 11. General smooth-wall source indices and actual vortex continuation

This section applies to BOTH original walls with only their given smoothness.
It treats another actual critical geometry, rather than assuming every critical
point has the analytic real-divisor model of Section9. Let y=(y1,y2) be any
oriented smooth wall chart, n>=0 inward shell distance, and

 U(y,n)=n A(y,n), a(y)=A(y,0).

Here a=q on Gamma_- and a=-r on Gamma_+. Multiplication by -1 changes neither
the winding nor the real two-by-two Jacobian sign. All source indices below
are therefore actual q/r indices with their complete physical traces.

### 11.1 An all-degeneracy boundary-index pairing

Let B be a compact oriented coordinate disk whose boundary gamma has a!=0.
No assumption is made on the number, rank, multiplicity or structure of zeros
of a in B. Define the INTEGER

    m=(2pi)^-1 integral_gamma Im(da/a).

For every sufficiently small n>0, U is nonzero on the pushed loop gamma_n,
and its period there is exactly2pi m. Indeed A(.,n)->a uniformly on gamma,
so they are joined there by a straight nonvanishing homotopy; multiplication
by the positive real n has no phase effect. At positive epsilon, Stokes on
the actual pushed disk B_n gives

 integral_gamma_n alpha_epsilon
   =2epsilon^2 integral_Bn dReU wedge dImU/(|U|^2+epsilon^2)^2. (11.1)

Whenever n->0 and epsilon/n->0, the boundary of this exact formula converges
uniformly to Im(da/a), hence the COMPLETE defect pairing tends to2pi m.
This holds for every interior degenerate critical set on B_n, with no deleted
vortex or rank assumption. If m!=0, A(.,n) cannot be nonvanishing everywhere
in B: otherwise its phase on the disk would have zero boundary degree.
Thus the actual inward collar contains zeros over B for every small n>0.

This is a concrete q/r source-index constraint, not an assertion that CB makes
m zero. Total neutrality on a whole closed wall does not annul these local
integers. The same weighted Stokes formula (2.2) retains the df term for a
nonconstant disk weight; it cannot be silently dropped.

### 11.2 Rank-two source zero: exact location and charge

Suppose a(y0)=0 and the real Jacobian
 J_a=D_y(Re a,Im a)(y0)
is invertible. The ordinary smooth implicit-function construction applied to
A(y,n)=0 supplies a unique real smooth zero y=y_*(n) near y0. The physical PDE
in the Fermi chart gives exactly the expansion used in Section9:

 A(y,n)=a(y)-(H(y,0)/2)n a(y)
   +(n^2/6)[(H^2-H_n-k^2)(y,0)a(y)-Delta_Gamma a(y)]+O(n^3).

Consequently y_*'(0)=0 and, interpreting a and Delta_Gamma a as real vectors,

 y_*(n)=y0+(n^2/6)J_a^(-1)
                 (Re Delta_Gamma a,Im Delta_Gamma a)(y0)+O(n^3). (11.2)

The actual interior vortex is (y_*(n),n), and its transverse Jacobian is

 det D_y(Re U,Im U)(y_*(n),n)
       =n^2 det J_a+O(n^3),                              (11.3)

so the signed small-meridian phase period is2pi sign(det J_a). This conclusion
is valid for smooth inner and outer walls, not only analytic wall charts.
At the outer wall the actual field is analytic on both sides in its physical
G_-; the same local vortex continues across the zero wall. For the shell zero
extension it ends at the wall, and (11.1) retains its compensating wall defect.

The proof of (11.2) uses no guessed motion: substitute y=y0+O(n^2) in the
Taylor expansion, obtaining J_a(y-y0)-(n^2/6)Delta_Gamma a(y0)+O(n^3)=0.
For (11.3), U=n A makes its y-derivative n D_y A. The Jacobian sign is stable,
and homotopy to this invertible real linear map gives the stated degree.

This pays complete local critical charges in two actual configurations:
rank-two isolated source zeros under general smoothness, and simple real
source divisors with their source-controlled transitions in Section9. Higher
rank-deficient source zeros remain in the exact finite-regulator identities;
no unproved global classification is substituted for them.

## 12. Candidate infinite-family strengthening under direct audit

The main's exposed MAIN_03_CORRELATED_NONLINEAR_SOURCE_GRAM.md was read at
03:50. Its finite-family strictness and conjugations check, conditional on the
full E2 amplitude/H^-1 entrance. A useful exact polynomial clearing formula is

 Lg_m=g_m[k^2-m^2|J|^2/S^2-2im K.J/S^2],
 K=Re(bar U grad U), g_m=exp(im arg U), S=|U|^2.

For M=max|m| over finitely many odd modes, multiplying sum c_m Lg_m by
rho^(M+4) leaves the analytic polynomial sum
 c_m V_m S^((M-|m|)/2)[k^2 S^2-m^2|J|^2-2im K.J],
where V_m=U^m for m>0 and V_m=bar U^|m| for m<0. This independently checks the
main's denominator-cleared continuation without continuing shell eigenmodes.

A stronger candidate is now being checked. Let H be the CLOSED span in L2(A_x)
of all odd g_m with |m|>=3, and let p0=p-P_E^A p. Then the proposed conclusion is

    dist_A(p0,H)>0,
    sup_(finite I) b_I H_I^(-1)b_I^* < C_p^A.            (12.1)

This is a qualitative positive gap for this fixed actual pair; it is not a
uniform bound over geometries or fields. Its proposed mechanism is physical:
any equality p0=F(arg U) for a measurable circle function would, on a regular
wall patch with nonconstant conormal phase, force |F|=1 on an interval. The
real-analytic function |p-P_E^A p|^2 would then be1 in the shell, and weighted
orthogonality forces P_E^A p=0. Thus p itself would be a function of arg U.
Differentiating on a regular phase patch would give J cross d=0. That analytic
identity propagates in the actual connected exterior; comparison with the
unit plane at transverse infinity would force U/p real, then D(U/p)=0 and
U=p, impossible on the physical inner wall.

The boundary regularity and phase-pullback closure steps must be written
carefully before (12.1) is counted as derived. In particular a measurable F
must acquire its local representative from a genuine phase submersion; no
analytic extension of a shell eigenfunction outside Omega is allowed.

### 12.1 Closed phase pullback and the physical boundary submersion

Let mu be the pushforward of A_x to S^1 under U/rho, and let
 T={F(U/rho):F in L2(S^1,mu)} subset L2(Omega,A_x).
Pullback is an isometry onto T, so T is CLOSED. In particular H subset T and
H is orthogonal to the entire E by (10.1), including negative odd modes (use
h=exp(-im theta) in the same signed-measure formula).

The following boundary fact is load-bearing. In EVERY open nonzero patch of
either physical conormal a=q or -r, the phase of a is not constant. This is
accepted ccec61f8b1a236b2, proof Section5, now read at its exact scope: constant
phase would make Im(exp(-i beta)U) have zero Cauchy data on a wall patch,
forcing that real Helmholtz field to vanish on connected G_-, contrary to the
unit plane at infinity. Also a cannot vanish identically on a wall patch.
Therefore on a smaller noncritical patch one can choose a tangential coordinate
y1 for which partial_y1 arg a is bounded away from zero.

Write U=n A(y,n) there with A(y,0)=a!=0 and select a smooth real local phase
theta=arg A. For small n>=0, partial_y1 theta stays bounded away from zero.
After shrinking once, (theta,y2,n) are smooth coordinates on a product box
I x J x [0,n0). For n>0 the phase-energy density rho|alpha|^2 is strictly
positive, because this tangential phase derivative is nonzero.

Suppose V is smooth to this wall, analytic in the shell, and
 V=F(arg U) in L2(A_x). The positive density implies equality almost everywhere
in Lebesgue measure in the collar. In the product coordinates, average V over
a compact interior (y2,n) rectangle to obtain a smooth function f(theta).
Fubini gives f=F almost everywhere on I, and continuity then gives
 V(theta,y2,n)=f(theta) at EVERY interior point of this box. This identity
extends continuously to n=0. Thus measurable phase pullbacks acquire an actual
smooth local representative on the whole relevant phase interval. No smoothness
of an arbitrary global F and no extension of a shell eigenfunction is assumed.

Every shell component has a physical boundary patch: the complete smooth
boundary is Gamma_- union Gamma_+, and near each of its points the shell is
one-sided and locally connected. Hence this construction can be made in each
shell component. It does not require the shell to be simply connected.

### 12.2 Two rigidity conclusions, with complete proofs

First, E intersect T={0}. If e in E equals a phase pullback, the preceding
local representative f is zero at n=0 because e has zero trace. Consequently
f=0 on I and e=0 on an open collar. Interior real analyticity makes e vanish
on that shell component. Repeating on every component gives e=0.

Second, the actual p does NOT belong to E+T. Suppose p=e+F(arg U) with e in E.
Apply12.1 to V=p-e. Its wall trace is p, whose modulus is1, so |f(theta)|=1
for every theta in I. Thus |V|=1 on an OPEN shell collar, and analyticity of
|V|^2-1 makes |V|=1 throughout that connected shell component. Repeat for all
components.

Since LV=0, a local phase V=exp(i psi) then satisfies
 Delta psi=0 and |grad psi|^2=k^2. Differentiation gives
 0=Delta|grad psi|^2=2|Hess psi|^2,
so grad psi is constant. These gradients agree on overlaps, and therefore on
each connected shell component
 V=c exp(i xi.x), |c|=1, xi real, |xi|=k.
Its zero-eigenfunction boundary trace is V=p on the COMPLETE boundary of that
component. If xi!=kd, continuity would put each connected boundary component
in one plane (xi-kd).x+arg c in2pi Z. A nonempty compact smooth embedded closed
two-dimensional surface cannot lie in a plane: its local projection to that
plane is a local diffeomorphism, making its image both open and compact in
R^2. Hence xi=kd and c=1. It follows that e=0 on each shell component.

The remaining equality p=F(arg U) is physically impossible. On the regular
collar box it is p=f(theta), so differentiating gives
 dp wedge dtheta=0 and therefore J cross d=0 on an open actual-fluid set.
The components of J cross d are real analytic on the connected actual G_-;
this identity consequently holds throughout G_-.

Choose a large cylinder around the d-axis containing D_-, with transverse
coordinate y in d-perp and longitudinal z=d.x. On |y|>R, uniformly in z,
 W=U/p lies in |W-1|<1/2 by the outgoing asymptotic. The principal phase
beta=arg W is smooth there. Since J cross d=0,
 grad_y beta=0. Each punctured transverse plane {|y|>R} is connected, so
beta is constant in y at fixed z. Sending |y|->infinity gives beta=0. Thus
Im W=0 on this open cylinder exterior, and real analytic continuation makes
W real throughout connected G_-.

The demodulated PDE is Delta W+2ik D W=0. Its real and imaginary parts give
Delta W=0 and D W=0. On a half-space z>R the longitudinal rays lie wholly in
G_-; independence of z and the limit W->1 along each ray give W=1 there.
Analytic continuation gives W=1 on G_-, or U=p, contradicting U=0 on the
nonempty complete inner wall. This proves p notin E+T.

The only continuation outside Omega in this argument concerns expressions in
the ACTUAL U (J cross d and Im(U/p)). No shell eigenfunction is continued across
a physical wall, and no equality in hidden fluid is inserted.

### 12.3 Positive uniform finite-family gap, with an explicit regression formula

Because T is closed and E is finite dimensional, E+T is closed: it equals
 T direct-sum (I-P_T)E, where P_T is orthogonal projection onto T. The second
space is finite dimensional; by E intersect T={0}, it has the full dimension
of E. The proved nonmembership gives the ACTUAL positive number

 Delta_A^2:=dist_A(p,E+T)^2>0.                            (12.2)

This positivity is established by the physical rigidity proof, not postulated
as a separator. It has an explicit finite regression expression. For a complete
basis phi_i of E, put
 u=(I-P_T)p, v_i=(I-P_T)phi_i,
 Gtilde_ij=<v_j,v_i>_A, c_i=<u,v_i>_A.
Then Gtilde is positive definite and

    Delta_A^2=||u||_A^2-c^*Gtilde^(-1)c>0.              (12.3)

P_T is the ordinary conditional expectation onto the actual phase variable
under the finite measure A_x. This definition is legitimate because its closed
range was proved in12.1. No abstract unbounded inverse or omitted resonance
has been used. All objects are functions of the fixed original pair.

For ANY finite set I of distinct odd integers with |m|>=3, retain the exact
cross Gram H_I of the main's formula. Since
 E+span{g_m:m in I} subset E+T and E is orthogonal to that span,

 C_p^A-b_I H_I^(-1)b_I^*
   =dist_A(p,E+span{g_m:m in I})^2 >=Delta_A^2>0.        (12.4)

Thus the finite strictness can indeed be strengthened to a gap UNIFORM IN THE
FINITE MODE SET for THIS fixed actual pair. Taking the closed odd span H yields
 dist_A(p-P_E^A p,H)^2>=Delta_A^2>0 and proves(12.1).
This is NOT a geometry-independent lower bound, and no quantitative value for
Delta_A is furnished without the actual field. It also does not by itself
supply a coefficient-space infinite Gram inverse; that requires separate
upper/lower phase-density bounds.

The original-pair exclusion is still unpaid: these are necessary source-space
constraints. A physical entrance forcing p into E+T, or an independent source
estimate violating(12.4), would now be sufficient, but neither has been proved.

## 13. Actual angular density and the bounded infinite test Gram operator

This concerns the Gram operator of the mathematical phase tests ONLY. It is
not an inverse of the original scattering matching map, an off-kernel PDE
resolvent estimate, or extra physical incident data.

### 13.1 Complete angular measure equation and an upper density bound

Let mu=A be the phase pushforward in Section6, let M be the rho dx pushforward,
and define the positive circle measure W by

 integral h dW = integral_R |a_R|[h(theta_R)+h(theta_R+pi)]dH^2
              +integral_Gamma- |q|h(theta_q)dS
              +integral_Gamma+ |r|h(theta_r+pi)dS.

This definition is orientation independent on every regular interior sheet.
Formula(5.2), w=1, says as distributions on the circle

    (1+partial_theta^2)mu=k^2 M-W.                      (13.1)

Write M0=int rho, W0=||q||_1+||r||_1+2int_R|a_R|, so A0+W0=k^2 M0.
For |m|>=2,
 |A_m| <= (k^2 M0+W0)/(m^2-1),
while |A_(+/-1)|<=A0. Thus the full Fourier series

    a(theta)=(2pi)^-1 sum_(m in Z) A_m exp(-im theta)

converges absolutely and uniformly. Its Fourier moments agree with mu, so
mu=a(theta)dtheta; uniqueness follows by trigonometric polynomial approximation
of continuous circle functions. The density is real, continuous and nonnegative.
Since sum_(m=2)^infinity1/(m^2-1)=3/4, the explicit bound is

    2pi ||a||_infinity <= 3A0+(3/2)(k^2 M0+W0)
                         =(3/2)A0+3k^2 M0=:Lambda_+.   (13.2)

No wall or interior-sheet charge was removed in obtaining this bound.

### 13.2 Conserved-current phase law and a positive lower density bound

The following elementary conserved-current/Haar mechanism is inherited in
spirit from the old circulation work, not claimed as a novel observation.
It is re-proved at the exact present scope rather than imported as a new fact.
Put

    E2=integral_(Omega\Z) rho^2|alpha|^2 dx >0,
    Rmax=max_closureOmega rho >0.

For any smooth periodic real g, test div J=0 with
 chi(S/epsilon^2)g(arg U), extended by zero near all nodal points and both walls.
As in e1a PartII, the cutoff error is bounded by a constant times
 integral_{epsilon<=rho<=2epsilon}|grad U|^2 ->0.
The left side is dominated by C rho^2|alpha|^2<=C|grad U|^2. Consequently

    integral_Omega g'(arg U)rho^2|alpha|^2=0.

All nonzero Fourier moments of this positive phase pushforward vanish. Thus

 phase_*(rho^2|alpha|^2 dx)=(E2/(2pi))dtheta.             (13.3)

The energy is finite and strictly positive by the actual component-period
clause. It can also be written entirely as the Dirichlet energy difference
 E2=k^2 int rho^2-int|grad rho|^2,
using the pointwise polar identity almost everywhere and the actual shell
Helmholtz energy equation. No unregularized nodal boundary integration occurs.

Since rho<=Rmax, the measure on the left of(13.3) is at most Rmax mu. Therefore

    a(theta)>=E2/(2pi Rmax) for EVERY theta.             (13.4)

The measure comparison first gives almost-everywhere inequality, and continuity
of a upgrades it to every phase. This is substantially stronger than merely
knowing that the phase energy has full support. The positive constant depends
on this actual fixed field and is not uniform over original geometries.

### 13.3 Infinite Gram inverse and the complete source constraint

For any finitely supported coefficients on ANY distinct integer modes,
P(theta)=sum c_m exp(im theta), (13.2)-(13.4) and the elementary Fourier norm
give

 Lambda_- sum|c_m|^2 <= integral|P|^2dmu
                         <=Lambda_+ sum|c_m|^2,
 Lambda_-=E2/Rmax>0.                                    (13.5)

Apply this to I_infinity={m odd:|m|>=3}. Its exact Gram matrix
 H_mn=A_(n-m) extends to a bounded positive operator on ell2(I_infinity),

    Lambda_- I<=H<=Lambda_+ I, ||H^(-1)||<=Rmax/E2.       (13.6)

One can define the operator by the bounded quadratic form and polarization;
coercivity gives its inverse by the elementary Hilbert-space variational
argument. Equivalently the synthesis map c->sum c_m g_m has a closed range
H_phase with its coefficient norm equivalent to the actual L2(A_x) norm.
No angular derivatives of an infinite series are taken.

The COMPLETE original-source row b_m=B_m/(m^2-1) lies in ell2, since
 |B_m|<=||q||_1+||r||_1 for every odd m and |p|=1. All modes and cross moments
are retained. In fact n-m is even, so every Gram entry is explicitly supplied
by(6.1)-(6.2), including the regular-sheet term; the uncontrolled kernel
moments of the circle operator at+/-1 do not occur as off-diagonal differences.
Finite Galerkin projections converge in this uniformly coercive Hilbert space,
and hence

    b H^(-1)b^* = ||P_(H_phase)(p-P_E^A p)||_A^2
                 <= C_p^A-Delta_A^2 < C_p^A.            (13.7)

Here Delta_A^2 is the positive, physically proved regression gap of(12.2)-(12.3).
Equation(13.7) is a full infinite nonlinear-source necessary inequality with
an actual bounded ANGULAR GRAM inverse. It is NOT the desired original-pair
exclusion: no incompatible physical lower bound on its left side has been
proved. The original matching operator's stability, source realization outside
this test class and all general uniqueness conclusions remain open.

## 14. Explicit bounded separator and its complete conormal fee

This is the actual consumer of the strict closure gap, not a new contradiction.
Use the regression coefficients of(12.3) and set

    e_*=sum_i [Gtilde^(-1)c]_i phi_i,
    psi=(I-P_T)(p-e_*),
    f_sep=psi rho|alpha|^2 on Omega\Z, zero elsewhere.

Then psi is orthogonal in L2(A_x) to BOTH the entire E and every phase
function in T, and

    ||psi||_A^2=Delta_A^2,
    integral_Omega conjugate(p) f_sep=Delta_A^2>0,
    integral_Omega conjugate(e) f_sep=0 for every e in E,
    integral_Omega conjugate(F(arg U)) f_sep=0 for every F in L2(mu). (14.1)

All these equalities follow directly by expanding p=psi+e_*+P_T(p-e_*), with
the two orthogonality conditions already proved. This explicitly realizes a
source-dependent annihilator with a positive original-plane value.

It has the required domain, not just a formal Hilbert pairing. Conditional
expectation contracts L-infinity, so
 ||psi||_infinity<=2(1+||e_*||_infinity)<infinity.
The eigenfunctions are smooth on the full closed shell. Also A_x is a positive
measure dominated by the accepted nu=(Delta+k^2)rho on R^3. Because the zero
extension rho is in H1(R^3), nu is in H^-1(R^3). For every smooth compact test
phi, positivity and smooth approximation to |phi| give

 integral |phi| dnu <= ||nu||_(H^-1)||phi||_(H1).

Indeed sqrt(|phi|^2+eta^2)-eta is compactly supported, has H1 norm no larger
than that of phi, and increases to |phi|. Therefore

 |integral phi f_sep|<=||psi||_infinity integral|phi|dnu
                   <=C||phi||_(H1).

Thus f_sep is a concrete compactly supported L1 intersect H^-1 source on the
FULL shell, including every vortex/critical neighborhood. The construction
never divides by the phase-energy density at its zeros.

Retain the entire Dirichlet spectrum of Omega. Because f_sep annihilates E,
there is a unique complementary weak solution z in H_0^1(Omega), Lz=f_sep,
with zero L2 projection onto E (the ordinary spectral complement, distinct
from the weighted-A projections). One direct construction uses a COMPLETE
real L2-orthonormal Dirichlet spectral basis and every nonresonant phi_j:

    z=sum_(lambda_j!=k^2) <f_sep,phi_j>/(k^2-lambda_j) phi_j.

The H1 convergence follows from the H^-1 coefficient norm and the fixed-domain
bound sup_(lambda_j!=k^2) lambda_j^2/(k^2-lambda_j)^2<infinity. Resonant
coefficients are zero by(14.1), not discarded physical modes.

The generalized complete conormal is defined by Green's formula; f_sep has a
canonical H^-1 extension and acts on H1 extensions of smooth boundary tests.
For the original smooth test bar p, no trace ambiguity arises and

 <partial_nu+ z,bar p>_Gamma+
   -<partial_nu- z,bar p>_Gamma-
       = integral_Omega bar p f_sep=Delta_A^2.          (14.2)

The shell-outward normals give the displayed minus sign at the inner wall.
The identity follows by integrating Lz=f_sep against bar p; all volume terms
involving z cancel because Lbar p=0 and z has zero complete trace.

Thus the full positive separator value is paid by a NONZERO two-wall
complementary conormal. This is the same unavoidable response interface found
by A1 for a general resonant annihilator, now with an explicit actual-phase
source satisfying stronger angular cancellations. No vanishing or favorable
sign of that complementary wall load has been established. Claiming that
(14.1) alone excludes the original pair would omit precisely(14.2).

## 15. The actual high-phase load scale in H^-1

This checks the next domain transfer using the SAME original U and all actual
odd modes; it does not construct a different physical pair or free source.
Equip H^-1(Omega) with the dual of the gradient norm on H_0^1, and let G_D be
the full positive Dirichlet inverse of -Delta, as in accepted a47. Put
 M2=int_Omega rho^2 and E2=int rho^2|alpha|^2>0.
For each odd |m|>=3,

 F_m=rho exp(im arg U),   L F_m=-(m^2-1)f_m,
 ||F_m||_2^2=M2,
 ||grad F_m||_2^2=k^2 M2+(m^2-1)E2.                    (15.1)

The second identity follows from the polar gradient formula and
||grad rho||_2^2+E2=k^2 M2. All identities are almost-everywhere Sobolev identities;
F_m is Lipschitz in U and no interior or wall critical distribution is discarded.

An exact H^-1 identity is

 (m^2-1)^2 ||f_m||_(H^-1)^2
   =(m^2-1)E2-k^2 M2+k^4 <G_D F_m,F_m>_(L2).           (15.2)

Indeed the Riesz inverse for the gradient dual norm is G_D. Expand
||L F_m||_(H^-1)^2=<L F_m,G_D L F_m>; since
G_D L F_m=k^2 G_D F_m-F_m, the result is
||grad F_m||_2^2-2k^2||F_m||_2^2+k^4<G_D F_m,F_m>.
Insert(15.1). This proves(15.2), with no inverse of a resonant Helmholtz mode.
Because 0<=<G_D F_m,F_m><=M2/lambda_1, uniformly in m,

    |m| ||f_m||_(H^-1) -> sqrt(E2)>0.                  (15.3)

Thus the ACTUAL map from angular coefficients to Helmholtz loads,
 c -> sum_(m odd, |m|>=3) c_m f_m,
is compact from ell2 to H^-1: its finite-rank tails have operator norm bounded
by (sum_tail ||f_m||_(H^-1)^2)^(1/2)->0. The same series converges in L1 because
it equals A_x times the bounded phase synthesis in L2(A_x). The limits agree
as distributions. The map is injective by the positive angular Gram bound.
It therefore cannot be bounded below in H^-1, as already witnessed by the
unit coefficient vectors and(15.3).

This does NOT undo the bounded angular Gram inverse in Section13: that inverse
uses the strong actual L2(A_x) norm of the phase functions. It DOES prevent
silently transferring its bound to the H^-1 norm of their physical Helmholtz
loads. The exact domain change is now paid, with its rate1/|m|, on a family
built from one actual U rather than arbitrary manufactured inputs. No claim
of instability of the original physical scattering inverse is made.

## 16. New main-directed radial families: first exact formula

The preceding complete §§1–15 were preserved in
PROOF_FROZEN_BEFORE_RADIAL_20261013T042440Z.md before this continuation.
Main's04:25 FOLLOWUP requests two explicit regularized radial families and the
m=+/-1 channels without dividing by m^2-1. No fresh native submission.

For a real radial function F with F(0)=0 and integer m, on U!=0 put
 V_F,m=F(rho)exp(im theta), theta=arg U locally. Direct differentiation gives

 L V_F,m=exp(im theta)[
   F''(rho)|grad rho|^2+(rho F'(rho)-m^2 F(rho))|alpha|^2
   +k^2(F(rho)-rho F'(rho))
   +2im(F'(rho)-F(rho)/rho)grad rho.alpha].               (16.1)

The last mixed gradient term is retained. For fixed smooth regularizers with
F'(0)=c, the COMPLETE zero-extension formula also has

 c|a_R|[exp(im arg a_R)+exp(im(arg a_R+pi))] H^2|R
 +c|q|exp(im arg q)dS_-
 +c|r|exp(im(arg r+pi))dS_+.                             (16.2)

The remainder F(rho)e^(im theta)-c rho e^(im theta) has gradient O(rho)
near zeros if F(r)=cr+O(r^2); hence it adds no nodal or physical-wall delta.
Fixed-regulator volume terms are integrable by the full a47 amplitude measure
and |rho alpha|<=|grad U|. The full exceptional-set check will accompany the
specific smooth families, not be replaced by pointwise off-zero algebra.

Two separate smooth amplitude-cutoff profiles are
 H_R(u)=u^2/(1+u^2),      H_G(u)=1-exp(-u^2).
For a regulator epsilon>0 define the bulk and complementary layer radial
weights for EACH profile H:

 F_bulk(rho)=rho H(rho/epsilon),
 F_layer(rho)=rho[1-H(rho/epsilon)].                     (16.3)

Their slopes at0 are0 and1, respectively, and their sum is rho. For m=+1
these fields are U times a smooth function of |U|^2; for m=-1 they are the
corresponding multiples of bar U. At positive epsilon the bulk has ZERO
complete conormal on both physical walls; the layer retains exactly q,r
(or bar q,bar r), including their critical zeros.

For m=+/-1 let V_b,V_l denote these two fields. Define the Hermitian Dirichlet
form Q(v,w)=int grad v.grad bar w-k^2 int v bar w. The actual SAME-STATE identity
is

 Q(V_b,V_b)=Q(V_l,V_l)=-Q(V_b,V_l)
       =int rho^2 |grad H(rho/epsilon)|^2=:E_H(epsilon)>=0. (16.4)

No factor m^2-1 is divided. This follows by the ground-state transform for
hU, h real, and U=V_b+V_l in the full kernel (or bar U for m=-1). It is a signed
cross-energy identity, not an assertion that the forced residual vanishes.

The anticipated COMPLETE source-sensitive concentration law is

 E_H(epsilon)/epsilon -> c_H[
       ||q||_1+||r||_1+2int_R |a_R|],
 c_H=int_0^infinity u^2|H'(u)|^2du,
 c_R=pi/8, c_G=3sqrt(pi)/(8sqrt(2)).                     (16.5)

A positive radial primitive and the accepted full amplitude measure can pay
all critical strata in this limit; that proof and the possible correlation
with Delta_A/conormal fees are the next concrete steps. No opposite physical
bound is claimed from the first formulas.

### 16.1 Explicit forced m=+/-1 equations for the two profiles

Put u=rho/epsilon. For either profile H, with its derivatives taken in u,

 L V_bulk,+/-1=exp(+/-i theta)[
   (2H'(u)+uH''(u))|grad rho|^2/epsilon
   +rho uH'(u)(|alpha|^2-k^2)
   +/-2i uH'(u)grad rho.alpha].                        (16.6)

For the rational profile,
 2H_R'+uH_R''=2u(3-u^2)/(1+u^2)^3,
 uH_R'=2u^2/(1+u^2)^2.
For the Gaussian profile,
 2H_G'+uH_G''=2u(3-2u^2)exp(-u^2),
 uH_G'=2u^2 exp(-u^2).
The layer equation is the NEGATIVE of(16.6) in the open shell, since their sum
is U or bar U. The mixed imaginary term remains and the real radial-gradient
coefficient changes sign; neither complete forced equation has been made
homogeneous by using m^2-1=0.

For each fixed epsilon these m=+/-1 fields are smooth functions of U,bar U in
the closed shell, including every zero, because H_R(rho/epsilon) and
H_G(rho/epsilon) are smooth functions of S=|U|^2. The bulk field and its first
normal derivative vanish on both walls. The layer has zero value but the full
original conormal. Thus(16.1)-(16.2) also hold distributionally, with no unpaid
finite-epsilon interior singular term in these two channels.

The identity(16.4) is fully sesquilinear. Testing LU=0 by h^2 bar U for real
h=H(rho/epsilon) gives Q(hU,hU)=int S|grad h|^2 after taking the real part.
Since U itself is in the entire kernel, Q(hU,U)=0. Consequently
Q(hU,(1-h)U)=-Q(hU,hU) and Q((1-h)U,(1-h)U)=Q(hU,hU). Complex conjugation gives
the identical m=-1 conclusion. No positivity on the entire Helmholtz form is
assumed; the positivity is proved on these actual same-state scalar multiples.

### 16.2 Complete positive concentration proof, including critical strata

For either profile let w_H(u)=u^2|H'(u)|^2 and c_H=int_0^infinity w_H.
Define the scalar primitive

 beta_epsilon'(r)=int_0^(r/epsilon) w_H(u)du,
 beta_epsilon(0)=0.

Then 0<=beta_epsilon'<=c_H and
 beta_epsilon''(r)=epsilon^-1 w_H(r/epsilon).
For both displayed profiles, beta_epsilon(r) is an even smooth function of r
near0, beginning with a constant times r^6. Thus beta_epsilon(rho) is smooth in
U,bar U at EVERY interior zero, and has zero value and first derivatives on
both physical walls when extended by zero. Direct chain differentiation gives
on the full space, with all densities set to zero outside the shell,

 Delta beta_epsilon(rho)
   = beta_epsilon''(rho)|grad rho|^2
       +beta_epsilon'(rho)[rho|alpha|^2-k^2 rho].         (16.7)

This has no finite-epsilon wall or critical delta. The first density is
nonnegative and has uniformly bounded mass: test by1 near the complete shell
and use beta'<=c_H and rho|alpha|^2>=0 to obtain a bound c_H k^2 int rho.
For every smooth compact spatial test, beta_epsilon(rho)->c_H rho uniformly,
while beta_epsilon'(rho)->c_H at every nonzero point. Dominated convergence
uses the ALREADY COMPLETE integrable density rho|alpha|^2 from a47. Therefore

 beta_epsilon''(rho)|grad rho|^2 dx ->
   c_H[nu-rho|alpha|^2 dx]
   =c_H[2|a_R|H^2|R+|q|dS_-+|r|dS_+].                (16.8)

The positive uniform mass bound upgrades this to weak convergence against
continuous compact tests. Since beta_epsilon''|grad rho|^2 is exactly the
E_H(epsilon)/epsilon density, (16.5) follows. The constants are elementary:

 c_R=4 int_0^infinity u^4/(1+u^2)^4 du=pi/8,
 c_G=4 int_0^infinity u^4 exp(-2u^2)du
      =3sqrt(pi)/(8sqrt(2)).

This proof retains every interior zero and both physical-wall critical sets.
Their absence from the limiting positive measure is proved through(16.7) and
the complete accepted nu, not by deleting them. A nonzero phase-curl vortex
can still exist while carrying zero mass in this particular amplitude-layer
limit; the two kinds of defect have not been identified.

### 16.3 Two-profile same-state correlation and the preserved boundary source

Let V_R,V_G be the LAYER fields in either m=+1 or m=-1. Their mixed form is
real and nonnegative:

 Q(V_R,V_G)=int rho^2 grad H_R(rho/epsilon).grad H_G(rho/epsilon).

One can prove this by the same kernel test; its possible current term is
integral J.grad K(rho) for a smooth radial primitive K and is zero. The same
positive-primitive argument, now with
w_RG(u)=u^2 H_R'(u)H_G'(u)>=0, yields

 epsilon^-1 [Q(V_i,V_j)]_(i,j=R,G)
   -> B [[c_R,c_RG],[c_RG,c_G]],
 B=||q||_1+||r||_1+2int_R|a_R|,
 c_RG=4 int_0^infinity u^4 exp(-u^2)/(1+u^2)^2du.        (16.9)

This two-by-two matrix is strictly positive definite: it is the Gram matrix
of uH_R'(u) and uH_G'(u) in L2(0,infinity), and those two positive functions
are not proportional. B>0 since the actual conormal is nonzero on an open
wall patch. Hence this is a quantitative, signed SAME-STATE source correlation,
not merely two separate automatic Green identities.

It does not erase boundary fees. Pointwise |V_R|<=epsilon/2 and
|V_G|<=epsilon/sqrt(2e). Thus V_i->0 in H_0^1, while their COMPLETE conormals
remain q,r for m=+1 (bar q,bar r for m=-1). More precisely
Q(V_i,V_i)/epsilon->c_i B and ||V_i||_2=O(epsilon), so V_i/sqrt(epsilon) is
bounded in H_0^1, tends to zero in L2, and has the nonzero energy concentration
(16.8). The bulk fields tend to U or bar U in H_0^1 while having zero conormal.

For m=+1 define the actual signed source mu=q delta_Gamma- - r delta_Gamma+.
The zero-extended layer obeys EXACTLY

 L(1_Omega V_i)=1_Omega L V_i+mu.

Because its left side tends to zero STRONGLY in H^-1(R^3),

 1_Omega L V_i -> -mu in H^-1(R^3),
 1_Omega L V_bulk,i -> mu in H^-1(R^3).                 (16.10)

For m=-1 replace mu by its conjugate. In contrast L V_i->0 in the Dirichlet
H^-1(Omega) norm, because V_i->0 in H_0^1. The distinction is a genuine
boundary concentration and explains how all physical conormals survive.
No global source has disappeared by passing to the weaker interior domain.

The fixed separator from Section14 cannot read the leading layer fee as its
positive Delta_A: since f_sep is L1 and |V_i|=O(epsilon),
 |int conjugate(V_i) f_sep|<=C epsilon ||f_sep||_1.
These pairings vanish even after division by sqrt(epsilon), while the radial
energy converges to the source amplitude B. Thus(16.9) genuinely controls B
and its radial cross correlation, but supplies no independent bound on the
SAME complementary conormal fee Delta_A^2. That physical correlation remains
unproved; omitting(16.10) would falsely manufacture one.

## 17. Full angular source matrix realized by the two radial families

The positive radial concentration can retain phase as well as source magnitude.
This yields a concrete same-state source matrix. It does not by itself compare
that matrix with the separator's complementary conormal.

Write P=|alpha|^2, G=|grad rho|^2, K=grad rho.alpha. Define the COMPLETE positive
angular source measure W by

 int h(theta)dW(theta)
  =int_Gamma- |q|h(arg q)+int_Gamma+ |r|h(arg r+pi)
    +int_R |a_R|[h(arg a_R)+h(arg a_R+pi)].             (17.1)

Zero-amplitude points are assigned zero mass. Thus W_ell=int exp(i ell theta)dW
has W_0=B, and retains both physical walls and both sides of every regular
nodal sheet. In particular its even moments ADD the two original walls;
replacing that sum by the signed original Green row would change the object.

### 17.1 Weighted concentration lemma with its mixed-gradient fee

Let w(u) be any one of the real radial weights below, or its absolute value;
it is bounded near0, integrable on(0,infinity), has finite first moment and
decays O(u^-4) or faster at infinity. Put

 c_w=int_0^infinity w(u)du,
 b_epsilon''(r)=epsilon^-1 w(r/epsilon),
 b_epsilon'(0)=b_epsilon(0)=0,
 D_w(u)=u^-1 int_0^u v w(v)dv.

For each smooth circle function h, the exact general radial formula from
Section16, now applied to b_epsilon(rho)h(theta), gives

 L[b_epsilon(rho)h(theta)]
 =b_epsilon'' h G+(rho b_epsilon' h+b_epsilon h'')P
   +2D_w(rho/epsilon)h' K
   +k^2(b_epsilon-rho b_epsilon')h.                    (17.2)

There is no nodal or wall delta at positive epsilon: b_epsilon(r)=O(r^2),
its composed gradient is O(r), and the critical-set argument of Section5
applies. The possible nonsmooth absolute-value radial weight only makes
b_epsilon C^2, which is sufficient; it does not create a derivative jump.

The mixed term in(17.2) MUST be paid before taking the limit. Since
D_w(u)=O(u) at0 and O(1/u) at infinity,

 C_D=int_0^infinity |D_w(u)|^2/u du < infinity.

Apply the positive scalar-primitive argument of(16.7) to the nonnegative
weight |D_w(u)|^2/u. It gives the uniform bound

 int_Omega |D_w(rho/epsilon)|^2 G/rho <= C_D k^2 int_Omega rho.

For rho<delta, Cauchy-Schwarz therefore bounds the mixed integral by

 const [int_(rho<delta) rho P]^(1/2),

uniformly in epsilon. This tends to zero as delta goes to zero, because the
complete bulk measure rho P dx is integrable and gives no mass to Z. On
rho>=delta, D_w(rho/epsilon)->0 uniformly and K is integrable, so the remaining
mixed integral tends to zero. This proves, rather than assumes, that the
mixed-gradient fee vanishes in this particular scaling.

Now b_epsilon(r)->c_w r uniformly on the bounded range of rho,
b_epsilon'->c_w off Z, |b_epsilon'|<=int|w|, and
|b_epsilon|<=rho int|w|. Use(17.2), the full angular-amplitude identity(5.1),
and dominated convergence for rho P dx. The result, as a complex measure
against any continuous compact spatial test, is

 epsilon^-1 w(rho/epsilon) h(theta) G dx
  -> c_w {
       |q|h(arg q)dS_-
       +|r|h(arg r+pi)dS_+
       +|a_R|[h(arg a_R)+h(arg a_R+pi)]H^2|R } .        (17.3)

Uniform total variation follows by the same positive primitive with |w|.
Hence distributional convergence really does upgrade to this measure
statement. All critical loci are included through the established complete
angular-amplitude measure; none were discarded in the limiting argument.

### 17.2 Every finite radial/angular cross matrix and the +/-1 block

For i=R,G set K_i=1-H_i and

 V_(m,i)=rho K_i(rho/epsilon)exp(i m theta),  m an integer.

For m=+1 these are the smooth actual-U layers; for m=-1 they are their
conjugates. For other fixed m the function is Lipschitz and in H_0^1; the
full nodal source prescribed by Section16 is retained. Define the Hermitian
form linear in its first entry by
 Q(v,w)=int grad v.overline(grad w)-k^2 v overline(w).

The radial derivative of rho K_i(rho/epsilon) is
 t_i(u)=K_i(u)-u H_i'(u).
All its weighted L2 integrals below are finite. Elementary integration of
(u K_i K_j)' gives

 int_0^infinity t_i(u)t_j(u)du
   =int_0^infinity u^2 H_i'(u)H_j'(u)du=c_ij,           (17.4)

since u K_i(u)K_j(u) vanishes at both ends. Thus c_RR=pi/8,
c_GG=3sqrt(pi)/(8sqrt2), and c_RG is the positive integral in(16.9).

In the exact gradient expansion of Q(V_(m,i),V_(n,j)), the radial-radial term
is exp(i(m-n)theta)t_i t_j G. All phase-gradient terms vanish after division
by epsilon. Indeed

 epsilon^-1 int rho^2 K_i(rho/epsilon)^2 P
 =int [u K_i(u)^2]_(u=rho/epsilon) rho P ->0,            (17.5)

because the bracket is bounded and tends to zero for every fixed rho>0.
The mixed radial/phase terms vanish by Cauchy-Schwarz, using(17.5) and the
bounded normalized radial energy from(17.3). The mass term also vanishes,
since |rho K_i|<=const epsilon. Therefore(17.3)--(17.4) prove the FULL limit

 epsilon^-1 Q(V_(m,i),V_(n,j)) -> c_ij W_(m-n).         (17.6)

This is not a division by m^2-1, and includes m=+1 and m=-1 simultaneously.
In those two channels the source factor is exactly

 S_source = [[B,W_2],[conjugate(W_2),B]],
 W_2=int_Gamma- q^2/|q|+int_Gamma+ r^2/|r|
       +2int_R a_R^2/|a_R|.                           (17.7)

Its eigenvalues are B+|W_2| and B-|W_2|. Both are STRICTLY positive for the
actual original field. Equality |W_2|=B in the integral triangle inequality
would make exp(2i arg q) constant almost everywhere on every nonzero inner
wall patch. Continuity then makes arg q constant there modulo pi, and on a
connected sufficiently small patch actually constant. This contradicts the
accepted actual-conormal phase obstruction in ccec, proof Section5, used
already in Section12. Thus

 B-|W_2|>0.                                           (17.8)

Consequently the entire four-by-four limit for the two profiles and the two
conjugate channels is the positive definite tensor product C_profile tensor
S_source. It is a strict, quantitative, SAME-STATE correlation of the complete
original sources, including regular nodal sources. In particular no real
rotation of the actual U can make all these concentrated energies zero.

More generally [W_(m-n)] on any finite distinct set of integer m is strictly
positive definite. A nonzero trigonometric polynomial cannot vanish on a
phase interval. Such an interval with positive W density is present on an
actual noncritical wall submersion patch: the nonconstant smooth conormal
phase has nonzero tangential derivative somewhere, and |q|>0 there. The
coarea change of coordinates supplies a strictly positive lower density on
a smaller interval. This proves every finite assertion, but does NOT give
a positive lower bound independent of the number of angular modes or full
circle support for W. The infinite angular inverse in Section13 concerned
the different BULK measure A and is not transferred to W.

First remaining arrow: (17.8) and the finite complete source matrices are
positive actual-state restrictions. They still provide no comparison between
the complementary source of f_sep and this original source Gram. In particular
one may not identify W with a conormal Gram for the auxiliary z or use its
positive eigenvalue to set the z conormal to zero. No such identification or
original-pair exclusion is claimed.

## 18. Conditional phase mean: full-source equation and positive source variance

There is a further exact correlation involving the separator's Delta_A and the
ORIGINAL source measure. It makes its remaining indefinite bulk term explicit;
it does not set the auxiliary complementary conormal to zero.

Let v be any smooth solution Lv=0 on the complete closed shell. The intended
choice is v=p-e_* from Section14, so v=p on both physical walls. Let
 M=phase_*(rho dx), A=phase_*(rho P dx)=a(theta)dtheta,
 c_v(theta)dtheta=phase_*(v rho P dx), F_v=c_v/a.
The Radon--Nikodym density c_v exists and |c_v|<=||v||_infinity a. Initially
F_v is just the conditional mean P_T v from Section12. Define the complex
source measure W_v on the circle, with the same actual spatial realization
as W, by

 int h dW_v
  =int_Gamma- v |q|h(arg q)+int_Gamma+ v |r|h(arg r+pi)
   +int_R v |a_R|[h(arg a_R)+h(arg a_R+pi)].            (18.1)

Its total variation is at most ||v||_infinity B. For v=p-e_* its physical-wall
coefficients are exactly the original plane p, while its regular-nodal
coefficients are p-e_*; the latter must not be replaced by p or dropped.

Pair the COMPLETE angular-amplitude identity with v. Green's formula gives
zero because Lv=0; equivalently use any smooth extension of v solely as a
test of the compactly supported distribution. This is not an analytic
continuation of a shell eigenmode outside its domain. The result is

 c_v''+c_v=-W_v,
 a''+a=k^2 M-W.                                       (18.2)

These are circle distribution identities. Their m=+/-1 coefficients assert
exactly the complete resonant source compatibilities; no division by the
zero multiplier is made. All other coefficients include both walls and the
nodal source in(18.1).

### 18.1 The conditional mean has an actual Lipschitz representative

The right sides of(18.2) are finite measures. Hence a and c_v have first
derivatives of bounded variation and are Lipschitz on the circle. One direct
proof is to integrate their second-derivative measures once and choose the
constant so the resulting periodic first derivative has mean zero. The
continuous representative agrees with the already established density.
Moreover

 ||a''||_TV <= k^2 M_0+B+A_0=2k^2 M_0,
 ||c_v''||_TV <= ||v||_infinity(B+A_0)
                  =||v||_infinity k^2 M_0.

A periodic first derivative of mean zero has sup norm no larger than half
its total variation; for the complex derivative apply this to its projection
onto the direction of any given value. Section13 gives
 a>=a_min=E2/(2pi Rmax)>0.
Consequently F_v=c_v/a is Lipschitz and, for example,

 ||F_v'||_infinity
   <= (3/2)||v||_infinity k^2 M_0/a_min.                (18.3)

This supplies a single continuous boundary-phase representative for the
conditional mean. It was not assumed in the Section12 closure proof. It
also makes every trace of F_v in the following source variance well defined,
including the two different phase values on the two sides of a nodal sheet.

### 18.2 Exact positive original-source variance containing Delta_A

Define, with all spatial contributions shown,

 V_W(v,F)=int_Gamma- |q| |v-F(arg q)|^2
          +int_Gamma+ |r| |v-F(arg r+pi)|^2
          +int_R |a_R|[|v-F(arg a_R)|^2
                        +|v-F(arg a_R+pi)|^2] >=0.    (18.4)

Test the first equation of(18.2) with conjugate(F)=conjugate(c_v/a).
Integration by parts and the second equation give

 2int a |F'|^2-int a |F|^2-k^2 int |F|^2 dM
   =2Re int conjugate(F)dW_v-int |F|^2 dW
   =int |v|^2 dW_spatial - V_W(v,F).                   (18.5)

Here W_spatial denotes exactly the wall and two-sided nodal realization in
(18.4), not an assumed single-valued v as a function of phase. To justify
this calculation at the stated regularity, approximate the Lipschitz F
uniformly and in W^(1,2) by smooth periodic functions. The finite measures
in(18.2) pass under uniform convergence, and the ordinary derivative terms
pass in L2. The product rule with a'' is therefore legitimate.

Independently, L v=0 implies
 Delta |v|^2=2|grad v|^2-2k^2|v|^2.
Testing the COMPLETE amplitude measure against |v|^2 yields

 int |v|^2 dW_spatial
   =2int_Omega rho |grad v|^2-k^2 int_Omega rho |v|^2
       -int_Omega |v|^2 dA_x.                         (18.6)

Conditional orthogonality gives
 D_v^2=int |v-F(theta)|^2 dA_x
      =int |v|^2 dA_x-int a |F|^2.
Combining(18.5)--(18.6), with no unrecorded boundary term, gives

 D_v^2+V_W(v,F)
  =2[int_Omega rho |grad v|^2-int_circle a |F'|^2]
    -k^2 int_Omega rho[|v|^2-|F(theta)|^2].             (18.7)

For the ACTUAL minimizing v=p-e_* from Section14, D_v^2=Delta_A^2>0.
Thus(18.7) is an original-state correlation directly containing the desired
positive gap, together with a nonnegative complete original-source variance.
It yields the explicit necessary upper bound

 Delta_A^2 <=
  2[int rho |grad(p-e_*)|^2-int a |F'|^2]
    -k^2 int rho[|p-e_*|^2-|F(theta)|^2],               (18.8)

and contains no auxiliary z or unknown z conormal. All quantities are computed
from the SAME actual U, its full shell eigenspace and the fixed original p.
No rank or resonance has been discarded.

This is still not the missing incompatible bound. The displayed difference
of bulk gradient energies, and the displayed mass difference, have no proved
sign sufficient to violate(18.8). In particular conditional expectation in
L2(A_x) does NOT imply contraction for the different rho-weighted gradient
norm. Assuming that contraction with the opposite sign would manufacture the
original-source separation. Equation(18.7) records the exact positive source
fee that such a proposed contraction must pay.

## 19. Local interior phase-current regularity via analytic principalization

THIS SECTION introduces an external analytic-resolution dependency, separately
from the accepted a47/e1a entrances above. It is a new helper candidate and
must be verified with that external reference before reuse. It is LOCAL ON
COMPACT SUBSETS OF THE OPEN SHELL. Smooth physical walls are not thereby made
analytic, and no uniform bound up to their critical sets follows.

The useful first formula is this. Resolve the real-analytic nonnegative
function S=(Re U)^2+(Im U)^2 near a compact interior set. In each resolved
chart write

 S o pi =m(y)^2 h(y), U o pi=m(y)V(y),
 m a real coordinate monomial, h=|V|^2>0.

Then the pulled-back phase form is the SMOOTH closed form
 beta=Im(dV/V), because the logarithmic derivative of the real monomial has
zero imaginary part. On the diffeomorphic complement of the divisor,

 |alpha(pi(y))| |det Dpi(y)|
    <= |beta(y)| |adj Dpi(y)|.                         (19.1)

Thus the cofactor, rather than the inverse Jacobian alone, is the quantity
that enters the L1 estimate. A proper finite resolution over a compact set
has bounded smooth cofactors and finitely many relatively compact charts.
Formula(19.1) gives alpha in L1_loc in the OPEN shell. It does not assert
L1 control on the entire shell closure.

External input under inspection: Bierstone--Milman, Invent. Math.128 (1997),
207--302, Theorem1.10 with Remark1.8, the Jacobian normal-crossing clause,
and the noncompact analytic extension at the end of Section13. The paper's
published PDF is retained under this actor's literature/papers. Full proof
and exact oriented-cut boundary accounting are being written below; the
resolution space cannot simply be treated as a closed oriented manifold,
because that would falsely erase the vortex current.

### 19.1 External entrance and the orientation accounting

The external input is analytic principalization, not a theorem about this
scattering problem. The published Bierstone--Milman paper explicitly includes
real-analytic spaces in(0.1)(2). Theorem1.10 and Remark1.8 principalize the
finite-type ideal (S), with the Jacobian divisor also in normal-crossing form;
Section13 supplies the relatively compact/local-finiteness version. Thus over
a relatively compact neighborhood W of any given compact K subset Omega we
may use a proper composition pi of finitely many smooth-center blowings-up,
isomorphic away from Z, such that S o pi is a monomial times a nonzero unit.

Because S o pi is a sum of TWO SQUARES of real-analytic functions, every
coordinate exponent in that monomial is even. To see this directly, along a
coordinate divisor the order of a sum of real squares is twice the smaller
of the two vanishing orders; their leading squares cannot cancel as analytic
functions on the divisor. Divide successively by these coordinate powers.
It follows that each pulled-back component is divisible by the half monomial
m, and after division the sum of their squares is the positive unit h.
This proves U o pi=m V, |V|^2=h>0, used in(19.1).

One can now cut the resolved real manifold along every normal-crossing
divisor. In a chart this replaces each coordinate crossing by its two closed
half-coordinate charts; their interiors have the same total multiplicity one
as the complement of the divisor. The orientation pulled back from W\Z
extends to each resulting manifold-with-corners chart, and the charts glue.
The resulting proper map Pi: Mbar -> W is one-to-one off the divisors. Its
boundary lies over Z. This is the elementary final-divisor version of the
real oriented blowings-up described, with orientation proof, by Belotto da
Silva--Rifford, arXiv:1608.04122v1, Section5.2 and Lemma5.3. Their Section5.3,
including Proposition5.4 and Theorem5.6, explains how the principalization
sequence can itself be lifted to such real blowings-up. That whole relevant
Section5.1--5.3, including its proofs, was read here.

The local forms beta=Im(dV/V) agree on overlaps: local real monomial
factors have real nonzero transition quotients off the divisor, whose
logarithmic derivatives have zero imaginary part; equality extends smoothly
to the divisor. Hence beta is a global smooth CLOSED one-form on Mbar.
It is not a reason for the pushed-down phase current to vanish: Mbar HAS A
BOUNDARY, whose orientation is fixed by the interior orientation.

For every smooth compactly supported one-form eta on W, the cofactor estimate
makes all integrals below finite and change of variables gives

 <d alpha,eta> := int_W alpha wedge d eta
   =int_Mbar beta wedge d(Pi^* eta)
   =-int_boundaryMbar beta wedge Pi^* eta.             (19.2)

The last sign follows from d(beta wedge Pi^*eta)=-beta wedge d(Pi^*eta).
All faces over every higher-order critical zero are retained in the last
integral. Contributions over a regular real nodal sheet cancel because alpha
extends smoothly there after removing its real defining factor. Artificial
chart boundaries cancel; the compact support of eta pays the outer boundary.
No angular phase branch is chosen globally.

### 19.2 Uniform finite mass of the original interior regulator

There is also a direct, quantitative compact-set bound for the ORIGINAL
regulator in Section2. On a resolved chart put

 F_epsilon=m^2 h/(m^2 h+epsilon^2).

Then
 Pi^*alpha_epsilon=F_epsilon beta,
 Pi^*(d alpha_epsilon)=dF_epsilon wedge beta.           (19.3)

On every relatively compact chart, h has positive lower and upper bounds
and bounded derivatives. On a positive half-chart m=product y_j^(b_j),

 partial_j F_epsilon
  =F_epsilon(1-F_epsilon)[2b_j/y_j+partial_j log h].    (19.4)

The logarithmic-unit part is uniformly integrable. For b_j>0, fix all other
coordinates and put v=y_j^(2b_j) product_(l!=j)y_l^(2b_l)/epsilon^2.
Bounds for h give F(1-F)<=C v/(1+v)^2, and hence

 int_0^L [2b_j/y_j] F_epsilon(1-F_epsilon)dy_j
      <= C int_0^infinity dv/(1+v)^2=C.

If b_j=0 there is no monomial term. Zero values of the other coordinates
are harmless measure-zero slices; the estimate extends to them by a limit.
Thus ||dF_epsilon||_L1 is bounded independently of epsilon on each chart.

For two-forms in three dimensions, multiplication by |det DPi| times the
second exterior power of DPi^(-1) consists of FIRST-ORDER minors of DPi.
These are smooth and bounded on the same charts. Apply this change-of-variables
identity to(19.3), and use the bounded beta and the finite compact covering.
It proves, for every K compactly contained in Omega,

 int_K |alpha| < infinity,
 sup_(0<epsilon<=1) int_K |d alpha_epsilon| < infinity. (19.5)

Since alpha_epsilon=[S/(S+epsilon^2)]alpha off Z and Z has zero volume,
alpha_epsilon->alpha strongly in L1_loc by dominated convergence. Consequently

 d alpha_epsilon -> T=d alpha

weakly as vector-valued measures on every compact interior set. Uniqueness of
the distributional limit and the uniform mass bound show convergence of the
WHOLE regulator family, not merely of a selected subsequence. Moreover dT=0.
At a regular analytic nodal sheet U=t A with A nonzero, alpha=Im(dA/A) extends
smoothly and is closed. Therefore T is supported on Z\R, with every remaining
critical stratum included by(19.2). This supplies an actual locally finite
current realization of the previously purely regulated interior defects.

The quantitative constants in(19.5) depend on the compact set and its
resolution charts. They are NOT uniform as K approaches Gamma_- or Gamma_+.
Therefore this local result must not be used to replace the complete q/r
collar regulator of Section3 by a globally finite boundary current. The latter
entrance, and any unrestricted trace on a specially tangent two-chain, remain
separate questions. Integer rectifiability is also not silently inferred only
from the finite-mass bound; that additional identification is considered
separately below.

External references for Section19 only (new, unverified use):
- E. Bierstone and P. D. Milman, "Canonical desingularization in characteristic
  zero by blowing up the maximum strata of a local invariant", Invent. Math.
  128 (1997),207--302; Theorem1.10, Remarks1.8/1.18, real-analytic category(0.1),
  and Section13. Published text:
  https://www.mahalex.net/teaching/seminars/gabber/Bierstone-Milman%20Canonical%20desingularization%20in%20characteristic%20zero.pdf
  The arXiv record alg-geom/9508005v2 is only the earlier first-chapter version;
  it is NOT represented here as the entire published proof.
- A. Belotto da Silva and L. Rifford, "The Sard conjecture on Martinet surfaces",
  arXiv:1608.04122v1 (2016), Sections5.1--5.3, Lemma5.3/Proposition5.4/Theorem5.6;
  later Duke Math. J.167 (2018),1433--1471. Version actually read:
  https://arxiv.org/abs/1608.04122v1 .
These authors' resolution results are external mathematical inputs, not
accepted project facts or a uniqueness result. The cofactor/current argument
(19.1)--(19.5) is the application developed in this helper manuscript.
