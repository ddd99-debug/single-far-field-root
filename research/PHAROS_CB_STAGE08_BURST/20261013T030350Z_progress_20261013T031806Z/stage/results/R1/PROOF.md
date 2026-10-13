# R1: Green/source consumer cross-check

Native helper reconstruction only; no fact submission or acceptance claim.
First formula saved 2026-10-13T03:12Z, before exposure to author drafts.

## 1. First check formula: shell signs

Let D_- have closure strictly inside D_+, with smooth complete walls, and put
Omega=D_+\overline{D_-}. Let nu_-,nu_+ point out of the respective obstacles.
Thus n_Omega=-nu_- on Gamma_- and n_Omega=nu_+ on Gamma_+.
Write L=Delta+k^2. If Lu=0 in Omega and u=0 on both walls, q_-=partial_nu_- u,
q_+=partial_nu_+ u, then for every smooth test z on the closed shell,

    integral_Omega u Lz
      = integral_Gamma_- z q_- - integral_Gamma_+ z q_+.        (R1.1)

This is the bilinear (no conjugation) Green identity. For Lz=0, including
z=p=exp(ik d.x), the right side is zero. This is automatic compatibility;
it cannot by itself separate p from a genuine shell state.

The sesquilinear version replaces z by conjugate(z) on the right and Lz
by conjugate(Lz) on the left. Resonances and complementary response will
be retained below. First unpaid arrow: obtain a nonautomatic restriction
on the actual paired normal sources while preserving the unit-plane load.

## 2. Complete resonant split and its conormal debt

Use (a,b)=integral conjugate(a)b. On any bounded open filled set O,
let A=-Delta_D be the variational Dirichlet operator, E=ker(k^2-A),
Pi its ENTIRE orthogonal projector, Q=I-Pi and R=(k^2-A)^(-1)Q.
For w in H^1(O), Lw=f in L2, put

    alpha=Pi w, z=RQf, ell=w-alpha-z.
    Pi ell=0, Lell=Pi f, ell-w in H_0^1(O).            (R1.2)

For a smooth shell and any complete orthonormal basis e_a of E,

    (e_a,f)=-integral_boundaryO (trace w) partial_n conjugate(e_a).
                                                               (R1.3)

All a, including the complete multiplicities, are imposed. At rough filled
boundaries the corresponding variational identity replaces the surface
notation. Define the complete weak conormal by

    B_O(eta,z)=(eta,Qf)+integral_O grad(conjugate eta).grad z
                            -k^2 integral_O conjugate eta z.
                                                               (R1.4)

It vanishes on eta in H_0^1(O). If Leta=0, then
B_O(eta,z)=(eta,Qf). In ambient distributions,

    L(1_O z)=1_O Qf-N_z,
    N_z(phi)=B_O(conjugate(phi|O),z).                  (R1.5)

Thus subtracting a zero-Dirichlet resolvent response changes ALL conormal
data by N_z; zero trace never permits deleting that term. Equations
R1.2--R1.5 reconstruct the interface already present in accepted cebb;
they are not submitted as new results.

## 3. Exact finite-sphere source consumer

Take S_R enclosing both obstacles, Omega_j=G_j intersect B_R, and the
outgoing spherical DtN Lambda. Define the nonhomogeneous original load
b_p=(partial_r-Lambda)p. Then partial_r U_j=Lambda(U_j|S_R)+b_p.
For any smooth z_j with Lz_j=F_j on Omega_j, Green gives

    integral_Gamma_j conjugate(z_j)q_j
      = (z_j|S_R,b_p)_S_R + (F_j,U_j)_Omega_j
        + (z_j|S_R,Lambda U_j)_S_R
        - (partial_r z_j,U_j|S_R)_S_R.                (R1.6)

If partial_r z_j=Lambda^*(z_j|S_R), the last two terms cancel exactly.
This is an incoming adjoint condition, not the outgoing one. For two
tests with equal value and derivative on S_R, subtraction cancels the
unit-plane load as well as the common response. A useful separator must
therefore retain a proved nonzero source load together with the volume
term, not simply subtract identical sphere traces.

R1.6 uses the full Omega_j, including all hidden common fluid with its
own field. It is valid before any limit to infinity and before any
Dirichlet spectral inversion.

## 4. All spherical channels, without a nonresonance assumption

Use orthonormal spherical harmonics Y_lm on the unit sphere, t=kR, and
h_l=j_l+i y_l. Spherical DtN acts diagonally by

    lambda_l=k h_l'(t)/h_l(t),
    Im lambda_l=1/(k R^2 |h_l(t)|^2)>0.               (R1.7)

The Wronskian j_l y_l'-j_l' y_l=t^-2 proves both the imaginary-part
formula and h_l(t)!=0 for real t>0. This excludes no interior j_l zero.
For the coefficient-one plane, the entire inhomogeneous source is

    p_lm=4pi i^l j_l(t) conjugate(Y_lm(d)),
    (b_p)_lm=-4pi i^(l+1)/(k R^2 h_l(t))
                                      conjugate(Y_lm(d)).      (R1.8)

Indeed k(j_l'-h_l'j_l/h_l)=-i/(k R^2 h_l). In particular an
interior spherical Dirichlet resonance j_l(t)=0 does NOT make that
incident channel disappear. Equations hold coefficientwise; smooth
data give the usual Sobolev-convergent complete expansions. No angular
truncation is an exact replacement for b_p.

If z is itself outgoing instead of incoming, R1.6 has the retained term

    (z|S_R,(Lambda-Lambda^*)U_j|S_R),                 (R1.9)

which is generally nonzero. Positive Im lambda_l is the radiative
quadratic form, not a sign for this mixed pairing with the complete
incident-plus-scattered U. For tests obtained from the same field on
the common exterior, both R1.9 and the original b_p term cancel upon
subtracting the two obstacles; neither supplies a leftover source sign.
