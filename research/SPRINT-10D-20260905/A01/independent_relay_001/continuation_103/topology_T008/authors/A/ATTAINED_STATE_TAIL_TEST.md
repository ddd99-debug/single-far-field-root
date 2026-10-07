# Actual attained-state test: uniform first displacement and unavoidable tail

AUTHOR_RESEARCH. Classification: OLD_LOCAL_COROLLARY. This is a source-specific restriction on the ACTUAL selected zero-control set. It requires no C1/C2 regularity of the infinite selected section and no regular choice of lambda. It is not a new t interval or a terminal bridge.

## Statement and hypotheses

Use all exact C095 premises in BASELINE_DOMAIN.md, with its fixed v=1/10 and complete all-axisymmetric-mode inverse. Fix a positive angular width sigma strictly below the retained inner width, with a fixed margin sufficient for radial-chart conversion and two derivatives of that conversion. Let Z_t^sel be the centered selected ZERO-CONTROL set of EXACT_ZERO_CONTROL_SET.md.

Let h_lambda be the unique complete seed high-row inner normal solution for the actual affine input p-q0(lambda). This means all rows n+3, n>=0, with the original D_n(u), not a finite block. Define

    h_lambda^c=h_lambda-(h_lambda)_1 P1.

For each actual state of Z_t^sel, using its own lambda, its centered inner radial graph rho_A^c satisfies

    ||rho_A^c-t h_lambda^c||_(sigma,1/4) <= K_sigma t^2,       (A1)
    z=t (h_lambda)_1+O(t^2),                                 (A2)

uniformly over the complete selected zero set for sufficiently small t>0. The analogous first-order common-map/modulus and outer-graph expansions hold with the full first-step augmented velocities; at an accumulation parameter compatible with the zero set their first-order controls vanish.

For every FIXED integer N>=1 there are m_(N,sigma)>0 and t_(N,sigma)>0 such that

    ||P_(>N) rho_A^c||_(sigma,1/4) >= (m_(N,sigma)/2)t
       for 0<t<t_(N,sigma),                              (A3)

at every state of Z_t^sel. This is the exact distance to the finite inner harmonic subspace in the stated Hilbert norm. There is also the old upper bound ||rho_A^c||<=C_sigma t. Neither m_N nor t_N is uniform in N. No numerical value is asserted.

## Dependencies

The complete C095 an:matrix, an:complete-tail, an:linfty-inverse, an:hilbert-inverse, an:controls, an:conformal-correction, an:trial radial-chart conversion, an:iteration and an:loop-proof are used with the directed finite input and all infinite tail bounds. The corrected normal estimates and actual outgoing field are part of that chain.

The infinite phase-tail argument below is reconstructed from the all-degree radial series, and agrees with C101 PROOF.md lemma O2. Its exact local finite-inner exclusion theorem is not used as a black box. C102 A's sharp factorial first-velocity asymptotic is not needed.

## Proof of the uniform geometric expansion

At the initial ROUND geometry with g=q0+t(p-q0), the actual phase-normalized outer residual is exactly t exp(-i chi)f, where

    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)], E_l=H_l(b)/H_l(a).

Every angular degree is retained. For this ONE finite real step the complete forward solver, actual normal multipliers and deformed projected inverse have the old O(t) perturbation bounds on a fixed spare width. Applying the resolvent identity gives

    h_a^(step0)=t h_lambda+O(t^2),
    d^(step0)=t C(u)(cos chi,sin chi)^T+O(t^2),

uniformly on the compact parameter cylinder. The seed Q_j scalar forcing is exactly P_j, so the first control columns have zero high rows; h_lambda is indeed the high-row solution for p-q0 alone. The first outer normal is recovered from the COMPLETE expression including d_j F_j. There is no omitted low compatibility in this augmented first step.

The complete Laurent realization is a bounded linear operation at the seed on a fixed smaller annulus. Its actual nonlinear dependence has a fixed-margin Taylor estimate. Thus its first common map increment and modulus increment equal t times the complete seed realization plus O(t^2). Passing from a nearby meridian curve to its radial graph is analytic on the same smaller compact annulus by the explicit inverse construction in an:trial, including both poles. Its derivative at the sphere is the real normal displacement h_lambda. Therefore the first updated inner radial graph is t h_lambda+O(t^2).

The old actual quadratic update gives e1<=C t^2. Applying the SAME complete real induction from stage one gives

    sum_(n>=1)||Delta Phi_n||_(12,Hinf)<=C' e1<=C''t^2,
    sum_(n>=1)(|Delta Q_n|+|d_n|)<=C''t^2.

