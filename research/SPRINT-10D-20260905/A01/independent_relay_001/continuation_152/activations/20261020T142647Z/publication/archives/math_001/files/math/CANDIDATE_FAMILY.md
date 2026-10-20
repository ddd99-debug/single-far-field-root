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

Geometric proof is supplied in RESONANCE_LEDGER.md: Hessian P has diagonal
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
The original support coordinates were checked in decoded SRC_031 proof
lines1099--1111: r=max_{Dbar,j}|v_j| and A=(r,alpha,beta), after a signed
permutation. Its original cubic C(t)=alpha t2^3+beta t3^3 is displayed
at decoded lines1163--1167, with the terminal direction fixed at3479--3485.
For this family the unique positive x1 support point is (rho r_*,0,0):
equality at the coordinate maximum forces the other two nonnegative
terms x_j^4+x_j^2 to vanish. Hence alpha=beta=0 and the original terminal
C0=0 for every tangential t. Only these coordinate excerpts were read
from the large inline request; its deep ancestor proofs are NOT consumed.
No old C0!=0 transport theorem is used.

Historical deduplication: correct gluing and single-field multiplicity>=2
are old SRC_007..011/SRC_080 material. C143 packet002 already has the
small-central-source physical mechanism. C143 packet007 already implies
the finite-plane wall-rigidity lemma. Our specialized rederivations do
not claim those mechanisms as new. The doubled full orbit, explicit
sector consequence, radius increment, and analytic joint-physical
finiteness are separately stated consequences in frozen review001
claims1--5, returned correct by native run20261020T150810Z_7f88a519f936.
Acceptance binds only those frozen bytes. The later survivor attacks
are outside it. No global novelty claim is made.
