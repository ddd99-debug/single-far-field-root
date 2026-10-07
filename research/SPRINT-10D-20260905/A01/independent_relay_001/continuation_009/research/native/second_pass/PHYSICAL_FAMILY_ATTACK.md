# Physical equal-data families: path rigidity, countability, and the global obstruction

RH_MODE = RETHLAS_ONLY. Problem id: `relay001/continuation_009_second_pass`.
This is a scoped mathematical candidate for the root/controller's review, not a proof of alternative A or a construction for alternative B. No whole-problem verifier was called. The role inherited the required gpt-6-astra / ultra configuration.

## Source and history boundary

Read: workspace `AGENTS.md`; `data/relay001/continuation_009_second_pass.md`; the four direct text references `READ_FIRST_POST_INITIAL_COMPARISON.md`, `A_RETAINED_PHASE_WINDING_FULL.md`, `A_NEW_M50_STATEMENT_PENDING_FRESH.md`, and `A_NEW_M51_STATEMENT_PENDING_FRESH.md`. No optional complete M50/M51 proof was used. Their statements are not premises. No older narrative, other lane output, external workspace, Git state, or B device was inspected.

The retained phase proof already supplies a discrepancy construction and an amplitude-cutoff technique. Those elementary ingredients are reconstructed where needed below; its phase-lift theorem is not reproved or claimed as new. The present route uses fixed physical incidence throughout. Variable-incident auxiliary curves in M50/M51 do not satisfy that hypothesis.

Three mechanisms considered were: (i) an injective shape derivative and exact path rigidity; (ii) a nonlinear spectral estimate for a thin envelope; and (iii) counting nodal regions of a fixed physical exterior field. Mechanism (ii) is stronger than (i), already appears in primary literature, and gives a substantive countability consequence. Mechanism (iii) gives an additional finite bound for outer competitors.

## Public sources, exact scope, and proof reading

1. **Kirsch 1993**, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9, 81–96, DOI `10.1088/0266-5611/9/1/005`; paper_id `Kirsch_1993`; theorem_id `Theorem 2.1 and following remarks`; arXiv id: none identified. [Author-hosted scan](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). Section 2, printed pp. 82–88, including the complete proof, was read from the local extraction. In that setup a fixed coefficient-one plane illuminates a bounded connected C2 obstacle. For a real C2 displacement a, the far-field derivative is the far field of the outgoing Helmholtz solution with boundary value `−(a·ν)∂νU`. The proof pulls back a truncated exterior variational problem with the exact outer Dirichlet-to-Neumann map. Our extension to finitely many components is justified separately below; obstacle connectedness is not silently imported.

2. **Stefanov–Uhlmann 2004**, *Local uniqueness for the fixed energy fixed angle inverse problem in obstacle scattering*, Proc. Amer. Math. Soc. 132(5), 1351–1354, DOI `10.1090/S0002-9939-03-07363-5`; paper_id `Stefanov_Uhlmann_2004`; theorem_id `Theorem 1, Proposition 1, Lemma 1`; arXiv id: none identified. [Author manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf). Its entire three-page manuscript was downloaded, extracted, and read. Complete Theorem 1: for n≥2, fixed k>0 and a fixed incident unit direction, let compact C2 obstacles O−⊂O+ have connected complements and volume `|O+\O−|<ω_n k^(−n)`. If compact C2 connected-complement obstacles O1,O2 lie between these envelopes and have identical full complex far fields for that plane wave, then O1=O2. Here ω_n is unit-ball volume. This applies to closures of the current smooth obstacles, including disconnected ones. The small shell excludes a Dirichlet eigenregion; arbitrary pairs need not share such a shell. The result establishes local uniqueness, and its introduction explicitly distinguishes that result from derivative injectivity. It is not new to this lane.

