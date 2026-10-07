# Relative-spectrum exception audit: actual physical factorization

Status: AUDIT_FINDING_ONLY / NOT_FRESH_VERIFIED. Original problem UNRESOLVED. This bounded task read the complete NEXT_GENERAL_ATTEMPT_002.md and the supplied Albicker--Griesmaier text Sections 2--3 and Theorem 5.3 with its entire proof. The actual local PDF printed page 13 was rendered and checked to resolve the exceptional-space notation. No native/model/helper/verifier, Git, publication, environment change or reset was performed.

## 1. Normalization and what relative spectral orthogonality proves

All Hilbert scalar products below are linear in the first argument; Sobolev duality is identified consistently with that convention. Use the paper's far-field normalization, in three dimensions:

    u^s(r theta)=(1/(4pi)) exp(ikr) F_j g(theta)/r+O(r^-2),
    c=k/(8pi^2), S_j=I+i c F_j.

Thus c F_j equals k/(2pi) times the far-field operator in the convention without the prefactor 1/(4pi). Do not mix these conventions. Put Delta F=F_2-F_1, U=S_1^*S_2 and A=U-I. The physical scattering operators are unitary and identity plus a smooth kernel. These identities extend to angular distributions by continuity of their smooth kernels:

    A=i c S_1^* Delta F,
    A+A^*=-A^*A,
    Re A=-(c^2/2) Delta F^* Delta F,                  (1)
    Im A=c Re(S_1^* Delta F).

The second identity is simply (I+A)^*(I+A)=I; the third uses S_1 S_1^*=I. In particular Re A is already negative semidefinite on L2. There is no negative-spectrum exception to remove from -Re A itself.

If Delta F delta_d=0, then U delta_d=delta_d. Applying its distributional inverse U^* gives U^*delta_d=delta_d, so both Re A and Im A annihilate delta_d. If H is either self-adjoint part and H e=lambda e with lambda!=0, then e is smooth (e=lambda^-1 H e) and distributional adjointness gives e(d)=0, up to the harmless conjugation convention. This is valid.

But (1) shows that the positive part -Re A is just the squared discrepancy, not a new coercive observation of a mismatch field. Its null condition repackages the original equality. Orthogonality is to the nonzero spectral vectors of these PARTICULAR angular operators. It is not orthogonality to an unrelated finite-dimensional space from a different quadratic form.

Even L2 completeness of such eigenvectors would not suffice to test an atom by arbitrary L2 limits. Evaluation at d is not continuous in the L2 topology. An actual finite-dimensional exceptional vector must be shown to vanish at d, or to be approximable by the annihilated vectors in a topology controlling evaluation; L2 span closure alone is inadequate.

## 2. The actual factorization in Theorem 5.3

Here D denotes ONE Dirichlet obstacle and B is a probing domain with closure(B) contained in D. This is not a comparison theorem for S_1^*S_2. In the paper's notation,

    F_D=-G_D S_D^*G_D^*,
    H_D=S_D^*G_D^*,                                  (2)

where S_D is the boundary single-layer operator, G_D maps exterior Dirichlet boundary values to far fields, and H_D is the Herglotz trace. The symbols S_D in (2) and S_j for the scattering matrix in Section 1 are DIFFERENT operators.

Writing P=P_(B->D) for exterior propagation from partial B to partial D, their full proof gives

    H_B=S_B^* P^* G_D^*,
    Re F_D+H_B^*H_B=-G_D M G_D^*,
    M=Re S_D-P S_B S_B^*P^*.                         (3)

The comparison operator C=S_(D,i), with imaginary wavenumber i, is coercive. After the Sobolev Riesz identifications, M=C-K_bad, where K_bad is compact and self-adjoint. This definition fixes the sign: K_bad=C-Re S_D+P S_B S_B^*P^*. If C>=c_0 I, let E_bad be the finite sum of the eigenspaces of K_bad with eigenvalue greater than c_0. For any a orthogonal to E_bad,

    (a,M a)>=(c_0||a||^2)-(a,K_bad a)>=0.             (4)

Therefore a valid exceptional space in ANGULAR space is

    V=G_tilde E_bad,  G_tilde=G_D R_X,               (5)

where X=H^-1/2(partial D), R_X:X->H^1/2(partial D) is its fixed Riesz isomorphism, and G_tilde^*=G_D^* in these Hilbert identifications. Indeed psi perpendicular to V means G_D^*psi perpendicular to E_bad, exactly what (4) needs. If all Sobolev spaces were identified at the outset, (5) would simply be written V=G E_bad. The Riesz map prevents a type error: raw G_D takes Dirichlet data, not a density in H^-1/2.

These images G_D R_X e have no proved relationship to nonzero eigenvectors of Re(U-I) or Im(U-I). They depend on B, D, the propagation P, and the middle compact correction. Choosing instead the negative eigenspace of -Re F_D-H_B^*H_B is another valid finite angular exceptional space, but it is the spectrum of that ENTIRE comparison operator, again not the relative scattering operator.

