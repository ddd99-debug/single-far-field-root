# A complete-wall limitation of a uniform amplitude-only quadratic remainder

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_WITH_EXACT_DEPENDENCIES. AUTHOR_RESEARCH, awaiting independent review. This is a control-norm obstruction for the SAME original unit plane, not obstacle uniqueness, not failure of real descent, and not a counterpair. The old DtN principal symbol and normal second derivative are reused tools. The precise consequence for a uniform L-infinity-only remainder is the scoped present statement; no priority claim is made.

## Definitions and exact dependency boundary

Fix the original k>0, d, and p=exp(ikx·d), coefficient one. Let D be any nonempty bounded smooth sound-soft obstacle with connected exterior, and Gamma its whole boundary. Use nu pointing out of material. Write q=partial_nu U for its actual physical total field, Lambda for the COMPLETE outgoing exterior Dirichlet-to-Neumann map, and F for its complete f=4pi FF1 boundary-to-far-field map. For real smooth h on Gamma, let D_h have wall x+h(x)nu(x), with the base normal fixed. The parameter h is sufficiently small in a fixed C^m norm, m≥2, so that this is an admissible embedded graph obtained by an ambient diffeomorphism. Put S(h)=f_(D_h) in L²(S²).

The direct-scattering facts (existence, smoothness, Rellich, continuation, C² dependence on each fixed smooth graph direction) and their proofs are in A1/PROOF.md §§2–3 and the read-complete C087 Appendix A. No uniform quantitative inverse follows from those existence facts.

The precise reused local symbol proof was read in full in phase061/continuation_003/adjoint_support/HOSTILE_SECOND_JET_CHECK.md §4 and phase062/continuation_002/SUBMITTED_PROOF_REQ2b.md §§1–3 (the complete dependency at lines784–848). The latter proves the principal symbol for the whole outgoing DtN by a layer PARAMETRIX, without a nonresonance assumption. Its proof is reproduced in the lemma below.

Primary context checked: Girouard–Karpukhin–Levitin–Polterovich, *The Dirichlet-to-Neumann map, the boundary Laplacian, and Hörmander's rediscovered manuscript*, Journal of Spectral Theory12(2022),195–225, DOI10.4171/JST/399, paper_id=GKLP2022-JST399, arXiv:2102.06594v3. The locally stored full primary text was read in §2.1 and §4.1. The precise contextual statement is: on the smooth boundary M of a bounded smooth Riemannian domain, for a real Helmholtz spectral parameter outside the interior Dirichlet spectrum, the interior outward DtN is a classical elliptic operator of order1 with principal symbol |xi|_M; §2.1 writes the Laplace map as sqrt(Delta_M) plus an order0 operator. theorem_id=unnumbered §4.1 symbol statement, with §2.1 formula. This interior theorem is NOT applied to the outgoing exterior. The exterior sign, arbitrary real k and absence of an interior nonresonance restriction are derived next. The primary source supplies no inverse-obstacle or control-attainability conclusion.

# Lemma 1: the whole outgoing DtN has principal symbol minus the metric norm

## statement

For the preceding fixed smooth D and any real k>0, Lambda is locally a classical pseudodifferential operator of order1 on Gamma with principal symbol −|xi|_Gamma. Contributions between disjoint wall charts and different components are smoothing.

## proof

Let Phi_k=e^(ik|x−y|)/(4pi|x−y|), S the single-layer trace, and K the principal-value double-layer trace with material-outward normal. Exterior Green representation and its exterior trace give

    w=D b−S Lambda b,  S Lambda=−I/2+K.                 (1)

In local geodesic surface coordinates, S has leading kernel1/(4pi|x−y|), whose two-dimensional Fourier transform is1/(2|xi|_Gamma). Smooth Taylor expansion of the surface and exp(ikr) gives successive homogeneous symbol terms of lower orders. The kernel of K has numerator nu_y·(x−y)=O(|x−y|²), so K is order−1. Off-diagonal chart and component kernels are smooth.

