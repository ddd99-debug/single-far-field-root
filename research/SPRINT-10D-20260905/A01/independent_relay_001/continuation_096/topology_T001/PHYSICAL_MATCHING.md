# Complete physical fluid-port equations (working derivation)

Status: the final complete carrying proof is frozen in evidence/submission03_TP_repaired/PROOF.md, with exact request bindings and actual correct return there. The literal initial freeze remains in submission01. This derivation supplies readable interface notation; lead/PORT_BRIDGE_PROOF.md gives the full edge-gluing argument and nonautomatic empty-intersection conclusion. Actual fresh and nonauthor statuses are recorded in RESULT.md. All spaces below are complex; real physical shape parameters do not make field traces real.

## Actual interface and walls

Use the nested smooth lollipop materials constructed in lead/GEOMETRY.md: a central ball-like node joined by a solid circular cylinder of radius ε>0 to a remote ball, or by a common curved cylinder to a remote solid torus. The two materials agree near and outside a sphere Σ of radius σ>b, where the connector is the straight cylinder ρ<ε along the positive z-axis. Take σ before the remote junction. The removed material cap is Σ∩{ρ≤ε,z>0}. The true port is

    S = Σ \ cl(material),

an open punctured sphere with circular edge E. No solid cap is a fluid port. Let Ω_j=B_σ\cl D_j and E_ext=(R³\cl B_σ)\cl D_j. The latter is common to both. Each Ω_j is a bounded Lipschitz domain: its only new edge comes from a transverse artificial sphere/cylinder intersection. This does not assert that the comparison region D₂\cl D₁ is Lipschitz; it generally has a flat cusp. E_ext is connected. Every physical wall is retained: surviving central sphere, inner/outer smoothing collar, full cylinder, remote junction, and whole remote node. The artificial S is glued, never set to a material zero wall in the final problem.

## Energy trace space

Set W_j=∂Ω_j\S and

    V_j={u∈H¹(Ω_j): Tr u=0 on W_j},
    X=Tr_S V_j,  ||v||_X=inf{||u||H¹(Ω_j):u∈V_j,Tr_S u=v}.

The two definitions give equivalent norms on the same set X because the domains share a fixed collar of S and its edge. A cutoff in that collar transfers a lift between them. The exterior collar gives the same X. The kernel of Tr_S on V_j is H₀¹(Ω_j); the quotient is a Hilbert space with a bounded linear right inverse, obtained by choosing the orthogonal complement of that kernel.

More concretely, X consists of v∈H^(1/2)(S) whose extension by zero onto the material portion of ∂Ω_j belongs to H^(1/2)(∂Ω_j). In local edge charts its squared norm is equivalent to

    ||v||H^(1/2)(S)² + ∫_S |v(x)|² / dist_S(x,E) dS(x).

Here the distance term may be truncated away from E without changing equivalence. This is the Lions–Magenes H₀₀^(1/2) space for this smooth edged port. Proof of the edge term: flatten the two transverse boundary faces by a bi-Lipschitz chart. In the two-dimensional boundary Slobodeckij seminorm, the cross-face term of the zero extension is ∫_{x in S}|v(x)|²∫_{y in W}|x−y|^(−3)dy dx. If x has distance t from the edge, scale the two tangential coordinates by t; the inner integral is comparable to t^(−1). The same-face term is exactly the H^(1/2)(S) seminorm. A finite partition of unity and the usual Lipschitz trace/lifting theorem complete the identification. Thus a nonzero constant smooth trace up to E is NOT admissible. Multiplying an arbitrary whole-sphere H^(1/2) trace by an indicator does not define a bounded map into this space.

## Full interior relation, including resonance

Let a_j(u,w)=∫Ω_j(∇u·∇bar(w)−k²u bar(w)). Define

    C_j={(v,η)∈X×X*: there is u∈V_j,
          Tr_S u=v, a_j(u,z)=0 for all z∈H₀¹(Ω_j),
          <η,φ>=a_j(u,R_j φ) for all φ∈X}.

R_j is any bounded lift. The conormal is independent of the lift because two lifts differ by H₀¹ and u solves the weak PDE. The duality is linear in η and conjugate-linear in φ. No classical edge derivative is assumed.

Let H_j=ker(−Δ_D,Ω_j−k²). It is the full finite-dimensional Dirichlet eigenspace, without symmetry or multiplicity restriction. For h∈H_j put <N_j h,φ>=a_j(h,R_j φ). The Fredholm alternative gives exactly

    dom C_j = {v∈X: <N_j h,v>=0 for every h∈H_j}.

