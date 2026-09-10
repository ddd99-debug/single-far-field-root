# Exact scoped statement for independent verification

Fix normalized k=1 and d=e_z, with incident field exactly exp(i z), coefficient one. Let g0=2710564338967/10^12 and mu0=7894904058377/10^13.

Claim: there exist g in [g0−1/100000,g0+1/100000] and mu in [mu0−1/100000,mu0+1/100000] such that for D_g=B_3(0) union B_3((6+g)e_z), the genuine outgoing sound-soft total field U_g satisfies dU_g/dnu=0 at every point 3*xhat on the first sphere with xhat dot e_z=mu.

This is a circle of full spatial boundary critical points because U_g vanishes on the whole boundary. Both balls are disjoint, analytic, bounded, and have connected common exterior. The same intermediate statement transfers to every already fixed original k>0,d by radius/center scaling 1/k and a rotation sending e_z to d, preserving coefficient-one incidence.

This is NOT a construction of two distinct obstacles with identical far-field data. It does NOT resolve alternative A or B of ORIGINAL_PROBLEM.md. The verification target is exactly this intermediate physical critical-circle claim, supported by CERTIFICATE_PROOF.md, dyadic_interval.py, certify.py, the final actual certificate_output.txt, and exact JSON raw endpoint evidence. Numerical search and convergence files are discovery evidence only.
