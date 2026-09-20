# Mechanism U: field-specific nonlinear repair and hostile physical test

AUTHOR_RESEARCH; no fresh acceptance. This continues U_TRANSPORT rather than introducing a third mechanism. Fix the original k,d and any nonempty original-admissible D with its exact U=p+s_D.

## 1. The actual nonlinear equation, not an all-fields metric requirement

Let Phi:G_D -> G_E be a smooth diffeomorphism equal to the identity outside a compact set, mapping the complete boundaries, and set Psi=Phi^{-1}, v=U composed with Psi. Then v has exactly the original unit incident plane and original far field outside that set, and zero on the whole new boundary by construction. The necessary and sufficient remaining Euclidean PDE equation is the COMPLEX equation

R_Psi[U](y) = (D Psi D Psi^T-I):D^2 U(Psi(y))
             +(Delta Psi) dot grad U(Psi(y)) = 0.                 (F1)

This follows directly by differentiating v twice and using (Delta+k^2)U=0; the k^2 U term cancels. It is two real equations for the map, but that count is not an inverse, a free boundary construction or a proof of existence. The old U, all components, and both derivative terms are fixed in(F1). Requiring the entire pushed-forward medium to equal the Euclidean medium is sufficient, but is NOT necessary for just this one U. We now falsify that stronger requirement using an actual physical field.

## 2. Actual nonrigid exact solutions of(F1), with unchanged obstacle

Write U=u+i v0 with real u,v0. On a ball where Z=grad u cross grad v0 is nonzero choose a real compactly supported smooth chi and X=chi Z. The flow Phi_t of X has X dot grad U=0. Hence U composed with Phi_t^{-1}=U EXACTLY. For a nonzero compactly supported X the flow is nonrigid for some small t; a rigid Euclidean motion equal to identity on an open exterior set is identity. Thus(F1) has actual nonrigid solutions even though the full pushed-forward metric is not Euclidean. All original boundaries and the field remain unchanged. This is a gauge family, not an original pair.

Such a nonzero Z exists for every nonempty actual sound-soft obstacle. Here is a boundary argument, included to avoid replacing the test by an arbitrary local Helmholtz function. Let alpha=partial_nu U on a boundary patch. Alpha cannot vanish on an open patch: zero Dirichlet and Neumann data allow local zero extension satisfying Helmholtz distributionally; interior regularity and unique continuation would force U=0 throughout connected G_D, contradicting p+s_D at infinity. Thus a patch with alpha nonzero exists.

On no connected open subpatch where alpha is nonzero can its argument be constant. Otherwise for some beta, Im(exp(-i beta)U) has zero Dirichlet AND Neumann Cauchy data on that patch. The same local extension/continuation gives Im(exp(-i beta)U)=0 throughout G_D. Along far-away points on the d-axis with plane phases beta and beta+pi/2 the outgoing scattered part tends tozero, a contradiction. Therefore a local smooth phase of alpha has a nonzero tangential derivative somewhere. Equivalently Im(bar(alpha) grad_Gamma alpha) is nonzero somewhere.

In signed normal coordinates x=y+s nu(y), Taylor expansion from the ACTUAL smooth whole-boundary solution gives
U(y,s)=s alpha(y)+O(s^2), partial_s U=alpha+O(s),
grad_tan U=s grad_Gamma alpha+O(s^2).
For a tangent vector tau with Im(bar(alpha) partial_tau alpha) nonzero,
det[[partial_s u,partial_tau u],[partial_s v0,partial_tau v0]]
 =s Im(bar(alpha) partial_tau alpha)+O(s^2),
which is nonzero for sufficiently small positive s. Thus Z is nonzero on an actual exterior ball. The selected compact cutoff is supported there, away from all walls; every original component remains fixed.

## 3. Why the gauge does not move a zero wall

If a smooth real X satisfies X dot grad U=0 up to the whole boundary, then at every regular point alpha nonzero it has X dot nu=0, since grad U=alpha nu. The regular points are dense by the preceding Cauchy argument. Continuity implies X dot nu=0 everywhere. Its flow preserves D. Thus the simplest field-specific exact repair solves(F1) but gives only the diagonal physical configuration. This is an ACTUAL physical test, not a purely abstract operator counterexample.

More generally suppose Phi_t is a C^1 path of smooth diffeomorphisms, identity at infinity, and EVERY v_t=U composed with Phi_t^{-1} solves the original homogeneous Helmholtz problem on G_{D_t}, with whole zero boundary and the same unit plane. Its Eulerian derivative w_t is homogeneous on the instantaneous exterior, zero outside a large ball and has boundary value -h_t partial_nu v_t on EVERY component. Interior unique continuation gives w_t=0 on connected G_{D_t}; density of nonzero normal derivative gives h_t=0 everywhere. Hence every D_t is fixed, up to reparametrization. This path claim is conditional on a differentiable physical path and is classical shape rigidity, not an argument that an isolated pair has such a path.

The linearized version of(F1) at identity is H(X dot grad U)=0 with X compactly supported. It forces X dot grad U=0 by unique continuation, precisely the gauge kernel just exhibited. Dimension counting in(F1) therefore gives no boundary-moving infinitesimal direction.

## 4. Where a finite field-specific construction still could hide

A single nontrivial diffeomorphism satisfying(F1) and mapping G_D to a different G_E need not lie in the identity component of the set of maps satisfying(F1), even if it is isotopic to identity as an ordinary diffeomorphism. An arbitrary isotopy changes the PDE at intermediate times. We have neither proved that every original pair admits this representation nor that all such finite solutions are connected by physical maps. The path argument cannot be promoted to uniqueness or nonexistence of isolated pairs.

The universal Euclidean-coefficient argument has therefore been REPAIRED in scope: it excludes a universal arbitrary-geometry transport, while the exact one-field equation admits nonrigid gauge maps but no wall motion along an actually given differentiable isodata family. A non-diagonal isolated solution of(F1), including whole geometry and connected exterior, remains unconstructed and unexcluded. This is the precise researched boundary of mechanism U; it is not yet the stage stopping decision because discrete transplantation is still being tested.

