# Actual-direction curvature: optical completion and a complete predictor defect

Status: **AUTHOR / UNVERIFIED**. Worker max2, first W4 probe, 2026-10-24.
No fact submission or independent review has been run. There are no accepted
project fact predecessors. All historical interfaces below are explicit,
scoped external premises, not newly accepted facts.

The new estimate pays the optical-normal component of the actual finite
realization error from the inherited optical reserve. The remaining price is
an orthogonally projected, source-dependent forward defect. An exact finite
resolvent certificate for that defect retains the original load and all
operator correlations. The same fixed body also supplies a diagnostic showing
why the remaining tangential curvature cannot be bounded uniformly just by
the observed first response. No actual quarter-target pair has yet been shown
to pass the new defect test or the geometric budget.

## 1. Fixed input and hypotheses

The body throughout is the actual D0 = D_W2,new, with the fixed B, k > 0,
d in S2, original coefficient-one plane p(x)=exp(ik d.x), frozen finite n and
positive h, complete own exterior, every fluid channel and every angular
mode. Material normals point into the fluid; all boundary integrals use
physical area. No original source formula is applied on a new body.

Write Gamma = boundary D0, q = partial_nu U_D0, q_B=partial_nuB U_B,
and let E = E_D0^+ be the
complete outgoing Dirichlet solver with same-normal DtN Lambda. For a
scattered/outgoing field w, its FF4 amplitude is defined by
w(R omega) = exp(ikR) F_w(omega)/(4 pi R) + O(R^-2).
For a real normal graph rho, let H_rho be the fixed linear tubular extension
of rho nu, supported inside B and |x|<44/k, and Psi_rho=Id+H_rho.

Use the real Hilbert structures on the original complex spaces

    X = H2({50/k < |x| < 52/k}) direct-sum H2(S2),
    Y = H2({46/k < |x| < 54/k}) direct-sum H2(S2).

The inner products are the real parts of the original complex inner products;
the norms are unchanged. Restriction Y to X has norm at most one. The far-field
L2 norm is bounded by either observation norm. Let

    R0 = Obs(U_B - U_D0),  e = ||R0||X > 0,
    V = the fixed B ordinary wall response,  v = ||V||X > 0,
    W = Obs E_B^+(i q_B),  m_B = integral_boundaryB |q_B|^2 dS,
    C_W >= ||W||Y,  gamma = k/(16 pi^2).

The already inherited optical reserve is

    gamma e C_W / m_B <= 1/512.                         (1.1)

The exact historical forward interfaces used here are:

1. On each real graph path in the paid analytic/safety neighborhood, the
   original physical field is the solution of the complete pulled weak
   problem in section 3 below. Its inverse is analytic. The fixed observation
   map is bounded into Y. W2 section 1 and W3 author001 section 1 give these
   constructions; they retain the original load, metric, mass and radiation.
2. Full FF4 Green identities give the single-body optical law
   Im F_D(d) = gamma ||F_D||L2(S2)^2 and, for arbitrary outgoing data f,
   ell_D(Obs E_D^+ f) = Im integral f conjugate(q_D) dS, where

       ell_D(Z) = Im F_Z(d)
                  - 2 gamma Re integral F_Z conjugate(F_D) d omega.

   Here F_D is the scattered far field of the original unit-plane problem.
   The functional is defined on the whole observation product, because
   evaluation at d is continuous on H2(S2). See the exact a29 source,
   statement section 2 and proof section 2, and W3 author001 section 2.
3. The exact ordinary graph second derivative at D0 is

       H_phi := D2 O(0)[phi,phi]
         = Obs E[H q phi^2 + 2 phi Lambda(q phi)],       (1.2)

   where H = div_Gamma nu and O(rho) = Obs(U_Psi_rho(D0) - U_D0).
   W2 section 3 derives (1.2) from the actual zero-wall trace.
4. Only section 7 additionally uses the complete fixed-body DtN statement
   Lambda in Psi1_cl with principal symbol -|xi|_g, including all lower
   terms and the full exterior smoothing correction. Its precise historical
   construction is repaired N37 sections 6a-6d. The separated physical-area
   Poisson/FF4 kernels, with Y-valued source derivatives, are W2 section 2.

M2 and M3 below denote the inherited upper bounds for the second and third
Fréchet derivatives of O into Y, divided by the product of the C1 norms of
their graph directions, throughout the same analytic ball. They are the
complete fixed-load forward constants from W2 (1.6), not values inferred
from a successful update.

