## Part II (author R3)

# Original-pair filled-component recombination and one-active-component reduction

This is a complete proposed scoped theorem, with author proof in PROOF_v2.md. It is not a solution of the original uniqueness problem. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; no independent verifier has been called by this author.

Fix the original k>0, d in S^2 and coefficient-one incident p(x)=exp(ik x dot d). For j=1,2 let D_j be bounded open one-sided C-infinity obstacles with connected exteriors G_j=R^3\closure(D_j), and let U_j=p+u_j^s be their actual sound-soft fields, zero on their complete boundaries Gamma_j, with outgoing scattered parts. Assume equality of their full complex far fields. No connectedness, nesting, transversality, finite intersection decomposition, regularity of artificial boundaries, or spectral restriction is imposed. Let E be the unbounded component of G_1 intersect G_2, and put K=R^3\E, the compact filled union.

1. K has finitely many compact connected components K_1,...,K_N. Distinct components have positive distance. Each complete original material component and its closure belongs to exactly one K_alpha. Every bounded original common-fluid component H has closure contained in one K_alpha. The complement of each K_alpha is connected. There are mutually closure-disjoint bounded smooth artificial open enclosures B_alpha with K_alpha compactly contained in B_alpha and complete boundary(B_alpha) contained in E. The B_alpha need not be ball-shaped or have connected boundary.

2. Put D_{j,alpha}=D_j intersect K_alpha; this is a union of complete components of D_j. For any choices sigma_alpha in {1,2}, define

   D_sigma=union_alpha D_{sigma_alpha,alpha}.

   Then D_sigma is an admissible actual obstacle for the same coefficient-one p and has exactly the original full complex far field. Its entire field is obtained on the open cover of its exterior by using the common U_1=U_2 on E and the actual U_{sigma_alpha} on B_alpha intersect G_{sigma_alpha}. These definitions agree on all overlaps with all derivatives. Its complete material wall and material normal trace are inherited from the selected original field in each enclosure. If exactly m filled components have D_{1,alpha} unequal to D_{2,alpha}, these choices produce exactly 2^m distinct obstacles. If either original obstacle is nonempty, EVERY constructed D_sigma is nonempty. Thus the conclusion respects a convention requiring nonempty obstacles; if the empty obstacle is permitted, the both-empty original pair is the trivial exceptional case.

3. For any differing component alpha, compare D_1 with

   D^(alpha)=D_{2,alpha} union C_alpha,
   C_alpha=union_{beta unequal alpha} D_{1,beta}.

   This is a distinct same-data pair. All of C_alpha remains as an unchanged physical obstacle in both members. The filled union of this new pair is exactly K_alpha union closure(C_alpha). Its connected components are K_alpha and the individual closures of the unchanged original components making up C_alpha. Thus this new pair has exactly one filled component on which its two material configurations differ. Consequently, ruling out all such one-differing-filled-component pairs with arbitrary unchanged physical background is equivalent to original full-class uniqueness. This conclusion does not authorize deletion of the background or replace its illumination by the free plane.

4. Every original bounded common-fluid component H is retained WHOLE by every D_sigma: H intersect G_{D_sigma}=H. Its selected field is exactly the original U_{sigma_alpha} when closure(H) lies in K_alpha, retaining both the actual value and the same-oriented derivative. In particular this automatic recombination never splits an original disagreement component, and boundary(D_sigma) intersect H is empty. Even when m>=2 supplies nonendpoint candidates, it supplies no new face in H and does not force the split premise or foreign attachment of C083-E.

5. Let W_j be the original fields extended by zero into their original solids, W_sigma the analogous constructed physical extension, L=Delta+k^2, and q_j=partial_{nu_j}U_j with nu_j pointing from material into fluid. For each alpha there is a compactly supported Lipschitz field w_alpha equal to W_2-W_1 on K_alpha and zero elsewhere, and

   L w_alpha = q_2 dS_(Gamma_2 intersect K_alpha)
                 -q_1 dS_(Gamma_1 intersect K_alpha),
   W_sigma=W_1+sum_(alpha with sigma_alpha=2) w_alpha.

   Both source sets are unions of COMPLETE original boundary components, and every unchanged material source is retained. If the two material configurations differ in K_alpha, both w_alpha and L w_alpha are nonzero. Nevertheless each source difference has zero pairing with every entire Helmholtz test. This last moment identity is a consequence of the actual compact difference and is not used to erase the source. No values are assigned to an original physical field inside its own obstacle.

The theorem does not construct the first original pair, eliminate the single active component, force any third zero wall, or prove full uniqueness. The first open physical arrow after the reduction is exclusion or construction of one differing filled component in the presence of the unchanged actual background.


The filled-K definitions, elementary topology, open-gluing method and compact source-moment identities are carried tools, not separately claimed advances. The additional scope is arbitrary-contact physical recombination and the exact one-active-filled-component reduction with all physical background retained.


