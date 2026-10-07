# Carrying extension: a regular C∞ detachment seam is obstructed without analytic walls

Author candidate assembled after the lead reported its independently derived retained-cylinder argument. The lead's new files were not read. The present extension uses boundary jets, a four-dimensional harmonic lift, and a checked primary strong-unique-continuation theorem. It does not assume analyticity of either material wall.

## Definitions

A **regular one-sided smooth detachment strip** consists of an inner C∞ wall chart `X(t,y)`, `|t|<a, |y|<b`, its unit normal `n(t,y)` pointing into its own fluid, and an outer wall

`X(t,y)+h(t,y)n(t,y)`,

where `h∈C∞`, `h(t,y)=0` for `t<=0`, and `h(t,y)>0` for every `0<t<a, |y|<b`. Shrink the chart so `X(t,y)+s n(t,y)` is a diffeomorphism on a two-sided normal collar and the entire outer graph lies in it. This is a local geometric condition, stronger than merely having shared boundary points. It includes arbitrary nonanalytic inner charts and nonanalytic positive flat flares.

## Imported theorem, complete scoped statement and source

Garofalo–Lin, *Monotonicity Properties of Variational Integrals, A_p Weights and Unique Continuation*, Indiana University Mathematics Journal **35** (1986), 245–268. `paper_id=GL1986-IUMJ35-245`, `theorem_id=Theorem 1.2(i)`, `arxiv_id=not applicable`; source PDF: <https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf>, locally saved as `downloads/Garofalo_Lin_1986.pdf` with extracted text.

Let `O⊂R^n`, `n>=3`, be connected and open. Let `A:O→Sym(n,R)` have Lipschitz entries and satisfy `λ|ξ|²<=ξ^T A(x)ξ<=λ^-1|ξ|²` for some `λ∈(0,1)`. If `v∈H¹_loc(O)` solves `div(A∇v)=0` weakly and at an interior point `q0` satisfies `∫_(B_r(q0)) v²=O(r^N)` for every positive integer `N`, then `v` vanishes on `O`.

The source's equations (1.1)–(1.3), definition (1.7), theorem, and relevant proofs in §§2–3 were read. The proof obtains almost monotonic frequency, then doubling; iteration of doubling contradicts infinite-order decay. The source's metric reduction preserves ellipticity. Its restrictions to fixed balls are local normalization, not additional boundary hypotheses. We apply it in dimension four to a real symmetric Lipschitz matrix and a homogeneous divergence equation; no potential extension or non-self-adjoint variant is imported. Real and imaginary parts are separate real solutions.

## Lemma 1: the two zero walls force a flat Neumann jet

Let `u` solve Helmholtz on the fluid side of the inner wall, be smooth up to it, and vanish both on the inner wall and on the outer positive graph. Put

`w(t,y,s)=u(X(t,y)+s n(t,y))`, `s>=0`.

Then `w(t,y,0)=0` and `w(t,y,h(t,y))=0` for `t>0`. Taylor's theorem in the actual normal direction gives

`0=h(t,y)q(t,y)+h(t,y)² ∫_0^1 (1-r) w_ss(t,y,r h(t,y)) dr`,

where `q(t,y)=w_s(t,y,0)`. Since `h>0`, division gives `|q(t,y)|<=C h(t,y)` on each smaller strip.

For each fixed `y`, the smooth function `h(·,y)` vanishes on the whole interval `t<=0`. All of its derivatives at zero vanish, hence `h(t,y)=O_y(t^N)` for every `N`. The bound forces `∂_t^j q(0,y)=0` for every `j`. These are identities on an open y interval, so differentiating them in `y` yields

`∂_y^m ∂_t^j q(0,y)=0` for all `j,m`.

This is where the full-sided detachment-strip hypothesis is used. Vanishing along one curve, one azimuth, or an arbitrary thin positivity set would not justify these identities.

## Lemma 2: every jet of the field vanishes at a seam point

In Fermi coordinates the Euclidean metric has no mixed normal-tangential entries:

`g_ss=1`, `g_sα=0`, `α∈{t,y}`.