These hypotheses are available at D0 only in the historical evidence scope
locked by W3 SUBMITTED_STATEMENT and its public review. Neither that review
nor this manuscript revalidates the original six-root/source existence.

Fix a smooth real supported pair (phi,r) on the actual nonzero-q patch, with
integral_Gamma r dS = 0, and put

    K = Obs[E(q phi) + (i/4) E(r/conjugate(q))].

Whenever the target condition is used, it means the concrete condition

    ||R0 + K - e V/(4v)||Y <= 3e/128.                   (1.3)

It follows directly that

    ell(K) = 0,  ||K||X <= kappa e,
    ell := ell_D0,  kappa = 163/128.                    (1.4)

Indeed the two boundary pairings are respectively the imaginary part of
integral |q|^2 phi and (1/4) integral r. The norm bound in (1.4) is the
triangle inequality in X. Existence of an ordinary-only target pair, r = 0,
is not assumed or proved. For r != 0, no bound on the separate ordinary
response is inferred from the bound on their sum K.

## 2. Optical completion of a finite, projected realization error

Let ell-sharp be the Riesz vector of ell on real Y, and define

    zeta = ell-sharp / ||ell||_(Y*)^2,
    Pi Z = Z - ell(Z) zeta.

These definitions are valid since ell is nonzero, as proved below. Pi is the
orthogonal projection onto ker ell, with norm one. The vector zeta is only
an observation-space vector. It is not an auxiliary physical field, an
additional illumination, a boundary control or a replacement for any solver.

The original reserve gives a quantitative bound without an inverse-control
constant. Since F_B - F_D0 = F_R0,

    ell(W) = m_B + 2 gamma Re integral F_W conjugate(F_R0)
           >= m_B - 2 gamma C_W e >= (255/256) m_B.

Consequently

    ||zeta||Y = 1/||ell||Y* <= 256 C_W/(255 m_B),
    gamma e ||zeta||Y <= 1/510.                         (2.1)

Consider any continuous, legal physical path D(u), 0 <= u <= 1, starting
at D0, with all material inside |x|<44/k, original incidence and continuous observation
O_u = Obs(U_D(u) - U_D0). Let lambda(u) be continuous, lambda(0)=0,
and 0 <= lambda(u) <= a <= 1, where a > 0. Define its complete error

    E_u = O_u + lambda(u) K,  Z_u = Pi E_u.

**Optical completion estimate.** If the concrete projected error satisfies

    sup_(0<=u<=1) ||Z_u||Y <= a e/160,                  (2.2)

then, throughout that same path,

    ||ell(E_u) zeta||Y <= a^2 e/256,
    ||E_u||Y <= a e sqrt(89)/1280 < a e/128.             (2.3)

This estimate consumes whole-path legality and continuity; it does not
establish them. In particular (2.2) only at the endpoint is insufficient
for the small-root selection in the proof.

**Proof.** Subtract the two single-body optical laws. All scattered cross
terms are kept, giving the exact finite identity

    ell(O_u) = gamma ||F_Ou||L2^2.

Together with ell(K)=0, this gives c(u):=ell(E_u)>=0 and

    E_u = Z_u + c(u) zeta,
    c(u) = gamma ||F_(-lambda(u) K + Z_u + c(u) zeta)||L2^2. (2.4)

Set b = ||zeta||Y and m = a e(kappa+1/160). Then m < 4ae/3, and

    c(u) <= gamma (m + b c(u))^2,
    z := gamma b m <= 2a/765 < 1/128.                   (2.5)

The quadratic polynomial gamma b^2 c^2+(2z-1)c+gamma m^2 is nonnegative
at c(u). Its two positive roots are

    c_+/- = [1-2z +/- sqrt(1-4z)]/(2 gamma b^2).

Since c(0)=0 and c is continuous, it cannot cross the open interval
(c_-,c_+), where this polynomial is negative. Thus c(u)<=c_- for every
u. Rationalizing and using sqrt(1-4z)>=1-4z gives

    c_- = 2 gamma m^2/[1-2z+sqrt(1-4z)]
         <= gamma m^2/(1-3z) <= (128/125) gamma m^2.

Apply (2.1) and m < 4ae/3:

    b c(u) <= [2048/573750] a^2 e < a^2 e/256.

