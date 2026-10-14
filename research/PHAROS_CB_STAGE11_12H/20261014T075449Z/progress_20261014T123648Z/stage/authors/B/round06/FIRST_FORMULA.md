# B06: complete paired adjoint at the actual flat endpoint

Author stage11r2b. Activation 20261014T075449Z, round06.
Execution backend PHAROS. AUTHOR_UNVERIFIED; ZERO fact_submit authority.
This is the early substantive formula, with the lower-vector notation
clarified to zeta; its original bytes are in versions/v01/FIRST_FORMULA.md.
The original pair, unit plane, both complete sources, and all own fluids
have exactly the scope of accepted d7d67e80115d22f9.

Let n be the even zero-arc origin, A=z_n, Z=z_(n+2), and
zeta=(z_2,...,z_(n-2)). Put j=n+2, K_m=m(m+2)/(m+1),
T_m=tau partial_t+tau'/2+(m+1)delta. All lower coordinates and their
derivatives are retained. The first-wall polynomial recursion of
d7d67e80115d22f9 Sections 2--3 gives exact rows

    K_n T_n A+F_n[zeta]=0,
    K_j T_j Z+M_n A+G_n^raw[zeta]=0.                    (F1)

F_n and G_n^raw mean the full finite source/both-wall substitutions,
not a remainder or an estimate. The complete explicit smooth raw operator
R_n of 352e15c5acb74e86 Sections 3--4 is second order. Its representative
uses the averaged C_j coefficient n[(f-b)/2+(n+1)ae]A. The first-wall
representative differs by

    eta C_j,   eta=-n T_n A/[2(n+1)].              (F2)

The entire residual caused by eta C_j is

    D_j eta=-(j+2)/(2(j+1))
      {eta''+[k^2+(x^2+y^2)/4-j^2 tau^2
                     +j(j^2-1)(a^2+e^2)]eta}.      (F3)

There is no next odd response to this cosine column: its normal
derivative is zero on both tangent rays. Its next wall contribution is
the second-normal-derivative term in (F3); its PDE contribution is the
displayed eta'' and potential. Consequently the exact undivided row
operation is

    M_n=R_n-D_j(K_n T_n)/(2j),
    G_n=G_n^raw+D_j F_n/(2j),
    K_j T_j Z+R_n A+G_n[zeta]=0.                       (F4)

This is a differential row operation with smooth coefficients, including
all lower derivatives. It does not divide by tau. Write
R_n=c_2 partial_t^2+c_1 partial_t+c_0. At the flat endpoint

    c_2(0)=kappa_n C(0),
    c_1(0)=kappa_n[C'(0)+(n+2)D(0)],
    kappa_n=n(n+4)/[(n+1)(n+3)],                   (F5)

and the entire endpoint Taylor series agrees with kappa_n L_n. The
symbols C,D,L_n are the actual zero-arc geometric quantities of accepted
13151e527ea18cb0, not a continuation of the zero-arc equation by fiat.

For smooth real test functions alpha,beta the complete A,Z concomitant is

    B(alpha,beta;A,Z)=K_n tau alpha A+K_j tau beta Z
             +c_2 beta A'+[c_1 beta-(c_2 beta)']A.  (F6)

Its exact derivative is the two rows paired with (alpha,beta), less

    A[K_n T_n^*alpha+R_n^*beta]+Z K_j T_j^*beta,
    T_m^*=-tau partial_t-tau'/2+(m+1)delta,
    R_n^*beta=(c_2 beta)''-(c_1 beta)'+c_0 beta.    (F7)

For each lower differential load P[zeta]=sum p_(r,m)zeta_r^(m), its full
concomitant is sum_(r,m>=1) sum_(h=0)^(m-1)
(-1)^h partial_t^h(p_(r,m) lambda) zeta_r^(m-1-h).
Thus (F6)--(F7) extend to the entire finite lower system without any
unpaid lower derivative. All such lower concomitants vanish at 0 by
actual flatness.

An exact smooth adjoint annihilating the n+2 state must have
T_j^*beta=0. For ANY two such smooth beta_0,beta_1,

    tau(beta_0 beta_1'-beta_1 beta_0')=0.

Nonzero twist points approach 0, so their Wronskian at 0 is zero even
with infinitely many accumulating components. At 0 the determinant of
the two endpoint rows furnished by (F6) is exactly

    c_2(0)^2[beta_0(0)beta_1'(0)-beta_1(0)beta_0'(0)]=0. (F8)

Hence regular exact two-row adjoints eliminating the successor cannot
retain both endpoint coordinates. An adjoint retaining both must keep
the successor/lower load, or cease to be regular. This is a limitation
of this specified adjoint elimination, not a refutation of the endpoint
mechanism or a physical counterpair.

For the actual compact relative field w=U_1^0-U_2^0 and
S_R=chi_R(q_1 delta_Gamma1-q_2 delta_Gamma2), the original moments obey

    Q_b=<S_R,phi_b>=-<f_R,phi_b>,
    f_R=2 grad chi_R dot grad w+(Delta chi_R)w,
    Im(conj(Q_0)Q_1)=n^2 I_n J_n w_0 R^(4n+2)+O(R^(4n+3)). (F9)

Here phi_0=cos(kz)Re(xi_1+i xi_2)^(n-1),
phi_1=sin(kz)Re(xi_1+i xi_2)^(n-1)/k,
I_n=int_R2 chi(sqrt(t^2+r^2))r^(2n-2)dt dr,
J_n=int_R2 chi(sqrt(t^2+r^2))t^2 r^(2n-2)dt dr,
w_0=Im(conj(A(0))A'(0)) !=0. The full source expansion and the
curved-PDE commutator are developed in PROOF.md, not replaced by F9.

Next actual comparison: apply two smooth degree-one/degree-two Herglotz
adjoints to S_R and its exact outgoing volume potential. They have
leading jets xi_1 and z xi_1. Their complete source determinant has
scale R^(2n+6), and orthogonal angular projection gives a radiation
Gram determinant restriction. This calculation retains the entire
annular source and every wall; it is distinct from another scalar
transport row. Its proof and exact status are to be written in the
whole round06 object.