Indeed `∂_s(X+s n)=n`, whereas `n·∂_αX=n·∂_αn=0`. The transformed Helmholtz equation consequently has the form

`w_ss + b_s w_s + Σ_(αβ) g^(αβ) w_(αβ) + Σ_α b_α w_α + k²w=0`,

with smooth coefficients and a positive definite tangential metric.

Every purely tangential derivative of `w(t,y,0)` is zero by Dirichlet. Lemma 1 supplies every tangential derivative of `w_s` at a seam point. Apply successive normal and tangential derivatives to the displayed equation. Its leading normal coefficient is exactly one; the equation for the next normal derivative involves only already vanishing derivatives with smaller normal order. Induction gives

`∂_s^j ∂_t^l ∂_y^m w(0,y0,0)=0` for all `j,l,m`.

One-sided Taylor's theorem on a smaller smooth collar yields, for each `N`,

`|w(t,y,s)|<=C_N |(t,y-y0,s)|^N`, `s>=0`.

For physical sound-soft fields the smooth-up-to-boundary premise follows locally from the C∞ Dirichlet boundary and the homogeneous equation: flatten the boundary, use localized tangential difference quotients for higher Sobolev regularity with zero trace, recover normal derivatives from the uniformly elliptic equation, and iterate; Sobolev embedding gives each finite C^m norm. Only the inner wall is involved, so the cusp of the comparison difference domain causes no loss of regularity here.

## Lemma 3: reflection gives exactly the primary theorem's equation

Lift the physical field to four dimensions by

`v(x,τ)=exp(kτ)u(x)`.

It is harmonic because `Δ_x u=-k²u` and `∂_τ² exp(kτ)=k²exp(kτ)`. In coordinates `(t,y,s,τ)`, set `V=exp(kτ)w`. With `J=sqrt(det g_(αβ))`, its weak equation is

`div(A_+∇V)=0`,

`A_+=J diag(g_tan^-1,1,1)`.

The ordering of the final two entries is `(s,τ)`. This real symmetric matrix is smooth and uniformly positive definite on a sufficiently small closed half-box. In particular every entry mixing `s` with another coordinate is zero.

On a full box reflect every nonzero coefficient evenly in `s`, and reflect `V` oddly:

`A(t,y,s,τ)=A_+(t,y,|s|,τ)`,

`Vtilde(t,y,s,τ)=sgn(s)V(t,y,|s|,τ)`.

The zero Dirichlet trace makes `Vtilde∈H¹`. Even extension of each smooth coefficient is Lipschitz and keeps uniform ellipticity. The zero mixed-normal coefficients are essential: they make the lower-half weak integral, after reflection, combine with the upper-half one using the odd test function `φ(t,y,s,τ)-φ(t,y,-s,τ)`. This test has zero trace at `s=0`. Thus `div(A∇Vtilde)=0` distributionally on the entire box, with no interface source.

Lemma 2 implies `|Vtilde(q)|<=C_N|q-q0|^N` for every `N` at `q0=(0,y0,0,0)`. Hence it vanishes to infinite order in the exact L² sense of the imported theorem. Apply Theorem 1.2(i) to real and imaginary parts. Both vanish in the full box, so `u` vanishes on a nonempty open fluid set.

## Theorem: regular C∞ shared-seam retuning cannot give equal physical data

Fix the original `k>0`, `d∈S²`, coefficient-one plane `p=exp(ikd·x)`, and outgoing scattered-field normalization. Let `D1⊂D2` be bounded C∞ one-sided obstacles with connected own exteriors. Suppose their boundaries contain a regular one-sided smooth detachment strip as defined above, with the outer graph in the exterior of `D1` for `t>0`. Then their complete complex far fields are different.

Proof. Equal complete far fields imply `U1=U2` throughout the connected exterior of `D2`, by the full outgoing harmonic expansion and continuation in `PROOF.md`, §4. The graph at `t>0` lies in the own fluid of `D1`, so `U1` vanishes there by the outer material's Dirichlet condition. It also vanishes on the inner wall. Lemmas 1–3 give `U1=0` on an open subset of its own exterior. Interior analyticity of the original Helmholtz equation and connectedness force `U1=0` throughout it. This contradicts `U1=p+s1`, `|p|=1`, `s1=O(1/r)`. All angular modes and all resonances are included. No frozen old field is used.

