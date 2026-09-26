# C081 independent author-side follow-up: C2 focus departure proof

RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra, reasoning ultra; effective backend UNVERIFIED. This is an independent nonauthor mathematical/arithmetic review within the author-side workflow, not fresh native service acceptance. No verifier request was made by this reviewer. The earlier R_GEOMETRY review remains unchanged.

Terminal verdict: CHECKPOINT. Original target: UNRESOLVED.

## Finding and exact scope

No critical mathematical error or carrying gap was found in the frozen complete focus proof. In particular, the new positive-width envelope bound

    B_Q = 36730560315517/17179869184000 < 11/5 < pi

is supported by the interval algorithm and by independent exact arithmetic. It applies to the **entire explicitly stated A2 family starting at beta2**, for every |t|<=2 and every relative azimuth rotation. Applying the already reviewed complete radial Poincare and actual-field restriction lemma excludes a same-full-complex-far-field endpoint throughout that family. This is an exact finite-family physical obstruction, not an estimate of its physical residual or Hessian and not original-class uniqueness.

The beta3 width certificate and both distinct coefficient departures also check. Each departure is legal and has exact additional maximum material-speed integral and maximum normal-speed integral 8/5 in normalized coordinates. Both directed widths exceed pi at each endpoint. That only passes the necessary width screen.

One small justification clarification remains: section 3's strict containment in open B_(49/5) does not follow from the coefficient box alone. The box gives |X|<=49/5. Strictness for the **specific segments here** follows additionally from their fixed plus coefficient j8=-1/5 and minus coefficient j0=-1/5. Equality in |c+r omega|<=2+39/5 would require the aligned outer pole and r=39/5, whereas those two outer-pole radii are 29/5. Thus the scoped statement is true; adding this sentence would make its justification explicit. The B10 support and all other constants are unaffected. The lead was notified.

## Frozen inputs and independence

Reviewed complete input: tasks/C2/focus_departure/PROOF.md, SHA256

    1a74aa62e319c1212826b5a703ccdc16176e84bdd00a163ded3daa8c74669d69.

I read the complete new proof, all accepted geometry producers and interval kernel, independent endpoint replay, input-audit source, and exact output summaries. I froze copies and hashes before running tests. A1's statement and A2's proof were used only as exact definition dependencies for beta2, eta and the nonzonal family. No rejected diagnostic output was a premise. The prior general width lemma was not reproved; only its hypotheses and physical application to these new geometries were checked. No physical response computation, other research route, external read/search, nested agent, model call, verifier, installation, Git, Goal or service operation was performed.

INPUT_HASH_BINDING.json contains the initial proof/source/certificate binding. BINDING_CHECKS.json confirms every copy agrees both with that binding and with the author's CHECKSUMS.sha256, and binds the additional A1/A2 definitions. The copied inputs are under inputs/. They are preserved inputs, not reviewer-generated certificates.

## Nonaxisymmetric star-shapedness: azimuth terms are accounted for

For a general own-center radial graph X=c e3+r(theta)theta, use the nonunit normal n=theta-grad_S r/r. Since theta dot grad_S r=0,

    X dot n = r+c mu -(c/r)(e3 dot grad_S r).

On S2, grad_S mu=e3-mu theta and the azimuthal tangent vector is orthogonal to e3. Therefore

    e3 dot grad_S r = (1-mu^2) partial_mu r,
    r(X dot n) = r^2+c mu r-c(1-mu^2) partial_mu r = Q.

This identity is valid with nonzero azimuthal derivatives. Such derivatives enter the length of n and hence the unit normal, but cannot change the sign of X dot n. No azimuth derivative was omitted from a term where it contributes.

For an actual rotated A2 wall,

    r(mu,phi)=r0(mu)+t H(mu)cos(2(phi-alpha)).

At fixed phi, tau=t cos(2(phi-alpha)) is constant under partial_mu, so partial_mu r=r0'+tau H'. Consequently the entire two-parameter rectangle -1<=mu<=1, -2<=tau<=2 safely covers the actual Q at every point and every rotation. This argument should not be generalized to an arbitrary amplitude tau(mu,phi): a mu-dependent tau would introduce an additional H partial_mu tau term. No such generalization is asserted here.

Smoothness at the poles is retained: (1-mu^2)cos(2(phi-alpha)) equals (theta1^2-theta2^2)cos(2alpha)+2 theta1 theta2 sin(2alpha). Multiplication by the stated polynomial A(mu) gives a globally smooth real-analytic spherical function. The coordinate identity therefore extends across both poles.

