# D2 selected physical obstruction statement

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE_NEW_CONTEXT. AUTHOR_RESEARCH; no independent verifier submission has been made by this child. The original fixed-incidence obstacle problem remains UNRESOLVED.

Fix the **original** k>0 and d in S². Let D={|x|<3/k} and B={|x|<12/(5k)}. D is one actual admissible sound-soft obstacle; B is a strictly interior mathematical probe, not another scattering obstacle in a matched pair. Let p_d(x)=exp(ik x·d), with coefficient exactly one, and let U_D=p_d+u_D^s be its actual Dirichlet response on G_D=R³\closure(D), with only u_D^s outgoing. Set the common far-field normalization

    u_D^s(rθ)=exp(ikr) f_D(θ,d)/(4πr)+O(r^-2).

Define F_D on angular L² densities by its physical far-field kernel f_D and define H_B^0g(x)=∫_(S²)exp(ikx·ω)g(ω)dω, x∈∂B, as an L²(∂B)-valued trace operator. Put

    T = Re F_D + k (H_B^0)* H_B^0.

Then:

1. T is nonpositive outside a finite-dimensional subspace of L²(S²). This is a strictly interior, L²-probe variant of the physical monotonicity factorization of Albicker–Griesmaier (2020), proved below with its precise modification.
2. T has a smooth kernel and its diagonal quadratic at the original incident distribution δ_d satisfies

    <Tδ_d,δ_d> = Re f_D(d,d)+k∫_(∂B)|p_d|²
                = (4π/k) q,

    13852697115051319/10^16 <= q <= 13852697115051320/10^16.

In particular it is strictly positive. The bounds use rational arithmetic and a proved estimate for the complete infinite partial-wave tail.
3. Consequently, no smooth finite-dimensional exceptional space V for which <Tg,g><=0 on V⊥ can be annihilated by δ_d. In particular, removing such an exception necessarily changes the incident angular distribution. This last claim concerns smooth V; the physical spectral choice is smooth since nonzero eigenfunctions of a smooth-kernel operator are smooth.

These assertions refute the step “discard the finite-dimensional exception and apply physical monotonicity directly to the original plane wave.” They do **not** supply a matched obstacle pair, do not prove original uniqueness, and do not refute a stronger relation that uses the joint same-data hypothesis of an actual pair. The ball is an actual unmatched physical geometry, not an auxiliary angular-operator model.
