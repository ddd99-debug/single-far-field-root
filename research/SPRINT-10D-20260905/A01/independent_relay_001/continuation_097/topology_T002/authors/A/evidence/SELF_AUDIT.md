# Author self-audit; not independent verification

The following checks were made against the written equations before author freeze.

| Question | Result |
|---|---|
| Is the input plane changed by choosing the axis? | No: coordinates have z=d.x and p=exp(ikz), fixed coefficient one. |
| Are both walls actual finite distinct material walls? | Yes, two explicitly defined ellipsoids, then two real normal graphs of a common diffeomorphic nested pair. |
| Is F evaluated inside a material? | No, the outer wall lies at fixed positive distance in the inner body's own fluid. |
| Has a simple shell spectrum been assumed? | No. Simplicity is proved only for the regular m=0 angular ODE. All shell multiplicities are allowed. |
| Is a nonzero incoming channel actually proved? | Yes, endpoint regularity plus direct plane projection integration by parts gives -S_n(-1)/(ic). |
| Are the divisions legal? | H_n(a) cannot vanish because P Im(conj(H)H')=c>0. Endpoint coefficients do not vanish by a local integral uniqueness proof. |
| Does the Wronskian have the correct sign? | W=P(IH'-I'H)=2ic B=-2S(-1); thus v'(a)=-W/(P(a)H(a))=2S(-1)/(P(a)H(a)). |
| Is n=10 uniformly above the radial threshold? | Yes, lambda_10>=110 while c^2b^2<=100. |
| Is the explicit H upper bound correctly normalized? | H=Z/sqrt(P); Volterra gives |Z|<=3^(331/6), division by sqrt(3) gives 3^(164/3). |
| Does the perturbation formula preserve the source? | Yes, T is identity near the whole outer sphere, retaining b_p=(partial_r-Lambda_out)p. |
| Are symmetry-breaking response modes retained? | Yes, the whole H1 space and all spherical DtN multipliers are used. The 32-dimensional restriction is on real geometry controls only. |
| Are the two densities confused? | No: q12 is the trace of U1's derivative and becomes q2 only under the excluded F=0 hypothesis. |
| Is compact-family invertibility justified? | Yes: outgoing flux excludes kernels, Fredholm gives each inverse, norm-continuous local pullback and finite covering bound their norms. |
| Does the estimate control finite changes? | Yes, exact J,B coefficients and Neumann identity, not just a linear derivative. |
| Is there an uncomputed quantity? | The inverse/geometric norm values defining delta are not numerically evaluated; their finiteness is proved. No decimal control radius is claimed. |
| Was any global conclusion inferred? | No. Entire confocal family plus its stated compact-box neighborhood only; CB/SC remain unresolved. |

No critical internal mathematical gap was identified in this author audit. This sentence is not a service verdict or independent reviewer acceptance. The first open extension is explicitly outside the excluded family/neighborhood. The lane is CHECKPOINT and verifier status is NOT_SUBMITTED.
