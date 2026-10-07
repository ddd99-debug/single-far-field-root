# Lead005 — prolate full-source realization and the actual remaining freedom

AUTHOR_RESEARCH. This independently checks A004's new construction test, using the complete old C097 proof rather than its label. It does not adopt a new matched-pair theorem.

## Complete-source check

I read the full prior proof in inputs/c107/corpus_text/d8f1be2585dbfb473eaaccebdb572f655985c3f3.txt. It derives the actual prolate angular operator, both regular endpoints, complete basis, fixed-plane projections I_n, outgoing H_n and the nonzero conserved flux. Its complete confocal exclusion is OLD; it is not transferred to nonconfocal walls.

In A004, the regular radial solution P_n(1)=1 gives I_n(xi)=I_n(1)P_n(xi). For every fixed large real X and sufficiently high n, its positive Volterra kernel dominates a Legendre solution of degree floor(n/2) on [1,X]. Since |I_n(X)|<=sqrt(2), while P_n(a) grows at most exponentially at the fixed first wall, choosing X before n gives faster-than-any-fixed-exponential decay of I_n(a). This does not assert one X works uniformly across arbitrary geometries.

The Wronskian at xi=1 and a gives 2B_n=(a^2-1)(P_n H_n'-P_n'H_n), with B_n the outgoing logarithmic coefficient. The complete fixed-geometry physical DtN maps H1/2 to H-1/2; the actual spheroidal metric multiplier is smooth and invertible. The angular eigenfunction Sobolev bounds consequently give |H_n'(a)/H_n(a)|<=C(1+n), without an interior-nonresonance assumption. Thus B_n/H_n(a) grows at most exponentially and d_n=B_n I_n(a)/H_n(a) is square summable with every polynomial weight.

The line-density normalization also checks: integral h(t)exp(i|x-te3|)/|x-te3|dt has leading -2h(z)log rho. Since log rho=(1/2)log(xi-1)+O(1) away from focal endpoints, its projected logarithmic coefficient is -d_n. Equivalently the complete thin-confocal-tube flux is -4pi f d_n, exactly the distributional line source -4pi h delta_axis tested against S_n. The outgoing projected field is therefore -(d_n/B_n)H_n, giving -I_n(a) on the entire first wall. Completeness and smooth density convergence identify the actual one-spheroid scattered field. Neither physical q nor shell coefficients were freely assigned.

The general forward mapping, compact angular spectral theorem and layer/source distribution facts remain standard analytic dependencies. This is lead reconstruction of author mathematics, not nonauthor review, a verification-service result or a novelty claim.

## Why this does not yet create a second-wall control

For any fixed A, the source-to-wall map K_A is injective: a zero trace gives zero outgoing exterior, hence zero farfield H(s) on [-1,1], hence by entire Fourier uniqueness h=0. Once a whole inner wall is fixed and exactly realized, there is no residual line-density freedom preserving that complete zero wall. In A004 the single density is determined by the actual fixed plane response. A separately chosen density for a second wall would change the field and is not a pair.

The physical remaining problem is thus whether this SAME prolate response has another complete real radial zero wall. The old proof excludes confocal choices; variable xi=b(eta) mixes every separated degree and is not covered by that projection argument. High-degree positivity at fixed xi cannot be evaluated as orthogonality on a varying wall. Nor does a real analytic common zero surface follow from isolated zeros or finite cap realness.

This test did improve the construction diagnosis: the continuum source ansatz can genuinely realize a complete finite nonspherical wall, so failure is not already at one-wall representability. Its present gap is a second complete wall for the same actual response, or a justified joint variation of both walls and source. No estimate closing that gap has been obtained here. A004's optional enclosing-sphere margin is a>sqrt(2); the core representation needs only a>1 and actual segment clearance. No unproved source extension through material is used.
