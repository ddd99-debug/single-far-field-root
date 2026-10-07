# A009 — actual S_b: source-adapted full geometric response test

Continuation of A003/A005 in response to lead004 and the current author steering. This record is append-only. It does not replace the shared family, construct a new state, or claim acceptance. All operators below are at the attained OLD section state S_b with t=t_b=tau_old/4 and its fixed initial lambda. The controls c_b, and hence d_b=c_b/t_b, are the actual section values.

## 1. Statement and hypotheses of the calculation

Work first in the uncentered frame. Let I_b=(1-t)q0+t p+c_b.Q, U_b its full A-exterior field, and a_i=partial_n_i U_b on its two zero walls. Here a_A=a, a_B=b are NOT phase-normalized. Let Lambda_i be the physical material-outward outgoing DtN of the COMPLETE exterior of the individual material i. The shell is only used where the A-field is defined; the independent B solver is used on B's own exterior. Set

    N_i f=partial_n_i f-Lambda_i(f|i),
    P_b=p+d_b.Q,       V_b=p-q0+d_b.Q=(P_b-I_b)/(1-t).

P_b is specific to this endpoint calculation. It differs from the source p+[c_b+(1-t)c'_b].Q in the SECOND t-derivative calculation A005. No value or law for c'_b is imposed.

For the actual radial displacements of lead001/004, put

    v_i=rho_i omega=h_i n_i+T_i,   h_i=h_i^rho,
    u_i=U0|i,
    J_i=int_0^1 theta Hess U0(R_i omega+theta v_i)[v_i,v_i] dtheta,
    r_i=grad(U_b-U0).v_i+J_i.

Thus u_i=a_i h_i-r_i, and R_*=-r_B+E_b r_A=M_b q0-L_b(h_A,h_B). Every tangential term in grad(U_b-U0).v_i is retained. U0 in J_i is its explicit old radial expression; no new total field is evaluated inside its solid.

The conclusion below is an exact decomposition and an OLD-LOCAL upper bound on this actual S_b. It is not a no-loss differential inequality, a new protected interval, or a new numerical upper constant.

## 2. Own-exterior substitution, including the nonzero separate traces

D=U_b-U0 has incident t V_b and outgoing remainder on either declared exterior. Its trace at i is -u_i. Therefore

    partial_n_i D=t N_i V_b-Lambda_i u_i,
    grad_i D=-grad_i u_i.

The second equality concerns the tangential gradient. It is generally nonzero: neither U0 nor D has been assigned a zero outer trace. Consequently

    r_i=t h_i N_i V_b-h_i Lambda_i u_i-T_i.grad_i u_i+J_i.       (1)

Substitute u_i=a_i h_i-r_i and split Lambda_i=Lambda_i^re+i Lambda_i^im. Real and imaginary parts are defined on real boundary functions and extended complex linearly. Define the REAL normal profile

    w_i=h_i Lambda_i^re h_i+T_i.grad_i h_i+t h_i/(1-t),

and the complete complex remainder

    G_i= t h_i N_i P_b/(1-t)
          -h_i[Lambda_i^re,a_i]h_i-i h_i Lambda_i^im(a_i h_i)
          -h_i T_i.grad_i a_i+J_i
          +h_i Lambda_i r_i+T_i.grad_i r_i.                    (2)

The actual zero-field fact N_i I_b=a_i is used ONLY for the complete I_b. It gives exactly

    r_i=-a_i w_i+G_i,
    R_*=L_b w+R_red,       R_red=-G_B+E_b G_A.                 (3)

This is the nonautomatic source-adapted substitution: the explicit forcing is the plane plus the PAID d_b columns, the real principal geometric contribution is exhibited, and both the imaginary outgoing response and the tangential terms survive. The implicit-looking r_i on the right is the already defined endpoint remainder of the attained state, not a proposed contraction solution.

## 3. What the COMPLETE response does with the extracted term

Use lead004's convention

    L_b X(R)+R-k(R).M_b Q=0.

Because w is real and L_b w is an actual geometric tangent, uniqueness of the old complete augmented solve gives

    X_*/t^2=-w/t^2+X_b(R_red/t^2),
    k_*/t^2=k_b(R_red/t^2).                                (4)

R_red is physically compatible: it is R_*-L_b w. Its weighted constant follows from the actual Green constraint on those complete terms. No inverse is assigned to arbitrary complex traces, and the separate terms of G_i are not each declared to satisfy the flux constraint.

The real principal term which disappears in a CONTROL pairing is explicitly recovered as -w in the GEOMETRY. In particular A003's cancellation cannot be used as a bound for X_* without paying w. Both low/control rows and their feedback remain inside X_b,k_b in (4).

Write H_i=h_i/t, Tbar_i=T_i/t, Rbar_i=r_i/t^2. Then the exact normalized quantities are

    W_i:=w_i/t^2
       =H_i Lambda_i^re H_i+Tbar_i.grad_i H_i+H_i/(1-t),

    Gbar_i:=G_i/t^2
       =H_i N_i P_b/(1-t)
        -H_i[Lambda_i^re,a_i]H_i-i H_i Lambda_i^im(a_i H_i)
        -H_i Tbar_i.grad_i a_i+J_i/t^2
        +t[H_i Lambda_i Rbar_i+Tbar_i.grad_i Rbar_i].          (5)

This retains the complete source and full radial displacement. Finite degree of q0 implies no finite degree for any of a_i, H_i, Rbar_i, E_b, or either actual Q response at S_b.

## 4. Actual-anchor bound that can presently be paid

Choose once a fixed pair of smaller positive widths sigma,H with H=sigma+log(1/Q_b), strictly below the retained C105 geometry width. The old whole complex state neighborhood provides the actual forward, full high inverse, two-control inverse, projection/flux, and chart margins at S_b. The C105 r=4 conormal estimate has input A^(17/4) and output A^(13/4). This is used with its HIGHER input, not relabeled as an order-zero bound.

For each boundary use its pulled-back A_w^(17/4) norm as the strong input norm; vector norms are sums of the pulled-back Cartesian component norms. Products and surface gradients below are bounded into A_w^(13/4), hence into A_w^(1/4), with constants paid by that actual chart and fixed widths. The C105 full transfer is then applied at exponent1/4 with the matching two widths. This avoids assuming an unproved same-space product law at exponent1/4.

Let B_i bound ||H_i||_strong+||Tbar_i||_strong, D_i bound the actual Lambda_i and surface-gradient maps on these spaces, A_i bound the actual normal multipliers and their first tangential derivatives, and F_i=||N_i P_b||_(13/4). Let C_U bound the explicit Hess U0 pullback on the entire radial segments in J_i, with the product/composition constants included. All these constants are finite old-local quantities; none is given a newly computed numerical value. With fixed product constants absorbed into C, (5) proves

    ||W_i||_(1/4) <= C[D_i B_i^2+B_i/(1-t)],

    ||Gbar_i||_(1/4)
       <= C[B_i F_i/(1-t)+(1+D_i)A_i B_i^2
             +C_U ||rho_i/t||_strong^2
             +t D_i B_i ||Rbar_i||_strong].                 (6)

For the commutator in (6) only the two actual order-one DtN terms have been bounded. A better commutator estimate is NOT a premise of (6). The complete incident-normal quantity F_i contains both actual control amplitudes:

    F_i <= ||N_i p||_(13/4)+sum_j |d_b,j| ||N_i Q_j||_(13/4).

Those are OWN-exterior actual normals, not the seed radial Wronskian expressions. The field U_b and a_i still include c_b everywhere.

Let M_b be the paid OLD bound for the complete response from a physical trace at exponent1/4 to the pair of normal profiles and two controls, and E_b^* its full matched-width transfer bound. Then

    ||X_*/t^2||_normal+|k_*/t^2|
      <= ||W||_normal+M_b[||Gbar_B||+E_b^*||Gbar_A||].       (7)

This is a legitimate actual-anchor upper estimate, with its constants inherited from the whole old domain. It displays an explicit extra factor t on the remainder-transport term, but does NOT establish a useful numerical improvement over lead004. The other terms are already quadratic after normalization; their actual coefficients, the inverse, and the control-source normals have not been bounded more sharply.

In particular (6) needs strong norms of Rbar_i, H_i and Tbar_i. Recovering the actual conformal displacement still costs the old delta^-15, and the nonlinear re-solve still has delta^-40. There is no one-space Gronwall argument here. Strong-to-weak estimates cannot be fed back at the original width.

## 5. Full chart, source, and flux obligations

The t-normalized law in lead004 also divides X_* by omega.nu_i. Its REAL and complex chart margins are old paid margins at S_b; they are not inferred merely from a small control output. Conversion of w and X_b(R_red) to the meridian map uses both Laurent means and the modulus. The actual center is recovered once by the volume-moment quotient, followed by synchronized translation and phase of BOTH walls and the ENTIRE I_b.

For an actual attempted correction path, C112 equations(4)-(5) retain T.grad R, 2T.grad W, Hess_B R[T,T], mixed II/normal terms and the chart acceleration. Equation(6) retains the response T_B R between the actual A-field outer normal and B's independent zero-wall normal. Equations(7)-(9),(11)-(14) retain every c_j Q'_j, c_j Q''_j, barycenter quotient term and off-zero translation residual. Equations(15)-(18) retain the actual area and weighted constant. Their vanishing at this exact S_b is not permission to remove them along an off-zero interpolation used to estimate a Hessian or update.

## 6. Failure test and scope

The proposed shortcut was to inherit the control commutator cancellation as a complete geometric bound. Direct substitution (4) tests and rejects that inference: the actual extracted real shape is recovered by the full response. This is an algebraic defect in the proposed inference, not a counterexample proving that the desired actual source-adapted upper bound is false. No surrogate scattering example or arbitrary matrix is used.

First open arrow for the intended gain: a quantitatively improved bound for the COMPLETE X_b(R_red), with its true high return and both Q columns, in norms sufficient for the actual normalized geometry update. A010 tests its finite dual part; it cannot bound the whole X component by itself.

Old/new comparison: S_b and (6)-(7) are OLD_APPLICATION inside C105's whole complex/forward/state/section neighborhood, including its common external t disk and the full local input construction. They are not a new domain because they are centered at positive t_b, exceed a root-box convention, or use a smaller width. No new state, larger interval, protected range, plane endpoint, or general impossibility is asserted.

Dependencies and reproduction: lead001 and lead004; the shared ACTUAL_FAMILY_AND_SOURCE; complete A002 response; C105 III.1-7, IV-V, VII, IX.7-8; C112 in full; A003/A005. Derive(1) from the two actual own-exterior Dirichlet problems, substitute u_i=a_i h_i-r_i, use N_i I_b=a_i only for the complete zero field, then apply uniqueness and the old norm signatures. No numerical solver, new scattering computation, external theorem, descendant, or service was used.

Terminal verdict for this refinement: CHECKPOINT.
