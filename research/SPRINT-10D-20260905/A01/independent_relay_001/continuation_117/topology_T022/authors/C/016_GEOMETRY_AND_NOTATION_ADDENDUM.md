# AUTHOR C — actual geometry response and notation addendum 016

This incorporates the final same-task steering. It supplements the existing RESULT/STATE_DELTA and earlier numbered derivations without overwriting them. FULL additional source: authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md. Lead004 was reread fully. No A010 or other unlisted subsequent work is assumed to have been read or verified.

## 1. Exact-path provenance and residual notation

C012 already records the append-only correction to C011 section6. The actual FULL-read and reread paths are lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md and lead/003_DOMAIN_COMPARISON_AND_CURRENT_SELECTION.md. They are included by those exact paths in the final source bindings. No nonexistent descriptive lead filename is treated as a successful source read.

In C011's expression -k^2(Delta_B+1)R, the symbol k means the OUTER NORMAL SPEED used in C006 and C011, NOT the original physical wavenumber. To eliminate that collision, write this term as

    -h_B^2(Delta_B+1)R

in normalized wavenumber-one coordinates, exactly as C112 eq2. With original physical wavenumber k_phys, the corresponding expression is -h_B^2(Delta_B+k_phys^2)R. It is the square of the outer normal speed that multiplies the boundary Helmholtz operator. No original parameter has been changed.

## 2. Independent sign and source check of A009

At the attained actual S_b, let D=U_b-U0, u_i=U0|i and v_i=h_i n_i+T_i. The whole D has incidence t V_b and trace -u_i on either wall, using each material's own exterior. Thus

    partial_n D=t N_i V_b-Lambda_i u_i,
    grad_surface D=-grad_surface u_i.

These imply A009(1), including its nonzero tangential term. The source identity V_b=(P_b-I_b)/(1-t), P_b=p+d_b.Q, uses c_b=t d_b. This P_b is correctly different from A005's p+[c_b+(1-t)c'_b].Q. There is no assigned control drift.

Substitute u_i=a_i h_i-r_i and N_i I_b=a_i only for the COMPLETE zero field. Expanding the actual DtN and tangential product gives

    r_i=-a_i w_i+G_i,
    w_i=h_i Lambda_i^re h_i+T_i.grad h_i+t h_i/(1-t),
    R_*=L_b w+R_red,  R_red=-G_B+E_b G_A.

The signs and the realness of w agree with A009: Lambda^re preserves real data and h_i,T_i are real actual displacements. G_i retains -h_i[Lambda_i^re,a_i]h_i, the full imaginary outgoing term, -h_i T_i.grad a_i, the source term, J_i, and both h_i Lambda_i r_i and T_i.grad r_i. No finite-degree normal or zero separate trace has been inserted.

Under lead004's already-paid full-response convention

    L_b X(R)+R-k(R).M_b Q=0,

linearity and uniqueness yield

    X_*=X_b(R_red)-w,
    k_*=k_b(R_red).                                    (G1)

Indeed the response to the actual real shape load L_b w is X=-w,k=0. This proves the claimed return of the real principal term in the GEOMETRY, even when that term is annihilated by the CONTROL extractor. The total R_red is physically compatible because it is R_*-L_b w; the separate pieces of G_i need not each satisfy the weighted flux condition.

## 3. Consequence for the hostile check and remaining arrow

G1 is a substantive correction to any attempt to infer a full geometric bound from the control commutator cancellation. A small control response alone has not bounded w or X_b(R_red). In the true normalized geometry equation Z_t=-X_*/[t^2(omega.nu)], BOTH -w/t^2 and X_b(R_red/t^2) must be paid, along with the actual chart reciprocal. Even a successful signed or small dual pairing would not replace that obligation.

A009's displayed strong-to-weak estimate is OLD_LOCAL at S_b and uses the actual higher r=4 input, not an invented order-zero conormal estimate. Its strong remainder/displacement norms and the delta^-15/delta^-40 recovery losses do not close a one-space iteration or extend old coverage. This is an algebraic rejection of the proposed inference, not a counterexample to existence or to every possible source-adapted bound. It uses the same actual family, not a generic matrix/example.

For clarity the SINGLE first open arrow in the aggregate C return is the complete actual geometry/control response and nonlinear protection bound beyond the WHOLE old sufficient coverage. This includes paying -w+X_b(R_red), the moving analytic-dual defect on actual loads and both Q columns, and all off-zero/cumulative budgets. A dual-only estimate would address part of that arrow, not its entirety. The fixed-forward constants in C013 protect only the already identified scalar.

## 4. Final status and evidence

No new state, zero-control increment, complete protected region or disappearance of auxiliary incidence has been obtained. Terminal verdict remains CHECKPOINT. C010 is old degree-seven calibration, not a main result. Provenance/path corrections, normal-speed clarification, lead007 constants/orientation check and A009 geometry check are now all saved. The exact source bytes are bound by script013; output checksums cover this addendum too. These are author checks, not nonauthor or service acceptance. No new branch, request, role, scan, scalar variant or denied-tool retry occurred. No owned descendant or tool request is pending.
