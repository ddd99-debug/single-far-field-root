# Finite outer-region coding for an actual single-plane scattering fiber

Fix k>0, d in S^2, and the coefficient-one incidence p(x)=exp(ik d dot x). An admissible obstacle is a nonempty bounded open one-sided C-infinity subset of R^3 with connected exterior G_D=R^3 minus closure(D). Neither obstacle nor boundary connectedness, convexity, nesting, symmetry or a size bound is assumed. Its total field U_D=p+s_D has zero trace on the whole boundary and s_D is outgoing. Fix one admissible D_* and its actual field U_*=p+s_*. Let H be the complete class of admissible D with the same full complex far field as D_*.

Choose R so that closure(D_*) is contained in B_R and |s_*(x)|<1 for all |x|>=R. Such an R exists. Put

 v_2(k)=12 pi^2 (3/5)^(3/2) k^(-3),
 N_*=floor(volume(B_R minus closure(D_*))/v_2(k)).

(1) The open set O_*={x in G_*: U_*(x)!=0} has exactly one unbounded connected component C_infinity and finitely many bounded connected components C_1,...,C_M, with M<=N_*. Each bounded component C_i supports TWO linearly independent real functions in H_0^1(C_i) solving -Delta u=k^2 u weakly; in particular volume(C_i)>=v_2(k). No smoothness or noncriticality of the nodal boundary is assumed.

(2) For D in H, let E_D be the UNBOUNDED connected component of G_* intersect G_D. Then closure(D) is contained in B_R, and boundary(E_D) intersect G_* is contained in {U_*=0}. Each C_i, including C_infinity, is wholly inside or wholly outside E_D; C_infinity is inside. The binary code

 I(D)={i in {1,...,M}: C_i is outside E_D}

determines E_D exactly. Consequently the number of distinct unbounded common-exterior regions E_D over the COMPLETE fiber H is at most 2^M, hence at most 2^N_*.

This counts filled-union exterior regions, NOT necessarily distinct obstacles. Bounded common-exterior cavities are retained. There is no assertion that fields coincide on those cavities.

(3) The actual upper fiber H_+={D in H: D_* is a subset of D} has cardinality at most 2^M. Its members are exactly the admissible supersets whose entire new boundary in G_* lies in {U_*=0}; necessity and sufficiency use the same physical U_* and its outgoing part. If any finite list of actual members A_1,...,A_J of H is contained cofinally below H (each D in H contains at least one A_j), then H is finite, with the sum of their corresponding upper-fiber bounds as an upper bound. Existence of such a finite list is NOT asserted.

These are standalone physical statements for the fixed coefficient-one plane and the original admissible class. They do not prove full-fiber finiteness, full-class uniqueness, or an exact counterpair. They do not supply entire incidence for the affine or exponential-gap dipole constructions. The original goal remains UNRESOLVED.