The exact certificate gives r>3, in fact the displayed lower enclosures are about 4.636 and 3.822, and Q>0 for both walls. Thus each body contains its own-center ball of radius greater than 2 and hence contains the origin. Every origin-ray intersection is transverse and outward, so no ray can have two intersections. This verifies strict origin star-shapedness for all actual walls and the four endpoint envelopes. Smooth positive own-center graphs are admissible bounded obstacles with connected individual exteriors; their origin-radial union has connected common exterior.

## Independent exact star-shapedness replay and derivative constants

The author polynomial conversion was checked as an identity: both degree-eight Bernstein expressions agree with the explicit degree-at-most-six Legendre expressions at nine distinct rational mu values. Since their difference has degree at most eight, this proves exact identity; it is not a numerical fit.

The reviewer-written independent_starshape_check.py imports no author interval routines. It uses Python Fraction intervals and independently re-evaluates all 256*64 rectangles on each side, for **32,768 exact cells total**. Its exact output confirms the author's lower Q and radius bounds and upper radius and |r_mu| bounds enclose the independently replayed bounds. All Q lower bounds are positive. The code and complete extrema are in INDEPENDENT_STARSHAPE.json/.log.

The degree-seven derivative coefficients are 4 times consecutive degree-eight coefficient differences because u=(1+mu)/2. Interval subtraction may lose the shared-tau correlation, but only enlarges the enclosure; it does not underestimate it. De Casteljau evaluation on an interval of u likewise retains a valid enclosure. Every input coefficient and operation in the carrying checks is rational; diagnostic decimals are unused.

For a constant-tau endpoint envelope, at an origin-ray root q=r and s<=b+2. The level-set radial derivative is exactly F_s=Q/(r s), so F_s>=q_min/[b(b+2)]. Differentiating q=sqrt(s^2+c^2-2cs eta) and local mu=(s eta-c)/q at fixed s gives the two terms used in the displayed bound for |F_eta|. With a<=r<=b and |r_mu|<=M this proves the quoted upper quotient for |rho_eta|. Independent exact recomputation of its ceiling gives **112 and 164**. The bounds hold for the complete constant-tau interval and therefore for both endpoint envelopes on each side; an all-angle derivative estimate for the actual nonaxisymmetric radius is not needed for the envelope step.

The actual bounds also satisfy a>3 and b<9. Thus every envelope root is initially bracketed by s=1 and s=11: its distance from the own center is at most 3 at the first endpoint and at least 9 at the second. These signs are also individually certified by the root programs.

## Envelope reduction and whole-direction width

For each fixed side and each own-center angular direction, the actual radius lies between r0-2H and r0+2H, irrespective of the sign of H and irrespective of the rotation. It follows as a statement of actual sets that

    D^(-2) intersect D^(2) subset D_actual subset D^(-2) union D^(2).

All three bodies have been shown origin-radial. The union and intersection of the two envelope bodies therefore have origin radii equal to the maximum and minimum of the two endpoint origin radii. This proves the displayed upper bound by max(plus envelopes)-min(minus envelopes). No substitution of local-center radii for origin radii occurs.

The maximum or minimum of two C-Lipschitz scalar functions is again C-Lipschitz. Thus the right-hand side has Lipschitz constant 112+164=276 in the origin cosine. Each direction lies within 1/2000 of a grid node. The envelope code uses the upper endpoints of both plus root brackets and the lower endpoints of both minus brackets, which is the correct direction for an upper width enclosure. Adding 276/2000 produces exactly the stated B_Q.

The separate Fraction endpoint replay, executed in replay/, passed **40,020 endpoint signs**: 8,004 each for beta3, escape and repair, and 16,008 for the four quadrupole envelopes. BINDING_CHECKS additionally verifies that every certificate contains exactly once each grid index 0,...,2000, all brackets are strictly ordered, the maximum and constants use denominator 2^100, and the stated rational global bounds are consistent. The replay does not by itself prove star-shapedness; the independent cell calculation above supplies that missing geometric input.

## All-mode physical application and exact scaling

The hypotheses of the previously reviewed general width result hold: each actual A2 wall is a smooth origin-radial graph; the common exterior is connected; the directed positive defect is nonempty because both H vanish at the poles and its positive-axis gap is exactly 2. Its width is at most B_Q<pi. The complete Dirichlet spectrum, including all components and angular modes, therefore satisfies lambda1>=pi^2/B_Q^2>25 pi^2/121>1. This is not a truncated-axisymmetric conclusion; only the bounding envelopes are axisymmetric.

