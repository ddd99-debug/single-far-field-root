# Author C scoped candidate: finite-cyclic original-plane incompatibility

Evidence level: AUTHOR_PROOF_ONLY. No independent reviewer or verifier has been requested by this role. Worldwide novelty is not asserted. This is a subclass theorem and an explicit failed construction, not the full CB or SC target.

## Fixed physical problem

Fix the original k>0 and d in S^2 and p(x)=exp(ik d.x), with coefficient exactly one. For each bounded nonempty open material D with one-sided C-infinity boundary and connected exterior G_D=R^3\closure(D), let U_D=p+s_D be its actual sound-soft response: (Delta+k^2)U_D=0 in G_D, U_D=0 on EVERY component of partial D, and only s_D is outgoing. Use s_D(r theta)=exp(ikr)f_D(theta)/(4 pi r)+O(r^-2). All equality assertions concern the entire complex f_D.

## Candidate theorem C-CN

Let e be a unit vector with beta=sqrt(1-(d.e)^2)>0. Let N>=3 be an integer, and let Q be rotation about R e through 2 pi/N. Suppose D_1,D_2 satisfy the fixed physical hypotheses and QD_j=D_j. They need not be invariant under continuous rotations. Suppose both closures are contained in the cylinder rho=|x-(e.x)e|<=B for a finite B>0, and

floor(N/2)>kB.

Then f_(D_1)=f_(D_2) implies D_1=D_2.

No nesting, common-exterior connectivity, common-wall, eigenvalue simplicity, axisymmetry, star-shapedness, spectral nonresonance, or size bound independent of N is assumed. The two individual exteriors are connected, as required by the original problem. The stated order/radius inequality is essential to this proof and is not suppressed.

## Explicit candidate family

Choose e perpendicular to the prescribed d and let b=e cross d. For a>0, 0<c<1, R>a sqrt(1+c), N>=3, and real epsilon with 0<|epsilon|<1, set, for x=r omega, t=e.omega,

D_sigma^0={x!=0 : (r-R)^2<a^2(c-sigma t)}, sigma=+1,-1,
b_N(omega)=Re[(omega.d+i omega.b)^N],
T_epsilon(r omega)=r[1+epsilon b_N(omega)]omega, T_epsilon(0)=0,
D_sigma=T_epsilon(D_sigma^0).

The use of a complex polynomial only specifies a real smooth angular function. Every geometric parameter and deformation is real.

Both materials are finite smooth embedded balls, hence SC and CB. They are distinct and nonnested; their boundaries share only two closed curves, no open wall. Their common fluid has an unbounded component and a bounded hidden chamber. For epsilon!=0 the boundaries are not invariant under all rotations about e.

Put B=(1+|epsilon|)(R+a sqrt(1+c)). If floor(N/2)>kB, their actual full complex far fields for the original p are different.

A completely explicit instance for every prescribed k,d is

a=1/k, R=4/k, c=1/2, epsilon=1/10, N=12.

Here kB=(11/10)(4+sqrt(3/2))<231/40<6. The complete character-six incident source satisfies

P_6 p( rho=1/k, phi=0, z )=-2 sum_(j>=0) J_(6+12j)(1) <= -3/71680.

This is a bound on a derived incident projection, NOT a lower bound on the far-field difference or an actual nonlinear matching residual.

## Dependencies

The proof uses the actual fixed-obstacle Dirichlet forward problem, smoothness to each actual smooth wall, Rellich's zero-far-field implication, and constant-coefficient interior continuation. Exact versions and the complete local derivations needed here are recorded in PROOF.md and REAL_PAIR_AND_FIELDS.md. The physical foundation was also read in the full appended F of staged phase059/SUBMITTED_PROOF.md; no historical verdict is used.

All new character, comparison-domain, zero-extension, energy, geometry and actual-source arguments are supplied directly. Borges-Lai arXiv:2005.01541v1 Theorem3.1 is used only to retire the overlapping continuously rotational route. No external inverse theorem is a black-box premise.

## Scope and first open arrow

CB and SC as whole classes remain UNRESOLVED. The candidate neither constructs a collision nor proves all-class uniqueness. The first open arrow beyond this scoped result is:

actual symmetry-breaking geometry -> controlled compatibility of all coupled character sectors for the original-plane residual.

Reproduce analytically using PROOF.md in order; no numerical scattering solve, mode truncation or computational certificate is part of the argument.

