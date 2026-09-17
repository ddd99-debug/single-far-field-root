# Downstream two-wall source test

Status: AUTHOR RESEARCH OUTSIDE req1 and req2. This is an executed attempt to use the missing whole outer zero trace, not a newly accepted theorem or an actual same-data pair. The full actual one-wall construction in B is its proposed dependency.

## Precise test

Does the actual complete outer zero trace eliminate the inner cusp by forcing the inner surface source to be analytically removable? Success would remove the remaining inner-boundary obstruction in the phase028 endpoint criterion. The proof in P cannot answer this: it obtains an analytic field near the OUTER curve from separation from a REGULAR inner source. B deliberately tests the inner source at its own support.

## Actual source and sign

Write L_k=Delta+k^2. For the actual original-plane solution on E_s, define u_s to equal U_s in the exterior and zero inside E_s. This is a locally H1 function on R3, not a global homogeneous Helmholtz solution. Its distributional source is
 T_s=L_k u_s.
For a smooth wall, with nu pointing OUT of the solid,
 <T_s,phi>=integral_boundary(E_s) phi partial_nu U_s.
Indeed exterior Green's formula has outward normal -nu; the u partial_n phi term is zero, leaving +phi partial_nu U. This keeps the actual normal-derivative source and its sign.

For every fixed enclosing ball, L_k:H1->H^-1 is bounded by its weak-form definition. The strong H1 convergence proved in B therefore gives
 T_s -> T_* strongly in H^-1 locally,
where T_*=L_k u_* is supported on the limiting actual boundary. This is a bound on the actual fields and actual densities, with no rescaling of the prescribed incoming plane. It does not prove pointwise bounds for partial_nu U_s.

Let G_k(x)=exp(ik|x|)/(4pi|x|), so L_k G_k=-delta. The global field u_s-p is outgoing outside a compact set and has source T_s. Hence
 u_s-p=-G_k*T_s.
To justify the equality, subtract its right-hand side: the difference is globally homogeneous distributionally and outgoing outside a ball, hence smooth by local elliptic regularity and zero by the entire-outgoing uniqueness argument in P. Convolution with the compactly supported H^-1 distribution is interpreted distributionally, and is analytic away from its support. For example, on the interior of E_s it obeys G_k*T_s=p. The same argument applies at the cusp limit.

Thus a uniformly bounded, convergent ACTUAL H^-1 normal source is fully compatible with the failure of analytic extension proved in B. The extension step is false for actual one-wall data even in this source norm. This does not make it false under an additional second zero wall.

## Retain the complete second wall

Now make an EXPLICIT conditional test: suppose an enclosing smooth H has complete trace U=0, for one of these actual fields or for a plane-approaching analogue. Let u_H equal U outside H and zero inside. Let T_H=L_k u_H. Then
 w=u_E-u_H
is the ACTUAL shell restriction, extended by zero, and
 L_k w=T_E-T_H.                                      (A1)
For disjoint regular boundary portions the densities are therefore
 +partial_nu_E U on boundary(E),
 -partial_nu_H U on boundary(H)
in the shell-source difference. At an inner cusp use the H^-1 source itself, not an assumed pointwise trace there.

For any entire homogeneous Helmholtz solution v, test(A1) with a compactly supported cutoff equal to1 near the compact shell. Distributional integration by parts gives
 <T_E-T_H,v>=<w,L_k v>=0.                            (A2)
In particular EVERY plane-wave moment vanishes, with both signs retained. The identity is exact for the full angular continuum. It is not a finite spectral cutoff.

This calculation does not cancel the two local surface distributions: they are supported on distinct walls. On a test function supported near one inner regular patch and disjoint from the outer wall, T_H is absent and the inner normal source remains. Replacing(A2) by T_E=0, or treating u_E as homogeneous across its inner source, is an unsupported step. The two-wall problem might prohibit such a configuration for another reason, but(A1)--(A2) themselves supply no source-removability estimate.

## Actual residual, and where this attempt stops

For the explicit B geometry, the trial outer H_s stays a positive distance from the inner cusp. Consequently B's actual exterior convergence gives, after the fixed smooth outer parametrization,
 R_s(theta)=U_s(Psi_s(exp(i theta)))
     -> R_*(theta)=U_*(Psi_1(exp(i theta)))
with every fixed derivative, including the actual axis regularity. This residual is the one to test. It is not freely prescribed. No assertion R_s=0 or R_*=0 has been established.

If R_* is nonzero at even one point, this particular geometric limit cannot carry an auxiliary-incidence sequence converging to the plane with complete outer zero trace; the same variational stability applies to convergent incident data. If R_* were identically zero, that would give only a cusped-inner limiting configuration and would still not construct admissible approximating pairs. Neither alternative has been proved here.

The exact first unsupported line in the attempted stronger compactness argument is an analytic-removability estimate for T_* that genuinely uses R_*=0. We have a complete source identity and a tested failure of the one-wall version; we do not have that extra estimate for the actual two-wall residual. A cutoff computation of R_* would not settle exact all-angle zero or provide a physical endpoint.

## Original scope

The original objective has not been replaced by this particular geometric family or by a singular obstacle. The B fields use the exact plane but only one admissible obstacle at a time. The endpoint criterion in P concerns two WHOLE zero walls and applies to the separate genuine continuation route only if its actual approaching sequence and inner/collar bounds are obtained. No source norm, conditional identity or local verdict constructs that sequence.

This is a researched boundary for the attempted automatic inner compactness repair. No physical nonexistence or failure of the established local auxiliary families is inferred.
