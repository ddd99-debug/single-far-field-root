# Full seam-source consequence

This is the downstream physical interpretation of the complete-mouth candidate, not an additional independent theorem submission. Until req2 returns it remains conditional on S2's author proof; after any scoped acceptance its dependency is the complete S2/P2, not the verdict alone.

On a fluid neighborhood of a mouth patch use z=h(x) as normal coordinate, and set V-=U, V+=aU+b(U composed with r). The actual one-sided jumps are

[V]=(a+b-1)U|H,
[partial_nu V]=(a-b-1)partial_nu U|H.

For a compactly supported smooth test phi in that fluid neighborhood, integration by parts on the two sides gives

<(Delta+k^2)V,phi>
=integral_H [partial_nu V] phi dS - integral_H [V] partial_nu phi dS.

Thus the single and double layer terms are both retained. Their vanishing as a distribution forces both jumps to vanish separately: choose test functions with arbitrary value and zero normal derivative, then arbitrary normal derivative and zero value. It is not enough for one integrated moment or the imaginary flux to vanish.

Under S2's hypotheses, both actual trace functions on the ENTIRE mouth are nontrivial. Consequently any row (a,b) other than (1,0) leaves a nonzero distribution on at least one open mouth patch. In particular the plane-preserving row a+b=1 with b nonzero leaves the normal source -2b partial_nu U, which is nonzero somewhere. This conclusion is about the exact actual U, not finite quadrature or a sampled residual. Every old obstacle boundary and its actual normal source remains present elsewhere.

Cancelling that distribution by an independently chosen active layer is not an original sound-soft construction. A physical correction must solve the complete outgoing/boundary problem and retain the desired new whole zero walls. The old cutoff-and-correction identity already shows that a correction on unchanged geometry can simply undo the proposed field change; that identity is an antecedent, not a new result here. No such coupled new-wall correction has been constructed in this substep.

This explains the physical obstruction supplied by the mouth theorem: the proposed exact transplant fails the homogeneous PDE itself at its interface, even before an approximate residual could be mistaken for a physical endpoint. It does not prove a lower bound for arbitrary corrected constructions or exclude general same-data pairs.