Under hypothetical equal full complex data, Rellich and common-exterior connectivity identify the two total fields there. The actual minus field restricts to an H01 Dirichlet eigenfield in the positive defect using the prior smooth-wall zero-extension/distance-cutoff argument; rough crossing seams do not add a hypothesis. It is nonzero by unique continuation in its connected physical exterior and the nonzero coefficient-one plane-wave asymptotic. This contradicts the complete spectral bound. No standing-wave surrogate, adjustable cavity eigenfield, extra incidence, or continuation through a solid is used.

For the fixed original k,d, x=k^-1 R y preserves incident amplitude one, takes every relevant length and cost to its value divided by k, multiplies Dirichlet eigenvalues by k^2, and transforms far fields as k^-1 f(R^T hat x). The same-data exclusion and both departure conclusions therefore transfer exactly.

## Beta3 and both separate departure/cost claims

The frozen A1 beta and eta strings give the exact displayed beta3 vectors. Beta3's positive width upper bound is newly certified and equals 7627861917771/3435973836800<9/4, so its complete positive-defect frequency-one kernel remains zero. Its reverse axis gap is exactly 3.88714675663511271; it was not mistaken for a positive-width bound.

The two departure increments are independently bound to beta3 in BINDING_CHECKS. Each endpoint and the entire connecting coefficient segment remain in [-1/5,9/5]^18. The fixed exclusive-ball clearances and analytic radial admissibility follow from the prior box geometry. The sharpened reach ratio 3364/(2195 pi^2)>3/20 is valid; it uses |X''|<=439/5 and the same chord/normal-projection argument reviewed previously. The elementary bound pi<22/7, and hence pi^2<10, suffices for the displayed comparisons.

The exact directed pole gaps are:

| Departure | Positive north-pole gap | Reverse south-pole gap |
|---|---:|---:|
| (2), plus j0 +1/2 | 18/5 | 338714675663511271/10^17 |
| (3), plus j0 +7/10 and j1 +2/5 | 18/5 | 318714675663511271/10^17 |

All four exceed 22/7. They are lower bounds for the appropriate suprema, so no assertion about the exact maximizing direction is needed. The separate whole-direction upper certificates also pass the endpoint replay. Passing these tests does not prove resonance or matching.

For the repair, the plus radial velocity equals (1-u)^7(7/10+5u/2), with derivative (1-u)^6(-12/5-20u). Its maximum is exactly 7/10; for the first departure the plus maximum is exactly 1/2. The minus maximum is exactly 8/5 in both segments. Hence each integral of the maximum material speed is exactly 8/5, and the sums of the separate supremum integrals are 21/10 and 23/10. Normal speed is bounded in absolute value by material speed. At the minus north pole the smooth axisymmetric normal is radial throughout the segment and the absolute speed is 8/5, so the **maximum normal-speed integral is also exactly 8/5**. This last equality is justified specifically for these paths, not by equating normal and radial speeds in general. The axis departures give only the asserted lower bounds on the sum of origin-radial C0 changes.

## Executed tests, preserved failure and first open arrow

All executions used the already permitted interpreter. No runtime was installed or substituted.

* replay/replay_focus_endpoints.py: exit 0, all 40,020 endpoint signs passed, about 74.49 seconds. Output replay/FOCUS_REPLAY.json; raw ENDPOINT_REPLAY.log.
* independent_starshape_check.py: exit 0, all 32,768 rational cells passed, about 30.72 seconds. Output INDEPENDENT_STARSHAPE.json; raw matching log.
* binding_checks.py: exit 0; exact definition, coefficient, cost, grid and hash checks passed. Output BINDING_CHECKS.json; raw matching log.

The first starshape replay attempt stopped at input opening because the copied long absolute pathname reached the Windows 260-character boundary. Its source and real error log are preserved as starshape_failed_v0.py and STARSHAPE_PATH_FAILURE.log. The repair used byte-identical short names inputs/star.json and inputs/quad.json within this same review directory; the binding test confirms their hashes. No arithmetic was guessed, no failed result was promoted, and no environment change was made. The author sources were read but not mutated; all copied and generated artifacts are confined to this focus_review directory.

Reproduce by running the three scripts above with the installed interpreter from the generation workspace. Use the short input filenames already supplied for the reviewer-written script. CHECKSUMS.sha256 covers the complete review packet.

There is no unsupported carrying arrow inside the reviewed finite-family exclusion. The first open original physical arrow remains **a legal endpoint beyond the necessary width screen -> complete actual same-unit-plane Cauchy/far-field matching at a distinct admissible pair**, or a valid original-class obstruction beyond this screened family. The new exclusion closes A2's stated amplitude/rotation family only; the two width-crossing departures do not close that original arrow.