3. **Fellhauer 2016**, *Approximation of smooth functions using Bernstein polynomials in multiple variables*; paper_id `Fellhauer_2016`; arXiv `1609.01940`; theorem_id `Theorems 6.7, 6.9, 6.10`. [Author's arXiv manuscript](https://arxiv.org/abs/1609.01940). Definitions 6.1–6.2 and the proofs in Section 6 were read. The result used is: a real C∞ function on R^d has rational-coefficient polynomial approximants converging locally uniformly in every partial derivative. Thus on a fixed compact cube it can be approximated in C1 by a rational polynomial. The proof uses tensor Bernstein approximations, rational coefficient perturbations, and a diagonal argument on expanding cubes. We need only a fixed cube and first derivatives, not an approximation of the physical field or an analytic obstacle assumption.

Theorem search was called for shape injectivity, small-volume uniqueness, the infinite-dimensional counterexample, countability, and polynomial approximation. Most scattering hits changed incidence, geometry, or measurement type and were not used. The successful primary scattering source came from the web fallback. PDFs and extracted text are in `data/relay001/continuation_009_second_pass.refs/physical_families/`.

## Common hypotheses and notation

Fix exactly the target k>0 and d∈S². Write `p(x)=exp(ik x·d)` and `F(D)=U_D^∞(·;d,k)`. Every physical obstacle below is bounded and open, has C∞ boundary, and has connected exterior `G_D=R³\Dbar`; its own connectedness is not assumed. Every equality of data is exact equality as a full complex function, with one common normalization. A compact smooth boundary has finitely many components by compactness and local manifold charts.

The standard dependencies are: uniqueness of the outgoing exterior Dirichlet problem; Rellich's implication that an outgoing Helmholtz solution outside a ball with zero far field is zero there; interior real analyticity and unique continuation for the constant-coefficient Helmholtz equation; and smooth boundary regularity at the original smooth obstacles. These are also the precise scattering dependencies in the above sources. No regularity of a newly formed discrepancy boundary is presumed.

## Lemma 1: boundary normal derivative cannot vanish on an open patch

**Statement.** For a nonempty physical obstacle D, `∂νU_D` is continuous on ∂D and is not identically zero on any nonempty relatively open boundary patch.

**Proof.** Smooth exterior regularity gives the continuity. Suppose U and its exterior normal derivative both vanish on a patch. Choose a small ball crossing only that patch of the boundary, and extend U by zero on the obstacle side. Green's identity against compactly supported test functions shows that this extension solves `(Δ+k²)U=0` distributionally in the ball: its possible interface terms are precisely the two zero traces. Interior elliptic regularity makes it analytic. It vanishes on the open obstacle side, hence throughout the ball. Unique continuation in connected G_D then makes U identically zero there. This contradicts `U(td)=exp(ikt)+O(1/t)` as t→+∞. ∎

## Lemma 2: exact C1 physical families have zero normal velocity

**Statement.** Let D_t be obtained from a fixed smooth obstacle by ambient diffeomorphisms T_t that are C1 in t in the C2 spatial norm, smooth spatially, and equal to the identity outside a fixed large ball on compact parameter subintervals. Keep k,d,p fixed. If F(D_t) is constant, the normal boundary speed h_t vanishes identically. Consequently D_t is constant as an open set.

**Differentiability boundary.** The connected-obstacle setup of Kirsch is not enough by itself for our full admissible class. To extend the argument, truncate the connected exterior by a large sphere and impose its exact outgoing Dirichlet-to-Neumann map. Pull back by T_t. On the fixed H1 space with zero inner Dirichlet trace, the coefficient matrices and volume density vary C1 in operator norm. The truncated operator is a coercive isomorphism plus a compact perturbation and is invertible by exterior uniqueness. Its inverse is C1 locally, by the identity `A_t^−1−A_s^−1=A_t^−1(A_s−A_t)A_s^−1`. None of these operations requires a connected inner boundary or connected obstacle. Smooth local regularity and the fixed outer representation give a differentiable far field. Subtracting the transport term from the material derivative gives the Eulerian derivative w, which is outgoing, solves Helmholtz, and satisfies `w=−h_t∂νU_t` on ∂D_t. The fixed incident field has zero parameter derivative. This is precisely the boundary characterization, now with the relevant component assumption checked.

**Proof.** Constancy of F makes `w^∞=0`. Rellich and unique continuation in G_Dt give w=0, hence `h_t∂νU_t=0`. If continuous real h_t were nonzero at some point, it would be nonzero on a boundary patch, forcing `∂νU_t=0` there and contradicting Lemma 1. Thus h_t=0. For every compactly supported smooth test function φ, the transport identity gives

`d/dt ∫_(D_t) φ(x) dx = ∫_(∂D_t) h_t φ dS = 0`.

The characteristic functions therefore agree as distributions at any two times. Smooth open domains are regular open and so equality almost everywhere implies equality as open sets. Tangential reparametrizations of a fixed boundary are allowed, but they do not change D_t. ∎

This is a path theorem, not a conclusion about all points of a data fiber.

## Lemma 3: exact counterexample to the abstract derivative-to-local-injectivity step

**Statement.** There is a C∞ map between real Hilbert spaces whose derivative is compact and injective at every point, while its zero fiber is uncountable and is not locally discrete. Every continuous path in that fiber is nevertheless constant.

**Construction and proof.** Let X=ℓ²(R), Y=ℓ²(R²), and

`F_aux(x)_n = 2^(−n²) (sin(n x_n), 1−cos(n x_n)),  n≥1`.

The map is well defined since its components are bounded by `2·2^(−n²)`. Its m-th derivative, for m≥1, acts coordinatewise by a sine/cosine vector of length one times

`2^(−n²)n^m h_n^1···h_n^m`.

The product estimate `||h^1···h^m||_2 ≤ ∏_j ||h^j||_2` shows these are bounded multilinear maps. Their variation with x is bounded in operator norm by

`sup_n 2^(−n²)n^(m+1) · ||x−y||_2`.

Taylor's formula in each coordinate, with these bounds, proves inductively that they are the continuous Fréchet derivatives of F_aux. In particular,

`DF_aux(x)h_n = n 2^(−n²) h_n (cos(n x_n), sin(n x_n))`.

Its squared norm is `Σ n²2^(−2n²)|h_n|²`, so it is injective; finite-coordinate truncations converge to it in operator norm, so it is compact. However, `x^(n)=(2π/n)e_n→0`, `x^(n)≠0`, and `F_aux(x^(n))=F_aux(0)=0` exactly. Moreover, every sequence with `x_n∈{0,2π/n}` lies in ℓ² and in the zero fiber. These binary sequences form an uncountable compact subset: all tails have squared norm at most `4π²Σ_(n>N)n^(−2)`, uniformly tending to zero, and finitely many initial coordinates give total boundedness and closedness. A continuous path in the zero fiber has each coordinate in the discrete set `(2π/n)Z`, so every coordinate, and hence the path, is constant. ∎

This is an auxiliary functional-analytic counterexample only. It does not satisfy the scattering PDE or produce any physical obstacle. It refutes the implication needed to turn Lemma 2 alone into local injectivity. An inverse function theorem would require additional range/inverse estimates, not just a zero kernel.

## Lemma 4: an elementary spectral lower bound for the volume

**Statement.** If Ω⊂R³ is bounded and open and nonzero `v∈H1_0(Ω)` satisfies

`∫_Ω |∇v|² = k² ∫_Ω |v|²`,

then

`|Ω| ≥ c_* k^(−3),   c_* = 3π²/(2√2)`.

No smoothness, connectedness, or simplicity of an eigenvalue is required.

**Proof.** Extend v by zero to R³, normalize its L2 norm to one, and use the unitary transform `vhat(ξ)=(2π)^(−3/2)∫exp(−ix·ξ)v(x)dx`. Plancherel and the energy identity give `∫|ξ|²|vhat|²=k²`. Thus at least half the Fourier mass lies in `|ξ|≤√2k`. On the other hand, Cauchy–Schwarz gives `|vhat(ξ)|²≤(2π)^(−3)|Ω|`. Therefore

`1/2 ≤ (2π)^(−3)|Ω| (4π/3)(√2k)³`,

which rearranges to the stated constant. ∎

This deliberately elementary estimate is not the sharp Faber–Krahn bound. It supplies an independent exact constant for the following reconstruction of the spectral mechanism; no novelty claim is made for that mechanism.

## Lemma 5: the discrepancy region has a nonzero H1_0 field

**Statement.** If D1≠D2 and F(D1)=F(D2), put `G∞` equal to the unbounded component of `G1∩G2`. For at least one i, there is a nonempty connected component Ω of `G_i\closure(G∞)`. It is bounded, `U_i|_Ω` is nonzero, belongs to H1_0(Ω), and has the energy identity of Lemma 4.

**Proof.** Rellich and unique continuation give U1=U2 on G∞. A point in `D2\D1bar`, or in the reversed difference, exists because smooth domains are regular open. Such a point lies in the required open bounded difference. Choose a connected component Ω. Its boundary is contained in `∂G_i∪∂G∞`. At a point on ∂G_i the trace of U_i is zero. At any remaining boundary point, a small-ball argument shows the point lies on ∂D_j: it is a limit of G∞, is in G_i, cannot be interior to D_j, and if it were in G_j a small common-exterior ball would belong to G∞. Continuity from G∞ and equality with U_j therefore give U_i=0 there as well.

Original-boundary regularity bounds U_i and its gradient on the relevant bounded part of the closed exterior. To avoid assuming a trace theorem on ∂Ω, take a smooth cutoff χ with χ=0 on [0,1] and χ=1 on [2,∞), and set `v_ε=χ(|U_i|/ε)U_i` in Ω. Its support is compact in Ω because U_i is continuous and zero on ∂Ω. It is smooth even across interior zeros because the cutoff vanishes in their neighborhoods. Moreover, `v_ε→U_i` in L2, and its gradient error is bounded by a fixed multiple of `|∇U_i|` on `0<|U_i|<2ε`. The zero set of nonzero analytic U_i has measure zero (use a nonzero real component), so dominated convergence gives H1 convergence. Hence U_i∈H1_0(Ω). It is nonzero by unique continuation and the incident asymptotics. Testing its weak equation by its complex conjugate gives the energy identity. ∎

## Lemma 6: nonlinear uniqueness inside a thin envelope

**Statement.** Let O−⊂O+ be closures of smooth admissible obstacles and suppose `|O+\O−|<c_*k^(−3)`. If `O−⊂D_jbar⊂O+`, j=1,2, and F(D1)=F(D2), then D1=D2.

**Proof.** If they were distinct, use Ω from Lemma 5. Every point outside O+ can be joined to infinity in its connected open complement, which lies in both exteriors. Thus that complement belongs to G∞. It follows that Ω⊂O+. Also Ω⊂G_i and D_i contains O−, so Ω misses O−. Therefore `|Ω|≤|O+\O−|<c_*k^(−3)`, contrary to Lemma 4. This argument includes bounded trapped components of the common exterior. ∎

For every given smooth D, sufficiently small positive and negative parallel normal surfaces give such O±. Compactness supplies a tubular collar; its sufficiently small deformations preserve connectedness of the exterior by an ambient diffeomorphism, and the collar volume tends to zero. This proves local uniqueness in the smooth normal-graph topology, at the original arbitrary k and d, regardless of the diameter or number of components. The same conclusion, with the stated smaller sufficient volume constant, is the cited Stefanov–Uhlmann theorem.

## Lemma 7: countably many thin rational envelopes cover all smooth obstacles

**Statement.** There is a countable family of pairs (O−,O+) satisfying the hypotheses and volume bound in Lemma 6 such that every nonempty admissible D is bracketed by one pair.

**Proof.** Fix D for the covering argument. Choose a tubular coordinate `x=y+sν(y)`, with s positive outside. There is a globally smooth real defining function g equal to s near ∂D, negative on D, positive off Dbar, and constant with values ±b away from a smaller collar. It is constructed by smoothly saturating the signed distance inside its tubular neighborhood and using the corresponding constants on the remaining components. Choose an integer R so Dbar and the collar lie in the interior of `Q_R=[−R,R]³`; g=b near ∂Q_R.

Let a>0 be rational and small compared with the collar width and b. The polynomial approximation result stated above gives a rational-coefficient polynomial q with

`||q−g||_(C0(Q_R))<a/4,   ||∇q−∇g||_(C0(Q_R))<1/4`.

For sufficiently small a the two levels q=±a lie where g=s. Along each normal line their normal derivative is at least 3/4; each level is exactly one smooth graph, at `s∈[c−a/4,c+a/4]` for level c=±a. There are no other level components because |g| is bounded away from zero outside the collar. Near ∂Q_R, q>a. Define

`O−={x∈Q_R:q(x)≤−a},   O+={x∈Q_R:q(x)≤a}`.

These sets have no cube-boundary faces, have smooth compact boundaries, and are ambiently diffeomorphic to Dbar by the normal-coordinate graph construction. Their complements are therefore connected. For x∈Dbar, g≤0 and q<a, whereas outside Dbar, g>0 implies q>−a; hence `O−⊂Dbar⊂O+`. Their shell lies in `|s|≤5a/4`; its volume tends to zero as a→0. We may therefore impose the volume bound of Lemma 6.

There are only countably many choices of integer R, positive rational a, and rational-coefficient polynomial q. Retain the choices for which these sets satisfy the stated admissibility and volume conditions. The preceding construction proves that this countable subfamily covers every D. No algorithm for deciding membership in that subfamily is claimed. ∎

The normal graphs just used are envelopes, not replacements of the physical obstacle. The target obstacle remains its original arbitrary smooth shape.

## Lemma 8: fixed-field nodal counting for outer competitors

**Statement.** Fix an admissible D and a ball B_R containing Dbar. There are only finitely many admissible E satisfying

`D⊂E⊂B_R,   F(E)=F(D)`.

More explicitly, let `f=Re U_D` on G_D, and let N be the number of connected components C of `{f≠0}` in G_D that lie in `B_R\Dbar`. Then

`N≤floor(k³|B_R\Dbar|/c_*)`,

and at most `2^N` such E can occur.

**Proof.** The real function f is not identically zero, since `f((2πm/k)d)=1+O(1/m)`. Each counted nodal component C is bounded and has f=0 on its boundary, including any original-boundary portion. The cutoff argument in Lemma 5, now applied to |f|, gives `f|_C∈H1_0(C)` and its energy identity. Lemma 4 gives `|C|≥c_*k^(−3)`. The components are disjoint and lie in `B_R\Dbar`, proving the finite bound on N.

For an outer competitor E, G_E⊂G_D is connected, and Rellich gives `U_E=U_D` throughout G_E. Thus f=0 on `∂E∩G_D`, by continuity. A connected component of `{f≠0}` in G_D that meets `E\Dbar` cannot leave E: a path leaving would meet its zero boundary. Components of an open subset of Euclidean space are path connected. Therefore `E\Dbar`, apart from f's zero set, is a union of some of the counted components. Since a nonzero analytic real function has a zero set with empty interior, E is determined by the selected subset:

`E = int closure(D ∪ ⋃_(C selected) C)`.

Indeed the right-hand set has closure Ebar because nonzero points are dense in the open shell, and E is regular open. There are at most 2^N subsets. This includes E=D if permitted by the inclusion convention. ∎

This does not assume an analytic boundary for E and does not require nodal hypersurface stratification. Its fixed analytic field is available precisely because the competitors contain D. For arbitrary nonnested competitors, U_D is not defined inside D, and equality on G∞ does not justify a common field on every component of the common exterior or across D. That missing field domain prevents applying this counting argument globally as a uniqueness proof.

## The scoped physical theorem obtained

### Statement

For exactly the fixed k>0, d∈S², and coefficient-one plane wave of the original problem, the far-field map on all admissible C∞ sound-soft obstacles has the following properties:

1. Its derivative is injective on real smooth normal boundary speeds. Every C1 family as in Lemma 2 with constant exact data is constant as a family of domains.
2. Every obstacle is isolated within its exact data fiber in the smooth normal-graph topology. Every continuous path in that topology with constant exact data is constant, even without differentiability in the path parameter.
3. Each exact data fiber contains at most countably many admissible obstacles.
4. Given one physical obstacle D and a fixed containing ball, only finitely many exact-data competitors containing D can lie in that ball, with the explicit bound in Lemma 8.

### Dependencies and proof

Item 1 is Lemmas 1–2. For item 2, choose the thin parallel envelopes in Lemma 6 around each obstacle. They give an open normal-graph neighborhood containing no other obstacle in its data fiber. A continuous map from a connected interval into this discrete fiber is constant. For item 3, apply Lemma 7: each rational envelope pair contains at most one member of a fixed data fiber by Lemma 6, and there are countably many pairs. Item 4 is Lemma 8. If the empty set is counted as an admissible obstacle, it contributes at most one additional candidate; indeed its zero far field cannot be shared by a nonempty obstacle, because Rellich would give U=p, which never vanishes on a nonempty boundary. ∎

## Stress-test and scope limitations

The critical abstract implication `injective derivative ⇒ local uniqueness` is false by Lemma 3. The physical PDE supplies local uniqueness independently through Lemmas 4–6. The stronger attempted implication `locally isolated, countable exact-data fiber ⇒ singleton fiber` is still false in general: the analytic map `t↦(cos t,sin t)` is locally injective everywhere and has discrete infinite fibers. This last example is also auxiliary and says nothing by itself about whether actual physical nonuniqueness exists.

No argument here joins two arbitrary equal-data obstacles by a constant-data path. No connectedness of a data fiber, global continuation through singular shapes, compactness of all candidates, universal analytic continuation of the physical exterior field, or uniqueness among its isolated candidates has been proved. The finite outer-competitor bound imposes a nesting condition and cannot be promoted to the unrestricted target. Countability is a cardinality restriction, not a uniqueness theorem or a practical reconstruction algorithm.

The first unresolved physical arrow is exactly:

`two arbitrary admissible obstacles in the same fixed-plane exact far-field fiber ⇒ those obstacles are equal despite their possibly isolated, nonnested positions in the fiber`.

The present report constrains such a fiber but neither excludes a second isolated member nor produces one. It therefore resolves neither original alternative A nor B.

## Reproducibility and verification status

All arguments are exact and analytic; there is no numerical evidence or executable computational claim. Source PDFs were downloaded only into the new reference directory and extracted with the already installed `pdftotext -layout`. An initial attempt to import `fitz` using the permitted installed Python failed because that package is absent; no installation or replacement runtime was attempted. The successful extraction used existing Poppler. Native memory records under the secondpass problem id contain the branch decisions, counterexample, failed inverse-function inference, and proof steps. The raw saved Bernstein theorem-search response and source/execution provenance are in the lane log directory.

No `verify_proof_service` run was requested, because no full candidate for the original problem has been assembled. The scoped statement is offered for the controller's separate fresh check; it is not marked verified and no original `blueprint_verified.md` is created by this lane.

Terminal verdict: **CHECKPOINT**.
