# Route tests and unsupported implications

The initial thought was to use a circular torus eigenmode. A scoped novelty search found it already recorded in c006/research/native/current_helper/DIAGNOSTICS.md, including its nonphysical status and finite-azimuthal limitation. It was therefore not republished as a new result. The new theorem deforms the torus and proves exact spectral preservation and loss of every continuous rotational axis.

An intermediate boundary-phase route would have needed a complex Hopf lemma saying that a nonzero complex Helmholtz solution in a smooth one-sided region has nowhere-zero boundary normal derivative. This is false even in a flat local model. For k>0, in Cartesian coordinates (x,y,z), put

    U=x sin(ky)+i[(x^2-k^(-2))sin(ky)+(y/k)cos(ky)].

Direct differentiation gives (Delta+k^2)U=0. On y=0 the value is zero and its y-derivative is kx+i kx^2, which vanishes on x=0. Yet U is nowhere zero for 0<y<pi/k: if its real part is zero, x=0; the remaining imaginary part is [t cos t-sin t]/k^2 with t=ky in (0,pi), which is strictly negative since its derivative in t is -t sin t<0 and its value at zero is zero. This exact local check is not a bounded-cell or physical scattering example. It explains why the final proof uses a real positive base eigenfunction and a uniform C^1 comparison, rather than a complex Hopf assertion.

The complete C3 construction is not claimed to have infinitely many angular modes. Absence of a first-order angular eigenidentity does not rule out a higher-order angular annihilator. No finite angular-tail estimate was run or inferred.

The physical implication left unproved is the existence of a global coefficient-one plane-plus-outgoing field matching both Dirichlet and Neumann data of the auxiliary cell, on a connected exterior of a separate admissible obstacle. The interior eigenproblem supplies neither that exterior nor radiation compatibility. A zero trace, local approximation, or local analytic continuation by itself would not supply the missing exact physical match.
