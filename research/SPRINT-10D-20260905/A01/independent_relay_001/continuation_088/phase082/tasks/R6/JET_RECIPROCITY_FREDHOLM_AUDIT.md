# Targeted follow-up: local jets, mixed reciprocity, and resonant boundary lifts

RH_MODE=RETHLAS_ONLY. Author-side source and hypothesis audit; no fresh verifier. This follows root's bounded reassignment after FIRST_PACKET.md. Scalar phase work is no longer a main route. The original problem remains UNRESOLVED.

## 1. Primary mixed-reciprocity source and exact normalization

`paper_id=Potthast-1999-PointSources`; Roland Potthast, *Point-sources and Multipoles in Inverse Scattering Theory*, Habilitation Thesis, Göttingen, June 1999; `theorem_id=Theorem 2.1.4`; no arXiv id. Primary institutional URL: https://webdoc.sub.gwdg.de/ebook/e/2000/mathe-goe/habilita.pdf . Downloaded and extracted to `downloads/c018/C088_R6/Potthast_habilita.pdf` and `.txt`. The Section 2.1 assumptions, theorem, and entire pp.40–41 proof were read.

Complete relevant statement in the source's notation: for a bounded C² sound-soft or sound-hard obstacle D in R^m, m=2 or 3, with connected exterior, κ>0, a plane-wave direction d, and a point source Φ(·,z) with z outside the closed obstacle, the scattered point-source far field obeys

    Φ_sc∞(θ,z)=γ_m u_sc(z,−θ),
    γ₃=1/(4π),     γ₂=exp(iπ/4)/sqrt(8πκ).

The source uses scattered asymptotics exp(iκr)r^(-(m−1)/2) times the far-field pattern. No interior Dirichlet/Neumann nonresonance is assumed. Its proof subtracts the two scattered-field Green identities, uses the whole boundary condition, and identifies the resulting boundary integral with the plane scattered field. There is no density-control or additional-data hypothesis.

In the present 3D problem let G_D(x,z)=Φ(x,z)+Φ_sc(x,z) be the outgoing Dirichlet Green function, with (Δ_x+k²)G_D=−δ_z. Adding the known free-space far field gives

    G_D∞,standard(θ,z)=U_D(z;−θ,k)/(4π).

Consequently, under the C088 normalization

    G_D(rθ,z)=exp(ikr) F_G(θ,z)/(4πr)+O(r^−2),

one has exactly

    F_G(θ,z)=U_D(z;−θ,k).                      (MR)

This conversion is essential: retaining another 1/(4π) after passing to the C088 convention would be a normalization error.

### Derivative consequences, explicitly distinguished from the quoted theorem

For z in a compact subset of the fluid, differentiating (MR) in z is justified by smooth source dependence of the exterior solution and its far-field representation. Thus

    F_{∂_z^α G_D}(θ,z)=∂_z^α U_D(z;−θ,k).

For a source point approaching a smooth obstacle wall from the fluid side, the source normal ν is the material-to-fluid normal. The one-sided normal limit is

    F_{∂_(ν_z)G_D}(θ,z)=q_D(z;−θ,k).           (MRν)

There is no added minus sign in (MRν) for this normal convention. Changing to the outward normal of the exterior fluid reverses it. Smoothness up to the boundary and Green reciprocity justify the source-side boundary limit away from the target singularity. These are standard differentiated consequences, not separately numbered theorems in the inspected source.

The source's statement uses the word domain. Its displayed proof integrates the entire boundary and does not use material connectedness; the same calculation works component by component for the admissible finite collection of smooth material components. This extension is a direct proof observation, not an added source quotation.

## 2. Finite local jets: what was and was not found

Actual native theorem searches were run for the distorted-Herglotz first-jet statement. The hits were off target. No exact primary theorem asserting the desired finite-jet surjectivity for actual sound-soft total fields was located in the bounded retrieval window. In particular, neither a medium-scattering density theorem nor a free-space Herglotz density theorem was silently substituted.

Potthast's Lemmas 3.1.2–3.1.3 were inspected, including their proofs. They approximate free multipoles by free Herglotz waves on suitably chosen source-excluding domains, after ensuring nonresonance of an auxiliary boundary problem. They are not directly the required statement about distorted total fields at a fluid point.

Root's announced direct proof by (MR), Rellich and singular multipoles is the appropriate narrow proof here. The following hypothesis audit supports that route without claiming a separate new theorem:

* The test fields must all be actual responses for the same fixed D. Source derivatives of G_D have exactly that background, while free multipoles alone do not.
* For value plus gradient at one exterior point, a linear annihilator gives an outgoing monopole/dipole combination with zero far field. Rellich and connectedness remove it away from the source. The leading dipole singularity then kills the gradient coefficient, and the remaining monopole singularity kills the value coefficient. This argument needs no interior spectral assumption.
* For jets of order two or more, one must quotient by Helmholtz jet relations. For example, ΔU+k²U=0 is a nonzero coefficient relation. It would be false to claim all unconstrained higher jets are independently realizable. Equivalently, point-source differential operators divisible by Δ+k² are precisely the expected formal obstructions; that algebraic assertion needs to be included if full higher jets are claimed.
* Finite-dimensional annihilator zero gives exact surjectivity into the stated finite jet space. It does not require bounded control cost as the number/order of jets grows.
* This does not give independent arbitrary traces on two full walls. It does not supply any additional measured incidence, and it does not transfer original same-data equality from d to the test directions.

Scope and contribution grade: standard singular-solution/duality argument applied to the exact current background; a direct proof can be useful and rigorous, but the mixed-reciprocity component is classical and no priority claim is supported by this search.

