# Complete own-exterior source Schur probe

Execution backend: PHAROS. Worker: stage11a. Date: 2026-10-21.
Status: AUTHOR_UNVERIFIED method-equivalence and failure audit.
No fact submission is requested by this manuscript. The current TASK
reserves the verifier slot for stage11r2b.

The probe did not obtain a new restriction on either surviving P=0
alternative. It did obtain an explicit elimination formula for the full
boundary system, with the incident right-hand side, all resonant modes,
and hidden common-fluid transmission retained. The full own-domain
localization test returns the signed source compensator exactly.

## Physical setting and scope

Fix k>0 and d in S^2 before choosing two obstacles, and keep
p(x)=exp(ik d.x), with coefficient one. Each D_j is a nonempty bounded
open subset of R^3 with smooth compact embedded one-sided complete
boundary Gamma_j and connected own exterior G_j=R^3\closure(D_j).
In the assigned application its material is path connected and its
complete boundary connected. Let U_j=p+s_j be its actual sound-soft
solution on all G_j; s_j is outgoing and U_j=0 on all Gamma_j.
The normal nu_j points from material into G_j. Write
q_j=partial_nu_j U_j. Far fields use FF4:
s_j(r omega)=exp(ikr)F_j(omega)/(4pi r)+O(r^-2).

The boundary-system equivalence below does not assume F_1=F_2 in its
definition. It characterizes that equality. On a matching pair, E is
the unbounded component of G_1 intersect G_2; only there are the fields
identified. Put H=(G_1 intersect G_2)\closure(E),
M_1=D_2 intersect G_1, M_2=D_1 intersect G_2, and
W=U_1^0-U_2^0, where superscript 0 is zero extension into material.

For the assigned consumer impose exactly the orthogonal exposed closed
curve, nowhere-zero twist, D0 and P identically zero hypotheses of
fact 19b5305b7bbd1e8b. Its n<m are the two actual positive even origins,
not added illuminations. C0,C1,C9,R_nm,p_nm,D9,D1 denote that fact's
complete finite-recurrence quantities with all source terms unchanged.
In particular, with z_j=(j+4)^2,
D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1), and the accepted relations are

    R_nm+p_nm=0,                  D9 C0-8 C9=0,
    D9 C1+D1 C9=0.

They retain the all-zero branch and the discrete nonzero branch.
A08 is read as unverified source-method evidence, never as a premise.

## The complete boundary relation

Choose any enclosing sphere S=boundary B_R, with both closed obstacles
strictly inside it; no spectral condition is imposed on R. Put
A_j=B_R\closure(D_j). Let L=Delta+k^2. On each A_j use the variational
Dirichlet Laplacian on H_0^1(A_j), its entire k^2 eigenspace E_j,
the L^2 projection Pi_j, Q_j=I-Pi_j, and the reduced inverse

    G_j^red=(L|E_j^perp)^(-1) Q_j.

The inverse is only on the stated complementary subspace. Every mode
in E_j remains an explicit variable.

For smooth outer trace u, choose a smooth lifting H_j u with trace u
on S and zero on Gamma_j. Define

    C_j u=Pi_j L(H_j u),
    K_j u=Q_j H_j u-G_j^red L(H_j u),
    T_j u=partial_r K_j u on S,
    N_j e=partial_r e on S  (e in E_j).

Normal derivatives may be read as complete weak conormal forms.
K_j u is orthogonal to E_j. On C_j u=0 it is independent of the lifting
and solves L K_j u=0 with the specified two boundary traces.

Let Lambda_out be the outgoing sphere DtN, with radial normal, and let

    b_p=(partial_r-Lambda_out)(p|S).

The full system for unknown u,e_1,e_2 is

    C_1 u=0,                         C_2 u=0,
    (T_1-Lambda_out)u+N_1 e_1=b_p,
    (T_2-Lambda_out)u+N_2 e_2=b_p,     e_j in E_j.          (S)

There is no inversion of T_j, C_j, N_j, a crossing-interface block,
or a bare single-layer boundary operator in (S).