Construct a local elliptic parametrix P of S: begin with principal symbol2|xi|_Gamma, and recursively choose each lower symbol coefficient to cancel the next term in PS−I. At each degree the nonzero leading symbol of S determines that coefficient. Smooth cutoff summation of the homogeneous corrections gives PS=I+R with R smoothing. This construction is local at large |xi| and never inverts S as a global boundary operator; interior Dirichlet eigenvalues therefore cause no exception. The whole exterior Lambda maps each H^s to H^(s−1) by the combined-layer direct problem and smooth boundary regularity. Consequently R Lambda is smoothing. Applying P to (1),

    Lambda=P(−I/2+K)−R Lambda,

has order1 and principal symbol−|xi|_Gamma. This keeps every remote-wall and radiation contribution in lower or smooth terms. It is not a flat-halfspace replacement for the physical response. QED.

# Lemma 2: a compactly supported real oscillation has a linear-size second far-field response

## statement

There are a smooth coordinate chart, a real compactly supported nonzero bump chi in it, and real smooth controls h_n=chi cos(n s1), n=1,2,..., such that

    (1/n) D²S(0)[h_n,h_n] -> F(−lambda chi² q)
       in L²(S²),                                       (2)

where lambda=|d s1|_Gamma>0 on the support. The limit is nonzero. In particular the second response norms grow linearly in n while ||h_n||_infty is uniformly bounded.

## proof

The actual q cannot vanish on an open wall patch: together with U=0 this would give zero Cauchy data; zero extension and analytic continuation imply U=0 on the connected exterior, contradicting U=p+outgoing and the unit plane at infinity. Choose a patch on which q is nonzero and a nonzero chi compactly supported there. Shrink to a coordinate rectangle with coordinate s1 and lambda>0.

For the fixed normal graph path t h_n, differentiating the whole zero trace twice gives outgoing Euler fields

    v_n|Gamma=−h_n q,
    z_n|Gamma=2h_n Lambda(h_n q)+H h_n²q,  H=div_Gamma nu. (3)

Only the outgoing scattered part is differentiated; the Euler derivative of the prescribed incident plane is zero. Both derivatives are actual direct-problem derivatives, and Lambda in(3) is the whole physical exterior map.

The principal symbol in Lemma1 implies the concrete oscillatory estimate

    Lambda(chi q exp(±in s1))
      =−n lambda chi q exp(±in s1)+r_n^±,
    ||r_n^±||_L²(Gamma)≤C,                               (4)

where C is finite and independent of n for this one fixed amplitude and chart. To verify the estimate directly in the local symbol integral, conjugate by exp(±in s1), shifting xi to xi±n e1. In |xi|≤n/2 the order1 principal symbol differs from −n lambda by O(1+|xi|); the amplitude's Fourier transform is Schwartz, so its integral is uniformly bounded. In |xi|>n/2, the symbol is O(n+|xi|), and any prescribed inverse power of n is gained from that Schwartz tail. Order0 and lower symbols contribute a uniformly bounded term by the same split. The off-chart smoothing kernel applied to the supported oscillation is O(n^-N) for every N, by integration by parts in s1. This proves (4) globally in L², not merely a formal point symbol.

Taking the half-sum in(4) and substituting in(3),

    z_n|Gamma /n =−lambda chi²q
       −lambda chi²q cos(2n s1)+O_L²(1/n).               (5)

The curvature term contributes O_L²(1/n), because h_n is uniformly bounded. The error 2h_n r_n/n has the same bound. The far-field map F has a smooth kernel in the boundary point and observation angle: this follows either from the combined-layer solution or from the exact reciprocal representation f_b(theta)=integral b q^(-theta). Thus applying F to the supported cos(2n s1) term gives convergence to zero in each angular C^r norm by repeated integration by parts. Applying F to the L² error gives convergence to zero in L². Since D²S(0)[h_n,h_n]=F(z_n|Gamma), equation(2) follows.

