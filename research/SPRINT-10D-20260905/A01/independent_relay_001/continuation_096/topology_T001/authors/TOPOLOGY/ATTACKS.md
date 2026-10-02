# Hostile checks, exact topology examples, and limitations

All conclusions are author candidates. CB and SC remain UNRESOLVED. The full argument to examine is PROOF.md §§5–7; no independent reviewer or verifier was invoked by this author.

## A. What the smooth-wall argument does and does not establish

The supplied analytic shared-patch identity is a geometric identity theorem for two complete real-analytic surfaces. Repeating it is not this lane's main result. The candidate carrying theorem uses the *actual* Helmholtz field of the inner obstacle and proves a restricted physical obstruction with merely C∞ boundaries.

The tempting incomplete line is: “g=O(h) in an arbitrarily thin separation cusp, h flat at its tip, therefore every tangential derivative of g vanishes at that tip.” A narrow approach set alone does not establish a multivariate Taylor-jet conclusion. No counterexample to the full PDE statement is asserted here; the initial inference was a gap, not an established false theorem.

The candidate repair does not insist on that tip. On a local normal graph define F=closure(int{h=0}). Outside F, the positive set of h is dense. A nearest-point ball to F gives a different contact point p where h is flat and the bound for g extends by continuity across the ball. The ball contains rays in an open half-cone, forcing every Taylor polynomial of g to vanish. This is the additional geometric control requiring independent scrutiny. It is not an assumption that the original cusp has positive aperture.

For the controlled half-strip geometry discussed by the lead, this selection lemma is unnecessary: if h vanishes on a full tangential half-strip and is positive on the other, flatness along all tangential directions follows directly from g=O(h). PROOF.md §6 supplies the boundary SUCP step for that case as well, without requiring analytic boundary regularity. The lead's analytic-cylinder proof remains a separate, narrower route; this author has not imported or edited it.

## B. Reflection and source checks

1. Normal coordinates are essential. Generic graph flattening can create mixed coefficients whose naive even reflection is discontinuous. The chosen normal metric is block diagonal, so even reflection of its blocks is Lipschitz.
2. The total field is complex. The reflected equation has real coefficients; its real and imaginary parts satisfy the imported real theorem separately.
3. Garofalo–Lin Theorem 1.2(i), in the version actually read, is for a potential-free divergence equation. The extra coordinate W=e^{kz}v and the extra coefficient J eliminate k²Jv exactly. No unverified bounded-potential generalization is used.
4. Weak gluing has no hidden surface source: W has zero trace and its normal conormal flux is even across the reflecting plane. The two integration-by-parts interface terms cancel.
5. Boundary regularity is used on the original smooth exterior only. No regularity of the thin gap as a separate cusp domain is assumed.
6. No resonance has been suppressed. The proof does not invert an interior Dirichlet operator or assume a simple eigenvalue. Even an arbitrarily large resonant kernel cannot evade the local contradiction for the stated geometry.

## C. Exact legal SC pair with a hidden common-fluid component

This is a topology counterexample to closure/continuation shortcuts, not an equal-far-field pair.

For x≠0 write r=|x|, u=x_3/r and t=r-2. Define

    D_+={x≠0: t² < 1/2+u},
    D_-={x≠0: t² < 1/2-u}.

Both have positive finite radial dimensions:

    2-sqrt(3/2) < r < 2+sqrt(3/2).

Their boundaries are C∞ regular level surfaces. Indeed the defining function for D_+ is F_+=(r-2)²-1/2-u. A critical point on its boundary would require r=2 and ∇_{S²}u=0. The latter requires u=±1, whereas F_+=0 at r=2 requires u=-1/2, impossible. The reflected argument applies to D_-.

Here is an explicit ball certificate, so π₁=0 is not inferred from H₁. Use stereographic coordinates q=(q_1,q_2) from the south pole:

    θ(q)=(2q_1,2q_2,1-|q|²)/(1+|q|²),
    w=t sqrt(1+|q|²).

Then D_+ is the smooth image of the open ellipsoid

    w²+(1/2)|q|²<3/2

under

    (q,w) ↦ [2+w/sqrt(1+|q|²)] θ(q).

