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

Section 4 fixes a particular antisymmetric conormal response, including
its wall signs, and computes its first exact reduction. Evaluate its
complete near-field part and determine whether it constrains R_nm in
MAIN26 or the simultaneous eighth/ninth equation. Such a connection
is still unpaid. Any comparison with the main source form must also
retain its cross-wall blocks and, when lambda=-1, its extra sum source.
The local sine/cosine forcing, a positive radiation norm, and a
renaming of the nonlocal response are insufficient.

This test uses a global own-exterior Green function and the original
unit-plane source. It is mathematically distinct from the already
dependent A06 formal-column Green row and from the completed local
Rellich stress. No assumption about equality of auxiliary responses
has been made.

## 4. A fully specified antisymmetric own-exterior response

Here is a definite choice for the next calculation; it refines the
individual quantities (1.2). Put

    a=chi_epsilon c I_R, b=chi_epsilon c J_nm,
    delta_i=d.nu_i, f_i=delta_i q_i,
    omega_1=1, omega_2=lambda.

The f_i are the exact traces of the actual outgoing fields v_i. They
are not independently chosen controls. For any real compact smooth
multiplier h, let Z_i[h] solve the outgoing Dirichlet problem with
trace -h f_i and set Y_i[h]=Z_i[h]+h v_i. Then

    L0 Y_i[h]=C_h v_i, Y_i[h]|Gamma_i=0.                 (4.1)

All fields here are defined on the complete original own exterior.
Define the proposed scalar

    A_epsilon=sum_i omega_i Im int_Gamma_i
       conjugate(f_i)[a partial_nu_i Z_i[b]
                            -b partial_nu_i Z_i[a]].       (4.2)

No term in (4.2) is unspecified. The signs omega_i are the two
diagonal wall signs eps_i eta_i of the main pairing. This motivates
the test but does not identify (4.2) with the main two-wall form.
That form also contains cross-wall terms, which remain present in
the complete comparison (8.4)--(8.11) of the main manuscript.

There is an exact useful first reduction. Inserting (4.1), the terms
-ab partial_nu v_i cancel. The remaining local normal-multiplier term
is

    [b partial_nu_i a-a partial_nu_i b]|f_i|^2,

which is real. Consequently

    A_epsilon=sum_i omega_i Im int_Gamma_i
       conjugate(f_i)[a partial_nu_i Y_i[b]
                            -b partial_nu_i Y_i[a]].       (4.3)

Thus this particular antisymmetrization isolates the complete forced
conormal response. It does not allow that response to be set to zero.
For a concrete volume expression, let V_i[a] be outgoing homogeneous
with trace a conjugate(f_i). The bilinear full Green identity gives

    A_epsilon=-sum_i omega_i Im int_G_i
                 [V_i[a] C_b v_i-V_i[b] C_a v_i].          (4.4)

Every derivative of a,b is printed in (8.8)--(8.9a) of the main body.
The two whole G_i enter (4.4); their auxiliary responses are not
identified on E.

One can also identify exactly which part of the full exterior response
is tested. Let Lambda_i map smooth Dirichlet data on all Gamma_i to
the material-normal derivative of their unique outgoing solution.
Use the boundary pairing <g,h>=int_Gamma_i conjugate(g)h, and define
the Hermitian forms

    H_i=(Lambda_i+Lambda_i^*)/2,
    R_i=(Lambda_i-Lambda_i^*)/(2i).

Adjoints here are with respect to this pairing; identities can be read
as smooth-data sesquilinear forms, so no unmentioned domain choice is
needed. Both forms use the complete original exterior. Since
partial_nu_i Z_i[b]=-Lambda_i(b f_i), (4.2) becomes

    A_epsilon=-2 sum_i omega_i
                      Im <a f_i,H_i(b f_i)>.              (4.5)

To check the factor, write z_H=<a f,H_i(b f)> and
z_R=<a f,R_i(b f)>. Hermitian symmetry gives
<b f,Lambda_i(a f)>=conjugate(z_H)+i conjugate(z_R).
Subtract this from z_H+i z_R. Its imaginary part is exactly
2 Im z_H. This proves (4.5) without assuming any symmetry or
positivity of the specific physical data.

For an outgoing field with trace g and FF4 far field F_g, the complete
flux identity with inner fluid normal -nu_i is

    <g,R_i g>=k/(16pi^2) int_S2 |F_g|^2 >=0.              (4.6)

Indeed Im div(conjugate(u)grad u)=0, and the outer outgoing flux is
the displayed positive quantity. Its inner flux is -Im<g,Lambda_i g>.
The two balance. Nevertheless R_i cancels from (4.5). Hence even the
positive radiation of these mathematical responses does not give a
sign for this antisymmetric conormal test.

Equations (4.3)--(4.6) specify the exact remaining scalar for the next
test: a signed pairing through the Hermitian part of two complete
own-exterior Dirichlet-to-Neumann maps, evaluated on the ORIGINAL
traces f_i and the fixed two primitives. Its asymptotic and any
relation to the complete MAIN26 remainder are not proved here.
In particular it must not be assigned the normalization of (S2)
before its own local terms and cross-wall comparison are computed.
This is an independent operator calculation still to do, not a
claim that the local logarithmic identity has closed the source.
