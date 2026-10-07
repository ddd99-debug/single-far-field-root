# Exact primary-proof excerpt

Byte-bound full proof is PROOF.md, SHA256 b79891465333682491bf56095e0af4477662ca0910bdcb6339e94e0da28fb319. This excerpt contains the full true-port argument; the complete finite geometry follows as Component3 of that same proof. No new acceptance is asserted for an edited extract.


# Exact edged-port bridge and its obstruction

This is a complete scoped addition to the nested shared-smooth-wall theorem T. It proves emptiness of a physically specified full relation intersection, not merely a formula for an interface operator. All materials have positive final dimensions. Interior resonances are allowed. Constants in this text are for each fixed geometry; none is asserted uniform under degeneration.

## P1. Partition hypotheses and the true port

Let D1,D2 satisfy T's smooth, bounded, nonempty, connected material and connected exterior hypotheses. Assume D1 is a proper subset of D2, and their boundaries share an open patch. Choose a sphere Σ=∂Bσ such that the two materials agree in a neighborhood of the closed exterior of Bσ. The sphere meets their common material boundary transversely. Require that Ωj=Bσ\cl(Dj) and E=(R³\cl(Bσ))\cl(Dj) are connected Lipschitz domains (E is unbounded), as in the explicit connector family below. The actual open fluid port is S=Σ\cl(Dj); its edge is the smooth curve Γ=Σ∩∂Dj. Material crosses Σ, so S is not the whole sphere. Let Wj=∂Ωj\S be all physical interior walls, and WE=∂E\S all physical exterior walls. Equalities at an edge are understood through energy traces.

Put Vj={u∈H¹(Ωj):Tr u=0 on Wj} and X=TrS Vj with the quotient norm inf||u||H¹. The common collar identifies the two X spaces and the exterior collar trace space, with equivalent norms: multiply a lift by a smooth cutoff supported in the common collar and transfer it. The trace kernel is H₀¹(Ωj). Since the kernel is closed, its orthogonal complement in Vj provides a bounded linear lift Rj:X→Vj.

The trace theorem used here is the energy trace/lifting theorem for a bounded Lipschitz domain: Tr:H¹(Ω)→H^(1/2)(∂Ω) is bounded and onto, admits a bounded right inverse, and has kernel H₀¹(Ω). Here H^(1/2) is defined by local Lipschitz charts and the Slobodeckij norm. On a half-space its proof follows by tangential Fourier transform (the minimal extension has multiplier exp(−t(1+|ξ|²)^(1/2))); a Lipschitz graph is flattened by its bi-Lipschitz coordinate map, and a finite partition of unity supplies the domain statement and right inverse. The zero-trace kernel follows by extension by zero and approximation away from the boundary. Thus no spectral invertibility is part of this theorem.

Specifically X is the set of v∈H^(1/2)(S) whose extension by zero across Γ belongs to H^(1/2) on the whole partition boundary. It is equivalently the space often denoted H₀₀^(1/2)(S), with squared quotient norm equivalent to

    ||v||H^(1/2)(S)² + ∫S |v(x)|² / distS(x,Γ) dS(x).

To verify the extra term, flatten a boundary edge to two half-planes in a bi-Lipschitz chart. The cross term in the zero-extension seminorm is twice ∫S|v(x)|²∫W|x−y|^(−3)dy dx. When t=dist(x,Γ) is small, the inner integral is comparable to 1/t: rescale the two boundary coordinates by t and integrate over the opposite half-plane. The same-face term is the H^(1/2)(S) seminorm; away from Γ the additional term is bounded by the L² norm. Partition of unity proves the assertion. The very same calculation on Σ shows that extension of v by zero onto the material cap lies in H^(1/2)(Σ). This identification does not multiply an arbitrary whole-sphere trace by an indicator. For example a nonzero constant up to Γ fails the displayed integral.

## P2. Full interior Cauchy relations

Set aj(u,w)=∫Ωj(∇u·∇bar(w)−k²u bar(w)). Use antidual pairing linear in the conormal and conjugate-linear in the test trace. Define

    Cj={(v,η)∈X×X*: ∃u∈Vj, TrS u=v,
         aj(u,z)=0 for every z∈H₀¹(Ωj),
         <η,φ>=aj(u,Rjφ) for every φ∈X}.

This is independent of the lift: two lifts differ by a zero-boundary test function. Let Hj={h∈H₀¹(Ωj):aj(h,z)=0 for every z∈H₀¹(Ωj)} be the entire Dirichlet eigenspace at k²; put <Njh,φ>=aj(h,Rjφ). The compact embedding H₀¹→L² and coercivity after adding a sufficiently large positive L² term give the Fredholm alternative for aj. Writing u=Rjv+z gives exactly

    dom Cj={v∈X: <Njh,v>=0 for every h∈Hj}.

