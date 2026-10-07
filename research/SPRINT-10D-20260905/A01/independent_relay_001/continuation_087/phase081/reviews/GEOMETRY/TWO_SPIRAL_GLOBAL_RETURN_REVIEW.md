# Independent geometry review of the global two-monopole return

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE / NEW_CONTEXT. This is a nonauthor review of the lead's new full proof. The lead supplied the proposed similarity invariant and accessible-plane outline before the exact proof was saved; this exposure is disclosed. The calculations and implications below were reconstructed independently, without a child, model session, verifier, or canonical-state edit. Original target remains UNRESOLVED.

## Exact frozen input and finding

Reviewed in full: phase_081/lead/TWO_SPIRAL_GLOBAL_RETURN.md.

SHA256: e8272143ebaaa3bf672cda12b41b43eb0048ad42433707204641eb93f480606f.

The earlier enclosure-only STRATEGY V2, SHA256 473063618dbec3529c21671fe5c873110d28b40630382b1a72d983f81cd8ef5c, was independently checked in TWO_SOURCE_ENCLOSURE_V2_REVIEW.md. That earlier review remains unchanged. The current proof adds an actual global return and permits general distinct coplanar real centers and unequal positive parallel imaginary heights. No acceptance of that extension was inherited from V2.

Finding: no unsupported implication found in the exact scoped proof. In particular, source enclosure is genuinely removed by the planar accessibility argument; it is not silently imposed. This is an exclusion of the stated explicit far-field family from actual single-plane sound-soft responses. It is not arbitrary-pair uniqueness, a same-data counterpair, or exclusion of all two-center/multipole fields.

## Exact statement and physical normalization checked

Fix the ORIGINAL k>0 and d∈S², and incident p(x)=exp(ikx·d) with coefficient one. Let c1,c2 belong to P={x:x·d=s0}; let β1,β2>0; and assume the complete closed disks Kj={x∈P:|x-cj|≤βj} are disjoint. With both C1 and C2 nonzero, define

 Rj=sqrt((x-cj-iβj d)·(x-cj-iβj d)),  Re Rj>0 off Kj,
 q=Σ_(j=1,2) Cj exp(ikRj)/Rj.

The selected conclusion is: no nonempty original admissible bounded smooth one-sided sound-soft obstacle with connected exterior has scattered far field equal to q's, for this original incident plane.

The dot product in Rj is complex bilinear. Off Kj its argument avoids the nonpositive real axis: its imaginary part is -2βj(x·d-s0), and on P it is negative or zero precisely on Kj. Thus the chosen branch is well-defined and analytic on the stated complement, including all locations where the proof evaluates it. Direct differentiation gives ∇Rj·∇Rj=1 and ΔRj=2/Rj, hence Helmholtz for each summand. Its uniform large-distance expansion gives the exact physical far field in the exp(ikρ)/ρ convention:

 F_q(θ)=Σ_j Cj exp(-ikθ·cj) exp(kβj θ·d).

There is NO additional k^-1 in this physical-coordinate convention. On P, however, setting r=kR1 and s=kR2 correctly converts the zero equation to

 (kC1) f(r)+(kC2) f(s)=-exp(iks0),  f(t)=exp(it)/t.

The right-hand side is nonzero and both spiral coefficients are nonzero. Thus the dimensionless invariant is used without changing the original frequency, amplitude or direction.

## Analytic extraction, orientation and rigidity

