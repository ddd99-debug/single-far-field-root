# A004 — Singular full-history evolution, finite frozen roots, and a restricted continuation

Problem: `cb2d/CB2D-R001-20261016`. RH_MODE = RETHLAS_ONLY. Native author A.
Terminal verdict: CHECKPOINT. All results below are author derivations pending
a different reviewer. This is not an independent acceptance of B002 or the
coordinator probe. A001–A003 and every earlier review remain unchanged.

## Strongest results and first unproved arrow

There are two scoped positive results.

* At original-mu almost every **explicitly good** Delta-zero arrival on a
  fixed actual collar, the two frozen full F fields have an isolated common
  root of multiplicity two when P is nonzero, or three when P is zero.
  Sections 2–4 prove the jet calculation, the measure transfer, and a local
  finite correspondence for nearby full histories. No global degree is used.
* If Delta vanishes on an **open actual source arc**, the complete history
  system supplies analytic wall and graph continuation where P is nonzero.
  It also supplies continuation on an open arc where P vanishes identically.
  Section 6 constructs bounded holomorphic state equations and proves their
  boundary matching. This additional arc hypothesis is not inferred from
  positive original-mu mass or flat jets.

The main attempted closure does not succeed: the entire pure-w jet hierarchy
and actual quotient evolution preserve a full vertical source trace without
determining the missing reflected coordinate. Finite frozen roots alone do
not repair this. Sections 5 and 7 give the exact collapse and a strictly
nonphysical countertest to an abstract finite-root evolution claim.

**First unproved arrow:** at a good Delta-zero arrival whose zero set need
not contain a source interval, the actual finite frozen correspondence and
complete moving-source evolution force a holomorphic reflected coordinate
on the exterior collar, or otherwise exclude that arrival with the required
original-mu coverage. No result below pays this arrow. Even continuation
would still need a separate same-S global argument to imply M or N2.

## 1. Complete actual histories and checked input boundary

B002 was read completely from `input/inbox/B_002`, whose 17-entry supplied
manifest was checked. Its body has SHA256
`8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb`.
The complete coordinator `JET_PROBE_001.md` was read and is treated as an
unreviewed calculation to reconstruct. B002's nondegenerate continuation
theorem remains conditional on its pending independent audit; no R1 verdict
for it is supplied or anticipated here. The full source/evolution equations
used below are directly rechecked, and the new continuation argument is
proved below rather than treating B002's inverse as available at Delta=0.

The unchanged R005 phase/symbol bodies and R006 forced-jet and original-mu
interface have been fully read in this same session; their catalog hashes
were checked again. Their precise roles and the new full reads are recorded
in `READ_LEDGER_004.json`. No new acceptance of their exceptional-set claims
is inferred. R005 C retains only its inherited same-source/same-S/original-mu
scoped audit: hypothetical N2 forces positive mixed mass.

Fix one actual regular source collar, with its prescribed cut and integer n.
Write b(t)=gamma(t), tau=b'(t), |tau|=1, g(t)=phi(b(t)), and v=phi'. The graph
is holomorphic on the genuine exterior side, smooth up to the wall, and has
v nonzero on the regular collar. The measurable arrival set is distinct
from this arc of definition and need not contain an interval.

For f=q or bar(q), retain the complete actual reference of A002:

\[
 F_f(t;\xi_1,\xi_2)=X_f(\xi_1,\xi_2)
 -\frac i2\int_t^{T}J((\xi_1-b(s))(\xi_2-\bar b(s)))f(s)\,ds
 +\frac{in}{2}\mathcal B_f(\xi_1,\xi_2).                    \tag{1.1}
\]

The upper endpoint T, full period, original plane, E/E-c remainder and both
logs are fixed. For each t this is holomorphic on a fixed small full bidisk
around the mixed point, solves F_zw+kappa F=0, and satisfies

\[
 \partial_tF_f(t;\xi)=\frac i2J((\xi_1-b(t))(\xi_2-\bar b(t)))f(t),
 \qquad F_f(t;b(t),g(t))=0.                                  \tag{1.2}
\]

Here kappa=k^2/4>0, J(0)=1 and J'(0)=-kappa. These signs follow from
differentiating the lower endpoint in (1.1), before restricting the field
variables. All reference, whole-wall and remote-history terms stay inside
F. They are not removed because they have zero t derivative.

At the moving root define

