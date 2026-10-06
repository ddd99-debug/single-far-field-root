# C119 author C — independent energy and signed-pairing alternative

AUTHOR_RESEARCH, append-only draft004. This is the substantive alternative to re-estimating a transport integral. It tests two energies on the SAME actual U,V,Dcal,Rhat,F. No arbitrary trace, altered source, seed radius direction or numerical field is offered as a counterexample to the desired actual-source gain.

## 1. Actual shell stress identity and the source-specific projection

Let t=t_b and Omega=B\overline A. Let X be any smooth REAL vector field on the closure of this actual fluid shell whose normal traces are the actual H_A,H_B=rho_i omega.nu_i/t. It is only an auxiliary spatial multiplier; it does not define new material or incidence. With U the actual including-c field define

    T_ij=2 Re(partial_i U conjugate(partial_j U))
                            -delta_ij(|grad U|^2-|U|^2).

Since (Delta+1)U=0, differentiating this expression gives div T=0. On a zero wall grad U=a_i nu_i, hence T nu_i=|a_i|^2 nu_i. Divergence on Omega, with inward material normal on A, therefore gives

    integral_B |b|^2 H_B - integral_A |a|^2 H_A
      =integral_Omega [2 Re(grad U .DX grad conjugate(U))
                           -(div X)(|grad U|^2-|U|^2)].     (E1)

Only the symmetric part of DX contributes. Combine with record001's direct actual-source identity to obtain

    t integral_B conjugate(b) F dS
      =integral_Omega [(div X)(|grad U|^2-|U|^2)
                             -2 Re(grad U .DX grad conjugate(U))]. (E2)

This is an exact signed pairing for the target F. It retains the full plane and both Q through U. The source terms disappear only under this specific Green/stress functional; they do not disappear from F or its real high inverse. All integrals use the actual volume and wall measures. The expression is independent of the chosen extension X with these normal traces: apply E1 to the difference.

A concrete smooth extension exists in the current real radial shell without any unknown-field extension. For R_A(omega)<r<R_B(omega), put

    eta=(r-R_A)/(R_B-R_A),
    X(r omega)=[(1-eta)rho_A/t+eta rho_B/t]omega.

Its derivatives explicitly involve inverse radius and inverse gap. For a first-derivative bound they also involve grad_S R_i and grad_S(rho_i/t); those costs must be paid. A smaller gap is not a free improvement. This extension remains entirely in actual fluid and has the correct full endpoint velocity, including its tangential component. Smoothness follows from the paid smooth positive radial functions and positive gap.

## 2. Test of positive-energy closure on this object

Integration of conjugate(U)(Delta+1)U over Omega yields

    integral_Omega |grad U|^2=integral_Omega |U|^2.         (E3)

Thus the natural Helmholtz quadratic form already vanishes on the actual nonzero background U. Nonzero U follows from the actual exterior solution: if U vanished on the open shell it would vanish throughout that exterior by local analyticity, and the nonzero incoming entire I would have to be outgoing. Here I contains the nonzero full plane coefficient t while q0 and Q have finite spherical source degrees, so that is impossible. No assumption that the shell eigenvalue is simple is needed or made.

Equation E3 is NOT a claim that the actual derivative source admits adding an arbitrary multiple of U while keeping V fixed. The incoming datum fixes the Euler derivative. It only invalidates a proposed *unqualified* positive Helmholtz-energy lower bound on the full relevant function space. A quotient estimate for the actual fixed-source derivative would need its own complete source constraint and spectral/norm bounds; it is not established by E3.

Direct absolute estimation of E2 gives only

    |integral_B conjugate(b) F|
      <=(2||sym DX||_infty+2||div X||_infty)
                         ||U||_L2(Omega)^2/t.             (E4)

This estimate is valid but is generally much worse than the known finite old normalized bound for F. It loses the cancellation that makes the left side finite along the selected small-t section. It neither provides an extra t nor controls an analytic wall norm.

The sign does have a useful check: for X=x, div X=3 and DX=Id, E2 becomes t integral conjugate(b) F=-2 integral|U|^2. For X constant it is zero. These are checks of the stress formula ONLY. The actual H is not assigned either of these directions; neither check is an actual-F obstruction. More generally an affine-plus-strain decomposition leaves the full strain term 2 Re(grad U.sym DX grad conjugate U); the actual source/geometry provides no proven sign for it.

## 3. A genuinely correlated radiation energy of the same F

For a smooth trace g on material i let K_i g be the far field of the actual outgoing solution P_i g, with normalization P_i g(r omega)=exp(ir) K_i g(omega)/r+O(r^-2). Integrating the imaginary Green flux between i and a large sphere, and using this asymptotic, proves

    q_i(g):=Im integral_i conjugate(g) Lambda_i g dS
            =||K_i g||_L2(S2)^2>=0.                       (E5)

