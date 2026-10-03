# Complete tail, surviving core, and scope of the solver

The complete proofs are in FLUX_AND_CENTER_RECONSTRUCTION.md and SOURCE_SPECIFIC_LOCAL_ESTIMATE.md. This index fixes the spaces and row bookkeeping used by the final source test.

At an ACTUAL full zero let a=e^(-i chi)partial_nuA U, b=e^(-i chi)partial_nuB U, E=Tr_B P_A and M f=Tr_B f-E Tr_A f. Use Rf=Re f-(u/v)Im f, Sf=Im f/v, b_R=Rb and J_b f=Sf-(Sb/b_R)Rf, only where the bounded complex-angular reciprocal exists. Put c0=v alpha/gamma. Then

    A h=c0 J_b E(a h), e(f)=c0 J_b M(e^(-i chi)f),
    A h=e(f),
    h_B=-R[M(e^(-i chi)f)-E(a h)]/b_R.

All physical source terms are
f=t_dot(p-H)+(1-t)[z_dot partial_z H+u_dot partial_u H+chi_dot iH+sum c_dot_j Qj,z].
In particular derivatives of the Q coefficients in partial_z H and partial_u H remain present.

The old real axisymmetric input space A_sigma^(1/4) has squared coefficient norm equivalent to sum e^(2 sigma n)(n+1)^(-1/2)|h_n|^2. Work with a spare width eta>0 and sigma+eta+max_Q log(1/Q)<H_infinity. The actual normalizations of high output row n+3 are D_n(Q)=(Q/Qbar)^(n+1)D_n(u), not the frozen seed denominators alone. The old inverse covers only the declared corrected C095 geometry and width neighborhood.

For input head n<N and tail n>=N, the output tail consists of physical rows l>=N+3; finite rows are l=1,...,N+2. Row zero is recovered from the actual weight J_B b_R by (F1)-(F2), assuming its integral is nonzero. It is not discarded as a seed identity. The true barycenter is a separate real equation.

With the FULL infinite T=A_TT already invertible in these spaces, the exact solution and equations are

    h_T=T^(-1)(e_T-A_TH h_H),
    (A_HH-A_HT T^(-1)A_TH)h_H=e_H-A_HT T^(-1)e_T,
    (ell_H-ell_T T^(-1)A_TH)h_H=-ell_T T^(-1)e_T.

Every real control has both tail corrections. The translation vector tau_A=e3 dot nu_A has ell(tau_A)=1 and A tau_A=-e((1-t)partial_z H). This proves the corrected center identities (C3), and the source-center core column is zero only after its entire high-row solution is taken.

The local linear tail is solved by the convergent full Neumann series (L5). L6 includes seed factorial forcing, the deformed O(t)e^(-eta N) forcing, backward head-to-tail coupling, and the O(t) changed-geometry operator term. The historical constants 70,20000,20,.04 are never asserted as bounds for an arbitrary changed geometry. The bound 4 for the local inverse follows only after selecting an old-local perturbation norm below 1/4.

Solving ALL shape high rows l>=3 leaves the REAL two-vector

    C_s(f)=(A_s B_s^(-1)b_s(f)-e_s(f))_(1,2).

This is the actual source-dependent compatibility used in the final source/lambda test, not the old finite certificate matrix at changed geometry. It retains all infinite feedback.

The linear tail at these states is covered by the OLD local inverse chain. A nonlinear map Psi beyond that chain, an attained larger state tube, a different kernel/cokernel chart, or a source-specific singular crossing has not been proved. No generic block identity is presented as the lane's new result.