Thus changing both collars from analytic to nonanalytic does not by itself repair matching if a regular one-sided smooth detachment strip remains. Arbitrary distant retuning and arbitrary kernel coefficients are immaterial to this exact local obstruction.

## Concrete nonanalytic inner and outer wall test

Starting with the legal pair in `GEOMETRY.md`, apply a sufficiently small common ambient shear near the flat patch, `(x,y,z)↦(x,y,z+β(y)χ(x,z))`, with `β` C∞, compactly supported, and nonanalytic at `y=0`; for example a small cutoff times `exp(-1/y²)` with value zero at `y=0`. Keep the shear independent of x on a smaller seam strip and choose its z derivative small so the Jacobian stays positive. Both new materials remain finite nested CB handlebodies with connected exteriors and the old non-diagonal witness remains outside the support.

The new inner wall is locally the cylinder-like extrusion `z=δ+β(y)`, which is nonanalytic at the central seam point. Since its normal has no x component, nearest-normal projection preserves `t=x_2-x`. For a smaller strip the outer wall is a C∞ positive normal graph for every `t>0`, zero for `t<=0`; positivity follows because the original vertical separation is positive and its oriented normal component is positive. The normal-coordinate inverse is smooth, so the gap stays flat. The theorem therefore rules out equality even after this explicit both-nonanalytic retuning. This example modifies actual physical geometry; no transformed scattering operator is substituted for the original Laplacian.

## Corollary: a cone-accessible flat contact is also excluded

The regular-strip assumption can be weakened in a precise way. Suppose the outer surface is a nonnegative C∞ normal graph `h(ξ)` over the inner surface, `ξ∈R²`, and at `ξ=0` all derivatives of `h` vanish. Suppose further that `{h>0}` contains a truncated open cone with vertex zero and nonempty angular interior. Then the same physical non-equality conclusion holds.

Proof. Normal Taylor expansion gives `|q(ξ)|<=C h(ξ)=O(|ξ|^N)` for every `N` on that cone. If the smooth normal trace `q` had a first nonzero homogeneous Taylor polynomial `P_m`, then along every ray in the cone `q(rθ)/r^m→P_m(θ)=0`. A polynomial vanishing on an open cone is identically zero, a contradiction. Thus every jet of `q` at zero vanishes. Lemmas 2–3 apply unchanged. Complex `q` can be treated componentwise, or by its first nonzero complex Taylor polynomial.

In particular `h` is flat at a point in the closure of an open shared-wall region: every derivative is zero on that open region and hence, by continuity, at its limit point. Therefore an interior cone of actual separation at such a contact already rules out equality, even without a smoothly parameterized seam. This corollary does not assume that every possible contact admits such a cone.

## Scope boundary and first open arrow

No claim is made for every C∞ contact set. The argument needs a regular detachment strip or the stated cone-accessible flat contact (or another condition forcing the entire Neumann jet to vanish). It does not handle an arbitrarily thin/cuspidal positivity set without such a cone, no shared collar, or globally nonnested pairs whose needed wall is not visible from the common unbounded fluid.

The first open arrow for an escaping construction is: find a finite legal geometry outside this detachment class and solve its full affine original-plane port matching, retaining every actual kernel and cokernel. Spectral multiplicity alone remains insufficient, as quantified in `RETUNING.md`.

## Reproducibility and evidence

Reconstruct the Fermi metric and weak reflection above; verify the source assumptions (1.1)–(1.3), (1.7) and Theorem 1.2(i). Read the downloaded source's §§2–3, especially Theorems 2.1–2.2, doubling Theorem 1.3 and the proof of 1.2(i). The source's statement and central proof pages were also rendered and visually checked; outputs are under `evidence/GL_*`. No independent verifier has yet checked this new extension. The lead owns the full scoped submission and any acceptance decision.
