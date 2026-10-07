# Independent analytic audit of Claim 2

Audit identity: requested gpt-6-astra / ultra; effective backend identity UNVERIFIED. RH_MODE=RETHLAS_ONLY; DEVICE=A. History visibility: the current input packet and fresh reasoning/public sources only. The task is the analytic chain in Lemmas 3–6; the parent independently audits all proof items and replays the exact arithmetic and interval implementation.

## Result and evidence boundary

No critical error or gap was found in the analytic chain of Lemmas 3–6. This report does not accept any author status string, raw decimal diagnostic, process exit, source filename, or earlier review as a mathematical premise. The numerical premises in (8), (10), and the extension-bound threshold comparisons remain assigned to the parent's exact replay. Subject to those independently replayed premises, the construction proves the claimed simple nodal ring and a positive-volume periodic-current neighborhood for one two-component physical obstacle.

No first unsupported analytic line was found in the assigned chain. The original equal-far-field obstacle problem is not resolved: no extra full complex zero boundary is obtained. No novelty assertion is made.

## Lemma 3: normalization and exterior operator

1. Put dσ=dΩ/(4π). Pulling boundary data back by aω identifies its mean-L2 norm with L2(S²,dσ): the factor a² cancels from (4πa²)^-1 dS. Thus the harmonic coefficient norm has precisely the normalization used in the packet, with no omitted 4π or a².
2. The degree-l harmonic projector diagonal is rotation-invariant. Its integral is 2l+1, so the constant diagonal is 2l+1 with this probability measure.
3. Apply Δ_S² to Σ_m |Y_lm|², which is constant, and use Δ_S²Y_lm=-l(l+1)Y_lm. This gives Σ_m |∇_S²Y_lm|²=(2l+1)l(l+1).
4. The radial multiplier h_l(r)/h_l(a) solves the separated Helmholtz equation, has outgoing radial dependence, and equals one at r=a.
5. Scalar Cauchy–Schwarz gives C_a. For the full complex three-vector gradient, the operator norm from the coefficient Hilbert space is bounded by the Hilbert–Schmidt norm. Each basis-function gradient has orthogonal radial and tangential parts, so its squared norm is |h'_l|²|Y_lm|²/|h_l(a)|² + |h_l|²|∇_S²Y_lm|²/(r²|h_l(a)|²). Summing gives exactly G_a². This is an upper bound; it need not be the optimal vector-operator norm.
6. The later geometric tail estimate proves local uniform convergence away from r=a, also for differentiated series by polynomial-in-l bounds. L2 trace convergence follows from |h_l(r)|/|h_l(a)|≤1 for r≥a and dominated convergence in the coefficient series. Interior elliptic regularity or differentiated convergent series gives a smooth cross kernel on separated spheres.

## Lemma 3: independent reconstruction of the spherical identities

The arXiv theorem search was executed first with the full finite Hankel and positive-square formulas. It returned arXiv:1907.09746, Definition 5.4, matching the finite Hankel representation, but not the positive-square formula; unrelated results were not imported. Official DLMF §10.49 and the ODE and definitions in §10.47 were then read. The packet's formula agrees with equations 10.49.1/6, and its real-positive square agrees with 10.49.17/18. The functions are unmodified spherical functions. The complex identity j_l(z)²+y_l(z)² is a modulus square only for real r; the packet respects this distinction.

The following independent derivation checks the identities without treating a source's omitted derivation as an axiom.

Let L=l(l+1), set v=zh, and seek v=(-i)^(l+1)e^(iz)p(z), p(z)=Σ_m a_m z^-m with a_0=1. The radial equation reduces to
p''+2ip'-Lz^-2p=0.
Matching the coefficient of z^-m-2 gives
a_(m+1)= i(L-m(m+1))a_m/[2(m+1)].
It follows inductively that
a_m=i^m(l+m)!/[2^m m!(l-m)!], 0≤m≤l,
and the series terminates at m=l. This proves the exact finite expression, its normalization, and outgoing character.

