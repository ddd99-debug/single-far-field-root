# C096 complete scoped candidate: nested shared-wall rigidity and empty physical port intersection

Fix k>0, d∈S² and the unchanged incident field p(x)=exp(ik d·x), coefficient one. Let D1,D2 be nonempty bounded connected open subsets of R³ with smooth one-sided C∞ boundaries and connected own exteriors Gj=R³\cl(Dj). Let Uj=p+sj be their actual sound-soft total fields: (Δ+k²)Uj=0 throughout Gj, Tr Uj=0 on the complete boundary ∂Dj, sj outgoing, and sj(rθ)=exp(ikr)fj(θ)/(4πr)+O(r^−2).

(T) If D1⊂D2 and ∂D1∩∂D2 contains a nonempty relatively open subset of ∂D1, then equality f1=f2 on all of S² implies D1=D2. C∞ nonanalytic seams and interior resonances are allowed.

(P) Suppose further that D1 is a proper subset of D2 and the two materials coincide near and outside a sphere Σ=∂Bσ crossing material transversely. Suppose the two interior fluid domains Ωj=Bσ\cl(Dj) and the common exterior fluid domain E=(R³\cl(Bσ))\cl(Dj) are connected Lipschitz domains. Let S=Σ\cl(Dj) be the actual edged fluid port, Wj=∂Ωj\S and WE=∂E\S. Let X be the quotient trace space on S of H¹(Ωj) functions zero on Wj; it is the zero-extension H^(1/2) space, with the extra edge integral ∫S|v|²/distS(x,∂S). Define Cj⊂X×X* to be the full weak Helmholtz Cauchy relation with zero real walls Wj, including all zero-Dirichlet eigenmodes. Define Ep⊂X×X* to be the actual affine exterior Cauchy relation in the class of solutions with H¹ energy on every bounded boundary collar, with zero WE and incident p plus outgoing remainder, using outward-from-E conormal. Then

    {(v,η): (v,η)∈Ep, (v,−η)∈C1∩C2}=∅.

More precisely the displayed full relation system is equivalent to existence of actual same-data fields; gluing is valid in H¹ including the edge and retains all real wall sources. Thus this emptiness is unchanged by interior resonance, admissible retuning that preserves the hypotheses, or any exact elimination of port variables. The exterior affine forcing is that of the same original p and is not freely chosen.

(G) In this embedded smooth category, connected material and connected exterior imply connected boundary. SC (simply connected material with connected exterior) is exactly the class of interiors of smoothly embedded closed 3-balls and is a proper subclass of CB (connected material and boundary with connected exterior). A tree joining ball nodes and m solid-torus nodes by disjoint positive-radius 1-handles is a genus-m handlebody with π1=F_m, hence CB for every m, and SC exactly if m=0.

(F) The explicit finite profile/cylinder family in the proof provides applications of (P) with positive final radius ε: nested central ball-like nodes of radii a<b, the same material cylinder crossing Σ, and either the same remote ball (both SC) or the same remote solid torus (both CB, not SC). The equatorial point of radius (a+b)/2 is a non-diagonal witness. In both cases the full physical port intersection is empty at every admissible fixed positive ε and every k>0.

This is a complete scoped obstruction, not a proof or disproof of the full original CB or SC target. Both original targets remain UNRESOLVED. The first unsupported extension is exact full-plane matching or a general obstruction outside the nested shared-wall class. No worldwide novelty or Lean formalization is asserted.
