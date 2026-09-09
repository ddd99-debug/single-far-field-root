# Cayley countermodel with an exact physical ball column

Complete author-side theorem for independent verification, 2026-09-10. This is an abstract operator construction. It does not assert a second physical obstacle, an inverse-obstacle uniqueness theorem, or completion of the original Goal.

Fix arbitrary k>0 and d in S2. All sphere integrals use ordinary area measure, of total 4pi. Distributions are complex-linear functionals on smooth test functions, with a regular density f acting by integral f phi. A kernel acts on distributions in its second variable; delta_d therefore represents the coefficient-one plane exp(ik x·d). Let Y_lm be area-orthonormal spherical harmonics and let j_l,y_l be the standard real spherical Bessel and Neumann functions.

Define the real spectral operator R1 by

    r_l=-j_l(1)/y_l(1),   R1 Y_lm=r_l Y_lm.

Let T have explicit kernel exp(eta·omega-1)/(4pi). Define f_±=(I+iR1)^(-1)delta_(±d) on distributions, using the inverse whose existence is part of the theorem. Set

    e1=Re f_+, e2=Re f_-, e3=Im f_+, e4=Im f_-,
    Jc=sum_{a=1}^4 c_a e_a,
    J*u=(e1(u),e2(u),e3(u),e4(u)) on smooth u,
    B=J*TJ,
    E=span_C{e1,e2,e3,e4},
    K=T-TJB^(-1)J*T.

For every t>0 define

    R2=R1+tK,
    C_j=(I+iR_j)^(-1),
    S_j=(I-iR_j)C_j,
    A_j=(S_j-I)/i=-2R_j C_j,        j=1,2.

**Theorem.** All these definitions are well posed and have the following properties.

1. Every r_l is strictly positive. R1 and R2 are bounded positive self-adjoint real operators on L2 with jointly real-analytic kernels. For every nonzero f in D'(S2), the well-defined quadratic form conjugate(f)(R_j f) is strictly positive; hence both R_j are injective on D'. Strict positivity here is not a coercive lower bound.
2. The four real distributions e_a are complex-linearly independent. The matrix B is real symmetric positive definite. K is real, positive on all distribution quadratic forms, jointly analytic, antipodally invariant, and infinite rank, with exact kernel ker_D'K=E. Its L2 kernel is span_C{e3,e4}.
3. Both (I+iR_j) and (I-iR_j) are continuous automorphisms of D'. Their inverses equal identity plus analytic smoothing. Each A_j is an analytic smoothing operator on D', injective on that entire space, compact and infinite rank on L2. Each S_j is unitary on L2; A_j is normal there and satisfies

       A_j-A_j*=i A_j*A_j.

   The full kernels of S_j and the resolvents include the identity-delta term; only their smoothing corrections have analytic kernels. Their unitarity is not being attributed to A_j.
4. The analytic kernels satisfy

       A_j(eta,omega)=A_j(omega,eta)=A_j(-omega,-eta),

   so exact reciprocity holds. No assertion that A_j is real is made.
5. The exact ordered identity, without assuming R1 commutes with K or R2, is

       A2-A1=-2t (I+iR2)^(-1) K (I+iR1)^(-1)

   on all D'. The operators A1 and A2 are distinct; their difference has infinite rank and exactly the four-dimensional distribution kernel

       ker_D'(A2-A1)=(I+iR1)E.

   This space contains delta_d and delta_-d. Its L2 intersection is the two-dimensional analytic span of (I+iR1)e3 and (I+iR1)e4. In particular its finite dimension does not force its elements to be smooth densities, despite the individual operators being injective on D'.
6. Let F_ball(eta,omega) be the complete physical far field of the sound-soft ball B_(1/k)(0), with unit incident exp(ik x·omega) and normalization s(r eta)=e^(ikr)F_ball(eta,omega)/r+O(r^-2). Then the entire operator A1 is exactly

       A1=(k/(2pi))F_ball,

   and

       A2 delta_d=A1 delta_d=(k/(2pi))F_ball(·,d),
       A2 delta_-d=A1 delta_-d.

   The common columns are nonzero. Indeed every individual column A_j delta_omega is nonzero, by injectivity on D'. Define F_j=(2pi/k)A_j if the unnormalized far-field convention is desired: F1 is the complete physical ball operator and F2 has the exact same physical coefficient-one d-column.

These assertions give an explicit counterexample to the inference that joint analyticity, reciprocity, normality with unitary optical structure, individual distribution injectivity, and a finite-dimensional distributional difference kernel exclude equality for a singular plane-wave density. The common measured column is a genuine physical ball column. Realization of the whole second operator F2 by an admissible obstacle is not asserted or established. No optional M86 theorem or nonrealizability corollary is included. The original unrestricted inverse-obstacle problem remains unresolved by this theorem.