The paper establishes an inequality outside SOME finite-dimensional V. Its localized-wave argument in part (b) uses freely chosen densities depending on V. It does not replace those densities by the one prescribed delta_d. Correcting a mollified atom by subtracting its V-projection changes its limiting incidence unless delta_d already annihilates V. That is the exact missing condition, not a harmless regularization detail.

## 3. A precise notation defect in the printed proof, with the safe reading

The supplied March 2020 preprint's printed page 13 literally describes V through PREIMAGES whose G_D^* image is a bad eigenvector of K, rather than through images (5). The displayed C+K factorization followed by a +K upper estimate also requires a sign renaming. I checked the page image; this is not an OCR inference. I do not use those literal intermediate descriptions as a new premise.

The preimage description alone does not imply (4) for every psi in V-perp. For example, in two finite-dimensional Hilbert spaces, let

    G^*=[[1,1],[0,1]], C=I, K_bad=diag(10,0).

The preimage of the bad eigenline span(e1) is span(e1). Yet psi=e2 is orthogonal to that preimage while G^*psi=(1,1), and

    -||G^*psi||^2+(G^*psi,K_bad G^*psi)=-2+10=8>0.

The image space G span(e1)=span((1,1)) is the correct one. This small check diagnoses only the spectral step; it is not an abstract replacement for a physical obstacle argument. Replacing the intermediate V by (5) proves the claimed finite-exception estimate by the standard argument, so no failure of Theorem 5.3's monotonicity conclusion is asserted. More importantly, even the corrected proof supplies no relative-spectrum elimination.

## 4. Direct physical falsification using the actual standing-wave pair

The already constructed T1 pair uses an exact real entire field v_g, an explicit finite positive atomic measure g, and two smooth nested zero walls. It has

    F_1g=F_2g=0, v_g(0)=1,
    S_(boundary,j) q_j=v_g throughout D_j,

with the actual q_j=partial_nu v_g. Thus BOTH complete interior reproduction equations hold; this is not a bare abstract null vector or a nonrealizable compact source.

Choose a small ball B with closure(B) inside D_1 and inside a neighborhood where v_g is nonzero. Then ||H_B g||>0. The angular operators in Theorem 5.3 are smoothing on this smooth geometry, so their quadratic forms extend to finite measures. Here

    <g,(Re F_1+H_B^*H_B)g>=||H_B g||^2>0.           (6)

But the theorem says this form is nonpositive on V-perp. If g annihilated the corrected V from (5), mollify g on the sphere and subtract its projections on a smooth orthonormal basis of V. Those projections tend to zero because g annihilates V. The corrected smooth densities still tend weakly as measures to g, and the quadratic forms converge since their kernels are smooth. Passing to the limit would give (6)<=0, a contradiction.

Consequently for this ACTUAL physical pair there is a bad middle vector e with

    <g,G_D R_X e> !=0,

even though g annihilates every nonzero relative spectral vector and satisfies both interior reproduction equations. This directly rules out the general proposed implication from relative fixedness plus joint reproduction to exception annihilation. T1 is not delta_d, so a new argument exploiting the specific plane wave could still exist; its plane-wave-specific input is indispensable.

One further physical adverse check supplied by root is worth retaining without expanding the task: for spherical incidence j0(kr), the ball total field j0(kr)-[j0(ka)/h0(ka)]h0(kr) vanishes also at r=a+pi/k. The two concentric balls therefore have the same generally nonzero scattering for that smooth Herglotz incidence. Thus even the claim that every pair-kernel input must separately scatter zero is false. Neither this observation nor T1 is a single-plane-wave counterpair.

## 5. What joint reproduction DOES supply

Return to the actual plane p=exp(ik d dot x). Let q_j be the outward normal derivative of the physical total field and let

    mu=q_1 delta_(partial D1)-q_2 delta_(partial D2).

Zero far field gives the exact moment equalities

    integral_(partial D1) q_1(y) exp(-ik theta dot y) ds
       =integral_(partial D2) q_2(y) exp(-ik theta dot y) ds
                    for every theta in S2.                 (7)

These extend by superposition to all entire Herglotz tests. They are the far-field equality itself, not independent orthogonality of either sheet.

Joint interior reproduction adds, for every x in D1 intersect D2,

    integral mu(y) Phi_k(x,y) ds(y)=0,                       (8)

and all x-derivatives of (8). Unlike the entire tests in (7), these Green kernels have their pole in the common interior. Thus (8) is a precise additional family of source constraints. For each separate obstacle the individual reproduction also gives, for any compactly supported smooth volume test rho in D_j,

    integral_Dj p(x)rho(x) dx
      =integral_(partial Dj) q_j(y)
                    [integral_Dj Phi_k(x,y)rho(x) dx] ds(y). (9)

