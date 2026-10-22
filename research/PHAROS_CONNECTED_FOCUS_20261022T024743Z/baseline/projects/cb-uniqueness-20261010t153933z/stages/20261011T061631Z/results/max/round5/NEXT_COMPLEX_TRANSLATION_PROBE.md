# A concrete next question: integrated imaginary translation

Status: UNVERIFIED AUTHOR REDUCTION AND RECOMMENDATION. This is a different analytic probe of the remaining cosine transfer, not an asserted estimate or a new uniqueness bridge. No work beyond this controlled round is automatically authorized.

The completed round has determined that finite dimensionality, the real form, radiation positivity, and exact conjugation cannot by themselves produce the detector separator. The two-dimensional algebraic test even retains a positive definite Gramian and the prescribed unit plane. A next proof attempt must therefore use additional information from the actual walls.

## A resummation with one explicit object to estimate

Retain the original complete E and its matrices from INITIAL_MATRIX_DERIVATION.md. For this paragraph restrict the matrix entries to a real basis of the real entire-admissible space A. This is a restriction of the complete matrices to a source-containing subspace, not removal of a resonant kernel. On A the fields R_j and P_j extend to entire Helmholtz fields.

An entire real-space Helmholtz field extends holomorphically to C³. One justification is the harmonic lift h(x)exp(kt) on R⁴: on a ball of any radius R, the harmonic Poisson formula extends holomorphically to a complex ball of radius R/4, since the Poisson denominator there is bounded away from zero. The extensions agree on real neighborhoods and hence agree holomorphically. Letting R increase supplies an entire extension; restriction to the last coordinate zero gives the claim. Thus arbitrary imaginary translations below are defined, with no growth bound thereby implied.

For a real parameter τ≥0 define the Poisson average of the detector matrices,

    𝓧(τ)=exp(-τ) Σ_(N≥0) τ^N X_N^+/N!,
    𝓒(τ)=exp(-τ) Σ_(N≥0) τ^N C_N^+/N!,
    𝓖(τ)=exp(-τ) Σ_(N≥0) τ^N G_N^+/N!,
    𝓐(τ)=𝓒(τ)-𝓖(τ),    𝓛(τ)=-𝓐(τ).

These sums converge entrywise on this subspace: the entire translation series converges normally on each translated compact original wall. Commutation of the scalar term and the directional derivative gives the exact summed operator

    exp(-τ) Σ τ^N T_N^+/N!
      =exp(-τ/2) exp[-iτ∂_d/(2k)].

Hence

    𝓧_ij(τ)=exp(-τ/2)∫_(Γ_-)q_i^-(x)
                              P_j(x-iτd/(2k))dS_x,
    𝓨_ij(τ)=exp(-τ/2)∫_(Γ_-)q_i^-(x)
                              R_j(x-iτd/(2k))dS_x,
    𝓐(τ)=[𝓨(τ)-𝓨(τ)^*]/(2i),                         (24)
    𝓖_ij(τ)=c_k∫_(S²)exp[-τ(1-d·ω)/2]
                              conjugate(Q_i(ω))Q_j(ω)dω.

This is an integrated complex-translation overlap of the actual two-wall eigentraces. In particular all finite directional derivatives have disappeared from the new object.

The known term has the explicit estimate, for τ>0,

    |𝓖_ij(τ)|≤4πc_k ||Q_i||_∞||Q_j||_∞(1-exp(-τ))/τ.  (25)

This follows by integrating the angular exponential in s=(1+d·ω)/2. The unknown is exactly the skew-Hermitian part in (24), not the absolute value of an unintegrated layer kernel.

## Precise proposed next question

For every original strict CB nesting, every complete-shell vector v in E_ent satisfying CPP at the prescribed d, does its ACTUAL integrated overlap satisfy

    𝓐_v(τ)→0 as τ→+∞,                                 (OPEN)

or does some τ>0 satisfy

    𝓐_v(τ)<(D_L/4)(1-exp(-τ)),  D_L=L_v(1-d·ω)>0?      (OPEN)

Either would suffice: verified fact 4438cebb4584682f, or its displayed elementary detector consequence, gives L_v(P_N)≤-D_L/2 for N≥1. Averaging these already finite-order inequalities gives

    𝓛_v(τ)≤-(D_L/2)(1-exp(-τ)),
    𝓐_v(τ)≥ (D_L/2)(1-exp(-τ)).                        (26)

The needed producer must exploit connected actual walls and compatible eigentraces to establish an estimate contrary to (26), not import it from entire extension. This is a sharply specified open continuation estimate for (24), suitable for checking against actual layer continuation or other source-control mechanisms.

Its first obstacle is explicit. Entire admissibility gives convergence on each finite complex compact but no estimate uniform as Im x travels to infinity. On a matched plane vector, exp(-τ/2)p_d(x-iτd/(2k))=p_d(x), so the overlap retains its endpoint exponential contribution; (13) in the source audit gives 𝓒_v(τ)=M. The algebraic test in ALGEBRAIC_DEFECT_TEST.md retains exactly this term. Thus neither analyticity nor finite-dimensional norm equivalence supplies (OPEN). A proof would need a genuinely additional estimate on the actual wall pairing or an argument excluding that endpoint contribution.

This recommendation avoids repeating a Hankel absolute estimate and does not assume K(q)∈I. It is an analytic next object, not evidence that (OPEN) is true. If main instead selects a global source-control route, (24) states the exact overlap that such control would have to constrain. General N, X, CB and SC remain open.
