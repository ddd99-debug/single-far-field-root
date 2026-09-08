# Verification of the point-aperture phase obstruction

Run_id: `20260908T153052Z_982f252355af`

RH_MODE: `AUDIT_RH`

Terminal lane verdict: `PROVED`

This verdict concerns the exact theorem and the specified first-order compatibility system only. It is an audit of the supplied written proof, not a formal proof certificate, a moving-wall asymptotic theorem, or a resolution of an original physical-pair problem. The machine output is `verification.json`, whose mandated verdict vocabulary is `correct` or `wrong`.

## Statement and hypotheses

Let T be a real scalar spherical-harmonic multiplier with eventually nonzero coefficients a_l, with a_(l-1)/a_l tending to rho^-1 and a_(l+1)/a_l tending to rho, where 0<rho<1. Let Y(theta)=a dot theta+i b dot theta, with real independent a,b. Let mu be a nonzero finite complex point distribution with distinct, pairwise nonantipodal support. No smooth complex z satisfies Im(conjugate(Y) T(mu-z))=0. In particular no fixed smooth real h can satisfy this equation with z=hY.

For the application, alpha and beta are the first and second positive spherical j_1 zeros, and r_*=alpha/k, R_*=beta/k. The reduced transfer has a_1=0 and a_l=j_l(alpha)/j_l(beta) otherwise. The two-aperture specialization retains the standing point geometry. The real degree-one basis is orthonormal for physical surface measure; E_R t=sum_j t_j e_j and V_ji=e_j(omega_i). The specified physical coefficient kappa is real and nonzero in the bright-load reduction. The displacements s,h,zeta are real, with fixed smooth profiles h,zeta.

## Exact verification

1. Eventual bounded forward ratios imply exponential decay of a_l. Polynomial growth of distribution coefficients then implies smoothing. A smooth function has rapidly decreasing harmonic block norms. Multiplication by a degree-one function connects only neighboring degrees, so normalized blocks of Im(conjugate(Y)Tz) remain rapidly decreasing.

2. For c_j=x_j+i y_j, put w_j=y_j a-x_j b. Independence implies w_j=0 if and only if c_j=0. If H_l is harmonic and homogeneous of degree l, D=w dot grad H_l is harmonic of degree l-1, and Delta(|x|^2 D)=(4l+2)D. This proves (3.2). Homogeneity separates the radial and tangent derivative at q, giving precisely A_l and B_l in (3.3). Their normalized limits are c=(rho^-1+rho)/2>0 and l B_l/a_l tending to d=(rho^-1-rho)/2>0.

3. The addition kernel gives diagonal evaluation norm C_l, zero evaluation-derivative pairing, and tangent derivative norm squared C_l l(l+1)|w|^2/2. The Laplace integral in the proof is exact. On a fixed compact interior angular interval, differentiating up to two times costs at most l^r, while the two endpoint Gaussian integrals cost l^-1/2. Thus the off-diagonal kernel derivatives have size O(l^(r+1/2)). Distinct nonantipodal support ensures the needed angle coordinates are smooth.

4. Every off-diagonal term in the squared normalized norm is O(sqrt(l)), including the derivative factors B_l/a_l=O(1/l). After division by C_l they vanish. The diagonal limit is exactly the positive expression in (4.3). Therefore the point-source normalized block norms are bounded below by a positive multiple of sqrt(l), contradicting the smooth correction estimate. This proves the exact obstruction.

