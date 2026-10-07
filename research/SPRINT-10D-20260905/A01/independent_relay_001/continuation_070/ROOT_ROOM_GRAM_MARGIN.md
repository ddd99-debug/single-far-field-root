# Optional quantitative hostile test for room localization — AUTHOR_RESEARCH

The three-room mechanism need not rely only on a sequential compactness contradiction, and should not count the old simple-real-eigenspace obstruction as a new lemma. Consider a fixed smooth connected room K with simple real Dirichlet ground state phi at lambda0, fully contained in actual A/C fluid (up to its boundary). For a physical field u on K define

 sigma_K(u) = min_theta ||Im(exp(-i theta) u)||_(L2 K).

This is the square root of the smaller eigenvalue of the real 2x2 Gram matrix of Re u, Im u. It is strictly positive for every actual original-unit-plane field on an open K: zero means constant phase or zero on K, hence by UCP on the connected actual exterior; the original plane plus O(1/r) contradicts that at infinity. A genuinely compact, continuous admissible full-response class gives a uniform positive sigma_K and bounded local C^m norms. No such uniform lower bound follows just from M>0 or H1 bounds when an exterior channel can seal, as C068 already demonstrated.

A fixed-room reduced Dirichlet resolvent, with ALL other modes retained, should give the actual trace estimate

 dist_L2(K)(u, complex span(phi)) <= C_K ( ||u|boundary K||_L2 + |lambda-lambda0| ||u||_L2(K) )

for Helmholtz fields at lambda near lambda0. Justify L2 boundary-to-L2 interior by transposition (normal traces of the reduced H2 resolvent bounded into L2 boundary); do not pretend a uniform inverse for arbitrary changing neck domains. Because sigma_K(u) <= dist(u,C phi), this yields a positive lower bound for the COMPLETE room boundary trace in a compact physical-response class. It uses an actual phase-Gram margin, not a free cavity load.

If B_delta coincides exactly with the room boundary away from a shrinking attachment patch, the omitted patch contributes at most sup_boundaryK|u| * sqrt(area_patch). Thus the full physical target T on B_delta cannot tend zero when lambda_delta->lambda0, the response margin stays positive, and the local field bounds hold. This avoids relying on a doublet/singlet spectral gap that collapses as rooms disconnect: use the WHOLE limiting room ground-state cluster or the fixed-room resolvent, not a nonuniform inverse onto only the selected doublet. Full doublet construction still needs a genuine complete spectral/gap proof for every positive delta.

Nonspherical smooth rooms are admissible in this argument; if all rooms are balls, the older entire spherical-eigenfield obstruction is an additional antecedent and should be credited. A general smooth prototype plus actual trace/Gram estimate may make the cross-design physical content more transparent. This is still an obstruction for a concrete localization mechanism with stated response controls, not a uniform theorem for every possible common shape, all fixed-neck constructions, or the original full class. Test it rather than assume the estimate.
