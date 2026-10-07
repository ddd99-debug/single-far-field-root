# C122-C2-ALL-MODE-COLLAR-002, version 001

Separate AUTHOR extension of C2/004 and C2/007--008 after FULL exposure to lead/004_ALL_MODE_SEAM_COMPLETION_TEST.md. The lead's note is an author contribution, not acceptance. Original C2/004 is unchanged. This file independently reconstructs the proposed all-mode argument and its physical hypotheses. It removes global axisymmetry only under the full angular collar specified below.

## Precise physical statement

Fix the original k>0, d in S^2, p(x)=exp(ik d.x) with coefficient one. Let D_1,D_2 be bounded one-sided C-infinity materials with connected own exteriors, and U_j=p+s_j their actual all-wall sound-soft fields with only s_j outgoing. Connected material and whole boundary may additionally be required for CB; the local proof does not weaken any such requirement on an application.

Suppose that after a fixed translation, rotation and positive length normalization x=x_0+ell QX (ell>0, Q orthogonal), their genuine common unbounded exterior O contains a full angular product collar of the following form. Set Z=X/|X|^2 and use

    Z=(ab cos(phi),ab sin(phi),(a^2-b^2)/2),
    (a,b,phi) in (1-delta,1)^2 times S^1,  0<delta<1.

The face a=1, 1-delta<b<1, all phi, belongs to the genuine wall of D_1, and the face b=1, 1-delta<a<1, all phi, belongs to the genuine wall of D_2. The edge a=b=1 is on both smooth own walls, and the actual fields are smooth to it from their own fluid sides. These are full exposed half-faces and a full circle, not analytic substitutes for buried parts. The whole product collar is required to belong to O, with actual access to infinity.

Then the two complete complex far fields for the original p cannot agree. The materials and fields outside this collar need not be axisymmetric. No pointwise lower bound, spectral inverse, global topology classification or assertion for a short azimuthal arc is included.

## Imported dependency with exact scope

inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md, FULL read, carries the complete proof of the following finite-boundary-order lemma (historical locator phase009 N.md Lemma1; local theorem_id=C033-carried-Lemma1; paper_id/arXiv_id not applicable): a real nonzero Helmholtz solution on a connected one-sided neighborhood of a C-infinity graph, smooth up to and zero on that graph, has a nonzero derivative of finite order at every graph point. No uniform order is promised. Its proof uses a local harmonic lift and a signed weighted-frequency estimate and does not solve the PDE through the wall. Its exact statement applies to Re U_1 because the original nonzero plane and outgoing decay make Re U_1 nonzero on every open part of its connected own exterior. The same source supplies full-mode Rellich, smooth boundary regularity and connected interior continuation, with their complete proofs. No historical verdict is used.

## 1. Independently reconstructed two-variable compatibility, including all lower terms

Let w solve Delta w+q w=0 smoothly to a quadrant corner, with both coordinate-face zero traces. If it has finite least nonzero order n, its homogeneous Taylor pieces P_j satisfy both face zeros. The leading equation gives

    P_n=A r^n sin(n theta),  A!=0,  n>=2 even.

The next homogeneous equation is Delta P_(n+1)=0; the degree is odd, so the two face zeros force P_(n+1)=0. With q=q_0+q_1+q_2+...,

    P_(n+2)=-q_0 r^2 P_n/[4(n+1)]
              +B r^(n+2) sin((n+2)theta).

Crucially the degree n+1 equation is Delta P_(n+3)=-q_1 P_n. This term is NOT discarded or asserted zero. It determines the next Taylor piece, but that piece does not enter the degree n+2 equation because the transformed operator has no first derivatives. That latter equation is exactly

    Delta P_(n+4)=-q_0 P_(n+2)-q_1 P_(n+1)-q_2 P_n
                =-q_0 P_(n+2)-q_2 P_n.                (A)

Thus q_1 P_(n+1), rather than q_1 P_n, is the possible term in (A), and it vanishes for a proved reason. A mode-dependent, even large, q_1 changes none of this bookkeeping.

