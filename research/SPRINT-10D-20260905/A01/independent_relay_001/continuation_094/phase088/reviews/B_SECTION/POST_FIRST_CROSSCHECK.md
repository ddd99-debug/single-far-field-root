# B_SECTION bounded post-first crosscheck

Finding for the explicit P1–P8 derivation and direct geometric/spectral diagnostic: **VERIFIED_IN_REVIEW**.

This is an independent nonauthor review of `E_TERMINAL/POST_FIRST_COMPARISON.md`, SHA256 `f28ee2b9d314b208eac32377da87c1b4a4542e4789560436331e88e48ec4eb21`, all 141 lines. The newly authorized document was read only after B_SECTION's immutable first report and binding had been completed. No C/D draft, later old return, A_MATRIX original report, external primary source, model session, descendant, or verifier was opened or invoked. E's description of A's work is newly visible attributed information; it is not used to establish the mathematical conclusions below.

The first report remains SHA256 `81e3612a2cc88445a27749231c5e61752c533bfee1644037451a0709ed0cf5f0`; its original binding remains SHA256 `dbc4cefc8885165ff423c1435d7c4198b34f0671ae67deb8a1642bbe024e6223`. Both hashes were checked again in this bounded task. Neither file was edited. This crosscheck neither changes the first report nor adjudicates the original global counterpair.

## P1–P8: exact domains and quantifiers

**VERIFIED_IN_REVIEW.** E's expansion uses the same axisymmetric A_tau^s spaces, p=1/4, positive compact tau interval, fixed positive sigma lower bound, and sufficiently small twelve-derivative meridian-map neighborhood as frozen J. It adds no incidence, geometry, outgoing-boundary, or spare-analytic-width hypothesis.

For polynomial zonal f, real covariance gives

`g_z=(Lambda_(X_z)-Lambda_b)f_z`,

and the spherical operator commutes with rotation. The finite degree projections extend this identity holomorphically. The expression A(z)f_z, supplied by the physical variational construction, establishes the continued output in H^(-1/2). Thus P1 does not assume in advance that the infinite rotated output series belongs to its desired weighted space.

P2 applies to the **operator derivatives** of A(z), before applying them to differentiated input data. At the round embedding, `X_z=b theta` is independent of z. Each positive derivative of the perturbation is consequently O(epsilon) in the required C2 embedding norm. Differentiating the inverse and coefficient formulas gives finite products of bounded inverses with at least one O(epsilon) factor. The fixed finite map derivatives and the same fixed pole disks control these factors. For q=0 the original norm perturbation estimate applies. For q=1,...,4 no shrinking-margin Cauchy estimate is being substituted for the finite derivative control.

The full product derivative is therefore bounded by

`||partial_z^r g_z||_(H^(-1/2)) <= C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_(H^(1/2))`,

not by C epsilon times the undifferentiated H^(1/2) norm. This is exactly the qualification required by the scaling test in B's first report. P3 and P4 retain it.

The degree-l generator moments in P5 have the correct exponential factor exp(−2 tau m). Their zeroth moment is `P_l(cosh(2tau))`; the j-th moment is the squared norm of the j-th differentiated rotated zonal harmonic. The upper bound follows from |m|<=l. For the lower bound, differentiating the positive Laplace-integral factor 2r times gives nonnegative terms: the total number of odd derivatives is even, so powers of A' are even, while even derivatives are positive multiples of A. For large l the term with 2r distinct first derivatives is positive. On t of order (l+1)^(-1/2), A'/A stays bounded below and A^l retains a fixed positive fraction of exp(2 tau l). This gives the required factor `(l+1)^(2r−1/2)` after integration. The finitely many lower degrees are covered by the zeroth moment. Constants are uniform on the stipulated compact positive tau interval.

The polynomial orders in P6 and P7 are exact:

* Rotated H^(1/2) input has squared weight `(l+1) M_(l,j)`, hence `exp(2 tau l)(l+1)^(2j+1/2)`, corresponding to A_tau^(j+1/4).
* Rotated H^(-1/2) output with its zeroth and r-th derivatives has squared weight `(l+1)^(-1)(M_(l,0)+M_(l,r))`, bounded below by `exp(2 tau l)(l+1)^(2r−3/2)`, corresponding to A_tau^(r−3/4).

Combining these bounds proves exactly

`Lambda_X-Lambda_b : A_tau^(1/4+r) -> A_tau^(-3/4+r)`,

with norm at most C_r epsilon. Polynomial density identifies the completion with the same physical operator because its unweighted Sobolev action is already continuous. The previously stated smaller-width limit and Fatou argument give the controlled endpoint width; E does not add a uniform analytic extension beyond it.

Only r=0 and r=4 are used downstream. E expressly limits its conclusion accordingly; it does not claim unrestricted r from twelve derivatives. The existing finite derivative counts for the rotated embedding, regular gauge, and removed potential cover these two cases, including the fixed-disk pole control. The same Leibniz accounting for scalar multipliers is valid in the unchanged spaces.

**EXPOSITION_ONLY.** The inaccurate literal signature at frozen line 1364 remains inaccurate. P1–P8 makes explicit the proof already supplied by the frozen J1 formula and following moment comparison. It is not a new right inverse, altered domain, missing regularity hypothesis, or replacement carrying theorem. This supports the first report's limited exposition classification; it does not turn a subsequently repaired critical gap into a retrospective pass.

