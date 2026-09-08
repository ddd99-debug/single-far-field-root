# Independent verification: M6_optical_green_v1

Run_id: 20260908T132932Z_08e85b1c0834
RH_MODE: AUDIT_RH
Verification level: AUDIT_FINDING_ONLY
Lane terminal verdict: CHECKPOINT
Submitted scoped-proof verification: correct

## Theorem statement and hypotheses

For every fixed k>0 and d∈S², with incident field p(x)=exp(ik d·x) of coefficient one, the submitted construction gives distinct bounded open D₁,D₂ with locally one-sided C∞ boundaries and connected exteriors G_i. The scattered fields are outgoing smooth Helmholtz solutions on their entire exteriors and near their boundaries. Their complete complex far fields agree in the e^(ikr)F/r normalization and satisfy Im F(d)=k||F||²/(4π). A bounded component C₀ of G₁∩G₂ contains 0 and has U₁−U₂≠0 everywhere. The complete common boundary component ∂Q has |U_i|≥1341/7921.

Connectedness of D_i themselves is not among the stated hypotheses. Each constructed D_i has two components. Neither a Dirichlet boundary condition nor physical realizability is assumed.

## Dependencies

The proof uses its explicit stereographic-coordinate construction; elementary connectivity of spheres and radial paths; Green's second identity with (Δ_y+k²)Φ=-δ_x; compact-source differentiation and outgoing kernel expansions; the divergence theorem on a piecewise smooth half-ball; uniformly convergent exponential and Bessel power series; the alternating-series bound; and exact algebraic inequalities. Every applicable assumption is checked below.

The sole external-paper citation checks normalization. Martin's Appendix (A3) uses e^(ikr)f/(ikr); (A6) for a unit plane wave, axial symmetry and zero boundary absorption gives ∫₀^π|f|²sinϑ dϑ+2 Re f(0)=0. Substituting f=ikF yields (OT). This is a normalization comparison only; equation (5.5) proves the scalar equality independently. [Martin (2017), Appendix p. 2099](https://inside.mines.edu/~pamartin/ref-paps/R139_JASAw.pdf).

## Sequential proof checks

### 1. §1: statement and scope

- Hypothesis: k is an arbitrary fixed positive real number; a=1/k>0.
- Hypothesis: d is an arbitrary fixed real unit vector.
- Hypothesis: p(x)=exp(ik d·x) has coefficient exactly one.
- Hypothesis: D_i need be bounded and open with smooth locally one-sided boundaries and connected exteriors; connected obstacles are not required.
- Hypothesis: No Dirichlet, physical-scattering, operator-unitarity, or all-incidence conditions are hypotheses.
- Each numbered condition is treated as a construction obligation, not an assumed property.
- The scalar optical identity must be verified in the e^(ikr)F/r normalization.
- The original sound-soft uniqueness problem is outside the claim being audited.

Finding: no critical error or gap.

### 2. §2: rotation, source surfaces and (2.1)

- k>0 makes a>0. An oriented orthonormal basis ending in d gives T∈SO(3) with Te₃=d; it selects geometry without modifying p.
- The closed hemispheres are compact smooth surfaces with boundary, and their equatorial rims have surface measure zero.
- Both densities p and ∂νp are smooth on each surface. Reversing the normal on the southern surface reverses both terms in its integrand.

Finding: no critical error or gap.

### 3. §2: Green identity (2.2)

- Subtracting v₂ with its inward normal yields the outward-oriented integral over the complete sphere.
- Δp+k²p=0 because |d|=1; (Δ_y+k²)Φ=-δ_x fixes the sign.
- Green's second identity yields ∫(p∂nΦ-Φ∂np)=-p(x) for |x|<a. A punctured-ball proof has inner-boundary integral tending to +p(x), so the outer integral is -p(x).
- For |x|>a both functions are homogeneous throughout the closed ball and the integral is zero. No assertion at |x|=a is required.

Finding: no critical error or gap.

### 4. §3: explicit smooth geometry (3.1)–(3.3)

- n is a smooth bijective chart R²→S²\{-e₃}; multiplying by radius a+t>0 and applying T preserves a smooth inverse.
- Since |t|≤a/16 on closure Ω, Ψ is a diffeomorphism on a neighborhood of that compact ellipsoid. Its image closure is the closure of E₁, a smooth embedded closed ball; antipodal reflection gives E₂.
- For the full northern hemisphere |u|≤1 and t=0, |u|²/R²≤256/289<1. Thus the closed source disk, including its rim, is compactly inside E₁; likewise for E₂.
- Every closure point has radius a+t∈[15a/16,17a/16], proving boundedness and an origin-free obstacle shell.
- For 1<s≤17/16, |n(se)-n(e)|=sqrt(2)(s-1)/sqrt(1+s²)≤s-1≤1/16. Adding the radial displacement gives at most a/8, strictly below a/4. For s≤1 the radial displacement alone is ≤a/16.

Finding: no critical error or gap.

### 5. §3: connectivity of individual exteriors and D₁≠D₂