The last strict comparison is 524288 < 573750. Orthogonality yields

    ||E_u||_Y^2 = ||Z_u||_Y^2 + c(u)^2 b^2
       <= a^2 e^2(1/160^2 + a^2/256^2)
       <= a^2 e^2 89/1280^2.

Since 89 < 100, (2.3) follows. This proof never assumes the full error
bound it establishes. The scalar barrier selects the physical branch from
the known initial field. End of proof.

For a pure ordinary path rho=t phi with r=0, the stronger hypothesis
||Pi[O(t phi)+t K]||Y <= t^2 e/160 for all 0<=t<=1 implies

    ||O(t phi)+t K||Y <= t^2 e sqrt(89)/1280.             (2.6)

To obtain (2.6), apply the same barrier on each prefix 0<=s<=t. Its
lambda is at most t and its projected error at most t^2 e/160. The proof
still gives c(t)b<=t^2 e/256, and orthogonality gives the displayed result.

At the infinitesimal level, differentiation of the same exact optical law
gives the useful identity

    ell(H_phi) = 2 gamma ||F_(Obs E(q phi))||L2^2.        (2.7)

It can also be checked in (1.2): the Hq phi^2 term has real q pairing,
and outgoing energy evaluates the other term. Formula (2.7) fixes only
one real component of H_phi. Section 7 shows a concrete reason that it
does not price the remaining component.

## 3. Complete finite predictor defect, before norm splitting

All constructions in this section are on the same complete reference
O45 = B_(45/k) minus closure D0 and weak space

    Vw = {u in H1(O45;C): u|Gamma=0}.

The symbol Vw is unrelated to the fixed observation V in section 1.
Fix the W2 linear tubular extension H_rho, identity near S45, and put

    F_rho = I + D H_rho, j_rho = det F_rho,
    C_rho = j_rho F_rho^-1 F_rho^-T,
    A_rho[u,z] = integral_O45 (C_rho grad u.grad conjugate(z)
                              - k^2 j_rho u conjugate(z))
                  - <Lambda45^+ Tr u, Tr z>,
    f[z] = <partial_R p - Lambda45^+ p, Tr z>.

The sphere operator contains every outgoing multiplier. The load f is
the original unit-plane load and is independent of rho. Let S0=A0^-1,
u0=S0 f and Cobsop:Vw->Y be the fixed trace/outgoing observation map,
so O(rho)=Cobsop(u_rho-u0). Put C_Pi=||Pi Cobsop|| <= ||Cobsop||.

For a specified graph rho in the same complete inverse ball, set

    Delta_rho = A_rho-A0,  A1[rho] = DA(0)[rho],
    T_rho = S0 Delta_rho,  ||T_rho|| <= theta_rho < 1,
    u1(rho) = -S0 A1[rho] u0,
    d_rho = (Delta_rho-A1[rho])u0 + Delta_rho u1(rho),
    z_rho = S0 d_rho.                                   (3.1)

A permissible theta_rho is the already paid Neumann bound, at most 1/4
in the inherited ball. A sharper complete-operator bound may also be used.
All quantities in (3.1) use fixed-body solves with S0, the given graph and
its exact coefficient matrices. None is defined as the cost of a future
successful update.

Applying A_rho to the linear predictor u0+u1(rho) gives exactly f+d_rho.
Therefore

    O(rho)-DO(0)rho
       = -Cobsop (I+T_rho)^-1 z_rho.                    (3.2)

The cancellation in d_rho is essential. For example, let G=D H_rho,
J1=tr G and C1=(tr G)I-G-G^T. For a weak test z,

    d_rho[z] = integral (p_rho.grad conjugate(z)
                         + s_rho conjugate(z)),
    p_rho = (C_rho-I-C1)grad u0 + (C_rho-I)grad u1(rho),
    s_rho = -k^2[(j_rho-1-J1)u0 + (j_rho-1)u1(rho)].    (3.3)

In the standard H1 norm, ||d_rho||Vw* is at most
(||p_rho||L2^2+||s_rho||L2^2)^(1/2). This forms the signed load before
estimating it. The full weak domain, mass term and all near fields remain.
Neither u0 nor u1 is replaced by ||S0|| times unrelated data norms.

For any prescribed integer J>=0 define the finite vector and tail bound

    V_J(rho) = Pi Cobsop sum_(j=0)^J (-T_rho)^j z_rho,
    t_J(rho) = C_Pi ||T_rho^(J+1) z_rho||Vw/(1-theta_rho).

