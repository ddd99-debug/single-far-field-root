# Unresolved original-target working blueprint

Terminal verdict: **CHECKPOINT**. This file is an assembly of actual scoped research proofs, followed by the original target verbatim. It is expressly incomplete as a proof of that target and has not been sent to the whole-problem verifier. No verified blueprint exists.

The retained phase comparison and exact execution/verification boundaries are in RESULT.md, RETAINED_PROOF_COMPARISON.md and VERIFICATION_STATUS.json. The following complete scoped packets retain their own hypotheses, source statements, proofs and limitations.

---

<!-- source packet: PHYSICAL_FAMILY_ATTACK.md; SHA256 bcee9ce654c8674e4fe62259fc925b3225840fe4d8330c61f900f894b58d1b38 -->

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

---

<!-- source packet: JET_TOPOLOGY_ATTACK.md; SHA256 02bc8afeeec905ca96ffb0d9e24c772af38ee840b1e43605e1106dc926248896 -->

# Analytic local-field paths can escape the distribution-Herglotz jet class

RH_MODE = RETHLAS_ONLY. Device A. Requested model: gpt-6-astra / ultra.
History visibility: supplied second-pass packet, the supplied M51 proof, and the
specified coefficient-growth portions of its accompanying M47 proof. This is an
author-side scoped derivation, not a blind audit or a whole-problem proof.

Terminal verdict for the original fixed-plane obstacle problem: **CHECKPOINT**.
The new auxiliary implication tested below is false, by the exact analytic
counterexample proved here. No whole-problem verifier was called.

## 1. Scope and the new implication

Fix the original arbitrary k>0. Write

\[
 E_k\mu(z)=\langle\mu(\omega),e^{ikz\cdot\omega}\rangle,
 \qquad \mu\in\mathcal D'(S^2),\quad z\in\mathbb C^3.
\]

The pairing is complex linear. A distribution-Herglotz field means a field in
the range of this map, without an L2-density restriction. The original incident
plane is exactly p_d=E_k delta_d. The parameter t used below is auxiliary.

The candidate implication attacked is:

> A real-analytic map I into C-infinity-loc(R3), consisting at every real
> parameter of distribution-Herglotz Helmholtz fields, has a
> distribution-Herglotz second Taylor jet at zero, or admits one locally common
> finite-order bound on its representing distributions.

Both conclusions fail, even when I is jointly entire in the parameter and the
complex spatial variables. We also prove analytic regularization for every
geometrically bounded regular-wave coefficient sequence. An endpoint-preserving
version connects arbitrary fixed distribution-Herglotz U0 to the exact
coefficient-one plane p_d while retaining a prescribed entire second jet.
This supplies no obstacle pair and no equality of scattering data.

## 2. Independently checked content of supplied M51 items 1--4

The actual proofs, rather than the pending-verification statement, were read.
The checks are as follows.

1. **Tempered range.** If a global Helmholtz solution v is tempered, its Fourier
   transform T satisfies (|xi|2-k2)T=0. Division off the sphere gives its support
   on |xi|=k. In a collar, every smooth function vanishing on that sphere is
   (|xi|2-k2) times a smooth function. Therefore T annihilates the full ideal of
   functions vanishing on the sphere, not merely functions supported off it.
   It factors through restriction to the sphere and hence has no normal
   derivatives. Fourier inversion gives v=E_k mu, with the harmless convention
   factor incorporated into mu. Conversely, the finite-order estimate for mu
   gives |E_k mu(z)| <= C(1+|z|)^M exp(k|Im z|), proving polynomial growth,
   temperedness, and holomorphy. Injectivity follows from Fourier inversion or
   the coefficient recovery below. This argument is sound for k>0.

2. **Smooth dyadic interpolation.** The supplied finite-wave approximants obey
   ||p_n-v||_n <= 2^(-n2). The locally finite dyadic partition has qth parameter
   derivatives O(|t|^-q), with active n=log_2(1/|t|)+O(1). Thus its weighted
   approximation error and every fixed derivative are smaller than every power
   of |t|. The extension at zero is indeed smooth and flat in every fixed local
   spatial seminorm. Multiplication by t2 gives the stated second jet.

3. **Density topology.** Strong distribution convergence is uniform on bounded
   sets of smooth exponential tests and their fixed spatial derivatives. Thus
   a strong twice-differentiable density curve would represent the field's
   second derivative. A common C^M-test-function bound for the normalized
   second corrections has a subsequential weak-star limit in (C^M)*, which
   would represent v. These arguments correctly exclude those two stronger
   properties when v is outside the range. M51 deliberately does not assert a
   bound for the unnormalized densities.

4. **Explicit escaping field.** At k=1,
   exp(i sqrt(2) x_1-x_3) solves the Helmholtz equation, because the bilinear
   square of (sqrt(2),0,i) is one. Its exponential growth on the negative
   x_3-axis excludes a distribution-Herglotz representation by item 1. Its
   regular-wave expansion is legitimate: r^l P_l(zeta dot x/r) is harmonic
   when zeta dot zeta=1; geometric bounds on its degree-l coefficients combine
   with the factorial regular-wave bound proved below. Thus the required
   finite approximants really exist.

