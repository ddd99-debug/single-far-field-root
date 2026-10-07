# C122-C2-EXPOSED-ARC-004, version 001

Separate complete AUTHOR addendum to 009/010, independently reconstructed after FULL reading of lead/006_EXPOSED_ARC_OPERATOR_RECURRENCE.md. Those earlier files, their Fourier-method boundary, and their byte binding are preserved unchanged. This is a stronger hypothesis boundary for the SAME physical seam, not another geometry/angle design, a new general recurrence method, an independent review, or acceptance.

## Physical objects and the actual arc hypothesis

Fix the original k>0, d in S^2 and p(x)=exp(ik d.x), coefficient exactly one. Let D_1,D_2 be bounded one-sided C-infinity materials with connected own exteriors G_j. In a CB application retain connected material and connected whole boundary as well; this proof does not relax those requirements. Let U_j=p+s_j be their actual Helmholtz total fields, with zero trace on EVERY own wall and only s_j outgoing. Their fields retain all hidden, overlap and difference cells of their complete actual domains.

Choose a fixed center x_0, orthogonal matrix O_c and physical length ell>0, and set physical x=x_0+ell O_c X. For a,b positive near one and phi in a nonempty open angular interval J of length less than 2pi, define

    Z(a,b,phi)=(ab cos(phi),ab sin(phi),(a^2-b^2)/2),
    X(a,b,phi)=Z/|Z|^2,
    T(a,b,phi)=x_0+ell O_c X(a,b,phi).

Assume that for some delta in (0,1), T maps

    (1-delta,1)^2 times J

into the genuine UNBOUNDED common-fluid component O. Assume that T(1,b,phi) is a genuine exposed zero-wall half-face of D_1, T(a,1,phi) is a genuine exposed zero-wall half-face of D_2, and the edge T(1,1,phi) is on both own smooth walls. Both actual own exterior sides include the stated common wedge. The fields have their actual smooth own-side boundary jets there. A smaller J and delta may be taken; no hypothesis about the ends of J, full-circle coverage, global rotational symmetry, periodicity of the fields, or equality in hidden fluid is imposed.

Equivalently these are an exposed ARC of the same normalized sheets |X|=1+mu and |X|=1-mu, mu=X_3/|X|, with the true outer common quadrant and its checked access to infinity. The wall portions outside these exposed half-faces are not replaced by analytic continuations of the sheets.

# lemma lem:local-arc-operator-compatibility

## statement

Let w be a real smooth function up to the edge of (1-delta,1)^2 times J, with zero values on a=1 and b=1, and let kappa>0. Suppose it satisfies the full local equation

    w_aa+w_bb+(a^-2+b^-2)w_phiphi
      +[(a^-2+b^-2)/4+16kappa^2/(a^2+b^2)^3]w=0.           (1)

Then all its transverse Taylor coefficient functions at a=b=1 are identically zero on J. Consequently all its mixed (a,b,phi) derivatives vanish at every point of the edge. No Fourier expansion, phi-periodicity, or phi-endpoint condition is required.

## proof

Put x=a-1,y=b-1 and K=kappa^2. Write P_j(phi,x,y) for the homogeneous degree-j transverse Taylor polynomial, with actual smooth coefficient functions on J. Zero traces imply P_j(phi,x,0)=P_j(phi,0,y)=0. All expansions below are finite Taylor identities obtained by differentiating (1) on its TRUE side and taking limits; no Taylor convergence or PDE extension to the other quadrants is assumed.

The operator of transverse order zero has expansion T0+T1+T2+..., where

    T0=2partial_phi^2+1/2+2K,
    T1=(x+y)(-2partial_phi^2-1/2-6K),
    T2=(x^2+y^2)(3partial_phi^2+3/4+9K)+24K xy Id.        (2)

These coefficients follow by differentiating the exact operator in (1). In particular the coefficient of partial_phi^2 is a^-2+b^-2, with zero mixed transverse derivative; the multiplication potential has mixed derivative 24K at a=b=1. Every tangential derivative remains in (2).

