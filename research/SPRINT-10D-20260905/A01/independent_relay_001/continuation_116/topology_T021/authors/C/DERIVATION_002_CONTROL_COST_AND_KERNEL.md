# C116 author C — the actual u/phase direction and control cost

AUTHOR_RESEARCH, unreviewed, not submitted. This is a conditional necessary-condition test on a full physical family, not its construction. DERIVATION_001 remains unchanged. The lead's current `lead/001_SOURCE_ALGEBRA_AND_ENDPOINT_TEST.md` was read after DERIVATION_001; its endpoint local-uniqueness test is credited as current preparation. The present quantitative test uses a different parameter-direction identity and still does not supply a carrying drift estimate.

## 1. Exact source coordinates and whole differential

Set v=1/10, R(u)=sqrt(u^2+v^2), theta=chi+arg(u+iv), alpha=R(u)c. Here alpha is a new name for the SAME two real controls in physical amplitude coordinates, not an additional control or the seed normal constant. Use `alpha_vec` for it below. Then at every t,

    I=(1-t) qtilde(u,theta)+t p+e^(i theta) alpha_vec dot r,
    qtilde=e^(i theta)[(u-iv)m/R+R h],
    f_u=partial_u qtilde|theta
       =e^(i theta)[i v(u-iv)m/R^3+(u/R)h].             (C1)

The derivative follows by differentiating R'=u/R. It is a full entire source identity. In any fixed X_L,

    ||f_u|| <= (1/v)||m||+||h||,

since v/R^2<=1/v and |u|/R<=1. No deformed response or inverse bound follows from this source bound.

Suppose an ACTUAL C1 augmented family is given on a parameter disk V at a fixed t, with the complete original walls and forward response. Pull the disk by the orientation-preserving diffeomorphism (u,chi)->(u,theta); call it W. Let H^u_A,H^u_B be the true normal components of its u derivatives at fixed theta. Differentiating its complete zero identity gives exactly

    L_S(H^u_A,H^u_B)+Gamma_tilde,S partial_u alpha_vec
          =-(1-t) M_S f_u,                            (C2)
    Gamma_tilde,S v=M_S[e^(i theta)(v dot r)],
    L_S(H_A,H_B)=-E_S(a_S H_A)+b_S H_B.

All a_S,b_S,E_S refer to the actual INCLUDING-C field and geometry at that parameter point. The inner equation is differentiated by the actual pulled-back exterior solver; the outer derivative includes the actual outer normal. Its tangential term vanishes only because this family has the complete zero trace. No area or off-zero Newton term is discarded: no off-zero Newton estimate is asserted. Both Laurent means, modulus and pole conditions remain part of the actual family being differentiated.

In original coordinates the same identity uses

    partial_u|theta=partial_u+(v/R^2)partial_chi,
    partial_u alpha_vec=R[(partial_u+(v/R^2)partial_chi)c+(u/R^2)c].

This explicitly retains the c-dependent source terms. It is not the false identity obtained by dropping them.

## 2. Degree forces a transverse response, without a full inverse premise

Assume at this t that c has nonzero degree on V and is nonzero on its boundary. Define

    m_alpha=min_boundaryW |alpha_vec|>0,
    L_u=sup_W u-inf_W u>0.

For the original radius-rho disk L_u<=2rho and L_u<=1/100. There is an interior zero (u*,theta*) of alpha_vec. In the connected component of the line theta=theta* through this zero, move u to either endpoint on boundary W. The u-length is at most L_u. Integrating the actual derivative from zero to that boundary point gives

    integral |partial_u alpha_vec| du >=m_alpha,
    sup_W |partial_u alpha_vec| >=m_alpha/L_u.         (C3)

This uses the actual curved domain W; no claim of global fiber convexity is needed. Its component containing the zero is an open interval and its finite endpoint is on the boundary. Continuity supplies the endpoint values. Multiplication c->R(u)c and the domain diffeomorphism preserve degree and zero/nonzero sets. Also m_alpha>=sqrt(41)m_c/50 on the stipulated u interval.

