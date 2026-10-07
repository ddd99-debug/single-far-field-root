# C084 complete selected theorem: physical symmetry, component reduction and one-response wall obstruction

This selected theorem consists of Parts I(A-C), II(1-5), and III in full below. It is a standalone scoped carrying object, NOT a proof of original full-class uniqueness or a counterpair. Fix k>0,d and the coefficient-one incident plane before all geometry. All obstacles and fields have the exact hypotheses in each part. Part II assumes a hypothetical original same-data pair; it does not construct the first such pair. Part III is a negative test of an auxiliary global response family, not a physical freely loaded control.

## Part I (author R4)

# Actual finite azimuthal response forces obstacle symmetry

Author candidate, not independently verified. RH_MODE=RETHLAS_ONLY.

Fix the ORIGINAL k>0 and d in S^2 and exactly p(x)=exp(ik x dot d). Let D be any original-admissible bounded open one-sided C-infinity obstacle with connected exterior G_D, allowing all its components and topology. Let U=p+s be its actual sound-soft response, with only s outgoing. Let ell=o+R a, |a|=1, let R_t rotate about ell, and L=[a cross (x-o)] dot grad.

**A. Actual finite-spectrum rigidity.** If, for some integer J>=0,

    P_J(L)U=0 on a nonempty open subset of G_D,
    P_J(z)=product_(m=-J)^J(z-im),

then d is parallel to a, D is invariant under every R_t, and LU=0 throughout G_D. The polynomial differs from the real polynomial z product_(m=1)^J(z^2+m^2) only by the displayed identical factorization. This is an exact identity on the actual field, not an angular truncation. No restriction on radial or polar harmonic degrees is imposed.

**B. Whole rotational chamber consequence.** If a nonempty bounded connected smooth domain Omega is contained in G_D, is invariant under every R_t, and the actual U is smooth up to its WHOLE boundary and zero there, then d is parallel to a and D is invariant under every R_t. Boundary pieces on the physical obstacle are permitted; no extension through them is assumed. No restriction on the Dirichlet eigenspace multiplicity of Omega is made.

**C. Direct original-pair consequence, with arbitrary common C.** Let A,B be bounded open one-sided smooth sets invariant under every R_t, with closure(A) compactly contained in B, and Omega=B minus closure(A) nonempty and connected. Let C be empty or bounded open one-sided smooth, with closure(C) disjoint from closure(B). Assume D1=A union C and D2=B union C are original-admissible. If either d is not parallel to a or C is not invariant under every R_t, then the actual U_D1 has nonzero WHOLE trace on boundary(B), its L2 trace norm is positive, and D1,D2 have different full complex far fields for the original unit plane.

C imposes no ball, safe-angle, confocal, separability, finite-intersection, spectral-multiplicity, or source-free extension hypothesis on C. In particular it extends the old off-axis-single-ball obstruction to every separated common C failing the continuous symmetry, without filling C or evaluating a physical field in C.

Scope: aligned fully rotational pairs remain undecided. Arbitrary pairs are not reduced to these hypotheses. No third solved obstacle or assumed original equal-data pair is constructed. Original alternative A/B remains UNRESOLVED.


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


# Part III: complete zero-wall obstruction for one complex-distance response

Fix the original k>0, d in S^2 and p(x)=exp(ik d dot x), coefficient one. Let b in R^3, n in S^2, a>=0 and c in C be constants. On any open set O where a nonzero smooth square-root determination R exists with

 R(x)^2=(x-b-ia n) dot (x-b-ia n),

put W(x)=p(x)+c exp(ikR(x))/R(x). The dot product in this formula is complex bilinear. Then W cannot vanish on a nonempty embedded regular C1 two-dimensional surface patch contained in O. Either local square-root determination is allowed. If c=0 the conclusion is immediate.

Consequently no nonempty original-admissible sound-soft obstacle can have this W as its actual total field throughout its exterior, using any globally defined smooth branch there and its outgoing determination at infinity. A branch locus touching the material wall cannot evade this conclusion. This is an exact exclusion of one explicit auxiliary response family, with c allowed freely only to strengthen the negative test; c is not an admissible independent physical control. It neither excludes arbitrary actual scattered fields nor constructs an original same-data pair.