Write P_(n+4)=r^(n+4)f(theta), with f zero at 0 and pi/2. Integration of f''+(n+4)^2 f against sin((n+4)theta) gives zero by the endpoint Green identity. The q_0 term in (A) has frequencies n and n+2, and the pure x^2,y^2 terms in q_2 P_n have only frequencies n-2,n,n+2. Orthogonality eliminates all of them. The mixed term q_xy(0)xy P_n contributes

    A q_xy(0) I_n,
    I_n=int_0^(pi/2)sin((n+4)theta)cos(theta)sin(theta)sin(n theta)dtheta
       =-n(n+4)/[12(n+1)(n+3)] != 0.

For a direct calculation, product-to-sum gives one quarter of the difference of the integrals of sin(2theta)cos(4theta) and sin(2theta)cos((2n+4)theta). For even n these are -1/3 and -1/((n+1)(n+3)). Therefore q_xy(0)=0. This proves the compatibility for EVERY finite leading n; neither an upper order bound nor convergent Taylor series is used.

The same assertion applies to real and imaginary parts of a complex solution when q is real. Contrapositively, if q_xy(0)!=0, every derivative of any such smooth solution at the corner is zero: otherwise the nonempty integer set of its nonzero derivative orders would have a least member and the preceding proof would apply. This says flatness at the corner, not vanishing in its fluid interior.

## 2. Full transformed PDE, retaining phi

Assume for contradiction that the complete far fields agree. Full-mode Rellich and connected continuation give U_1=U_2 on O. Use the common field ONLY on the genuine collar. Normalize length as in the statement, so kappa=k ell>0; the incident plane becomes exp(ik d.x_0)exp(i kappa (Q^T d).X), not a freely chosen load. Let u(X) be this actual common field.

Define R_inv=|Z| and v(Z)=R_inv^-1 u(Z/R_inv^2). The local three-dimensional Kelvin identity, valid away from zero, gives

    (Delta_Z+kappa^2 R_inv^-4)v=0.

For clarity the identity follows by the chain rule: the inversion Jacobian is R_inv^-2(I-2ZZ^T/R_inv^2), the componentwise inversion Laplacian is -2Z/R_inv^4, and the latter first-derivative term cancels the product-gradient term of R_inv^-1. The remaining term is R_inv^-5 Delta_X u. There is no source transformation through the origin because the entire argument stays near a=b=1.

From the displayed coordinate map the full Euclidean metric is

    ds^2=(a^2+b^2)(da^2+db^2)+a^2b^2 dphi^2.

Its volume factor is (a^2+b^2)ab. Consequently

    Delta_Z v=(v_aa+a^-1 v_a+v_bb+b^-1 v_b)/(a^2+b^2)
                 +(ab)^-2 v_phiphi.

Since R_inv=(a^2+b^2)/2, multiplication by a^2+b^2 and the positive gauge W=sqrt(ab)v give the exact FULL equation

    W_aa+W_bb+(a^-2+b^-2)W_phiphi
       +[1/(4a^2)+1/(4b^2)+16 kappa^2/(a^2+b^2)^3]W=0.       (B)

Both actual zero faces give W(1,b,phi)=W(a,1,phi)=0. No condition of outgoing behavior is imposed on this local transform; outgoing behavior has already supplied the actual u and its nontriviality.

## 3. Every Fourier mode and every seam derivative

For each integer m, define the exact full-circle coefficient

    W_m(a,b)=(2pi)^-1 integral_0^(2pi) W(a,b,phi)exp(-im phi)dphi.

The domain is a full angular product by hypothesis, so all integrands are actual common-fluid values. Periodicity makes both angular integration-by-parts endpoint terms vanish. Applying (B) gives

    (partial_a^2+partial_b^2)W_m+Q_m W_m=0,
    Q_m=(1/4-m^2)(a^-2+b^-2)+16 kappa^2/(a^2+b^2)^3.          (C)