For 0<=t<1, (C2) itself exhibits a solution of the UNIT source problem

    Atilde_S(H,v)=M_S f_u,
    (H,v)=-(H^u,partial_u alpha_vec)/(1-t),
    Atilde_S(H,v)=L_S H+Gamma_tilde,S v.              (C4)

Its control cost somewhere on the parameter disk is therefore at least

    m_alpha/[(1-t)L_u].                              (C5)

This is initially a statement about this section's differentiated solutions. To conclude a lower bound for the cost of EVERY solution to the same forcing, the exact required hypothesis is

    ker Atilde_S is contained in {v=0}.               (C6)

Under (C6), any two solutions differ by a kernel element with zero control, so the control component is unique. Denote that component by Kc_S on the actually attainable forcing only. Then

    sup_W |Kc_S M_S f_u| >=m_alpha/[(1-t)L_u].         (C7)

No right inverse on arbitrary forcings, onto assertion, hidden fixed cokernel dimension or new Banach-space estimate is assumed. If (C6) fails, a genuine control-changing homogeneous real solution is already present; (C7) is not then asserted for an arbitrary selected inverse.

For a continuous boundary-avoiding family all the way to t=1, compactness of [t_b,1] times boundary V gives a positive uniform m_alpha. Thus such a family cannot retain BOTH control uniqueness (C6) and a uniformly bounded source-specific Kc_S M_S f_u up to the endpoint. This concerns the explicit u/phase source (C1), NOT the longitudinal forcing p-q0. Divergence in this transverse direction alone does not disprove an integrable t-drift or singular continuation.

## 3. Actual terminal kernel consequence, conditional on the attained family

If a C1 complete family exists at t=1 with nonzero degree and boundary avoidance, (C2) has zero right side. By (C3) there is a point with partial_u alpha_vec!=0. There

    Atilde_S(H^u,partial_u alpha_vec)=0

is a control-changing homogeneous solution of the ACTUAL full linearized equations. It is not the pure source-coordinate redundancy of DERIVATION_001, which changes no physical amplitude and no walls. Nor is it a bare translation vector, whose controls are zero.

At a simple terminal zero, the stronger identity

    L_S D_lambda Phi+Gamma_S D_lambda c=0

produces two independent homogeneous augmented vectors, with independent control components, from the two parameter derivatives. Consequently the kernel is at least two-dimensional in those control components. This does not imply surjectivity fails, and it does not assert that such a zero has been attained.

True centering needs care. At a c=0 original-p state the source is p, so subtracting its synchronized common translation changes neither incident nor controls; these two control-changing vectors cannot be removed by the old pure translation quotient. At a c!=0 augmented state a translation changes the auxiliary source, so any centered version must retain the induced source-center derivative. The uncentered identity above is always the stated one. It would be false to subtract translation at nonzero c and omit its source column.

## 4. Relation to predecessors and failure boundary

C100 GLOBAL_RETURN section 2 proves an uncentered full inverse lower bound from the translation vector, with the additional c-dependent translation terms. Its CENTERED_RANGE_ADDENDUM proves exactly what subtracting translation does. C100 author A sections 3-6 give a different spherical common-phase compactness obstruction; v stays 1/10 here and no common-phase retuning is used. Its section 7 already proves the complete source-tail distance and homogeneous scaling limitation; those are not new here.

The present test is a parameter-direction control-component lower bound obtained from an assumed genuine family and its disk degree. It survives allowing a shape-only kernel, provided control components are unique; it says nothing about a new attainable state or an upper drift budget. It is preparation/diagnosis, not an A1/A2/A3 result and not a reason for verifier submission.

First open arrow: actual source-specific solvability and useful accumulated control/geometry costs beyond the whole old sufficient section coverage. The hypotheses of the endpoint statements above are not established there.

Reproduction is exact: differentiate (C1), use the two whole-wall derivative signs, then integrate along a fixed-theta fiber. No executable scattering or numerical calculation is used.