The radial factor is positive, and the map and inverse extend smoothly to the ellipsoid boundary. Therefore its closure is an embedded closed 3-ball. D_- is its reflection in x_3=0. Each belongs to SC and CB and has connected exterior by PROOF.md Lemma 2.1.

Their common exterior satisfies

    G_+∩G_-={x≠0:(r-2)²>1/2+|u|}, together with x=0.

It has exactly two components: the inner star-shaped component

    r<2-sqrt(1/2+|u|)

and the unbounded component

    r>2+sqrt(1/2+|u|).

In particular the entire sphere r=2 lies strictly in D_+∪D_-. It separates the two components. Thus two individually legal SC obstacles need not have connected common fluid. Equal entire far fields, if available for a general pair, would give equality only in the unbounded component by the Rellich argument. This example does not claim equal far fields and is not a scattering counterexample.

## D. Intersection and union do not preserve the target category

For the same pair,

    D_+∩D_- ≅ S¹ × {(u,t): |u|+t²<1/2}.

The planar factor is convex and contracts to (0,0), while the azimuth is well-defined because |u|<1/2. This gives an explicit deformation retraction onto S¹, hence π₁=Z. The intersection is not SC. Its boundary also has corners; smoothing those corners preserves the circle retraction and does not restore SC. For example replacing |u| by sqrt(u²+δ²), 0<δ<1/2, gives a smooth solid torus.

The union has disconnected exterior, so it does not even satisfy the base connected-exterior condition. Filling its bounded complementary component produces a different set, and any claim that this operation preserves actual scattering data must separately prove all new boundary conditions. Further smoothing changes the boundary again. Topological filling is not a field-matching theorem.

Connectivity under splitting/intersection is also unsafe. Take two disjoint balls of radius 0.4 centered at (-3,0,0) and (3,0,0). Join them once along the upper semicircle of radius 3 in the x_1x_2-plane, and once along the lower semicircle, using disjoint 0.1-radius tubes away from the endpoint balls. Smooth only in disjoint small attachment collars. Each resulting material is a ball by the tree-handle proof. Their intersection consists of two separated endpoint neighborhoods, whereas a regular neighborhood of their union is a solid torus. All radii are positive. Thus individually SC input objects do not license an SC or connected output after such operations.

C081/C084 are not entries of INPUT_MANIFEST.json. Their original fill/split arguments are unavailable inside the authorized input boundary. The examples above refute blanket closure shortcuts; they do not purport to audit a proof that was not provided.

## E. Physical failure lines

| Proposed inference | Assessment and first missing step |
|---|---|
| Equal far fields imply equal fields everywhere in the common fluid | Only the unbounded common component follows. Section C gives legal SC geometry with a hidden component. |
| Tree connectors eliminate original torus loops | False: π₁ becomes F_m by van Kampen; the tree does not kill node generators. |
| Connected material and exterior allow many boundary components | False in this smooth bounded embedded category, by the exact H₀ sequence. |
| C∞ nonanalytic seams automatically escape the analytic shared-patch obstruction | Not for the nested shared-open-wall class if candidate Theorem T is accepted; the actual-field SUCP argument remains. |
| A tiny connector has negligible effect on all exact wall constraints | No such estimate or implication is supplied here. All new walls must satisfy exact zero data, not a small residual. |
| Single-plane-wave matching can be tested in finitely many azimuthal modes | Unsupported. The Rellich step here retains every (ℓ,m). |
| A resonant port may be represented by an ordinary single-valued DtN inverse | Unsupported without nonresonance or the full Cauchy relation with kernel and compatibility conditions. This proof uses neither simplification. |
| Theorem T proves full CB or SC uniqueness | Unsupported: a topology-and-data-preserving reduction to its nesting/shared-wall assumptions has not been established. |

## F. Author self-check and acceptance boundary

The crucial local steps have been checked directly against: nonanalytic seams; a thin tangential separation set; zero normal density at isolated points; complex-valued fields; arbitrary real k>0; all m≠0 modes; resonance; and possible hidden components. Nesting removes hidden common-fluid components in T but not in the full target.

No numerical result is claimed. No old verdict, model consensus, CI, archive state, or source-search result is used as a mathematical premise. The author has not run an independent review or verify_proof_service. Lead-owned review should target the tangent-ball selection lemma and the weak reflected equation first. If either fails, the controlled half-strip result remains separately identifiable and the broader candidate must not be promoted.
