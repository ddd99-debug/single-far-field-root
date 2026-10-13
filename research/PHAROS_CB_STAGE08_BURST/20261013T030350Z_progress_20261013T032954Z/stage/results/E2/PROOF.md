# E2 — complete regulated phase pairing, critical wall charge, and angular source moments

**Exploratory mathematical candidate, not an accepted fact. No native submission.**
First actual formula (2.1) was saved immediately, before the source synthesis and
before the 03:12:31 clock read. This is its expanded single principal body.
Immutable hard stop: 2026-10-13T03:33:50.871359Z.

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
checking and physical-source consumer work within the unchanged hard stop.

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
