# C2 — signed finite-interaction boundary realization

AUTHOR CANDIDATE ONLY. No native submission. Absolute stop 2026-10-13T03:33:50.871359Z.

## First saved formula (2026-10-13T03:12 UTC)

Let the actual complete original sources be mu_j=q_j delta_Gamma_j,
q_j=partial_nu_j U_j, and let w_j be U_j extended by zero through D_j.
Then h=w_1-w_2 has compact support, Lh=mu_1-mu_2, and, with
Phi_k(x)=exp(ik|x|)/(4 pi |x|),

    Q(h):=integral (|grad h|^2-k^2|h|^2)
         =<mu_1-mu_2, Re(Phi_k)*(mu_1-mu_2)>
         =2 Re integral_Gamma_1 conjugate(q_1)w_2.       (C2.1)

The exact actual radiation matrix is

    H_ij=k^2/(16 pi^2) integral_S2(1-d.omega)
                 conjugate(A_i(omega)) A_j(omega)
        =(Fwd/2) [[1,1],[1,1]]_ij, A_1=A_2=-F.          (C2.2)

Thus the relative source has no positive radiation reserve. Formula
(C2.1) retains the real cross term on all hidden common-fluid interfaces;
it is a Helmholtz energy, not a positive norm. These are checked starting
identities from A29 Sections 2,3,7, not new facts.

The calculation to follow concerns the actual compatible finite-region
solution relation, with its entire Dirichlet eigenspace retained. The
unpaid arrow is a signed upper estimate for the complete multiplier load
or negative budget against E_s/2+E_D/k. No such estimate is claimed yet.

## 1. Explicit complementary tests on the actual filled region

In this section O is the actual bounded filled region G_j\closure(E),
including every bounded common-fluid component on this side. Suppose it
is nonempty. The actual restriction u belongs to H_0^1(O) and satisfies
Au=k^2u for the variational Dirichlet Laplacian A. These assertions and
the full spectral construction are supplied at the exact local scope by
accepted cebbd3205314890e, proof Section 4; A29 Section 13 gives the
same direct filled-region argument for distinct general CB pairs. The
following algebra requires only bounded O and this eigenfield property.

Let Pi project onto the ENTIRE E=ker(A-k^2), Q=I-Pi, and
R=(k^2-A)^(-1)Q. Inner products are conjugate-linear in the first entry.
Take a real C^2 multiplier phi on a neighborhood of closure(O), with
bounded derivatives. Multiplication preserves H_0^1(O), and

    f_phi=L(phi u)=(Delta phi)u+2 grad phi.grad u in L^2(O).

Thus phi u belongs to D(A), and self-adjointness gives Pi f_phi=0,
including every resonant mode. There is an explicit normalized solution:

    z_phi=R f_phi=Q(phi u),   Lz_phi=f_phi, Pi z_phi=0.  (C2.3)

This proves existence without an infimum or an inverse at resonance.
It retains Pi(phi u); deleting that projection would change the normal
response and normalization. The field-dependent source is admissible as
a mathematical test, not a new illumination or a modified original field.

## 2. Exact signed Green cross term

For two REAL multipliers phi,psi, put J=Im(conjugate(u)grad u). The weak
equation for u and the fact that phi u,psi u belong to H_0^1 give

    <f_phi,R f_psi>=<L(phi u),psi u>
       =-integral |u|^2 grad phi.grad psi
        -2i integral psi grad phi.J.                    (C2.4)

Proof: expand a(phi u,psi u), where
a(v,w)=integral(grad conjugate(v).grad w-k^2 conjugate(v)w).
Subtract a(u,phi psi u)=0. What remains is
integral |u|^2 grad phi.grad psi
+integral psi grad phi.(conjugate(u)grad u-u grad conjugate(u)),
which is the negative of (C2.4). Since div J=0 weakly and u has zero
trace, integral grad(phi psi).J=0; hence the off-diagonal imaginary
term is antisymmetric, as required for a Hermitian resolvent.

For a finite REAL family phi_a, define real matrices

    D_ab=integral |u|^2 grad phi_a.grad phi_b,
    C_ab=integral phi_b grad phi_a.J,   C_ab=-C_ba.

Then its full, signed Schur/Green block is exactly

    S_ab=<f_phi_a,R f_phi_b>=-D_ab-2i C_ab.              (C2.5)

For complex coefficients c the value is c^*S c. The term -2iC is
retained: positivity of D alone gives no sign for all complex c.
For a single real multiplier the imaginary integral is zero and
<f_phi,R f_phi>=-integral |u|^2|grad phi|^2. This diagonal statement
does not justify deleting mixed actual phases.

## 3. Paid, gap-free estimates and the whole conormal response

Set o_phi=(sup_O phi-inf_O phi)/2 and
g_phi=||grad phi||_infinity. Since Q(cu)=0 for every constant c,

    ||z_phi|| <= o_phi ||u||,
    ||grad z_phi||^2 = k^2||z_phi||^2
                           +integral |u|^2|grad phi|^2
                    <=(k^2 o_phi^2+g_phi^2)||u||^2.    (C2.6)

To obtain the equality, the E and Q parts of phi u are orthogonal in
both L^2 and the Dirichlet gradient form, and
||grad(phi u)||^2-k^2||phi u||^2=integral |u|^2|grad phi|^2.
Also

    ||f_phi|| <= (||Delta phi||_infinity+2k g_phi)||u||. (C2.7)

These bounds have no reduced spectral-gap denominator. They concern
this explicit commutator-source class; they do not improve the generic
resolvent estimate for arbitrary forcing.

The ENTIRE outward conormal functional is

    N_phi(eta)=integral [f_phi eta+grad z_phi.grad eta
                                      -k^2 z_phi eta], (C2.8)

on H^1(O)/H_0^1(O). It is bounded by C_phi ||u|| ||eta||_H1, with

    C_phi=||Delta phi||_infinity+2k g_phi
              +(k^2 o_phi^2+g_phi^2)^(1/2)+k^2 o_phi.  (C2.9)

No smoothness of the entire filled boundary is assumed. On a smooth
patch where the normal derivatives exist,

    partial_n z_phi=phi partial_n u
                              -partial_n Pi(phi u).    (C2.10)

Thus even this explicit zero-Dirichlet correction has a complete wall
source. In distributions on ambient space,

    L(z_phi extended by zero)=1_O f_phi-N_phi.          (C2.11)

All singular/full-boundary response is carried by (C2.8); it is not
restricted to the support of grad phi.