The exact finite geometric-series identity applied to (3.2) gives

    ||Pi[O(rho)-DO(0)rho] + V_J(rho)||Y <= t_J(rho),
    ||Pi[O(rho)-DO(0)rho]||Y
                          <= ||V_J(rho)||Y+t_J(rho).     (3.4)

No nonlinear physical solve at rho is required to form the right side:
each power of T_rho is one further application of the same S0 to the
known coefficient defect. Correlations are retained in the visible finite
sum and in T_rho^(J+1)z_rho before the tail norm is taken. The tail cannot
be deleted merely because Pi Cobsop z_rho happens to be small.

This is a finite certificate, not a numerical evaluation. No certificate
in (3.4) has yet been evaluated for max's quarter-target pair.

## 4. Ordinary direction: a finite second-order price and its recoupling term

Assume r=0 and that the straight graph t phi, 0<=t<=a<=1, lies in the
complete analytic and geometrically paid ball. Set

    A1 = DA(0)[phi],  A2 = D2 A(0)[phi,phi],
    w1 = -S0 A1 u0,
    z2 = S0[(A2/2)u0 + A1 w1],
    Delta_t = A_(t phi)-A0,  T_t = S0 Delta_t.

For t>0 form exact coefficient divided differences

    D2_t = (Delta_t-t A1)/t^2,
    D3_t = (Delta_t-t A1-t^2 A2/2)/t^3,
    w_t = S0[D3_t u0 + D2_t w1],
    chi_t = S0[(Delta_t/t)z2 - D3_t u0 - D2_t w1].       (4.1)

At t=0 use their continuous limits. These limits exist because the matrix
functions det F and det(F)F^-1F^-T are analytic on the complete inverse
ball: D2_0=A2/2 and D3_0=D3 A(0)[phi,phi,phi]/6. The terms in chi_t must
be combined as written. Uniform bounds for them may be obtained from the
actual rational coefficient matrices and the fixed fields u0,w1,z2, with
finite coefficient derivatives and the original weak inverse. No field on
an unknown future material appears.

Substitution into (3.1) gives z_(t phi)=t^2 z2+t^3 w_t. The resolvent identity
then gives the exact finite formula

    O(t phi)+t K
       = -t^2 Cobsop z2 + t^3 Cobsop(I+T_t)^-1 chi_t.    (4.2)

Indeed chi_t=(T_t/t)z2-w_t, which proves (4.2) by multiplying by I+T_t.
This retains the recoupling of the initially unobserved second-order
state into the observation through T_t.

Let theta_*<1 be any paid upper bound for ||T_t|| on the segment. Define
the independently specified forward price

    B_dir(a,phi) = ||Pi Cobsop z2||Y
          + a C_Pi/(1-theta_*) sup_(0<=t<=a) ||chi_t||Vw. (4.3)

Then

    ||Pi[O(t phi)+t K]||Y <= t^2 B_dir(a,phi).            (4.4)

The supremum in (4.3) is over explicit coefficient expressions on a
specified compact interval, acting on three fixed reference fields. It is
not a supremum over successful controls. An interval enclosure using the
finite matrix derivatives also suffices. The finite certificates (3.4)
can improve (4.3) further. One can retain the smaller of these valid
projected bounds and the inherited whole-ball bound (M2/2)||phi||C1^2.

The leading term obeys H_phi=-2 Cobsop z2 and, by (2.7),

    ell(Cobsop z2) = -gamma ||F_K||L2^2,
    ||Pi Cobsop z2||_Y^2
        = ||Cobsop z2||_Y^2 - gamma^2 ||F_K||L2^4 ||zeta||_Y^2. (4.5)

Thus the paid optical component has been removed exactly. The concrete
new ordinary sufficient test at unit weight is

    B_dir(1,phi) <= e/160,                              (4.6)

in addition to the actual graph/ambient budget and legality. Equations
(4.4), (2.6) then give the full ordinary implementation error <e/128.
There is no carrier, frequency selector, amplitude delta, or cone background
on this r=0 realization branch.

Equation (4.6) has not been established for a target-accurate ordinary phi.
The new price is not asserted automatically smaller than every old full
norm bound. It tests a more specific source/trace cancellation; taking the
minimum with the old bounds never invalidates an existing certificate.