The boundary datum −lambda chi²q is nonzero. If its outgoing far field were zero, Rellich plus connected-exterior continuation would make its outgoing solution identically zero, contradicting its nonzero whole boundary trace. Thus the limit in(2) is nonzero. QED.

# Theorem: no uniform amplitude-only quadratic remainder on the complete real smooth wall-control space

## statement

For every nonempty admissible smooth D at the original fixed k,d and coefficient-one plane, and every fixed integer m≥2, there do not exist K<infinity and epsilon>0 such that

    ||S(h)−S(0)−DS(0)h||_L²(S²) ≤ K ||h||_infty²       (6)

for every real smooth h with ||h||_C^m<epsilon and an admissible normal-graph obstacle D_h. The failure already occurs in arbitrarily small controls supported in one fixed wall patch. Holding the other member of any distinct admissible pair fixed gives the same failure for the full residual R=f1−f2, while preserving distinctness for sufficiently small graph amplitudes.

More generally (6) cannot hold with the spectral surface H^s norm squared in place of ||h||_infty² for any 0≤s<1/2, even when its quantification is restricted to a fixed C^m neighborhood. This theorem makes no assertion at s≥1/2, gives no lower bound for the residual itself, and does not rule out uniform remainders in a stronger control norm or on a fixed finite-dimensional family.

## proof

Assume(6). Use the controls h_n from Lemma2. For each FIXED n, the real graphs t h_n are admissible and lie in the asserted C^m neighborhood for all sufficiently small |t|. Smooth direct dependence gives, in L²,

    S(t h_n)=S(0)+t DS(0)h_n+(t²/2)D²S(0)[h_n,h_n]+o(t²).

Apply(6), divide by t² and let t->0 for this fixed n. It follows that

    (1/2)||D²S(0)[h_n,h_n]||≤K||h_n||_infty²
      ≤K||chi||_infty².                                (7)

Lemma2 makes the left side grow linearly with n, a contradiction. The order of limits is first t->0 for each n, then n->infinity; no uniform shape radius in n is assumed. Hence a fixed C^m safety neighborhood does not rescue(6). All deformations used in this argument are individually finite smooth physical obstacles, and no oscillatory limiting obstacle is asserted.

For H^s, fixed-chart Fourier shifting gives ||chi cos(n s1)||_H^s≤C_s n^s. The same inequality then bounds the second response by2K C_s² n^(2s), contradicting its linear growth whenever2s<1. Finally the pair residual with the second obstacle fixed has identical first and second derivatives (up to the harmless subtraction of its constant far field). If the initial pair is distinct, compactness of their closures and their positive Hausdorff distance ensure sufficiently small normal graphs retain distinctness. QED.

## Scope and first remaining arrow

This result explains why the all-control linear L-infinity budget witness cannot receive a quadratic nonlinear correction with the SAME norm by assertion alone. It does not obstruct the selected degree8 Bernstein step, whose norms are equivalent in its finite-dimensional parameter space. It also does not prove that the stronger-norm remainder needed by the attachment is impossible; obtaining a useful quantified one there remains the first open arrow. The theorem reuses old principal-symbol machinery and does not repeat the old projected-normal stationary-Hessian conclusion as if it were new.

## Reproducibility and hostile checks

This analytic result does not depend on `HIGH_FREQUENCY_TEST.json`. That file is a diagnostic on the exact current nonspherical candidate; degree48 is rejected for inaccurate second-source holdout. The analytic proof handles q zeros by choosing one nonzero patch, keeps all background feedback through Lambda, retains the curvature term before estimating it, and uses the full far field after smoothing instead of a finite-mode equality. At zero h the remainder is zero; at a diagonal pair moving only one side still gives the same local norm obstruction, while a common gauge motion is a different direction. No unconstrained complex wall load is supplied as a shape direction: every h_n is explicitly real.
