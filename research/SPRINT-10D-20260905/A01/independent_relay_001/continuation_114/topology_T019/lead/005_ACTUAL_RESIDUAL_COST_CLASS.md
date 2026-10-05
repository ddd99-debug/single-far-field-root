# Actual zero-control residual class and physical restoration cost

AUTHOR_RESEARCH; a coordinate-cost clarification, not an inverse theorem. This uses A002/A004's exact complete real coordinate maps, independently checked below. Root steering003 proposed the uniform composed shear bound.

Let S_ell add (ell/t0)ell_c(h_A) to the identified phase input and leave the other inputs fixed. Its inverse subtracts the same term; dc/t0 is unchanged. Before any change of output frame the centered upper pencil is B_ell S_ell. The physical restoration D_t^-1 scales h_A,h_B,u by beta^-1, phase by t0/t, and c by1. Hence its additional physical phase contribution is exactly

    +/- (ell/t)ell_c(h_A),

not ell/t0. On [t0/2,t0], the derivative of (t0-t)/(t(1-t)) is negative, with numerator -[(t-t0)^2+t0(1-t0)]. On [t0,(1+t0)/2], the derivative of (t-t0)/(t(1-t)) is positive with the opposite numerator. Thus

    |ell|/t <= max(2/(2-t0),2/(1+t0)) <2.

Since beta>=1/2 and t/t0>=1/2, any compatible Hilbert/max product norm gives

    ||D_t^-1 S_ell^(+/-1)|| <=2+2||ell_c||.

The actual ell_c norm pays Vol(A)^-1, centered x3, pulled area and the embedding from the real normal input space; none is a free normalized constant. This estimate does not change the output phase/projection: comparing centered P0 with uncentered P0 still requires its separate actual flux chart, as A004 records. It does not create an inverse or positive gap.

There is another exact scope saving for this particular search. The original output identification R_t=diag(I,t/t0) acts IDENTICALLY on every residual (r,0) with zero control component. At c=0 the actual lower residual c/t is zero; a true fixed-t Newton correction of the complete lower equation must have dc=0. A finite update with that dc keeps c=0. Thus on this zero-control residual class one should not charge the worst R_t norm. This is not permission to use free Q_j amplitudes: their correction is constrained to zero. At intermediate states with nonzero c or a t-varying correction, the full c/t differential returns.

Consequently, conditional on a lawful actual real solution y of the SAME-frame complete equation J_ell y=(r,0), its physical restored cost is bounded by (2+2||ell_c||)||y||, with any fixed row identifications and full normal-to-meridian loss separately restored. The unresolved cost is the actual ||y|| for the plane residual and successive genuine Hessian residuals; it is not an unavoidable coordinate 1/t0 factor from these two maps. Arbitrary upper residuals can still excite the small physical core, and no source-relative bound for the new residuals follows.

This removes a particular artificial cost objection while preserving the main open arrow. It makes no claim that all relevant systems must be invertible: a kernel-compatible real correction with controlled choice could suffice, but has not been constructed beyond the old section. No new zero state, nonlinear step or larger interval is established.