## 5. Nonzero phase: retain the complete mixed error

Assume r!=0. Keep the W3 actual homogeneous phase construction, all
cross-carrier terms, full Lambda, physical mean zero and finite higher-order
prices. More precisely, put rbar=r/e, let hbar_N be its constructed finite
real sum of supported phase profiles, and use the single full compensator

    gbar_N = H hbar_N^2 + 2 hbar_N Re[Lambda(q hbar_N)/q].

Supported quotients are extended by zero. With Wbar_N=DO(0)hbar_N and
Zbar_N=DO(0)gbar_N+D2O(0)[hbar_N,hbar_N], the inherited complete bounds are

    ||Wbar_N||Y <= C_leak,L N^(-L),
    ||N Zbar_N+(i/2)Obs E(rbar/conjugate(q))||Y <= Cosc/N,
    ||hbar_N||Cm <= A_h,m N^m,
    ||gbar_N||Cm <= A_g,m N^(m+3).

Here L is a selected finite number of integrations by parts and all its
actual kernel derivatives are charged. Put a_h=A_h,1 and a_g=A_g,1. On
delta N^3<=1 the complete baseline nonlinear bound uses

    Cnl = M2(a_h a_g/2+a_g^2/8)+(M3/6)(a_h+a_g/2)^3.

These statements are W3 author001 (5.2)-(5.4), including all full DtN
and cross-carrier terms. Use its fixed normalization e and

    a = delta^2/(e N),  0<a<=1,
    p(u) = u delta hbar_N + u^2 delta^2 gbar_N/2,
    v(u) = u^2 a phi,  rho(u)=p(u)+v(u).

Every straight and mixed graph segment must lie in the paid analytic ball;
the full physical path and its ambient debit remain separately required.
Write K=K_ord+K_phase with the two slots in section 1.

For any p,v in this ball, linearity of DO(0) gives exactly

    M(p,v) := O(p+v)-O(p)-DO(0)v
             = [O(p+v)-DO(0)(p+v)]-[O(p)-DO(0)p].

The finite certificate of section 3 therefore gives

    ||Pi M(p,v)||Y <= B_mix,J(p,v),
    B_mix,J = ||V_J(p+v)-V_J(p)||Y+t_J(p+v)+t_J(p).      (5.1)

The signed difference is taken before its norm. It contains the ordinary
square and every ordinary/phase cross term, including all higher orders.
As an alternative bound use the whole-ball Hessian estimate

    M2 ||v||C1 (||p||C1+||v||C1/2).

The minimum of that bound and (5.1) is a valid price, called B_mix here.
The Hessian alternative uses the actual ||phi||C1, not the worst norm of
the pair. Let B_mix,* = sup_(0<=u<=1) B_mix(p(u),v(u)).

The first three W3 realization errors are still paid. Pi has norm one, so
their original complete constants suffice; sharper projected-kernel
constants are optional. With the exact W3 definitions,

    sup_u ||Pi[O(rho(u))+u^2 a K]||Y/(a e)
      <= C_leak,L N^(1-L)/delta + Cosc/(2N)
                       + Cnl delta N^6 + B_mix,*/(a e). (5.2)

The baseline Cnl includes both phase Hessian cross terms with the
compensator and the full third derivative on the entire graph ball. In
particular no term of W3 (5.4) has been dropped: the first three are
unchanged, and the final ordinary/phase mixed, ordinary/compensator mixed
and ordinary-square terms are replaced together by the exact (5.1).
Leakage is bounded absolutely along u; no division by u^2 is used.

If the right side of (5.2) is <=1/160, the optical completion estimate
applies with lambda(u)=u^2 a and yields full error <a e/128. The old
six-term allocation of 1/1024 per term totals 6/1024<1/160, so retaining
the Hessian alternative preserves that old sufficient certificate.

This changes a specific row of the finite-halving ledger: the three
ordinary-containing terms in W3 (5.4), including its frequency-independent
(M2/2)a e P_phi,1^2 row, may now be certified by a joint projected defect.
Here P_phi,1=||phi||C1/e. The integer frequency window, leakage, full second
phase response, delta N^3<=1, graph ball, ambient costs and restart tests
remain unpaid unless supplied independently for the actual construction.