## The exact real geometry diagnostic

**VERIFIED_IN_REVIEW.** The existing sufficiently-small neighborhood may be chosen so the actual central boundary displacements are below 1/10. At the inner wall the precise bound includes both `sup|Phi-bw|` and `b|Q-qbar|`; E retains both. This choice can be made before the later small parameters are selected and is already permitted by the frozen neighborhood quantifiers. It adds no structural assumption to SECTION or the original target.

At the fixed normalized base, a<.71 and b>6.9. The perturbed inner material lies in B_1(0). The outer boundary lies strictly outside radius 34/5, and its unchanged degree about the origin places the origin on the same interior side as at the sphere. Since the smaller ball is connected and has no boundary crossing, B_(34/5)(0) lies in the outer material. This argument uses only the existing near-sphere embedded construction. It does not impose star-shapedness on general admissible obstacles.

For the actual difference shell `G=B minus closure(A)`, the open annulus `3<|y|<34/5` is therefore contained in G. The common torus components cancel from this set difference because they are identical and separated from the central materials.

In every direction this annulus has projection interval `(−34/5,34/5)`. Thus every affine slab containing G has width at least 68/5, and every ball containing G has radius at least 34/5, regardless of its center. The same lower bounds hold for sets containing the larger central obstacle. These conclusions use exact diameter/projection arguments; the remote tori cannot make them smaller. The physical similarity divides lengths by the prescribed k.

Consequently the direct common-ball test with kR<pi and the direct thin-slab spectral test with kh<pi cannot be satisfied by an enclosure of G. The elementary slab inequality follows by zero extension of H_0^1(G) functions to the slab, the one-dimensional Dirichlet inequality on each normal line, and Fubini. It requires no newly imported obstacle theorem.

## Exact two-function Rayleigh check

**VERIFIED_IN_REVIEW.** Set R=34/5, L=R−3=19/5, and `chi(r)=sin(pi(r−3)/L)` on (3,R), zero outside. Because its boundary values are zero, each

`v_l(y)=chi(|y|) Y_l0(y/|y|)/|y|`, l=0,1,

is a nonzero member of H_0^1 of the annulus, and extension by zero places it in H_0^1(G). No smooth matching of the radial derivative across the two artificial spheres is required for H^1 membership.

For orthonormal spherical harmonics, the L2 norm is `integral chi^2 dr`. The radial energy expands as `integral (chi'−chi/r)^2 dr`; integration by parts cancels the chi^2/r^2 terms because chi vanishes at the endpoints. Adding angular energy therefore gives exactly

`Rayleigh(v_l)=pi^2/L^2+l(l+1) integral(chi^2/r^2)dr / integral chi^2 dr`.

The L2 and energy cross terms between degrees 0 and 1 vanish by harmonic orthogonality. Every nonzero vector in their two-dimensional span has Rayleigh quotient bounded by the maximum of their individual quotients. Since r>3,

`Rayleigh <=25 pi^2/361+2/9 <144278/159201 <1`.

The integer arithmetic was executed directly: numerator `25*484*9+2*49*361=144278`, denominator `49*361*9=159201`; their difference is positive. The strict pi comparison uses pi<22/7. No eigenvalue approximation is involved. The variational characterization then gives `lambda_2(G)<1`; after the physical similarity, `lambda_2(G_physical)<k^2`. Domain monotonicity gives the same upper bound for lambda_2 of any containing bounded Dirichlet domain, including any common containing ball.

This rules out application of a criterion requiring k^2 to be below lambda_1 or lambda_2 **of this difference region or a containing region**. It does not assert that these are necessary conditions for every uniqueness theorem, and it does not test a theorem formulated on a different geometric object.

The additional exact volume ratio of the contained annulus to the normalized unit ball is `(34/5)^3−3^3=35929/125>1`. Thus a volume-smallness condition with threshold the unit-ball volume would also fail if its geometric object is G or a containing region. This is a supplementary check of E's stated geometry, not a newly assumed source theorem.

## Source applicability and unchanged proof boundary

**NOT_REVIEWED.** This bounded task did not reopen the Stefanov–Uhlmann primary PDF, the Colton–Sleeman source, the inaccessible Gintides source, E's retrieval logs, or A_MATRIX's original report. Their precise source statements, historical attributions, and exact choices of geometric object are therefore not independently reverified here. E explicitly records the Gintides retrieval limitation and avoids importing that result. My verified conclusions are the direct geometry, the direct slab inequality, and the exact two-function min–max calculation; application to an externally quoted theorem is conditional on that theorem actually having the stated hypotheses on the stated object.

The geometric/spectral diagnostics are supplementary obstruction-to-applicability tests. They do not prove the existence of the two zero walls, supply the torus return, modify the original fixed incidence, or provide an additional premise for SECTION. Conversely, P1–P8 is an explicit expansion of an existing local carrying estimate, not an additional global existence argument. No new hypothesis or new carrying proof has been smuggled into the frozen SECTION by the reviewed elaboration.

All new writes in this bounded task are this file and `POST_FIRST_CROSSCHECK_BINDING.json`. The binding retains the actual successful integer result and the preceding PowerShell array-expression error; that error was in the diagnostic display, not in a mathematical inequality or source document. No first-packet checksum or frozen file is changed.