## 3. Exact prior art for shell resonance compatibility

`paper_id=Behrndt-terElst-2014-DtN`; J. Behrndt and A.F.M. ter Elst, *Dirichlet-to-Neumann maps on bounded Lipschitz domains*; `arXiv=1403.3167v1`; `theorem_id=Proposition 4.1`, with its L² refinement Theorem 5.2. Published version: Journal of Differential Equations 259 (2015), 5903–5926, DOI `10.1016/j.jde.2015.07.012`. Primary preprint: https://arxiv.org/abs/1403.3167 . Downloaded PDF and extracted text are retained in `downloads/c018/C088_R6/Behrndt_terElst_1403.3167.*`.

The domain, weak conormal-trace definitions, Proposition 4.1 and its proof, and Theorem 5.2 and its proof were read. The paper expressly treats the DtN map as a linear relation at resonance and cites McLean Theorem 4.10 for the basic solvability alternative; its Proposition 4.1 proof does not independently reprove that source theorem. This reliance is recorded rather than hidden.

Complete Dirichlet half of Proposition 4.1: let Ω⊂R^n, n≥2, be bounded Lipschitz; let L=−Δ+V with V∈L∞(Ω) real, and let A_D be its self-adjoint Dirichlet realization in L²(Ω). For any λ∈C, define the Cauchy-data relation D(λ) from H¹ solutions of Lu=λu. Then

    dom D(λ)
      ={f∈H^(1/2)(∂Ω):〈f,∂νe〉=0
                   for every e∈ker(A_D−λ)}.

Here ∂ν is the weak normal trace in H^(−1/2), with the normal outward from Ω, and the duality extends the L² sesquilinear pairing. The same proposition states dom D(λ)=H^(1/2)(∂Ω) iff λ belongs to the resolvent set of A_D. The paper's Theorem 5.2 supplies the analogous L²-boundary relation with domain f∈H¹(∂Ω) orthogonal in L² to these normal traces.

For the present smooth shell set V=0 and λ=k². This says exactly that a Helmholtz Dirichlet lift with specified values f on the complete shell boundary exists iff f annihilates all resonant eigenfunction normal traces. If the inner boundary values are actually prescribed to be zero, the pairing reduces to the outer boundary. If both walls move, both boundary contributions must remain. For Ω=D₂\closure(D₁), the shell outward normal is ν₂ on the outer wall and −ν₁ on the inner wall.

### Independent smooth-shell check of the classical criterion

For clarity, necessity is a single Green identity: if (Δ+k²)w=0 and w|∂Ω=f, then for every e∈H¹_0(Ω) with (Δ+k²)e=0,

    0=∫Ω [(Δ+k²)w] conjugate(e)−w conjugate((Δ+k²)e)
      =−∫∂Ω f conjugate(∂νe).

For sufficiency choose any H¹ trace lift v of f (a smooth or harmonic lift for smooth f). Set w=v+z and solve the zero-boundary equation

    (−Δ−k²)z=−(−Δ−k²)v.

The self-adjoint Dirichlet Fredholm alternative makes this solvable precisely when its right side is orthogonal to the full eigenspace. Green's identity turns that orthogonality into the displayed boundary pairing. This is the same classical boundary compatibility, not an additional physical scattering restriction.

If the proposed lift carries an interior forcing Q, the correct necessary condition is instead

    ∫∂Ω f conjugate(∂νe)=−∫Ω Q conjugate(e)

for (Δ+k²)w=Q. Distributional wall sources cannot be dropped and replaced by Q=0 merely because the field is compactly supported.

### Novelty boundary for a normal-lift argument

Putting f=−a q on an actually moved wall, with a real normal displacement and q its actual induced flux, restricts the classical admissible boundary space to a geometry-dependent real subspace. That restriction is meaningful. The Fredholm pairing alone, its finite codimension, or the corresponding eigenspace correction is classical. A new contribution would have to prove a nonautomatic consequence for this actual real subspace and then establish its effect on the original finite pair. Neither step follows from naming the Fredholm alternative.

## 4. Contribution map and first open arrow

| Item | Evidence and provenance | Original terminal effect |
|---|---|---|
| Mixed reciprocity | Potthast 1999, Theorem 2.1.4, complete primary proof read | Classical support for exact testing identities |
| Green source/normal derivative far field | Differentiated consequence with explicit normalization and normals | Supports actual-background singular multipoles |
| Finite local distorted jets | Direct Rellich/singular-source route audited; no exact external theorem imported | Local testing tool only; no whole-wall independent density |
| Resonant shell lift orthogonality | Behrndt–ter Elst Prop.4.1; classical Fredholm/Green mechanism | Compatibility only; does not eliminate resonant actual fields |
| Real displacement times actual q | Genuine additional restriction to be analyzed in a specific argument | No universal exclusion or realization established here |

Exactly one first original open arrow: derive a nonautomatic finite-pair consequence of the actual real boundary-data restriction, after retaining the complete resonant eigenspace and every original-wall source.

Reproducibility: inspect the named primary theorem/proof pages and the explicit normalization conversion above; raw native search results 5 and 6 are saved locally. No installation, model/verifier launch, Git, service, or Goal operation was performed.

Terminal verdict: CHECKPOINT.

## Additive preparation-path correction (2026-09-27)
The six primary-source PDF/text files formerly recorded under `downloads/c018/C088_R6/` have been relocated byte-for-byte to this task's `sources/` subdirectory. All six old references in this packet now resolve through `PREPARATION_PATH_CORRECTION.json`, which records exact old/new paths and matching SHA-256 values. Original preparation paths are retained as historical provenance only. No older downloads or phase artifacts were changed.