5. The fixed-argument spherical Bessel series gives j_l(x)=x^l/(2l+1)!! times (1+O(1/l)). Indeed the absolute sum of the nonconstant normalized terms is bounded by exp(x^2/[2(2l+3)])-1. Hence the reduced multiplier has the required adjacent ratios with rho=alpha/beta. This is a direct specialization of [NIST DLMF 10.53.1](https://dlmf.nist.gov/10.53).

6. The normalization of Phi_j gives outer derivative e_j. Regular degree-one Helmholtz modes have zero trace at beta, and all other distributional trace coefficients have unique reduced extensions, smooth on compact interior sets. Pairing the stipulated trace equation (6.1) with e_j yields (6.2). Substitution of f=g-V^Tt gives (6.3), including the sign. Pullback of a physical surface delta contributes R_*^-2. Free degree-one corrections vanish at alpha, and the reduced transfer kills sY, yielding (6.4). Differentiation at r_* gives exactly j_1'(alpha)/j_1'(beta); its reality makes (6.6) a necessary condition for (6.5). The harmonic obstruction therefore excludes the specified system in its stated nonzero-load, independent-phase regime.

7. At s=h=0, the two columns of V are independent because the two directions are distinct and nonantipodal. Thus Vf=0 implies f=0. If mu=0 in the shaped system, the real matrix sI+B_h annihilates both Re t and Im t, so independence forces a kernel of dimension at least two. This is only a necessary condition. Constant-phase fields and families without a fixed smooth profile are correctly left outside the obstruction.

8. At a positive j_1 root z, tan z=z and j_1'(z)=j_0(z)=cos z is nonzero. The recurrence gives the stated j_2, j_3, and j_4 values at beta; j_4(beta)>0 since beta>2pi>6 and cos beta>0. The identities agree with [NIST DLMF 10.51](https://dlmf.nist.gov/10.51). Hardy's inequality gives the common H0^1(0,1) form domain. For m>l the form difference is at least [m(m+1)-l(l+1)] times the L2 norm squared, so min–max gives strict growth of every indexed radial eigenvalue. The second j_4 zero exceeds beta. Positivity near zero and at beta, together with simplicity, then forces the first j_4 zero above beta. All l>=4 are excluded uniformly. The finite lower degrees and j_1' can be handled by continuity on a smaller interval. The same comparison isolates the inner degree-one zero. This also agrees with the positive-zero monotonicity in [NIST DLMF 10.21(iv)](https://dlmf.nist.gov/10.21#iv), after using [the exact spherical-to-cylindrical relation](https://dlmf.nist.gov/10.47).

## Dependencies and findings

There are no unresolved critical errors or gaps. There is no first unproved or false line within the declared theorem and specified linearized system. The companion denominator assertion is discharged by the appendix supplied in this input, not by an unavailable companion manuscript. The Legendre estimate is proved within the input. Standard Hardy, min–max, and special-function identities were checked in their precise contexts. ArXiv theorem search returned unrelated matches; the required web fallback verified the relevant identities, and unrelated results were not used as evidence.

An independent gpt-6-astra/ultra reviewer checked sections 5–7 and the appendix. The root separately reconstructed these deductions. Agreement itself is not mathematical evidence. A concern about repeating the two-point geometry was resolved by the standing hypotheses; no target was narrowed during adjudication.

The first open arrow outside the declared result is: a singular moving-wall family implies the stipulated first-order trace system with controlled remainders. No assertion is made that this arrow is true for every such family, or that solving it is the only possible route for further physical research.

## Reproducibility and artifacts

`INPUT_PROMPT.md` is an unchanged copy of the runtime-supplied prompt for this run, preserving the statement and proof text being audited.

Read the supplied proof in its original order, then inspect `audit_logs/statement_checks.jsonl`, `audit_logs/reference_checks.jsonl`, and `audit_logs/events.jsonl`. The logs record each local deduction, source match, scope decision, and reviewer result. `verification.json` is schema-validated and written by `write_verification_output`. `STATE_DELTA.json` makes no canonical-state changes. `DEPENDENCY_GRAPH.mmd` records the mathematical dependency boundary. `CHECKSUMS.sha256` covers the explicit immutable audit artifacts and copied structured logs. It excludes itself and runtime-owned files that may remain open or change while this worker runs. The initial attempt to hash the live runtime transcript failed; that manifest is preserved as `CHECKSUMS.initial-unverified.sha256` and is not a certificate.

No floating-point computation, new package, runtime installation, Lean build, or formal axiom audit was used or claimed. There are consequently no computational proof claims requiring executable mathematical source. Existing source proofs, other workspaces, Git branches, canonical controls, and Goal state were not changed.
