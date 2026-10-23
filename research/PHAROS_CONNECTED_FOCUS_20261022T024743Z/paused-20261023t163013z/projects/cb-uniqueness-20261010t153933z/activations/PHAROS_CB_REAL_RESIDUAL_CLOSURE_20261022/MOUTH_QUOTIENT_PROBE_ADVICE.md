**Moving-mouth quotient: source-feasibility discrimination card**

ADVICE_ONLY / COUNTERPRESSURE — existing sub66 — 2026-10-23 UTC.
Native `affc6ad13adab66d` supplies the two finite physical decreases,
their full finite costs and the restricted fixed-endpoint floor, not H.
This card does not re-audit it, change the actual design, or overlap
R24/N51/R40. New deductions below are advice for a future worker to verify.

**Verdict.** D2 is an additional, target-specific nondegeneracy
test. Neither nonzero dipoles, positive quadrature weights, nor the
accepted conormal transversality makes it nonzero. Orthogonality alone
does not force it to vanish either. Exact symmetry or an additional
placement-stationarity hypothesis could force zero; neither is supplied
for these two mouths of the frozen design. Neighboring old columns give
a substantive smallness mechanism even when exact cancellation fails.

**Exact object to test.** Keep B, C, the complete master X inner product,
every final existing endpoint, and the state tau*=15/16 fixed. Write

    T=Pg, e(y)=(P_y,FF4(P_y)), E a=sum_p a_p e(y_p),
    K_pq=<e(y_p),e(y_q)>_X, b_p=<e(y_p),T>_X,
    a=K^{-1}b, Q=I-proj_(ran E), r=QT, d_n=||r||>0,
    eta(y)=<r,e(y)>_X.

The first slot is conjugate-linear. ALL final endpoints, including the
feedback endpoint, enter K and Q, in both complex phases. The deleted
reference point p0 is absent. The proposed moving indices remain only
w and, if needed, w2 from the prior advice; velocities are real tangent
vectors, with the old Q frozen. Source differentiability follows from
the separated kernel bounds in native P (1.4)–(1.6).

The source weights at this state are exactly

    alpha_p=rho_* sigma_p* (r_p1+i r_p2),
    alpha_feedback=rho_* zeta,
    sigma_w*=31/16, sigma_w2*=1,

with the actual compensated near strengths and the single fixed feedback
row retained. These are generally COMPLEX; positive strengths do not
turn them into positive real weights. They are not the projection
coefficients a_p. The source branch has c=rho c0; the complete three-mode
equation and full Gram/load still determine that branch. The finite-h
physical third coefficient and transfer error are not set to zero.

For any differentiable linked source continuation through this state,
with only those mouths moving and coefficient/root/balance changes
included, source bookkeeping gives

    Q dot R_src = -V(v),
    V(v)=Q sum_p alpha_p D e(y_p)[v_p],
    (1/2) d/dt ||Q R_src(t)||^2 at 0 = -B(v),
    B(v)=Re sum_p alpha_p D eta(y_p)[v_p].                 (1)

All coefficient derivatives multiply old columns and disappear from
this FIRST quotient derivative. Their full-field and compensation costs
remain. This does not differentiate the physical C0 approximation.
For coordinate velocities, the exact test vector has entries

    ell_pj=Re(alpha_p h_pj),
    h_pj=<T,partial_j e_p>-sum_q conjugate(a_q)<e_q,partial_j e_p>.

If both signs of every selected tangent velocity are admissible, a
positive B exists precisely when this real covector is nonzero on that
admissible space. No sign choice helps when it is zero. A nonzero complex
h_pj can still give ell_pj=0 by phase quadrature with alpha_p.

**Strongest signed identities available from the carrying source.**
Orthogonality gives eta(y_p)=0 as a complex equality at every old point,
but not D eta(y_p)=0. The Poisson representation gives the exact identity

    integral_Gamma g(y) eta(y) dS_y = <r,T> = d_n^2.        (2)

There is NO conjugate on g here. This proves that eta is not identically
zero; it supplies no pointwise sign or nonzero gradient at w or w2.
Finite double zeros are compatible with (2).

More specifically, let H_raw be the complete original positive periodic
rule before its one row is replaced, let
gamma_0=s^2 J(theta_p0) g(theta_p0), and set
Q_raw=T-H_raw c0. Every raw node other than p0 is still in the old span,
so native P (2.2) and (9.1) give

    d_n^2 = gamma_0 eta(y_p0) + <r,Q_raw>,
    |<r,Q_raw>| <= d_n C_Q s^4.                          (3)

Here y_p0 is a diagnostic reference point, not a proposed new port.
Perturbed rows give the analogous identity with their complete signed
error. Because eta(y_w)=0, eta(y_p0) is the integral of D eta along the
short source-coordinate segment from w to p0. Thus (3) concerns an
AVERAGED derivative, and only a bound such as d_n>C_Q s^4 makes its real
main contribution definitely positive. No such lower bound is supplied.
It gives neither the initial derivative at w nor a sign with alpha_w in
place of gamma_0. Their phases are close to leading order, not identical;
a small phase error can dominate a nearly cancelled real pairing.

The passive-rescaling term in the full residual must remain signed.
Rewriting R_src=(1-rho)T+rho(T-Hc0) does not create a free quotient
direction: Q(T-Hc0)=r exactly, so these two pieces sum back to r.
The leading deleted-row field L and its O(s^3) remainder do not identify
the direction or size of r separately.

**Three distinct ways the proposed signal can disappear.**

