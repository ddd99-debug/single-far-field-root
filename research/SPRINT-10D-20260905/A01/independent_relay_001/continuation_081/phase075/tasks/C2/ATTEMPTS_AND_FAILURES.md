# C2 preserved preliminary attempts and failures

These records precede and do not replace the actual beta2 width theorem in PROOF.md. No final verification is asserted.

## A. Complete moving trace-space projection: algebraic correction

Assume a C1 family of COMPLETE fixed-frequency eigenspaces of constant dimension m actually exists. After a unitary pullback of the moving opening L2 spaces to a fixed real Hilbert space H, write N(t):R^m->H for its injective normal-trace map, G=N* N, P=N G^{-1}N*, c=G^{-1}N*g, and r=(I-P)g. Here g is one of the two actual physical phase normal traces; the same N is used for both.

Differentiating r=g-Nc and N*r=0 gives the exact formula
  r'=(I-P)(g'-N'c)-N G^{-1}(N')*r.
The last, tangential-to-N(E), term is present whenever the current mismatch r is nonzero. It is not legitimate to differentiate only the selected coefficients, hold the projection fixed, or discard this term before matching is achieved.

Exact hostile algebraic test: N(t)=(1,t)^T, g=(0,1)^T. Then
  r(t)=(-t/(1+t²),1/(1+t²))^T,
so r'(0)=(-1,0)^T. The incomplete formula (I-P)(g'-N'c) gives zero at0, because c(0)=0. The omitted term gives the whole correct derivative. This is an algebraic countertest only, not a physical pair.

For pure normal wall velocity h and mean curvature H=div_Gamma nu, a zero-trace eigenfield phi has Eulerian derivative phi' with boundary value -h partial_n phi. Its normal trace under unitary surface pullback has derivative
  N'=partial_n phi'-(Hh/2)partial_n phi.
The same formula holds for the actual exterior g using the actual outgoing shape derivative w with whole-wall datum -h g. Both the current geometry and physical boundary feedback matter.

First failure: this formula needs an actual constant-rank family E(t)=ker(-Delta_D(t)-k²), not merely a smooth spectral CLUSTER. A ball of radius pi at k=1 has first eigenvalue1. Under dilation by1+t, the eigenvalues scale by(1+t)^{-2}. In a small punctured t-neighborhood none equals1, so E(t)=0 although E(0) has dimension1. The fixed-frequency projection jumps. This physical geometry example invalidates unqualified differentiability. It is not a counterpair.

Repair selected in this task: determine the COMPLETE actual E at beta2 rather than assume a smooth eigenbranch. The exact width theorem proves E=0 and P=0 on an explicit open radial neighborhood. Consequently the projection there is identically zero; no candidate cavity coefficients are available to tune.

## B. Complete Fredholm/Cauchy correction at an assumed matched pocket

This derivation is conditional on a smooth pocket Omega already matched to the actual exterior unit-plane field through a nonempty opening Sigma. Let u_R,u_I be its actual two phases in the COMPLETE E, and phi_j a full real basis of E. Put n_alpha=partial_n u_alpha, n_j=partial_n phi_j.

For an Eulerian normal wall deformation h at fixed k, the interior derivative v_alpha must solve
  (Delta+k²)v_alpha=0 in Omega,
  v_alpha=-h n_alpha on the whole boundary.
Green's identity gives ALL necessary Fredholm conditions
  integral_boundary h n_alpha n_j=0
for every j and alpha=R,I. They are also the solvability conditions for this Dirichlet problem, through the selfadjoint Fredholm alternative. Let W_alpha be its E-orthogonal solution. The general solution is W_alpha+e_alpha with e_alpha in E.

At a matched opening moved consistently with the old exterior wall, the geometric curvature terms cancel between interior and exterior normal traces. The actual exterior derivatives w_alpha must therefore satisfy
  (I-P_N(E))(partial_n w_alpha-partial_n W_alpha)|_Sigma=0.
The coefficients e_alpha are then selected by that complete trace equation. The exterior w is fixed by the actual outgoing whole-boundary datum -h_old partial_n U, not freely chosen.

