# C091 selected theorem: actual near-diagonal loss of two-wall residual efficiency

Complete scoped theorem submitted for independent verification. Original full inverse-obstacle alternative remains UNRESOLVED.

Fix the original k>0 and d in S² and the coefficient-one plane p(x)=exp(ikx·d). Normalize every scattered far field by exp(ikr)f(θ)/(4πr). Put a=1/k, D0=B_a(0), Γ0=∂D0, and fix ANY τ>0. Both reference walls below are copies of Γ0. Pτ=diag(exp(τΔΓ0),exp(τΔΓ0)), with Δ nonpositive.

There exist real-analytic nonzero normal graphs g_n over Γ0, n≥3, with g_n→0 in C^m for EVERY finite m, such that D_n and D0 are actual distinct admissible obstacles. All D_n lie in one fixed C^{6,1/2} safety neighborhood of D0, with uniformly bounded support, positive uniform reach, fixed one-component spherical topology, a uniform interior ball, connected exteriors, and uniformly bounded full outgoing solution operators.

For their actual same-unit-plane far fields set R_n=f_Dn-f_D0 and r_n=||R_n||₂. Then r_n>0 and r_n→0. Define exactly
I_n(x)=∫S² exp(-ikθ·x) conjugate(R_n(θ))dθ,
and let Z_{j,n} be the actual sound-soft total field for I_n on each OWN complete obstacle, with Z_{j,n}-I_n outgoing. Let q_{j,n} and ζ_{j,n} be the material-outward normal derivatives of the original unit-plane field and Z_{j,n}, respectively. On the fixed references let
b_n=(-Jsurf,n a_n^geom [Re(q_1,n ζ_1,n)∘X_n], +Re(q_2,n ζ_2,n)),
where X_n(x)=x+g_n(x)ν0(x) and a_n^geom=ν0·(ν_Dn∘X_n). (The symbol a_n^geom is unrelated to the derivative norm α_n used in the proof.)

Every b_n is NONZERO. Thus these pairs satisfy, rather than refute, the qualitative nonstationarity conclusion in P. Nevertheless there is one finite constant C depending only on the fixed k,d,sphere neighborhood, independent of n, such that

0 < ||Pτ^{1/2}b_n||₂²/r_n² ≤ C exp[-τ n(n+1)/a²]/[(2n-1)!!]²,             (1)

and also

0 < ||b_n||₂/r_n ≤ C/[(2n-1)!!].                                    (2)

In particular the actual normalized gradient degenerates even before heat smoothing. If v is ANY real whole-reference pair of L² controls and DE_n[v]≤-c r_n² for c>0, then
||v||₂/r_n ≥ c (2n-1)!!/C.                                        (3)
Here DE on L² controls is the unique bounded linear extension of the smooth real shape derivative established in proof §1; it does not assert that arbitrary L² graphs define admissible obstacles. The estimate concerns the infinitesimal objective and actual complete two-sided derivative; it is not a finite-step lower bound and does not forbid finite smooth corrections.

For each n, if A_{j,n} denotes the normalized scattered far field of Z_{j,n}-I_n, the exact residual self-consistency identity is retained:
A_{1,n}(-d)-A_{2,n}(-d)=r_n².

No finite angular truncation, free adjoint, standing-wave incidence, numerical scattering, optimizer, component degeneration, or geometric chart rescaling is used. Each nonlinear physical residual contains all modes.

## Scope and terminal effect

This disproves a uniform positive ητ lower bound on every unequal pair in a full punctured neighborhood of the diagonal, even with strong uniform geometric and forward safety. The sequence has Hausdorff separation tending to zero and r_n→0. It does NOT disprove a lower bound on an explicitly protected non-diagonal region; does NOT construct a nonzero stationary pair; and does NOT refute P. It gives no same-far-field distinct pair, no original full uniqueness theorem, and no terminal reachability mechanism. The original problem remains UNRESOLVED.

## Dependencies and review boundary

The full physical graph safety, exact reciprocal kernel, shape derivative, operator continuity and uniform second derivative are used at the exact scopes proved in input/C090/phase084/SUBMITTED_PROOF_REQ1.md §§1–8 (with the corresponding complete statement and actual resp1 read). All new spherical-mode, nonlinear realization, nonstationarity, quantitative gradient and self-consistency arguments are supplied in PROOF.md. C067/C068 phase-lock, projected shell objective and small-component degeneration are deduplication material, not bearing premises. No unavailable external theorem is imported; native theorem-search and web results are archived in SEARCH_RAW.json and not used as black boxes.

The first still-unproved physical arrow for the original construction route is a quantitative actual residual correction on a region with preserved nonzero geometric distinctness and summable high-regularity cost. The current near-diagonal family cannot supply or contradict that arrow.

