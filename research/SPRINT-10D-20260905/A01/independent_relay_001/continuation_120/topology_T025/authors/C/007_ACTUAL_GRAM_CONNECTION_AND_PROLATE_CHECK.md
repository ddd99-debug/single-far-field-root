# C007 — exact A003 Gram cost, an actual bounded subsystem, and the researched boundary

AUTHOR_RESEARCH. Written after the lead requested an ACTUAL connection to A's Gram data and a check of its global construction, rather than another generic criterion. FULL current exposure: A004; FULL predecessor proof and statement at blobs d8f1be2585dbfb473eaaccebdb572f655985c3f3 and 100ef7f05d20d71c9e32342dba13141531f5f0e6. No independent-review claim.

## 1. Exact norm increments of A003's density, not a condition-number slogan

Use A003's ACTUAL kernels on [-1,1]: derivatives at c1=2,c2=4,c3=-5/2,c4=-5 of the correct north/south outgoing axis kernels, together with K_v,∂ρK_v,∂zK_v at (ρ,z)=(3,0). Let v_j=conj(K_j) in source L², with inner product linear in its first argument. Let V_m=span{v_1,...,v_m}; A003's independence proof makes every finite Gram matrix nonsingular. Its h_m=Σ(G_m^(-1)b_m)_j v_j is precisely the MINIMUM source-L² norm among all densities satisfying the first m exact complex equations. Any other solution differs by a vector orthogonal to V_m.

For a coherent ordered list (old right-hand sides not changed when a new row is added), define

    z_(m+1)=v_(m+1)-Π_(V_m)v_(m+1),
    s_(m+1)=||z_(m+1)||²>0,
    δ_(m+1)=b_(m+1)-∫K_(m+1)h_m.

Then DIRECT orthogonal decomposition gives

    h_(m+1)=h_m + δ_(m+1) z_(m+1)/s_(m+1),
    ||h_(m+1)||²=||h_m||²+|δ_(m+1)|²/s_(m+1).       (7.1)

To check the coefficient, all old functionals annihilate z_(m+1), while ∫K_(m+1)z_(m+1)=s_(m+1). Orthogonality to h_m gives the norm identity. Thus A003's exact b_N*G_N^(-1)b_N is the sum of THESE source/data-dependent positive increments. For a block of new cap rows the identical statement is the corresponding positive Schur-complement quadratic form.

If the cap jets, η_j and chosen odd derivatives are a coherent infinite list, bounded Gram norms are equivalent to an L² density meeting ALL these linear equations. Indeed the increments are orthogonal: for later indices z_l is orthogonal to the whole earlier V_m. A bounded sum makes h_m Cauchy in L² and its limit meets each fixed bounded source functional. Conversely any such density is a feasible competitor at every finite level and bounds the minimum norms. This is an exact necessary-and-sufficient statement for the frozen infinite linear interpolation data, not for arbitrary free real cap selection.

In C004's notation, a coherent full-graph sequence would have to satisfy

    q^(2M_N) [||h_m0||²+Σ_(new rows through N)|δ_j|²/s_j] -> 0  (7.2)

as a sufficient global-residual budget (with the harmless '+1' retained). This is now the EXACT A003 Gram quantity, not a generic inverse norm. Neither numerator cancellation nor denominator decay has been estimated for its full four-pole/ring system. Positivity alone gives no such estimate.

There is also an actual input limitation: A003 gives a family indexed by freely chosen η_j, cap coefficients γ_(j,n), and odd axis derivatives. It has not frozen one infinite coherent list or two full global graphs. Therefore there is not yet a unique numerical/symbolic sequence b_N to which an N-asymptotic can honestly be assigned. This is not a request for a new user per-lemma prompt; the lead/construction must select those data as part of the mathematical solve.

## 2. Independent reconstruction of A004's all-order line density

A004 fixes focal length f>0, a>1 and the spheroid ξ=a. I checked its two nonautomatic summability steps against the COMPLETE C097 predecessor, not its verdict.