- The chart assigns one u to every ray other than -d. On such a ray closure E₁ is either empty or the stated closed interval centered at a, allowing degenerate singleton intervals at |u|=R.
- An exterior point of radius ≤a lies below that interval or on an empty ray, so radial contraction avoids closure E₁. One of radius ≥a lies above it or on an empty ray, so radial extension avoids closure E₁.
- The sphere-exterior region {|x|>17a/16} is path connected. The entire negative-d ray avoids closure E₁ and joins it to the origin. This proves path connectivity; reflection gives the corresponding positive-d argument for E₂.
- closure Q has |x|≥99a/10 and is positively separated from either closure E_i, so ∂D_i is the disjoint union of two smooth, locally one-sided boundary components.
- The larger ball centered at 10ad with radius a/5 avoids each closure E_i. A path can replace its portion between first entry and last exit with a spherical arc, and endpoints inside the larger ball but outside closure Q extend radially from its center. This proves connectivity after removal of closure Q.
- The point ad is in E₁; it cannot lie in closure E₂ since -ad is the missing chart direction for E₁ and closure Ω is compact. It also does not lie in closure Q. Hence D₁≠D₂.

Finding: no critical error or gap.

### 6. §3: bounded common component (3.4)

- The union of the two source hemispheres is S_a and each is contained in its own obstacle, so S_a⊂D₁∪D₂.
- The radius bound and distant Q give B_(15a/16)(0)⊂G₁∩G₂. This connected ball lies in the component C₀ containing 0.
- The radius map is continuous on connected C₀. Because C₀ avoids S_a and contains 0, its radius image cannot reach or exceed a. Thus C₀⊂B_a and is bounded.

Finding: no critical error or gap.

### 7. §4: Helmholtz equation, boundary regularity and radiation

- Each compact source is positively separated from the complement of its containing E_i, hence also from closure G_i and from ∂D_i. The potentials extend smoothly to an open neighborhood of each exterior and its boundary.
- Derivatives of the Helmholtz kernel can be integrated on compact source surfaces away from their support; all v_i solve (Δ+k²)v_i=0 on G_i.
- The compact-source expansion Φ=e^(ikr)e^(-ikθ·y)/(4πr)+O(r^-2), also differentiated in y and r, is uniform in θ. It yields the stated far-field and Sommerfeld estimates.
- ∂ν_y e^(-ikθ·y)=-ik(θ·ν)e^(-ikθ·y) and ∂νp=ik(d·ν)p, giving exactly the negative prefactor and sum θ+d in (4.1).
- Equation (2.2) gives equality for every |x|>a, so the complete complex far-field functions agree.

Finding: no critical error or gap.

### 8. §4: disk reduction and exact far field (4.2)–(4.6)

- For real unit θ,d the divergence of (θ+d)e^(ik(d-θ)·y) is ik(|d|²-|θ|²)e^(...) =0.
- The upper half-ball has outward disk normal -d; its piecewise smooth boundary permits the divergence theorem. The cap integral is therefore +(1+μ) times the disk integral.
- On the equatorial disk d·y=0; rotating disk coordinates aligns θ's tangential component, whose length is z=sqrt(1-μ²).
- The exponential series is absolutely uniformly convergent on the disk. Odd angular moments vanish; the displayed even angular moments and radial moments give 2πa²Σ(-1)^m(ka z)^(2m)/(2^(2m+1)m!(m+1)!).
- The power series defines an even entire q with removable value q(0)=1/2. Since ka=1, the disk integral is 2πa²q(z), including z=0.
- Substitution yields F₀(θ)=-i(1+μ)q(z)/(2k) and F₀(d)=-i/(2k), with no unverified Bessel identity imported.

Finding: no critical error or gap.

### 9. §5: exact scaling and optical equality (5.1)–(5.5)

- q is real on [0,1]; its continuous square gives a finite real I. Positivity is a forward dependency discharged independently in §6, with no circular use of λ.
- Because the far field is axisymmetric, sphere integration reduces to 2π∫_-1^1 dμ, giving ||F₀||²=πI/(2k²).
- For I>0, λ=-4/I is a well-defined nonzero real scalar. Only v_i is scaled: the incident plane wave retains coefficient one.
- The PDE, exterior smoothness, radiation, and full far-field equality are preserved by the common scalar. The plane wave itself solves Helmholtz.
- On C₀⊂B_a, U₁-U₂=λ(v₁-v₂)=-λp=4p/I, nonzero at every point since |p|=1.
- For F=λF₀, Im F(d)=-λ/(2k)=2/(kI), and ||F||²=λ²πI/(2k²)=8π/(k²I). These exact algebraic identities establish (OT).
- The Martin citation is a separate normalization check, deferred to the required external-reference stage; (OT) here has a direct derivation.

Finding: no critical error or gap.

### 10. §6: Bessel lower bound and coarse I bound (6.1)–(6.2)

- For z∈(0,1], adjacent absolute series terms have ratio z²/[4(m+1)(m+2)]≤1/8, decrease to zero, and satisfy the alternating-series bound. The z=0 endpoint is checked directly by q(0)=1/2.
- Thus q(z)≥1/2-z²/16≥7/16>0.
- ∫_-1^1(1+μ)²dμ=8/3, so I≥(49/256)(8/3)=49/96>0. This discharges the forward positivity dependency and gives |λ|≤384/49.

