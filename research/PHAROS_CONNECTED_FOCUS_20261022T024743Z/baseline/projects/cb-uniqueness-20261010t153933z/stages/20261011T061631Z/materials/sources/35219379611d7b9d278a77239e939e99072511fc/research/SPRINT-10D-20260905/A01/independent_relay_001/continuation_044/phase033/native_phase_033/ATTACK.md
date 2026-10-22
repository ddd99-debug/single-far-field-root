# Executed downstream tests: one changed cluster, common sources, reciprocity

AUTHOR_ONLY. This file was developed after actual req1 was dispatched. It is OUTSIDE that request and inherits no verifier verdict. Its calculations are not accepted original-goal results. The first attempt below tests a concrete possible transfer from the proposed physical recombination theorem; it does not construct an original pair.

## 1. The attempted original-target advance

Exploratory claim: after extracting one changed cluster from a no-exposed-transverse actual pair, the common components could also be removed without changing the plane or far field. If true, the ambiguity would reduce to a pair supported on that single cluster without a scattering background. In particular a pure addition with empty inner cluster would be excluded by the empty-obstacle argument.

This is stronger than the submitted theorem and is NOT assumed. The precise test is to retain the common normal source and calculate whether the whole-wall equality forces its radiating part to vanish. A second possible repair tests whether reciprocity exchanges an invisible added component with its background obstacle. A third tests whether repeated recombination produces infinitely many actual members. Each test uses the actual fields, not arbitrarily prescribed densities.

## 2. Extracting one actual changed cluster

Subject to the complete req1 theorem, choose one noncommon cluster O. Choose all other clusters identically in two hybrids. The resulting ACTUAL pair is

 D^- = C union A,    D^+ = C union O,

where closure(A) is compactly contained in O, A is a finite union of complete smooth components and may be empty, while C consists of the common choices outside closure(O). All these component closures are positively separated. C may be empty, but no deletion of a nonempty C has yet been made. This gives an actual pair differing in ONE cluster, not merely a domain comparison. No equality in a buried common-exterior component is used: the theorem has proved that the common exterior is connected.

Let T_C,T_A,T_O denote the actual normal sources on these indicated surfaces. The two actual fields agree in an exterior collar of EVERY C component, so their full normal sources on C agree. Thus

 T^- = T_C + T_A,    T^+ = T_C + T_O,
 L_k w = T_A - T_O,    w = 1_(O minus closure(A)) U^-.

Here w is the nonzero compact H1 shell field. All entire Helmholtz moments of T_A-T_O vanish. The common source T_C is absent from this DIFFERENCE, but it is present in each complete physical source. That distinction is exactly the issue tested next.

## 3. Exact common-component deletion test

Use Phi_k(x)=exp(ik|x|)/(4pi|x|), with L_k Phi_k=-delta. For every compact smooth-surface normal source T, V_T=Phi_k*T is outgoing and has far field

 V_T^infty(hat x)=(1/(4pi)) <T,exp(-ik hat x dot y)>.

For an actual zero-extended total u with source T one has

 u=p-V_T.

Indeed u-p+V_T solves Helmholtz on all R3 distributionally, is smooth by local elliptic regularity, and is outgoing, hence zero by the entire-outgoing argument supplied in req1. The representation holds as an H1_loc identity, including the obstacle interior. For a smooth surface the single-layer potential has continuous value trace and lies in H1_loc; its normal jump is exactly the distributional source, so no source is lost in this formula.

For the cluster pair the effective local incident field near closure(O) is therefore

 q_eff = p - V_(T_C),
 u^- = q_eff - V_(T_A),   u^+ = q_eff - V_(T_O).

It is a true Helmholtz field on a neighborhood of closure(O), because C is separated. It is not automatically a globally entire incidence or the original p. The formula does not authorize replacing q_eff by p.