Indeed compatibility is aj(Rjv,h)=0, the conjugate of the displayed equation. If it holds, the Fredholm alternative produces z, and all solutions differ by Hj. Choose the unique solution u_j^0(v) L²-orthogonal to Hj. If Λj^reg v is its conormal, then

    Cj={(v,Λj^reg v+Njh):v∈dom Cj, h∈Hj}.

All multiplicities are retained. Nj is injective here: zero Dirichlet and conormal on any open smooth part of S permit extension by zero across that part as a weak Helmholtz solution; interior analyticity and connectedness of Ωj force h=0. Thus these zero-port-trace modes carry real conormal degrees of freedom. Deleting them changes the relation. No uniform inverse bound has been invoked.

For comparison with an external source, Behrndt–ter Elst, *Dirichlet-to-Neumann maps on bounded Lipschitz domains*, JDE259(2015),5903–5926, paper_id=BehrndtTerElst2015, arXiv=1403.3167, Proposition4.1 and Lemma4.2, https://arxiv.org/abs/1403.3167, establish the following full-boundary statement for L=−Δ+V with real V∈L∞ on a bounded Lipschitz domain: the domain of the Dirichlet-to-Neumann relation at λ is the annihilator of the normal traces of ker(AD−λ), and its multivalued part consists of those normal traces. It is single-valued exactly off the Dirichlet point spectrum. Their weak conormals and proofs were read. The partial-port statement above has been proved separately from its energy lift; it is not an indicator restriction of that full-boundary relation.

## P3. The exterior relation carries the actual plane wave

For absolute clarity one can define the affine exterior Cauchy relation directly:

    Ep={(v,η): ∃U with H¹ energy on every bounded boundary collar of E,
          U∈H¹loc(E), (Δ+k²)U=0,
          TrS U=v, TrWE U=0, U−p outgoing, η=∂nE U|S}.

Here p=exp(ik d·x) with coefficient one, and the conormal is defined by weak Green's formula using compactly supported lifts in a collar. The displayed boundary-collar H¹ requirement is part of the energy solution class; interior-only H¹loc(E) without that requirement is not intended. This definition is sufficient for the gluing and emptiness theorem below and assumes no inverse at all.

For this Lipschitz, connected exterior, it also has the familiar affine-graph description Ep={(v,ηp+ΛE^+v):v∈X}. In detail let bp be the exterior solution with trace zero on S and WE and bp−p outgoing; let zv be the outgoing solution with trace v on S and zero on WE. Put ηp=∂nE bp|S, ΛE^+v=∂nE zv|S. Then U=bp+zv. These are fixed-geometry exterior Dirichlet solves, not interior Dirichlet inverses.

Here is a variational justification of the stated exterior solvability. Truncate E by a large sphere ∂BR containing the material and impose the exact outgoing sphere operator TR on the scattered field. Its spherical harmonic multipliers are k h_l^(1)'(kR)/h_l^(1)(kR); the denominators have no positive real zero because the Wronskian of real spherical Bessel j_l,y_l is nonzero. Their large-l expansion is −(l+1)/R+O((l+1)^−1). Consequently TR differs compactly, as H^(1/2)→H^(−1/2), from the Laplace decaying operator with multipliers −(l+1)/R: finite-rank angular truncations converge in this operator norm for the difference. The variational form ∫(∇u∇barw−k²u barw)−<TRu,w> is coercive after an L² shift modulo this compact boundary term. Rellich compactness and the trace theorem give a Fredholm operator of index zero. Nonzero prescribed boundary data have an H¹ lift, supported away from the outer sphere; for bp use scattered boundary data −p on the whole artificial/material boundary. In the homogeneous kernel, the imaginary part of Green's identity gives zero outgoing far field, since each exterior harmonic flux is nonnegative and the complete flux equals k||f||²/(16π²). All-mode Rellich and connected continuation then give u=0. Fredholm index zero proves existence and boundedness for the fixed domain. Reconstructing the outgoing field outside ∂BR yields the asserted exterior solutions. No constant here is used uniformly over connector sizes.

Only zv and bp−p are outgoing. The load ηp is not adjustable and is not zero: otherwise bp has zero Cauchy data on an open smooth subset of S, hence by local zero extension and continuation bp=0 in E, contradicting bp=p+O(r^−1). For the outward normal of E (toward Bσ on S), Green's formula gives

    Im <ΛE^+v,v>=−k||f_zv||²L²(S²)/(16π²).

The flux constant follows by substituting zv=e^(ikr)f_zv/(4πr)+O(r^−2). This response contains the entire common remote body, every connector wall, and all angular modes.

## P4. Exact gluing, including the circular edge