Finding: no critical error or gap.

### 11. §6: uniform kernel estimates and coarse boundary bound (6.3)–(6.5)

- For x away from the source, |Φ|=1/(4πr). Differentiation in a real unit normal gives |∂νΦ|≤(k/r+1/r²)/(4π).
- For the fixed plane wave |p|=1 and |∂νp|=k|d·ν|≤k. Integrating the pointwise triangle bound over area 2πa² yields |v_i|≤a/ρ+a²/(2ρ²), using ak=1.
- For x∈closure Q and |y|=a, |x-y|≥10a-a/10-a=89a/10; this applies to both hemispheres uniformly.
- Substitution gives |v_i|≤10/89+50/7921=940/7921.
- The products and subtraction are exact: 384·940=360960;49·7921=388129;388129-360960=27169. The triangle inequality gives (6.5) on all closure Q.

Finding: no critical error or gap.

### 12. §6: stronger exact rational bound (6.6)–(6.7)

- Substituting z²=1-μ² in the same alternating-series bound gives q≥(7+μ²)/16; both sides are positive so squaring preserves the inequality.
- The even terms of (1+μ)²(7+μ²)² are 49+63μ²+15μ⁴+μ⁶; the odd terms integrate to zero.
- Their integral is 98+42+6+2/7=1024/7; dividing by 256 yields I≥4/7 and therefore |λ|≤7.
- 7·940=6580 and 7921-6580=1341. Hence |U_i|≥1-|λv_i|≥1341/7921>0 uniformly on closure Q, in particular on the complete common boundary component ∂Q.
- These are analytic inequalities and exact rational arithmetic, not a numerical certificate or finite sampling.

Finding: no critical error or gap.

### 13. §7: conclusion, hypothesis use and scope boundary

- All five target construction obligations follow from the preceding checked steps, with no requirement that the two obstacles themselves be connected.
- The identical complete complex far field and nonzero difference on bounded C₀ exactly refute the stated auxiliary implication across every common-exterior component.
- In the unbounded region the two potentials coincide, in accord with the standard scope of exterior Rellich uniqueness; no application of that theorem is needed for this construction.
- Positive |U_i| on all of ∂Q directly excludes the entire-boundary sound-soft condition for each obstacle. The proof does not infer physical realizability, all-incidence scattering, or operator unitarity from (OT).
- k>0 and |d|=1 are used in the geometry, Helmholtz plane wave, divergence cancellation, and scale-independent estimates; the coefficients and normalizations are preserved.
- The original sound-soft single-incidence uniqueness task remains unresolved. The provided proof does not claim to solve it.

Finding: no critical error or gap.

## Reference retrieval and independent supplemental checks

The required arXiv theorem search was performed first and returned five unrelated statements. Built-in web search then returned the author's original PDF indexed text, including the relevant Appendix formulas and assumptions. Direct PDF opening returned fetch errors; no full-PDF-download or screenshot inspection is claimed. The successful primary-source indexed text supplied the complete cited normalization statement. Retrieval failure and a false citation were not conflated.

Two separate bounded reviewers were explicitly requested with gpt-6-astra / ultra. One independently reconstructed geometry and topology; one reconstructed the Green sign, far-field expansion, scaling, and rational bounds. Both found no mathematical error or gap. The primary verifier reconstructed these deductions independently; agreement is supplemental evidence, not the proof.

## Scope limitations and first unsupported line

No unsupported or false implication was found within the submitted scoped theorem. I>0 is a legitimate forward dependency on §6 and is proved there without circular dependence on λ.

The fields violate the required entire-boundary Dirichlet condition because they are nonzero on every point of ∂Q. Their realization as the submitted sound-soft fields is therefore excluded by the proof itself. No all-incidence scattering operator, operator unitarity, local lossless boundary law, original-problem counterexample, or Lean formal proof is asserted.

The one first open arrow outside this audit is: under the unchanged original sound-soft single-incidence hypotheses, identical complete complex far fields ⇒ identical obstacles. This audit does not decide that original uniqueness problem.

## Reproducibility and artifact status

Read raw/statement_checks.jsonl in order; it records all 13 checked proof items and their small deductions. Read raw/reference_checks.jsonl for the arXiv-first retrieval record and the exact contextual normalization comparison. raw/failed_checks.jsonl records the absence of mathematical failures. verification.json is the required strict binary output. STATE_DELTA.json records only a local audit finding and proposes no canonical-state promotion. DEPENDENCY_GRAPH.mmd displays the verified dependency boundary.

No numerical computation, numerical certificate, software installation, environment change, Device B action, branch operation, canonical-state modification, external publication, submitted-proof edit, or Goal action was performed. No mathematical executable is needed: the analytic arguments and rational arithmetic are supplied in the submitted proof and reconstructed above. Raw tool-memory records are preserved; CHECKSUMS.sha256 covers the produced audit files.