\[
 P=F_{q,z},\quad A=F_{q,w},\quad B=F_{\bar q,w},\quad
 h=B/A,\quad \Delta=qB-\bar q A,
 \quad r=g-\bar b.                                          \tag{1.3}
\]

The good sector used below explicitly assumes q A B v h' nonzero, where
h'=tau^{-1}dh/dt is the derivative of the actual exterior holomorphic ratio.
The quotient is not used outside A nonzero. The complete endpoint equations
are

\[
 P+vA=-\frac{iq}{2\tau},\qquad
 P_{\bar q}+vB=-\frac{i\bar q}{2\tau},\qquad
 V:=P_{\bar q}-hP=\frac{i\Delta}{2\tau A}.                    \tag{1.4}
\]

The actual phases are not conjugates at a mixed point. Also r is nonzero:
g is strictly in the other exterior, whereas bar(b) is on its source wall.
All statements retain the two distinct original wall densities q_- and q_+;
the local q in this manuscript is q_-. No new incidence or density is chosen.

## 2. The frozen ideal: signs, second jet and cubic jet

### Pointwise statement

Fix t0 and h0=h(t0). In this section

\[
 G(z,w)=F_{\bar q}(t_0;z,w)-h_0F_q(t_0;z,w)                   \tag{2.1}
\]

is a combination with a CONSTANT scalar. At a good point with Delta=0 it
has G=G_z=G_w=G_zw=0. Its two fixed-field pure second derivatives are

