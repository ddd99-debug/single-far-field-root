# Contribution-map correction: S(D) already has a first-order proof

Status: author-checked dependency correction under the current user's bounded final check. No new independent verification request. The exact submitted S/P, accepted A–E scope, actual returns and previous contribution narratives remain historical, unchanged evidence. This is not a mathematical rejection or a claim of original completion.

## Exact hypotheses and reused input

Retain the complete hypotheses of continuation_003/S.md. In particular B and C are nonempty smooth bounded obstacles with disjoint closures, their union has connected exterior G, Xi is any nonempty relatively open patch of the WHOLE C boundary, k>0 and d are fixed, and U=p+s is the actual field with p=exp(ik x dot d) of coefficient one, outgoing s, and zero total trace on every B/C component. Normals point from solid to fluid. No assumption that either obstacle or its boundary is connected is added.

Let V=C_c^infinity(Xi;R) and Y=L2(Gamma_B;C), regarded as a real Hilbert space. The actual smooth shape derivative w_rho satisfies

    (Delta+k^2)w_rho=0 in G,
    w_rho|Gamma_B=0,   w_rho|Gamma_C=-rho g,
    g=partial_nuC U,   w_rho outgoing,
    T rho=J1(rho)=partial_nuB w_rho.

The complete physical response, all components, and all interactions are retained. This shape-response problem and its smooth dependence are reused from the submitted proof, not claimed as new. The unprojected injectivity argument was explicitly present in adjoint_support/RESULT.md section 5, with the open-patch nonvanishing argument in section 3. That report is author research; the argument is checked in full below rather than promoted by its status.

## 1. Check of the old unprojected injectivity

If T rho=0 in Y, its smooth trace on B vanishes pointwise. The response has both zero value and zero normal derivative on any B boundary patch. Local extension by zero across that patch has no value-jump or normal-jump distribution. It is a distributional Helmholtz solution in a small full neighborhood, hence smooth and analytic there and zero on its solid-side open part. Unique continuation first makes w_rho zero on a fluid neighborhood and then on the connected actual G. This is a justified LOCAL Cauchy argument, not an assumed continuation through an entire obstacle or inaccessible fluid component.

It follows that rho g=0 on C. If rho were nonzero, its smoothness would make it nonzero on a nonempty open C patch, where g would vanish. The actual U also has zero Dirichlet trace there. The same local Cauchy argument, followed through connected G, would give U=0. This is impossible at infinity: U=exp(ik x dot d)+O(1/|x|), whereas the plane has modulus one. Therefore rho=0. T is a real-linear injective map on V.

This uses only smooth controls and smooth local traces; no rough-dual extension, division at zeros of g, or new regularity theorem is required. The nonempty B hypothesis supplies the Cauchy patch. Connectedness of G is essential to propagation to every controlled component and infinity.

## 2. Finite-dimensional projection cannot kill the entire first response

Let N be ANY finite-dimensional complex subspace of smooth functions on Gamma_B, as in S(C), with complex dimension n. Its underlying real dimension is 2n. Let Q be the orthogonal projection onto its complement.

Suppose QT rho=0 for every rho in V. Then the injective map T takes the infinite-dimensional real space V into N, a contradiction. Explicitly, choose 2n+1 linearly independent real smooth bumps in Xi (disjoint supports suffice). Their T-images are real-linearly independent by section 1, so cannot all belong to N. Thus

    for every nonempty Xi there exists rho in V with QT rho != 0.

No hypothetical pair is needed for this conclusion. It is an elementary consequence of the old physical injectivity, not a consequence requiring S(B)'s joint first/second annihilator theorem.

## 3. Actual consequence for the hypothetical pair in S(D)

Now impose precisely S(D)'s ADDITIONAL shell hypotheses: closure(A) compactly contained in B; Omega=B minus closure(A) connected and smooth; C remains separated; all specified original exteriors are connected. Fix the full Dirichlet eigenspace E at k^2 and its normal-trace space N(E). It is finite-dimensional; no multiplicity bound or simple-eigenvalue assumption is used. A and B are fixed while C moves, so N(E) and Q are fixed.