This does not assert positivity of Re Lambda_i. It keeps the whole outgoing imaginary part. Only outgoing fields P_i g are used in E5, not the total U or Dcal. It is a real-slice identity; complexified two-slot estimates retain bilinear flux instead of positivity.

On the common exterior of B the field P_A Rhat_A is legitimate and outgoing, and its B trace is E Rhat_A. Therefore uniqueness gives

    P_B F=P_A Rhat_A-P_B Rhat_B,
    K_B F=K_A Rhat_A-K_B Rhat_B,
    q_B(F)=q_A(Rhat_A)+q_B(Rhat_B)
        -2 Re <K_A Rhat_A,K_B Rhat_B>_L2(S2).             (E6)

This is a complete correlated quadratic expression for the actual F, including all modes. No use of P_B inside B occurs. Both Rhat terms still contain the actual source

    Rhat_i=H_i N_i V-H_i Lambda_i(U0|i/t)
                        -Tbar_i.grad(U0|i/t)+J_i/t^2.

The terms must remain combined. In particular no second subtraction of the old real geometric W is made.

One can verify the physical derivative content of E6 without changing incidence. On the two moving obstacles separately, at the common matched anchor and with the SAME full source velocity V, let

    W_A=U_A[V]-P_A[a H_A],
    W_B=U_B[V]-P_B[b H_B].

On the common exterior,

    W_A=Dcal-t P_A Rhat_A,
    W_B=Dcal-t P_B Rhat_B,
    W_A-W_B=-t P_B F.                                   (E7)

Thus t^2 q_B(F) is exactly the squared far-field difference of these actual two shape/source derivatives. V is not an independently tuned incoming control. Fixed labels imply its full p-q0+d_b.Q form. E7 is a derivative difference on a legal short test segment, not a new matched family.

## 4. Attempted useful estimate and exact failure boundary

The right side of E6 exposes a cross term that separate transport norms miss. The available source estimates bound its pieces by the old forward constants; Cauchy--Schwarz recovers

    sqrt(q_B(F))<=sqrt(q_A(Rhat_A))+sqrt(q_B(Rhat_B)).      (E8)

No strictly smaller bound for the actual cross term was obtained from V and J. More fundamentally E5 measures only radiated field energy. It does not give the required A_H^(1/4) trace norm, the normalized all-tail high load, or the strong Laurent normal response. The needed reverse estimate on THIS actual source class has not been proved. This is not a counterexample asserting that the specific actual F has high modes of any prescribed size.

The complete real correction still contains both Q columns and their high returns, both low rows and the current physical weighted constant. The scalar in E2 annihilates each Gamma_j, and E6 supplies no control of the actual two-control feedback. A small signed scalar or radiation norm is therefore not a certificate for that complete inverse. In particular no implication of the form 'E2/E6 small => delta^-15 strong cost small' is used.

## 5. Dependencies, classification and reproduction

Used source proofs: C117 A009/lead001/lead002/lead004 in full; C118 B003/B005, lead004/005/006 and C002 in full; C112 OFF_ZERO_PDE and C110 CENTER_REPAIR at the current exact manifest aliases in full. For E5's physical convention and exact all-mode outgoing condition, C095 analytic_foundations an:variational statement/proof (lines291–353 at inputs/c108/C095/manuscript/appendices/analytic_foundations.tex) was read. E1–E8 are derived here directly by integration, outgoing uniqueness and the actual endpoint identity; no external theorem or prior verdict is used as a black box.

Closest antecedents are shell flux, Rellich stress, and outgoing Green energy; firstness UNKNOWN and no novelty claim for these interfaces. The actually substituted source/derivative comparison E6–E7 is a research test. It does not improve a complete strong bound, instantiate a new state, or establish unreachability. This independent alternative has reached a concrete estimate boundary: the signed energy is too weak by the available estimates and the correlated radiation cross term has no paid strong reverse estimate.

Reproduce E1 by differentiating T and applying divergence with the inner minus sign; use record001 for E2, integrate the Helmholtz equation for E3, apply Cauchy–Schwarz for E4/E8, and integrate outgoing imaginary flux for E5. E6/E7 follow on B's own exterior from their complete boundary traces. No scan, optimization, numerical scattering, model helper, service call, or new geometry is used.

First open arrow remains the same complete one: obtain a useful ACTUAL-source bound for the entire correlated F and full strong real response sufficient for the nonlinear/geometry payment. The energy branch establishes no extra hypothesis under which that arrow closes.