There is a precise criterion for deletion while retaining the SAME full datum: C can be deleted from both hybrids, giving the actual obstacles A,O with the original plane and the original full far field, if and only if

             V_(T_C)^infty = 0.                         (D)

Sufficiency: Rellich and connectedness of the exterior of C make V_(T_C)=0 throughout that exterior. Hence u^-+V_(T_C) has source exactly T_A, is a smooth Helmholtz field on G_A, has the same outgoing part outside a large ball, and its trace on boundary(A) is still zero because that boundary is outside C. It is the actual sound-soft field of A by exterior uniqueness. The identical argument applies to O and u^+. Entire regularity through C here is a CONSEQUENCE of cancellation of its distributional source, not an assumption. Empty A is handled by the same entire-outgoing argument.

Necessity: if A alone has the same datum, its actual field equals U^- on the connected exterior of C union A. Their zero extensions consequently differ only on C: u^- - u_A = -1_C U_A. Near boundary(A) their fields and derivatives agree, so the source difference is exactly T_C. It is a compactly supported field difference, whose source has zero entire Helmholtz moments and zero far field. Thus(D) follows. It already suffices to assume deletion preserves the datum for D^-; the implication for D^+ then follows by sufficiency.

If C is nonempty, T_C itself is nonzero: vanishing of its density on the whole boundary of any C component, together with the zero value trace, would let the exterior field be extended by zero through a boundary chart as a distributional homogeneous Helmholtz solution. Analytic continuation would force the original total field to vanish on its connected exterior, contradicting p+O(1/r). Nevertheless T_C!=0 does NOT imply failure of(D), because nonzero compact normal sources can be nonradiating. We do not make that inference.

The first unsupported line of the proposed deletion argument is exactly(D). The actual full equal-data identity gives moments of T_A-T_O, not moments of T_C. The shell equation supplies no missing T_C term. This is NOT an actual counterexample to the stronger distinct-pair deletion conjecture: no original distinct pair is known. It is an exact diagnosis of what the proposed proof has not established. A one-obstacle example or an auxiliary-incidence example cannot refute that distinct-pair claim.

## 4. Reciprocity repair, executed on the actual addition configuration

Consider the possible A=empty case. The cluster reduction then gives C and C union O with the same datum; the actual field U_C vanishes on the whole boundary of O. A proposed repair is that reciprocity might imply O alone has the same datum, reducing to the classical disjoint-obstacle contradiction.

Let U_O be the actual scattering solution of O alone for p; it exists independently of whether it agrees with U_C. Apply the bilinear Green identity to U_C,U_O in the exterior of C union O truncated by a large sphere. On boundary(O), both values vanish under the current whole-wall hypothesis. On boundary(C), only U_C is known to vanish. With normals pointing out of the solids the inner-boundary term is

                 integral_boundary(C) U_O partial_nu_C U_C dS.

The term is not zero by the available conditions. With far-field normalization s=exp(ikr)F(hat x)/r+O(r^-2), the sphere term is -4pi(F_O(-d)-F_C(-d)). This follows without stationary-phase shorthand by applying the Green identity to p and the outgoing difference; the outgoing-outgoing bilinear term has zero limit. Thus the exact scalar consequence is

 4pi(F_O(-d)-F_C(-d))
       = integral_boundary(C) U_O partial_nu_C U_C dS.       (R)

It does not force even this scalar difference to vanish, much less full angular equality. The usual reciprocity relation for a SINGLE obstacle exchanges its incidence and observation directions; it does not exchange two different obstacles. Using a test incident plane exp(-ik hat x dot x) gives the corresponding physical response of O and retains an unknown C-boundary term as well. The attempted transfer therefore stops at a specific full boundary trace, not at a numerical residual.

Again this is not a proof that reciprocal exchange is false under every possible exact-pair hypothesis; no exact counterexample has been fabricated. The direct Green/reciprocity derivation has not supplied it. A nonempty physical common background remains in the original problem.