Suppose some P_j is not identically zero. Choose an interior open subinterval J_0 with compact closure in J on which this remains true, and let n be the LEAST degree with a coefficient function not identically zero on J_0. Such a least integer exists. All lower P_j and all their phi derivatives are identically zero on J_0. This is a statement about functions on J_0, not an assumption that the pointwise vanishing order is constant or that its leading amplitude is everywhere nonzero.

The lowest homogeneous equation and the two zero traces give

    P_n=A(phi)H_n(x,y),
    H_n=r^n sin(n theta),  n>=2 even,

with A smooth and not identically zero on J_0. Here theta is angle in the NORMAL (x,y) plane, entirely distinct from phi. The harmonic polynomial classification follows from the polar formula for the two-variable Laplacian: the y=0 trace kills the cosine term and the x=0 trace requires sin(n pi/2)=0. At the next degree Delta_perp P_(n+1)=0, whose odd degree and two zero traces force P_(n+1)=0.

Since Delta_perp(r^2 H_n)=4(n+1)H_n, the complete degree n+2 piece is

    P_(n+2)=-[T0 A(phi)]r^2 H_n/[4(n+1)]
               +B(phi)H_(n+2),                        (3)

with B an unrestricted smooth function on J_0. In particular (3) retains A'' and the full free next even amplitude, not a chosen single mode.

The degree n+1 forcing equation is

    Delta_perp P_(n+3)=-T1 P_n.

It is retained, and need not have zero right side. At degree n+2 the exact equation is

    Delta_perp P_(n+4)=-T0 P_(n+2)-T1 P_(n+1)-T2 P_n
                     =-T0 P_(n+2)-T2 P_n.              (4)

Thus the disappearing term is T1 P_(n+1), which is zero because P_(n+1)=0. T1 P_n was already present in the preceding equation. P_(n+3) cannot enter (4), because (1) has no first normal derivatives. There is no omitted lower forcing.

Fix phi in J_0 and write P_(n+4)=r^(n+4)f(phi,theta). Its two face zeros give f(phi,0)=f(phi,pi/2)=0. Integrate the NORMAL-angle equation (4) against sin((n+4)theta) on 0<=theta<=pi/2. The left side vanishes by the exact endpoint identity

    integral sin((n+4)theta)[f_thetatheta+(n+4)^2 f]dtheta
       =[sin((n+4)theta)f_theta-(n+4)cos((n+4)theta)f]_0^(pi/2)=0.

The polynomial identities are valid on the whole normal plane even though the true quadrant has x,y<0; this integration is only a calculation with those homogeneous polynomials. It does not extend the actual solution to the positive quadrant.

All terms of T0 P_(n+2) have normal angular frequencies n or n+2. This remains true for T0^2 A, which includes up to four phi derivatives, and for T0 B, which includes B''. Their projections are zero by orthogonality. The (x^2+y^2) term of T2 P_n has only normal angular frequency n, including its full A'' contribution, so its projection is zero. Only the mixed multiplication term remains:

    0=-24K A(phi) I_n,
    I_n=integral_0^(pi/2)sin((n+4)theta)cos(theta)sin(theta)sin(n theta)dtheta
       =-n(n+4)/[12(n+1)(n+3)] !=0.                     (5)

For reproduction, product-to-sum gives one quarter of the difference of the integrals of sin(2theta)cos(4theta) and sin(2theta)cos((2n+4)theta). For even n these are -1/3 and -1/((n+1)(n+3)). Since K>0, (5) makes A identically zero on J_0, a contradiction.

It follows that no P_j can be nonzero as a function on any interior subinterval, so every P_j is identically zero on J. Their coefficient functions are smooth, hence all their phi derivatives are also zero. These are exactly all mixed derivatives at the edge. The proof never integrates in phi or compares its endpoint values. This proves the lemma.

# lemma lem:actual-common-field-on-the-arc

## statement

Under equal complete complex far fields, the actual fields agree on the stated true common-fluid product. The transformed real part of that common field satisfies (1), with kappa=k ell, and has a nonzero finite full jet at each own-wall edge point.

## exact dependencies