These are inhomogeneous prescribed-p moments. They do not assert that q_j is orthogonal to arbitrary middle spectral vectors.

If z is an interior Dirichlet eigenfunction on D_j at k^2, Green's identity with the entire p gives

    integral_(partial Dj) p partial_nu(conjugate z) ds=0.    (10)

This familiar compatibility is genuine but does not remove the middle bad directions. With a_j=G_j^*delta_d, (2) says p|_(partial Dj)=S_j^* a_j. A kernel vector phi of the single-layer S_j therefore satisfies

    <p,phi>=<S_j^*a_j,phi>=<a_j,S_j phi>=0

for EVERY a_j. It gives no condition <a_j,phi>=0. In particular resonant directions cannot simply be thrown away using (10). For nonresonant k, the finite bad correction in (3) need not be an interior-eigenfunction space at all.

Equations (8)--(9) are promising only if one can connect the specific bad moments to these source-test families, including the inhomogeneous right-hand sides. No such representation is obtained by the cited factorization. If the common interior is empty, (8) supplies no tests. If obstacles are nested, (8) merely says the nonradiating potential vanishes in the inner obstacle and outside the outer one; it can still be a nonzero Dirichlet shell field. No unjustified continuation across a source sheet is available.

## 6. Exact relation between the physical sources and the tested adjoint densities

There is an additional useful identity distinguishing the two objects. Let Q_j g=partial_nu u_j,g be the physical total-field Neumann map on the obstacle. Under the paper's unscaled far-field G_j normalization, exterior Green's identity gives the mixed reciprocity formula

    (G_j b)(theta)=integral_(partial Dj) b(y)Q_j(delta_-theta)(y) ds(y).

Here is the sign and normalization check. Let w be the radiating solution with trace b, and let p_-=exp(-ik theta dot y) and s_- be its incident plane's scattered field, with s_-=-p_- on the obstacle. The exterior representation and the outgoing/outgoing Green identity give, respectively,

    w_infinity(theta)=integral [b partial_nu p_- - p_- partial_nu w],
    0=integral [b partial_nu s_- + p_- partial_nu w].

Adding them gives precisely the displayed mixed reciprocity formula, with no 4pi factor in the paper's definition of w_infinity. Thus, writing J for antipodal reflection and C for conjugation,

    G_j^*=C Q_j J C.

For smooth g the complete field's leading radial terms are

    (2pi/(ikr)) [exp(ikr)(S_j g)(theta)-exp(-ikr)g(-theta)].

Conjugation changes the incoming density to J C S_j g. The conjugated field and the physical field with this incoming density have the same zero boundary values; their difference is outgoing and hence zero by exterior uniqueness. Consequently physical time reversal gives Q_j J C S_j=C Q_j. Distributional extension follows from the smooth physical solution kernels on every compact spatial set. Combining these two exact identities yields

    Q_j=G_j^* S_j.                                       (11)

Here S_j is the ANGULAR scattering matrix, not the boundary single-layer operator. Equation (11) holds also at interior resonances because it comes from exterior uniqueness and Green's identity, without inverting the boundary single layer.

For a hypothetical equal-plane-wave pair let f=F_1delta_d=F_2delta_d and h=S_1delta_d=S_2delta_d=delta_d+i c f. Then

    q_j=G_j^* h,
    a_j=G_j^*delta_d=q_j-i c G_j^*f.                     (12)

This is the exact additional coupling supplied by the common physical field. The desired removal of the finite exceptions would require, for EVERY relevant e in E_bad,

    (q_j,e)_X-i c (G_j^*f,e)_X=0,                       (13)

with the fixed Sobolev Hilbert identification used in (5). Joint reproduction supplies relations on q_j such as (7)--(10); it does not yet prove the balance (13). In particular q_j and G_j^*delta_d must not be silently identified. The same common f appears in (12) for both obstacles, but equality of f does not make either separate moment zero. T1 has f=0 and proves that even the homogeneous version fails for general standing incidence.

## 7. Final bounded conclusion

The spectral-exception proposal, as stated, does not close the physical single-delta gap. Its valid spectral orthogonality is exact, but the necessary middle-image orthogonality is missing. The cited theorem neither identifies those images with relative nonzero spectral vectors nor removes them at an atom. Its literal preimage notation must in any event be replaced by the correct image construction before it is used.

The strongest precise new interface extracted here is (12)--(13), together with the common-interior Green moments (8). A successful continuation could try to derive (13), or a different coercive identity, using the special modulus and current of the prescribed plane wave. Such an argument must retain both source sheets and the common nonzero far field, work through crossings/nonnesting, and explain why the realized standing-wave pair is excluded. I have not proved that additional identity and do not assume it. This audit stops here; no further auxiliary theorem or counterexample family is being developed.