## 5. Iteration and the finite-fiber repair test

The proven cluster choices form a Boolean family indexed by subsets J of the m NONCOMMON outer clusters. Union and intersection of two hybrids correspond to union and intersection of J. Applying the same construction to members of that family cannot add a new component or a new boundary: within each original cluster the only available choices remain A_i and O_i. Consequently this exact iteration closes after at most 2^m members; no infinite actual fiber is produced by repetition. This is a direct set calculation, not an invocation of phase009's historical verdict.

The two-member problem is therefore not contradicted by finite hybrid recombination. To grow the family further requires an additional actual zero wall or a new transverse/geometry argument. It cannot be obtained by renaming a subset, varying an incident coefficient, or smoothing a transverse union corner while assuming the full zero trace survives.

## 6. Researched boundary

The successful physical action is the complete req1 candidate: an actual no-exposed-transverse pair generates actual admissible min/max and cluster hybrids. This supplies an explicit transfer from that branch of arbitrary original data, rather than an assumed continuation sequence. The next deletion/reciprocity/infinite-family attacks have been executed above and stop at the exact common-source/trace obstruction. No further claimed uniqueness theorem is extracted from those failures.

One first open arrow for this branch is: rule out, or construct, an ACTUAL one-cluster pair C union A versus C union O with the SAME p and full datum, including the possibly nonradiating common source and all complete boundaries. The transverse-circle branch also remains available; this branch choice does not replace the full original target. This checkpoint does not claim that all approaches are exhausted.

## 7. Full three-surface integral repair, also executed

A further concrete repair is to enforce all three complete boundary equations simultaneously instead of using only the difference moments. Write S_XY for the trace on boundary(X) of the outgoing single-layer generated by a density on boundary(Y), with the same Phi normalization. The actual zero-extension representation gives

 S_CC alpha_C + S_CA alpha_A = p_C,
 S_AC alpha_C + S_AA alpha_A = p_A,
 S_OC alpha_C + S_OA alpha_A = p_O,

and for the outer member

 S_CC alpha_C + S_CO alpha_O = p_C,
 S_OC alpha_C + S_OO alpha_O = p_O,
 S_AC alpha_C + S_AO alpha_O = p_A.

The last equation is a genuine interior value identity: the zero extension of the outer member is zero throughout O, including boundary(A). The third equation in the first group is the actual additional whole-zero-wall condition. No equation is replaced by finitely many modes. Empty A means omit its rows and sources, with the same interpretation.

Subtracting yields the ACTUAL null direction delta=T_A-T_O of this three-interface trace system. Since L_k w=delta and w is compact, the outgoing representation gives V_delta=-w. Its trace is zero on ALL three surfaces: w=0 on both shell walls and is identically zero near C. It is nonzero between the walls. Thus injectivity of the full single-layer trace matrix is not available at precisely the physical eigenvalue in question. This is an actual-source conclusion conditional on the actual pair, not an arbitrary-load counterexample.

The optical positive-imaginary identity likewise supplies no new condition here. For any such smooth compact source T and V_T=Phi*T, Green's identity on a large ball gives

 Im <conjugate(T),V_T> = k ||V_T^infty||_(L2(S2))^2.

For delta both sides vanish exactly, while delta itself is nonzero. Mixed terms with the common source vanish because V_delta=0 on C, and symmetry of Phi gives the corresponding transposed pairing. Consequently subtracting the two complete physical quadratic identities does not force alpha_C=0 or its far field to vanish. It repeats a null direction already supplied by the ACTUAL shell field.

A combined-field exterior uniqueness theorem cannot simply be applied to this three-interface matrix: A is buried inside the outer solid O and is not part of the boundary of its unbounded exterior. Such an application would delete the bounded shell in which the null field lives. A different justified operator formulation may still help, but this attempted coercivity repair has now been tested and does not close the common-source condition(D). No claim of physical nonexistence is drawn from the failure.
