# Dependencies and scope

The full proof of the exposed-boundary geometry theorem is incorporated into the verifier input before this extension. Its conclusions used here are: physical equal-data exposed tangency forces identical germs and normals; an exposed common patch propagates to a whole connected boundary component; and exposed transverse intersections form finitely many closed curves with the stated constant rational angles. All original incident, regularity, radiation and connected-exterior hypotheses remain in force. These are newly proved prerequisites, not an assumption that the target conjecture is true.

Besides the explicit prerequisites, use the following elementary smooth-domain topology. The boundary of an open component E is closed; if E is a component of the complement of a finite union of closed smooth obstacles, ∂E is contained in the union of their boundaries. At a point away from those boundaries one small ball lies either entirely in the common exterior or entirely in an obstacle, and so cannot meet both E and its complement. A bounded smooth regular open set is determined by its boundary together with its inner side: along any path transversal to the finitely many compact boundary components, membership changes at each crossing. Equivalently, its indicator is constant on every connected component of the complement of its boundary, with those constants fixed by the local inner-side data and the zero indicator near infinity.

# lemma lem:filled_union_reduction

## statement
Part A of the separate normalized statement holds.

## proof
Let E be the unbounded component of G1∩G2. It contains the complement of a large closed ball, so D*=R³\closure(E) is bounded and open. Every Dj is contained in D*: each point of Dj has a ball disjoint from Gj and hence from closure(E).

We show that at every q∈∂E the local E side is a smooth half-neighborhood. Since ∂E⊂Γ1∪Γ2, first consider q on just one boundary, say Γ1. It cannot lie inside D2, since it is approached from E. Thus, after shrinking, q has a neighborhood disjoint from closure(D2). The local G1 half-neighborhood is connected and meets E, so equals E within this neighborhood. If q lies on both boundaries, the absence of exposed transverse crossings says their tangent planes agree. The physical tangency theorem gives identical boundary germs and identical exterior sides. Again the local common exterior half-neighborhood is connected, meets E, and belongs entirely to E. Hence ∂E is a compact smooth embedded hypersurface and E occupies exactly one side locally at every point.

This local one-sided structure proves ∂D*=∂E and R³\closure(D*)=E. For completeness, closure(D*) cannot include a point of E because E is open. Every point outside E either lies on ∂E, where both sides occur and it is in closure(D*), or lies outside closure(E), where it is in D*. Thus the exterior is exactly E and is connected. Smoothness and one-sidedness of D* have already been checked, including any components. So D* is admissible in the original class.

The common total field U=U1=U2 on E solves Helmholtz there, is the original exp(ikx·d) plus an outgoing field, and vanishes on all of ∂D*. Indeed each boundary point has one of the local representations just established, and the corresponding physical Uj has zero trace there. It is smooth up to each such patch. Exterior Dirichlet uniqueness therefore identifies this field with the physical field of D*. Its full far field is the common original one, with no change of normalization or incident amplitude. If D1≠D2, D* cannot equal both. At least one strict inclusion Dj⊊D* gives the asserted nested pair. Hidden common-exterior components have been filled and never used for field equality. ∎

# lemma lem:whole_component_swallowing

## statement
Part B of the separate normalized statement holds.

## proof
Suppose H contains D1∪D2 and has the same physical far field. Let Γ be a connected boundary component of D1 that meets ∂D2 transversely at some r. Suppose for contradiction that q∈Γ∩∂H.

Containment D1⊂H implies that their smooth boundaries at q are tangent with the same exterior normal: two locally transverse boundary graphs, or opposite inner sides, would leave open points of D1 outside H. Also GH⊂G1, and GH is connected; therefore the unbounded common exterior for the pair (D1,H) is exactly GH. Thus q is exposed for this new physical equal-data pair. Tangency rigidity and component propagation imply that Γ is an entire connected boundary component of H with the same inner side as D1.

But D2 crosses Γ transversely at r. In every sufficiently small neighborhood of r, the open set D2 has points on both sides of Γ. One of these sides is the exterior side of H, contradicting D2⊂H. Consequently Γ∩∂H is empty. Since Γ⊂closure(D1)⊂closure(H), every point of Γ must in fact be in H. Compactness then gives dist(Γ,∂H)>0. This argument does not require that r be exposed for the original pair (D1,D2); exposure was used only for the contained pair (D1,H). ∎

# lemma lem:extra_component_in_nested_pair

## statement
Part C of the separate normalized statement holds.

## proof
Let D⊊H be an actual nested pair with equal data. Their unbounded common exterior is GH. If a connected component Σ of ∂H meets ∂D, containment makes the contact tangent with matching exterior normals; it is exposed in GH. The physical contact and propagation theorem makes Σ an entire common component with matching inner side.

If Σ does not meet ∂D, then no point of Σ can lie in D, because D is open and contained in H whereas Σ=∂H. Thus Σ⊂G_D. Compactness and disjointness give dist(Σ,∂D)>0. Equality of physical fields on GH and continuity of U_D through a neighborhood of Σ give U_D=0 at every point of Σ.

At least one component of ∂H must be of this latter type. Otherwise every component of ∂H is an entire common component of ∂D. Consider an arbitrary additional component Γ of ∂D. If it exists, it is disjoint from ∂H and cannot lie in GH, since D⊂H. It therefore lies in H. The exterior G_D is connected and contains points immediately on the exterior side of Γ, which are inside H. A path in G_D from such a point to infinity must cross ∂H, but ∂H⊂∂D is disjoint from G_D. This is impossible. Hence no additional ∂D component exists, and the boundaries of D and H are identical with identical inner sides. The elementary boundary-membership fact stated above gives D=H, a contradiction. We conclude that a complete extra zero component Σ exists. Its bounded side can contain entire components of D, so the claim does not identify that filled side with an open domain wholly contained in G_D. ∎