These equations retain every positive, negative and zero m. The m-dependent part separates additively in a and b. Hence

    partial_a partial_b Q_m(1,1)
       =768 kappa^2/(2^5)=24 kappa^2>0                    (D)

for every m, with no estimate or limit in m. Apply section 1 to the real and imaginary parts of W_m at x=a-1,y=b-1. Every corner derivative of every W_m is zero.

Here is the smooth-jet justification needed to turn these mode facts into a physical contradiction. The field U_1 is smooth to its own wall along the full compact seam. Local smooth extensions through that own wall, patched by a smooth partition of unity, supply smooth jets on a neighborhood of the entire circle. These are only extensions for differentiability; their values in solid are never asserted to solve a homogeneous equation. On the actual quadrant they coincide with the true field and its true derivatives. The common field equals U_1 there, so these extensions define its common true-side corner jets. The transformed coordinates and gauge are smooth and nonzero, and compactness of S^1 makes limits of each fixed finite set of derivatives uniform in phi.

For every fixed j,l>=0 define the smooth periodic function

    J_jl(phi)=partial_a^j partial_b^l W(1,1,phi),

using these true-side limits. Differentiation under the compact integral and its boundary limit are therefore legitimate. The m-th Fourier coefficient of J_jl is exactly partial_a^j partial_b^l W_m(1,1)=0. Fourier completeness gives J_jl identically zero. One elementary form of this completeness is the density of trigonometric polynomials among continuous periodic functions via Fejer means; a smooth function orthogonal to every character is zero in L2 and hence everywhere. Differentiating the identically zero smooth J_jl shows that its every phi derivative is also zero.

Thus ALL mixed derivatives in (a,b,phi) of W vanish at every seam point. The nonzero gauge and smooth invertible local coordinate changes preserve flatness, so the complete physical jet of Re U_1 vanishes there. This contradicts the exact C033 finite-boundary-order lemma on the actual own smooth wall. Nontriviality is physical: if Re U_1 vanished on any own-fluid open set, continuation and Re U_1((2pi N/k)d)=1+O(1/N) at infinity would contradict one another.

This completes the proof of the stated all-mode exclusion. No uniform bound on modewise vanishing order, no inverse uniform in m, no summation of formal Taylor series, and no modewise interior unique continuation from a flat corner were used.

## 4. Application and strict limits

For the SAME cap family, take x_0=0, ell=cL/k and the original d-aligned coordinates. In C1's plateau the exposed outer faces are exactly r_dimensionless=c(1+mu) for mu>0 and c(1-mu) for mu<0. Their common outer fluid escapes radially to infinity for the full circle. In the above coordinates, a,b sufficiently close to one and less than one correspond to precisely this true outer fluid, with |mu|<w/2. Compact rotational geometry allows one delta for all phi. The hypotheses are therefore paid independently of its hidden cells. All original actual fields and own walls remain intact.

Global axisymmetry was used in C2/004 but is not a hypothesis of this extension. The angular Fourier projection is local to the genuine full-circle fluid product; it does not rotate the entire obstacle or replace its illumination. If only an angular arc is exposed, (C) does not follow: local integration has uncontrolled endpoint terms, and there is no periodic complete-character argument. If the half-faces change shape, the potential and its separability must be recomputed; (D) cannot be inherited. If the circle becomes hidden, equality in O supplies no common field there. These are exact scope boundaries, not evidence of existence outside them.

## First remaining arrow and evidence status

This excludes the stated exposed-collar class and supplies an obstruction to the complete original-source pocket Cauchy system for that class, since such a system would induce the impossible common exterior germ. It does not solve CB or build a matching deformation. The bounded physical follow-through is in 010; the terminal first open arrow is an actual original-plane matching or rigidity mechanism after this collar hypothesis is escaped.

C2/004 and 007--008 remain preserved with their original scopes. This extension has two author sources (C2's local proof, lead M004's all-mode proposal), independently reconstructed here; it has no nonauthor review or service acceptance. Known-denied tools were not called. No new numerical calculation, descendant, role or service request was made for this extension.
