# C116 B — exact failure of a specified plane-cancelling feedback

Immutable bounded AUTHOR derivation. Problem c018_topology/T021; same lead 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. RH_MODE=RETHLAS_ONLY; history-aware. Requested gpt-6-astra / ultra, backend UNKNOWN. No independent review, verifier submission or acceptance.

## 1. Proposed mechanism, fixed before its test

The attempt is to exploit intermediate real nonzero controls to simplify the COMPLETE nonlinear source forcing, rather than assume a new inverse. Use the exact shared source

    I=epsilon e^(i chi)(m+zeta h)+t p+e^(i chi)zeta sum c_j r_j,
    epsilon=1-t, zeta=u+i v, v=1/10.

Choose exponential time t_s=epsilon and try to prescribe c_s=-c. In addition choose real u_s,chi_s so the explicit coefficient of the actual complete plane response M_S p cancels from the full zero-state tangent. No source is evaluated in a solid; M_S and both normals are those of the same actual including-c inner field.

This differs from the lead's lawful old-domain damping construction, which solves for lambda using the actual d map. The present candidate prescribes particular source-algebraic rates instead. It must earn their physical realizability. No condition c=0 or c/t=0 is imposed on general intermediate states.

## 2. Derivation of the unique stated real rates

At a full zero the exact identities, with all c-dependent source terms retained BEFORE substitution, are

    epsilon Mq0+t Mp+Gamma c=0,
    M I_u=-[epsilon e^(i chi)Mm+t Mp]/zeta,
    M I_chi=-i t Mp.

These follow from I_u=epsilon e^(i chi)h+e^(i chi)sum c_j r_j and I_chi=i(epsilon q0+sum c_j Q_j). With L(H)=-E(a H_A)+b H_B, the full real tangent under c_s=-c becomes

    L(H)=[-1+t u_s/zeta+i t chi_s]Mp
                        +epsilon e^(i chi)u_s Mm/zeta.   (F1)

All complex scalars in (F1) multiply physical traces BEFORE any real projection. We do not commute them through a real extractor. Since u>0, imposing the complex scalar equality in square brackets gives uniquely

    u_s=(u^2+v^2)/(t u),
    chi_s=v/(t u).                                     (F2)

The first physical arrow of this mechanism is therefore the control-free shape equation

    L(H)=epsilon e^(i chi)(u^2+v^2) Mm/(t u zeta).       (F3)

Although m is a degree-zero entire incident template, M_S m is the WHOLE response of the changed inner material on the changed outer wall. It is not a constant trace, and (F3) has not become a scalar wall equation. The actual including-c normal factors a,b and the full real analytic range remain decisive.

## 3. Actual positive anchor at which that physical arrow fails

Use the unchanged t_b=tau_old/4 and the actual old zero label lambda_b=lambda_pm(t_b), which belongs to the shared augmented label family. It has c_b=0 and d(t_b,lambda_b)=0. This is the actual attained positive-t state, not the spherical t=0 seed and not a numerical near-root.

The complete C105 real augmented inverse is valid here in its declared full analytic spaces, with both true walls, both controls, all high-to-low return, both low rows, actual weighted constant, both Laurent means/modulus, and the actual source/normal data. Its uniqueness has the following exact consequence: for given t_s and lambda_s, the only possible control derivative of a full zero tangent is the derivative of the actual selected section c_sec=t d. Indeed subtract that section tangent from any putative tangent; the full homogeneous augmented projected equation has zero inner velocity and control increments by the old isomorphism, and the old nonzero b_R recovers zero outer velocity. This does not assume a new inverse, extend the old domain, or remove a shell compatibility.

At the chosen root label, the necessary control derivative for rates (F2) is

    c_s,required=t_b epsilon_b partial_t d+G_b V_b,
    G_b=D_lambda d(t_b,lambda_b),
    V_b=((u_b^2+v^2)/u_b, v/u_b).                       (F4)

By contrast the candidate c_s=-c prescribes c_s=0 at THIS root label. Its feasibility requires the complete vector in (F4) to vanish. This is a consequence of the particular feedback prescription, not an imposed zero-control bottom row for arbitrary continuation.

## 4. Exact lower bound for the mismatch

C111 PROOF section 5 gives the actual old bounds

    ||G_b^{-1}||_2 <= 1/5,
    |partial_t d| <= B_t,
    M B_t tau_old <= r/4,  M=1/10.                     (F5)

Thus t_b B_t<=5r/8. The same C111 construction chooses disjoint radius-2r Euclidean parameter balls about the two seed phase roots. Their common u coordinate is the same and their phases differ by pi. Taking adjacent phase lifts therefore gives 4r<=pi, hence r<1 using pi<4. This only reads the already chosen old r; neither r nor tau_old nor t_b is retuned.

The actual root lies in the original u interval [2/25,9/100]. Consequently

    |V_b| >= v/u_b >= 10/9,
    |G_b V_b| >= 5|V_b| >= 50/9.

The reverse triangle inequality in (F4) gives

    |c_s,required|
       >= 50/9-t_b epsilon_b B_t
       >= 50/9-5r/8
        > 50/9-5/8 = 355/72 >0.                       (F6)

This is a strict, source-specific failure of the first physical arrow (F3) at a member of the shared EXACT positive augmented family. All derivatives are derivatives of its full old nonlinear section. There is no finite-matrix replacement of the high solver, no additional eigenvalue hypothesis, no derivative-order predictor, and no floating computation.