The following system is equivalent to two actual same-data fields:

    ∃v∈X, η∈X*: (v,η)∈Ep and (v,−η)∈C1∩C2.       (P)

In graph notation this is (v,−ΛE^+v−ηp)∈C1∩C2. Equivalently, with full Hj retained,

    v∈dom C1∩dom C2,
    (Λ1^reg+ΛE^+)v+N1h1+ηp=0,
    (Λ2^reg−Λ1^reg)v+N2h2−N1h1=0,   hj∈Hj.          (PR)

Proof of sufficiency with edge control: choose witnesses uj and U_E in these relations and set Uj=uj in Ωj, Uj=U_E in E. First extend uj by zero into Dj∩Bσ. Zero trace on every Wj and the local Lipschitz zero-extension theorem give an H¹ function on Bσ. In a bounded exterior collar extend U_E by zero through the common material; this is H¹ on that collar. On the *whole* Σ the two traces match: they equal v on S and zero on the material cap. Their common trace is in H^(1/2)(Σ) by P1, so standard H¹ gluing on a smooth full sphere applies. That gluing can also be proved distributionally: integration by parts for first derivatives on the two sides has opposite trace terms, which cancel, leaving L² weak derivatives. Hence Uj is H¹ locally throughout Gj, including neighborhoods approaching the edge. This argument does not leave an unexamined line source at Γ.

For the equation, take a compactly supported smooth test function φ in Gj. Its restriction to S is supported away from Γ and lies in X. Interior Green's formula yields aj(uj,φ|Ωj)=<−η,TrSφ>; the exterior formula, with compact support so no infinity term, yields aE(U_E,φ|E)=<η,TrSφ>. Their sum is zero. Thus (Δ+k²)Uj=0 weakly in the entire actual Gj. All real walls keep their zero traces. In particular, extending by zero above is a device to prove H¹ regularity; we do not assert that the zero extension solves Helmholtz inside material or erase a physical wall source. The edge is on the true material boundary, not a hidden interior interface. Tests compact in Gj already exclude it, and the H¹ argument supplies the correct limiting trace.

Outside Bσ, Uj=U_E=p+outgoing. Therefore Uj is the actual sound-soft field by exterior uniqueness (the same all-mode flux/Rellich argument used in P3). Both fields have identical complete far fields, since their entire exterior pieces coincide.

Conversely, if the actual fields have equal entire complex far fields, all-mode Rellich gives equality in E because E is connected and reaches infinity. Restrictions to Ωj and E give v∈X, all actual material zero traces, and the displayed conormals with opposite signs. The latter identity follows from the weak equation across S. This proves (P), and the Fredholm decomposition in P2 proves equivalence with (PR). Resonance does not change either direction.

## P5. Tested conclusion: the complete intersection is empty

Under P1, with a distinct nested pair and a common open material wall, system (P), and hence its full-kernel form (PR), has no solution. Otherwise P4 glues actual same-plane, same-data fields, and theorem T forces D1=D2, contradicting distinctness. This is an obstruction to the complete physical port bridge. It holds at every k>0, at all interior resonances, and with all hidden zero-trace modes included. It is stronger than failure of a chosen inverse or failure of a finite-mode solver.

The actual finite family in lead/GEOMETRY.md satisfies these hypotheses: two nested central ball-like nodes, radii a<b, join the same positive-radius ε material cylinder, which crosses Σ, and the same remote ball (SC) or solid torus (CB only). The profiles are identical cylinders in a collar of Σ; Ωj and E have only transverse Lipschitz interface edges and are connected by radial escape and by paths around the thin remote connector. Their shared outer cylinder has a nonempty open wall. The equatorial radius between a and b witnesses distinctness. The torus addition is a tree edge, so its genus is one; the ball addition gives a ball. Every new rounding, cap and tube wall is part of the definition of the material and is subject to zero trace. The smooth flat comparison cusp D2\cl(D1) is never required to be Lipschitz. The obstruction holds for every sufficiently small but fixed positive ε used to make this construction smooth and embedded; it is not a limit statement.

Retuning a,b,ε or common exterior-node parameters cannot repair this bridge while preserving proper nesting, the shared open wall, smooth connected materials and connected exteriors. Such retuning may move any comparison eigenvalue through k²; P5 still excludes the *full* root. Port elimination also cannot repair it: a legitimate elimination is equivalent to (P), which is empty. Dropping a kernel, replacing ηp by a free load, or imposing zero only on old walls would change the problem.

The first unproved extension is exact simultaneous matching for a topology-compatible pair outside the nested shared-wall class. No conclusion about such pairs follows from P5. In particular CB and SC remain separately UNRESOLVED, and there is no claim of general single-plane uniqueness or worldwide novelty.


---
