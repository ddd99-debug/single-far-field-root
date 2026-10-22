# Pre-submission mathematical audit

This is a self-audit, not a verifier verdict. It was performed afresh
after reading the full author and independent proofs.

| Interface | Checked convention and argument |
| --- | --- |
| Real reference energy | R1--R5 derive the full sphere multipliers and Re tau_l<=-1/L. q dominates H1 before any moving-domain restriction. |
| Entire spectral window | R11 uses every lambda<=2K with multiplicities and endpoint. Min-max compares with the fixed ambient H1 space. The whole W inverse is q-dual to q, norm <=2. |
| Dimension and norm | Coefficients use Euclidean norms; matrices/maps use induced operator norms. z:C^m->H1 is bounded directly on arbitrary vectors by R12, with no dimension factor. Z and C follow in operator norm. For G=C*C, |Gy|<=||C||op ||Cy||2. No Frobenius inverse claim occurs. |
| Actual lifts/background | R13 gives the exact weak equations on V_j. R14--R17 retain volume sources to Q, complete conormals, and matching weak sphere normals. v has the affine original-plane sphere condition; only z is outgoing by itself. |
| Actual source sign | L_k u_D=+T_D while a(u_D,psi)=L_d(psi)-<T_D,psi>. R_g contains -T_D, consistent with both admissible and all ambient tests. |
| FF4 and Gram | eta=k/(16pi^2); S=I+2i eta F. R18--R20 derive linked point load and the whole Gram, including cross terms. Gram reality follows from Z^t=Z. |
| Mixed background | R21--R25 retain both volume terms until the real moments cancel them. The Herglotz incoming/outgoing factors are derived, and I+compact plus isometry pays full unitarity. |
| Same-domain matching | beta=M(u_D), f=<T_D,z>, g in W, Zc=f and Cc=-H use the same actual B,D. Full background H=Fbg-FD+C beta remains. |
| Two phases | The actual shell phases are independent by unique continuation and the unit plane at infinity. M is injective on their span by K versus 2K. Rank is finite-j only, without uniform phase angle. |
| Amplification | R33 is exact before limits. Strong cutoff-source convergence and weak H1 tests give R34. R35--R37 keep every wall and modal volume source and all H_0^1(Q+) tests. |
| Large response | R38--R40 use only pre-inverse constants. c/t has nonzero size; Cy and Ay are O(1/t); imaginary energy is exactly eta||H||^2/t^2. |
| First diagnostic | R41--R44 check all channels, exact load, full target, two phases, and finite harmonic outgoing fields. |
| Fixed physical target | R45--R53 construct two smooth outgoing-realizable fixed vectors of S_* Rev. Evaluation-rank proof uses smooth functions and C-infinity approximation, never arbitrary L2 representatives. Real Gram--Schmidt preserves realization and rank. |
| Observation spaces | Y_L requires outgoing Helmholtz solutions with annular H1 control at the specified L. The proof gives exterior H^(1/2) and H^(-1/2) Cauchy traces and equality on all exterior spheres. There is no promised analytic wall or complex width. |
| Infinite complement | Its complete weighted ell2 form domain is defined. Positivity is evaluated at (v,conjugate(v)), with shifted energy >=half the reference energy and dual-to-energy inverse <=2. |
| Diagnostic scope | All seven absent geometric/source requirements are enumerated in the statement. No physical c or beta, two-wall shell, source support, or actual V_B is manufactured by the diagnostic. |

The C1 rejection d19223a115891ee3 was read in full. Its Frobenius/operator
norm confusion, undefined weighted matrix, and missing analytic-wall
spaces motivate the explicit checks above; its theorem is not a carrying
source. No conclusion of this audit is treated as accepted mathematics.

