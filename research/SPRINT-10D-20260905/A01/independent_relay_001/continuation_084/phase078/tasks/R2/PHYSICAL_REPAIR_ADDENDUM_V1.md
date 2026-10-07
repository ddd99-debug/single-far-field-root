# Exact full-wall repair of the compact-ring construction

Author addendum to frozen FULL_ARGUMENT_V1.md, SHA256 D586C5EFC52B8C920A90A6D6524587EC2A9CB878E41E3E5EAD788A569395CEC1. This file does not revise the frozen bytes. RH_MODE=RETHLAS_ONLY. Original problem remains UNRESOLVED.

## Scope and hypotheses

Use exactly D1,D2,s1,s2,p,k,d of FULL_ARGUMENT_V1.md. Let Phi_j=exp(ik s_j)/s_j on the whole true exterior Gj. Let U_Dj=p+u_Dj^s denote the actual sound-soft physical solution for Dj, with the original coefficient-one plane. The following is a complete actual-response calculation; it does not treat a freely assigned source density as a physical control.

## Full Dirichlet repair cancels the ansatz coefficient

To repair p+c Phi_j to zero on the ENTIRE Gamma_j, the required radiating correction w_j has full Dirichlet datum -p-c Phi_j. The explicit identity

    w_j=u_Dj^s-c Phi_j

holds everywhere on Gj. Its right side is outgoing, homogeneous on Gj and has exactly the required complete wall datum. Exterior Dirichlet uniqueness gives the identity, independently of any interior resonance. Therefore

    p+c Phi_j+w_j=U_Dj,
    w_j^infinity=u_Dj^infinity-c exp(ka hat_x dot d).

The repaired physical total field is independent of c. Although the unrepaired fields agree in far field, their repaired far-field difference is exactly

    u_D1^infinity-u_D2^infinity.

Neither a cut choice nor the coefficient c supplies a new adjustment parameter for this difference. Both complete actual fields remain in the formula. This is the free-load cancellation mechanism, recognized as an antecedent rather than advertised as a new general theorem. Here it is executed for the fully specified bounded two-cut construction.

## A concrete geometry where the repaired physical far fields provably differ

This subsection uses the complete carrying exposed-angle result in C033_P.md, not a model verdict: under the original physical sound-soft hypotheses, equal full complex far fields force each E-exposed transverse old-wall contact angle to be a rational multiple of pi. The entire exact statement/proof is staged at staged_continuation/terminal_stage_20260926d/carrying_inputs/C033_P.md and was read by R2 before use. Its smooth-wall finite-order and exposed-contact assumptions apply to the analytic obstacles here. We do not reprove or claim novelty for that theorem.

Let

    tau1=(15+sqrt(33))/16,
    r1=a sqrt(tau1),
    A=sqrt(tau1)/(2sqrt(1-tau1/2)),
    B=sqrt(tau1)[8+1/(2sqrt(1-tau1/2))].

Both A and B are strictly positive algebraic constants. Fix the previously free geometry parameter to be

    epsilon/a=e=[A+B+sqrt((A+B)^2+32AB)]/(4sqrt(2)AB).       (8)

This is positive. On rho=r1, h=-2t, so the lower boundary of D1, z=-t, meets the upper boundary of D2, z=h+t. Their whole circle is exposed to E. Indeed for r1<rho<sqrt(2)a one has h<-2t, and the actual common-fluid gap is

    h+t<z<-t.

The path z=h(rho)/2 continues radially through this gap to rho>sqrt(2)a, where both obstacles are absent, and then to infinity. Thus E accumulates on the circle. No hidden-contact-to-exposed-contact inference has been made; this is the outer circle, distinct from the inner boundary circle of H.

The oriented unit normals at this outer circle are proportional, in the radial/z plane, to

    n1=(eA,-1),     n2=(eB,+1).                         (9)

The signs follow from the actual solid sides: D1 lies above its lower wall, while D2 lies below its upper wall. Both radial components are positive. The two vectors are never parallel for e>0, so the intersection is transverse. Their oriented cosine is

    cos(theta)=(e^2 AB-1)/sqrt((1+e^2 A^2)(1+e^2 B^2)).  (10)

Equation (8) is the positive root of

    2sqrt(2)AB e^2-(A+B)e-2sqrt(2)=0.

Hence e^2AB-1=e(A+B)/(2sqrt(2))>0. The cross-product magnitude of (9) is e(A+B), so cot(theta)=1/(2sqrt(2)), with theta in (0,pi/2). Therefore cos(theta)=1/3 exactly.

This theta is not a rational multiple of pi. A self-contained argument: if theta/pi were rational, choose N with Ntheta an even integer multiple of pi. The polynomials P0(X)=2, P1(X)=X, P_(n+1)(X)=X P_n(X)-P_(n-1)(X) have integer coefficients, P_N is monic, and P_N(2cos theta)=2. Thus 2cos theta=2/3 would be a rational root of the monic integer polynomial P_N(X)-2, impossible by the rational root theorem.

The carrying exposed-angle theorem now shows that the actual physical sound-soft far fields of these particular D1,D2 cannot agree. This conclusion is exact and concerns the repaired physical solutions, not the auxiliary fields. It does not need their explicit solution or a floating residual.

Thus this one concrete complete-wall repair is executed to a definitive failure: the common complex-ring far field cannot survive repair of both walls. The exposed-angle theorem is an old mechanism applied here as a hostile realization test; the new bounded-cut source construction has not become a route to original uniqueness.

## Preserved orientation countercheck

The lead's proposed alternative claimed that cos(theta) had lower bound 2sqrt(AB)/(A+B), so cos(theta)=1/3 would be unattainable. That bound would correspond to the angle between vectors with SAME-sign vertical components. It does not apply to the actual old-wall outward orientations in (9). In fact as e tends from zero to infinity, theta decreases from pi to zero, so every cosine in (-1,1) is attained. The lead independently rechecked the gradients and acknowledged this as a lead-side orientation error at 10:49 UTC; the original R2 choice was not a failed mathematical attempt.

An actual standard-library arithmetic check at (8) gave tau1=1.2965351654086268, A=0.9599662313897437, B=10.069206078169064, e=0.5813618395379374, n1=(0.5580877341750426,-1), n2=(5.853852168290947,+1), and cosine=0.33333333333333326. These decimal values are a sign-error diagnostic only. The proof is the exact oriented-gradient calculation above.

## First open arrow and limitations

This addendum closes the entire repair test for one explicit admissible pair using a pre-existing carrying theorem. It does not exclude every pair arising from arbitrary compact branch structures, prove original uniqueness, or produce a sound-soft counterpair. The first remaining original physical arrow is still to realize, or exclude in full generality, complete smooth zero walls compatible with bounded hidden continuation. No verifier was called by R2, and no canonical state was modified.