# lemma lem:exact_closed_crossing_model

## statement
Part D of the separate normalized statement holds.

## proof
Define by its everywhere convergent power series

J1(t)=Σ_(n=0)^∞ (-1)^n (t/2)^(2n+1)/(n!(n+1)!).

Termwise differentiation proves t²J1''+tJ1'+(t²−1)J1=0. This is a definition and direct calculation, not an imported Bessel theorem. The alternating tail estimate after term n=14 gives the following exact rational bounds, also checked by ../bessel_loop_test.py with rational arithmetic:

37486011797530389379129261413/110558977590509176881152000000
 ≤ J1(3) ≤
117143786867282466813411009/345496804970341177753600000,

−26925778420198562/407698691540765625
 ≤ J1(4) ≤
−1795051894679902/27179912769384375.

The first interval is positive and the second negative. The tail bound follows because the ratio of successive absolute terms is t²/[4(n+1)(n+2)]<1 for n≥14 and decreases with n, so the sum lies between the partial sums through n=14 and n=15. The intermediate value theorem supplies t0∈(3,4) with J1(t0)=0. Choose any such zero once and for all. It is simple: if its derivative also vanished, uniqueness for the regular linear ODE at t0>0 would force J1≡0 on (0,∞), contrary to its nonzero linear coefficient at zero.

Put a=b=k/√2, ρ=√(x²+y²), and R=t0/b. Define

V(x,y,z)=sin(az) J1(bρ)(x+iy)/ρ,

where the quotient is extended by its power series at ρ=0. Indeed J1(bρ)(x+iy)/ρ is (x+iy) times an entire power series in x²+y², so V is real analytic on all of R³. In cylindrical coordinates away from the axis, the angular factor is e^(iφ); the displayed ODE gives (Δ_xy+b²)[J1(bρ)e^(iφ)]=0, and the z factor gives ∂_z²sin(az)=−a²sin(az). Since a²+b²=k², (Δ+k²)V=0 everywhere by continuity across the axis.

V vanishes on the plane z=0 and on the full cylinder ρ=R. These surfaces meet orthogonally along the circle C={z=0,ρ=R}. In normal coordinates s=ρ−R and t=z near any point of C,

V=ab J1'(t0)e^(iφ0) st + O((|s|+|t|+|φ−φ0|)^3)

in a smooth local coordinate chart. The quadratic coefficient is nonzero, so every point on C has vanishing order exactly two, and both V and its gradient vanish there. On a parallel nearby circle with fixed small nonzero s,t, the real multiplier sin(at)J1(t0+bs) is nonzero, and V is that multiplier times e^(iφ). Thus the complex phase winds once around such a circle. This is a closed critical intersection curve, not a regular vortex zero: the rank of the zero map on C is zero.

Finally V vanishes identically on the whole z axis. A coefficient-one plane wave plus an outgoing scattered field outside a bounded obstacle has the asymptotic exp(ikx·d)+O(|x|⁻¹), whose magnitude cannot vanish on an unbounded ray. Therefore V is not of the original physical incident-plus-outgoing type, for any direction d. The cylinder and plane are also unbounded; no admissible obstacle pair is asserted. The model is an exact countertest to eliminating the surviving crossing geometry from local Helmholtz and phase arguments alone. ∎

# theorem thm:global_reduction

## statement
In the original fixed-plane-wave physical setting, a distinct equal-data pair with no exposed transverse crossing yields an admissible nested equal-data pair by filling the bounded pockets of its union. Any smooth equal-data common upper obstacle must strictly contain every original connected boundary component crossed transversely by the other obstacle. Every distinct nested pair supplies a complete extra smooth zero-boundary component lying at positive distance in the smaller obstacle's physical exterior, though its bounded side can enclose obstacle material. An explicit entire nonphysical complex Helmholtz field realizes an orthogonal closed critical crossing circle and nonconstant phase, showing that the local PDE and crossing geometry alone do not contradict the remaining crossing alternative.

## proof
These are respectively lem:filled_union_reduction, lem:whole_component_swallowing, lem:extra_component_in_nested_pair and lem:exact_closed_crossing_model. Each lemma proves its own full geometric, physical or auxiliary hypotheses. No auxiliary field is substituted for a physical scattering solution. ∎

# Attempted full-goal continuation and first open line

The new reduction separates two concrete possibilities for an original counterexample. If there are no exposed transverse curves, an actual admissible nested pair exists and therefore a full additional smooth zero component exists in the smaller physical exterior. If there are exposed crossings, they are finitely many closed curves at constant angles from a finite rational set; a smooth equal-data common upper obstacle, if one exists, must replace each crossed component wholesale. Filling the union does not supply that smooth obstacle in this case, because it retains transverse corners. Component propagation proves that retaining old surface patches while locally rounding them cannot repair the construction.

The first open implication is: the complete coefficient-one plane-wave boundary and radiation equations exclude both the additional closed-zero-component possibility and the rational crossing replacement possibility (or enable an exact original pair). Neither the geometric classification nor the explicit auxiliary model establishes that implication. No original-goal success is claimed.

# Reproducibility

Check the incorporated prerequisite proof, the local description of ∂E, all containment/contact arguments, and the exact rational series signs. The source and raw stdout for the one exact series computation are preserved in the parent lane. The proof does not depend on floating-point root finding, an interval numerical scattering approximation, or a changed incident field.