If one declines to use the separation convention for the two old parameter balls, the prior line 50/9-5r/8 remains the exact general estimate and is positive whenever r<80/9. The stipulated disjoint old balls are much smaller and give (F6).

Therefore this particular source-algebraic feedback cannot launch as a C1 full-zero path in the inherited analytic response class. Nonaxisymmetric additions do not repair an axisymmetric equation within any class whose axial average belongs to that same old analytic domain: the actual axisymmetric field and forward solver commute with axial rotations, so averaging a hypothetical solution yields the rejected axisymmetric solution. No exclusion is asserted for a different function space, singular launch, or a different feedback.

## 5. Independent endpoint/source-budget failure of the same feedback

This calculation concerns the prescribed source path even if its physical launch failure were ignored. It is not a claimed geometry continuation.

Let A(t)=e^(i chi(t))zeta(t), distinct from the material A and from its barycenter. From (F2),

    A_s=e^(i chi)(u_s+i zeta chi_s)=A/t,
    A(t)=A_b [epsilon_b t/(t_b epsilon)].               (F7)

The multiplier in brackets is real positive, so arg A is constant. The physical real parameters satisfy

    u(t)^2+v^2=(u_b^2+v^2)[epsilon_b t/(t_b epsilon)]^2,
    c(t)=epsilon c_b/epsilon_b.                         (F8)

For an arbitrary label with its own real c_b, the incidence is EXACTLY

    I(t)=epsilon e^(i chi(t))m
          +t[p+(A_b/t_b)(epsilon_b h+sum c_b,j r_j)].  (F9)

This retains every plane angular mode and all source coefficients. The controls themselves tend to zero, but their physical products need not: c_j Q_j=(t/t_b)A_b c_b,j r_j. Also epsilon e^(i chi)zeta h=(t/t_b)epsilon_b A_b h. Hence the limiting incidence is

    I_infty=p+(A_b/t_b)(epsilon_b h+sum c_b,j r_j),      (F10)

which is NOT p. The extra degree-three coefficient epsilon_b A_b h/t_b is nonzero, since epsilon_b>0, zeta_b!=0, H3(a)!=0, and h is the nonzero regular degree-three template. The degree-one and degree-two controls cannot cancel it. This conclusion holds even for the root label c_b=0.

The full incident can remain bounded in each fixed X_L along (F9); we do not falsely report incident blowup. Instead the factor Q_j grows while c_j decays, and a nonzero auxiliary degree-three term survives. Looking only at |c| or at integrability of c_s would miss the endpoint failure.

Moreover the prescribed u reaches the old upper limit U=9/100 at

    t_exit=t_b R/(epsilon_b+t_b R),
    R=sqrt((U^2+v^2)/(u_b^2+v^2)) <= sqrt(181/164)<2.  (F11)

Thus t_exit<2t_b=tau_old/2 if u_b<U (with immediate exit if u_b=U). Even as a source-coordinate path it leaves the old allowed u cylinder before the old t ceiling. Extending u past that limit requires new inverse constants and common complex-parameter domains; it still does not cure (F10). Neither changing geometry nor centering can convert the nonzero complete residual source into p without an additional proved cancellation. In particular a synchronized bounded centering is invertible on the entire source; unbounded-center limits would require a separate physical compactness/source argument and are not part of this specified fixed-frame mechanism.

## 6. Nonlinear and geometric budget consequence

There is no legitimate new nonlinear iteration to budget for this feedback: it fails its first complete real tangent at the attained anchor, before new walls or source domains are constructed. Accordingly no reach/gap, analytic-width, flux or exterior estimate is claimed beyond the old state. All those old guards are intact at the test state; their degeneration is not the reason for (F6).

Allowing c_s to take the nonzero value in (F4) would remove this immediate inconsistency, but would abandon the specified damping law. Choosing lambda_s via the actual d inverse instead, as in the lead's 002_EXACT_OLD_DOMAIN_DAMPED_FAMILY, gives a valid different OLD_LOCAL family and is not contradicted. The source-resolved nonlinear guard in B draft002 remains only a candidate sufficient test until its actual normal/field bounds are proved on a new domain.

## 7. Scope, status and first remaining arrow

This is a D-scoped author countertest of the explicit real feedback (F2) combined with t_s=1-t and c_s=-c. The definite failure is (F6). The additional terminal failure (F10) tests the same prescribed source coefficients, without asserting a matched family exists.

A0: old inverse and derivative bounds, plus exact feedback algebra. A1: no new continuation drift upper bound or protection estimate. A2: no new augmented family and no new zero-control state outside whole old coverage. A3: no original-p endpoint. CB/SC remain unresolved. No claim of corpus novelty, independent acceptance or full-target verification is made.

Exactly one first remaining arrow: obtain a source-specific complete real nonlinear continuation estimate for a DIFFERENT feedback or free-control family beyond the whole old sufficient domain, with common complex widths and the actual source/geometry/flux/exterior budgets paid. Its absence is missing evidence, not an impossibility result.

## Dependencies and reproduction

Read the entire shared exact family, C105 PROOF Parts III–V and VII, C111 PROOF in full (especially section 5), and the lead's exact old-domain damped-family proof. Section 2 follows by differentiating the actual source BEFORE using its full-zero equation. Section 3 uses only the actual C105 old isomorphism and section derivative. Section 4 substitutes C111 constants; section 5 integrates the explicit two real parameter equations and evaluates the complete entire source. The rational arithmetic can be checked by hand. No code is needed for this feedback result, and no denied MCP, public search, verifier, Horizon, Goal, Git, service or account action was used.
