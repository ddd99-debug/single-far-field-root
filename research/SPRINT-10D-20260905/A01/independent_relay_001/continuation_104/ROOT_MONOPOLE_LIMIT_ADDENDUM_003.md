# Avoiding an unproved differentiable SECTION in the monopole test

AUTHOR_RESEARCH / UNREVIEWED refinement of ROOT_MONOPOLE_TEST_002. Preserve the original proposal. The argument needs compact normalized old states, not a C1 parameter selection or a generic Frechet Taylor theorem for that SECTION.

For each seed incident f in span(h0,h3), define its explicitly known comparison field V_f on r>0: the corresponding linear combination of phi0 and phi3 P3. Its difference V_f-f is a prescribed outgoing central multipole combination. For all sufficiently small actual A graphs the origin remains strictly inside A, so this explicit comparison solves Helmholtz on the ENTIRE actual exterior of A and its scattered part is outgoing there. This is not an unknown physical field evaluated through a solid. The comparison is defined by its independent formula and the exact current boundary problem corrects it.

For a changed source f+delta f and current A,B, exact uniqueness therefore gives, on the actual B surface,

    M_(A,B)(f+delta f)
       = V_f|B + delta f|B
         + Tr_B P_A[-V_f|A-delta f|A].

All fields in the right side are defined on the actual fluid or are entire incidents; the central singularities are inside actual A. This identity preserves the whole outgoing operator and every source term.

For rho=t h_n, z=t Z_n with compact C2 limits, ordinary Taylor of the explicitly known V_f and the entire translated source, followed by the complete P_A continuity from C103 on NORMALIZED boundary data, yields the first-order limit used in002. It need only be an o(1) limit after division by t. No differentiability of the selected zero set is assumed.

The full Hadamard-zero limit can likewise be obtained directly by Green, keeping real area/mass factors. Choose real L2-orthonormal actual eigenfunctions of the complete rank-two axial eigenspace, with bases converging to the seed basis. The required basis/normal convergence follows from the actual C2 shell pullbacks, compact H1 spectral convergence, uniform fixed-domain H2 estimates and the actual eigenvalue1. Prove that convergence at the level used; do not infer a uniform high-wall-derivative bound.

Both the explicit seed comparison phi_i and the actual phi_j,n satisfy Helmholtz on the entire actual shell. Actual phi_j,n vanishes on both walls. Green gives exactly

    int_Bn phi_i partial_nuB phi_j,n
        - int_An phi_i partial_nuA phi_j,n =0.

Divide by t, use the explicit boundary Taylor of phi_i, the actual normal convergence and the TRUE dS_n. The limit is the full symmetric boundary matrix

    int_B h_B beta_i beta_j - int_A h_A alpha_i alpha_j=0.

Actual mass normalization is retained in the basis construction. This supplies the same spectral tangent condition without assuming separately differentiable sorted eigenvalues or a differentiable SECTION.

For the final full augmented Z-vector implication, use only a forward reconstruction estimate. Its exact equation must contain both real wall velocities, both core-generator contributions, the weighted constant relation and the recovered real source-center term. If its entire strong norm/t went to0, true barycenter recovery implies center-rate/t ->0. Complete exterior forward boundedness then forces the monopole trace/t ->0, contradicting002. This does not prove a lower bound for the core vector alone and does not give a strong analytic upper inverse bound.

If a normal-response version is wanted, B's exact isospectral transform R=(I-Pi)(Lambda_shell,red-Lambda_B,out)F must be proved boundedly invertible on the complete compatible trace complement with the correct Sobolev orders. Uniformity near the seed requires actual projector/area/complete-operator control, not just the formal identity. Until that is reconstructed, the claimed new estimate is only for the actual whole value trace (and the full reconstructed wall/core vector), not automatically for any chosen analytic normal norm.
