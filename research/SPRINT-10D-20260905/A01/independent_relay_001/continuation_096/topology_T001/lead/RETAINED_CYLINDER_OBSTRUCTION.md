# Retuned finite connector: a local physical obstruction

Candidate scope: the full-width flat seam of lead/GEOMETRY.md. This is stronger than the fixed-shell spectral diagnostic and uses the actual original-plane total field. It does not cover arbitrary C∞ seams, arbitrary tangential cusps, nonnested pairs, or globally distinct boundaries without a retained local wall. Pending independent review and actual verification.

## Proposition

Fix k>0,d∈S² and p=exp(ik d·x). Let D₁⊂D₂ be bounded C∞ one-sided materials with connected exteriors. Suppose, in cylindrical coordinates on a neighborhood of a circle segment, that for some ε>0,z₀,ℓ>0 and open azimuth interval I:

1. D₁ has boundary ρ=ε and exterior ρ>ε throughout |z−z₀|<ℓ, φ∈I.
2. D₂ has boundary ρ=ε+h(z) there, where h is C∞, h(z)=0 for z≥z₀, and h(z)>0 for z₀−ℓ<z<z₀. Shrink ℓ so the whole graph is within the same tubular chart.

Then the complete complex far fields of D₁ and D₂ for the same coefficient-one p are different. In particular, the exact port system (M) has no root for every finite geometry satisfying these conditions. Arbitrary retuning elsewhere, of central radii, remote illumination structures, and resonance multiplicities does not remove this obstruction while the two local seam conditions persist.

## Analytic boundary dependency, checked in its actual scope

paper_id=CostabelDaugeNicaise2010PartI; theorem_id=2.7.1(i), together with homogeneous-boundary estimates2.6.3–2.6.4; arXiv_id=not supplied by this source. Source: https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf . Local PDF and extracted text are in downloads/lead/.

The complete scalar homogeneous-Dirichlet specialization used is: if Γ is an analytic boundary patch of a domain, L is a second-order elliptic operator with analytic coefficients near Γ, u∈H² locally up to Γ, Lu=0, and u|Γ=0, then on every smaller patch the derivatives satisfy factorial bounds ||D^m u||L²≤C^(m+1)m!||u||H¹ on a fixed larger patch. Consequently u, and its conormal trace along Γ, are analytic locally up to Γ. Constants are local and no uniform analytic radius across a varying geometry is asserted.

The source's complete theorem and proof, definitions of the analytic patch, boundary system and H² solution, and the supporting nested derivative induction were read. Pure scalar Dirichlet satisfies the complementing condition: at a flat boundary the decaying principal Fourier mode c exp(−|ξ'|t) has zero trace only for c=0. The cylinder is analytic; −Δ−k² has analytic coefficients and is elliptic; the actual total field has local H² regularity (indeed C∞) by smooth-boundary Dirichlet regularity. Apply separately to its real and imaginary parts. Trace and Sobolev estimates on a smaller patch turn the factorial volume estimates into factorial tangential estimates for ∂ρu. This does not assert that the second, nonanalytic wall is analytic or that the whole material is analytic.

## Full argument

Assume equal far fields. The difference of scattered fields is outgoing, has zero complete far field, and therefore vanishes outside a large sphere by Rellich; unique continuation in the connected exterior of D₂ gives U₁=U₂ there. Since U₂=0 on all of ∂D₂, U₁=0 on the detached portion ρ=ε+h(z), z<z₀, which lies strictly in the fluid of D₁. Continuity supplies the trace. On the retained cylinder U₁=0 by its own sound-soft condition.

Put g(φ,z)=∂ρU₁(ε,φ,z). It is real analytic in (φ,z) near the circle segment by the preceding dependency. For fixed φ and z<z₀, Taylor's formula in the actual fluid normal coordinate gives

    0=U₁(ε+h,φ,z)−U₁(ε,φ,z)
     =h g(φ,z)+h²∫₀¹(1−t)∂ρ²U₁(ε+t h,φ,z)dt.

Local C² regularity on a compact smaller collar bounds the integral. Hence |g(φ,z)|≤C h(z). Because h is smooth and identically zero to the right of z₀, all its derivatives at z₀ vanish and h(z)=O(|z−z₀|^N) for every N as z↑z₀. Thus g(φ,z)=O(|z−z₀|^N) on a FULL left interval for each fixed φ. Its analytic Taylor series in z cannot have a first nonzero coefficient; g(φ,z) is zero in a neighborhood of z₀. Analyticity on a common small coordinate rectangle, or the identity theorem applied to its Taylor coefficients, gives g=0 on an open cylinder patch.

U₁ and its normal derivative are both zero there. Extend U₁ as zero through the patch into the solid side. Green's identity shows that the extended function has no boundary delta or derivative-delta and solves (Δ+k²)U=0 distributionally in a ball crossing the patch. Interior elliptic regularity and analyticity make it an analytic solution; it vanishes on an open solid-side subset, hence everywhere in that ball. Unique continuation on the connected own exterior of D₁ gives U₁=0 throughout that exterior.

This contradicts U₁=p+s₁ at infinity: p has modulus one and the outgoing scattered field is O(1/r). The contradiction uses the SAME original p, not a chosen local eigenfield. No angular mode is discarded, and it makes no spectral simplicity or nonresonance assumption.

## Application and retuning test

For the profile P in lead/GEOMETRY.md, z₀=sqrt(b²−(5ε/4)²). In a neighborhood of z₀ the inner material is the exact cylinder, whereas h(z)=ε[P(sqrt(b²−z²)/ε)−1] is positive for z<z₀ and identically zero for z≥z₀. Every hypothesis above holds. Both the remote-ball SC completion and remote-torus CB completion therefore fail exact matching at every positive ε for which the construction is embedded and nested. All radius/phase/remote-shape retuning that retains this local seam still fails. This is an obstruction to an actual finite model, not a restatement of thin-shell uniqueness.

The full Cauchy relation already retains every resonance kernel and exterior forcing term. Its simultaneous root would glue to the two actual fields, which the proposition forbids. Thus neither an ordinary inverse nor a relation-valued port elimination can manufacture a root in this family. The failure is geometric/physical, not merely a divergent inverse bound.

The thin-tangential-cusp warning is respected: the proof explicitly uses a full left z interval for every azimuth in I and analytic normal trace on a retained cylindrical patch. An estimate observed only on a shrinking cusp would not justify this Taylor-series conclusion. Both locally nonanalytic walls, or a different manner of detachment, require a separate argument; no general boundary SUCP theorem is claimed here.