The constants here use the already fixed first margin; no parameter differentiation of the limit is involved. The limiting raw inner graph therefore obeys rho_A_raw=t h_lambda+O(t^2) in the stated fixed smaller norm. This argument works for each parameter point and is uniform; it never differentiates a selected lambda(t).

For a sphere of radius a, the actual axial barycenter derivative on a radial/normal velocity h is

    |B_a|^-1 integral_(boundary B_a) x3 h dS=(h)_1

in the P_l convention: x3=a mu and integral mu P1 dOmega=4pi/3. The exact barycenter functional is analytic in a small radial graph, so z=t(h_lambda)_1+O(t^2). Translating the ACTUAL radial graph by -z e3 has derivative -z P1 and a quadratic remainder on the fixed smaller norm. This proves (A1)-(A2). It also preserves the source as q_z, with first source change

    p-q0+(h_lambda)_1 (partial_3-i)q0.

This is the cost of genuine centering. It is not an independently assigned incident column.

At a zero-control state, c_sec=0 and the old uniform expansion imply C(u)(cos chi,sin chi)=O(t). Any accumulation parameter as t tends to zero is compatible. The above expansions do not require a rate of parameter convergence or a simple compatibility root.

## The seed high-row solution cannot have finite support

For completeness write the true phase forcing as

    r_lambda=gamma^-1 Im[(alpha+beta bar(zeta)P3) exp(-i chi) f].

The seed operator A has the complete finite bandwidth supplied by one or two multiplications by P3, with diagonal radial operators; hence A maps finite angular sequences to finite angular sequences. For l large, the exact radial series give

    f_l=i^l b^l/(2l-1)!! [1+O(1/l)],
    E_l j_l(a)/j_l(b)=O((a/b)^(2l+1)).

Set a_l=b^l/(2l-1)!!. Multiplication by P3 at output l has shifts l-3,l-1,l+1,l+3, with the l-3 coefficient d_l tending to 5/16. The ratios a_l/a_(l-3)=O(l^-3) and a_(l-1)/a_(l-3)=O(l^-2) show

    (r_lambda)_l=gamma^-1 d_l a_(l-3)
       Im[beta bar(zeta)exp(-i chi)i^(l-3)]+o(a_(l-3)).       (A4)

The nonzero complex coefficient beta bar(zeta)exp(-i chi) has a nonzero imaginary projection in at least one residue class modulo four. Therefore r_lambda has infinitely many nonzero coefficients for EVERY lambda in the compact cylinder. This is an exact infinite-tail argument, not a sampled harmonic or fitted residual.

If h_lambda had finite support, A h_lambda would have finite support. Since all rows l>=3 of A h_lambda=r_lambda hold exactly, (A4) contradicts it. Low controls P1,P2 cannot change this contradiction. Subtracting the translation mode P1 leaves the high tail intact.

## Compactness gives a uniform attained-state lower bound

The complete Hilbert inverse depends continuously on u; the genuine forcing depends continuously on (u,chi) in the relevant output norm. Therefore lambda -> h_lambda is continuous in A_sigma^(1/4). For fixed N>=1 the continuous positive function

    lambda -> ||P_(>N)h_lambda^c||_(sigma,1/4)

has a positive minimum m_(N,sigma) on the compact cylinder. Its positivity uses the preceding all-degree proof, not a claim that one common single coefficient is always nonzero.

Apply the bounded projection P_(>N) to (A1). The reverse triangle inequality gives

    ||P_(>N)rho_A^c|| >= t m_(N,sigma)-K_sigma t^2.

Choosing t<min(t_old,m_N/(2K_sigma)) proves (A3). These are actual centered materials from the zero-control set. No graph outside that set has been postulated as a solution.

## Scope, failed continuation inference, and first open arrow

This settles a concrete starting-domain issue: the attained states have a uniform source-forced infinite first displacement and cannot be treated as finite-mode or merely translated round states. It refines an old LOCAL statement; it does not extend C101 uniformly in N, rule out finite-parameter families with complete tails, or give a new t interval.

The bound is a SECANT/state estimate. It does not bound the length of an arbitrarily oscillating selection, produce a derivative with respect to t, bound the finite-core inverse, or prove a fold crossing. In particular the complete operator on a moved state is no longer the seed finite-band matrix used in (A4). Applying (A4) at a new geometry without recomputing its actual source, normals, transfer and feedback would be invalid.

First open arrow for this attack: convert these actual starting-state tail estimates into a source-specific full tail/core estimate on a genuinely continuing attained state set, with a cumulative positive width and geometry budget. No such extension has been established here.

## Reproduction

Reconstruct the first real correction and later quadratic sums from the cited complete C095 proofs. Check (A4) from the exact Bessel series and the four P3 shifts. Check the center derivative by integrating mu P1. No numerical experiment, cutoff solve, external theorem or new verification call is needed.
