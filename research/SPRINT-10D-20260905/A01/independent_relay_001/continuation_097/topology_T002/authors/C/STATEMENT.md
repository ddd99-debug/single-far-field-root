# C097 Role C — accessible crossing-angle obstruction

Author-level scoped candidate; independent review and verifier NOT_SUBMITTED. RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra; effort ultra; effective backend UNKNOWN. Branch C097-C-nonnested-angle. CB and SC remain UNRESOLVED.

## Definitions and fixed hypotheses

Fix k>0 and d in S^2. For j=1,2, Dj is a nonempty bounded smooth one-sided C-infinity material with connected own exterior Gj=R^3 minus closure(Dj). Its actual total field Uj=p+sj has p(x)=exp(i*k*d.x) with coefficient one, satisfies (Delta+k^2)Uj=0 throughout Gj, and has zero trace on the complete material boundary Gammaj. Only sj is outgoing, with sj(r theta)=exp(ikr)fj(theta)/(4*pi*r)+O(r^-2). Let Ginf be the unbounded component of G1 intersection G2.

A point x0 in Gamma1 intersection Gamma2 is an **accessible transverse crossing** if the two normals are nonparallel and, in a sufficiently small transverse coordinate neighborhood of x0, the common exterior sector belongs to Ginf. A connected smooth crossing arc C is accessible if this holds at each point of C. The hypotheses concern the real physical common fluid, not analytic extension across a material.

Write beta(x)=arccos(nu1(x).nu2(x)) in (0,pi) for the angle of the outward normals. Write alpha(x)=arccos(|nu1(x).nu2(x)|) in (0,pi/2] for the unoriented tangent-plane angle. Thus alpha is beta or pi-beta, and alpha/pi is rational exactly when beta/pi is rational.

## Scoped result C-angle

If f1=f2 on all of S^2, then at every accessible transverse crossing beta/pi is rational. On any connected accessible smooth crossing arc, beta is constant. Consequently a nonconstant normal-angle function on one such arc excludes equal full far fields for the same original unit plane.

No simple-eigenvalue, nonresonance, analytic-wall, smallness, convexity, symmetry, or full-common-fluid connectedness assumption is made in this local obstruction. It does not cover inaccessible crossings, tangencies, disjoint boundaries, or constant rational-angle crossings.

## Exact nonnested family C-SE

For every a>0, every original k>0,d, and any fixed orthonormal coordinates, put

    D1={x: x1^2+x2^2+x3^2<a^2},
    D2={x: x1^2/4+4*x2^2+4*x3^2/9<a^2}.

Both materials are SC and CB, they are nonnested, have no shared open wall, and their entire common fluid is connected. Their full far fields are unequal. This is an exclusion of this complete finite family, not a same-data construction and not complete CB/SC uniqueness.

## Dependencies and first open arrow

The proof independently derives the harmonic-polynomial angle restriction, actual trace transfer, connected intersection arc, and exact angle variation. It reproduces the C096 smooth-wall continuation mechanism (Lemma6.1 of the frozen repaired proof, SHA256 b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319), whose only deep imported PDE input is Garofalo–Lin1986 Theorem1.2(i). C096 all-mode Rellich Lemma4.1 is also reproduced. T/P/G/F verdicts are not premises.

First open arrow: obtain an additional global actual-unit-plane obstruction or an exact matching mechanism for nonnested geometries that pass the constant-rational-angle crossing test. The local jet argument cannot do this, as the explicit rational-angle Helmholtz example in ATTEMPTS_AND_FAILURES.md shows.

Reproducibility: follow PROOF.md, check the actual response in ORIGINAL_PLANE_MATCHING.md, and run the exact rational-arithmetic script geometry_check.ps1. Source statements, definitions, source-use limitations, and artifact bindings are in DEPENDENCY_SCOPE.md and CHECKSUMS.sha256. A Python equivalent is retained but was not successfully executed in this session.