With exterior and opening fixed, w=0. If a nonzero hidden-wall velocity h satisfies all the finite Fredholm moments but also zero projected residual, one can add e_alpha in E to give zero Cauchy data on Sigma. Boundary Cauchy uniqueness forces v_alpha=0, hence h n_alpha=0 on the hidden wall. A nonzero smooth h would make n_alpha vanish on an open patch along with the Dirichlet trace, forcing u_alpha=0. This contradicts the actual phase property.

Using more than2 dim(E) disjoint supported bump functions constructs nonzero h annihilating all finite moment functionals. Thus complete first-order Hadamard moments are insufficient for full matching. This is a finite-codimension/direct-injectivity consequence, NOT a novelty claim. The lead identified a phase061 antecedent. No old phase061 proof was read or used as a premise. Also these linear moment conditions do not prove that a nonlinear fixed-eigenvalue branch exists.

First failure toward the original target: local isolation for a fixed exterior does not rule out a remote second wall, and simultaneous exterior deformation has nonzero physical w. This preliminary route was not promoted.

## C. Actual exclusive-domain spectral defect identity

For any bounded open exclusive domain Omega and actual opposite physical field U in H1(Omega), let phi_j be the COMPLETE Dirichlet eigenbasis, eigenvalues lambda_j. Define its weak outward normal functional on the quotient H1(Omega)/H01(Omega) by
  n_j([v])=integral_Omega grad(phi_j) dot grad(v)-lambda_j phi_j v.
This is well-defined because it vanishes for v in H01. The weak Helmholtz equation for actual U gives exactly
  (lambda_j-k²) integral_Omega U phi_j = -n_j([U]).
At a smooth seam this is the usual boundary pairing with the actual wall trace. This identity uses the actual field and all modes; no selected cavity field is substituted.

But at lambda_j=k² the resulting compatibility n_j([U])=0 is automatic even when the actual wall defect [U] is NONZERO. It cannot be reversed to infer a second zero wall. The correct zero-wall requirement is [U]=0, which then forces U to lie in the full E. At beta2, the exact proof gives E=0, while the actual physical U cannot vanish in the nonempty open exclusive region. Thus the actual zero-wall defect is necessarily nonzero.

The pair and incidence are axisymmetric, so actual phases are rotation-invariant and would lie in the invariant part of E if a second wall existed. Non-axisymmetric multiplicity cannot help them. This observation is not needed once the all-mode current E has been shown to be zero.

## D. Executed current-geometry diagnostics and repairs

1. spectral_diagnostic.py attempted numpy/scipy with the permitted installed interpreter. It failed at import numpy. The complete source and actual failure log are preserved. No installation or substitute interpreter was used.
2. spectral_diagnostic_stdlib.py repaired this using Python standard-library sparse finite-volume Lanczos with full reorthogonalization and Sturm bisection for the tridiagonal Ritz values. It used the exact beta2 strings but floating-point membership and staircase geometry. Lowest axisymmetric estimates rose from2.73734 to2.85230 to2.90731 as h decreased0.2,0.125,0.1. All source and real outputs are preserved. These values are NOT spectral enclosures or physical response calculations.
3. radial_width_diagnostic.py sampled the actual origin-radial width and found its largest sampled directed value2 at+e3, with opposite sign roughly-3.838 near-e3. The mathematical proof does not infer a maximum from these samples.
4. certify_radial_width.py then replaced the diagnostic by exact outward integer intervals, all2001 grid roots, analytic Lipschitz constant440, and exact unsampled remainder440/2000.
5. replay_radial_certificate.py independently verified all8004 bracket endpoint signs using Fraction arithmetic and a different140-bit square-root enclosure.
6. audit_input_strings.py exactly compared both coefficient arrays with the frozen phase074 strings and confirmed the radius, orientation, and axis endpoints. There is no positive/negative symmetrization.

## E. Research boundary

The newly carrying input is the exact beta2 positive-width certificate and its implication for the COMPLETE actual E+, N(E), and both physical phases. The raywise Poincare method itself is standard and has historical thin-domain antecedents noted by the lead. No novelty claim is made for that general inequality.

The first remaining physical arrow is realizing or excluding complete matching after leaving the explicit thin-positive-defect neighborhood. A necessary width increase is not existence evidence, and the result does not restrict the original arbitrary-topology target.