No defect was found in these four specific arguments. This check does not
certify M51 item 5 or its entire accompanying dependency chain.

## 3. Elementary harmonic estimates and coefficient recovery

Take a real orthonormal basis Y_lm of degree-l spherical harmonics for surface
measure on S2; there are 2l+1 basis elements. Let H_lm be its homogeneous
harmonic extension, H_lm(r omega)=r^l Y_lm(omega). Define regular waves directly
by

\[
 W_{lm}(z)={1\over4\pi i^l}
              \int_{S^2}e^{ikz\cdot\omega}Y_{lm}(\omega)\,d\omega.
 \tag{3.1}
\]

They equal j_l(kr)Y_lm(theta) on real space in the usual normalization, but the
proofs below use the integral definition and do not require a Bessel
asymptotic. Each W_lm is entire and solves (Delta+k2)W_lm=0.

### Lemma 3.1: factorial local-field bound

For every R>=0 and |z|<=R,

\[
 |W_{lm}(z)|\le {e^{kR}\over\sqrt{4\pi}}
                         {(kR)^l\over l!}.
 \tag{3.2}
\]

Proof. The restriction to S2 of every polynomial of degree below l is
orthogonal to Y_lm. Subtract the first l terms of the exponential series in
(3.1). Cauchy--Schwarz gives integral |Y_lm| <= sqrt(4pi), while
sum_{n>=l} a^n/n! <= a^l e^a/l! for a>=0. These are exactly (3.2).
Every spatial derivative has the same summability consequences by Cauchy's
estimate on a slightly larger complex ball. At z=0 the interpretation for l=0
is the usual zeroth Taylor term. QED.

### Lemma 3.2: polynomial distribution coefficients

For each fixed M there is a constant C_M, independent of l,m, such that

\[
 \|Y_{lm}\|_{C^M(S^2)}\le C_M(1+l)^{M+1/2}.
 \tag{3.3}
\]

Consequently, if |mu(phi)|<=C||phi||_{C^M}, then
|mu(Y_lm)|<=C C_M(1+l)^(M+1/2).

Proof. On the degree-l space the diagonal of the orthogonal projection kernel
is constant by rotations; its integral is the dimension 2l+1. Thus
||f||infinity <= sqrt((2l+1)/(4pi))||f||2 on that space. Let X_1,X_2,X_3 be
the infinitesimal rotation fields. They preserve degree l and satisfy
sum_i ||X_i f||2^2=l(l+1)||f||2^2. Therefore each X_i has operator norm at most
sqrt(l(l+1)) there. Iterate and use the preceding evaluation bound. On finitely
many sphere charts these rotation fields span the tangent bundle with bounded
smooth coefficients, giving equivalence with fixed C^M norms and hence (3.3).
The distribution conclusion is immediate. QED.

Rapidly decreasing coefficients give a smooth density: (3.3), the multiplicity
2l+1, and the Weierstrass test show convergence of all derivative series.

### Lemma 3.3: recovery of the representing coefficients

If v=sum_lm a_lm W_lm converges with every derivative on complex compacts and
v=E_k mu, then necessarily

\[
 \langle\mu,Y_{lm}\rangle={a_{lm}\over4\pi i^l}.
 \tag{3.4}
\]

Proof. Apply the constant-coefficient differential operator H_lm(partial_z) at
z=0. Direct differentiation gives

\[
 H_{lm}(\partial)E_k\mu(0)=(ik)^l\langle\mu,Y_{lm}\rangle.
\]

For W_ns the same expression is (ik)^l/(4pi i^n) times
integral Y_lm Y_ns, hence is zero unless (n,s)=(l,m). Termwise
differentiation in the convergent series proves (3.4), since k>0. The harmonic
expansion of a smooth function converges in C-infinity (successive integration
by parts with the spherical Laplacian gives rapid coefficients), so these
coefficients also determine a distribution uniquely. QED.

## 4. General analytic regularization lemmas

These are exact local-field statements, independent of any obstacle or M47.

### Lemma 4.1: subexponential coefficients

Assume that for every eta>0 there is C_eta such that

\[
 \max_m|a_{lm}|\le C_\eta e^{\eta l},\qquad l\ge0.
 \tag{4.1}
\]

Define

\[
 V(t,z)=\sum_{l,m}a_{lm}e^{-lt^2}W_{lm}(z).
 \tag{4.2}
\]

Then V is jointly entire in (t,z) in C x C3. For every real t!=0 it is the
extension of a smooth density, and V(0)=v=sum a_lm W_lm.

Proof. On |t|<=T and |z|<=R, (3.2) bounds the absolute series by a constant
times

\[
 \sum_{l\ge0}(2l+1)
       {(kR e^{T^2+1})^l\over l!},
\]

where (4.1) with eta=1 suffices for convergence. Thus the sum is jointly
entire with all derivatives. For real t!=0 choose eta=t2/2. The candidate
density coefficients (4pi i^l)^-1 a_lm exp(-lt2) decrease exponentially, so
Lemma 3.2 gives a smooth density and its integral equals V. QED.

### Lemma 4.2: geometrically bounded coefficients