Use inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md, FULL read, for its complete all-mode Rellich/connected-continuation and smooth-boundary regularity proofs and the following exact finite-order statement: a real nonzero Helmholtz solution on a connected one-sided neighborhood of a C-infinity graph, smooth up to and zero on the graph, has a nonzero derivative of finite order at every graph point. No uniform order is claimed. The source carries its full harmonic-lift/weighted-frequency proof. Historical locator: phase009 N.md Lemma1; local theorem_id=C033-carried-Lemma1; paper_id/arXiv_id not applicable. No source verdict, global exposed-component theorem or hidden-domain continuation is used.

## proof

The scattered difference is outgoing and has zero complete far field under the antecedent. The full spherical-mode Rellich proof gives U_1=U_2 outside a containing sphere, and connected interior continuation gives equality throughout O. The product lies in O by the explicit access hypothesis, so it has a single actual field U. On each true half-face its trace is zero from the respective actual own Dirichlet condition. Both trace conditions therefore hold for that same common-field jet, not for unrelated chamber eigenfields.

Set u(X)=U(x_0+ell O_c X); then (Delta_X+kappa^2)u=0 for kappa=k ell. Its incident term remains exp(ik d.x_0)exp(i kappa(O_c^T d).X), with the original physical coefficient and phase; no illumination has been substituted. Invert locally using Z=X/|X|^2, R_inv=|Z|, v(Z)=R_inv^-1 u(Z/R_inv^2). The direct chain rule gives

    Delta_Z v=R_inv^-5(Delta_Xu)(Z/R_inv^2),
    (Delta_Z+kappa^2 R_inv^-4)v=0.

The cancellation can be checked from the inversion Jacobian R_inv^-2(I-2ZZ^T/R_inv^2), its componentwise Laplacian -2Z/R_inv^4, and Delta(R_inv^-1)=0. The calculation is confined to a neighborhood of a=b=1 and never reaches the inversion center or a private solid.

For Z=(ab cos(phi),ab sin(phi),(a^2-b^2)/2), the metric is

    ds^2=(a^2+b^2)(da^2+db^2)+a^2b^2dphi^2,

so the FULL Laplacian is

    Delta_Z v=(v_aa+a^-1v_a+v_bb+b^-1v_b)/(a^2+b^2)
                 +(ab)^-2v_phiphi.

Since R_inv=(a^2+b^2)/2, multiply by a^2+b^2 and set W=sqrt(ab)v. The first a,b derivatives cancel and W satisfies (1). Take w=Re W; all its coefficients are real, and no angular part has been discarded.

Here is the precise smoothness needed on an open arc. Fix any interior edge point and a smaller arc around it. U_1 is smooth to its OWN one-sided wall there. The usual local smooth extension through that wall represents its boundary jets; it is not asserted to solve the equation in solid. Pulling back this smooth jet extension by the local coordinate diffeomorphism and multiplying by the nonzero smooth positive gauge gives smooth coefficient functions of phi for the true-side jets of W. Equality in the actual common wedge ensures that the second own zero face gives the same limiting jet conditions. No extension of a physical homogeneous field into the opponent's material occurs. Compactness of a chosen closed subarc, if desired, provides finitely many such smooth charts; periodicity is unnecessary.

Re U_1 is nonzero on every open part of its connected own exterior: otherwise connected Helmholtz continuation would make it zero everywhere, contradicting Re U_1((2pi N/k)d)=1+O(1/N). This uses the original unit plane and only the scattered outgoing decay. The exact C033 finite-order lemma therefore gives a nonzero finite full jet at each own wall point of the arc. A smooth local coordinate diffeomorphism and multiplication by a nonzero gauge preserve finite nonzero order. Hence w has a nonzero finite full (a,b,phi) jet at the chosen edge point, as stated.

# theorem thm:original-plane-exposed-arc-exclusion

## statement

For the original k,d,p, actual material/whole-wall/exterior assumptions and exact exposed ARC hypothesis at the start of this file, the complete complex far fields of D_1,D_2 are unequal. A nonempty genuine exposed angular interval suffices; global axisymmetry, a full circle and any angular Fourier assumption are unnecessary. All own walls, hidden and comparison cells, and the original outgoing scattered fields remain part of the actual physical problems.

## proof

Suppose the far fields agree. Lemma lem:actual-common-field-on-the-arc supplies w satisfying (1) and both true face zeros, smooth to the edge, with a finite nonzero physical jet there. Lemma lem:local-arc-operator-compatibility makes every transverse coefficient function identically zero on the arc, and hence every full derivative zero at each edge point. This contradicts the actual own-wall finite-order lemma. Therefore the far fields differ.