The angular operator -∂η((1-η²)∂η)+f²η² is the bounded real perturbation of the full zonal spherical Laplacian. The predecessor proves λ_n∈[n(n+1),n(n+1)+f²], regular endpoint eigenfunctions, their nonzero endpoints and simplicity of this particular one-dimensional angular problem. No assumption of simple shell spectrum follows.

Projection of the ACTUAL plane gives I_n(ξ)=∫exp(ifξη)S_n(η)dη. It is regular at ξ=1, hence I_n(ξ)=I_n(1)P_n(ξ), with P_n(1)=1. A zero I_n(1) would make I_n identically zero, contradicting its nonzero incoming coefficient, so no divided coefficient vanishes. For fixed X>a and sufficiently large n, λ_n-f²X²≥m(m+1), m=floor(n/2). The positive Volterra equation then gives P_n(X)≥Legendre_m(X); |I_n(X)|≤sqrt2 supplies an arbitrarily strong exponential bound on I_n(1) by choosing X first. The separate absolute Volterra majorant |P_n(a)|+|P_n'(a)|≤C(1+n)exp(Cn) is enough to retain arbitrarily strong exponential decay for I_n(a). Constants depend on X,a,f; no uniform f→0 or a→1 statement is made.

The outgoing H_n has conserved flux (ξ²-1)Im(conj H_n H_n')=f, so H_n(a)≠0 and its leading logarithmic coefficient B_n at1 is nonzero. The exact constant Wronskian is

    2B_n=(a²-1)[P_n(a)H_n'(a)-P_n'(a)H_n(a)].

The fixed spheroid's exterior H^(1/2)→H^(-1/2) DtN bound controls |H_n'(a)/H_n(a)| by C(1+n). The conormal is a smooth positive metric multiplier times that scalar times S_n. Invertible multiplication in the negative Sobolev norm and the dual lower bound ||S_n||_(-1/2)≥c(1+n)^(-1/2) justify the division. Thus |B_n/H_n(a)| grows at most exponentially, and d_n=B_n I_n(a)/H_n(a) decays faster than every fixed exponential. This does yield an L² line density with the full norm and tail stated in A004.

The source normalization checks as well: near an interior line point, ∫h(t)/sqrt(ρ²+(z-t)²)dt has leading -2h(z)log ρ. Since log ρ=(1/2)log(ξ-1)+O(1), the n-th projected logarithmic coefficient is -d_n, so the corresponding outgoing radial coefficient is -(d_n/B_n)H_n. On ξ=a it equals -I_n(a) in EVERY n. One may first prove this for finite angular density sums and then pass in L² through the separated actual wall kernel. Completeness proves the entire closed wall is zero. The normalizing factors f and 4π are consistent with w=∫h exp(iR)/R and (Δ+1)w=-4πhδ_axis.

Author conclusion: I found no unsupported implication in these specified steps after reconstruction, conditional only on the standard fixed smooth exterior Sobolev mapping stated/proved in C003 and the complete C097 ODE foundations. This is author checking, not independent acceptance. It solves ONE known physical spheroid's source representation. It creates no second wall or original same-data pair.

## 3. A genuinely bounded all-order Gram subsystem from that actual field

The A004 source supplies an actual feasibility witness for a nontrivial part of the SAME Gram construction, rather than an unevaluated hypothetical bound.

To match A003's inner pole coordinates exactly, select a translated prolate spheroid with center z0=-1/4, focal half-length f=1/2, and parameter a=9/2. Its axial semiaxis is fa=9/4, hence its north/south poles are exactly 2 and -5/2. Its focal segment [-3/4,1/4] lies strictly inside [-1,1], which in turn lies inside the spheroid. Its minimum distance from the origin to the boundary is at least sqrt(77)/4-1/4>1, so A001's optional r0>1 margin is available. The material is a genuine analytic positive radial ball-like domain; no equatorial symmetry about the origin is assumed.

If h_* is A004's centered source, set

    h_phys(t)=exp(iz0) h_*(t-z0)

on its translated focal segment and zero elsewhere in [-1,1]. This is L² (smoothness at the artificially enlarged interval's internal endpoints is not required). The phase factor keeps the incidence EXACTLY exp(iz), not a substitute plane. Its exact norm is

    ||h_phys||² = (1/2)Σ|d_n|² <∞.

Freeze the inner north/south pole axis jets to those of this ACTUAL physical prolate field, and use the true analytic prolate cap jets. Do not prescribe an unproved nonzero normal at a pole: the linear jet interpolation and the following norm estimate do not require regularity of that normal. For each finite set of these inner rows, h_phys is feasible. The A003 minimum-norm formula therefore gives

    b_inner,N* G_inner,N^(-1) b_inner,N <= (1/2)Σ|d_n|².   (7.3)

These minimum-norm densities converge strongly to h_phys. To prove density of the relevant representers, it is enough to use the north derivatives at c=2. They span, triangularly, e^(it)/(2-t)^j, j>=1. The change u=1/(2-t) maps [-1,1] to [1/3,1]; polynomials in u without a constant term are dense in continuous functions on this interval, since u is bounded away from zero. Multiplication by e^(it) is invertible. Hence their complex span is dense in source L². The minimum-norm interpolant is the orthogonal projection of h_phys onto its finite representer span, giving strong convergence as the rows increase. Its full source-field tail and whole-wall convergence follow from the positive source distance.

Thus (7.3) is an ACTUAL bounded sequence meeting C004's budget for ONE complete wall, using exactly the same continuous source space and pole kernels. It is not a new pair and is not the entire A003 four-pole/ring data. It demonstrates that the all-order criterion is not merely formal or vacuous.

## 4. Precisely what adding the original outer rows/ring costs

Keep A003's outer nodes 4,-5 and its desired ring jet (0,1,i) at (3,0). These are additional, prescribed constraints on h_phys and its finite approximants. Their exact costs are the positive Schur terms (7.1). There is no license to change h_phys independently for the outer wall.

The point (3,0) is in the genuine exterior of the chosen inner spheroid, so its physical jet is well-defined. It is not proved to equal (0,1,i). If it differs, C003's bounded jet evaluation already forces a positive inner-wall residual for EVERY source satisfying the ring prescription. Likewise, outer whole-wall convergence would force its actual original-plane mismatch F to vanish. Neither of these actual discrepancies has been evaluated to a nonzero value in this note; no false obstruction is claimed.

The union of the inner-pole representers is dense, so the only possible bounded all-order source satisfying those exact inner jets is h_phys itself. Consequently the full A003 Gram norms remain bounded ONLY IF all its additional outer/ring target values agree with h_phys's complete corresponding values. If even one differs, the exact Schur sum in (7.1) diverges. A rate strong enough to defeat (7.2) still requires an actual discrepancy/full-geometry estimate; plain divergence does not provide that rate.

The C097 full proof already excludes a SECOND CONFOCAL spheroid by its actual infinite incoming tail. This cannot be applied to A003's two listed outer poles without changing their values: a spheroid confocal with the selected translated inner one has axial pole sum 2z0=-1/2, whereas 4+(-5)=-1. Thus the original outer cap data are not a disguised confocal pair, and I do not silently replace them by one. General nonconfocal closure remains unproved.

## Researched boundary and nearest-prior qualification

The concrete work now reaches the original A kernels and data: exact positive source-cost increments, an actual bounded/coherent inner subsystem realized by A004, and the exact uniqueness of any bounded completion of its inner jets. The full two-wall/ring Schur cost has neither a demonstrated subcritical upper bound nor a decisive evaluated physical discrepancy. That is the researched boundary, not a new generic criterion or a nonexistence claim.

C097 already contains the prolate actual-plane radial projection, nonzero incoming coefficient and complete confocal exclusion; all were FULL read and remain OLD. A004's L² density realization/summability is a current source-representation application, with novelty UNKNOWN. C088's old factorial REAL wall-velocity cost is a different auxiliary-seed object and is not a bound for these complex density increments. No original CB/SC state change, new two-wall geometry or P1 is asserted here.