For r!=0 the optical normal part of the isolated ordinary Hessian is
2 gamma ||F_Kord||L2^2, not 2 gamma ||F_K||L2^2. The two slots can cancel.
Consequently section 2 is applied to the complete physical error in (5.2),
never to the ordinary term after throwing away its coupling to the phase.

## 6. Exact changed price and first unpaid formula

| Ledger item | New forward quantity | Current payment |
|---|---|---|
| Optical-normal component of the complete finite error | (2.1)-(2.5), using only actual K, original optical identity and reserve | Bound a^2 e/256 follows once the projected path error is <=ae/160; no worst phi norm occurs |
| Ordinary tangential second response | The Y norm of Pi Cobsop z2 and the signed recoupling chi_t | Exact concrete fixed-body expressions; actual quarter-target comparison (4.6) unpaid |
| Ordinary/phase interaction | Signed finite vectors V_J(p+v)-V_J(p), with full recoupling tails | Exact certificate (5.1); its actual price unpaid |
| Ordinary geometric travel | Actual phi through required orders, tubular extension, Eulerian debit, composition | No reduction claimed; still independent of curvature |
| Phase realization | First three terms of (5.2), full frequencies and all higher costs | Inherited formulas only; actual useful window unpaid |
| Target construction | Separate phi,r with (1.3), physical balance, actual support | Conditional on max's selected pair; no ordinary-only pair asserted |
| Endpoint restart | Complete outgoing45/incoming56, density, q, chart/support and upstream prices | No new endpoint constructed or restart certificate claimed |

For a concrete ordinary pair the first unproved response comparison is
(4.6), alongside the already unproved actual ambient debit. For a phase
pair it is (5.2)<=1/160 plus the geometric/integer window. These are
source-dependent tests that can be handed to the pair constructor. They
are not claimed as a paid finite half block. The independent incoming56
inverse remains in target construction and restart; outgoing45 alone
does not replace it.

The potential gain is precise: a rank-one component of the nonlinear
error is already controlled by the actual response and optical reserve;
the remaining operator products are evaluated on the actual loaded
predictor before their norms are split. What has not been supplied is
alignment of the selected quarter-target direction with the smallness
region of this projected defect.

## 7. Fixed-body diagnostic: observed first response alone cannot price the gap

The following is a separate limitation of a proposed *uniform shortcut*.
It is not an obstruction to a particular target pair, a half block or any
physical control mechanism.

Fix a nonempty relatively compact coordinate patch in the actual
nonzero-q annulus. Choose a nonzero real smooth compactly supported
amplitude A there and a fixed nonzero coordinate covector xi. Put
theta(z)=xi.z and c=|grad_Gamma theta|>0 on the support. For integers j>=1
define genuine ordinary graph directions

    phi_j = epsilon j^-6 A cos(j theta),  r_j=0.          (7.1)

Choose epsilon>0 once, small enough that the uniform C6 bound on (7.1),
after the fixed tubular extension and W3 ambient-chain conversion, lies
inside any specified positive sub-budget of the known safe environment.
This is possible since differentiation through order six gives
||phi_j||C6<=C_A epsilon for all j. Thus each path t phi_j is an actual
legal ordinary path with the original unit incidence, within that fixed
budget. All its higher orders are finite for each fixed j; uniform
all-order bounds are not claimed. No r-realization carrier or fictitious
phase background is used in these ordinary updates.

Let K_j=Obs E(q phi_j) and H_j=D2O(0)[phi_j,phi_j]. Then

    ||K_j||Y <= C_L epsilon j^(-6-L)  for every fixed L,
    j^11 epsilon^-2 Pi H_j -> -Z in Y,
    Z = Obs E(q c A^2) != 0,  ell(Z)=0.                (7.2)

**Proof of the first estimate.** The exact physical-area Poisson/FF4
kernel is smooth with values in Y on this fixed compact patch. In the
coordinate integral put its density, q and A in the amplitude. Repeated
integration by parts with (xi.partial_z)/(i j |xi|2) gives the stated
bound, with every finite source derivative charged. The compact support
removes boundary terms. Both observation components and their derivatives
through two are included, with no angular truncation.

**Proof of the second estimate.** Localize the complete Lambda with fixed
cutoffs equal to one near the support of A. In these scalar coordinates its
exact symbol, including the area convention and all smooth corrections,
has the form

    sigma(z,eta)=-vartheta(eta)|eta|_g + sigma0(z,eta),
    sigma0 in S0_(1,0).

