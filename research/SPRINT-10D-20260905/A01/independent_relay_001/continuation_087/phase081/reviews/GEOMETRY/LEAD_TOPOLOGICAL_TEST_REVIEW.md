# Separate review of the lead's protected odd-family test

Terminal verdict: CHECKPOINT.

This is a geometric diagnostic only. No original theorem, exact data-matching root, or fresh verification scope is asserted.

## Frozen versions

Original lead/PROTECTED_TOPOLOGICAL_MATCHING_TEST.md:

    3703b66107d9c41bb1e8e6a1227896e5c65886b3ac619a00360f57fab86b8f1b

Repaired lead/PROTECTED_TOPOLOGICAL_MATCHING_TEST_V2.md:

    c78ebfe61b3f0462c36ddb5735dbca62379866a8e16db4ca2298d0b47237699e

Both byte-identical copies are preserved in frozen_c2_first/. The original gap is retained below rather than overwritten by the repair.

## Reconstruction of the core argument

Let N>=1 and h:S^N->C^1(S^2;R) be continuous and odd. Suppose all h(a) have geodesic Lipschitz constant at most M. Evaluation at m points, with m<=N, gives a continuous odd map into R^m. Borsuk–Ulam supplies a parameter with all m values zero. If those points form an eta-net, then every value of that h(a) has modulus at most M eta. Consequently a simultaneous lower bound ||h(a)||_infinity>=delta for every parameter is impossible whenever a net has at most N points and M eta<delta.

The theorem being used is the continuous antipodal Borsuk–Ulam theorem: an odd map S^N->R^m with m<=N has a zero. One derives this from the no-odd-map theorem for spheres by normalizing a hypothetical nonzero map into S^(m-1). Primary proof read: Mahender Singh, *A simple proof of the Borsuk-Ulam theorem for Z_p-actions*, arXiv:1008.1134v1, paper_id=Singh2010BorsukUlam, theorem_id=unnumbered Borsuk-Ulam Theorem. Complete statement: for free Z_p-actions on S^n and S^m, any continuous Z_p-equivariant map S^n->S^m requires n<=m. Here p=2, the actions are the ordinary antipodal involutions, and equivariance is exactly oddness. The relevant proof passes to projective-space cohomology and excludes the map in degree m+1; the source's full four-page proof was read and stored in sources/. No nonstandard group-action theorem is needed beyond this checked specialization. For m=1 the zero statement also follows directly from connectedness and oddness.

The net estimate can be made explicit without invoking an unproved asymptotic. A maximal eta-separated set on S^2 is an eta-net. Its disjoint caps of radius eta/2 have area at least eta^2/pi when eta<=pi, so its cardinality is at most 4pi^2/eta^2. For N>=4 choose eta=2pi/sqrt(N), giving at most N points and therefore some parameter with

    ||h(a)||_infinity <= 2pi M/sqrt(N).

For N=1,2,3, one sample point gives ||h(a)||_infinity<=pi M, which implies the same displayed bound. If M=0, every h(a) is spatially constant, and a scalar odd evaluation has a zero. This verifies the O(M/sqrt(N)) statement and its small-N/zero-slope edge cases.

## Original gap and V2 repair

The original file's first unsupported implication was its physical application: h(a) in C^1 and R+h(a)>0 do not imply a C-infinity obstacle. They provide only a C^1 radial graph. V2 explicitly adds the requirement that each individual h(a) is C-infinity while keeping parameter continuity and the uniform slope bound in C^1. That repair is sufficient for this point.

For complete clarity, positivity must hold for the whole odd family, meaning R+h(a)(omega)>0 for every a and omega. Then it also holds for the antipodal companion R-h(a)(omega). Each positive smooth radial graph bounds a bounded open star-shaped obstacle, and its exterior is connected by radial escape to a surrounding sphere. The maximum same-ray radial separation of the antipodal walls is exactly 2||h(a)||_infinity. That is a radial separation, not an asserted equality with their Hausdorff distance.

## What is and is not excluded

The conclusion is only that a high-dimensional entire odd parameter sphere cannot simultaneously have uniform positive radial separation and uniform slope. The parameter supplied by evaluating a spatial net need not be a root of the actual far-field matching equations. Therefore the argument does not show that every finite-data root, every Borsuk–Ulam-selected data root, or any specific sequence of data roots coalesces.

Conversely, finite-data root existence alone gives no mechanism for excluding small-deformation parameters. The compact Hilbert-cube remark is a useful illustrative risk, not a theorem about an unspecified family. One exact model is h_a(omega)=sum_{n>=1} a_n 2^(-n^2)(omega·e3)^n, |a_n|<=1. Its tails converge in every fixed C^m norm, it defines a compact smooth image of the coefficient cube, and coordinate vectors e_n have sup norm 2^(-n^2). This example provides diagonal-near shapes without claiming where any physical data roots lie.

The first open arrow is unchanged: a data-specific root-selection/correction mechanism must retain positive separation and cumulative smoothness while enforcing the complete actual far field. The reviewed V2 correctly declines to supply it. This is a successful hostile test of an all-parameter protected-family premise, not a no-go theorem for all topological constructions or for the original physical pair.

## Review status

The finite-net/Borsuk implication is supported as scoped. The original physical regularity gap is explicitly repaired in V2. The reviewer's own earlier G3/G4 were not reviewed or used as accepted premises. Original problem: UNRESOLVED.
