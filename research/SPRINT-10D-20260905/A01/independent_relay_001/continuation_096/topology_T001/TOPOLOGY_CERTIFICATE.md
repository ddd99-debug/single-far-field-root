# Topology and category boundary

Evidence status: complete written proofs in authors/TOPOLOGY/PROOF.md and frozen submission01; independent review and actual fresh status are recorded in RESULT.md. This certificate is a supporting diagnostic, not the main physical matching contribution.

## Exact category

Materials are nonempty bounded connected open subsets of R³ with compact one-sided C∞ embedded boundaries and connected exteriors. In this category material plus exterior connectivity already forces boundary connectivity. SC additionally assumes π₁ of the material is trivial. CB does not.

Let M=cl(D), N=S³\D. A collar cover of S³ retracts to M,N, with overlap retracting to ∂M. If b is the number of boundary components and c the number of N components, the integral Mayer–Vietoris sequence, using H₁(S³)=0, gives

    0 → Z^b → Z ⊕ Z^c → Z → 0,

so b=c. Connected exterior means c=1. Conversely b=1 gives connected N; its interior remains connected by a collar, and deleting the point at infinity does not disconnect a 3-manifold. The compact closure and interior have the same homotopy type by a collar push.

If π₁(M)=0, then H₁(M;Z)=0. Universal coefficients give H¹(M;Z)=0, and Poincaré–Lefschetz duality gives H²(M,∂M;Z)=0. Exactness forces H¹(∂M;Z)=0. Each orientable closed boundary surface therefore has genus zero. Since there is one component, it is S². The smooth embedded-sphere theorem in R³ says that it bounds a smooth embedded 3-ball, whose bounded interior is D. Conversely any such ball is SC. Thus SC consists exactly of these smooth embedded balls and SC⊊CB; a standard solid torus is CB and retracts to S¹, so is not SC.

For a finite tree of ball nodes and m solid-torus nodes joined by disjoint positive-radius 1-handles, each leaf attachment has a contractible disk-cross-interval overlap. Van Kampen takes a free product. Balls contribute no generator; tori contribute Z; tree edges contribute none. Hence π₁=F_m. Boundary connected sum adds the genera, giving m, and the object has one 0-handle and m 1-handles. Its boundary and exterior are connected. It is SC exactly for m=0. This proves why a tree of tori never supplies a no-handle design.

## Public primary support actually checked

- Hatcher, *Algebraic Topology*, Theorem1.20, pp43–46, and Mayer–Vietoris §2.2, pp149–150, statements and proofs: https://pi.math.cornell.edu/~hatcher/AT/AT.pdf . Open collar covers and contractible overlap satisfy the exact hypotheses.
- Souza et al., *Characterizations of trivial maps in 3-dimensional real Milnor fibers*, arXiv:1110.5961v1, Lemma2.3 and proof: https://arxiv.org/abs/1110.5961 . Its used statement is the general compact connected orientable 3-manifold implication H₁=0 ⇒ boundary components are spheres; no Milnor-fiber assumption or H₁⇒π₁ converse is imported.
- Hatcher, *Notes on Basic 3-Manifold Topology*, §1.1 Theorem1.1, smooth category and proof pp1–3: https://pi.math.cornell.edu/~hatcher/3M/3M.pdf . This is the smooth embedded sphere result, not a claim about wild spheres.

The exact identifiers, complete statements and source hashes are in authors/TOPOLOGY/SOURCES.md and CHECKSUMS.sha256; the source PDFs and extracted texts are saved there. No C094 navigation map is an axiom.

## Analytic shared-patch obstruction and the old section

Two compact connected embedded real-analytic surfaces without boundary that share a relatively open patch are identical. For completeness take the set of points of one surface at which the two germs agree. It is open and nonempty. It is closed: at a limit point both surfaces pass through the point by compactness; their tangent planes agree as limits of the common tangent planes. Write both as analytic graphs over that plane in a small connected chart. Their difference vanishes on an open part of that chart and hence vanishes identically by the real-analytic identity theorem. Thus their germs agree at the limit. Connectedness completes the proof.

Therefore an analytic connected new material boundary cannot retain an unchanged open old torus patch and also branch away into a connected tube/central component. Passing to nonanalytic C∞ seams avoids this *geometric* identity theorem, but it does not preserve the old response section automatically. The added fluid trace is an infinite-dimensional complex energy variable; true cap edges and resonant conormals change the matching equations. Breaking rotation introduces all azimuthal orders. Analyticity of a Helmholtz field in a fluid neighborhood alone supplies neither the old weighted coefficient bounds nor the old compact tail nor its old two-dimensional real cokernel count. The selected static T/P theorem further obstructs nonanalytic seams when the two actual materials remain nested and share an open wall.

## Why an arbitrary original pair is not reduced to this class

The legal smooth SC pair in authors/TOPOLOGY/ATTACKS.md §C is given by (r−2)²<1/2±x₃/r. Each is explicitly a smooth image of an ellipsoid, hence a ball. Their common exterior has an inner component and an unbounded component; their intersection retracts to S¹; their union has disconnected exterior. Thus intersection, union, fill and split cannot silently preserve all target hypotheses or all physical zero walls. The example is a topology diagnostic, not an equal-data counterpair. No missing historical reduction proof is presumed valid or invalid.

First unproved arrow: full same-plane physical matching for a non-diagonal topology-compatible pair outside the nested shared-wall class. CB and SC remain separately UNRESOLVED.
