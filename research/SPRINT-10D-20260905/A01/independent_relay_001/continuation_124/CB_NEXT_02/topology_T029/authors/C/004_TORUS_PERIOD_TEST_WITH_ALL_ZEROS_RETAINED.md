# C004 — the actual torus handles do not by themselves provide the needed phase period

AUTHOR_RESEARCH necessary-condition application, not a new general phase theorem. C081 B4 PROOF (blob 6732cfb7aca00c08ed38d11fc765c205435104c2), sections 2–5, and its complete foundations (blob 410a80c53423ad8ed4c5d318f5c8fcfefba83ac3) were read FULL. Their old argument already handles unbounded phase lifts and critical/rough nodal boundaries. That proof is not being claimed as new. This note supplies only the actual torus's two reflection-induced zero periods.

## 1. Exact conditional geometry, not a new radius seed

Use exactly A001's actual transverse-incidence torus and U_A. Consider any smooth positive function h on the two-angle torus for which r_0+h<R, r_0=1/k, R=3/k, and define the full toroidal graph as in A001. This is a diagnostic if a complete graph is ever supplied, not a positive candidate obtained by increasing A001's rejected h cap. The entire original h<1/(2k) class remains excluded by M003, independently of this note.

Let Omega be the TRUE fluid between A and that full graph. It is diffeomorphic to T^2 times (0,1) by r=r_0+t h(alpha,phi), with volume factor r(R+r cos alpha)>0. Thus it is connected and its fundamental group has exactly the two angular generators. The central axial hole is exterior fluid connected to infinity, not part of this shell and not deleted solid. There is no hidden common-fluid component in this strictly nested comparison.

## 2. Actual two-generator calculation

Suppose for a contradiction both complete walls have U_A=0 and U_A has NO complex zeros anywhere inside Omega. Choose a fixed 0<delta<min h. The full torus r=r_0+delta is inside Omega. At basepoint alpha=phi=0, take the two loops obtained by varying alpha alone or phi alone on this torus.

The same actual U_A is even under alpha -> -alpha (reflection of the a coordinate) and phi -> -phi (reflection of the b coordinate), by C003 section1. Each loop's image under U_A therefore retraces itself in reverse. Its winding number about zero is exactly zero. This is a calculation on the actual nonzero field, not an assigned phase or free source. The constant-radius loops remain in Omega even if the outer h has no symmetry.

All periods of Im(dU_A/U_A) on Omega consequently vanish: the two loops generate pi_1(Omega), the locally exact one-form has homotopy-invariant periods, and its integral is additive under concatenation. Integrating it along paths gives a single-valued smooth real phase theta on Omega.

## 3. Full current argument, with no normal-zero or bounded-phase assumption

For completeness the old C081 step is reproduced at its exact smooth-shell specialization. Write j=Im(conjugate(U_A) grad U_A)=|U_A|^2 grad theta. Let chi_epsilon be zero in an epsilon collar of BOTH full walls and one away from their 2epsilon collars. Since U_A is C^1 up to both walls and zero there, |U_A|<=C dist(x,boundary Omega), |grad U_A|<=C, and |j|<=C dist. The cutoff gradient is at most C/epsilon, its support layer has volume O(epsilon), and |atan theta|<=pi/2. Testing div j=0 with chi_epsilon atan(theta) yields

    integral chi_epsilon |U_A|^2 |grad theta|^2/(1+theta^2)
       = - integral atan(theta) j.grad chi_epsilon -> 0.

The left integrand is nonnegative and bounded by |grad U_A|^2, so dominated convergence gives grad theta=0. No bounded-lift assumption is imposed, and q on either wall may vanish at any points. Thus U_A has constant phase on an open shell. Real Helmholtz unique continuation propagates that constant phase throughout G_A, contradicting U_A=p+O(1/|x|) for the coefficient-one traveling plane. Explicitly evaluate at x=c d+L a and send L to infinity: sin(kc-theta_0) would vanish for every real c.

Hence every complete matched toroidal graph, if one exists, must contain at least one interior COMPLEX zero of this same actual U_A between the walls.

## 4. What has and has not been paid

Paid: actual source-preserving reflections; the complete true-fluid shell topology; both generator periods; an old exact current argument covering critical wall normals. No finite angular spectrum, no simple eigenvalue, no imaginary field through solid, and no global phase choice in the presence of internal zeros is used.

Unpaid: any description, count, charge, regularity or exclusion of the actual interior complex zeros; existence of the proposed complete wall; the full remaining-phase equation and nonlinear construction. An interior zero need not be a regular vortex line, and this proof does not assign it a charge. It cannot exclude a wall whose shell contains such zeros. The broader C081 theorem explicitly allows the resulting bounded nonzero components to carry nontrivial phase periods around their zero separators.

This is a source-specific topology filter, supplementary to discovery. It does not qualify as CB terminal progress, does not rescue the rejected thin collar, and is not a new version of M001's ground-state argument. Nearest general phase tool is OLD; novelty of this particular torus application remains UNKNOWN. No verifier request or independent acceptance is claimed.

FIRST OPEN ARROW: resolve the actual torus field's nonrotational zero-set/complete-wall structure while retaining internal zeros, rather than assuming the toroidal handle alone provides a free circulation. No numerical computation is involved; reproduce the two loop symmetries and the displayed cutoff identity.