The contradiction is local after actual exterior equality has reached the arc. It does not identify any actual fields on H, any density inside a solid, or any freely selected angular/eigenfunction data. It neither solves the full CB problem nor provides a uniform quantitative residual gap.

## Same-family physical instantiation

Use the unchanged finite caps and cutoffs in C1/006--007 and C2/007, L in [5pi,15pi], primary 10pi. Set x_0=0, ell=cL/k, c=21/20, and O_c to the original d-aligned frame. On |mu|<w/2, the exposed PLUS half-face for mu>0 is exactly r_dimensionless=c(1+mu), and the exposed MINUS half-face for mu<0 is exactly c(1-mu). The opposing buried half-arcs keep their nonzero flat eta terms and are not used as physical continuations. Their actual common outer quadrant reaches infinity radially for every phi. Choose ANY nonempty small angular interval J and a sufficiently small delta; its product meets the hypotheses above. Thus R_L on the same fixed Sigma=boundary B_(30pi/k) is nonzero for every authorized L, with the same k,d,p and all actual hidden lens/overlap cells retained.

## Stronger bounded physical follow-through on the same object

Fix L and a nonempty open angular interval J_1 containing the closure of a smaller nonempty J_0. With 0<delta_mu<w/2 small, protect only

    A_(L,J1)={x=(L/k)r omega: phi(omega) in J_1,
                              |omega_3|<delta_mu, r>c-delta_mu}.

This is an actual angular sector of the previous equatorial access belt, extending radially to infinity. Let Psi_1,Psi_2 be real orientation-preserving smooth global diffeomorphisms fixing A_(L,J1) and a neighborhood of/outside the fixed Sigma. Define D'_j=Psi_j(D_j(L)) and recompute BOTH whole-exterior original-p total fields U'_j. Each material/whole boundary and own exterior remains connected and ball-like by the ambient diffeomorphism; all original physical source and outgoing requirements are unchanged.

Injectivity implies no point outside A_(L,J1) can be mapped into it, because every point inside already has itself as preimage. Hence D'_j intersect A_(L,J1) is exactly the old D_j(L) intersection. The true half-faces near J_0 and their common radial access to infinity remain unchanged. Even if the rest of the circle and every other allowed geometric feature are changed, the preserved product on J_0 still lies in the NEW actual unbounded common exterior. The theorem therefore gives R'=Tr_Sigma(U'_1-U'_2)!=0.

These are actual finite real material corrections with recomputed fields, not frozen-field evaluations or arbitrary complex loading. If a continuation additionally requires the exact original hidden-cell arrangement, restrict the diffeomorphisms to ones preserving it; the same exclusion still applies. No hidden cell is discarded in the theorem or in any corrected actual domain.

This sharpens 010's route boundary: breaking the full circle in one place is insufficient if ANY protected exposed arc of the exact two-sheet germ remains. To escape this result, a proposed correction must eliminate the relevant exact exposed-arc hypothesis (by genuinely changing the local half-face geometry or its common access at every retained open arc). That is a necessary escape condition, not a viable matching construction. Altered germs, rough limiting contacts, isolated jet coincidence without an arc, or newly hidden arcs are not proved impossible here.

## Ancestry, novelty and first open arrow

The first-nonidentically-zero normal coefficient and every-resonance method are prior C074/C075 methods, with exact source exposure/comparison in 011 and continuation020. C075 req2 explicitly permits connected contact segments, so no invention of a local-arc jet method is claimed. This is the evaluated SAME right-angle cap obstruction with its unnecessary full-circle assumption removed by an operator-valued proof. Its comparison with the specified explicit old tests is complete at the recorded scope; novelty beyond those sources remains UNKNOWN and root adjudication is pending.

First open arrow remains C122-C2-AFTER-COLLAR-001: obtain actual original-p full-response matching or another rigidity argument after leaving this exact exposed-arc class. No viable correction beyond the protected class, no inverse or near-root, and no CB terminal conclusion is supplied. C122 remains open. The result is an author proof addendum with no nonauthor/service acceptance and no new role or service call.
