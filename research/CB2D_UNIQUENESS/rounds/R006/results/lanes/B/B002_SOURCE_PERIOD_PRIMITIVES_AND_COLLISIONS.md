# R006 B002 — complete source-period primitives at compact mixed collisions

RH_MODE=RETHLAS_ONLY. Author research. The old entire-test source period
is explicitly REUSE: it appears in R005 SYNTHESIS_002 and is rederived
below. The extension here pays a different technical point: its primitive
has a canonical continuous trace on finite actual source charts, so a
compact boundary cycle does not require individually C1 root labels to
carry its original source period. This removes a regularity assumption
from a conditional compact-cycle calculation; it does not exclude a cycle
or prove M.

## Hypotheses and definitions

All fields are those of the original fixed unit plane and actual inner
source. Let X be the connected logarithm cover of G x G* with exp(ell)=P.
Let S have its canonical lift to X. Define

    alpha(f,T)=T(f_z dz-f_w dw)-f(T_z dz-T_w dw).

For an entire Helmholtz test T(z,w), meaning T_zw=-(k^2/4)T on C^2, put

    I_T = integral_Gamma q(a) T(a,conj(a)) ds_a.

These are mathematical tests of the same field, not new physical
scattering experiments. Retain all source logarithms and actual q. The
complete source representation and interior identity are the R002 ones.

## 1. Reconstruct the exact old period

Direct differentiation gives

    d alpha(U,T)=-2(T U_zw-U T_zw) dz wedge dw=0.

The fundamental group of X is the kernel of (m,n)->m+n, hence consists
of (m,-m). Its generator is a physical exterior loop. On the actual
source boundary U=0, and d_-U=i q ds for the counterclockwise
orientation and material-to-fluid normal. Approximation by exterior
parallel loops, using the actual C1 traces, therefore gives

    integral_gamma alpha(U,T) = i m I_T                 (1)

for every closed loop of X having winding pair (m,-m). The integer m is
the physical coordinate winding; it is not a radial deck increment.

On S define the holomorphic conormal differential

    omega = -i (U_z dz-U_w dw)|S = -2i U_z dz|S,

where the last equality uses d(U|S)=0. Since U|S=0, (1) gives

    integral_gamma T omega = m I_T.                    (2)

For T_theta=exp[-(ik/2)(exp(-i theta)z+exp(i theta)w)],

    I_Ttheta=-F(theta),
    integral_gamma T_theta omega=-m F(theta).          (3)

For the entire original H#,

    I_H#=-||F||_L2(S1)^2/(2pi),
    integral_gamma H# omega=-m||F||^2/(2pi).            (4)

All constants are the original two-dimensional normalization. In
particular a closed actual cycle with m nonzero must transport a nonzero
full source signal. Equation (4) has a signed complex contour integrand;
it is not a norm of the mixed conormal density.

The original unit plane enters the source q and nonzero F: if F were
zero, the outgoing scattered field would vanish and its boundary would
require p=0, impossible for the coefficient-one plane. The topological
formula (1) itself works for any actual field with the same zero-wall
and source hypotheses. No extra plane-specific exclusion has appeared.

## 2. Remove the period before taking any boundary limit

The global one-form

    beta_T=alpha(U,T)-(I_T/(2pi)) dz/(z-a0)             (5)

is closed. Its integral on every X loop is zero by (1). Thus path
integration defines a global single-valued holomorphic primitive K_T
on X, unique up to one fixed additive constant:

    dK_T=beta_T.                                      (6)

This uses the exact fundamental group and its paid generator period;
X is not called simply connected. With W_T=-i K_T, its restriction to S
satisfies

    T omega = dW_T - (i I_T/(2pi)) dz/(z-a0).           (7)

Equation (7) is the corrected primitive identity. Dropping its logarithmic
period would incorrectly force all of (2)-(4) to be zero.

## 3. Canonical continuous traces, including finite mixed collisions

Fix a finite closure point of X with finite actual ell. Choose one local
logarithm L0 and its actual integer n. The complete source traces make U
and its first derivatives continuous and bounded on a smaller product
of exterior closures. The entire T and its derivatives are bounded there;
the correction dz/(z-a0) is smooth because a0 is inside the material.
Thus every coefficient of beta_T is bounded and continuous there.