The independent derivative calculation gives

 f'=exp(ir)(ir-1)/r²,
 f''=exp(ir)(2-2ir-r²)/r³,
 Im(conj(f')f'')=1/r²,
 σ=|f'|=sqrt(1+r²)/r²,
 κ=r⁴/(1+r²)^(3/2)>0,
 dκ/dℓ=r⁵(r²+4)/(1+r²)^3,
 I=(dκ/dℓ)/κ²=(r²+4)/r³,
 I'=-(r²+12)/r⁴<0.

Multiplication by any nonzero complex number is orientation-preserving as a real-plane map. Scaling by L>0 changes κ to κ/L and dκ/dℓ to (dκ/dℓ)/L², leaving I invariant. These are direct consequences of the signed-curvature formula and dℓ/dr=σ.

For a f(r)+b f(s)=c with a,b,c nonzero, at every solution a real component of b f'(s) is nonzero. The real-analytic implicit-function theorem supplies a unique local graph s=η(r). An independent real component restricted to that graph is a single analytic scalar. Accumulating distinct solutions therefore force an interval of solutions by the one-variable identity theorem. This justifies the analytic arc even at rank-one Jacobian points; no unproved extraction from an arbitrary zero set is used.

Differentiating a f(r)=c-b f(η(r)) gives η'≠0. Equality of signed curvatures gives κ(r)/|a|=sign(η')κ(η(r))/|b|, so η'>0. The minus sign in -b is a rotation by π, not a reflection. With the same increasing orientation, the two descriptions have equal arclength curvature invariant, hence I(r)=I(η(r)). Strict decrease implies η(r)=r. Then (a+b)f(r)=c on an interval forces a+b=0 by differentiation and therefore c=0, a contradiction. The two-radius solution set is locally discrete.

Both exclusions are essential: when c=0 and a=-b, r=s is an analytic arc; when one of a,b is zero, a fixed radius can leave the other free. The physical statement expressly avoids these cases.

## General-radius map and complete planar zero set

On P\K the radii are positive real, where K=K1∪K2. For fixed positive r,s the preimages satisfy

 |x-c1|²=β1²+(r/k)²,
 |x-c2|²=β2²+(s/k)².

Subtracting gives a genuine line in P because c1≠c2, guaranteed by disjoint nonempty disks. Intersecting that line with either circle gives at most two points, also in tangent or empty cases. Unequal βj and arbitrary coplanar center positions do not alter this finite-fiber conclusion.

The full zero set Z={x∈P\K:p(x)+q(x)=0} is relatively closed by continuity. A sequence of distinct zeros converging off K would give radii converging to a positive solution; its isolation forces one fixed radius pair eventually, whose fiber is finite. Thus Z is locally discrete in P\K. It follows that any compact subset of P\K contains only finitely many Z points. Accumulation at a branch disk or at infinity is not excluded or needed.

## Reconstruction of the global physical return

Suppose an actual admissible D has this far field. Let G=R³\cl(D) and U=p+s be its actual field. Outside a large ball, s-q is outgoing with zero far field. The spherical Rellich argument makes it zero there; analytic unique continuation extends equality only on the unbounded component of G\K. This is the exact domain used below.

Let F∞ be the unbounded component of the open planar set P\(cl(D)∪K). It exists and is unique because the removed set is bounded and the outside of a sufficiently large planar disk is connected. Components of a planar open set are path connected. Every point of F∞ can therefore be joined within F∞ to the far exterior; this is a path in the actual three-dimensional common fluid domain. Consequently U=p+q on F∞, with no equality claimed in hidden components or inside material.

If y∈∂_P F∞\K, then y∈cl(D). Indeed if y were outside both closed sets, a small connected planar neighborhood in their complement meeting F∞ would place y in F∞ itself, contradicting that F∞ is open and y is its boundary point. Nor can y lie in the open set D, since points outside cl(D) approach it from F∞. Hence y lies on the actual complete wall ∂D. Taking the limit from F∞, the actual zero Dirichlet trace and continuity of the explicit formula give p(y)+q(y)=0. Therefore

 ∂_P F∞\K ⊂ Z.

Next M=P\(K∪Z) is path connected. The complement of two disjoint closed planar disks is path connected. A compact connecting path lies at positive distance from K; a sufficiently small compact tube around it is still disjoint from K and contains only finitely many Z points. Small disjoint planar detours around those points, avoiding the chosen endpoints, produce a path in M. This argument allows infinitely many Z points overall and possible accumulation at K.

F∞∩M is nonempty: far away on P, p=exp(iks0) has modulus one and |q|≤|C1|/R1+|C2|/R2 tends to zero, so those exterior points are outside Z. It is relatively open in M. Its relative boundary is empty because any such point would belong to ∂_P F∞ outside K, already contained in the removed Z. Thus it is also relatively closed, and connectedness yields M⊂F∞. In particular,

 cl(D)∩(P\K) ⊂ Z.                                    (*)

This is the key new physical conclusion. It follows from actual zero trace and accessibility; it is not a source-enclosure assertion.

## Rim contradiction with an explicit exterior approach

Take any unit vector v tangent to P and y=c1+β1 v on the rim of K1. The positive separation of the closed disks keeps y away from K2. Point y cannot belong to D: an interior three-dimensional ball around y would contain a nonempty planar open set outside K, which by (*) would lie in locally discrete Z. Thus y is either in G or on ∂D.

Use the explicit ray x_t=c1+(β1+t)v, t>0 small. It is outside both disks and

 R1(x_t)=sqrt(2β1 t+t²)→0,
 R2(x_t)→sqrt(|y-c2|²-β2²)>0.

On P the exponential factors have modulus one. Therefore the reverse triangle inequality gives

 |p(x_t)+q(x_t)| ≥ |C1|/R1(x_t)-1-|C2|/R2(x_t) → ∞.

In particular for all sufficiently small t these points are automatically outside Z. They lie in M⊂F∞ and are genuine fluid points accessible from infinity. The established equality gives |U(x_t)|→∞. Yet y is in actual fluid or on an actual smooth one-sided boundary. Interior regularity in the first case and the original smooth Dirichlet boundary regularity in the second make U bounded in its nearby exterior. Contradiction.

This explicit approach also resolves any concern about choosing a sequence through infinitely many possible planar zero points. No actual field was evaluated through a solid, no branch disk was crossed, and no source-face or rim term was discarded.

## Scope, dependencies and first remaining boundary

The proof's new conclusion applies to two NONZERO monopoles with real centers in a single plane perpendicular to the original d, positive imaginary shifts parallel to d, and disjoint complete disks. It covers unequal magnitudes/phases and unequal disk radii, as well as C1's exact optical-matched example. It does not cover one zero coefficient by this argument, three or more centers, multipoles, overlapping disks, nonparallel imaginary shifts, arbitrary real-center locations, or arbitrary physical scattering fields.

The domain argument uses original boundedness, the genuine full sound-soft trace, smooth one-sided boundary regularity, and the actual connected exterior. Its analytic inputs are the elementary implicit/identity theorems, Rellich outside a ball, and unique continuation only on the declared common component. The latter can be read directly from spherical outgoing expansion and analyticity of Helmholtz solutions. No current verifier, finite-mode fit, numerical evidence, or optical-theorem sufficiency was used. The targeted native curvature search and exact reconstruction are persisted in memory; its unrelated results supply no premise.

No first false or unproved line was found in this frozen scoped proof. The first unsupported promotion would be to treat exclusion of this explicit two-monopole far-field family as exclusion of every possible response or every hypothetical original same-data pair. General original uniqueness or construction of an exact admissible counterpair remains open.

Reproduction: check f', f'', σ, κ and I; perform the analytic local-graph step; subtract the two distance equations; prove the displayed boundary inclusion and (*); finally use the explicit rim ray. These are exact symbolic and topological arguments, with no executable or package required.
