# Full next adjoint test and the leading obstruction to a zero-load multiplier

Stage11r2 A01. AUTHOR_UNVERIFIED. This is a concrete continuation note,
not a fact, a new incident field, or a claim of source exclusion.
It uses the original fields and notation of WHOLE_NEARFIELD_PAIRING.md.

## 1. The exact response to the proposed original-source load

Fix epsilon and use the compact ambient multiplier
z=chi_epsilon c J_nm. On each whole original own exterior define

    v_i=(partial_d-ik)U_i,
    Z_i|Gamma_i=-z(d.nu_i)q_i, L0 Z_i=0, Z_i outgoing.

The complete outgoing Dirichlet solution exists by the one-obstacle
scope of accepted edce6d1507222d53. Since v_i is the differentiated
SAME actual scattered field, it is outgoing and its complete trace is
(d.nu_i)q_i. Consequently the exact decomposition is

    Z_i=-z v_i+Y_i,
    Y_i|Gamma_i=0, L0 Y_i=C_z v_i, Y_i outgoing,
    C_z v_i=2grad z.grad v_i+(Delta z)v_i.                    (1.1)

No real-frequency interior inverse has been used. The equation defines
Y_i as Z_i+z v_i even before introducing any volume resolvent.

Let G_i^out(y,x) be the full outgoing Dirichlet Green function of G_i,
with L0,y G_i^out=-delta_x and zero trace on all Gamma_i.
Let a=chi_epsilon c I_R. Define the mathematical outgoing test V_i by

    L0 V_i=0, V_i|Gamma_i=a conjugate(q_i).

Then the complete proposed conormal response pairing has the exact
source expression

    int_Gamma_i a conjugate(q_i) partial_nu_i Y_i
                      =-int_G_i V_i C_z v_i.                 (1.2)

To check (1.2), use the outgoing-outgoing bilinear Green identity:
the outer sphere flux is zero, Y_i=0 on its whole wall, and the
fluid inner normal is -nu_i. Thus
int_G_i V_i L0 Y_i=-int_Gamma_i V_i partial_nu_i Y_i.
This also defines the weak trace pairing without requiring a
pointwise kernel near a boundary singularity.

Equivalently,

    V_i(y)=int_Gamma_i a(x)conjugate(q_i(x))
                          partial_nu_x G_i^out(y,x)dS_x,
    Y_i(y)=-int_G_i G_i^out(y,x)C_z v_i(x)dx.                (1.3)

All of Gamma_i enters the Green function and the response. A zero
trace of the load on the complement is not a zero normal response
there. This is why (1.2) is not replaced by a collar-only Dirichlet
inverse.

The original plane and whole physical source are explicit in the
forcing: with Phi_k=exp(ik|x|)/(4pi|x|),

    U_i=p-S_i q_i, v_i=-(partial_d-ik)S_i q_i
                            throughout the actual G_i,
    S_i q_i(x)=int_Gamma_i Phi_k(x-y)q_i(y)dS_y.              (1.4)

Every derivative of z is given by (8.8),(8.9a) of the whole manuscript.
No q_i, source zero, incident term, resonance or complementary wall
has been prescribed or removed.

On E the two v_i agree. The two Y_i in (1.1) need not agree: they
are responses of DIFFERENT complete own exteriors, and their full
source support includes their distinct true-fluid sectors. The
difference of (1.2) over i=1,2 therefore does not cancel by far-field
equality of the original U_i. Proving a new relation on these exact
responses is the independent remaining calculation.

## 2. A direct local check: a scalar multiplier cannot carry a varying
trace without a Helmholtz forcing

Let H be any smooth scalar ambient multiplier on a tube of the exposed
curve. Suppose L0(H U_i)=0 on an actual open fluid sector near the
curve. Since L0 U_i=0 there, this says C_H U_i=0.

Write its finite transverse Taylor expansion as

    H=H0(s)+H_X(s)X+H_Y(s)Y+H2(s,X,Y)+O(r^3),

where H2 is homogeneous quadratic. The actual leading field is
alpha h_n(s) H_n(X,Y), with H_n=Im(X+iY)^n and alpha h_n nowhere zero.
At transverse degree n-1, C_H U_i has exactly

    2alpha h_n(H_X partial_X+H_Y partial_Y)H_n.

The two derivative polynomials are independent, so H_X=H_Y=0
on the whole curve. In particular their s derivatives vanish.

At degree n, the longitudinal part of the commutator is

    alpha h_n[(H0''+2ell_n H0')H_n-2n tau H0' C_n],
    ell_n=h_n'/h_n, C_n=Re(X+iY)^n.                         (2.1)

The quadratic transverse contribution is
alpha h_n Delta_perp(H2 H_n).
Write H2=q0 r^2+qC C_2+qS H_2. Direct polynomial multiplication gives

    Delta_perp(r^2 H_n)=4(n+1)H_n,
    Delta_perp(C_2 H_n)=4n r^2 H_(n-2),
    Delta_perp(H_2 H_n)=4n r^2 C_(n-2).                     (2.2)

For n=2 use H_0=0,C_0=1. None of the terms in (2.2) has the C_n
angular component. Curvature corrections raise transverse degree,
and terms involving the first odd physical field section multiply
the already-zero H_X,H_Y. Thus the C_n coefficient in the complete
degree-n equation is precisely -2alpha n tau h_n H0'.

A polynomial that is zero on the actual open angular sector is the
zero polynomial. Since tau is nowhere zero, H0'=0. Hence

    C_H U_i=0 near the exposed curve  ==>  H|gamma is constant. (2.3)

This is only a necessary statement about a scalar multiplier. It
does not assert that every such H is constant off the curve.
It uses finite physical jets and no extension into material.

For the based geometric multiplier H0=c I_R, the value at s=0 is
zero. If its forcing vanished, (2.3) would give I_R identically zero
and hence R identically zero. For H0=c J_nm it would give J_nm=0.
There is no hypothesis asserting either of these conditions in the
general P-zero layer.

The explicitly surviving leading cosine forcings are

    -2alpha n tau h_n c[rho_1 R+(N+2)u I_R/2],
    -2alpha n tau h_n c[
         rho_2((D9/2)Q5+12D1 Q7)+(N+2)u J_nm/2].            (2.4)

Equations (2.3)--(2.4) rule out deleting the forced correction merely
because the chosen multiplier is a geometric primitive. They do
NOT imply that the complete paired conormal responses (1.2) are
nonzero or have a sign; cancellation of those pairings is a separate
nonlocal question.

## 3. The precise next decision

Evaluate or bound the signed combination of the two quantities (1.2),
with the parity sum-source term from the main manuscript included.
A useful result must relate that COMPLETE quantity to R_nm in
MAIN26, or constrain the simultaneous eighth/ninth equation.
The local sine/cosine forcing, a positive radiation norm, and a
renaming of the nonlocal response are insufficient.

This test uses a global own-exterior Green function and the original
unit-plane source. It is mathematically distinct from the already
dependent A06 formal-column Green row and from the completed local
Rellich stress. No assumption about equality of auxiliary responses
has been made.

