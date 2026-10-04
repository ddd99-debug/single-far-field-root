# Nonlinear wall/source budget and the exact missing solve

Full proof records: authors/A/NONLINEAR_ANNULUS_BUDGET_003.md, authors/A/FINAL_POINT_AND_SCOPE_004.md, authors/B/ACTUAL_SOURCE_TEST_002.md and lead/FULL_SOURCE_AND_CORE_TEST_002.md. No next nonlinear iterate is claimed here.

For a complete compatible first field W=f1+P_A[-f1_A-a_A h_A], the second normal-graph equation is

    -E(a_A j_A)+a_B j_B+M f2+R_B-E R_A=0,
    R_i=2h_i partial_nu_i W-H_i a_i h_i^2.

Here j_i is NORMAL-GRAPH acceleration, not unconverted conformal acceleration. The source f2 retains all t,u,chi,z derivatives; the full explicit formula and cross terms are in B002. The centered moment is integral_A[x3 j_A+(nu_A,3+H_A x3)h_A^2]dS=0. Actual first-order zero matching is necessary before projection-derivative terms cancel. The inner directed source -E R_A never disappears.

## Fixed-lens test

Set H=sigma+D and bfar+eta=H+5rho/8. The exact Laurent reconstruction of real wall data is

    Q_dot=Q(A0-B0), f0=B0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)),
    Xi=w Phi' f.

Base wall norms at sigma,H control the reconstructed map only at H minus derivative loss, not at H+5rho/8. A003 gives necessary stronger coefficient cancellation inequalities. Its actual-geometry sequence f_N=exp(-HN)(N+1)^(-p-2)w^N has bounded real wall norms but unbounded value at exp(H+5rho/8). This sequence is NOT source compatible and hence is only an operator-domain countertest, not a physical obstruction.

## Qualified repair and what it still needs

A003 gives a concrete possible schedule r_n=r0/(n+1)^2, H_n=H0-sum_(j<n)r_j, delta_n=eta_n=r_n/8, b_n=H_n+r_n/2. With r0<=sigma0/16 and |D_n-D0|<=sigma0/4, sigma_n>=5sigma0/8. Reconstruction with loss r_n/24 has enough domain for the NEXT smaller far lens. The actual second-field reserve is separately q_n=r_n/128. These are domain inequalities, not existence of solves.

An actual iteration must bound its real wall solve at those paid widths; its strong map cost includes C_L,n(r_n/24)^-15 V_n. Sums of true wall displacements must remain below fractions of the gap, radial reach, source clearance, divided-difference and pole margins, actual normal reciprocal/weighted-flux margins, and BOTH forward-form perturbation radii. Finite path length alone does not preserve a gap; C2 convergence alone does not provide the required analytic/smooth endpoint. Source-coordinate variation and source disappearance are additional obligations.

The C109 forward constants and a conditional shrinking-domain bookkeeping do not bound the complete real residual solve. Even an O(1) forward constant is not a real inverse. No actual zero-control iteration outside the old arc, new protected interval or t=1 limit follows.

## What the old arc really supplies

At positive s, t~kappa s^m, all old-arc first/second rates are finite. Its geometry is G_seed+t W_G, giving bounded G_t and integrable G_tt=O(1+s^(1-m)). The complete projected quadratic load equals -t K_Q D²d[(1,lambda_t),(1,lambda_t)] and is canceled by its own real parameter acceleration. Its sharper norm is O(1+s^(2-m)) for m>=2, O(t) for m=1. Full source acceleration is not asserted bounded or integrable at zero. This exact cancellation is an OLD_SECTION consequence, not a transverse residual correction.

First missing carrying arrow: a source-relative permitted-real solution of the actual transverse nonlinear residual/core, with strong-width costs sufficient for the legal geometry budget beyond OLD SECTION. No impossibility is inferred from this absence.