To prove sufficiency, write u=R_jv+z and solve a_j(z,w)=−a_j(R_jv,w) on H₀¹. The Dirichlet form is coercive after a fixed positive shift and has compact L² perturbation. Its range is the annihilator of its full kernel. Necessity is the same identity tested against h. Choose the unique solution u_j^0(v) orthogonal in L² to H_j. Then

    C_j={(v,Λ_j^reg v+N_j h):v∈dom C_j,h∈H_j}.

The multivalued conormal N_jH_j must not be deleted. For the connected Ω_j here, N_j is injective: zero Dirichlet and conormal on an open smooth part of S permit zero extension through that part, and interior unique continuation forces h=0. These are precisely modes hidden by their zero Dirichlet port trace, not absent modes. The constants for Λ_j^reg depend on the actual geometry and spectral gaps; no ε-uniform bound is asserted.

For background, Behrndt–ter Elst, *Dirichlet-to-Neumann maps on bounded Lipschitz domains*, arXiv:1403.3167, paper_id=BehrndtTerElst2015, Proposition4.1 and Lemma4.2, state for L=−Δ+V on a bounded Lipschitz domain, real V∈L∞, that the domain of the full-boundary relation at λ is the annihilator of normal traces of ker(A_D−λ), and the relation is single-valued exactly when λ is outside the Dirichlet point spectrum. Their definitions and proofs were read locally. The partial-port construction above is derived via its energy lift, not obtained by multiplying their whole-boundary map by an indicator.

## Actual exterior forcing

Let b_p be the actual total field on E_ext with incident p(x)=exp(ik d·x), zero on both S and all exterior material walls, and b_p−p outgoing. It is the sound-soft problem for the truncated, still connected exterior. Let z_v be the unique outgoing field on E_ext with trace v on S and zero on all exterior material walls. Define outward-from-E_ext conormals

    η_p=∂n_ext b_p|S,    Λ_ext^+v=∂n_ext z_v|S.

Both belong to X*. Every possible exterior total field with trace v is exactly b_p+z_v, by uniqueness. This includes scattering from the entire common connector and remote object with all repeated interactions. The affine term η_p is fixed by the SAME coefficient-one p. It is not a free load and is not zero: otherwise b_p has zero Cauchy data on an open part of S and would vanish in E_ext, contradicting p+O(1/r) at infinity.

Only z_v and b_p−p are outgoing. With f_z in the prescribed normalization, Green's identity gives

    Im <Λ_ext^+v,v> = −k/(16π²) ||f_z||²L²(S²).

The sign uses outward normals of the exterior domain (toward the interior at S). This identity also retains the complete angular far field. A nonzero v has a nonzero f_z by Rellich and connectedness.

## Exact simultaneous matching

The necessary and sufficient system is

    (v,−Λ_ext^+v−η_p) ∈ C₁ ∩ C₂.                 (M)

Equivalently retain v∈dom C₁∩dom C₂, h_j∈H_j, and solve

    (Λ₁^reg+Λ_ext^+)v+N₁h₁+η_p=0,
    (Λ₂^reg−Λ₁^reg)v+N₂h₂−N₁h₁=0.             (MR)

Every equation is in the complete X* space; there is no finite-mode endpoint. Sufficiency follows by the H¹ gluing theorem across S: equal traces remove a value jump; opposite conormal sum zero removes the surface distribution in the weak Helmholtz equation. The glued fields are zero on every real wall and have the original p plus an outgoing scattered part. Exterior uniqueness makes them the actual fields, and their common exterior piece gives equal complete far fields. Necessity follows by Rellich in the common exterior and weak restriction to the two interior pieces. It does not require an interior nonresonance assumption.

The selected nested shared-C∞-wall theorem proves that (M) has NO solution for the specified distinct nested finite connector family at every admissible fixed positive ε, for all k>0 and including resonance. Its exact physical implication is proved in lead/PORT_BRIDGE_PROOF.md P4–P5: same energy traces glue across the whole artificial sphere after zero extension into material; opposite conormals cancel; all true material walls remain zero; outgoingness retains the same original plane. A solution would therefore be an actual same-data pair, contradicting the static theorem. Every full-kernel retuning or equivalent port elimination preserving its hypotheses remains excluded. The earlier fixed-shell spectrum lift is a separate diagnostic, not the selected terminal contribution.
