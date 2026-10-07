# Complete failed paths and repairs

1. Initial direct physical sphere attempt. The exact ball partial-wave coefficient is j_l(kr)-j_l(ka)h_l(kr)/h_l(ka). A second concentric zero sphere forces every coefficient to vanish. l=0 forces k(b-a)=n*pi; l=1 then has a nonzero residual proportional to b-a. Lead identified this as old phase049 and phase062-064. The attempt was rejected as redundant before becoming the principal result; no novelty or global consequence claimed.

2. Cavity carving with unchanged boundary patch. A smooth local surgery creates a seam where two putative zero sheets meet tangentially. Lead identified the no-tangent/clopen-component mechanism as old phase033/061. The scoped phase033 S/P material was consulted (the combined read was truncated; no claim to complete rereading). No new proof claimed; moved to a detached planar membrane and an asymmetric smooth cup.

3. Numerical tooling: the authorized installed Python reported ModuleNotFoundError: No module named 'scipy'. A separate capability test found numpy=False, mpmath=False, sympy=False, flint=True. Nothing was installed. The numerical experiment was implemented in standard-library Python.

4. First cup discretization: cup_probe_v1.py used a spherical-radius parameter. It clustered nodes near the rim and poorly sampled the deep cup, and at large R it approached floating-point endpoint resolution. Sampled boundary residuals were roughly0.5-0.8. These outputs in cup_scan.jsonl are REJECTED as physical-response evidence. They are preserved.

5. Geometry sampling repair: use the signed parameter u with z=h-u^2 and r=R+delta*sign(u)*sqrt(1-exp(-u^2/epsilon)); then distribute nodes by approximate meridian arclength. cup_probe.py carries the repair. All source locations are checked numerically with F<1; this is not a rigorous source-placement certificate.

6. Refinement: decreasing source offsets along with N converged slowly. A fixed offset0.2 produced sampled wall residuals down to2.395e-6 and stable center values. The changed-offset check is separately preserved. All such values remain unvalidated approximations.

7. Center-zero Newton: cup_center_newton.jsonl contains the initial ten-step capped run that cycled between R4.5 and R4.9. cup_newton.py reproduces it. The --repair run adds up to seven backtracks per step and is saved in cup_newton_repaired.jsonl. It improves the center modulus only modestly and still has no root. This failure does not exclude other parameters or deformations, and it certainly does not replace the infinite membrane condition by a center condition.

No failed attempt was deleted or overwritten. The original problem remains unresolved.