The old exact shell interface in P.md section 8 implies that equal complete far fields force QG(C)=0. Its necessity retains the actual shell field and every A/C trace; it does not delete an inner source. Select rho with a=QT rho != 0 by section 2. The actual normal graph C_t is realized for both signs of sufficiently small t by an ambient diffeomorphism fixing A, B and infinity. It preserves separation, original admissibility, all components and connected exteriors. Smooth physical dependence gives in Y

    QG(C_t)=t a+o(t)

at the hypothetical equal-data geometry. Consequently ||QG(C_t)|| >= |t| ||a||/2 for all sufficiently small t != 0. The necessity of the same shell interface at C_t rules out equal far fields there. Both comparisons use their actual same-unit-plane scattering fields.

Thus S(D) is correct, and its existence of a breaking direction can be proved at FIRST order already. The original proof's alternative in which every projected first derivative vanishes is unnecessary and cannot occur under these hypotheses. Keeping that alternative in a valid proof of the weaker stated conclusion does not make S(D) false.

## 4. Hostile scope checks

- Injectivity of T does NOT imply injectivity of QT. Some nonzero controls may still have T rho in N(E); the retained-shell continuation criterion in the support report is untouched.
- A nonzero projected response is not density, surjectivity, a bounded right inverse, or a decrease of an arbitrary positive residual. In particular it need not pair negatively with a given stationary residual.
- The finite-dimensionality and fixedness of N matter. No conclusion here covers an independently varied shell spectrum or an infinite-dimensional target space.
- The actual ambient perturbation exists locally; no connecting path from an arbitrary isolated pair or global continuation is inferred.
- This breaks nearby equality conditional on a pair. It neither excludes the original pair at t=0 nor proves full-class uniqueness. Nonempty separated common C and the shell hypotheses remain real restrictions.

These checks reveal no false arrow in the root's proposed dimension argument at the stipulated scope. They expose the contribution overstatement, not a mathematical rejection.

## 5. What remains stronger in the accepted results

**S(B):** EVERY nonzero real L2 dual annihilating ALL first responses on Xi is detected by SOME actual second response on Xi. Equivalently the joint real span of all first and second responses is dense in all Y. Finding one nonzero QT rho does not imply this universal dual statement. The complete second derivative and outgoing DtN interactions remain essential to that proof.

**S(C):** the projected joint span is dense in QY, and the closed real affine hull of the ACTUAL traces in every sufficiently small smooth graph neighborhood is all Y (and QY after projection). This is stronger than escape from one finite-dimensional space. It remains an affine-hull/jet statement, not density of the nonlinear attainable set, a two-sided quadratic control cone or attained matching.

**S(E):** for the actual fixed-Q objective J=one-half ||Q g_B||^2, a nonzero stationary residual has actual strict descent when, on a nonzero-g phase patch, q=i b conjugate(g), g=R exp(i theta), and db,dtheta are nonparallel or negatively parallel as precisely stated in S_E. A nonzero local minimum must satisfy db=lambda dtheta with lambda>=0 wherever dtheta!=0. The complete Hessian, including ||QJ1(rho)||^2 and every outgoing interaction, is retained. The dimension argument gives neither this signed descent nor this necessary phase-lock condition. E does not exclude global monotone phase-lock, prove zero attainment, or supply a uniform inverse/step.

No worldwide novelty claim is made for B–C or E. The correction is specifically that D's mere breaking-direction existence must not be attributed to the second-jet theorem.

## First remaining physical arrow

The unresolved P arrow is a controlled exact whole-wall match (or its exclusion) for the actual real physical shape map. The global outgoing monotone phase-locked residual-adjoint system with complete B/C data remains unclassified. None of the corrected dependency accounting closes the original uniqueness/counterpair alternative.