Assume instead |a_lm|<=CB^l for some finite C,B>0. Put q_l=l log(l+1), with
q_0=0, and

\[
 V(t,z)=\sum_{l,m}a_{lm}e^{-q_l t^2}W_{lm}(z).
 \tag{4.3}
\]

Then V is holomorphic on

\[
 \{t\in\mathbb C: \mathop{\rm Re}(t^2)>-1\}\times\mathbb C^3.
 \tag{4.4}
\]

In particular it is holomorphic on the full strip |Im t|<1 and is real
analytic in the local smooth-field topology for every real t. It has V(0)=v,
and every real t!=0 has a smooth spherical density.

Proof. On a compact subset of (4.4), let delta=1+min Re(t2)>0. Lemma 3.1
bounds the degree-l sum by a constant times

\[
 (2l+1){(BkR)^l\over l!}
                  e^{(1-\delta)l\log(l+1)}.
 \tag{4.5}
\]

Its logarithm is -delta l log l+O(l+log l), using
log(l!)=l log l-l+O(log(l+1)). It is summable. Normal convergence and Cauchy
estimates yield joint holomorphy and all local spatial derivatives. For fixed
nonzero real t the density coefficients are bounded by a constant times
exp(l log B-t2 l log(l+1)); they decrease faster than every power of l.
Lemma 3.2 supplies their smooth sum. QED.

### Lemma 4.3: prescribed jets and a coefficient-one endpoint

Let V be either construction above, and let U0=E_k mu0 and p=E_k mup be fixed
distribution-Herglotz fields. Then

\[
 I(t)=(1-t)U_0+tp+t^2V(t)
 \tag{4.6}
\]

is analytic in the stated parameter domain, is distribution-Herglotz for every
real t, and satisfies I(0)=U0, I'(0)=p-U0, I''(0)=2v. Moreover

\[
 I(t)-[(1-t)U_0+tp+t^2v]=O(t^4)
 \tag{4.7}
\]

in every fixed local spatial seminorm. The endpoint-preserving variant

\[
 I_{\rm end}(t)=(1-t)U_0+tp+t^2(1-t)V(t)
 \tag{4.8}
\]

has the same value, first derivative and second derivative at zero, and
I_end(1)=p exactly. Its difference from
(1-t)U0+tp+t2(1-t)v is O(t4). Taking p=p_d retains the exact original k,d and
coefficient one at t=1.

Proof. V is even and analytic, so V(t)=v+O(t2) in all the seminorms. The
formulas and their jets follow. For real t!=0 the correction has a smooth
density by Lemma 4.1 or 4.2; at t=0 the correction is zero. Multiplication by
1-t gives the exact endpoint. QED.

The remainder is not claimed flat. A nonzero analytic remainder cannot be flat
at an interior parameter. The smooth finite-harmonic interpolation in M51 and
the smooth infinite-harmonic densities here are different constructions.

## 5. Main scoped counterexample theorem

### Statement

For every fixed k>0 there exists a jointly entire function J(t,z) on C x C3
whose real spatial restrictions solve the Helmholtz equation, such that:

* every J(t,.) for real t is distribution-Herglotz, and for t!=0 has a smooth
  density;
* J(0)=J'(0)=0, but J''(0) is not distribution-Herglotz;
* there are no M,C,epsilon>0 for which the unique representing densities mu_t
  satisfy |mu_t(phi)|<=C||phi||C^M for all |t|<epsilon and all smooth phi.

The same failure can be superposed on the affine path from any fixed U0 to the
original coefficient-one p_d, or on the endpoint-preserving path (4.8).

### Proof

Choose one real normalized harmonic Y_l at each l>=1, and its corresponding
W_l from (3.1). Set

\[
 v(z)=\sum_{l\ge1}e^{\sqrt l}W_l(z),\qquad
 J(t,z)=t^2\sum_{l\ge1}e^{\sqrt l-lt^2}W_l(z).
 \tag{5.1}
\]

The coefficients e^(sqrt l) satisfy (4.1). Lemma 4.1 proves joint entireness,
the Helmholtz equation, and smooth-density membership for each real t!=0. At
t=0 the field is zero and has zero density. Differentiating the normally
convergent series gives J''(0)=2v.

If v=E_k mu, Lemma 3.3 would require

\[
 |\langle\mu,Y_l\rangle|={e^{\sqrt l}\over4\pi}.
 \tag{5.2}
\]

Every distribution on the compact sphere has a finite C^M bound, so Lemma 3.2
contradicts (5.2). Thus v and 2v have no distribution representation.

For real t!=0 the density of J is explicitly

\[
 \mu_t(\omega)=\sum_{l\ge1}
       {t^2 e^{\sqrt l-lt^2}\over4\pi i^l}Y_l(\omega).
 \tag{5.3}
\]

This is a smooth density, but its family has no common finite-order bound.
Indeed take t_l=l^(-1/2), which tends to zero. Orthogonality gives

\[
 |\langle\mu_{t_l},Y_l\rangle|
                   ={e^{\sqrt l}\over4\pi e\,l}.
 \tag{5.4}
\]