| Mechanism | What would actually establish it | What the current source establishes |
|---|---|---|
| Old-column orthogonality | To kill D2 one additionally needs Re(alpha_p D eta)=0 on the permitted velocities. | Only eta(y_p)=0. Differentiating a moving normal equation also differentiates r; it does not set D eta=0. |
| Symmetry | A symmetry must preserve T, the final span and the exact X inner product. If it fixes a mouth and reverses a tangent direction, eta's derivative in that direction is zero. Symmetric coupled velocities can also cancel weighted terms. | Axisymmetry of g and a periodic RAW grid are insufficient. Replacing one grid endpoint by y_* breaks the raw cyclic symmetry; the final list also fails the corresponding axial reflection fixing the feedback point. Row perturbations additionally need not preserve the alpha weights. Any remaining symmetry must be checked on the actual norm and data. |
| Optimized placement | For a variable endpoint list, the derivative of the best complex-weight error is -2 Re sum_p a_p D eta[v_p]. Stationary placement therefore kills the a-weighted pairing. It kills D2 if, for example, alpha=a; real pointwise multiples also suffice under independent endpoint stationarity. | P (9.1) optimizes coefficients at a FIXED list. It does not optimize locations, and it does not identify a with the physical source alpha. Stationarity of the projection distance alone would not settle D2 with different complex weights. |

A decrease of the frozen quotient in (1) is also not, by itself, a
decrease of the best-approximation distance for the NEW endpoint span.

In the symmetry test, do not silently replace X by a rotation-invariant
equivalent norm: projections change with the inner product. In
particular a Cartesian multi-index H2 derivative sum is not automatically
invariant under every axial rotation. The accepted near-chart condition
Im(conjugate(g)g')!=0 concerns the conormal balancing mechanism, not the
far-mouth dual function eta.

**A stronger counterpressure than exact symmetry: old-grid interpolation.**
At each proposed mouth there are surviving old nodes in each coordinate
direction. A finite-difference stencil for partial_j e_p lies in ran E.
For q+1 distinct suitable old stencil nodes and the corresponding fixed
coordinate derivative bound Ktilde_(q+1), Taylor's remainder suggests the
following estimate for a worker to check:

    ||Q partial_j e_p|| <= C_q s^q Ktilde_(q+1),
    |partial_j eta(y_p)| <= d_n C_q s^q Ktilde_(q+1).      (4)

The stencil must avoid the deleted point; one-sided surviving neighbors
suffice at w and w2. This is a finite stencil on the EXISTING list, not
an added quadrature or an n->infinity update. Already q=1 suppresses the
linear quotient field of an O(s) coordinate transport with O(s^2) alpha
from the raw O(s^3) scale to O(s^4), at the stated derivative constants.
Higher fixed orders may suppress it further. Constants and d_n must both
be retained: (4) is not a relative-price obstruction, since d_n can itself
be very small. It explains why a nonzero raw dipole is weak evidence.

**Initial freedom has a limited role.** Before an initial design is
frozen, the accepted construction permits an admissible theta_*, finite
n and real row perturbations of total size at most s^8. For fixed
endpoints those row perturbations do not change Q, r or eta. They can
conditionally break an alpha-phase cancellation if D eta is already
nonzero and the other initial conditions retain slack; they cannot
remove a zero D eta. Such a perturbation may produce only a tiny signal.
Choosing theta_* differently changes the projection problem and needs
an actual existence/nondegeneracy argument satisfying all source
conditions. Neither freedom licenses a genericity assertion about the
already frozen list, a new feedback phase after the update, or a free
rotation of the linked complex weights. No reselection is proposed here.

**Decisive worker evidence.** First certify the actual ell_pj vector,
its restriction to feasible compensated velocities, and an error bound
which resolves zero versus nonzero. Exact symmetry/stationarity can be
a zero certificate; a small numerical value cannot. Then quantify both
the angle B(v)/(d_n||V(v)||) and the permitted displacement, not just B(v)>0.
A useful finite-source certificate could bound

    ||Q R_src(t) - [r-t V(v)]|| <= M t^2/2

and exhibit a legal t for which, with independently proved SAME-h
physical errors E_old<d_n, E_new and a fixed 0<q_quot<1,

    ||r-t V(v)|| + M t^2/2 + E_new
                         <= q_quot (d_n-E_old).           (5)

A direct finite secant may replace this Taylor certificate. It must also
give strict net improvement of the COMPLETE X residual and retain the
near-balance, positive-strength, chart and geometry reserves. The old
fixed-route physical error bound does not cover moving endpoints; route
length/calibration, full receiver and same-root transfer remain unpaid
at the existing h*. No smaller h is selected to repair the test.

If ell vanishes, only this first-order test fails; a second-order or
finite secant gain is not thereby disproved. If ell is nonzero but tiny,
neither affordability nor a fixed-factor gain follows. A future concrete
check, if main judges it necessary, should be assigned to a worker using
`pharos compute`: certify the full-X Gram/derivative integrals and solve
errors on the exact finite parameters, guarding against cancellation in
||T||^2-b*K^{-1}b. No computation was performed for this card.

Carrying reads: native `fact_get(affc6ad13adab66d)` statement;
`workers/stage11r2a/round23_r22_whole_gate/P.md` §§1–4, opening of §6,
and §9; the corresponding S; complete
`STRUCTURED_REENTRY_ALTERNATIVE_ADVICE.md`, GM `bcadaf2dff1db045`, and
the current INTERFACE. No new theorem status or physical direction is
claimed. Only this advice file was written. No actor/gate/Goal operation,
mathematical computation, protected/frozen edit, worker-private-memory
access or other-project access occurred.
