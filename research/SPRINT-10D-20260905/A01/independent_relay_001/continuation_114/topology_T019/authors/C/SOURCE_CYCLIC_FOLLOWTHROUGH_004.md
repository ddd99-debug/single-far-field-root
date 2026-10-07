# Coupled actual-field follow-through of lead003

This answers lead steering002. It does not repeat or promote the seed flux or Green moments. All equalities use the attained nonspherical anchor, the complete real inner exterior problem, and the fixed denominator zeta*. The result is an explicit next forcing and an identified failed estimate, not a conditional Newton theorem.

## 1. The actual next coefficient, without eliminating the outer wall

Let v0 be the true derivative of the old zero-control graph at t0, including both real wall speeds vA,vB and u',chi'; c'=0. Use uncentered common-meridian coordinates first. The true center is recovered once below. Set x0=(1-t0)v0, and write xA,xB for its two normal components. Let P*=exp(-i chi*)U_A[p]/zeta*, with aP,bP and f=fP its complete two normals and outer trace. Then the PHYSICAL upper component of JP x0, before fixed real projection/normalization, is exactly

    K0=-E(aP xA)+bP xB
                -f_mu(D_B xB-D_A xA).                 (C4.1)

D_B and D_A are precisely the full coth/csch operators in the shared definition and C113(57)-(61), with the inner Q^n and both means retained. The four explicit source columns are fixed by the stipulated real input identification, so they contribute zero to JP on this slice. That fact does not remove their contributions to x0 or to the nonlinear source Hessian. The dc/t0 rows vanish because x0,c=0. Any fixed P0 or full upper normalization is applied to C4.1 afterwards. No asserted full-domain isomorphism is needed to compute it. Completion of other fixed gauge rows must be independently checked, as required by lead003 and author A's role.

To derive C4.1 solve the actual outgoing field

    Z=P_A[-aP xA]

on the COMPLETE exterior of A. This is a homogeneous-incident derivative of the fixed plane response. Its outer trace is -E(aP xA). Evaluation at the moving B adds bP xB and its exact common-meridian tangential derivative, the last term in C4.1. Its inner value derivative is zero. Thus K0 is the full geometry derivative of the same plane trace in this chart; it is not a chosen two-phase load or an independent plane field. The outer normal need not be divided by and may have zeros.

With x_trial=beta ell x0 in identified coordinates, the exact physical upper derivative defect is

    beta ell f+B_ell x_trial=beta ell^2 K0.         (C4.2)

This is the first coefficient that must be estimated or canceled. An output-tail estimate alone cannot compute its complete norm, its finite rows, or the next input.

## 2. What the true old second derivative actually says

Work temporarily in one fixed real coordinate chart at the anchor, including Phi,Q,u,chi and the selected gauge. Conversion of chart increments to normal speeds uses the ANCHOR differential. Its own derivative is included in the chart Hessian below; the second derivative of normal speeds is not silently identified with chart acceleration.

Let R(x,t) be the full fixed-denominator trace with c=0. In uncentered coordinates it has the exact source decomposition

    R(x,t)=(1-t)A(x)+t B(x),
    A=(Tr_B W_A[m+zeta h])/zeta*,
    B=exp(-i chi)Tr_B W_A[p]/zeta*.

All geometry, source evaluation and chart transport lie in the actual maps A,B. At the anchor B=f, A=-t0 f/(1-t0). Let a0chart=x''(t0) be the old graph's chart acceleration. Then

    R_x v0=-f/(1-t0),
    0=R_x a0chart+R_xx[v0,v0]+2R_tx v0,            (C4.3)