Let P_j be the complete outgoing exterior Dirichlet solution operator
on G_j, Lambda_j its own-wall DtN, p_j=p|Gamma_j, and
Z_j=gamma_S P_j p_j. Eliminating (S) by reconstruction and exterior
uniqueness, rather than by a false local inverse, gives exactly

    Z_1-Z_2=0.                                             (E)

Indeed the unique single-obstacle solution has u_j=p|S-Z_j.
The joint system is solvable if and only if u_1=u_2, equivalently
F_1=F_2. Its recovered full sources are exactly

    q_j=partial_nu_j p-Lambda_j p_j.                        (Q)

This is a complete equivalence, not an additional estimate on (Q).

## Whole-domain source consumer

For a real compactly supported smooth ambient multiplier h, put

    C_h=[L,h]=2 grad h.grad+Delta h,
    w_j(h)=h p-P_j(h p_j),
    z_j(h)=P_j(h p_j)-h P_j p_j.

Both w_j(h) and z_j(h) have zero own-wall trace, are outgoing, and satisfy

    L w_j(h)=C_h p,
    L z_j(h)=-C_h P_j p_j,
    h U_j=w_j(h)+z_j(h),  L(h U_j)=C_h U_j.                 (L)

Their complete normal-trace relation is

    h q_j=partial_nu_j(hp)-Lambda_j(hp_j)
                  -p_j partial_nu_j h+[Lambda_j,h]p_j.     (C)

Thus inserting a weight into the original source relation creates
the displayed normal and nonlocal commutators. These are mathematical
tests of the original field, not additional physical incidence data.

For any fixed constant phase phi, write
V_j=Re(exp(-i phi)U_j), a_j=Re(exp(-i phi)q_j),
b_j=Im(exp(-i phi)q_j). For lambda in {+1,-1}, define real measures

    sigma_R=a_1 dS_Gamma1-a_2 dS_Gamma2,
    sigma_I=b_1 dS_Gamma1-lambda b_2 dS_Gamma2.

Let C_k(x)=cos(k|x|)/(4pi|x|), H_h=C_k*(h sigma_I).
For real a,b in C_c^infinity(R^3), define the real-kernel source skew

    B(a,b)=<a sigma_R,H_b>-<b sigma_R,H_a>.

All brackets here are bilinear measure pairings. On a matching pair,
the full own-domain calculation gives

    B(a,b)
      = integral_G1 V_1(C_a H_b-C_b H_a)
          -integral_G2 V_2(C_a H_b-C_b H_a)
      = integral_R3 Re(exp(-i phi)W)(C_a H_b-C_b H_a).       (B)

The right side contains both one-material pieces and
Re(exp(-i phi)(U_1-U_2)) on H. The cancellation of internal surface
products in deriving (B) is explicit; hidden traces are not set to zero.

Equation (B) is exactly the signed compensator at A08's source
interface. Its derivation here uses the accepted original source and
zero-extension facts, plus a direct product/Green calculation; it does
not import A08's unverified logarithmic estimate.

## Meaning for the assigned P=0 question

The all-mode Schur relation (S), the complete source substitution (Q),
and its weighted version (C) do not supply a second equation setting
either side of (B) to zero or to a smaller order. Consequently this probe
does not eliminate R_nm, p_nm, C0, C1 or C9, and does not remove either
accepted P=0 alternative.

The imaginary Green identity has the original b_p term. Its two copies
give the same radiation balance. The real energy comparison reduces
to zero Dirichlet eigen-energy on the filled domains; it supplies no
sign for (B). Positivity of Im Lambda does not imply a sign for the real
mixed commutator. A two-dimensional algebraic check in PROOF.md tests
only that inference, not the physical X problem.

These conclusions evaluate this particular complete-boundary
implementation. They do not prove that every use of DtN maps is
unproductive, disprove a future source-specific estimate, or refute
X/CB uniqueness. The assigned bounded probe is complete as an accurate
failure explanation; it is not a new uniqueness theorem.

