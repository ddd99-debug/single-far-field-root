# Actual p and half-target radiative correction test

AUTHOR_RESEARCH. This is the continued joint test requested after the
fixed-wall source-rigidity result. It uses an actual OLD positive-t zero
state as origin, never an assumed target zero. No new numerical solve.

## 1. Actual target response with its two distinct normal provenances

Fix S=(A,B,t,u,v,chi,z), 0<t<1, M g=0, g=(1-t)q_z+t p. All walls,
measures and operators here are this state's actual ones. Let

    lambda=(tau-t)/(1-t), c=(1-tau)/(1-t), c+lambda=1,
    g_tau=c g+lambda p=(1-tau)q_z+tau p,
    F_p=Tr_B U_A[p], a_p=partial_nuA U_A[p],
    n_p=partial_nuB U_A[p], b_p=partial_nuB U_B[p],
    a_g=partial_nuA U_A[g], b_g=partial_nuB U_B[g].

At tau=1 and tau=1/2 these are precisely the required sources. The
complete ACTUAL fields, without any modal approximation, satisfy

    F_tau=lambda F_p,
    a_tau=c a_g+lambda a_p,
    n_tau=c b_g+lambda n_p,
    b_tau^outer=c b_g+lambda b_p,
    n_tau-b_tau^outer=Lambda_out F_tau.                (1)

Thus n_tau is the normal of the inner response at the trial outer wall;
b_tau^outer is the normal of the OUTER material response. Membership R
always uses the latter. Moving the trial B evaluation in the full trace
equation necessarily uses n_tau, so (1) is retained explicitly.

For these fixed materials let E_AB=Tr_B P_A and Lambda=Lambda_out on B.
The full real normal derivative at this unmatched target is

    L_tau(h_A,h_B)=-E_AB(a_tau h_A)+n_tau h_B.          (2)

Real h are genuine smooth normal velocities; for sufficiently small
time their ambient collar diffeomorphisms preserve both ball topologies,
strict positive separation and connected exteriors. They are not chosen
complex boundary loads. Equation L_tau h=-F_tau is only a first-order
Newton equation, not a finite corrected zero.

## 2. Complete radiating adjoint and its exact source-specific cost

Use the Hermitian L2 adjoint Lambda*=Lambda_in. It follows by Green
pairing outgoing and incoming fields; incoming here is a dual problem,
not a changed physical incident. Define

    J_tau=Im int_B conjugate(F_tau) Lambda F_tau dS,
    psi_tau=i(n_tau-Lambda* F_tau),
    bfun_tau=Im(conjugate(Lambda* F_tau) n_tau).        (3)

The source-free outgoing field U_A[g_tau]-U_B[g_tau] has trace F_tau.
Its whole outgoing flux gives J_tau=||w_tau^infinity||_L2(S2)^2 in
normalized k=1 with w=e^(ir)w^infinity/r. J_tau>0 whenever F_tau!=0.
Other far-field conventions change only the stated positive factor.

The full shell Green identity gives E_AB* n_tau=a_tau+D_AB* F_tau,
where D_AB=Lambda E_AB. Hence

    E_AB* psi_tau=i a_tau,
    (psi_tau,-E_AB(a_tau h_A))_R=0,
    (psi_tau,F_tau)_R=-J_tau,
    (psi_tau,n_tau h_B)_R=-int_B h_B bfun_tau.          (4)

Here (f,h)_R=Re int conjugate(f)h. The sign in the third identity uses
Im int conjugate(n_tau)F_tau=0, which is the actual shell Green current
identity with zero inner trace. All surface terms are retained.

Every full real Newton correction of (2) must consequently satisfy

    int_B h_B bfun_tau=-J_tau.                        (5)

If bfun_tau=0 and F_tau!=0, NO such joint first-order radial correction
exists. If bfun_tau!=0, (5) forces the exact source-relative lower cost

    ||h_B||_L2(B) >= J_tau/||bfun_tau||_L2(B).          (6)

In particular h_B=0 is impossible, regardless of all inner controls,
all shell eigenmodes or analytic weights. This is the old C099 physical
residual annihilator, reconstructed for these actual task sources; it
is not claimed to be a new universal obstruction.

The target-specific functions are explicitly

    J_tau=lambda^2 J_p,
    bfun_tau=lambda c B_cross+lambda^2 B_p,
    B_cross=Im(conjugate(Lambda* F_p)b_g),
    B_p=Im(conjugate(Lambda* F_p)n_p).                 (7)

At tau=1: c=0, lambda=1, so the data are J_p,B_p for the original p.
At tau=1/2: c=1/[2(1-t)], lambda=(1/2-t)/(1-t); the full cross term
in (7) remains. It cannot be dropped on the ground that M g=0.