Here g is the induced surface metric in the fixed chart, and vartheta is
a fixed smooth cutoff equal to zero near eta=0 and one for large |eta|.

This is precisely the exterior, material-normal principal symbol in
repaired N37 (6b.7)-(6c.1); no real, truncated or flat physical DtN is
substituted. For f=q A the exact Fourier translation formula gives

    exp(-i j theta) Lambda(f exp(i j theta))
       = (2pi)^-2 integral exp(i z.eta)
                                  sigma(z,j xi+eta) fhat(eta) d eta

on the needed output patch. The difference
sigma(z,j xi+eta)+j|xi|_g is bounded by C(1+|eta|), uniformly in j:
use the triangle inequality for the metric norm, the fixed low-frequency
cutoff and boundedness of the order-zero symbol. The Fourier integral of
(1+|eta|)|fhat| is finite because f is smooth with fixed compact support.
The same argument applies to -xi. Therefore, on the support of A,

    Lambda(q A cos(j theta))
                   = -j c q A cos(j theta) + O_L2(1).   (7.3)

All lower-order and global exterior terms are in this bounded remainder.
The symbol of a cutoff operator includes its smooth kernel; equivalently
the separated kernel terms can be bounded directly by integration by parts.

Insert (7.1) and (7.3) into the exact shape formula (1.2). The curvature
term Hq phi_j^2 and the product with the bounded remainder are
O_L2(epsilon^2 j^-12), while the leading term is

    -epsilon^2 j^-11 q c A^2 [1+cos(2j theta)].

The full separated observation solver is bounded L2(Gamma)->Y, as follows
directly from its smooth Y-valued kernel and Cauchy-Schwarz in physical
area. Its oscillating term tends to zero after the displayed scaling by
the same integration-by-parts calculation. This proves
j^11 epsilon^-2 H_j -> -Z.

If Z were zero, the outgoing field E(q c A^2) would vanish on the open
observation annulus. Unique continuation through the actual complete
connected fluid would make it zero up to Gamma, contradicting its
nonzero trace q c A^2. Thus Z!=0. The exact boundary optical pairing gives
ell(Z)=Im integral |q|^2 c A^2 dS=0. Since Pi is bounded and Pi Z=Z,
the second assertion of (7.2) follows. End of proof.

Each K_j is nonzero by the same uniqueness argument. For sufficiently
large j, (7.2) gives ||Pi H_j||Y >= c0 epsilon^2 j^-11. Consequently

    ||Pi H_j||Y/||K_j||_Y^2 -> infinity,
    ||Pi H_j||Y/(||phi_j||C1 ||K_j||Y) -> infinity.       (7.4)

For the first ratio even L=0 suffices; for the second use L=1 and
||phi_j||C1<=C epsilon j^-5. Thus no finite forward constant depending
only on this fixed body and its small paid C6 budget can make either
proposed uniform inequality hold for every ordinary direction.

This family is not quarter-target accurate: its response tends to zero,
whereas (1.3) requires a nonzero response of order e. It therefore does
not refute a more restricted estimate for max's selected target pair.
It identifies the missing restriction: one must control its tangential
near-field quadratic interaction or its exact predictor defect, rather
than infer it from outer response size, optical compatibility and small
C6 geometry alone. High-frequency interactions can produce a nonzero
low-frequency tangential second response on the same actual D0.

## 8. What is ready for review and what remains open

Ready as one author candidate: the finite optical completion bound
(2.3), its complete source-dependent certificates (3.4), (4.2)-(4.4) and
(5.1)-(5.2), and the fixed-body limitation (7.2)-(7.4). The formulas
retain all complete inverses, original loading, mass/metric derivatives,
physical area, global DtN terms and observable tails they consume.

Missing: an actual target-accurate pair with paid (4.6) or (5.2), its
ordinary geometry, a nonempty useful phase window when r!=0, a finite
unit-weight path within the available budget, and the endpoint restart
certificate. The normal-component bound is a genuine new source/trace
relation in this author derivation; it is not a proof that these missing
comparisons hold. This manuscript makes no claim of a new verified fact,
W4 completion or a general physical obstruction.

Recommended next step: give the concrete pair constructor the projected
fixed-body defect in (3.1), or the three-reference-field price in (4.3).
Only pursue a target-specific cancellation if it controls those quantities.
The uniform response-only shortcut in (7.4) should not be retried.
