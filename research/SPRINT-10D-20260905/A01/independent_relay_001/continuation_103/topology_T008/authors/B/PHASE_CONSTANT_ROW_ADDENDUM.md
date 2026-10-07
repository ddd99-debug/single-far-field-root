# Complete linear constant row in the actual positive-phase test

AUTHOR_RESEARCH narrow scope clarification after lead author checking.
ACTUAL_POSITIVE_PHASE_TEST.md is preserved literally. This addendum makes
its section 4 residual profile explicit. No reviewer/service verdict is
involved, and the no-crossing conclusion is unchanged.

## Definitions and exact linear identity

At the ACTUAL starting full-zero state use the phase-normalized normals,
real operators R,J_b, scalar constant c0=v alpha/gamma and source forcing
e(f)=c0 J_b M(e^(-i chi)f) from the main core document. Set

    Wgt=J_B b_R,
    Wj=integral_S2 Wgt P_j dOmega, j=0,1,2,
    omega_j=Wj/W0, j=1,2.

W0 is nonzero by the actual local flux premise. Wgt is the FULL actual
area/normal product; its infinite modes are not replaced by the seed.
For every genuine source f and every real inner normal h, the linear
shell identities at this full-zero state give

    integral Wgt e(f)=0,    integral Wgt A h=0.

Let h be the COMPLETE high-row solution for f, and recover the real outer
speed k=-R[M(e^(-i chi)f)-E(a h)]/b_R. Define the complete scalar residual

    d=e(f)-A h.

Then d_j=-C_S(f)_j for j=1,2, all d_j with j>=3 vanish, and the weighted
identity forces

    d0=-omega_1 d1-omega_2 d2,
    d=d1(P1-omega_1 P0)+d2(P2-omega_2 P0).             (1)

The complete phase-normalized physical linear residual Vlin has R Vlin=0
and c0 J_b Vlin=d. Since J_b=S when R Vlin=0, and F=RF+zeta SF,

    Vlin=(zeta/c0)d
       =-(zeta/c0) sum_(j=1,2) C_S(f)_j(Pj-omega_j P0).          (2)

This is the full linear residual, including its generally nonzero constant
component. It is not just a zeta P1/P2 profile. At the spherical seed the
weight is constant and omega1=omega2=0; at an actual deformed state that
simplification is unjustified.

## Applied to the finite phase perturbation

For the actual f_theta=t(e^(-i theta)-1)p,

    C_S(f_theta)=epsilon t[(cos theta-1)r-sin theta ri].          (3)

Equations (1)--(3) determine the constant as well as both low rows using
the actual weight and the complete solved high response. In the old local
selected set omega_j=O(t); the leading constant can therefore be
O(t²|theta|). It is still LINEAR in theta at fixed t. In particular it
cannot generally be absorbed into the O(t²theta²) Taylor remainder.

The precise nonlinear conclusion of the phase test is

    F_new=Vlin+R2,       ||R2|| <= C delta^-40 t²theta²,          (4)

in the declared smaller angular norm and consistently pulled/rephased
coordinates, with Vlin given by (2). Exact recentering and its quadratic
source-center adjustment belong to the remainder accounting; they do not
delete the linear constant in (1).

The old lemma that a remaining CONSTANT residual is quadratic assumed that
ALL nonconstant rows had been canceled first. Its hypothesis fails here
because rows 1 and 2 remain. It is not used to promote the full residual
to quadratic size. Only the genuine Taylor remainder relative to the
COMPLETE linear residual is quadratic in (4).

No source-column rank, fold sign or nonlinear zero-control crossing follows
from this clarification. The missing arrow remains an attained complete
zero-control state/crossing beyond old coverage with all core/tail budgets.