If a common C^M bound existed, the right side would be at most
C C_M(1+l)^(M+1/2), impossible. This disproves common control even for the
unnormalized densities of J, a stronger conclusion for this example than the
normalized statement in M51.

Adding (1-t)U0+tp_d cannot repair the second jet. Nor can it repair the common
distribution bound: the added densities are bounded by one fixed finite-order
seminorm on a compact t interval, and subtraction would give the forbidden
bound on (5.3). For (4.8), the coefficient in (5.4) acquires 1-t_l, which is
bounded below by 1/2 for sufficiently large l. The same contradiction works,
while the field at t=1 is exactly p_d. QED.

The membership hypothesis here concerns real parameters. At nonreal
parameters the entire field need not be distribution-Herglotz. The proof makes
no claim about a holomorphic family already taking values in D'(S2), which is
a strictly stronger premise.

## 6. What the supplied actual second correction does and does not establish

The relevant accompanying M47 subsection 4 in M51_COMPLETE gives

\[
 |A_{lm}|\le C H^l,\qquad |B_{lm}|\le C H^l/(l!)^2,
 \qquad v_2=\sum(A_{lm}+iB_{lm})W_{lm}.
 \tag{6.1}
\]

The displayed derivation uses a factorial trace/load bound, fixed-radius
Bessel estimates, a lower bound on the two-radius determinant, and finitely
many exceptional degrees. Algebraically, its bound D_l/l!<=2^l, with
D_l=(2l-1)!!, does give the stated geometric growth. It does **not** give
subexponential coefficients in the sense of (4.1). This report has not audited
all upstream coefficient certificates and Bessel-symbol dependencies, so it
does not promote (6.1) or the physical M47 theorem as an accepted premise.

Conditionally on precisely that supplied geometric coefficient bound,
Lemma 4.2 nevertheless applies, so no subexponential upgrade is necessary.
It gives an analytic pointwise distribution-Herglotz path with the actual v2
as its second jet, and with the exact p_d endpoint if (4.8) is used. Whether
this particular v2 is non-tempered is not needed for the regularization lemma
and is not established here.

There is also an elementary conditional scattering transfer: if a family of
the supplied graphs has uniformly bounded trace-to-far-field maps in the
fixed norms used, changing the incident by O(t4) on a compact containing the
graphs changes each scattered far field by O(t4). This follows directly by
linearity, the trace estimate and the uniform operator bound. Thus an existing
O(t3) difference under the corresponding polynomial incident remains O(t3)
under (4.6) or (4.8). This implication requires the actual graph and operator
hypotheses; it proves neither their continuation to t=1 nor exact equality at
any nonzero parameter.

## 7. Literature, definitions, and applicability boundary

Primary source read locally: J. A. Barcelo, M. Folch-Gabayet, T. Luque,
S. Perez-Esteva and M. C. Vilela, *The Fourier extension operator of
distributions in Sobolev spaces of the sphere and the Helmholtz equation*.
paper_id=BarceloEtAl2020; arXiv_id=2004.01508v1;
theorem_id=equations (21)--(22), with context equation (7), Subsection 1.1.
URL: https://arxiv.org/abs/2004.01508.

The full coefficient statement is: for real orthonormal spherical harmonics
Y_lj on S^(d-1), each sphere distribution has the unique weak-star expansion
sum fhat_lj Y_lj with |fhat_lj|<=C(1+l)^N for some C,N, and conversely every
such polynomially bounded sequence defines a sphere distribution. Smooth
functions have coefficients decreasing faster than every polynomial. Here the
sphere is compact, distributions are the continuous dual of C-infinity, and
pairings with real harmonics match our complex-linear convention.

The article's extension uses exp(-i x dot xi), k=1. Reflection of the density
and the change x -> kx give our plus-sign and fixed-k convention; no obstacle
or original incidence is transformed in this use of notation. The paper uses
"Herglotz" without a qualifier for L2 densities, whereas this report expressly
uses distribution-Herglotz for the full distribution range.

Equations (21)--(22) are background corroboration; Lemmas 3.2--3.3 rederive the
specific coefficient facts used in the counterexample. Corollary 1.11 and its
proof were also read: it identifies distribution extensions by existence of a
polynomially weighted real-space mean-square bound. Its proof passes through
the union of negative Sobolev spaces and Propositions 1.9--1.10. Those weighted
estimates and their dependencies are not used in this proof. None of this
literature supplies a common parameter bound merely from pointwise membership.

Native theorem searches were run for the analytic-family implication and for
the spherical coefficient statement. The first returned arXiv:1503.00995,
Proposition 0.1, which already assumes a distribution-valued holomorphic family.
That stronger premise is exactly what is absent here; its result was not
imported. The remaining results were not close enough to use. The local primary
source above was then downloaded and its relevant definitions, coefficient
statement and corollary proof read. Real search records are in new native
memory, with a concise source log in the owned subdirectory.

## 8. Exact limitation and first open arrow

The new counterexample and regularization lemmas are exact infinite-series
arguments, not numerical observations. They are scoped author-side results
awaiting any controller-requested fresh scoped review. They do not constitute
the original theorem, so the whole-problem proof verifier was not invoked.