Two nearby points in this product fluid chart can be connected within a
slightly larger chart by a path whose length is at most C times their
Euclidean distance. Flatten each smooth source boundary to a half-plane,
join by finitely many segments, and move boundary pieces an arbitrarily
small distance into the exterior. The chart and inverse have bounded
derivatives, which gives the stated length bound. Integrating beta_T gives

    |K_T(x)-K_T(y)| <= C_T |x-y|.                     (8)

Therefore K_T, and hence W_T, has a unique locally Lipschitz trace on
every finite fixed-sheet product closure. This proof does not need the
actual root graph to cross a nonanalytic source wall, nor to have finite
length. R005 B006/A003 ensure that a compact finite mixed base set has
locally only finitely many actual integers; no global sheet bound at
infinity is inferred.

Consider now any continuous closed lifted boundary path c whose image is
contained in finitely many such finite mixed charts and is a limit of
actual S paths. Such a path is a conditional compact cyclic continuation,
not something inferred solely from positive mu(E). Assume the chart
values agree on their actual overlaps, as they do for continuation of
the same normalized branch. Define its conormal period by the right side
of (7): sum the endpoint increments of the continuous W_T traces and
integrate dz/(z-a0) by its local logarithms. The endpoint sums telescope,
and the logarithm increments give 2pi i m. Consequently its period is
exactly m I_T, independent of subdivision or approximation.

When c is piecewise C1, this is the usual integral of T omega. When
individual root labels are merely continuous at a collision, it is the
canonical period obtained from (7), and no unproved bounded variation is
asserted. Any approximating closed actual interior cycles with the same
winding have the same value already by (2); no dominated convergence of
their path derivatives is needed. A closed boundary path is NOT a license
to jump between distinct normalized branches at a common base point.

Thus the full original source period survives compact collisions without
the piecewise C1 root-label assumption used in the conditional R005 A004
source-pairing calculation. This is the exact incremental scope here.

## 4. Full density formula where a regular mixed trace exists

On a regular source arc z=gamma(t), w=phi(gamma(t)), tau=gamma'(t),
the original derivative jump gives

    U_z^ee=U_z^ie + i q(t)/(2 tau)
                    -(i/2) integral_t^T J_z(t_a)q(a) ds_a.

Therefore the actual conormal trace is

    omega = q_mix(t) dt,
    q_mix=q(t)-tau integral_t^T J_z(t_a)q(a) ds_a
                    -2i tau U_z^ie(gamma(t),phi(gamma(t))).       (9)

The corresponding formula for U# retains conjugate(q), its full mixed
field, and the same actual logarithmic integer. Equation (9) is not a
replacement of q by a free density. The complete mixed source field
contains the original plane, E, and every source logarithm. Where a
global actual mixed cycle has regular labels, substitute (9) in (3) to
obtain its full nonlocal angular source equality. At nonregular label
collisions the corrected primitive, not an unjustified line integral,
defines the same value.

The exact residual from replacing q_mix by q is the last two terms in
(9), together with the off-physical factor T_theta(gamma,phi(gamma))
instead of T_theta(gamma,conj(gamma)). Neither difference has been shown
to vanish or have a sign. The nonzero radiative pairing (4) is preserved,
but cannot be replaced by positivity of either residual.

## 5. Scope limitations and first unsupported implication

This calculation retains an old full source period and removes a specific
regularity debt for conditional compact mixed cycles. It does not prove
that E continues into such a cycle, that the z projection is proper,
that a real oval separates S, or that corner and infinity contributions
vanish. No averaging with mu|E/mu(E) is substituted for original disk mu.

For an open continued path, (7) keeps both endpoint primitive values and
the actual logarithm increments. If it reaches an unbounded coordinate
or unbounded sheet, estimate (8) has no global constant. An exhaustion
argument must retain those end terms. This is exactly where the compact
period identity cannot close M by itself.

First open arrow: the full original fixed source makes every actual
positive-mass mixed witness incompatible with its continued source
periods and its retained corner/infinity/end terms. This has not been
proved. No new independent source sign or exclusion of a class of actual
mixed witnesses is claimed.

Reproduction: differentiate alpha, compute the physical generator,
subtract its dz/(z-a0) period, prove the finite-chart path estimate,
and insert the complete N2b derivative jump before simplifying (9).
The source period is explicitly historical reuse, not a new R006 result.

Terminal verdict: CHECKPOINT.
