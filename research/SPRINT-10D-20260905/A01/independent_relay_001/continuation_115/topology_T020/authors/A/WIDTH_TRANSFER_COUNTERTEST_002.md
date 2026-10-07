# A002: exact physical countertest of a collar-to-strong-norm transfer

This tests an attempted estimate, not CB/SC and not the special predictor's existence. It uses the local construct-counterexamples skill. The actual direct source is not replaced in A001; spheres and harmonic data below test only the general forward-operator bound one would need to use the L2-density collar argument unchanged.

## Claim tested

Attempt: the separated-fluid collar and an L2 bound for the actual combined-field density supply the strong A_H^(1/4) remainder norm required by the old real reduction, merely because they supply some positive angular width.

This implication is false without an additional analytic input estimate. Two exact checks locate the failure.

## Complete nested-sphere operator check

Let A be the radius-a ball and B the radius-b ball, 0<a<b, with the common centered outward meridian Phi(w)=bw and Q=a/b. These satisfy 0<Q<1, outward nesting, both regular poles, positive gap, complete connected boundaries and complete connected exteriors. All normals are material-outward. The genuine outgoing Dirichlet-to-trace map is

    E_a,b Y_l0 = H_l(b)/H_l(a) Y_l0.

No physical harmonic cutoff is taken. From the exact radial series in C095 analytic_foundations, an:radial-asymptotics, at fixed positive a,b,

    H_l(b)/H_l(a) = (a/b)^(l+1) (1+O(1/l)).

Here the asymptotic is used only for an exact unboundedness conclusion; the series proof supplies a finite l0 beyond which the ratio of the left side to (a/b)^(l+1) has modulus between 1/2 and 2. Thus unit L2 data Y_l0 have output norm at least

    (a/(2b)) exp((H-log(b/a))l)(l+1)^(1/4), l>=l0.

The norm diverges if H>=log(b/a). In particular E_a,b is not bounded L2(S2)->A_H^(1/4) at the old inverse width H=log(1/Q)+sigma, sigma>0. This is a real complete exterior PDE counterexample to the proposed operator inference. It is not a counterexample with the actual fixed finite incidence, and it is not a claim that E:A_sigma^q->A_H^q fails.

## Exact complex-kernel check

For the same spheres choose the inner point y=a e3 and outer complex point x=b(i sinh h,0,cosh h), which is the analytic continuation of the meridian through theta=i h. Then

    (x-y).(x-y)=b^2+a^2-2ab cosh h.

At h=log(b/a) this equals zero exactly. The outgoing kernel exp(i sqrt(z))/(4 pi sqrt(z)) has a nonremovable singularity at z=0. Therefore the common nonzero complex-distance condition used to estimate the real-surface layer kernel by its supremum cannot hold on a full angular ellipse of width >=log(b/a). This obstruction occurs for the actual spherical geometry, not from a loose sufficient inequality 2D epsilon+epsilon^2<gap^2/2.

Cancellation after integrating a particular analytic density can continue a particular field farther. The countertest denies only the proposed sup-kernel/L2-density proof at that width. It does not deny that analytic continuation of the actual source can provide the missing estimate.

## Concrete repair attempted

C095 an:source does use that additional analyticity: for rho holomorphic near E_L, sufficiently close to a sphere in the required rotated C2 norms, an entire axisymmetric input q, 0<eta<L and A>a, it proves

    |c_l| <= C M(l+1)^4 (A exp(-eta))^l/(2l+1)!!,
    M=sup_{|z|<=2A exp(eta)} |q(z)|.

Its proof was read: rotate the actual radial graph through complex angles, retain the full combined-field inverse and actual normal/area, use covariance of the outgoing coefficient vector, and gain exp(-eta l) by the addition theorem. It is a source-specific full-tail argument, not L2-to-strong-norm upgrading. The current predictor has entire inputs in span_C{m,h,p}; source bounds themselves can be paid exactly. What remains is the rotated current-geometry C2/inverse margin on a parameter neighborhood wide enough to contain the proposed finite predictor, plus the outer chart continuation and useful constants. The old local lemma does not put the unknown finite predictor segment in that neighborhood by naming it.

## Scope and reproduction

Reproduce by substituting the two points into the squared distance, and by applying the exact radial asymptotics to one normalized harmonic at a time. No computation, search, scan, or model request was needed. C095 source path: inputs/c108/C095/manuscript/appendices/analytic_foundations.tex, lines 10-39 and 147-207 (see final source hashes). C111 COLLAR_LEMMA.md was read completely. Its small positive-width conclusion remains valid; this record does not contradict it. No state increment or new protected interval is established.