For the available old small-positive-t states, F_p is nonzero by the
source-rigidity proof (and by the old seed-continuity test). For tau
different from t, including both targets when t<1/2, J_tau is therefore
strictly positive. This is an exact positivity statement about the full
field, not a computed value or a near-root claim. Neither B_p nor
B_cross has been evaluated on an attained new state in this lane.

## 3. Test against the entire spectral condition and true centering

At S the entire axial E has a real basis phi1,phi2. Put

    A1=alpha1^2, A2=alpha1 alpha2, A3=alpha2^2 on boundary A,
    B1=beta1^2, B2=beta1 beta2, B3=beta2^2 on boundary B.

The three equations D(h)=0 say int_A h_A A_j=int_B h_B B_j.
They use the real energy/mass derivative, not derivatives of sorted
eigenvalues; all actual normal and surface factors are included.

The three functions A_j are linearly independent. A polynomial relation
between their products, on an open patch where alpha1!=0, constrains
alpha2/alpha1 to the finite root set of a real quadratic. On a connected
subpatch this ratio is constant; the corresponding eigenfunction
combination has zero Dirichlet and normal data on that patch. Extending
it by zero across the patch and applying constant-coefficient unique
continuation gives dependence of phi1,phi2, a contradiction. The cases
of a constant/linear polynomial relation give the same conclusion.

Thus the actual 3-by-3 Gram of A_j is invertible, and any specified
smooth real h_B has a smooth real h_A=sum r_j A_j realizing its three
spectral moments. This is a statement about actual normal velocities;
these A_j generally have infinitely many angular degrees.

The centered condition is int_A y3 h_A=0 since center(A)=0. It can be
included by adjoining A4=y3 and right side zero whenever these four
functions are independent. That condition holds throughout a sufficiently
small actual neighborhood of the two-sphere seed: at the seed the first
three span 1,P3,P3^2 and A4=a P1; these are independent polynomials.
Continuity of the COMPLETE spectral subspace, mass-orthonormal frame,
actual surface and these finite integrals preserves positive Gram
determinant. It does not require a differentiable selected solution map.
This centered extension is asserted only in that old neighborhood, not
on arbitrary geometry or through a spectral crossing.

If bfun_tau!=0, choose the actual smooth real outer velocity

    h_B=-J_tau bfun_tau/||bfun_tau||_2^2.              (8)

It satisfies (5). The preceding actual inner moment solve can enforce
D(h)=0, and in the specified old neighborhood also true centering, for
that same h_B. Consequently adding the COMPLETE three spectral tangent
conditions does not by itself turn the single radiative moment (5) into
a joint obstruction. This is only simultaneous compatibility of these
necessary conditions; the entire function L_tau h+F_tau is still untested
and generally remains. No q or beta coefficient has been declared free.

If bfun_tau=0, the scalar adjoint does give a genuine first-order
obstruction at that actual target pair. Establishing this zero on any
available C104 state, or showing it forces an unavoidable barrier along
a target-directed physical path, has NOT been accomplished. Missing
evidence for its nonzero value is not evidence that it vanishes.

## 4. Exact researched boundary of this stronger test

The ORIGINAL p trial has the actual positive J_p and the concrete
unevaluated function B_p. The HALF trial has (7), including its actual
cross function. They are all computable from the true forward/incoming
boundary problems at an attained starting state, but no floating solve
or scan is authorized or performed. Formal replacement of these data
by a favorable sign or by free complex beta coefficients is invalid.

Even an exact B_p or B_cross value deciding scalar compensation would
not decide the entire real radiation equation. Formula (8) satisfies
only one real functional. The corresponding inner moment solve supplies
only D=0 and the barycenter equation. All other radiation components,
the high-to-core and core-to-tail terms, actual weighted constant row,
normal variation, changed spectral projection and nonlinear geometry
remainder remain. No analytic norm or positive-width budget for (8) is
inferred from its L2 cost. Small residual norm is not a zero.

First open joint arrow: establish a complete source-specific real
correction (or a nonautomatic obstruction to it) for these actual target
loads, after all spectral, centering and radiative compatibility has
been imposed, on attained states with positive cumulative geometry and
analytic margins. The present test is not a terminal bridge.

Dependencies used as proofs: full C099_B_SOURCE_ANNIHILATOR and
C099_B_PROOF for the reconstructed adjoint; C069 full outgoing/shape
foundation; actual T009 source definitions; C103 source proof and
complete shell count. No historical verdict is a premise. No new
external paper or executable computation is involved.