The original fixed k,d, coefficient-one plane, full complex far-field equality,
and complete obstacle admissibility requirements remain unchanged. The first
open arrow for this auxiliary route is:

> Analytic auxiliary incident/finite-order matching data -> an exact physical
> pair of distinct admissible obstacles with equal far fields for p_d.

The proved analytic incident endpoint does not supply that arrow. In
particular, neither convergence of an all-order graph construction nor its
admissible continuation to the coefficient-one endpoint has been proved here.

## 9. Reproduction and exposure

Reproduction requires no executable approximation: choose real normalized
spherical harmonics, use the integral definition (3.1), and check the exact
majorants (3.2), (4.5), and coefficient identity (5.4). These prove every new
analytic and distribution assertion without truncation. The only downloaded
file is mathematical primary literature under the new reference directory.

Only new second-pass output/reference/memory/log directories were written.
No old byte was edited; no install, Git, B-device, Goal, publication, or
whole-problem verifier action was performed.

Exposure disclosure: an initial Get-Content -Raw call addressed the entire
supplied M51_COMPLETE.md, and its tool output was truncated. This exposed the
top M51 proof, the explicit escape example, and parts of the accompanying
M47 material beyond the intended bounded range. Subsequent reads were limited
to the first 196 lines and the coefficient/load and entire-split portions
around lines 206--420, plus a heading search. This is history-aware research,
not a blind or full-dependency audit. No running or completed verification
report was used as a mathematical premise.

---

<!-- source packet: FORMAL_EXTENSION_ATTACK.md; SHA256 0df4261b47058a1e82128178be44b4d324504f231e7c2ec7946f6302130b7566 -->

# Formal extension of the two-boundary construction, and the convergence obstruction

RH_MODE = RETHLAS_ONLY. Problem id: `relay001/continuation_009_second_pass`.
This is a complete scoped candidate argument for a separate fresh check. It does not resolve either original alternative. No whole-problem verifier has been invoked.

## Why this is a further original-target attempt

The retained phase proof is already present in the supplied references. Repeating it does not advance the original problem. The optional M51 bundle instead exhibits a finite-order auxiliary continuation from a dipole incident field towards a plane wave. The question tested here is whether its finite-order solvability can be continued, and whether that supplies an exact pair for the fixed plane wave. The new calculation removes every finite-order *formal* resonance obstruction under explicit seed hypotheses. A separate exact example then shows why even entire Helmholtz coefficients do not justify the global analytic realization needed by this route.

Only the main M51 argument and the relevant embedded M47 second-order/first-order material were inspected. The full upstream certificate chain was not independently rerun. In particular, this packet does not assert that an optional seed has passed a fresh check. The recursion theorem is stated for any seed satisfying the explicit hypotheses below; application to that supplied seed remains conditional.

## Definitions and exact source boundary

All calculations through the formal theorem use auxiliary frequency 1. Put `r=|x|`, `theta=x/r`, `Psi(theta)=theta_x+i theta_y`, and `U_0=j_1(r)Psi`. Let a and b be the first two positive zeros of the spherical Bessel function j_1. Write

`kappa_R=j_1'(R)=cos R`, for R=a,b,

`tau=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b)`.

Both kappas and tau are nonzero. Here `j_l=sqrt(pi/(2r))J_(l+1/2)`, `y_l=sqrt(pi/(2r))Y_(l+1/2)`, and `h_l=j_l+i y_l`. The Y_lm below are an orthonormal complex spherical-harmonic basis; P_1 is the orthogonal degree-one projection. These are ordinary spherical waves, not a new convention for Herglotz densities or for physical incidence.

Let A be the class of sphere functions whose coefficients satisfy

`|F_lm| <= C B^l/l!` for some finite C,B, uniformly in m.

Constants may depend on F. A is closed under conjugation, finite products, and differentiation by the sphere's infinitesimal rotation fields. Arbitrary smooth-coefficient differential operators are not asserted to preserve A. To verify the product assertion, expand both factors, use the bound `||Y_lm||_infinity <= sqrt((2l+1)/(4pi))`, and use the fact that a product of degrees l and j has no harmonic degree larger than l+j. The coefficient of degree n is bounded by

`C sum_(s>=n) (1+s)^M (B_1+B_2)^s/s! <= C' H^n/n!`.

The finitely many indices, multiplicities, and polynomial factors are absorbed in M and H. Rotation differentiation has polynomial spectral growth and hence the same bound with a larger H. Functions in A are real analytic; real-valued ones are permitted as graph coefficients.

Two standard primary-reference formulas are used with their exact scope:

