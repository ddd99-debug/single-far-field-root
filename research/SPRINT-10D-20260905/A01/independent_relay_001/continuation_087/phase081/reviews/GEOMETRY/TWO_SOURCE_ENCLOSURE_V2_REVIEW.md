# Independent geometry review: complete two-source enclosure exclusion

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE / NEW_CONTEXT. This is a nonauthor review of the exact STRATEGY proof and the lead-authored strengthening. The lead supplied the proposed invariant before V2 was read; the derivative, scaling, orientation, analytic extraction and enclosure argument were reconstructed independently. No child, model session, verifier, or canonical-state operation was used. Original target remains UNRESOLVED.

## Frozen inputs and result

All paths below are under phase_081/tasks.

| Input actually read | SHA256 |
|---|---|
| STRATEGY/FOLLOWTHROUGH_DECISION.md | 04bbec567fcb3a6d78b88bd33411f9eea8cc7a631de2e5c02983ffd606026b5a |
| STRATEGY/TWO_SOURCE_ENCLOSURE_V2.md | 473063618dbec3529c21671fe5c873110d28b40630382b1a72d983f81cd8ef5c |
| C1/TWO_SOURCE_FOLLOWTHROUGH.md | 6afd484f0ed7a367a128e9964e237cc294b42e36bcf2405d2976751649ba1834 |

The requested C1/TWO_SOURCE_RETURN_TEST.md was absent; the last row is its actual available follow-through path. The earlier one-center packet was consulted only for branch/field definitions, not imported as a carrying no-wall theorem.

Finding: no unsupported implication found in V2's complete source-enclosure theorem. V1's equal-magnitude result is supported; V2 correctly removes that magnitude equality. The result covers arbitrary TWO NONZERO complex coefficients in the specified source geometry. It does not cover arbitrary locations/orientations of complex centers, the one-zero-coefficient case, or arbitrary physical obstacles that are not known to enclose the complete disks. V1's strategy assessments of B1/D2 are outside this particular review.

## Exact statement checked

In dimensionless coordinates X=k(e1·x_phys,e2·x_phys,d·x_phys), with e1 perpendicular to d and e2=d×e1, retain p=exp(iz) with coefficient one. The complete source disks are K_±={(x,y,0):(x∓2)^2+y^2≤1}. On their common complement choose the positive-real-part branches

 R_±=sqrt((x∓2)^2+y^2+(z-i)^2),
 U=exp(iz)+A exp(iR_+)/R_+ + B exp(iR_-)/R_-,  A B≠0.

The selected theorem excludes every bounded nonempty open D with K_+∪K_- compactly contained in D and U=0 on all of ∂D. No regularity or connectedness of D is needed for this mathematical zero-wall exclusion. Its application to an original admissible sound-soft obstacle is therefore legitimate under the additional source-enclosure hypothesis.

## Reconstruction of the carrying analytic steps