because R_tt=0 for a fixed x. Write H0=R_xx[v0,v0], and let Kgeom be the complete fixed-normalization geometry derivative of the plane trace along v0. Then

    D B[v0]=Kgeom-i chi' f,
    R_tx v0=(Kgeom-i chi' f)/(1-t0)+f/(1-t0)^2.

Since K0=(1-t0)Kgeom, substitution in C4.3 gives the exact relation

    K0=-(1-t0)^2/2 (J0 a0chart+H0)
                         +[i(1-t0)chi'-1]f.       (C4.4)

Here J0 denotes the raw physical derivative in this equality. The same identity survives any fixed bounded linear output projection; a claimed complete normalized identity additionally needs the shared domain/low-row checks. C4.4 retains the changing-geometry Hessian. Removing H0 would be an error, not a Taylor approximation.

There is a useful sharper diagnostic. The actual phase column is J0 e_chi=-i t0 f, and J0 x0=-f. Thus

    y=(1-t0)^2 a0chart/2-x0
                              +(1-t0)chi' e_chi/t0

satisfies, in the physical trace equation,

    J0 y+K0=-(1-t0)^2 H0/2.                        (C4.5)

Consequently the next cyclic correction is NOT an old graph Taylor coefficient. The old acceleration cancels only the displayed part, leaving the genuine actual Hessian forcing. In particular a source-cyclic series must solve that remaining full real problem or estimate it; it cannot declare y to be x1. The phase entry in y also has a real 1/t0 cost before the specified input restoration.

## 3. Full physical contents of H0, including source and center

The following formulas describe H0 without any frozen-geometry shortcut. Take a straight path in the chosen STATE coordinates at fixed t0 with initial tangent v0. Its actual embeddings have vector velocities V_A,V_B and vector accelerations A_A,A_B. A straight Phi,Q path need not have A_A=A_B=0; Q, embedding and chart composition terms contribute. Let U(s) be the exact total field and I(s) its actual entire incident. Use Eulerian field derivatives in fixed fluid neighborhoods and material traces at the walls. Then

    Udot=Idot+P_A[-Idot|A-grad U.V_A],
    Uddot=Iddot+P_A[-Iddot|A-2grad Udot.V_A
                         -V_A^T Hess(U)V_A-grad U.A_A].       (C4.6)

Only the corresponding scattered parts are outgoing. The outer material derivatives are

    Tdot=Udot|B+grad U.V_B,
    Tddot=Uddot|B+2grad Udot.V_B
                         +V_B^T Hess(U)V_B+grad U.A_B.        (C4.7)

For linear u,chi coordinates and c=0 in the uncentered representation,

    Idot=(1-t0)exp(i chi*)[u' h+i chi'(m+zeta* h)],
    Iddot=(1-t0)exp(i chi*)[2i chi' u' h
                                     -(chi')^2(m+zeta* h)].   (C4.8)

These mixed source derivatives must remain. For a general trial with dc!=0, differentiating exp(i chi)zeta sum c_j r_j gives its further mixed u/c and chi/c terms as well; the source columns are not frozen outside the anchor slice.

At the zero anchor, fixed-denominator differentiation gives

    H0=exp(-i chi*)[Tddot-2i chi' Tdot]/zeta*.       (C4.9)

The omitted multiples of T itself vanish because T=0 at the anchor. Tdot here is the FIXED-t state derivative, not the derivative along the zero graph including t. It is not zero, so -2i chi'Tdot cannot be erased.

If centered coordinates are used, set D=partial3-i. The actual finite centering transform is exp(-iz)Uhat(x+z e3), with z the true uncentered barycenter. It adds

    z' D I,
    2z' D Idot_uncentered+z'' D I+(z')^2 D^2 I

to the first and second transformed incident derivatives, respectively (with the first term Idot/Iddot themselves transformed). The same transformation applies to the fields. z'' is determined by the barycenter quotient, including -2(V'/V)z', and is not an independent correction. The centered boundary acceleration includes its tangential reparametrization and curvature terms from CENTER_FRAME_REPAIR_007(C5)-(C8). Area and normal derivatives enter the pulled field solve and any weighted constant/gauge row. Adding a free center column or applying the zero-wall translation identity off zero would double count or lose these terms.

## 4. Test of the available old bounds: no favorable finite-plane coefficient obtained

In the actual critical spaces, C4.1 gives the honest triangle bound

    ||K0|| <= E0 A_P ||xA||
             +B_P ||xB||+G_P(dB||xB||+dA||xA||),    (C4.10)

where E0 is the complete actual inner-to-outer norm, A_P,B_P are the multiplier norms of the ACTUAL plane normals at the proper inner/outer orders, G_P is the multiplier norm of f_mu, and dA,dB are C113's complete transport bounds. These are not seed coefficients. The actual old graph supplies a tangent with finite norms; it does not supply a numerically or symbolically favorable value of this combination on the new region. No signed cancellation is paid by C4.10.

Using the old graph second derivative instead yields only

    ||K0|| <= (1-t0)^2/2 (||J0 a0chart||+||H0||)
                             +(1+(1-t0)|chi'|)||f||.  (C4.11)

This bound contains an explicit >=||f|| term. Therefore, when f!=0, this triangle use of the old second-derivative identity CANNOT certify even the simple linear defect improvement ||K0||<||f|| at ell=1. This is a failure of that bound, not a lower bound for the actual K0 or a noninvertibility result. A direct signed pairing of the terms in C4.4, or an actual solution for H0 in C4.5, could still help, but neither is supplied by the old statements.

For another proposed ell_new the first concrete necessary test for THIS first trial to reduce the full raw trace norm is

    |ell_new| ||K0|| < ||f||.                       (C4.12)

If f=0 this ratio test is inapplicable and the residual is already zero on the fixed walls; this exceptional case is not assumed. A projected or normalized norm requires the actual corresponding quantities and low rows instead of replacing them by this raw test.

The old bounds in C111 proof(12)-(14) correct only SECTION-GENERATED residuals -Gamma c. The present forcing K0 and, after C4.5, H0 are not proved to belong to that two-column class. The estimate in C111(13) differentiates R=-t Gamma d on that class, and does not estimate R_xx on arbitrary fixed-t wall/source directions away from the selected section. C105's actual forward Taylor proof does supply local finite derivative bounds on its OLD neighborhood, but no evaluated ratio in C4.12 and no certified outside-old segment. Using Cauchy estimates for old graph jets gives factorial/radius losses, not a convergence estimate for the cyclic x_n; the latter solve different full equations.

## 5. Coupling to the actual nonlinear residual, not just the derivative

Let the trial be mapped back by the stipulated D_t^-1 and reconstructed as an actual common-meridian increment, with both means/modulus and center. Denote the resulting finite coordinate increment by Delta. On any segment where the actual re-solve is legal, the EXACT remainder is

    R(x*+Delta,t)=beta ell^2 K0
       +integral_0^1 (1-s) R_xx(x*+s Delta,t)[Delta,Delta] ds. (C4.13)

Any nonlinear coordinate reconstruction remainder belongs in the second term by using the actual fixed-coordinate Delta, rather than identifying normal speeds with finite displacements. Under the old analytic-step hypotheses the meridian construction pays delta^-15 for the full input size; the complete remainder/constant recovery uses the old delta^-40 scope and its smallness condition. Those constants and domains have not been proved valid on an arbitrary new ell tube. C4.13 does not extend them by definition.

For an actual new trial to improve the complete raw residual, a sufficient concrete inequality would have to bound the sum of the ACTUAL defect beta ell^2 K0 and the ACTUAL Hessian integral strictly below beta|ell| ||f||. Neither term can be signed independently and dropped. No such favorable inequality at any demonstrably new ell was obtained from the read old graph/forward estimates. Therefore this role produces zero new exact states and zero newly protected tube segments.

## Dependencies and exact first unpaid arrow

Read lead/003_SOURCE_CYCLIC_TEST.md, shared EXACT_PLANE_PENCIL.md, C113 packet002 Parts I-III, C111 proof sections5-9, C105 PartIII.5-7 and PartVIII.1-3, and CENTER_FRAME_REPAIR_007. They provide the actual tangent, forward formulas and old local scopes, not a verdict for C4.12-C4.13.

The single first open arrow is: the actual complete plane-response derivative K0=JP x0 in C4.1, together with its genuine Hessian forcing, admits a paid signed source-specific correction/remainder estimate at a demonstrably new ell within the original width, input and geometry budgets. No preverified new inverse was assumed before testing this coefficient. The attempt reaches a specific unbounded coefficient/inequality, not an impossibility theorem.