\[
 G_{ww}=\frac{Ah'}v,\qquad
 G_{zz}=h'P+\frac{i\Delta_t}{2\tau^2A}.                      \tag{2.2}
\]

If Delta_t=0 and P is nonzero, the frozen common root of F_q,F_barq is
isolated of intersection multiplicity exactly two. If instead

\[
 \Delta=\Delta_t=\Delta_{tt}=0,\qquad P=P_t=0,               \tag{2.3}
\]

at the good point, its intersection multiplicity is exactly three. All t
derivatives in (2.2)–(2.3) are derivatives of moving evaluated traces.
A single zero of Delta does not imply any of its derivative conditions.

### Proof, including the moving terms

The endpoint term in partial_t F_w has a factor xi_1-b, and vanishes at
the root. The PDE also gives F_wz=0 there. Thus

\[
 A_t=\tau v F_{q,ww},\quad B_t=\tau v F_{\bar q,ww},\quad
 h'=\frac vA(F_{\bar q,ww}-hF_{q,ww}).                       \tag{2.4}
\]

In contrast, partial_t F_z at the root is
`-i kappa r f/2`, and cannot be deleted. For the moving combination
G_t=F_barq(t)-h(t)F_q(t), differentiating V in (1.4) gives

\[
 V_t=\tau(G_t)_{zz}-\tau h'P+
                 \frac{i\kappa r\Delta}{2A},
 \quad
 (G_t)_{zz}=h'P+\frac{V_t}{\tau}
                 -\frac{i\kappa r\Delta}{2\tau A}.          \tag{2.5}
\]

Indeed bar(q)-hq=-Delta/A. This verifies the probe's positive sign on the
Delta_t term. Substituting Delta=0 into (2.5) gives (2.2). None of the
regular-history derivatives in P, F_ww or V has been replaced by a local
density approximation.

Since A is nonzero, solve the fixed holomorphic equation F_q(t0;z,w)=0
locally as w=psi(z). Its derivative is psi'=-P/A. Let R(z)=G(z,psi(z)).
At the root,

\[
 R''=G_{zz}+\frac{P^2}{A^2}G_{ww}
 =-\frac{iPq h'}{2\tau A v}+\frac{i\Delta_t}{2\tau^2A}.      \tag{2.6}
\]

Thus R=R'=0 and R'' is nonzero under the stated quadratic hypotheses.
Equivalently, on e=(A,-P),

\[
 D^2G[e,e]= -\frac{iAPq h'}{2\tau v}
                       +\frac{iA\Delta_t}{2\tau^2}.         \tag{2.7}
\]

For the cubic case, differentiate (2.5) along the actual root. Conditions
(2.3) make the derivative of its right side zero. This derivative includes
the moving h(t). Replacing it by the fixed h0 combination adds
`tau h' F_q,zz` to that derivative. The explicit t derivative of the fixed
combination's zz derivative is proportional to bar(q)-h0 q, hence is zero
at t0. Also G_zzw=-kappa G_z=0. It follows that

\[
 G_{zzz}=h'F_{q,zz}.                                        \tag{2.8}
\]

Directly, P_t=-i kappa r q/2+tau F_q,zz at a root. Hence (2.3) yields

\[
 F_{q,zz}=\frac{i\kappa rq}{2\tau},\qquad
 G_{zzz}=\frac{i\kappa r qh'}{2\tau}\ne0.                   \tag{2.9}
\]

Here psi'=0, R''=0 and R'''=G_zzz: all other third-chain-rule terms contain
G_w, G_zw or psi'. This proves order exactly three.

To identify intersection multiplicity without a hidden geometric theorem,
use coordinates (z,u=F_q). The derivative in w is nonzero, so this is a
local holomorphic coordinate change. Subtracting the constant multiple h0
does not change the ideal. Modulo u, its second generator is R(z), equal
to a nonvanishing holomorphic factor times (z-b)^m, m=2 or 3. The quotient
local algebra therefore has basis 1,(z-b),...,(z-b)^(m-1). Its dimension is
m, and its only nearby common zero is the root. This is a statement about
this frozen F ideal, not about the projection of S. In particular a genuine
common frozen component is ruled out only in the stated sectors. Elsewhere
it remains possible as far as this calculation proves.

## 3. Original-mu coverage of those pointwise jet hypotheses

This section does not assert that a positive-measure zero set contains an
arc. It also does not re-certify the old q,A,B,h' exceptional-set theorems.
Let E_good,0 be any measurable restriction of the ORIGINAL angular arrivals
to this fixed collar, with the explicit good factors nonzero and Delta=0.
We prove that the alternatives of section 2 cover E_good,0 up to original
mu measure zero.

First, the exact original source marginal is dominated by exterior harmonic
measure. For a nonnegative continuous a on the original wall, its bounded
nonnegative exterior harmonic extension H_a gives the bounded harmonic
function H_a(z composed with pi) on the original disk cover. Its full disk
mean is H_a(z0). At source-face arrivals its boundary value is a(z_b), and
all other limits are nonnegative. Consequently

\[
 \int_{\text{source face}}a(z_b)\,d\mu\le H_a(z_0).           \tag{3.1}
\]

This uses the original disk measure, not a normalized restriction to E.
It is the R006 marginal calculation, reconstructed for exactly this cover.

Only its no-atom consequence is needed here; an elementary direct proof
avoids any density-point assumption. For a fixed b on the source wall and
an interior point a0, choose C so that

\[
 W_b(z)=C+\log\left|\frac{z-a_0}{z-b}\right|>0
 \quad(z\in G).
\]

This is possible since dist(a0,G)>0 and
`|z-b|<=|z-a0|+|a0-b|`. W_b is harmonic on G, finite at the base point and
tends to infinity at b. Its composition with the original disk cover is
nonnegative harmonic with finite mean. Fatou's lemma implies that its
infinite radial-limit set has angular measure zero. Thus the source marginal
assigns zero mass to every single b and therefore every countable set.
No lower marginal domination is asserted.

For a smooth complex function f of one real variable, a zero that is not
flat is isolated: its first nonzero Taylor term gives
`|f(t)|>=c|t-t0|^m` in a punctured interval. Hence every nonisolated zero is
flat to all orders. The isolated zeros form a countable set (choose rational
subintervals isolating them). Applied to Delta, this shows that all Delta
derivatives vanish at every E_good,0 arrival except over a countable set of
source parameters. On its P=0 portion, remove the likewise countable isolated
zeros of P; then P_t=0 as well. Equation (3.1) and the direct no-atom proof
transfer these removals to the original mu.

It follows that the quadratic alternative holds at mu-almost every point
of E_good,0 with P nonzero, and the cubic alternative at mu-almost every
point with P=0. This conclusion retains the entire P=0 sector; it does not
assume it null. It removes neither Delta-zero mass nor rank-one mass. All
sectors where q,A,B,v or h' vanish remain outside this explicitly qualified
statement unless an exact historical interface is separately invoked.

## 4. A genuine local finite correspondence, with its exact limitation

### Statement

At either frozen root of section 2, sufficiently small perturbations of the
full holomorphic pair in a fixed bidisk have a degree-m local root
correspondence, m=2 or 3, with coefficients holomorphic in the function-valued
pair. This is a local assertion on the fixed bidisk. It supplies neither a
single-valued analytic root nor a Lipschitz root selection.

### Proof

For clarity use the reflected pair C(eta)=overline(F(bar eta)) and its root
Y0=(bar b,bar g); conjugation preserves the finite multiplicity. Work in
H-infinity on a slightly larger fixed bidisk, evaluating roots on a smaller
one. Since C_1,eta2(Y0)=bar A is nonzero, solve C_1(s,t)=0 as
t=psi_C(s), uniformly for C in a small sup-norm neighborhood of C0. One
can obtain this parameter-dependent implicit solution by contraction in t
using the nonzero derivative at the base; Cauchy estimates bound the
derivative evaluations, and uniform iterates give holomorphic dependence
on C and s. Set R_C(s)=C_2(s,psi_C(s)).

Choose a small circle |s-s0|=rho on which R_C0 is nonzero and has only its
order-m root inside. Uniform perturbation keeps R_C nonzero on the circle.
The argument-principle integral of R_C'/R_C is constant under the straight
perturbation homotopy and is m. Its power sums

\[
 p_j(C)=\frac{1}{2\pi i}\int_{|s-s_0|=\rho}
              s^j\frac{R_C'(s)}{R_C(s)}\,ds,
 \qquad j=1,\ldots,m,                                      \tag{4.1}
\]

are holomorphic in C. The residue computation counts each zero with its
multiplicity; Newton's finite identities give the coefficients of the monic
polynomial whose roots are exactly these m zeros. This proves the claimed
finite correspondence, including multiple roots, without a global properness
assumption or an imported desingularization theorem.

Near the central history, `|R_C0(s)|>=c|s-s0|^m` and
`|R_C(s)-R_C0(s)|<=K||C-C0||`. Every nearby root therefore obeys

\[
 |s-s_0|\le (K/c)^{1/m}\|C-C_0\|^{1/m}.                     \tag{4.2}
\]

This is a finite-root bound, not a Lipschitz bound. The actual histories C_t
are nearby for small t by their complete integral formula. Their actual Y(t)
belongs to this correspondence. Their dependence on t is still the unknown
smooth source evolution; (4.1) does not make it holomorphic. No replacement
of C_t by C_t0 is legal.

## 5. The actual quotient hierarchy collapses before finding the reflected coordinate

Use z=b(t) as differentiation coordinate on the source edge, without assuming
an analytic wall. In B's state notation, X(z)=(z,phi(z)), v_vec=(1,v),
L=DF(X)v_vec and Pi swaps the two phases. The exact state equations are

\[
 F'(\xi)=-J((\xi_1-z)(\xi_2-Y_1))L,\qquad
 C'(\eta)=J((\eta_1-Y_1)(\eta_2-z))\Pi L,                    \tag{5.1}
\]

where the real trace has Y=(bar b,bar g). The signs follow from
`(q/tau,bar q/tau)=2iL`; the second component is not the conjugate of the
first. C is the coefficientwise reflected frozen history, not pointwise
conjugation of the two physical phases at the mixed point.

Every partial_w^j endpoint derivative in the first line, j>=1, contains
(xi_1-z)^j. At X it vanishes. Combining this fact with the field PDE gives

\[
 \frac d{dz}F_{w^j}(X)=-\kappa F_{w^{j-1}}(X)
                              +vF_{w^{j+1}}(X),\quad j\ge1. \tag{5.2}
\]

For j=1 the first term is zero at a root, giving (2.4). Differentiating h
therefore gives its already present full F_ww terms, with no Y_1. At a
Delta-zero point,

\[
 \Delta_t=A(hq_t+q\tau h'-\bar q_t).                        \tag{5.3}
\]

If Delta_t=0, this is the precise actual source-phase derivative relation,
not a new equation for Y_1. The term q tau h' is nonzero in the good sector.
It cannot be deleted as a homogeneous Cauchy term.

There is a stronger exact explanation for the entire hierarchy. On the same
small exterior product let U(z,w) be the vector of BOTH original complete
fields on the arriving lift. The full fixed-end jump, for every w in the
small transverse disk, identifies

\[
 F_t(b(t),w)=U(b(t),w).                                     \tag{5.4}
\]

Let W(z,w)=F(z;z,w) for any state satisfying the first line of (5.1), and
write H=W-U. Since J(0)=1 on the whole slice, that state equation and the
full field PDE imply

\[
 W_z=-\kappa\int_{\phi(z)}^wW(z,s)\,ds-vW_w(z,\phi(z)).
\]

The actual U obeys exactly the same equation: integrate U_zw=-kappa U in w
and use U_z(z,phi)=-vU_w(z,phi). Thus

\[
 H_z=-\kappa\int_{\phi(z)}^wH(z,s)\,ds-vH_w(z,\phi(z)).      \tag{5.5}
\]

On a fixed transverse disk with phi in a smaller disk, the integral and
derivative evaluation are bounded operators on holomorphic sup-norm
functions. The boundary-initial integral equation has unique zero solution
when its initial vertical trace is zero, by the elementary short-path
contraction proved in section 6 below. Therefore the entire vertical trace,
and hence every pure-w jet and its actual quotient, is preserved independently
of the value of Y_1 in this subsystem.

This is a diagnosis of an exact subsystem of the original equations. It does
not choose a new density or assert that an arbitrary Y_1 produces an original
scatterer. The reflected zero constraints and actual conjugacy remain to be
solved; (5.5) shows why repeatedly differentiating the quotient supplies no
additional row to solve them.

For comparison, differentiating the reflected zero constraint twice also
has a singular feature. At a flat-Delta good rank-one point put
ell=(-bar h,1), K=(bar A,-bar P) and
s=Y'=(bar tau/tau)(1,bar v). Then DC K=0 and ell Pi L=0. The projection of
the second differentiated zero equation is

\[
 \ell D^2C[s,s]+\ell\Pi L'=0.                              \tag{5.6}
\]

The otherwise present endpoint contribution is a multiple of ell Pi L and
vanishes for this stated reason. The reflected version of (2.2), with
Delta_t=0, gives

\[
 \ell D^2C[s,K]=
 \overline{h'}\{\bar P s_1\bar A+
                    (\bar A/\bar v)s_1\bar v(-\bar P)\}=0. \tag{5.7}
\]

Consequently (5.6), as an equation for a kernel velocity perturbation uK,
has zero first derivative at the actual velocity. If P is nonzero its
quadratic coefficient is nonzero by section 2, so the actual root of that
velocity equation is double. At that fixed actual state it does single out
the kernel velocity; it is not an empty compatibility statement. What it
does not give is an analytic, locally Lipschitz selection on a neighborhood
of histories. The projected equation used the rank-one condition, and its
double-root conclusion used Delta_t=0. Those conditions are not supplied
on a whole boundary interval by a single flat-Delta point. This is not a new
invertible implicit system to which the boundary uniqueness step applies.
For P=0 even that quadratic coefficient vanishes; the cubic frozen test
does not authorize discarding this sector. Equations (5.6)–(5.7) preserve
the full field Hessians and the exact endpoint terms before projecting.

## 6. A new restricted continuation: an actual open rank-one arc

### Statement and explicit extra hypotheses

Suppose an OPEN actual source interval I satisfies Delta identically zero,
with q A B v h' nonzero throughout a smaller interval. Assume either

* P(t0) is nonzero; shrink so that P stays nonzero, or
* P is identically zero on that smaller interval.

Then the full history equations give a local Schwarz function for the actual
wall and a holomorphic continuation of the actual graph through b(t0).
This is an author theorem conditional on the complete actual-reference
setting (1.1). It does not assume the inner geometry or q analytic.

### New equations from the full history

Keep the first two lines of (5.1). Here h(z), h'(z), X(z) and v(z) are the
already known exterior holomorphic functions, smooth up to the source edge.
For the function-valued reflected state define evaluations at Y by

\[
 R=C_{1,\eta_2}(Y),\quad
 T=C_{2,\eta_2\eta_2}(Y)-h^{-1}C_{1,\eta_2\eta_2}(Y),\quad
 P_c=C_{1,\eta_1}(Y),\quad S_c=C_{1,\eta_1\eta_1}(Y).
\]

On the ENTIRE assumed rank-one arc, h=bar q/q has modulus one, so the
reflected derivative identity is

\[
 C_{2,\eta_2}(Y)-h^{-1}C_{1,\eta_2}(Y)=0.                   \tag{6.1}
\]

Differentiate it along z. The state eta_2 endpoint term is zero, because
its kernel derivative contains eta_1-Y_1. Its field mixed derivatives are
-kappa C_j(Y)=0. Thus the exact result is

\[
 T Y_2'+\frac{h'}{h^2}R=0,
 \qquad Y_2'=-\frac{h'R}{h^2T}.                            \tag{6.2}
\]

On the actual trace T=overline(Ah'/v), nonzero by (2.4). This retains the
nonzero h' term; it does not apply homogeneous uniqueness to a variable-h
Helmholtz combination.

If P is nonzero, differentiate C_1(Y)=0 using its COMPLETE state derivative:

\[
 Y_1'=\frac{-L_2-RY_2'}{P_c}.                              \tag{6.3}
\]

P_c=bar P is nonzero. Equations (5.1), (6.2), (6.3) form a holomorphic state
ODE with no inverse of DC.

If P is identically zero on I, C_1,eta1(Y)=0 holds on that whole interval.
Its derivative, including the previously nonvanishing endpoint term, gives

\[
 S_cY_1'-\kappa(Y_2-z)L_2=0,
 \qquad Y_1'=\frac{\kappa(Y_2-z)L_2}{S_c}.                  \tag{6.4}
\]

Now P_t=0 on I, so (2.9) gives
`S_c=overline(i kappa r q/(2 tau))`, nonzero. Together with (6.2) this again
gives a holomorphic state ODE. This case retains P=0 rather than asserting
its arrival set null. It does not treat a nowhere-interior P-zero set as an
interval; such points remain outside this particular continuation proof.

### Bounded function space and boundary matching

Take fixed slightly larger analytic bidisks for F and C, and the Banach space
H-infinity(B_x;C^2) times H-infinity(B_y;C^2) times C^2. Keep X and Y a fixed
positive distance delta from the bidisk boundaries. Cauchy's formula bounds
first and second derivative evaluations by constants times delta^-1 and
delta^-2 times the sup norm. The full J kernels and their state derivatives
are bounded on these bounded bidisks. The nonzero denominators h,T and P_c
or S_c stay bounded away from zero on a small state ball. Accordingly these
new right sides are holomorphic, bounded and locally Lipschitz in the full
Banach state. No field differentiation on the whole H-infinity space is
claimed bounded: only derivative evaluations at interior points are used.

For completeness the initial point may be on the source boundary. A small
one-sided cap above a smooth graph is simply connected and locally
quasiconvex, with paths from its initial boundary point of length at most
C rho. A bounded holomorphic function continuous to the cap has a primitive
vanishing at that boundary point: take an interior primitive and its
continuous endpoint limit. Its norm is at most C rho times the original
norm; path independence follows in the simply connected interior. The same
bound on short joining paths gives continuous boundary traces. Integration
along the smooth edge gives trace derivative tau times the integrand.

On continuous-to-the-cap holomorphic state functions, the map
`Z -> Z0 + primitive(G(z,Z))` preserves a state ball and contracts when
`C rho M` is smaller than its radius and `C rho Lip(G)<1`. Uniform Picard
convergence therefore gives a holomorphic exterior state with a continuously
differentiable trace. Along the source edge its trace solves the real
parameter equation Z_t=tau G(b(t),Z). The actual full histories, their
coefficientwise conjugates, and (bar b,bar g) solve exactly this equation on
the WHOLE assumed interval, by (6.1)–(6.4), with the same initial values.
Lipschitz uniqueness in both parameter directions proves

\[
 Y_1(b(t))=\bar b(t),\qquad Y_2(b(t))=\bar g(t).              \tag{6.5}
\]

This is the step unavailable for a mere positive-measure or flat-jet set.
The history right sides remain full J kernels, so they preserve the original
field Helmholtz equations from the initial full histories. Boundary equality
also preserves all actual zero constraints; no freely specified reference
or density replaces them.

### Reflection and legitimate continued domain

Let sigma_0=Y_1 on the exterior cap. Its boundary derivative is
bar(tau)/tau, nonzero. Shrinking the cap makes its derivative uniformly close
to its value at the base point. Integration along quasiconvex joining paths
then makes its affine error smaller than its nonzero linear part, proving
local injectivity up to the edge. The anti-holomorphic map bar(sigma_0)
fixes the source edge and reverses its normal, hence maps to the other side.
Its inverse construction gives on that other side

\[
 \sigma_i(z)=\overline{\sigma_0^{-1}(\bar z)}.
\]

It has the same trace bar(z) as sigma_0. Morera gluing across the smooth arc
is legitimate: split a small triangle by parallel curves on the two sides,
apply Cauchy's theorem, and let their continuous boundary traces cancel.
Thus sigma extends holomorphically to a full neighborhood. The holomorphic
coordinate

\[
 \frac12\left(\frac{z-b_0}{\tau_0}+
              \frac{\sigma(z)-\bar b_0}{\bar\tau_0}\right)
\]

is real on the actual wall and has derivative 1/tau_0, proving the wall is
real analytic there. On the opposite side,
`phi_i(z)=overline(Y_2(overline(sigma(z))))` is holomorphic and has the same
trace as phi by (6.5); the same gluing extends the actual graph. This is a
full local disk extension of the specified arriving graph, not a contour
movement mislabeled as an extension.

The new ODE and reflection proof use B002's full-state strategy but replace
its singular inverse with (6.2)–(6.4). Their boundary matching and nonzero
denominators have been checked above. Reliance on B002 as a general new
theorem remains conditional pending its audit; this author proof is not
that audit and requires its own different reviewer.

This theorem covers only the stated open-arc sectors. It does not establish
that they exhaust any positive original-mu witness. It supplies no extension
uniform across all sheets or all such points. A001's complete-source contact
mechanism can then be applied on its exact local domain to transport the
two full phases with their actual period corrections; no zero interior
branch is substituted for the continued physical field.

## 7. Why the finite frozen correspondence is not a singular-history theorem

### A precise abstract countertest, with nonphysical scope

The unrestricted rule “analytic evolution plus a finite frozen root and a
smooth root branch implies analytic continuation” is false. The following
test does not satisfy the original source or J-history equations, and is
not a physical counterexample or free-density construction.

Let the state variables obey the polynomial constraint and dynamics

\[
 f=(Y-x)^2+x^2(Y-x),\qquad x'=1,\qquad
 f'=(2x+1)(Y-x).                                           \tag{7.1}
\]

There are at most two roots Y over every (x,f), and the frozen root at zero
has multiplicity two. Put y=Y-x. For x<=0 set y=0. For x>0 let
`y=exp(-1/x)u(x)` with u(0)=c>0 and

\[
 u'=-\frac{2e^{-1/x}u^2}{x^2(x^2+2e^{-1/x}u)}.              \tag{7.2}
\]

On a small positive compact u interval this right side extends smoothly,
flatly, and locally Lipschitzly by zero at x=0: write it as
`-2(e^{-1/x}/x^4)u^2/(1+2(e^{-1/x}/x^2)u)`. Ordinary contraction gives a
smooth positive solution. Hence y and all its derivatives vanish at zero,
but y is positive on the right. A direct calculation gives
`(x^2+2y)y'=y`, so f=y^2+x^2y satisfies (7.1). Thus Y=x+y is smooth with
Y'(0)=1 but is not analytic.

The constraint variety is already nonsingular since its derivative in f is
-1. A normalization of that variety does not remove the singular factor
`x^2+2y` in the lifted evolution. This refutes only the stated general rule.
It does not prove failure of continuation for the actual original-source
system; that system may have additional restrictions absent from (7.1).

### Exact actual-source reason a frozen root cannot be held fixed

Return to the same original histories and t0. Define the globally fixed
scalar combination of the ORIGINAL density

\[
 r_{h_0}(s)=\bar q(s)-h_0q(s).
\]

At a good flat-Delta point,

\[
 r_{h_0}(t_0)=0,\qquad
 (r_{h_0})_t(t_0)=q(t_0)\tau(t_0)h'(t_0)\ne0.              \tag{7.3}
\]

This is a simple zero of the same complete source combination, not a chosen
endpoint datum. The actual moving root satisfies the exact full-kernel
identities

\[
 F_q(t_0;X(t))=-\frac i2\int_{t_0}^{t}
       J((b(t)-b(s))(g(t)-\bar b(s)))q(s)\,ds,\qquad
 G(X(t))=-\frac i2\int_{t_0}^{t}
       J((b(t)-b(s))(g(t)-\bar b(s)))r_{h_0}(s)\,ds.          \tag{7.4}
\]

In particular, with epsilon=t-t0,

\[
 F_q(t_0;X(t))=-iq_0\epsilon/2+O(\epsilon^2),\qquad
 G(X(t))=-i q_0\tau_0h'_0\epsilon^2/4+O(\epsilon^3).         \tag{7.5}
\]

The actual trajectory therefore leaves the frozen first zero equation at
FIRST order. Finite roots of that single frozen ideal cannot trap it. The
moving fields, not a fixed zero ideal, must be evolved.

Keeping the first nonconstant J contribution makes this still more explicit.
Let d1=(r_h0)_t(t0), d2=(r_h0)_tt(t0), r0=g0-bar b0. Then

\[
 G(X(t))=-\frac{i d_1}{4}\epsilon^2
       -\frac{i}{12}(d_2-\kappa\tau_0r_0d_1)\epsilon^3
       +O(\epsilon^4).                                    \tag{7.6}
\]

This follows by integrating `J=1-kappa tau0 r0(epsilon-u)+O(epsilon^2)`
against `r_h0(t0+u)=d1 u+d2 u^2/2+O(u^3)` for 0<=u<=epsilon, with the
oriented version for negative epsilon. The exact equation remains (7.4);
the expansion only displays its nonzero source terms. The reference of G
is X_barq-h0 X_q, with its original p^-1-h0 p and E-c correction, and the
entire whole-wall term is the same fixed combination of periods. Neither
the regular kernel nor the incoming-plane correction has been deleted.

Thus the finite ideal, the actual simple zero of r_h0, and every frozen
jet are compatible with the precise motion (7.4). They supply no new source
exclusion. A source-specific continuation theorem for the singular evolution
would have to use more than freezing the ideal or normalizing its roots.

## 8. Difference from old work, remaining sectors, and global boundary

R005's symbol and phase results did not construct a holomorphic full-history
evolution. R006's variable-h forced jets remain exactly
`(partial_z partial_w+kappa)(U#-hU)=-h'U_w`, and the physical forcing
`L(ph)=4 eta p h'` remains nonzero. The constant h0 in section 2 does not
alter either formula. A002 paid the actual reference domain, but its
frozen-t examples did not give the finite multiplicities or the new
open-rank-arc state equations here. B002 paid a nondegenerate local author
continuation theorem at Delta nonzero; its matrix inverse cannot be used at
the present singular points.

The new content is the checked finite frozen ideal with its original-mu
coverage on an explicitly good sector, its proved local finite
correspondence, the full vertical-history invariance showing why the
quotient hierarchy supplies no extra coordinate, and the restricted
rank-one-arc continuation of section 6. The coordinator's pointwise jets
are reconstructed and developed, not independently accepted by their author.

The following remain: zero q/A/B/h' sectors unless their exact older
interfaces are invoked; nonregular contacts; P-zero sets without the
specific continuation hypotheses; Delta-zero sets without an interval;
all corners, end/sheet changes, resonant kernels and hidden fluid. The
pointwise quadratic/cubic calculation does not remove any of those by
genericity. No global proper projection, finite degree, compact filling,
analytic inner wall at entry, or conditioned-mu mean is assumed.

Even the local graph continuation proved in section 6 leaves the original
ambient exterior product. It does not erase a boundary end of the originally
defined S, change its disk cover, or turn that original end into a hidden
physical-diagonal arrival. The original mu and every other end remain as
before. A global comparison and source exclusion are still unpaid. Equal-data
optical and radiation quantities on the two walls remain equal, so their
difference is not a positive obstruction. M, N2, X2 and CB2D remain open.

## 9. Reproduction and evidence status

Read the bound B002 and coordinator probe, then the actual fixed-end formula
(1.1). Recompute endpoint z versus w derivatives, keeping Delta_t and
Delta_tt in (2.5). Restrict the fixed ideal using A nonzero before assigning
its multiplicity. Check the original no-atom transfer before using smooth
zero-set flatness. The contour power sums prove the local finite
correspondence; no external desingularization theorem is imported.

For the continuation result check every denominator in (6.2)–(6.4), then
verify the actual trace satisfies the new ODE on the entire ASSUMED interval
before invoking Lipschitz uniqueness. For the failure, verify (5.5), (5.7),
the polynomial diagnostic (7.1)–(7.2), and the full-source expansion (7.4).
No numerical evidence is used. Native theorem retrieval was diagnostic;
none of its returned results is imported into a proof.

This is a completed author checkpoint requiring a different reviewer for
its mature local claims. It is not M/N2, does not warrant a whole-problem
verifier or Lean submission, and does not end R007. The unique HARD_END is
unchanged at `2026-10-18T21:21:40.818543Z`.