For f(r)=exp(ir)/r, r>0, I recomputed

 f'=exp(ir)(ir-1)/r²,
 f''=exp(ir)(2-2ir-r²)/r³,
 Im(conj(f')f'')=1/r²,
 σ=|f'|=sqrt(1+r²)/r²,
 κ=r⁴/(1+r²)^(3/2),
 κ'=r³(r²+4)/(1+r²)^(5/2).

Thus κ>0 and f' never vanishes. With dℓ/dr=σ,

 dκ/dℓ=r⁵(r²+4)/(1+r²)^3,
 I=(dκ/dℓ)/κ²=(r²+4)/r³,
 I'=-(r²+12)/r⁴<0.

Complex multiplication by C≠0 is a rotation and positive scaling |C|, not a reflection. It scales κ by |C|^-1 and dκ/dℓ by |C|^-2, so I is unchanged. Translation is irrelevant. These transformation laws follow directly by differentiating the curves and their speed.

For A f(r)+B f(s)=c0≠0, the derivative B f'(s) is nonzero. At every solution one fixed real projection of that derivative is nonzero. The projected equation therefore gives a unique real-analytic graph s=η(r) locally. Restricting an independent real component to this graph yields a single real-analytic scalar. Any accumulating sequence of distinct full solutions has distinct r coordinates; its scalar zeros accumulate and force an interval of full solutions. Thus an analytic arc is actually derived, rather than assumed from arbitrary zero-set geometry.

On that interval A f(r)=c0-B f(η(r)). Differentiation forces η'≠0. The signed curvature of the left side is positive; the right side has sign(η')κ(η)/|B|. Hence η'>0. In particular there is no orientation-reversal loophole from the minus sign on B, which is a rotation by π. The curves now have the same increasing orientation and arclength curvature invariant, so I(r)=I(η(r)). Strict monotonicity gives η(r)=r. Then (A+B)f(r)=c0, whose derivative forces A+B=0, contradicting c0≠0. Positive-radius solutions are therefore isolated.

This independently checks V2's strengthening. The equal-magnitude argument in V1 is the valid shorter special case obtained from strict monotonicity of κ itself. No similarity or global simplicity assumption on the spiral was inserted.

## Reconstruction of geometry and complete boundary closure

On Π={z=0} outside the FULL closed disks, both radii are positive real and p=1. Hence zeros solve A f(r)+B f(s)=-1. Their distance map is finite-to-one, including on y=0:

 x=(s²-r²)/8,
 y²=r²+1-(x-2)².

For any positive pair there are at most two preimages. Continuity of the radii and the proved local isolation of radius pairs rule out accumulation of distinct planar zeros away from the disks. The zero set is also relatively closed there by continuity of U. Consequently its intersection with each compact set disjoint from the disks is finite. The proof neither needs nor asserts globally finitely many zeros near a source or at infinity.

If D existed, O=D∩Π would be a bounded nonempty planar open set, because the disks are inside D. Its relative boundary obeys ∂_Π O⊂∂D∩Π: a point in the planar closure is in the ambient closure, and an ambient interior point would also be planar interior. This planar boundary is compact. Compact containment of the disks places it a positive distance from every face and rim source. Since the ENTIRE physical boundary is required to be zero, ∂_Π O is a compact subset of the locally discrete zero set, hence finite.

A bounded nonempty planar open set has infinitely many boundary points: from one interior point, each planar ray has a first positive finite exit radius, and its exit is a boundary point. Distinct directions give distinct exits. This contradicts finiteness. No transversality of Π with ∂D, regular planar section, Jordan curve extraction, finite number of components, or connected exterior is used in this topological contradiction. It therefore handles disconnected candidate material and arbitrary numbers of planar boundary components.

## Physical domain, normalization, and limitations

The explicit field solves Helmholtz and is outgoing outside the complete disks. All wall values used above lie outside those disks. If an original admissible D contained the full sources and had the required complete trace, its entire exterior would be in this branch domain; direct exterior uniqueness would identify q with its actual scattered field. No evaluation of an unknown actual field through a solid is used. Removing the source-enclosure assumption requires another argument; it is not a consequence of this review.

The coordinate change preserves the original fixed k,d and incident coefficient one. For clarity, its physical far field in the exp(ikρ)/ρ convention would be

 f_phys(θ)=k^-1 exp(θ·d)[A exp(-2i θ·e1)+B exp(2i θ·e1)].

The factor k^-1 comes from the dimensionless radius kρ. V2's wall theorem needs no far-field renormalization or changed incidence, and this factor does not affect the zero-wall argument.

Both nonzero coefficients and the nonzero right-hand side matter. If one coefficient is zero, a single fixed radius can yield a whole planar circle; the discreteness claim then fails. If c0=0 and A=-B, r=s is an actual analytic solution arc. V2 expressly excludes both circumstances. The optical-theorem-matched equal-coefficient choice is included, but optical matching supplies none of the proof and cannot substitute for a whole wall.

## Dependencies, reproduction, and first unsupported extension

The proof uses the displayed derivative computations, real-analytic implicit and identity theorems, continuity/compactness, and elementary planar ray exits. Native theorem search was actually run for the curvature step; it returned unrelated spherical-curve and homogeneous-three-manifold curvature results, neither imported. The exact search output and preliminary calculations are persisted in native memory. No numerical computation, truncation, or verifier output is involved. Reproduce by deriving σ,κ,I, applying the local graph argument, and then using the explicit radius map and compact planar boundary.

No unproved line remains in the scoped V2 enclosure implication found by this review. The first unsupported stronger extension at these frozen bytes is: an arbitrary actual obstacle realizing the displayed far field must be excluded even without known enclosure of the source disks. The lead's separate accessible-equator proposal is not part of V2 and is not accepted merely from its outline. The original arbitrary-pair uniqueness or exact-counterpair problem remains unresolved.