For real r, let P=|v|²=r²|h|². The real-coefficient equation v''+(1-L/r²)v=0 implies
P'''+4(1-L/r²)P'+4L P/r³=0.
The finite expression for v shows P is an even polynomial in r^-1 (odd terms cancel by conjugation), with constant term one. Writing P=Σ_m c_m r^-2m gives
c_0=1,
c_(m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))]c_m.
This recurrence yields exactly
c_m=(2m)!(l+m)!/[2^(2m)(m!)²(l-m)!].
It is positive through m=l and then terminates. In particular h_l(a) cannot vanish for real a>0.

Differentiating S=|h|² directly gives
S''=2|h'|²-2S'/r-2S+2LS/r².
Rearrangement yields the packet's equation (4). For an individual monomial c_m r^-2m-2, the multiplier contributed by S''/2+S'/r is (m+1)(2m+1)/r². Every coefficient is positive; each summand, and hence each finite convergent full sum C² and G², decreases with r.

## Lemma 3: infinite tails

Divide the coefficient with m=l-s by the leading m=l coefficient. The magnitude is
(1/s!) Π_(j=0)^(s-1) [2(l-j)/(2l-j)] ≤1/s!,
since each factor is at most one. The l=0 case has only s=0. For r>0 this gives
|h_l(r)|≤e^r(2l-1)!! r^-l-1.
The highest positive-square term gives
|h_l(a)|≥(2l-1)!! a^-l-1.
Thus the packet's geometric quotient bound follows for every l, not merely asymptotically.

For q=(a/r)²<1, write l=N+n. Then
Σ_(l≥N)(2l+1)q^(l+1)
=q^(N+1)[(2N+1)/(1-q)+2q/(1-q)²].
The gradient multiplier is at most 1+(l+1)(2l+1)/r². Its polynomial after multiplication by 2l+1 is
(2l+1)+(4l³+8l²+5l+1)/r².
This is exactly the moments combination in sphere_extension_bounds.py.

The exponential substitutions are in the correct direction: e<3 implies e^26<3^26, while 36/5<8 implies e^(36/5)<3^8. The integer counts N=30 and N=80 mean finite degrees 0,…,N-1 and tails starting at N, consistently in both the note and code.

The exact threshold comparisons, if replayed, imply C_3(13)<4/5 because 5/8<16/25; hence also <5/6. The other thresholds imply C_3(18/5)<5<7 and G_3(18/5)<11.

## Lemma 4: exact field and complete boundary residual

1. Every coefficient in W is fixed exact data. Each term h_l(r_j)P_l(μ_j) solves Helmholtz away from its center by separation of variables, and is outgoing; the center is strictly inside the corresponding excluded ball.
2. On the self sphere r_j=3, the self term reduces exactly to b_jlP_l(μ). It is a polynomial of degree at most N. No full-boundary matching is inferred from the 51 nodes alone.
3. On the closed Bernstein ellipse of parameter 2, μ=(w+w^-1)/2 gives semiaxes 5/4 and 3/4. Consequently |Re μ|≤5/4, |Im μ|≤3/4, and |μ|≤5/4.
4. The other-center squared radius is 265±96μ. Its real part is at least 145 and its imaginary part has magnitude at most 72. Its analytic positive-real square root r=p+iq satisfies
p²=(|r²|+Re r²)/2≥145,
|r|≥sqrt(145)>12,
|q|=|Im r²|/(2p)<3.
Thus the branch is analytic on an open neighborhood of the whole closed ellipse; no branch cut or zero is encountered.
5. The other-center angular parameter has numerator ±16+3μ. Its magnitude is at most (16+15/4)/12=79/48.
6. The incident modulus is e^-Im z≤e^(9/4)<10. The Hankel finite expression has modulus at most (21/12)Σ_m(l+m)!/[m!(l-m)!24^m], since |e^(ir)|≤e^3<21 and |r|>12.
7. The Legendre recurrence with absolute values gives exactly the positive recurrence A_l in the packet. Combining the coefficient magnitudes and nonzero |h_l(3)| gives an upper bound for H_j. In the code the two candidate coefficient blocks are maximized; their interchange relative to source/target labels cannot alter the maximum.
8. The interval epsilon is a real-plus-imaginary absolute bound; this upper-bounds the complex modulus used in (8).
9. For the Chebyshev estimate, H((w+w^-1)/2) has a symmetric Laurent expansion in the annulus 1/2≤|w|≤2. Cauchy's coefficient bound yields |a_n|≤2M2^-n for n≥1. Root-node cosine aliasing sends each T_n to 0 or ±T_m, m≤N, so its interpolation sup norm on [-1,1] is at most one. Therefore the omitted tail has norm at most twice its coefficient absolute sum, giving 4M2^-N.
10. Discrete cosine orthogonality gives the displayed cardinal polynomial. Its norm is at most (1+2N)/(N+1)<2. Summing 51 residual-node contributions gives <102 epsilon.
11. Since interpolation exactly reproduces the self polynomial, W=I_N W+(H-I_N H). The continuous residual therefore satisfies 102 epsilon+4M2^-50 on both full spheres, including poles.

No hidden finite-mode premise appears in this residual argument.

## Lemma 4: transfer to the physical infinite-dimensional solution

The center distance is 16, so every point on the opposite radius-3 sphere has source radius at least 13. A pointwise C_3(13) bound followed by probability-measure L2 averaging gives the same bound for the cross-trace map. On the product max norm,
K(v_1,v_2)=(trace_1 S_2v_2, trace_2 S_1v_1)
has norm <5/6. Hence Σ_0^∞(-K)^n converges in operator norm, and the inverse norm is at most 6.

The boundary residual has mean-L2 norm at most eta on each sphere. Solving (I+K)v=-R gives ||v_j||≤6eta. The field e=S_1v_1+S_2v_2 has trace v_j+K_jv_other=-R_j. Since the cross traces are smooth on separated spheres, v_j=-R_j-K_jv_other is smooth. Thus e has the classical smooth trace needed for the sound-soft problem.

This construction does not require an interior Dirichlet resolvent or nonresonance. h_l(3)≠0 has already been proved, and the inverse is the explicitly bounded exterior interaction operator.

For completeness, the exterior uniqueness used here can be reconstructed: if an outgoing homogeneous Dirichlet difference w exists, the imaginary part of Green's identity on the exterior truncated by a large sphere has zero obstacle-boundary contribution. The radiation asymptotic then gives a zero nonnegative far-field norm. In a spherical harmonic expansion beyond a containing sphere, each outgoing mode carries positive radial flux, so all its coefficients vanish. Interior analyticity in the connected exterior makes w zero throughout. Rotating both the field and data therefore gives the same solution.

Each point of X has source distance greater than 18/5; this is an exact rational square comparison assigned to the parent's replay. The norm inequalities then give |e|≤84eta and |∇e|≤132eta. The latter is a full complex Euclidean-gradient bound, so it bounds each real derivative component used later.

## Lemma 5: Banach map, Jacobian and ring

The infinity matrix norm uses real two-vectors F=(f,g). Each entry of DF-DF_N has magnitude at most E1. Each two-column row sum of A(DF-DF_N) is consequently ≤2||A||∞E1, giving (11).

There is no missing gradient term in (12). Decompose
T(x)-x0=[x-AF_N(x)-x0]-A(F-F_N)(x).
Integrating I-ADF_N along the straight segment from x0 to x, which stays in the convex square, bounds the first bracket by ||AF_N(x0)||∞+bn delta. The second bracket is at most ||A||∞E0. Therefore the stated mapping bound is correct with bn rather than kappa.

With the replayed strict numerical inequalities, T is a strict self-map and a contraction in the complete sup-metric square. The iterative proof of Banach gives convergence because successive distances are bounded by a geometric sequence; continuity gives a fixed point; the contraction inequality gives uniqueness. det A>0 makes A invertible, so fixed points are precisely zeros of F. Strict self-mapping places the fixed point in the interior.

For every x in X and every t∈[0,1], I+t(ADF-I) is invertible by the Neumann series, since its perturbation norm is <1. Its real determinant varies continuously from +1 without crossing zero. Thus det(ADF)>0; det A>0 implies det DF>0.

The obstacle and incident wave are invariant under rotations around the z-axis. Exterior uniqueness yields axisymmetry and J_θ=0. The certified zero has ρ*>0. Local invertibility of the meridional F means its only nearby zero is x*, and rotation creates a smooth embedded simple nodal circle without an additional zero surface.

The boundary winding on X is also consistent: AF is uniformly within less than delta of x-x0 on ∂X, while ||x-x0||∞=delta there, so the straight homotopy is zero-free. It has degree +1. Since det A>0, composing with A preserves that degree.

## Lemma 5: actual periodic current region

At the zero f=g=0, the product rule gives
∂_βJ_α=f_βg_α-g_βf_α.
For α,β=(ρ,z), this is precisely [[0,-Δ],[Δ,0]], Δ=det DF>0.

The Helmholtz equation implies div J=0. With axisymmetry and J_θ=0, this is ∂_ρ(ρJ_ρ)+∂_z(ρJ_z)=0. The one-form -ρJ_z dρ+ρJ_ρ dz is therefore closed. On a sufficiently small simply connected meridional disk away from the axis it integrates to Ψ. The packet's derivative definitions and Hessian sign follow:
D²Ψ(x*)=-ρ*Δ I.

An elementary local construction suffices for the cited definite-Hessian Morse consequence. Set ξ=x-x* and
H(ξ)=-∫_0^1(1-t)D²Ψ(x*+tξ)dt.
For small ξ, H is a smooth positive-definite symmetric matrix and
Ψ(x*)-Ψ(x*+ξ)=ξᵀH(ξ)ξ.
The change y=H(ξ)^(1/2)ξ has invertible derivative at zero, so it is a local smooth diffeomorphism. It gives Ψ=Ψ(x*)-|y|². This independently produces all sufficiently close regular levels as smooth closed ovals, with nonzero gradient, rather than merely assuming that some closed orbits exist.

The relation ∇Ψ=(-ρJ_z,ρJ_ρ) implies ∇Ψ·J=0 and equivalence between nonzero gradient and nonzero meridional current away from the axis. Each compact regular oval therefore carries a continuous smooth nonvanishing tangent current; parametrization by arclength shows the period ∮ds/|J| is finite and positive.

Rotating a sufficiently small meridional Morse disk gives an open solid torus. Its volume is 2π∫_disk ρ dρ dz>0. Every noncentral point lies on one of these periodic meridional ovals at fixed azimuth. The center rotates to the stationary nodal ring. The punctured disk contains no zero of U, so every nearby stream torus has nonzero total-field trace. These are not sound-soft boundaries.

Small positively oriented meridional loops encircling x* once have degree sign(det DF)=+1. As usual, “small loops around the ring” means linking transverse loops, not arbitrary contractible loops in its complement.

## Lemma 6: exact original parameters

For y=kQᵀx with Q orthogonal and Qe3=d,
Δ_xU*(y)=k²Δ_yU*(y), and y_3=kx·d.
The mapped balls have radii 3/k and centers ±8d/k, and the incident coefficient remains exactly one.

At x=rθ, y=kr Qᵀθ. Substitution in the outgoing expansion gives e^(ikr)f*(Qᵀθ)/(kr)+O(r^-2), since k is fixed positive. Thus the new field is outgoing with the stated normalized far field.

The gradient transforms by kQ, hence J_new(x)=kQJ*(kQᵀx). Along dx/dt=J_new, the transformed coordinate obeys dy/dt=k²J*(y). Periodic trajectories retain periodicity with periods divided by k². Their neighborhood volume scales by k^-3 and remains positive. For a mapped loop, dU_new/U_new pulls back to dU*/U*, preserving its nonzero winding with the transported orientation. This does not require det Q=+1; choosing a rotation would also be possible.

## Reproduction and retained evidence

- task_prompt.md retains the exact delegated prompt.
- ../../prompt.md is the complete current input packet.
- arxiv_hankel.json retains the full initial theorem-search return.
- web_dlmf.json and web_definitions.json retain the full public-tool returns read here.
- The parent owns extraction/replay of source code, all exact coefficient data, all three certificate comparisons, and the final strict verdict.
- No runtime, environment, package, model, Git state, canonical state, or other workspace was modified by this analytic audit.
- Live runtime-owned memory and tool logs must be excluded from any immutable noncyclic checksum manifest.

