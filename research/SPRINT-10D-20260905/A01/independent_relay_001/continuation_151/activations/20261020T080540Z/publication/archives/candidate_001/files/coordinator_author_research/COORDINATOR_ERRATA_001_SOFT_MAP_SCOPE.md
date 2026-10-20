# Coordinator erratum 001 — full soft-map scope

Recorded 2026-10-20T09:25Z, same C151 activation and T0. COORDINATOR_006_SOFT_LEVEL_TEST.md and COORDINATOR_007_CAP_NORMAL_MARGIN.md remain unchanged as actual dispatched research proposals. Their broad interpretation is withdrawn.

The displayed one-variable theta_e(h) and triangular Jacobian in 006 are valid only on the axial restriction, not on an open off-axis patch of the original three-variable graph. The original map is F(X)=X+i theta_e(X)t with theta_e(X)=(b-|X*-X|+sqrt((b-|X*-X|)^2+e^2))/2. Therefore the full-cap real-square estimate claimed in 007 does not follow from its displayed one-variable calculation. It must not be cited as a full-cap result.

The native author independently identified this on 2026-10-20T09:16:27Z and reconstructed the actual rank-one Jacobian in proof_steps/0007_actual_soft_pullback_and_cap_margin.md. That new author derivation uses J=I+i t(grad theta)^T, det J=1+i t.grad theta and n_e=J^{-T}n. Its modulus estimate, not the withdrawn axial real-part bound, is the proposed full-cap replacement. It remains AUTHOR_RESEARCH until an actual frozen-package review.

The correction changes no original map, material, parameter interval, clock, earlier accepted dependency or old bytes. The initial period representations and any later source-motion claims must be tested on this full map. Neither the corrected normal bound nor a failure of a coordinate branch proves new physical continuation or a physical obstruction.