* paper_id `NIST_DLMF_10_19`; theorem_id `10.19.1–10.19.2`, fixed nonzero argument and positive real order tending to infinity; arXiv id: not applicable. For fixed z, `J_nu(z) ~ (2pi nu)^(-1/2)(ez/(2nu))^nu` and `Y_nu(z) ~ -(2/(pi nu))^(1/2)(ez/(2nu))^(-nu)`. At our fixed positive R, the definitions above and Stirling give `j_l(R) ~ R^l/(2l+1)!!` and `y_l(R) ~ -(2l-1)!! R^(-l-1)`. The section's derivation notes reduce these to the defining series, connection formulas and Stirling. This is large *order*, not large argument. [Source](https://dlmf.nist.gov/10.19).
* paper_id `NIST_DLMF_10_49`; theorem_id `10.49.17–10.49.18`; arXiv id: not applicable. For integer l>=0 and z!=0,
  `j_l(z)^2+y_l(z)^2 = sum_(m=0)^l [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] z^(-2m-2)`.
  We use it only at positive real r, where the left side is `|h_l(r)|^2`. A derivation is also given below. [Source](https://dlmf.nist.gov/10.49).

The downloaded HTML and extracted mathematical text are in the new `lead_sources` reference directory. No unexamined numerical tail certificate is used in the shell argument.

# lemma lem:shell_resonances

## statement

`Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a)` vanishes exactly for l=1. For all sufficiently large l,

`|Delta_l| >= (b/a)^l/[8a(2l+1)]`.

## proof

Write a=pi+delta_1 and b=2pi+delta_2, where `0<delta_i<pi/2`. The root equation is `tan(delta_i)=i pi+delta_i`. The strictly increasing function `tan delta-delta` gives delta_2>delta_1. Consequently `pi<b-a<3pi/2`.

The Wronskian is `j_l y_l'-j_l' y_l=1/r^2`. Since h_l never vanishes for positive real r, it has a continuous phase alpha_l with

`alpha_l'(r)=1/(r^2 |h_l(r)|^2)>0`.

For completeness the finite square formula above can be reconstructed without a numerical calculation. The spherical-Hankel recurrence gives `r h_l(r)=(-i)^(l+1)e^(ir)` times a polynomial in `i/r` of degree l, with real coefficients and constant 1. Its modulus square W is therefore an even polynomial in 1/r with constant 1. The radial equation for z=r h_l is `z''+(1-l(l+1)/r^2)z=0`; thus

`W'''+4(1-l(l+1)/r^2)W'+4l(l+1)W/r^3=0`.

Equating coefficients in `W=sum c_m r^(-2m)` yields

`c_0=1`, `c_(m+1)/c_m=(2m+1)(l(l+1)-m(m+1))/(2(m+1))`,

which gives exactly the displayed positive coefficients, terminating at m=l. They strictly increase with l when m>=1. Hence alpha_l'<alpha_1' for every l>=2. The increment of alpha_1 between a and b is a positive integer multiple of pi since h_1 is purely imaginary at both roots. It is less than `b-a<3pi/2`, so is pi. All increments for l>=2 are strictly between zero and pi. For l=0 the increment is b-a, strictly between pi and 3pi/2. A determinant vanishes exactly when the corresponding increment is an integer multiple of pi. This proves the first assertion for every degree.

For the tail, set D_l=(2l-1)!! and E_l=(2l+1)!!. The stated fixed-radius asymptotics put each normalized absolute value within [1/2,2] for large l, at both radii. Then

`|j_l(a)y_l(b)|/|j_l(b)y_l(a)| <= 16(a/b)^(2l+1) < 1/2`.

The second term has magnitude at least `(b/a)^l/[4a(2l+1)]`. Subtracting the first leaves the asserted lower bound. The finitely many remaining nonzero determinants require no uniform numerical estimate. ∎

# lemma lem:real_quadratic_correction

## statement

The image of the real quadratic functions h under `h -> P_1(Psi h)` is exactly the real hyperplane

`{c_x theta_x+c_y theta_y+c_z theta_z : Im(c_x-i c_y)=0}`.

An explicit right inverse is available.

## proof

For `h=theta^T A theta`, A a real symmetric matrix, the sphere fourth-moment identity gives

`P_1(Psi h) = [((tr A)I+2A)(e_x+i e_y)/5] dot theta`.

The equality of the off-diagonal real matrix entries forces `Im c_x=Re c_y`. Conversely, for c with this equality, form a real symmetric M by

`M_xx=Re c_x`, `M_xy=Im c_x=Re c_y`, `M_yy=Im c_y`,

`M_xz=Re c_z`, `M_yz=Im c_z`, `M_zz=0`.

Take `A=(5M-(tr M)I)/2`. Its trace is tr M, so `((tr A)I+2A)/5=M`, and the displayed projection is the prescribed c. This also proves the necessity. The script `lead_exact_checks.py` independently integrates the sphere monomials with exact rational arithmetic on a five-element basis; it agrees with this calculation. That finite check does not certify the subsequent infinite-dimensional argument. ∎

# lemma lem:two_trace_extension

## statement

If F_a,F_b belong to A and `P_1(F_b-tau F_a)=0`, there is a Helmholtz solution U=v+s on R^3\{0}, where v extends to an entire Helmholtz function and s is outgoing, with U(R theta)=F_R(theta). Its traces and every finite radial derivative on every fixed positive radius belong to A.

## proof

For l!=1 solve exactly

`A_lm=(F_a,lm y_l(b)-F_b,lm y_l(a))/Delta_l`,

`B_lm=(j_l(a)F_b,lm-j_l(b)F_a,lm)/Delta_l`.

For l=1 take A_1m=0 and B_1m=F_a,1m/y_1(a). The compatibility gives the outer trace. Lemma shell_resonances and its asymptotic estimates imply, after enlarging a finite constant H,

`|A_lm| <= C H^l`, `|B_lm| <= C H^l/(l!)^2`.

For example the large term y_l(a) in the numerator for A is at most `2D_l a^(-l-1)`; division by Delta and multiplication by the factorial trace coefficient gives a geometric bound since `D_l/l! <= 2^l`. For B use `E_l=(2l+1)D_l`, `D_l>=l!`, and the same bound. Finite degrees are harmless.

Now define

`v=sum_(l,m) (A_lm+i B_lm)j_l(r)Y_lm(theta)`,

`s=sum_(l,m) (-i B_lm)h_l(r)Y_lm(theta)`.

Regular spherical waves on each fixed complex spatial compact have a bound `C_K^l/l!` times a polynomial in l, as follows from their plane-wave integral and cancellation of Taylor terms of degree below l. Thus the series for v converges with all derivatives on every complex compact. At every fixed r>0, the outgoing series and all its radial/spherical derivatives converge by the factorial coefficient estimates and the fixed-radius Bessel estimates. The estimates are locally uniform on positive radial annuli; derivative estimates follow as well from the Bessel recurrences. Consequently U is Helmholtz there and its traces lie in A.

The outgoing assertion does not require an unjustified interchange of an r->infinity limit. On any fixed sphere, s has smooth data. Its harmonic series is the separated-variable solution of the unique outgoing exterior Dirichlet problem with those data: `s_lm(r)=s_lm(R)h_l(r)/h_l(R)`. Therefore the sum agrees with that outgoing solution outside R. Finally `(A+iB)j-iB(j+iy)=Aj+By`, proving both traces. ∎

# theorem thm:formal_extension

## statement

Suppose a first-order auxiliary seed is given: real functions f_a,1 and f_b,1 in A, and U_1=v_1+s_1 of the type in the preceding lemma, such that

`U_1(R theta)+kappa_R Psi(theta) f_R,1(theta)=0`, for R=a,b.

Assume its traces and all finite radial derivatives at positive radii belong to A. Then it extends to formal sequences of real graph coefficients f_R,n in A and fields U_n=v_n+s_n of the same type, n>=2, for which the two formal boundary traces vanish at every order. One may choose f_b,n=0 and f_a,n real quadratic for every n>=2. For every finite N the polynomial truncations have boundary residual O(t^(N+1)) in every fixed smooth norm on the two compact surfaces. No convergence as N->infinity is asserted.

## proof

Inductively suppose coefficients through n-1 have been chosen. On the actual finite-order radial surfaces

`r=R+sum_(j=1)^(n-1) t^j f_R,j(theta)`,

the finite Helmholtz sum `U^<n=sum_(j=0)^(n-1)t^j U_j` has trace

`t^n Q_R,n(theta)+O(t^(n+1))`.

Its leading normal derivative is `kappa_R Psi` on the outer surface and the negative of that on the inner surface, with O(t) errors. The residual Q_R,n is a finite sum of products of graph coefficients and radial derivatives, hence belongs to A. For sufficiently small real t the surfaces are disjoint smooth real graphs and bound a shell avoiding the origin. The field is an actual smooth Helmholtz solution in that shell. Its current `Im(conj(U^<n) grad U^<n)` is divergence free exactly, not merely formally.

Integrating the flux, using that the surface area factor is R^2+O(t) and that the trace vanishes to order n, gives at the coefficient of t^n

`b^2 kappa_b Im integral_(S2) conj(Psi) Q_b,n = a^2 kappa_a Im integral_(S2) conj(Psi) Q_a,n`.

Indeed `Im(conj(Q)Psi)=-Im(conj(Psi)Q)`; the common minus sign cancels between the two sides. The gradient of U_0 is radial on the unperturbed zero spheres, so no leading tangential term has been omitted. Set `L=P_1(Q_b,n-tau Q_a,n)`. Since `integral conj(Psi)(c dot theta)=(4pi/3)(c_x-i c_y)`, the flux identity is exactly the hyperplane condition of real_quadratic_correction.

Choose its real quadratic right inverse h and put

`f_b,n=0`, `f_a,n=h/(tau kappa_a)`,

`F_R=-Q_R,n-kappa_R Psi f_R,n`.

Then

`P_1(F_b-tau F_a)=-L+P_1(Psi h)=0`.

Lemma two_trace_extension supplies U_n. Adding t^n U_n and the new graph terms cancels precisely the coefficient of order n; every lower coefficient is unchanged. This completes the induction. Smooth Taylor expansion on the compact shell gives the stated remainder for every finite N, with constants and a parameter interval allowed to depend on N. ∎

## What the theorem does and does not supply

The seed is an explicit hypothesis of a scoped theorem. The supplied optional M47 construction is a proposed way to meet it with `v_1=p-U_0`; its full upstream checks have not been certified here. The zero seed certainly meets it but gives only the undeformed auxiliary example, so it is not evidence for the original alternative B. In the nontrivial-seed application, even an eventual proof of every seed hypothesis would leave the original target unresolved.

For a fixed N, exterior Dirichlet well-posedness transfers these small boundary residuals to small far-field differences for the truncated auxiliary incidence: choose the two radial graphs as obstacles and use the same s^N as the approximate scattered field. The outgoing correction is bounded by its boundary data uniformly for small t after pulling back to fixed domains. This gives only O(t^(N+1)) equality, not exact equality. No such estimate is used as evidence of a physical pair in this packet.

The coefficient-one fixed plane wave is still missing. The formal incident field starts at U_0, not p. No convergent series, common parameter neighborhood for all spatial compacts, continuation to a plane-wave endpoint, or preservation of two distinct admissible boundaries along that continuation has been proved. Auxiliary normalization to k=1 is therefore not being used to claim an answer at the original k,d; no terminal pair exists to transform back.

# lemma lem:escaping_source_countertest

## statement

There are entire Helmholtz functions V_n at the original fixed k,d such that their formal power series is analytic on each fixed spatial compact for a sufficiently small, compact-dependent parameter range, but no positive common Taylor radius realizes the series as globally smooth entire Helmholtz fields. In particular, coefficientwise entire solvability does not imply the analytic realization needed by the formal-extension route.

## proof

Put z=x dot d and use the germ at t=0 of

`s(t,x)=sqrt(1+2tz+t^2|x|^2)`,

`F(t,x)=exp(ik(s(t,x)-1)/t)/s(t,x)`.

The apparent singularity at t=0 is removable on each fixed spatial compact and F(0,x)=exp(ikz). The Taylor coefficient V_n is a polynomial in x times exp(ikz): this follows by expanding s, `(s-1)/t`, the exponential and reciprocal at t=0. For each coefficient only finitely many polynomial operations occur. For positive small t and x near a fixed compact,

`F(t,x)=e^(-ik/t) exp(ik|x+d/t|)/(t|x+d/t|)`.

It solves Helmholtz away from `x=-d/t`. Differentiating the analytic germ in t proves `(Delta+k^2)V_n=0` on every spatial compact, hence globally; the polynomial-times-plane expression is entire.

The obstruction is explicit already on the axis. With x=z d and the branch at t=0, `s=1+tz`, and hence

`F(t,z d)=exp(ikz)/(1+tz)`, `V_n(z d)=(-z)^n exp(ikz)`.

On a compact containing z=-R, the Taylor radius is at most 1/R. Thus no positive common Taylor radius exists as R grows. Moreover, for each positive t the continued spatial germ has a genuine pole at `-d/t`: its numerator has nonzero limit there. Unique continuation prohibits replacing it by a globally smooth Helmholtz function agreeing with that germ. ∎

This is an auxiliary counterexample to a proposed inference, not an original counterexample. It has no obstacle pair, and at nonzero t it is deliberately not an admissible entire incident field. It rules out automatic *analytic Taylor realization* of these coefficients; it does not rule out smooth families with the same jets and flat modifications. Nor does it prove that the particular shell recursion diverges.

## Actual further attempt at convergence

The radial inverse above is well controlled for each angular degree at each fixed order. However its constants depend on the factorial type B of the load, and finite products can add such types. Iteration supplies C_n and B_n with no proved exponential bound in n on every spatial compact. A Banach analytic implicit-function theorem is therefore not justified in the global-entire function space used here. Restricting to a fixed ball would evade the precise incident-field condition of the target. Restricting to distribution-Herglotz jets would instead reinstate an extra hypothesis diagnosed by the separate topology packet. Neither move resolves the original problem.

The escaping-source example satisfies the coefficientwise entire and Helmholtz conditions yet violates the conclusion, so the omitted majorant is mathematically substantive. The present derivation does not establish any obstruction at a finite Taylor order once the seed is allowed general entire corrections. It moves the question to global analytic realization and endpoint admissibility; it does not silently declare them true.

## Verification, first open arrow, and reproducibility

The finite moment-map check passed in exact rational arithmetic; its source and real output are `lead_exact_checks.py` and `logs/.../lead_exact_checks.json`. The shell phase proof is analytic and checks all harmonic degrees without a finite numerical grid. An independent lane agent checked the flux sign, the moment-map right inverse, and the escaping-source example; that is a scoped mathematical review, not the fresh whole-problem service and not final certification.

The first unproved implication in this selected construction route is:

`formal auxiliary two-boundary solvability with order-dependent entire-field estimates => a convergent globally entire incident-field family with exact two-boundary zeros`.

Even after that implication, reaching the exact coefficient-one plane at the specified k,d and keeping two distinct admissible obstacles would remain separate terminal requirements. These are not additional assumptions inserted into the original theorem. Run the installed Python on `lead_exact_checks.py` to reproduce only its declared finite check and source extraction. No numerical output purports to verify any infinite-order or original-goal assertion.

Terminal verdict: **CHECKPOINT**.

---

# theorem thm:original_target

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof

No complete proof of alternative A or exact physical pair for alternative B has been obtained. The scoped arguments above do not resolve this statement. For the selected construction, the first open arrow is formal auxiliary two-boundary solvability with order-dependent entire-field estimates to a convergent globally entire incident-field family with exact two-boundary zeros. The subsequent coefficient-one plane endpoint and original obstacle admissibility requirements are also unproved. No extra hypothesis is being added to this original statement.
