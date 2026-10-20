# Frozen candidate family

K = {x in R^3 : sum_j (x_j^4+x_j^2) < 1};
D_rho = rho K, 0 < rho < 1; Omega_rho = K \ closure(D_rho).
kappa > 0 and delta in S^2 are the original fixed symbolic parameters.
Incident wave p(x) = exp(i kappa delta dot x), with coefficient exactly one.
U_K is the actual radiating sound-soft total field for the OUTER obstacle K.
The datum is g_K = partial_nuK U_K on partial K, never the artificial outer
trace of U_D before matching.

E_{rho,kappa} is the COMPLETE complex Dirichlet eigenspace at kappa^2;
T_rho w = partial_nuK w on partial K.
The primary question is whether g_K belongs to T_rho E_{rho,kappa} for some rho.
Every accidental spectral degeneracy and every direction stabilizer is retained.
No GLOBAL_CB_WITNESS branch is declared.

Geometric proof to be completed in the research ledger: Hessian P has diagonal
entries 12x_j^2+2; grad P is nonzero on P=0; the radial boundary is analytic
and strictly positive. Thus both material bodies and their exterior domains
are connected, both boundaries are complete compact connected analytic
single-sided embedded surfaces, and closure(rho K) is strictly inside K.

Physical gates: scalar Helmholtz in the complete exterior, zero Dirichlet
trace on the complete obstacle boundary, original unit incident plane wave,
Sommerfeld outgoing scattered field, and equality of the full complex far
field in all observation directions. An eigenspace member alone meets none
of the missing outer Cauchy-data requirements.

The true symmetry group is the signed permutation group H of order 48.
No arbitrary rotation is a symmetry of the frozen quartic.
At the coordinate support point A_rho=(rho r_*,0,0),
r_*^2=(sqrt(5)-1)/2, the inherited tangential support coordinates are zero.
The exact source definitions of alpha,beta,C0 will be checked before using
this to record C0=0. No old C0!=0 transport theorem is consumed.

Historical deduplication and exact new/existing scope will be appended after
reading SRC_007..011, SRC_080, and the precise C151 scope documents.
